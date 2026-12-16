# Downloading Songs

By default Drift **streams**: songs play from the internet and nothing is saved. Sometimes you want a file: for offline listening, for a road trip, or just to keep.

## Download a song

| Press | Downloads |
| --- | --- |
| `D` | The song that is **playing** (works in fullscreen views too) |
| `gd` | The **highlighted** song, without changing what is playing |
| `gD` | **Everything** in the list you are looking at (see below) |

Or use commands: `:download` (current song), `:download selected`, `:download all`. The short form `:dl` works too.

### What `gD` downloads

| You are looking at | `gD` downloads |
| --- | --- |
| An album or a playlist opened in Results | All its songs |
| The Queue | The whole queue |
| An open playlist | All its songs |
| The list of playlists | The highlighted playlist |
| Search results or history | All songs loaded so far |

In an album or playlist **search pop-up**, press `d` to download the entire album. To grab just one song, press `Enter` to open it, highlight the song and press `gd`.

## Where do they go?

To your download folder, `~/Music/drift` by default. Change it in your settings:

```toml
[audio]
download_dir = "~/Music/drift"
```

The folder is created for you. `~` means your home folder. Restart Drift after changing it.

## What you get

* Files named `Artist - Title [id].webm` or `.m4a`, in the best audio quality YouTube offers, in the format YouTube provides.
* **No ffmpeg and no conversion.** Drift keeps the original file.
* Songs you already have aren't downloaded again.

## While it downloads

Downloads run in the background, one batch at a time. A progress indicator shows in the player, and a summary appears when it is done ("Saved 12 songs, 1 failed"). A song that fails doesn't stop the others.

> [!WARNING]
> Keep Drift open until the batch finishes. Quitting stops the download.

## Downloads are separate from the "download first" setting

You may notice a setting called `download = true` under `[audio]`. That is different: it makes Drift fetch each song into a **temporary cache** before playing it. Your permanent downloads from `D`, `gd` and `gD` work no matter how that setting is set, and are never deleted automatically.

## Playing them offline

Everything you download becomes part of your **Local Files** playlist, and plays from your disk wherever it shows up, even without internet. See [Playing Your Own Music Files](local-files.md).
