# F - Environment Variables

| Variable | Effect |
| --- | --- |
| `DRIFT_CONFIG_DIR` | Base directory for `config.toml`, `playlists.json` and `lastfm.json`. Drift uses `<value>/drift/`. |
| `DRIFT_STATE_DIR` | Base directory for `session.json`, `history.json`, scrobble queues and lock files. Drift uses `<value>/drift/`. |
| `DRIFT_MPV_ARGS` | Extra arguments for mpv, split on whitespace. `YTM_MPV_ARGS` is accepted as an older name. |
| `FIRST_RUN=1` | **Debug builds only.** Forces the first-run setup to open. |
| `DRIFT_DUMP` | Only read by a UI test. If set, the test prints the rendered layout. |

## Variables Drift sets for hooks

Programs started by [event hooks](appendix-07-hooks.md) receive `DRIFT_EVENT`, `DRIFT_VOLUME`, `DRIFT_POSITION`, `DRIFT_ID`, `DRIFT_TITLE`, `DRIFT_ARTIST`, `DRIFT_ALBUM`, `DRIFT_URL`, `DRIFT_DURATION` and, for `download_finished`, `DRIFT_DIRECTORY`, `DRIFT_SAVED`, `DRIFT_FAILED` and `DRIFT_ERROR`.

## Variables that other tools read

Drift relies on the usual platform variables through the `dirs` crate (`XDG_CONFIG_HOME`, `XDG_STATE_HOME`, `XDG_CACHE_HOME`, `XDG_RUNTIME_DIR`, `HOME`, and Windows known folders) and on `PATH` to find `mpv` and `yt-dlp`.
