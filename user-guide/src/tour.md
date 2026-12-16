# A Tour of the Screen

Drift has two looks, called **layouts**. You start in Layout 1, the classic one.

## Layout 1: the classic

The pictures in this chapter are sketches to show where things are, not exact screenshots.

```text
┌ Results ─ Queue ─ Playlists ─ Recent ─ Most Played ──────────────┐
│                                                                  │
│   Title                       Artist               Time          │
│ ▎ Get Lucky                   Daft Punk            6:09          │
│   One More Time               Daft Punk            5:20          │
│   Instant Crush               Daft Punk            5:37          │
│                                                                  │
│                                                                  │
├──────────────────────────────────────────────────────────────────┤
│ ▶ Get Lucky — Daft Punk  ♥       1:12 ━━━━━━━━────── 6:09        │
│   vol 80   shuffle off   repeat off                              │
└──────────────────────────────────────────────────────────────────┘
```

* **The tabs** (top) are the five *views*.
* **The list** (middle) shows songs. The one with the bar `▎` is the highlighted row.
* **The player bar** (bottom) shows the playing song, a ♥ if you liked it, the progress and your settings.

### The five views

| View | Jump with | What it shows |
| --- | --- | --- |
| **Results** | `gr` | Search results, or the songs of an artist, album or playlist you opened. |
| **Queue** | `gq` | The songs coming up. |
| **Playlists** | `gp` | Liked Songs, Local Files (if you use it) and your saved playlists. |
| **Recently Played** | `gh` | What you listened to lately, newest first. |
| **Most Played** | `gm` | Your songs ranked by how often you played them. |

Press `Tab` to go to the next view and `Shift-Tab` to go back.

### Side panels

* Press `Q` to show or hide a **queue sidebar** on the right (it appears when your window is at least 100 characters wide).
* Press `L` to show **lyrics** in a side panel (needs about 70 characters of width).

## Layout 2: panels

Press `Ctrl-L` (or type `:layout 2`) to try the grid layout. It shows everything at once, in neat bordered boxes:

```text
┌──────────────────────────────────────────────────────────────────┐
│ ▶ 1:12      Get Lucky — Daft Punk  ♥                 vol ▮▮▮▮▮▯  │
╞━━━━━━━━━━━━━━━━━━━━━━━━━━━════════════════════════════════════════╡
│                  Results  Queue  Playlists  …                    │
├────────────────────────────────────────┬─────────────────────────┤
│ Artist     Title          Album   Time │  synced lyrics          │
│ Daft Punk  Get Lucky      RAM     6:09 │   …                     │
│ Daft Punk  One More Time  Disc…   5:20 │  ┌───────────────┐      │
│                                        │  │  cover art    │      │
│  ▂▃▅▇▅▃▂ (visualizer)                  │  └───────────────┘      │
├────────────────────────────────────────┴─────────────────────────┤
│ NORMAL            ● playing      12 songs · 48 min               │
└──────────────────────────────────────────────────────────────────┘
```

The right column (lyrics and cover) needs a window at least 90 characters wide. The visualizer needs about 18 rows. Smaller windows just leave them out. See [Layouts and Colors](layouts.md) for details.

## The status line

Short messages appear at the bottom: "Added to queue", "Search failed", and so on. Good news disappears after a few seconds; errors stay a bit longer.

## The pop-up windows

Some features open a small window on top:

* `?` the **help**;
* `G` the **song menu**;
* `:` the **command line**, with a list of matching commands;
* `ga` an **artist picker** when a song has several artists;
* searching albums or playlists shows a **picker** of results.

`Esc` closes any of them.

## Which song does a key act on?

Most keys act on the **highlighted** row. If you press `f` while looking at the list of playlists, where there is no highlighted song, it acts on the song that is **playing**. In fullscreen lyrics and cover views, `f` and `D` always act on the playing song.
