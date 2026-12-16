# Where Drift Keeps Its Files

Drift uses three folders, each with a `drift` subfolder inside. The table below shows the Linux paths. On other systems they are:

| Folder | Linux | macOS | Windows |
| --- | --- | --- | --- |
| config | `~/.config/drift/` | `~/Library/Application Support/drift/` | `%APPDATA%\drift\` |
| state | `~/.local/state/drift/` | `~/Library/Application Support/drift/` | `%LOCALAPPDATA%\drift\` |
| cache | `~/.cache/drift/` | `~/Library/Caches/drift/` | `%LOCALAPPDATA%\drift\` |

On Linux, the `XDG_CONFIG_HOME`, `XDG_STATE_HOME` and `XDG_CACHE_HOME` variables are respected. `DRIFT_CONFIG_DIR` and `DRIFT_STATE_DIR` override the config and state folders (see below).

| What | File | Folder |
| --- | --- | --- |
| Settings | `config.toml` | config `~/.config/drift/` |
| Settings backup | `config.toml.bak` | config |
| Playlists and likes | `playlists.json` | config |
| Playlist lock | `playlists.lock` | config |
| Last.fm session | `lastfm.json` | config |
| Saved session | `session.json` | state `~/.local/state/drift/` |
| Session lock | `session.lock` | state |
| Listening history | `history.json` | state |
| Undelivered scrobbles | `lastfm_queue.json`, `listenbrainz_queue.json` | state |
| Playback cache | `audio/<id>.<ext>` | cache `~/.cache/drift/` |
| mpv socket | `drift-<pid>.sock` | runtime dir (or temp) |
| Downloads | `Artist - Title [id].<ext>` | `audio.download_dir` |

Temporary files named `*.tmp` appear briefly during atomic writes. Files that fail to parse are kept as `*.bak`.

Back up `playlists.json` and `history.json` to keep your library and play counts. Everything else can be recreated.

Settings from the older `ytm-tui` folder are moved to `drift` automatically.

## Moving or sandboxing Drift's folders

Two environment variables point Drift somewhere else, which is handy for testing or for keeping everything on a portable drive:

| Variable | Replaces |
| --- | --- |
| `DRIFT_CONFIG_DIR` | The config folder (`config.toml`, playlists, Last.fm session) |
| `DRIFT_STATE_DIR` | The state folder (session, history, scrobble queues) |
| `DRIFT_MPV_ARGS` | Extra options passed to mpv, split on spaces |

```console
$ DRIFT_CONFIG_DIR=/tmp/try DRIFT_STATE_DIR=/tmp/try drift
```
