# All Settings

`config.toml` lives in the config directory: `~/.config/drift/` on Linux, `~/Library/Application Support/drift/` on macOS and `%APPDATA%\drift\` on Windows (see [Where Drift Keeps Its Files](ref-files.md)). Every section and key is optional; missing ones use the defaults below. Restart Drift after editing. Drift never rewrites your file. See [The Settings File](config.md) for a friendlier walk-through.

An invalid file is renamed to `config.toml.bak` and defaults are used.

## `[playback]`

| Key | Type | Default | Notes |
| --- | --- | --- | --- |
| `volume` | integer | `80` | Clamped to 100. |
| `shuffle` | bool | `false` | |
| `repeat` | `"off"`, `"all"`, `"one"` | `"off"` | |
| `autoplay` | bool | `false` | Continue into the results list when the queue ends. |
| `restore_session` | bool | `true` | Restore queue and position at start. |
| `seek_step` | number (seconds) | `5.0` | Must be above 0. |
| `volume_step` | number | `5.0` | Above 0, at most 100. |

## `[artist]`

| Key | Type | Default | Notes |
| --- | --- | --- | --- |
| `popular_first` | bool | `false` | List an artist's most popular songs first. |

## `[ui]`

| Key | Type | Default | Notes |
| --- | --- | --- | --- |
| `accent` | string | `"cyan"` | A color name or `"#RRGGBB"`. Names: `black`, `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`, `gray`, `dark-gray`, `light-red`, `light-green`, `light-yellow`, `light-blue`, `light-magenta`, `light-cyan`, `white`. |
| `layout` | `1` or `2` | `1` | Other values fall back to 1 with a warning. |

## `[audio]`

| Key | Type | Default | Notes |
| --- | --- | --- | --- |
| `download` | bool | `false` | `false` streams; `true` downloads to the cache before playing. |
| `download_max_minutes` | integer | `15` | With `download = true`, longer (or unknown-length) songs are streamed. `0` means no limit. |
| `download_dir` | string | `"~/Music/drift"` | Where permanent downloads go. `~` expands; relative paths resolve from the current directory. |
| `cookies_from_browser` | string | `""` | Passed to yt-dlp as `--cookies-from-browser`, for example `"firefox"`. |
| `stream_client` | string | `""` | yt-dlp YouTube client for streaming, for example `"android_vr"`. Empty uses `visionos`, then the default client. |

## `[local]`

| Key | Type | Default | Notes |
| --- | --- | --- | --- |
| `enabled` | bool | `true` | |
| `dir` | string | `""` | Empty means `audio.download_dir`. |
| `playlist` | string | `"Local Files"` | Name shown in the Playlists tab. |
| `recursive` | bool | `true` | |
| `prefer_local` | bool | `true` | Play from disk when a song is in the folder. |
| `extensions` | list of strings | `opus webm m4a mp3 flac ogg wav aac mka` | Case-insensitive; a leading dot is allowed. |

## `[discord]`

| Key | Type | Default | Notes |
| --- | --- | --- | --- |
| `client_id` | string | `""` | Discord application id. Empty disables rich presence. |
| `details` | string | `"{title}"` | First line. Accepts `{title}`, `{artist}`, `{artists}`, `{album}`, `{duration}`, `{id}`, `{url}`. |
| `state` | string | `"{artist}"` | Second line. Same placeholders. |
| `large_text` | string | `"{album}"` | Hover text on the cover. Same placeholders. |
| `status_display` | string | `"details"` | Which line follows "Listening to": `name`, `details` or `state`. |
| `show_cover` | bool | `true` | Show the cover art. |
| `show_progress` | bool | `true` | Show the progress bar and elapsed time. |
| `button_label` | string | `"Listen Along"` | Button text, up to 32 characters. Empty hides the button. |
| `button_url` | string | `"{url}"` | Button link. Empty hides the button. |

## `[lastfm]`

| Key | Type | Default | Notes |
| --- | --- | --- | --- |
| `api_key` | string | `""` | Both keys are needed. Then run `drift --lastfm-login`. |
| `api_secret` | string | `""` | Keep the file private. |

## `[listenbrainz]`

| Key | Type | Default | Notes |
| --- | --- | --- | --- |
| `token` | string | `""` | Your user token. Empty disables. |

## `[[hooks]]` (repeatable)

| Key | Type | Default | Notes |
| --- | --- | --- | --- |
| `event` | string | required | One of the events in [Hooks Reference](ref-hooks.md). |
| `command` | string | required | Run directly, no shell. A leading `~/` is expanded. |
| `args` | list of strings | `[]` | May contain `{placeholders}`. |
| `timeout` | integer (seconds) | `30` | `0` means no limit. |

## `[keys]`

Maps action names to a key or list of keys. See [All Keys](ref-keys.md).

```toml
[keys]
quit = "ctrl+q"
move_down = ["j", "down", "ctrl+n"]
shuffle = []          # unbind
```

## Full example

```toml
[playback]
volume = 80
shuffle = false
repeat = "off"
autoplay = false
restore_session = true
seek_step = 5.0
volume_step = 5.0

[ui]
accent = "cyan"
layout = 1

[visualizer]
enabled = false
command = "cava"
bars = 32

[audio]
download = false
download_max_minutes = 15
download_dir = "~/Music/drift"

[local]
enabled = true
playlist = "Local Files"

[[hooks]]
event = "song_start"
command = "notify-send"
args = ["{title}", "{artist}"]
```
