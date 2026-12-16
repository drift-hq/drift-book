# Finding Music

Press `/` and type. That is the whole trick. This chapter shows the rest of what searching can do.

## Searching for songs

1. Press `/`.
2. Type what you want: a song name, an artist, a few lyrics, anything you would type into YouTube Music.
3. Press `Enter`.

Results appear in the **Results** tab, 20 at a time. Scroll down and more load automatically.

You can also search from the shell, so Drift opens already searching:

```console
$ drift "boards of canada"
```

## Songs, albums or playlists

While the search box is open, press `↑` or `↓` to switch what you are looking for: **songs**, **albums** or **playlists**.

* **Albums and playlists** show a list of matches in a pop-up. Press `Enter` on one to open its songs in Results.
* In that pop-up, press `d` to download the entire album or playlist (see [Downloading Songs](downloads.md)).

There are matching commands too: `:album daft punk discovery` and `:playlist lofi beats`.

## Earlier searches

The search box lists your **recent searches**. Press `Ctrl-↑` and `Ctrl-↓` to step through them, so you can repeat a search without typing it again.

## Discovering more

Find a song you like, highlight it, and use these:

| Press | You get |
| --- | --- |
| `ga` | Songs by the **artist**. If the song credits several artists, a small pop-up lets you choose, or press `1` to `9`. |
| `gs` | **Similar songs**: a mix of music like this one. |
| `gb` | The **album** the song is from. |
| `gB` | Saves that album as a **playlist**. |

> [!TIP]
> `gs` is the quickest way to discover music. Press it on a song you love, and start playing from the top of the list.

> [!NOTE]
> `gb` looks albums up by name, so it can occasionally open the wrong one. If it does, search yourself with `:album the name`.

## Importing a playlist

Have a playlist on YouTube or YouTube Music? Copy its web address and type:

```console
:import https://music.youtube.com/playlist?list=...
```

The songs open in Results. Press `:saveresults my playlist` to keep them as a Drift playlist.

## Narrowing a long list

In your **Queue** or **Playlists** tabs, `/` doesn't search YouTube. It **filters** the list you are looking at. Type a few letters, and only matching rows stay. See [Moving Around Like a Vim User](vim-basics.md#filtering-a-list).
