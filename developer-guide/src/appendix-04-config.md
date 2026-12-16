# D - config.toml Reference

`config.toml` lives in the config directory (`~/.config/drift/` on Linux). Every section and key is optional; missing ones use the defaults below. Restart Drift after editing. Drift never rewrites an existing file (apart from the one-time legacy migration).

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
| `layout` | `1`, `2` or `3` | `1` | Other values fall back to 1 with a warning. |
| `border` | string | `"plain"` | Border style of the panels in layouts 2 and 3 (and of the list blocks there): `plain`, `rounded`, `double` or `thick`. An unknown name is a parse error. |
| `list_width` | integer | `70` | Layout 2: percent of the width the list takes, 40 to 85. Out of range falls back to 70 with a warning. |
| `lyrics_width` | integer | `40` | Percent of the width the `L` lyrics panel takes, 20 to 60. Out of range falls back to 40 with a warning. |
| `side_panel` | bool | `true` | Layout 2: the lyrics and cover column on the right. |
| `visualizer` | bool | `true` | Layouts 2 and 3: the visualizer. |
| `status_bar` | bool | `true` | Layouts 2 and 3: the bottom status bar. |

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
| `status_display` | string | `"details"` | `name`, `details` or `state`; anything else means `details`. |
| `show_cover` | bool | `true` | Send the cover URL. |
| `show_progress` | bool | `true` | Send start and end timestamps. |
| `button_label` | string | `"Listen Along"` | Truncated to 32 characters. Empty hides the button. |
| `button_url` | string | `"{url}"` | Empty hides the button. |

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
| `event` | string | required | One of the events in [Appendix G](appendix-07-hooks.md). |
| `command` | string | required | Run directly, no shell. A leading `~/` is expanded. |
| `args` | list of strings | `[]` | May contain `{placeholders}`. |
| `timeout` | integer (seconds) | `30` | `0` means no limit. |

## `[keys]`

Maps action names to a key or list of keys. See [Appendix B](appendix-02-keys.md).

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
