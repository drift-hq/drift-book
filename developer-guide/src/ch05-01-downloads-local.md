# Downloads and Local Files

Downloading and local playback are two halves of one feature: save songs, then play them with no network.

## Downloading

### Triggers

| Input | Target |
| --- | --- |
| `D`, `:download` | The song playing now (`DownloadTarget::Current`). |
| `gd`, `:download selected` | The highlighted song (`Selected`). |
| `gD`, `:download all` | Everything in the current context (`All`). |
| `d` / `D` in menus | One song / the whole list. |

`download_tracks` in `src/app/downloads.rs` resolves a target to tracks. For `All` the context depends on the view: results (including not-yet-shown buffered ones), the queue, the open or highlighted playlist, or history. Songs with local ids are removed, since there is nothing to download for a file that never came from YouTube.

### The worker

`start_download` refuses to start if one is already running (`download_status` is set), resolves the download directory (`audio.download_dir`), and spawns one thread that calls `download::run`.

<span class="filename">Filename: src/media/download.rs</span>

```rust,ignore
pub fn run(
    tracks: Vec<Track>,
    mut save: impl FnMut(&Track) -> Result<(), String>,
    mut progress: impl FnMut(usize, usize) -> bool,
) -> Result<Summary, String>
```

`run` is deliberately generic: it takes two closures and has no idea about yt-dlp or channels. It removes duplicate ids, calls `progress(index, total)` before each song (returning `false` cancels, which happens when the receiver is gone), calls `save` and counts successes and failures. A failure never stops the batch; only the first error message is kept. Its tests use plain closures.

The real closures call `ytdlp::download_track`, which runs yt-dlp with `--no-overwrites`, `-f bestaudio` and the output template `Artist - Title [id].%(ext)s`, with unsafe filename characters cleaned by `download_component`. The id is validated first, so a corrupt track cannot inject odd arguments. Files keep their original container (`.webm`, `.m4a`), so no ffmpeg is needed.

Progress arrives as `AppEvent::DownloadProgress`, and the end as `DownloadFinished`, which rescans the local folder, fires the `download_finished` hook with `directory`, `saved`, `failed` and `error`, and shows a summary.

> [!NOTE]
> The streaming *cache* (`audio/` under the cache directory, pruned to 40 files) and the *download directory* are different things. Cache files are an implementation detail of "download then play"; downloads are the user's library.

## Local files

`src/media/local.rs` indexes a music folder.

### Scanning

`refresh(store, &Local, &Audio)`:

1. clears the previous local playlist and index;
2. does nothing if `local.enabled` is false;
3. resolves the folder (`local.dir`, or the download directory) and walks it, to a depth of 8, skipping hidden files and folders, and following `recursive` and the `extensions` list (case-insensitive);
4. sorts the results by artist, then title;
5. fills a global `id -> path` index and calls `Store::set_local` to expose the songs as a playlist.

It runs at startup, after every download batch, and on `:scan`. The playlist appears only if at least one song was found. If a saved playlist already has the same name, the local one is hidden and a message says to change `[local] playlist`.

### Ids

Two kinds of file exist, handled by `parse_name`:

| File name | Id | Artist and title |
| --- | --- | --- |
| `Artist - Title [dQw4w9WgXcQ].webm` (Drift's own downloads) | the **real** YouTube id | from the name |
| `Artist - Title.mp3` | a **synthetic** id | from the name |
| `anything.mp3` | a synthetic id | artist `Unknown`, title is the file name |

The bracket only counts if it is a valid 11-character id (`[live]` stays in the title).

A synthetic id is `_L` plus nine characters from a 64-letter alphabet, made by hashing the file's path *inside the music folder* with FNV-1a. It is 11 characters from the id alphabet, so it passes `is_valid_id` and flows through the whole app, and it is stable across restarts and across moving the folder. `is_local_id(id)` recognises it.

### Playing them

In `load_track`, a song plays from disk if `prefer_local` is on and its id is in the index, or if its id is a local id. A real YouTube id that is in the folder (a previous download) therefore plays offline wherever it appears: search results, queue, playlists and history. If a local-id file has vanished, the error suggests `:scan`.

Local-id songs have limits that the rest of the code honors: no Discord presence (no cover or page), no download, no prefetch. Lyrics, scrobbling, likes, history and session restore work normally.

### Read-only

The local playlist mirrors the folder, so `is_read_only` refuses to rename, delete or edit it, and `Store::save_to` never writes it to disk.
