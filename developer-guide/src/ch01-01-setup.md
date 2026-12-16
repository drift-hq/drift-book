# Setting Up

## What you need

| Requirement | Why | Notes |
| --- | --- | --- |
| Rust 1.88 or newer | `rust-version` in `Cargo.toml` | The crate uses edition 2021. Install with [rustup](https://rustup.rs). |
| `mpv` | Plays audio | Must be on `PATH`. Drift starts it with `--no-config`, so your own mpv config is ignored. |
| `yt-dlp` | Resolves stream URLs and downloads songs | Must be on `PATH`. Keep it up to date, YouTube changes often. |
| A terminal | Drift is a TUI | Kitty, iTerm2 or Sixel graphics are optional and give real cover art. |
| A D-Bus session bus | Linux media controls (MPRIS) | Optional. Drift runs without it. |

Run `drift --check` (or `cargo run -- --check`) at any time. It prints one line per tool and exits non-zero if something is missing:

```text
ok       mpv: mpv 0.38.0 Copyright © 2000-2024 mpv/MPlayer/mplayer2 projects
MISSING  yt-dlp
```

### Installing mpv and yt-dlp

| Platform | Command |
| --- | --- |
| Debian / Ubuntu | `sudo apt install mpv` and `pipx install yt-dlp` |
| Arch | `sudo pacman -S mpv yt-dlp` |
| macOS | `brew install mpv yt-dlp` |
| Windows | `winget install mpv.net yt-dlp.yt-dlp` or `scoop install mpv yt-dlp` |
| Nix | `nix run github:drift-hq/drift` already puts both on `PATH` |

The repository also has an `install.sh` that detects pacman, apt, dnf, zypper, xbps, apk or emerge, installs the dependencies and builds Drift with cargo. It is meant for users; as a contributor you usually only need `rustup` plus the two tools above.

## Getting the code

```console
$ git clone https://github.com/drift-hq/drift.git
$ cd drift
$ cargo build
```

If you plan to open a pull request, fork the repository on GitHub first and clone your fork. The [pull request workflow](ch07-02-pr-workflow.md) chapter explains the rest.

## The dependency list

`Cargo.toml` is short on purpose. Each dependency has one job:

| Crate | Used for |
| --- | --- |
| `ratatui` 0.30 | The terminal UI. Its re-exported `crossterm` provides key events and terminal control. |
| `ratatui-image` | Drawing real images (Kitty, iTerm2, Sixel) in cover art views. |
| `image` | Decoding the JPEG thumbnails (only the `jpeg` feature is enabled). |
| `clap` + `clap_complete` | Command-line parsing and shell completion scripts. |
| `anyhow` | Error handling where a `String` message is not enough. |
| `serde`, `serde_json`, `toml` | Config, playlists, history, session and API payloads. |
| `ureq` 3 | Blocking HTTP for YouTube Music, LRCLIB, Last.fm and ListenBrainz. |
| `dirs` | Platform config, cache, state and home directories. |
| `unicode-width` | Measuring display width for CJK text and truncation. |
| `libc` | `flock` and `prctl` on Unix. |
| `discord-rich-presence` | Discord activity updates. |
| `souvlaki` | MPRIS on Linux, Now Playing on macOS, SMTC on Windows. |

The release profile turns on `lto`, `codegen-units = 1` and `strip`, so release builds are slow to link and small to ship.

> [!NOTE]
> `Cargo.toml` contains an empty `[workspace]` table. That keeps cargo from looking for a parent workspace if you check Drift out inside another project.

## Platform notes

**Linux** is the primary platform. Media controls need a running D-Bus session, which every normal desktop session has.

**macOS** works from source or the prebuilt archives. Media controls use the Now Playing center.

**Windows** has no prebuilt binary, so build from source. mpv is reached through a named pipe instead of a Unix socket, and the media controls use the System Media Transport Controls through a hidden window. See [Cross-Platform Notes](ch07-05-cross-platform.md) for what that means when you write code.

**Nix.** The repository's `flake.nix` defines a package that wraps the binary so `mpv` and `yt-dlp` are on its `PATH`. It does not define a development shell. Any shell with `rustc`, `cargo`, `mpv` and `yt-dlp` will do.
