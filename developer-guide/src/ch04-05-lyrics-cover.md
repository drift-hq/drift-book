# Lyrics and Cover Art

Both features follow the same recipe: **fetch lazily, tag the answer with the song id, and ignore it if the song has changed.**

## Lyrics

`src/media/lyrics.rs` talks to [LRCLIB](https://lrclib.net), a free lyrics database that stores timestamped (*synced*) lyrics.

### Fetching

`lyrics::fetch(&Track)` queries `https://lrclib.net/api/search` twice at most:

1. an exact search by track name and the **first** artist name;
2. if nothing usable came back, a loose `q=` search for "title artist".

`pick` chooses among the results. It prefers synced lyrics, and among those the one whose duration is closest to the track's (within a limit), falling back to plain text lyrics. The return type is `Result<Option<Lyrics>, String>`: `Ok(None)` means "searched, found nothing", which the UI shows as "No lyrics", and `Err` means the request failed.

### Parsing

`parse_lrc` reads lines like `[01:02.50]text`. A line may carry several timestamps (`[01:02.00][00:30.25]shared`), and each produces its own entry, then the result is sorted by time. Metadata tags such as `[ar:Someone]` are skipped because they do not parse as clocks. It reuses `parse_clock` from `model.rs`.

### Following along

<span class="filename">Filename: src/media/lyrics.rs</span>

```rust,ignore
pub fn active(&self, position: f64) -> Option<usize> {
    if !self.synced { return None; }
    let n = self.lines.partition_point(|l| l.at <= position + LEAD);
    n.checked_sub(1)
}
```

`active` is a binary search for the last line whose time has passed. `LEAD` (0.25 s) nudges the highlight slightly early, which feels more natural. `progress(i, position)` returns 0 to 1 for how far through the line you are, estimated from the line's length (about 0.1 s per character plus a second), and drives the "filled in as it's sung" effect.

### When lyrics are fetched

`sync_lyrics` runs every tick. It does nothing unless lyrics are visible (the panel, a fullscreen mode, or layout 2) and a song is playing, and it does nothing if `lyrics_id` already equals the playing song. Otherwise it sets `LyricsState::Loading` and spawns the thread. The reply, `AppEvent::Lyrics { id, result }`, is applied only if `id` still equals `lyrics_id`.

`LyricsState` is `Idle`, `Loading`, `Ready(Lyrics)`, `Missing` or `Failed(String)`.

## Cover art

`src/media/cover.rs` downloads the song's thumbnail and prepares it.

1. `fetch(id)` downloads the YouTube thumbnail for a valid id. It retries a few times and **rejects truncated JPEGs**: a cut-off file still decodes (the decoder fills in the rest), which would show only the top of a cover, so it requires a JPEG start marker and end marker.
2. `trim_black_bars` removes the black letterbox bars that YouTube thumbnails often have. A row or column counts as bar if every pixel channel is at most 24. It crops a couple of extra pixels next to the bar (JPEG smears edges) and leaves the image alone if cropping would remove half of it, which usually means the cover is just dark.
3. `square_cover` fills a 1000 by 1000 square using Lanczos resizing.
4. `thumbnail` makes a tiny copy for terminals without a graphics protocol, drawn with colored half blocks by `draw_cover_blocks`.

Discord uses the same thumbnail image (as a URL), so the two features show the same artwork.

`sync_cover` mirrors `sync_lyrics`: it only fetches when a view that shows covers is active (the stage, card and cover modes, or layout 2) and the playing id changed. It clears `cover` and `cover_thumb` immediately and sets `cover_loading`, so the old cover never lingers. `draw_cover_art` also checks `cover_id` against the song it is drawing, as a second guard.

## The fullscreen views

`F` cycles the four modes in `key_lyrics` (`src/app/panels.rs`): `Lyrics` then `LyricsArtwork` then `LyricsStage` then `LyricsCard` then back to normal. The renderers are:

| Mode | Function | Notes |
| --- | --- | --- |
| `Lyrics` | `draw_lyrics(.., Full)` | Only lyrics. |
| `LyricsArtwork` | `draw_lyrics_artwork` | Cover and track details on the left, lyrics on the right. |
| `LyricsStage` | `draw_lyrics_stage` | Centered cover, title, artist, progress and a small lyric window. The cover is dropped first on short windows. |
| `LyricsCard` | `draw_lyrics_card` | Wide card; falls back to the stage view under roughly 65 columns or 15 rows. |

All of them keep playback keys working (`key_lyrics` handles pause, seek, skip, volume, shuffle, repeat, like and `D`). They share `lyric_rows`, which turns lyrics into styled lines for a given width and position, and which has unit tests.

Unsynced lyrics are shown as plain text and scroll with `j` and `k` (`lyrics_scroll`).
