# The Data Model

`src/data/model.rs` is only about 250 lines. Almost every other module imports something from it.

## `Track`

<span class="filename">Filename: src/data/model.rs</span>

```rust,ignore
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct Track {
    pub id: String,
    pub title: String,
    pub artist: String,
    #[serde(default)]
    pub artists: Vec<String>,
    #[serde(default)]
    pub album: Option<String>,
    #[serde(default)]
    pub duration: Option<u32>,
}
```

A `Track` is a song, identified by its **11-character YouTube video id**. It is also what Drift serializes into `playlists.json`, `history.json` and `session.json`, so changes to this struct are file-format changes.

> [!WARNING]
> Any new field on `Track` must have `#[serde(default)]`, otherwise Drift will fail to read files written by older versions. A failed read renames the file to `.bak` and starts empty.

| Field | Notes |
| --- | --- |
| `id` | Validated by `is_valid_id`: exactly 11 characters from `A-Z a-z 0-9 _ -`. |
| `title` | Display title. |
| `artist` | The **display** credit line, such as `"A, B & C"`. |
| `artists` | The individual credited artists when the source supplied them. Empty for old saves and for sources that only provide a flat string. |
| `album` | Used by `gb`, track info and filtering. |
| `duration` | Seconds. Used for progress, scrobbling and the "download only short songs" rule. |

Useful methods: `url()` builds `https://music.youtube.com/watch?v=<id>`, `label()` gives `Title — Artist`, and `artist_names()` returns `artists` if present or falls back to splitting `artist`.

## Artist splitting

`split_artists` is the fallback for data without a structured artist list. It cuts a credit on the separators `" & "`, `", "`, `" feat. "`, `" feat "`, `" ft. "` and `" × "` (case-insensitive) and removes duplicates, while keeping a short list of famous names whole:

```rust,ignore
assert_eq!(split_artists("A, B & C"), ["A", "B", "C"]);
assert_eq!(split_artists("Tyler, The Creator"), ["Tyler, The Creator"]);
```

The `WHOLE_NAMES` list (Tyler, The Creator; Earth, Wind & Fire; Hall & Oates; and so on) protects names that contain a separator. The changelog notes that this list replaces older heuristics and that the structured `artists` list from the API is preferred, so the fallback only matters for old saves and the yt-dlp fallback search.

> [!NOTE]
> Features use the **first** name from `artist_names()` where one artist is needed: Last.fm and ListenBrainz scrobbles, and the LRCLIB lyrics query.

## `Collection`

An album or playlist found by search, before its songs are loaded:

```rust,ignore
pub struct Collection {
    pub browse_id: String,
    pub title: String,
    pub subtitle: String,
    pub artist: String,
}
```

`browse_id` is what the browse endpoint needs to list the tracks. Collections only live in memory, in `App.picks`.

## Small helpers

| Function | Purpose |
| --- | --- |
| `is_valid_id(&str)` | The id check used everywhere user-controlled or file-loaded ids appear (session sanitising, history loading, download commands). |
| `parse_clock(&str)` | Parses `90`, `1:30`, `1:02:03`, with an optional trailing `s`. Rejects NaN, infinity, negatives and overflow. Used by `:seek` and `:volume`. |
| `fmt_time(f64)` | Formats seconds as `m:ss` or `h:mm:ss`, safe for non-finite input. |

## `RepeatMode`

`Off`, `All`, `One`, with `cycle()` and `label()`. It derives `Deserialize` with `rename_all = "lowercase"`, so `repeat = "all"` in `config.toml` works directly.

## Local ids

Songs that come from your own files and have no YouTube id get a *synthetic* 11-character id that starts with `_L`. It still passes `is_valid_id`, so the rest of Drift can treat it like any other track. See [Downloads and Local Files](ch05-01-downloads-local.md).
