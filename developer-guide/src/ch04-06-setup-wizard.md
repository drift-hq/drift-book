# The First-Run Setup

`src/config/setup/mod.rs` is a complete mini-application: its own terminal initialisation, event loop, state and drawing. It runs before the player exists and returns an `Outcome`.

## When it runs

<span class="filename">Filename: src/config/setup/mod.rs</span>

```rust,ignore
pub fn needed() -> bool {
    if !(io::stdin().is_terminal() && io::stdout().is_terminal()) {
        return false;
    }
    if forced() {
        return true;
    }
    config_path().is_some_and(|path| !path.exists())
}
```

It needs real terminals on both ends, so scripts and pipes never get stuck in a wizard. `forced()` is `FIRST_RUN=1` and only works when `cfg!(debug_assertions)` is true.

## Steps

The wizard is a list of `Step`s grouped into numbered sections for the progress display:

| Section | Steps |
| ---: | --- |
| 0 | Welcome |
| 1 | Requirements (shows whether mpv and yt-dlp were found, with install hints) |
| 2 | Accent color |
| 3 | Volume, restore session |
| 4 | Stream or download, download directory, browser cookies |
| 5 | Last.fm: enable, API key, secret, sign-in choice, authorisation |
| 6 | Discord: enable, application id |
| 7 | Review |

Steps that need typed input (`is_text`) are the volume, directory, Last.fm key and secret, and Discord id. The others are choices built by `choices(step)`. Every question has a default.

## Collecting answers

A single `Answers` struct holds everything. The final step builds a `config.toml` with `Config::render(...)` and writes it with `write_atomic`. `Esc` on the first screen returns an outcome that skips setup: Drift then runs on defaults and **does not create a config file**, so the wizard will offer itself again next time.

## The Last.fm sign-in inside the wizard

Signing in needs a browser round trip (open a URL, allow access, come back). The wizard models that as a background `Task` and an `Auth` state so the screen stays responsive while it waits, using `lastfm::begin_login` and `finish_login`. The same two functions back `drift --lastfm-login`.

## Working on it

* Run `FIRST_RUN=1 cargo run` (debug build) with the [sandbox variables](ch01-03-sandbox.md) set.
* The wizard has its own drawing helpers (`heading`, `wrap`, `tint`, `bold`, `dim`) that duplicate the style of `ui/` rather than importing it, so the two stay independent.
* If you add a config option that new users should be asked about, add a `Step`, extend `Answers`, and update `Config::render` so the written file contains it, with a comment.
