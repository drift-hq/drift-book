# Playlists and Liked Songs

Press `gp` to open the **Playlists** tab. You will see:

* **Liked Songs**: always first.
* **Local Files**: only if you use [your own music files](local-files.md).
* Your saved playlists.

Press `l` (or `→`) on a playlist to **open** it and see its songs. `h`, `←` or `Esc` goes back. Press `Enter` instead to **play** it from the first song.

## Liked songs

Press **`f`** on any song to like it. Press `f` again to unlike it.

* A red **♥** shows next to liked songs in every list, in the player bar and in the cover views.
* Liked songs collect in the **Liked Songs** playlist. It works like any other playlist: open it, play it, download it, reorder it with `J` and `K`.
* `f` acts on the highlighted song, or on the playing song if nothing is highlighted.
* `:like` and `:unlike` do exactly what they say and never toggle, so they're safe in scripts.

> [!WARNING]
> Deleting the Liked Songs playlist removes all your likes.

## Making a playlist

### From the queue

```text
:save road trip
```

`:save` will not overwrite an existing playlist. To replace one, use `:save! road trip`. To add to the end of one, use `:append`.

### From a song

Highlight a song and press `G` (the song menu), then `l` ("Add to playlist…"). Pick a playlist, or choose **New playlist…**.

Or type: `:addto road trip`. If the playlist doesn't exist yet, Drift creates it.

### From an album or a search

* `gB` saves the highlighted song's whole **album** as a playlist.
* `:saveresults name` saves the current search results.
* `:savealbum` does the same as `gB`.
* `:import URL` brings in a playlist from YouTube.

## Playing a playlist

* Open the Playlists tab, highlight a playlist and press `Enter`. It plays from the first song, and keeps going down the list. Inside an open playlist, `Enter` plays from the highlighted song.
* Or type `:load road trip`. That **replaces your queue** with the playlist and starts it.
* `:append road trip` adds a playlist to the end of the current queue.

## Editing a playlist

Open it, then:

| Key | Action |
| --- | --- |
| `J` / `K` | Move the song down / up |
| `dd` or `x` | Remove the song |
| `G` | Song menu |

And from the Playlists list:

| Command | Action |
| --- | --- |
| `:rename "old name" "new name"` | Rename |
| `:delpl name` | Delete (asks you to confirm with `y`) |

## Using several windows

If you open Drift in two terminals and edit playlists in both, Drift merges the changes instead of one overwriting the other. If you edit the very same playlist in both at the same moment, the last save wins for that playlist.

## Backing up

Your playlists and likes are in one file, `playlists.json`. Copy it to keep a backup. See [Where Drift Keeps Its Files](ref-files.md).
