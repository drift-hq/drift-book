# The Queue

The **queue** is your "up next" list. Songs you add go to the end. When the current song finishes, the next queued song plays.

## Adding songs

| Key | What it does |
| --- | --- |
| `a` | Add the highlighted song |
| `A` | Add **all** the songs in the results |
| `P` | **Play all** the results: starts from the highlighted row and carries on down the list |
| `G` then `n` | Play this song **next**, before the others |

Commands: `:add`, `:addall`, `:playall`, and `:add 3` to add row 3.

## Seeing and editing the queue

Press `gq` (or `Tab` until you reach it) to open the **Queue** tab.

| Key | What it does |
| --- | --- |
| `Enter` | Play from this song |
| `dd` or `x` | Remove the song |
| `J` / `K` | Move the song down / up |
| `/` | Filter the queue by typing |
| `:clear` | Empty the queue |

## Queue or list: how it fits together

You may notice that when you press `Enter` on a search result, that song plays *without* being added to your queue, and Drift then carries on down the results. That is on purpose.

Think of it like this:

* **The list** is whatever you were browsing when you pressed `Enter`: search results, an album, a playlist, your history.
* **The queue** is songs you have *chosen to put next*.

When a song finishes, Drift plays the queued songs first, then **returns to the list**.

So you can start a song from a search, press `a` on three other songs while it plays, and they play right after it, and then the results carry on. Nothing is lost.

> [!TIP]
> If you want a fixed set of songs to play in order, add them with `a` or `A`, or type `:load name` to turn a playlist into your queue.

## Queue sidebar

Press `Q` to show the queue next to the other tabs (when your window is wide enough). It is a read-only view; nothing changes if you close it.

## Saving the queue

Turn a good queue into a playlist: `:save name`. See [Playlists and Liked Songs](playlists.md).
