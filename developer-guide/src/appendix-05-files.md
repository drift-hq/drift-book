# E - Files and Directories

Defaults on Linux. macOS and Windows use the platform's own config, cache and local-data folders. `DRIFT_CONFIG_DIR` and `DRIFT_STATE_DIR` override the first two (see [Appendix F](appendix-06-env.md)); Drift adds a `drift` subfolder inside either.

| What | File | Directory | Written by | Module |
| --- | --- | --- | --- | --- |
| Settings | `config.toml` | config `~/.config/drift/` | setup wizard (once), you | `config.rs` |
| Settings backup | `config.toml.bak` | config | Drift, when the file is invalid | `config.rs` |
| Playlists and likes | `playlists.json` | config | Drift | `store.rs` |
| Playlist lock | `playlists.lock` | config | Drift (Unix) | `store.rs` |
| Last.fm session | `lastfm.json` | config | `--lastfm-login` | `lastfm.rs` |
| Saved session | `session.json` | state `~/.local/state/drift/` | Drift | `session.rs` |
| Session lock | `session.lock` | state | Drift (Unix) | `session.rs` |
| Listening history | `history.json` | state | Drift | `history.rs` |
| Undelivered scrobbles | `lastfm_queue.json`, `listenbrainz_queue.json` | state | Drift | `scrobble/` |
| Playback cache | `audio/<id>.<ext>` | cache `~/.cache/drift/` | Drift | `ytdlp.rs` |
| mpv socket | `drift-<pid>.sock` | runtime dir (or temp) | Drift | `media/player.rs` |
| Downloads | `Artist - Title [id].<ext>` | `audio.download_dir` | Drift | `ytdlp.rs` |

Temporary files named `*.tmp` appear briefly during atomic writes. Files that fail to parse are kept as `*.bak`.

Back up `playlists.json` and `history.json` to keep your library and play counts. Everything else can be recreated.

Settings from the older `ytm-tui` folder are moved to `drift` automatically.
