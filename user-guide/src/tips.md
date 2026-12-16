# Tips and Tricks

## Faster listening

* **Start from the shell.** `drift "lofi hip hop"` opens straight to a search.
* **`gs` for discovery.** Find one song you like, press `gs`, and play from the top.
* **`P` to play everything.** After a search, `P` plays all the results from the highlighted row.
* **`G` to learn.** The song menu lists everything possible, with hotkeys.
* **`5j`, `10k`.** Counts let you fly through long lists.

## Keep your library tidy

* **Back up** `playlists.json` and `history.json`. They are your whole library. See [Where Drift Keeps Its Files](ref-files.md).
* **Save a good queue** right away with `:save name`. `:save!` overwrites.
* **Like things** with `f` as you go. Your Liked Songs playlist becomes a great shuffle source: `:load Liked Songs` and press `s`.

## Go offline

1. Open a playlist, press `gD` to download it all.
2. Put the laptop in airplane mode.
3. Open **Local Files** (`gp`) and play. Everything you downloaded plays from disk.

## Nice setups

* **Bedtime:** `:sleep 30` then `:vol 30`.
* **Learning a song:** `:speed 0.75` slows it down. `:speed reset` restores normal speed.
* **Karaoke night:** press `F` twice for cover art and lyrics, fullscreen.
* **Work focus:** put on a long mix and set repeat to all with `r`.

## Several windows

You can run Drift in more than one terminal. Only the **first** window saves and restores your session. Playlists and play counts from different windows are merged safely.

## A calmer terminal

* Close the queue sidebar with `Q` if your window feels crowded.
* Use Layout 1 on small windows, Layout 2 when you have room.
* The accent color is the quickest way to make Drift feel like yours.

## Desktop integration

Combine [hooks](hooks.md) with [media keys](media-keys.md): a hook can show a notification for every new song, while your media keys control playback.

## Keep yt-dlp fresh

YouTube changes its pages often. If songs stop playing, update yt-dlp before anything else:

```console
$ pipx upgrade yt-dlp        # or: yt-dlp -U, or your package manager
```
