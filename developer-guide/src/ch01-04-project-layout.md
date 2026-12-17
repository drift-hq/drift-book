# Project Layout

```text
drift/
├── Cargo.toml            package metadata, dependencies, release profile
├── Cargo.lock
├── flake.nix             Nix package that wraps mpv and yt-dlp onto PATH
├── install.sh            distro-aware dependency installer + cargo build
├── README.md             project overview and links to the books
├── CHANGELOG.md          Keep a Changelog format
├── CONTRIBUTING.md       short contribution guide
├── CONTRIBUTORS.md       everyone who helped
├── LLM_POLICY.md         rules for AI-assisted contributions
├── docs/                 configuration, display, hooks, installation,
│                         integrations, MPRIS, troubleshooting and usage guides
├── examples/showcase.gif
├── .github/              issue templates, PR template, CI workflows
└── src/
    ├── main.rs           CLI, setup gate, terminal init, event loop
    ├── sys.rs            small per-OS shims
    ├── app/              the application state machine (App)
    ├── config/           config.toml, key bindings, first-run wizard
    ├── data/             tracks, playlists, history, session, live filter
    ├── integrations/     scrobbling, Discord, MPRIS, hooks
    ├── media/            mpv, yt-dlp, YouTube Music, lyrics, covers, downloads
    └── ui/               all drawing
```

## Top-level modules

`src/main.rs` declares the top-level modules, so this table is the complete list. Each directory has a `mod.rs` that declares its children.

| Module | Responsibility |
| --- | --- |
| `main.rs` | `clap` CLI, dependency check, setup gate, terminal setup, the event loop, Sixel output. |
| `sys.rs` | Small per-OS shims: hide console windows, open a URL, kill mpv on exit. |
| `app/` | `App`: all state and behavior. Keys in, state changes out. See below. |
| `config/` | Everything about `config.toml` and key bindings. See below. |
| `data/` | The data model and what is kept on disk. See below. |
| `integrations/` | Everything that talks to other programs and services. See below. |
| `media/` | Everything that plays, fetches or decodes media. See below. |
| `ui/` | Draws every screen with ratatui. See below. |

## `src/config/`

| File | Responsibility |
| --- | --- |
| `mod.rs` | `config.toml` types, defaults, validation, loading and legacy migration. |
| `template.rs` | The commented `config.toml` text that `Config::render` writes for the wizard and the migration. |
| `keys.rs` | `Action`, default bindings, key sequence parsing, the `Keymap`. |
| `setup/` | The first-run full-screen wizard that writes `config.toml`. `mod.rs` holds the answers, steps and entry points, `wizard.rs` the state and key handling, `view.rs` the drawing. |
| `tests.rs` | Config tests. |

## `src/data/`

| File | Responsibility |
| --- | --- |
| `model.rs` | `Track`, `Collection`, `RepeatMode`, clock helpers, artist splitting. |
| `store.rs` | Playlists (and likes) on disk, merging, atomic writes, config and state directories. |
| `history.rs` | Recently played and play counts. |
| `session.rs` | Saved queue and position, session ownership lock. |
| `filter.rs` | The live filter's matching rules. |

## `src/integrations/`

| File | Responsibility |
| --- | --- |
| `scrobble/` | Service-independent scrobbling: when a play counts, the on-disk retry queue, worker threads. Its tests are in `tests.rs`. |
| `lastfm.rs` | Last.fm backend and sign-in flow. |
| `listenbrainz.rs` | ListenBrainz backend. |
| `hooks.rs` | Event hooks: running user programs on events. |
| `mpris.rs` | System media controls through souvlaki (MPRIS, Now Playing, SMTC). |
| `discord.rs` | Discord rich presence. |

## `src/media/`

| File | Responsibility |
| --- | --- |
| `player.rs` | The mpv process and its JSON IPC. |
| `ytdlp.rs` | yt-dlp: stream resolution and the URL cache, the on-disk audio cache, downloads. |
| `ytmusic/` | YouTube Music's internal "innertube" API: search, browse, radio, import, and a yt-dlp fallback in `mod.rs`; turning the JSON into tracks in `parse.rs`. |
| `fade.rs` | Fade curves and volume ramps used by crossfade. |
| `cava.rs` | Runs cava with a generated config and keeps its latest bar levels for the layout 2 visualizer. |
| `local.rs` | Scanning the music folder and mapping ids to files. |
| `download.rs` | Batch download driver with progress and per-song failure handling. |
| `lyrics.rs` | LRCLIB client and LRC parsing. |
| `cover.rs` | Thumbnail download, black-bar cropping, half-block preview. |

## `src/ui/`

`draw` is the only entry point (plus `help_page_count`). Everything else is split by screen.

| File | Responsibility |
| --- | --- |
| `mod.rs` | `draw`, the shared styles and symbols, overlay routing and the dispatch to the view for the open tab. |
| `panels.rs` | Window chrome: the layout 2 and 3 panels, the layout 3 dock and the tab bar. |
| `lists.rs` | The track, history and playlist tables. |
| `now_playing.rs` | The fullscreen now-playing views: equalizer, poster and card. |
| `lyrics.rs` | The lyrics header, artwork and lyric lines for every lyrics layout. |
| `cover.rs` | Cover art, track text and the progress bar shared by the fullscreen views. |
| `overlays.rs` | Popups over the main view: toast, info, command palette, menu, confirm and the pickers. |
| `help.rs` | The help pages. |
| `tests/` | Render tests, grouped by topic (`artwork`, `layouts`, `playlists`). |

## `src/app/`

`App` is one struct, split across many files by topic. Each file adds an `impl App` block.

| File | What it adds |
| --- | --- |
| `mod.rs` | The `App` struct, `App::new`, shared constants and helpers. |
| `types.rs` | `AppEvent`, `View`, `Mode`, `PlayState`, `Sleep`, `LyricsState`, `MenuAction`, `Status` and other small types. |
| `input.rs` | `on_key`, normal-mode key handling and `run_action`, which maps every `Action` to a method. |
| `command.rs` | Parses `:` command lines into `Command` values. |
| `command_line.rs` | The `:` and `/` prompt: editing, history, Tab completion, and `exec` for every `Command`. |
| `engine.rs` | Creating mpv, loading tracks, handling `PlayerEvent`s, prefetching. |
| `crossfade.rs` | Crossfading between songs. |
| `playback.rs` | Starting, pausing, stopping, seeking, volume and speed. |
| `navigation.rs` | `next`, `prev`, `advance`, shuffle and repeat. |
| `queue.rs` | Queue editing: add, play next, remove, move, clear. |
| `playlists.rs` | Saving, loading, renaming, deleting, opening and editing playlists. |
| `library.rs` | Local-folder rescans, read-only checks, likes, `persist`. |
| `loading.rs` | Background searches, playlist import, similar songs and result paging. |
| `events.rs` | `on_event`: applies every `AppEvent` that background threads send. |
| `lifecycle.rs` | `on_tick`, status messages, session saving, shutdown, hook context. |
| `integrations.rs` | Bridging to MPRIS, Discord and the scrobbler. |
| `selection.rs`, `views.rs`, `filtering.rs` | Selection and scrolling, switching views and layouts, the live list filter. |
| `panels.rs` | The help screen, the info popup, the fullscreen lyrics modes, and syncing lyrics and cover art with the playing song. |
| `menu.rs`, `pickers.rs` | The `G` context menu, and the artist and album/playlist pickers (including saving an album as a playlist). |
| `downloads.rs`, `sleep.rs` | Download targets and the sleep timer. |
| `tests/` | App-level tests, grouped by topic (`downloads`, `library`, `playback`, `crossfade`). |

## How the pieces depend on each other

```text
main.rs ──► app::App ──► media::player, media::ytdlp  (mpv, yt-dlp)
              │    ├───► media::ytmusic  (search, browse, radio)
              │    ├───► data (store, history, session) and config  (disk)
              │    ├───► media::local, media::download  (files)
              │    └───► integrations  (mpris, discord, scrobble, hooks)
              ▼
            ui::draw  (reads App, never changes it, except cached widget state)
```

Two rules keep this tree tidy:

1. Modules below `app` (`media`, `data`, `config` and `integrations`) never import `App`. The one exception is the small `PlayState` type that `scrobble`, `discord` and `mpris` read.
2. `ui/` only reads from `App`. Everything it needs to remember between frames, such as list scroll positions, lives in fields of `App` that the UI is allowed to mutate (`TableState`, the cover protocol, the Sixel image).
