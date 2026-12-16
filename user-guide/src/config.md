# The Settings File

Drift keeps its settings in a plain text file called **`config.toml`**. You can change almost anything in it with any text editor.

## Where is it?

| System | Location |
| --- | --- |
| Linux | `~/.config/drift/config.toml` |
| macOS / Windows | Drift's folder in your system's config location (run the setup, or search for `config.toml`) |

If you skipped the first-launch setup, there isn't a file yet. Just create it.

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
layout = 1               # 1 = classic, 2 = panels
```

See [Layouts and Colors](layouts.md) for the color names.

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

The full table of settings is in [All Settings](ref-settings.md).
