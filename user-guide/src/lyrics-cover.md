# Lyrics and Cover Art

## Lyrics

Press **`L`** to open a lyrics panel next to your list. It needs a terminal at least about 70 characters wide. Press `L` again to close it.

Lyrics come from [LRCLIB](https://lrclib.net), a free lyrics database. Drift only looks them up while a lyrics view is open, and it only needs the internet for that moment.

* When **timed lyrics** exist, the line being sung is highlighted and it fills in as the singer goes. Nearby lines fade with distance.
* When there are only **plain lyrics**, you get ordinary text. Scroll it with `j` and `k`.
* When nothing is found, you see "No lyrics".

## Fullscreen views

Press **`F`** to go fullscreen. Each press moves to the next view, and after the last one you return to the normal player:

| Press `F`… | You get |
| --- | --- |
| once | **Lyrics only**, big and easy to read. |
| twice | **Cover art and lyrics**: the cover, title, artist, album and a progress bar on the left, lyrics on the right. |
| three times | **Stage view**: a centered "now playing poster" with the cover on top and a few lyric lines under it. |
| four times | **Card view**: a wide card with the cover on the left and the details and lyrics next to it. |
| five times | Back to the normal player. |

`Esc`, `q` or `L` close any fullscreen view straight away.

On small windows Drift adapts. The cover is dropped first, then the lyrics window shrinks. The card view switches to the stage view when the window is smaller than about 65 by 15.

### Keys that still work fullscreen

You don't have to leave to control playback:

| Key | Action |
| --- | --- |
| `Space` | Pause / resume |
| `h` `l` or `←` `→` | Seek |
| `n` / `N` | Next / previous song |
| `+` / `-` | Volume |
| `s` / `r` | Shuffle / repeat |
| `f` | Like the playing song |
| `D` | Download the playing song |
| `j` / `k` | Scroll plain lyrics |

## Cover art

Covers come from YouTube thumbnails, and are only downloaded when you open a view that shows them. Drift trims black bars and fits the image into a square.

How it looks depends on your terminal:

* **Kitty, iTerm2, WezTerm and other terminals with graphics support** (Kitty, iTerm2 or Sixel protocols) show the real image.
* **Every other terminal** shows a colored block preview, a rough but recognizable version.

> [!TIP]
> If your cover looks blocky and you expected a crisp image, your terminal probably doesn't support a graphics protocol, or doesn't report it to Drift. See [Troubleshooting](troubleshooting.md#cover-art-looks-blocky-or-is-missing).

## Lyrics and the second layout

In [Layout 2](layouts.md), lyrics and cover art are always visible in the right-hand column (when your window is wide enough), so you don't need `L`.
