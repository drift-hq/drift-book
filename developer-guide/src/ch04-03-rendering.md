# Rendering with ratatui

All drawing is in `src/ui/`. `mod.rs` holds the entry point, the shared styles and the overlay routing, and every other file draws one area (see [Project Layout](ch01-04-project-layout.md)). It is one entry point plus many small `draw_*` functions.

## Immediate mode

ratatui is an *immediate mode* library. Every frame, `terminal.draw` gives you a `Frame` and you describe the **whole** screen from scratch. ratatui compares the new buffer to the previous one and only sends the cells that changed. There is no widget tree to update and nothing to "invalidate".

Drift's drawing code therefore follows a simple discipline:

> `ui::draw(f, app)` is a function of `App`. It must not start work, send events or change playback. It may update the widget state it owns: table scroll offsets, the cover protocol and the Sixel image.

## The entry point

<span class="filename">Filename: src/ui/mod.rs</span>

```rust,ignore
pub fn draw(f: &mut Frame, app: &mut App) {
    app.sixel = None;
    let area = f.area();
    if app.panel_layout() {
        if app.layout == 3 {
            draw_dock(f, app, area);
        } else {
            draw_panels(f, app, area);
        }
        draw_overlays(f, app, area);
        return;
    }
    let artwork_mode = app.mode.shows_cover();
    let [top, body, playing] = Layout::vertical([
        Constraint::Length(1),
        Constraint::Min(3),
        Constraint::Length(4),
    ])
    .areas(area);
    // ...
}
```

`draw` chooses between three structures: layout 1 draws inline, layouts 2 and 3 are `draw_panels` and `draw_dock`.

### Layout 1 (classic)

```text
┌──────────────────────────────────────────────┐
│ Results  Queue  Playlists  Recent  Most      │  1 row  (draw_tabs)
├────────────────────────────┬─────────────────┤
│                            │ queue sidebar   │
│ list of songs              │  or lyrics      │  fills the rest
│                            │                 │
├────────────────────────────┴─────────────────┤
│ ▶ Title — Artist       1:20 ━━━━━━──── 3:45  │  4 rows (draw_now_playing)
└──────────────────────────────────────────────┘
```

The side column is chosen by width:

* if the lyrics panel is on and the body is at least **70** columns wide: lyrics take 40%;
* otherwise, on Results, Recently Played and Most Played, if the body is at least **100** columns wide and the sidebar is on: a 32-column queue sidebar;
* otherwise the list takes everything.

### Layout 2 (panels)

`draw_panels` builds a grid: a 3-row player panel (its bottom border *is* the progress bar), a 1-row tab strip, a body, and a 1-row footer.

* The body splits 70% / 30% only when it is at least **90** columns wide. The right column holds lyrics and cover art.
* A spectrum visualizer appears under the list when the body is at least **18** rows tall, with a height of a quarter of the body, clamped to 5 to 9 rows.

By default the visualizer is an animation driven by the tick counter (`wave(tick, i)`); it does not analyse audio. When `[visualizer] enabled` is on and `App::cava_levels()` returns levels, `draw_visualizer` uses them instead: bar `i` reads `levels[i * levels.len() / bars]`, so any `visualizer.bars` value fits any panel width. `cava.rs` owns the cava child process and a reader thread that keeps the latest frame; `sync_cava` runs every tick and drops a dead process with an error message, which brings the animation back.

### Layout 3 (dock)

`draw_dock` gives the list the whole screen and docks a band along the bottom: a 1-row tab strip, the list, a 9-row band and the same 1-row footer as layout 2.

* The band is drawn only when the window is at least **60** columns wide and **22** rows tall. Otherwise the layout 2 player panel (`draw_panel_player`) is drawn above the list, if the list area is at least 8 rows tall.
* `draw_dock_band` puts the cover on the left, then the title, artist, progress bar and `dock_controls` in the middle. The visualizer gets its own box on the right when the band is at least **90** columns wide.
* `split_lyrics_panel` is shared with layout 2. It takes the `L` panel off the right of the list when it is on and the area is at least **70** columns wide.

### Layout options

`[ui]` settings are copied into `App::ui` (a `config::Ui`), so the draw code reads them as `app.ui.*`:

| Field | Used by |
| --- | --- |
| `border` | `border_type` and `panel_block` for every panel block in layouts 2 and 3. `list_border` returns the same type for the list, history, playlist and preview blocks, but `Plain` in layout 1. |
| `list_width` | `draw_panels`: the list gets this percentage and the side column gets the rest. |
| `lyrics_width` | `split_lyrics_panel` and the layout 1 lyrics panel. |
| `side_panel` | `draw_panels`: when false the 70/30 split is skipped. |
| `visualizer` | `draw_panels` (height 0) and `draw_dock_band` (no visualizer box). |
| `status_bar` | `draw_panels` and `draw_dock`: the footer gets height 0 and `draw_panel_footer` is skipped. |

`Ui::sanitize` checks `layout`, `list_width` and `lyrics_width` and returns one warning that lists every value it reset. A new option that changes how blocks are drawn should go through `border_type` or `panel_block` instead of calling `Block::bordered()` directly, or the `border` setting will miss it.

### Fullscreen lyrics modes

When `app.mode.is_lyrics()`, `draw` skips the list and uses `draw_lyrics`, `draw_lyrics_artwork`, `draw_lyrics_stage` or `draw_lyrics_card` for the body. The cover-showing modes also hide the player bar. See [Lyrics and Cover Art](ch04-05-lyrics-cover.md).

### Overlays

After the main layout, `draw_overlays` draws popups on top depending on `mode`: the command palette, delete confirmation, song menu, help, artist picker, collection picker and track info. They use `Clear` to erase what is underneath and `popup_rect` to size and center themselves. Transient messages come from `draw_toast`.

## Style conventions

`ui/mod.rs` begins with a handful of style helpers so that the look stays consistent:

| Helper | Style |
| --- | --- |
| `selected_style(accent)` | Accent-colored bold text. |
| `CURSOR` (`▎`) | A bar drawn at the start of the selected row. |
| `liked_style()` | Red, for the `♥`. |
| `header_style()` | Bold yellow, for table headers. |
| `dim()` | Dark gray, for secondary text. |

The selected row is marked by **text color and a leading bar, not by a filled background**. That is a deliberate look. The one place a background is used is the current lyric line in the fullscreen lyrics views (`LYRIC_HIGHLIGHT_BG`), and a test asserts that the side-panel lyrics have none. Keep the convention when you add widgets.

The accent comes from `config.ui.accent` and is passed to anything that needs it (`app.accent`).
The other `[ui]` options are on `app.ui`.

## Tables and rows

Lists are ratatui `Table`s. `track_rows` builds the rows for a slice of tracks, marking the playing song and showing a `♥` for liked ones; `track_table` adds the header and column widths; `render_rows` renders only the visible window using the view's `TableState`.

Selection state lives in `App`, not in `ui/`: `app.states[view.idx()]` is a `TableState` per view, and `pl_state` is for an open playlist. The selection helpers in `src/app/selection.rs` (`selected`, `set_selected`, `move_sel`, `select_position`) are the only code that changes them, so cursor rules (clamping, filter-aware movement) are in one place.

## Width, not length

Terminals count **cells**, not characters. CJK characters take two cells and some symbols take zero. `ui/cover.rs` uses `unicode-width` through `cell_width` and `truncate_cells`, which cuts text to fit a width and appends `…`:

```rust,ignore
assert_eq!(truncate_cells("abcdef", 4), "abc…");
let t = truncate_cells("日本語のタイトル", 7);
assert_eq!(t, "日本語…");
```

Never use `str::len` or `chars().count()` to size text for display. There are tests for wide text in the panel layout.

## Showing images

Real images need a terminal graphics protocol. The mechanism is:

1. `main.rs` asks the terminal what it supports (`Picker::from_query_stdio`) and stores the picker if the protocol is Kitty, iTerm2 or Sixel (`cover::supports_protocol`).
2. When a cover arrives, `AppEvent::Cover` builds a `StatefulProtocol` from the decoded image. Without a picker it builds a small half-block thumbnail instead.
3. `draw_cover_art` renders the `StatefulImage` fitted and centered in its box.
4. **Sixel is special.** It is a block of escape codes that ratatui's cell buffer cannot hold safely, so `detach_sixel` finds the cell carrying the escape sequence, replaces it with a space, marks the cell as skipped for diffing and stores the data in `app.sixel`. The event loop then writes that data with cursor movement after the frame, and only when its fingerprint changed.

That is why `app.sixel` is cleared at the start of every `draw`, and why `screen_key()` changes force a `terminal.clear()`.

## Testing drawing

Tests render into a `TestBackend` and then read the buffer back as strings. `panel_layout_shows_every_section` renders layout 2 and asserts that specific rows contain the progress time, the title, the column headers and a playing marker. Small pure helpers like `lyric_rows` and `truncate_cells` are tested directly.

## Where the help text lives

The help screen is data: `HELP_START`, `HELP_NAV`, `HELP_PLAY`, `HELP_LIBRARY`, `HELP_MENU` and `HELP_CMDS` are static tables of `(key, description)` pairs grouped into `HELP_PAGES`. Rows whose description is `"#"` are section headings. When you add or change a key or command, update the help table too.
