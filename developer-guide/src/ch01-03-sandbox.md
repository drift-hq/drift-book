# A Safe Sandbox for Development

A development build reads and writes the same files as the Drift you listen to every day: your playlists, listening history, saved queue and `config.toml`. A bug in a work-in-progress change could corrupt them. Two environment variables point Drift at a scratch location instead:

```console
$ export DRIFT_CONFIG_DIR=/tmp/drift-dev/config
$ export DRIFT_STATE_DIR=/tmp/drift-dev/state
$ cargo run
```

| Variable | Replaces | Holds |
| --- | --- | --- |
| `DRIFT_CONFIG_DIR` | `~/.config` (the `drift` folder is created inside it) | `config.toml`, `playlists.json`, `lastfm.json` |
| `DRIFT_STATE_DIR` | `~/.local/state` (the `drift` folder is created inside it) | `session.json`, `history.json`, scrobble queues, lock files |

Because the sandbox has no `config.toml`, the first-run wizard opens. Press `Esc` on its first screen to skip it and run with defaults, or finish it to get a config you can edit. Drift only writes `config.toml` when none exists, so your edits are never overwritten.

> [!NOTE]
> The playback cache (`<cache dir>/drift/audio`) and the download folder (`audio.download_dir`) are not covered by these variables. Point `download_dir` at a scratch folder in your sandbox `config.toml` if you are working on downloads.

## Useful extras

* **`DRIFT_MPV_ARGS`** adds extra arguments to the mpv command line, split on whitespace. For example `DRIFT_MPV_ARGS="--audio-device=null"` stops audio from playing while you test other things. (`YTM_MPV_ARGS`, from the project's earlier name, still works as a fallback.)
* **Two copies at once.** You can run several Drift windows. Only the first one owns the saved session, so a second sandboxed or unsandboxed copy will not clobber it. See [Persistence](ch03-05-persistence.md).
* **Tests and the sandbox.** The big app test in `src/app/tests/mod.rs` points both variables at a temporary folder before it builds an `App`. Other tests, such as the UI tests, also construct an `App`. If you want to be certain `cargo test` never reads your real files, export the two variables before you run it.

## Looking at what Drift wrote

Everything is plain JSON or TOML, so a sandbox is easy to inspect:

```console
$ ls /tmp/drift-dev/*/drift
$ jq . /tmp/drift-dev/state/drift/session.json
```
