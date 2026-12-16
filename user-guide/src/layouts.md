# Layouts and Colors

## Two layouts

Drift can arrange itself in two ways.

| | Layout 1 (classic) | Layout 2 (panels) |
| --- | --- | --- |
| Looks like | Tabs, a list, a player bar | A grid of thin bordered panels |
| Shows | The list, plus an optional side panel for the queue (`Q`) or lyrics (`L`) | Player, tabs, list, lyrics, cover art and a visualizer all at once |
| Best for | Small windows, simple look | Big windows, "now playing" feel |

### Switching

* Press **`Ctrl-L`** to switch back and forth.
* Or type `:layout 1`, `:layout 2`, or just `:layout` to toggle.
* To *start* in a layout, set it in your settings: `layout = 2` under `[ui]`. See [The Settings File](config.md).

Switching while Drift is running lasts until you quit.

### What Layout 2 shows

* A **player panel** on top: state and elapsed time on the left, the song and artist in the middle, a volume bar on the right. Its bottom border is the progress bar.
* The **tabs**, centered.
* The **list** on the left (about 70% of the width) with Artist, Title, Album and Time.
* **Lyrics** and **cover art** stacked on the right (about 30%).
* A **visualizer** under the list: a little animation that follows play and pause. It does not analyze your audio unless you turn on [cava](#real-audio-with-cava).
* A **status bar** at the bottom: the mode, a small indicator (spinner, pending keys or play state), messages, and how many songs and how long the current list is.

If your window is narrower than about 90 characters, the right column is dropped. If it is shorter than about 18 rows, the visualizer is dropped.

### Real audio with cava

Install [cava](https://github.com/karlstav/cava) and set this in `config.toml`:

```toml
[visualizer]
enabled = true
```

Drift then starts cava itself, with a generated `cava.conf` in its config folder, and draws cava's levels instead of the animation. `command` names the cava program and `bars` (1 to 256) sets how many bars it computes. The panel scales them to fit.

cava listens to your system audio, so the bars also react to other programs, not only Drift. If cava is missing or stops, Drift shows a message and goes back to the animation.

> [!NOTE]
> This layout is inspired by [rmpc](https://github.com/mierak/rmpc).

The fullscreen lyrics views (`F`) look the same in both layouts. `Q` and `L` only apply to Layout 1.

## Accent color

The highlight color (selected row bar, progress bar, titles) is called the **accent**. Change it in your settings:

```toml
[ui]
accent = "cyan"
```

You can use a **name**:

`black`, `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`, `gray`, `dark-gray`, `light-red`, `light-green`, `light-yellow`, `light-blue`, `light-magenta`, `light-cyan`, `white`

or a **hex color** like `"#FF8800"`. Restart Drift to see the change.

Drift uses your terminal's own colors for everything else, so it matches your theme automatically.

## Wide characters

Songs with Japanese, Chinese, Korean or emoji in their names line up properly. Drift measures how wide each character is, so columns stay neat.
