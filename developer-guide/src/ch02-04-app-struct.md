# The App Struct

`App` in `src/app/mod.rs` is the application. It is about a hundred fields in one struct, which is large but deliberate: one place holds every piece of state, so there is one place to look when something is wrong. This chapter groups the fields by purpose.

## Content

| Field | Type | Meaning |
| --- | --- | --- |
| `results`, `results_title` | `Vec<Track>`, `String` | The Results view. |
| `queue`, `current` | `Vec<Track>`, `Option<usize>` | The queue and the index of the song playing from it. |
| `radio`, `on_radio`, `result_cursor` | | The "list mode" playback described in [Queue, Radio and Playback Order](ch03-04-queue-radio.md). |
| `store` | `Store` | Playlists and likes. |
| `history_data` | `History` | Play counts and last-played times. |
| `buffered`, `next_page`, `loading_more`, `results_gen` | | Paging state for search results. |

## Navigation and interface

| Field | Meaning |
| --- | --- |
| `view`, `mode` | Which tab is shown and how keys are interpreted. See [Modes and Views](ch02-05-modes-views.md). |
| `states: [TableState; 5]`, `pl_state`, `open` | Selection and scroll for each view, and which playlist is open. |
| `cmd_buf`, `cmd_search`, `search_kind`, `cmd_sel` | The text prompt. |
| `filter_buf` | The live filter text. |
| `menu_*`, `artist_opts`, `picks`, `pick_*`, `info_track` | Popups. |
| `count`, `pending` | A numeric prefix such as `5` in `5j`, and keys of an unfinished sequence such as the first `g` of `gg`. |
| `help_page`, `help_scroll` | The help screen. |
| `queue_sidebar`, `layout`, `accent`, `ui` | Presentation settings. `ui` is the whole `[ui]` section. |
| `status`, `busy`, `download_status`, `tick` | Toasts, the spinner and the download indicator. |

## Playback

| Field | Meaning |
| --- | --- |
| `play_state` | `Stopped`, `Loading`, `Playing` or `Paused`. |
| `position`, `duration`, `volume`, `speed` | The latest values mpv reported (or Drift set). |
| `shuffle`, `repeat`, `autoplay`, `sleep` | Playback modes. |
| `played`, `radio_played` | Index sets used by shuffle so a song does not repeat until all have played. |
| `want`, `fetching`, `resolving` | Ids of work in flight. `want` is "the song I am trying to load right now". |
| `fail_streak` | Consecutive load errors. At three, playback stops. |
| `resume` | A saved `(track id, position)` to seek to once the song has loaded. |
| `player`, `player_gen` | The mpv handle and its generation counter. |

## Integrations

`mpris`, `discord`, `scrobbler`, `hooks`, `hooked_state`. Each is an `Option` or a small handle that is created in `App::new` and dropped in `shutdown`.

## Lyrics and cover art

`lyrics` (a `LyricsState` enum: `Idle`, `Loading`, `Ready`, `Missing`, `Failed`), `lyrics_panel`, `lyrics_scroll`, `lyrics_id`, and `cover`, `sixel`, `cover_thumb`, `image_picker`, `cover_id`, `cover_loading`.

## Housekeeping

`owns_session`, `saved` (the last session JSON, to avoid rewriting an unchanged file), `save_failed` (so a failing disk shows one message, not one per tick), `search_id`, `tx`, `rng`, and the config values copied out at startup (`audio`, `local`, `keymap`, `seek_step`, `volume_step`, `popular_first`).

## Construction

`App::new` loads in a deliberate order and collects warnings rather than failing:

1. `Store::load()` playlists.
2. `config::migrate_legacy()` then `Config::load()`.
3. `History::load()`.
4. `local::refresh()` to build the local-files playlist.
5. `Hooks::new()`, `Mpris::new()`, `Discord::new()`, `Session::claim()` and `Scrobbler::new()`.
6. If `restore_session` is on **and** this copy owns the session, the saved queue and position are loaded into `queue`, `current` and `resume`.

Every loader returns `(value, Option<String>)`: a usable value plus an optional warning. A broken config file, a corrupt playlists file or a missing music folder never stops Drift from starting. The first warning (in the order config, playlists, history, local, hooks) is shown in the status bar, and otherwise the greeting "Hello! Press / to search, and ? for help" appears.

> [!NOTE]
> Only the first warning is shown. If several files are broken, fixing one will reveal the next on the following start.

## Why `impl App` is spread over many files

Rust allows `impl` blocks in any module that can see the type. `src/app/` uses that to give each topic its own file (`queue.rs`, `playlists.rs`, `sleep.rs`, and so on), all adding methods to the same struct. The files are children of `app`, so they can reach the struct's private fields; methods that only the `app` module needs are `pub(super)`, and only the few that `main.rs` and `ui.rs` call are `pub`.

When you add a feature, put its methods in the file that matches its topic, or add a new file and declare it in `mod.rs`.
