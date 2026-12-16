# Layouts and Colors

## Three layouts

Drift can arrange itself in three ways.

| | Layout 1 (classic) | Layout 2 (panels) | Layout 3 (dock) |
| --- | --- | --- | --- |
| Looks like | Tabs, a list, a player bar | A grid of thin bordered panels | A full-screen list with a wide "now playing" band along the bottom |
| Shows | The list, plus an optional side panel for the queue (`Q`) or lyrics (`L`) | Player, tabs, list, lyrics, cover art and a visualizer all at once | Tabs, the list, then cover art, progress, controls and a visualizer in the band |
| Best for | Small windows, simple look | Big windows, "now playing" feel | Long lists with a big cover on show |

### Switching

* Press **`Ctrl-L`** to cycle through the layouts: 1, then 2, then 3, then back to 1.
* Or type `:layout 1`, `:layout 2`, `:layout 3`, or just `:layout` to cycle.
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

> [!NOTE]
> This layout is inspired by [rmpc](https://github.com/mierak/rmpc).

### What Layout 3 shows

Layout 3 gives the whole screen to the list and docks a band along the bottom:

* The **tabs** and the **list** of the open tab, full width.
* A **band** with the cover art on the left, then the title, artist, progress bar and a controls line (play state, shuffle, repeat, sleep timer, volume). The visualizer sits on the right.
* The same **status bar** as Layout 2.

The band needs a window at least 60 characters wide and 22 rows tall, and the visualizer needs 90 columns. In smaller windows the band is replaced by the Layout 2 player bar above the list.

Press `L` for a lyrics panel on the right of the list (about 70 characters of width needed). In Layouts 2 and 3 it works like in Layout 1, so in Layout 2 it only matters in windows too narrow for the lyrics column.

### Tuning the layouts

These settings go under `[ui]` in your settings file. They are all optional.

```toml
[ui]
border = "plain"       # plain, rounded, double or thick
list_width = 70        # Layout 2: percent of the width for the list (40 to 85)
lyrics_width = 40      # percent of the width for the L lyrics panel (20 to 60)
side_panel = true      # Layout 2: the lyrics and cover column on the right
visualizer = true      # Layouts 2 and 3: the visualizer
status_bar = true      # Layouts 2 and 3: the bottom status bar
```

| Setting | What it does |
| --- | --- |
| `border` | The border style of the panels in Layouts 2 and 3, including the list. Layout 1 always uses plain borders. |
| `list_width` | How much of the width the list takes in Layout 2. The lyrics and cover column gets the rest. |
| `lyrics_width` | How much of the width the `L` lyrics panel takes. |
| `side_panel` | Set to `false` to hide the lyrics and cover column in Layout 2, so the list takes the full width. |
| `visualizer` | Set to `false` to hide the visualizer in Layouts 2 and 3. |
| `status_bar` | Set to `false` to hide the bottom status bar in Layouts 2 and 3. |

A number outside its range falls back to the default, and Drift shows a warning. A wrong `border` name is a settings error, like any other wrong value.

### Real audio with cava

Install [cava](https://github.com/karlstav/cava) and set this in `config.toml`:

```toml
[visualizer]
enabled = true
```

Drift then starts cava itself, with a generated `cava.conf` in its config folder, and draws cava's levels instead of the animation. `command` names the cava program and `bars` (1 to 256) sets how many bars it computes. The panel scales them to fit.

cava listens to your system audio, so the bars also react to other programs, not only Drift. If cava is missing or stops, Drift shows a message and goes back to the animation.

The fullscreen lyrics views (`F`) look the same in every layout. `Q` only applies to Layout 1.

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
