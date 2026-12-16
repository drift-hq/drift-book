# Your First Launch

Open a terminal and type:

```console
$ drift
```

The very first time, Drift opens a short **setup screen**. It takes about a minute, and every question has a sensible default, so you can just press `Enter` through it.

## What the setup asks

| Step | What it is for |
| --- | --- |
| **Requirements** | Checks that mpv and yt-dlp are installed and tells you how to fix it if not. |
| **Accent color** | The color of the highlights. You can change it later. |
| **Volume** | Where the volume starts. |
| **Restore session** | Whether Drift should bring back your queue and position next time. A good thing to leave on. |
| **Streaming or downloading** | *Stream* starts songs right away. *Download* saves each song to disk first. Streaming is best for most people. |
| **Download folder** | Where songs you download are kept. |
| **Browser cookies** | Only needed if YouTube later says "Sign in to confirm you're not a bot". You can skip it. |
| **Last.fm** | Optional. See [Last.fm](lastfm.md). |
| **Discord** | Optional. See [Discord Rich Presence](discord.md). |
| **Review** | A summary. Confirm and Drift writes your settings and starts. |

Keys on the setup screen are shown at the bottom. Answers you type go in a box; choices you pick from a list.

> [!NOTE]
> Want to skip it? Press `Esc` on the very first screen. Drift will run with the defaults and won't create a settings file, so the setup will offer itself again next time.

## Where do my answers go?

The setup writes a settings file called `config.toml`. On Linux it is `~/.config/drift/config.toml`, on macOS `~/Library/Application Support/drift/config.toml`, and on Windows `%APPDATA%\drift\config.toml`. You can open it in any text editor later. Drift never rewrites it behind your back, so your own edits and comments are safe. See [The Settings File](config.md).

## Running the setup again

The setup only appears when there is no settings file. To see it again, move your file out of the way:

```console
$ mv ~/.config/drift/config.toml ~/.config/drift/config.toml.old
$ drift
```

On macOS and Windows, rename `config.toml` in the folder listed above, then start Drift.

It also only runs in a real terminal, so it will never get in the way of scripts.

## Starting with a search

You can give Drift something to search for right away:

```console
$ drift "daft punk"
```

Now you are ready for [Your First Five Minutes](first-five-minutes.md).
