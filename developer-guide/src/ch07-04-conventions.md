# Code Conventions

These conventions are what the existing code does consistently. Following them makes a change read like it belongs.

## Formatting and lints

Use `cargo fmt` with the default configuration and keep `cargo clippy` and `cargo build` free of warnings. The pull request checklist requires it.

## Architecture rules

1. **Only the main thread touches `App`.** Background work reports through `AppEvent`. See [Threads and Events](ch02-02-threads-and-events.md).
2. **Tag asynchronous requests** and ignore stale answers.
3. **Leaf modules do not know `App`.** `player`, `ytmusic`, `store`, `lyrics`, `cover` and friends take plain arguments and return plain values.
4. **`ui/` reads state, it does not change it** (apart from widget state).
5. **Slow means a thread.** Anything that does I/O or spawns a process must not run in `on_key`, `on_event` or `draw`.

## Errors

* Functions used by background threads return `Result<T, String>` with a message a user can read, because the string is forwarded to the status bar as is.
* Elsewhere use `anyhow::Result` and add context (`with_context`).
* Loaders return `(value, Option<String>)`: a usable value plus a warning. A damaged file must never prevent startup.
* Show errors with `app.error(...)` and ordinary feedback with `app.info(...)`. Errors stay on screen twice as long.

## Safety with data

* Write files with `store::write_atomic`.
* Validate ids with `is_valid_id` before they reach a file name or a command line.
* Never build a shell command from user data. Use `Command::arg` and `Command::args`. Hooks run without a shell on purpose.
* Quarantine unreadable files by renaming them to `.bak`, never delete them.
* Give every subprocess and request a timeout.
* New fields in saved structs need `#[serde(default)]`.

## Text and terminals

* Measure display width with `unicode-width` (`cell_width`, `truncate_cells`), not `len()`.
* Do not rely on terminal features without a fallback. Cover art has a half-block fallback; lyrics views have size limits.
* Keep the selected-row style: accent text and a bar, no filled background.

## Platform code

Keep `cfg` blocks out of general code. Put per-OS shims in `src/sys.rs` (or a small private module like `ipc` in `media/player.rs`). See [Cross-Platform Notes](ch07-05-cross-platform.md).

## Tests

Test outcomes, not trivia. Put pure logic in functions that need no `App` so it can be tested without one. See [Write an App Test](ch06-08-write-test.md).

## Comments

The code uses comments to explain *why* (a platform quirk, a protocol detail, a subtle ordering) rather than to restate what the next line does. Match that: if you need a comment to explain what code does, consider renaming or splitting the code first.

## Keep the docs in step

A change that adds a key, command, setting, event or file is not finished until the in-app help, `README.md`, `CHANGELOG.md` (under `[Unreleased]`) and the relevant page here are updated.
