# Building, Running and Testing

## Daily commands

```console
$ cargo build                      # debug build
$ cargo run                        # start the player
$ cargo run -- "daft punk"         # start with a search
$ cargo run -- --check             # verify mpv and yt-dlp
$ cargo run -- --help
$ cargo test                       # unit and app tests
$ cargo fmt                        # format
$ cargo clippy                     # lints
```

Arguments after `--` go to Drift, not to cargo. The full list of flags is in [Appendix A](appendix-01-cli.md).

## What CI checks

Two GitHub Actions workflows live in `.github/workflows/`:

* **`rust.yml`** runs on every push to `main` and every pull request against it. It builds and tests on `ubuntu-latest`, `macos-latest` and `windows-latest`. A change that only compiles on your machine will fail here.
* **`release.yml`** runs when a tag starting with `v` is pushed. It builds `--release --locked` archives for Linux (x86_64 and ARM) and macOS (Intel and Apple Silicon), writes a `.sha256` next to each one and publishes a release.

The pull request template also asks for a clean `cargo fmt` and `cargo clippy` and for no new warnings from `cargo build`. Run all three before you push:

```console
$ cargo fmt && cargo clippy && cargo build && cargo test
```

## Where the tests live

Drift keeps tests next to the code they cover, in `#[cfg(test)] mod tests` blocks at the bottom of each file. Most modules have a few small unit tests; for example `model.rs` tests clock parsing and artist splitting, `session.rs` tests how bad saved data is repaired, and `local.rs` scans a temporary folder.

Behavior that needs a whole `App` lives in `src/app/tests/mod.rs`, and the panel layout is drawn into a test buffer and checked in `src/ui/tests/`. The [Write an App Test](ch06-08-write-test.md) recipe shows how to add to them.

## Running a single test

```console
$ cargo test artist_splitting          # by name substring
$ cargo test -p drift model::          # by module path
$ cargo test -- --nocapture            # show println! output
```

`DRIFT_DUMP=1 cargo test panel_layout_shows_every_section -- --nocapture` prints the rendered panel layout from one UI test, which is a quick way to see what a rendering change did.

## First-run setup in a debug build

The full-screen setup wizard normally only opens when there is no `config.toml`. In **debug builds only**, setting `FIRST_RUN=1` forces it to open every time, so you can iterate on it without deleting your config:

```console
$ FIRST_RUN=1 cargo run
```

The wizard only runs when stdin and stdout are both terminals.
