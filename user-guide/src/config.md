# The Settings File

Drift keeps its settings in a plain text file called **`config.toml`**. You can change almost anything in it with any text editor.

## Where is it?

| System | Location |
| --- | --- |
| Linux | `~/.config/drift/config.toml` (or `$XDG_CONFIG_HOME/drift/` if you set it) |
| macOS | `~/Library/Application Support/drift/config.toml` |
| Windows | `%APPDATA%\drift\config.toml`, usually `C:\Users\<you>\AppData\Roaming\drift\` |

If you skipped the first-launch setup, there isn't a file yet. Just create it, or start from the [complete example](#a-complete-example) below.

## How it works

* **Every setting is optional.** Anything you leave out uses a sensible default. You only write what you want to change.
* **Restart Drift** after editing. Changes aren't picked up while it's running.
* **Drift never rewrites your file.** Your comments and layout are safe.
* **Mistakes are forgiven.** If the file can't be read, Drift renames it to `config.toml.bak`, starts with defaults and tells you why. A bad key in `[keys]` falls back to the default keys.
* Anything after a `#` on a line is a **comment**.

## A guided tour

Here is the file with every section explained in plain language.

### Playback

```toml
[playback]
volume = 80              # starting volume, 0 to 100
shuffle = false          # start with shuffle on?
repeat = "off"           # "off", "all" or "one"
autoplay = false         # keep going into the results after the queue ends
restore_session = true   # bring back your queue and position next time
seek_step = 5.0          # seconds per h / l press
volume_step = 5.0        # volume change per + / - press
```

### Artists

```toml
[artist]
popular_first = false    # when you press ga, list the artist's most popular songs first
```

### Looks

```toml
[ui]
accent = "cyan"          # a color name, or a hex value like "#FF8800"
layout = 1               # 1 = classic, 2 = panels, 3 = dock
border = "plain"         # panel borders in layouts 2 and 3: plain, rounded, double, thick
list_width = 70          # layout 2: percent of the width for the list, 40 to 85
lyrics_width = 40        # percent of the width for the L lyrics panel, 20 to 60
side_panel = true        # layout 2: the lyrics and cover column
visualizer = true        # layouts 2 and 3: the visualizer
status_bar = true        # layouts 2 and 3: the bottom status bar
```

See [Layouts and Colors](layouts.md) for the color names and what each layout setting does.

```toml
[visualizer]
enabled = false                 # true: drive the layout 2 and 3 visualizer with cava
command = "cava"                # the cava program to run
bars = 32                       # how many bars cava computes, 1 to 256
```

See [Layouts and Colors](layouts.md#real-audio-with-cava).

### Streaming and downloading

```toml
[audio]
download = false                # false: stream. true: save each song to a cache first
download_max_minutes = 15       # with download = true, longer songs are still streamed (0 = no limit)
download_dir = "~/Music/drift"  # where songs you download are kept
cookies_from_browser = ""       # e.g. "firefox" or "chrome", see Troubleshooting
stream_client = ""              # advanced: the YouTube client yt-dlp uses
```

**Stream or download first?** Streaming starts instantly and uses no disk space. "Download first" suits slow or unreliable connections: Drift fetches the next song while the current one plays. Either way, your *permanent* downloads (`D`, `gd`, `gD`) always work.

### Your music files

```toml
[local]
enabled = true
dir = ""                        # empty = use download_dir
playlist = "Local Files"        # the playlist's name
recursive = true                # look in subfolders too
prefer_local = true             # play downloaded songs from disk everywhere
extensions = ["opus", "webm", "m4a", "mp3", "flac", "ogg", "wav", "aac", "mka"]
```

See [Playing Your Own Music Files](local-files.md).

### Services

```toml
[discord]
client_id = ""                  # set this to turn on Discord status
details = "{title}"             # text lines accept {title} {artist} {artists} {album} {duration} {id} {url}
state = "{artist}"
large_text = "{album}"          # hover text on the cover
status_display = "details"      # "name", "details" or "state"
show_cover = true
show_progress = true
button_label = "Listen Along"   # empty label or url hides the button
button_url = "{url}"

[lastfm]
api_key = ""                    # set both, then run: drift --lastfm-login
api_secret = ""

[listenbrainz]
token = ""                      # set this to turn on ListenBrainz
```

See [Discord](discord.md), [Last.fm](lastfm.md) and [ListenBrainz](listenbrainz.md).

### Hooks and keys

```toml
[[hooks]]
event = "song_start"
command = "notify-send"
args = ["{title}", "{artist}"]

[keys]
quit = "ctrl+q"
```

See [Running Programs with Hooks](hooks.md) and [Changing Keys](custom-keys.md).

## If you have an old settings file

Drift never adds new sections to an existing file. If you set Drift up a while ago and a feature seems missing, add its section by hand. A missing section simply uses the defaults, so nothing breaks.

## Quick recipes

**Start quieter, with shuffle on:**

```toml
[playback]
volume = 40
shuffle = true
```

**Bigger seek jumps:**

```toml
[playback]
seek_step = 10.0
```

**Pink accent, panel layout:**

```toml
[ui]
accent = "#FF79C6"
layout = 2
```

**Use my existing music folder:**

```toml
[local]
dir = "~/Music"
```

## A complete example

This file sets every option to its default, with a comment on each. Copy it to start your own, then delete the lines you don't change. Lines starting with `#` are switched off.

```toml
# Drift settings. Every line is optional; anything missing uses the default.
# Restart Drift after editing.

[playback]
volume = 80              # starting volume, 0 to 100
shuffle = false          # start with shuffle on
repeat = "off"           # "off", "all" or "one"
autoplay = false         # keep playing the results after the queue ends
restore_session = true   # bring back the queue and position next time
seek_step = 5.0          # seconds per h / l press
volume_step = 5.0        # volume change per + / - press

[artist]
popular_first = false    # ga lists the artist's most popular songs first

[ui]
accent = "cyan"          # color name or "#RRGGBB"
layout = 1               # 1 = classic, 2 = panels, 3 = dock
border = "plain"         # panel borders in layouts 2 and 3: plain, rounded, double, thick
list_width = 70          # layout 2: percent of the width for the list, 40 to 85
lyrics_width = 40        # percent of the width for the L lyrics panel, 20 to 60
side_panel = true        # layout 2: the lyrics and cover column
visualizer = true        # layouts 2 and 3: the visualizer
status_bar = true        # layouts 2 and 3: the bottom status bar

[audio]
download = false                # true: save each song to the cache before playing
download_max_minutes = 15       # longer songs are streamed anyway (0 = no limit)
download_dir = "~/Music/drift"  # where D, gd and gD save songs
cookies_from_browser = ""       # e.g. "firefox", only if YouTube asks you to sign in
stream_client = ""              # advanced: yt-dlp YouTube client, empty = automatic

[local]
enabled = true                  # show the Local Files playlist
dir = ""                        # empty = use download_dir
playlist = "Local Files"        # name in the Playlists tab
recursive = true                # look in subfolders
prefer_local = true             # play songs from disk when you have them
extensions = ["opus", "webm", "m4a", "mp3", "flac", "ogg", "wav", "aac", "mka"]

[discord]
client_id = ""                  # your Discord application id turns on rich presence

[lastfm]
api_key = ""                    # set both, then run: drift --lastfm-login
api_secret = ""

[listenbrainz]
token = ""                      # your ListenBrainz user token

# A desktop notification for every new song:
# [[hooks]]
# event = "song_start"
# command = "notify-send"
# args = ["{title}", "{artist}"]
# timeout = 30                  # seconds, 0 = no limit

# Change keys here, see Changing Keys:
# [keys]
# quit = "ctrl+q"
```

> [!WARNING]
> Once you fill in Last.fm or ListenBrainz keys, keep this file private and don't paste it into bug reports unedited.

The full table of settings is in [All Settings](ref-settings.md).
