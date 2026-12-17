# Persistence

Drift keeps four kinds of data on disk. All of them are plain files, and all of them are written with the same care, because a music player that loses your playlists after a crash is a bad music player.

| Data | Module | File | Format | Directory |
| --- | --- | --- | --- | --- |
| Settings | `config.rs` | `config.toml` | TOML | config |
| Playlists and likes | `store.rs` | `playlists.json` | JSON | config |
| Last.fm session | `lastfm.rs` | `lastfm.json` | JSON | config |
| Saved session (queue, position) | `session.rs` | `session.json` | JSON | state |
| Listening history | `history.rs` | `history.json` | JSON | state |
| Undelivered scrobbles | `integrations/scrobble/` | `lastfm_queue.json`, `listenbrainz_queue.json` | JSON | state |

## Where the directories are

`store.rs` has the two functions that decide:

<span class="filename">Filename: src/data/store.rs</span>

```rust,ignore
pub fn config_base() -> Option<PathBuf> {
    std::env::var_os("DRIFT_CONFIG_DIR")
        .map(PathBuf::from)
        .or_else(dirs::config_dir)
}

pub fn state_base() -> Option<PathBuf> {
    std::env::var_os("DRIFT_STATE_DIR")
        .map(PathBuf::from)
        .or_else(dirs::state_dir)
        .or_else(dirs::data_local_dir)
}
```

The environment variables win, then the platform's convention. `dirs::state_dir()` is `None` on macOS and Windows, so those fall back to the local data directory. Drift then adds a `drift` folder inside. Use these two functions for any new file; do not call `dirs` directly.

The audio cache is separate: `<cache dir>/drift/audio`.

## Atomic writes

Every JSON and TOML file is written through one helper:

<span class="filename">Filename: src/data/store.rs</span>

```rust,ignore
pub fn write_atomic(path: &Path, text: &str) -> Result<()> {
    // create the parent directory
    let tmp = path.with_extension("tmp");
    fs::write(&tmp, text)?;
    // rename over the destination, retrying a few times for Windows
    // (antivirus scanners and indexers can hold the file for a moment)
    ...
}
```

Write to `name.tmp`, then `rename` over the real file. A crash leaves either the complete old file or the complete new one, never half of each. Always use `write_atomic` for a new persistent file.

## Corrupt files are quarantined, never deleted

Every loader follows the same pattern: if the file is missing, use defaults silently. If it exists but does not parse, rename it to `*.bak` and start fresh, and return a warning for the status bar.

| File | Backup name |
| --- | --- |
| `config.toml` | `config.toml.bak` |
| `playlists.json` | `playlists.json.bak` |
| `session.json` | `session.json.bak` |

(`history.json` is reported as an error and defaults are used for the run.)

You can see the same shape in each `load()`: `(value, Option<String>)`.

## Playlists: `Store`

`Store` is a `BTreeMap<String, Vec<Track>>` (name to songs), so playlist names are sorted. `Liked Songs` is just a playlist with a reserved name (`LIKED_SONGS`); `Store::names()` moves it, and then the local-files playlist, to the front. `set_liked`, `is_liked` and `liked_ids` read and write it.

### Multiple running copies

Several Drift windows may write `playlists.json` at once. A naive "write my whole state" would lose the other window's changes. `Store` avoids that with a three-way merge:

1. When it loads, it remembers what the file contained (`base`).
2. When it saves, under an exclusive lock on `playlists.lock` (Unix), it re-reads the file from disk.
3. For each playlist that differs between `base` and the in-memory copy (*my* changes), it applies that change to the disk version. Playlists that only *another* window changed are left as the other window wrote them.
4. It writes the merged result and sets `base` to it.

<span class="filename">Filename: src/data/store.rs</span>

```rust,ignore
fn merge(
    base: &BTreeMap<String, Vec<Track>>,
    mine: &BTreeMap<String, Vec<Track>>,
    disk: BTreeMap<String, Vec<Track>>,
) -> BTreeMap<String, Vec<Track>> {
    let mut out = disk;
    for name in base.keys().chain(mine.keys()) {
        if base.get(name) == mine.get(name) {
            continue;
        }
        match mine.get(name) {
            Some(list) => { out.insert(name.clone(), list.clone()); }
            None => { out.remove(name); }
        }
    }
    out
}
```

The granularity is a whole playlist: if two windows edit the *same* playlist at once, the last writer wins for that playlist.

### The local playlist is never saved

The "Local Files" playlist mirrors your music folder. `set_local` inserts it into the in-memory map and remembers its name; `save_to` temporarily removes it before writing and puts it back afterwards, so it never reaches `playlists.json`. `Store::is_local(name)` is how the UI makes it read-only.

## History: `History`

`history.json` maps video ids to `{ track, play_count, last_played }` (milliseconds since the Unix epoch). `record` is called when a song starts. It makes sure `last_played` is strictly increasing, so songs started in the same millisecond keep their order.

On load, entries whose ids are invalid, whose id disagrees with the inner track, or whose count is zero are dropped.

History merges by **play-count delta**: on save, for each song this window played more than at load time, the extra plays are added onto whatever is on disk. Two windows each playing a song once end with the song's count raised by two.

`sorted(most_played)` gives Recently Played (newest first) or Most Played (count, then recency, then id).

## The session: `Session`

`session.json` stores the queue, the index of the playing song and the position in seconds. It is saved every ~5 seconds when changed (the `saved` string avoids rewriting identical content) and forced on quit.

### One owner

If you run two windows, only one should save and restore the session. `Session::claim()` opens `session.lock` and takes a non-blocking exclusive `flock`. The first process to succeed owns the session for as long as it lives (the file handle is leaked on purpose, so the lock lasts until the process exits). Others get `owns_session = false` and neither restore nor save. On non-Unix platforms `claim` always returns `true`.

### Sanitising

Because the file is hand-editable and may come from an older version, `Session::load` calls `sanitize`: it removes queue entries with invalid ids while keeping `current` pointing at the same song, fixes out-of-range indices, and resets NaN or negative positions to zero. Tests cover each case.

## Adding a new persistent file

1. Put its location behind `config_base()` or `state_base()`.
2. Derive `Serialize` and `Deserialize`, and give every field `#[serde(default)]` so older files still load.
3. Write with `write_atomic`.
4. On parse failure, rename to `.bak` and return a warning.
5. If more than one running copy could write it, decide how to merge, as `Store` and `History` do.
