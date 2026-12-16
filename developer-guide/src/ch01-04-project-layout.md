# Project Layout

```text
drift/
├── Cargo.toml            package metadata, dependencies, release profile
├── Cargo.lock
├── flake.nix             Nix package that wraps mpv and yt-dlp onto PATH
├── install.sh            distro-aware dependency installer + cargo build
├── README.md             the user guide
├── CHANGELOG.md          Keep a Changelog format
├── CONTRIBUTING.md       short contribution guide
├── CONTRIBUTORS.md       everyone who helped
├── LLM_POLICY.md         rules for AI-assisted contributions
├── docs/
│   ├── hooks.md          event hooks guide
│   └── mpris.md          MPRIS, playerctl and Waybar guide
├── examples/showcase.gif
├── .github/              issue templates, PR template, CI workflows
└── src/
    ├── main.rs           CLI, setup gate, terminal init, event loop
    ├── app/              the application state machine (App)
    ├── ui.rs             all drawing
    ├── setup.rs          first-run wizard
    └── ... one file per subsystem (see below)
```

## Top-level modules

`src/main.rs` declares every module, so this table is the complete list.

| File | Lines | Responsibility |
| --- | ---: | --- |
| `main.rs` | 271 | `clap` CLI, dependency check, setup gate, terminal setup, the event loop, Sixel output. |
| `app/` | see below | `App`: all state and behavior. Keys in, state changes out. |
| `ui.rs` | 3641 | Draws every screen with ratatui: layouts, lists, popups, lyrics views, help, the command palette. |
| `setup.rs` | 1291 | The first-run full-screen wizard that writes `config.toml`. |
| `ytmusic.rs` | 914 | YouTube Music's internal "innertube" API: search, browse, radio, import, and a yt-dlp fallback. |
| `player.rs` | 1006 | mpv process and JSON IPC, yt-dlp stream resolution and caching, downloads. |
| `config.rs` | 896 | `config.toml` types, defaults, validation, rendering for the wizard, legacy migration. |
| `scrobble.rs` | 705 | Service-independent scrobbling: when a play counts, the on-disk retry queue, worker threads. |
| `cava.rs` | 111 | Runs cava with a generated config and keeps its latest bar levels for the layout 2 visualizer. |
| `lastfm.rs` | 482 | Last.fm backend and sign-in flow. |
| `listenbrainz.rs` | 227 | ListenBrainz backend. |
| `command.rs` | 480 | Parses `:` command lines into `Command` values. |
| `keys.rs` | 430 | `Action`, default bindings, key sequence parsing, the `Keymap`. |
| `store.rs` | 422 | Playlists (and likes) on disk, merging, atomic writes, config and state directories. |
| `hooks.rs` | 378 | Event hooks: running user programs on events. |
| `mpris.rs` | 379 | System media controls through souvlaki (MPRIS, Now Playing, SMTC). |
| `local.rs` | 242 | Scanning the music folder and mapping ids to files. |
| `history.rs` | 243 | Recently played and play counts. |
| `lyrics.rs` | 204 | LRCLIB client and LRC parsing. |
| `cover.rs` | 215 | Thumbnail download, black-bar cropping, half-block preview. |
| `discord.rs` | 231 | Discord rich presence. |
| `session.rs` | 187 | Saved queue and position, session ownership lock. |
| `sys.rs` | 124 | Small per-OS shims: hide console windows, open a URL, kill mpv on exit. |
| `model.rs` | 255 | `Track`, `Collection`, `RepeatMode`, clock helpers, artist splitting. |
| `download.rs` | 95 | Batch download driver with progress and per-song failure handling. |
| `filter.rs` | 88 | The live filter's matching rules. |

## `src/app/`

`App` is one struct, split across many files by topic. Each file adds an `impl App` block.

| File | What it adds |
| --- | --- |
| `mod.rs` | The `App` struct, `App::new`, shared constants and helpers. |
| `types.rs` | `AppEvent`, `View`, `Mode`, `PlayState`, `Sleep`, `LyricsState`, `MenuAction`, `Status` and other small types. |
| `input.rs` | `on_key`, normal-mode key handling and `run_action`, which maps every `Action` to a method. |
| `command_line.rs` | The `:` and `/` prompt: editing, history, Tab completion, and `exec` for every `Command`. |
| `engine.rs` | Creating mpv, loading tracks, handling `PlayerEvent`s, prefetching. |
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
| `tests.rs` | App-level tests. |

## How the pieces depend on each other

```text
main.rs ──► app::App ──► player   (mpv, yt-dlp)
              │    ├───► ytmusic  (search, browse, radio)
              │    ├───► store / history / session / config  (disk)
              │    ├───► local / download  (files)
              │    └───► mpris / discord / scrobble / hooks  (integrations)
              ▼
            ui::draw  (reads App, never changes it, except cached widget state)
```

Two rules keep this tree tidy:

1. Modules below `app` (`player`, `ytmusic`, `store`, and so on) never import `App`. The one exception is the small `PlayState` type that `scrobble`, `discord` and `mpris` read.
2. `ui.rs` only reads from `App`. Everything it needs to remember between frames, such as list scroll positions, lives in fields of `App` that the UI is allowed to mutate (`TableState`, the cover protocol, the Sixel image).
