# Playing Your Own Music Files

Drift can play music files from a folder on your computer, even with no internet. By default, that folder is where your downloads go, so **everything you download plays offline automatically**.

## What you will see

A playlist called **Local Files** appears in the Playlists tab, right after Liked Songs. It appears once the folder has at least one song. It works like any other playlist for playing, shuffling and queueing. You can't rename, delete or edit it, because it always mirrors the folder.

## Using a different folder

If your music lives somewhere else, point Drift at it in your settings:

```toml
[local]
dir = "~/Music"
```

Restart Drift. Leaving `dir` empty uses your download folder.

## Keeping it up to date

Drift looks through the folder when it starts and after every download batch. If you add or remove files by hand, type **`:scan`**.

## Which files count

Songs ending in `opus`, `webm`, `m4a`, `mp3`, `flac`, `ogg`, `wav`, `aac` or `mka`. You can change the list with `extensions`. Subfolders are included. Hidden files and folders are ignored.

```toml
[local]
extensions = ["mp3", "flac"]
recursive = false      # don't look in subfolders
```

## How names turn into songs

| File name | Artist and title |
| --- | --- |
| `Daft Punk - Get Lucky [dQw4w9WgXcQ].webm` (Drift's own downloads) | From the name. Drift also remembers the YouTube song, so lyrics, cover art, likes and history work. |
| `Daft Punk - Get Lucky.mp3` | Split at the ` - `. |
| `get_lucky.mp3` | Title is the file name, artist is "Unknown". |

> [!TIP]
> Name your files `Artist - Title.ext` and they will look right.

## Offline-first

With `prefer_local = true` (the default), any song you have downloaded plays from disk wherever it appears, in search results, the queue, playlists and history, and Drift doesn't fetch it again. Set it to `false` if you would rather stream those, and only play from disk through the Local Files playlist.

## What works with your own files

Works: playing, lyrics, scrobbling, likes, history and restoring your session.

Doesn't (there's no YouTube song to refer to): cover art from YouTube, Discord status, downloading.

If a file disappears, Drift says so and suggests `:scan`.
