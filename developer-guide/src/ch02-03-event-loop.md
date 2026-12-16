# The Event Loop

`main.rs` is small enough to read in one sitting. This chapter walks through it from the top.

## Startup

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
fn main() -> ExitCode {
    let cli = Cli::parse();

    if let Some(shell) = cli.completions { /* print script, exit */ }
    if cli.check               { /* verify mpv and yt-dlp, exit */ }
    if cli.lastfm_login        { /* run the Last.fm sign-in, exit */ }
    if cli.lastfm_logout       { /* forget the session, exit */ }

    if setup::needed() { /* run the wizard */ }

    let missing = missing_dependencies(false);
    if !missing.is_empty() { /* explain and exit */ }

    let initial = (!cli.query.is_empty()).then(|| cli.query.join(" "));
    match run(initial) { /* ... */ }
}
```

The CLI is declared with `clap`'s derive API. The four actions (`--check`, `--lastfm-login`, `--lastfm-logout`, `--completions`) are in one `ArgGroup` named `action`, and the positional `QUERY` conflicts with that group, so you cannot mix them. Everything before `run` is ordinary command-line tooling that never starts the TUI.

The order matters:

1. **Informational actions** run and exit before anything touches the terminal.
2. **The setup wizard** runs only if both stdin and stdout are terminals and there is no `config.toml` (or `FIRST_RUN=1` in a debug build).
3. **The dependency check** comes after the wizard, because the wizard's requirements screen can show the user how to install the missing tools.
4. **`run`** starts the player.

## `run`

```rust,ignore
fn run(initial_query: Option<String>) -> Result<()> {
    let (tx, rx) = mpsc::channel::<AppEvent>();
    let mut app = App::new(tx);
    if let Some(q) = initial_query {
        app.run_command(&format!("search {q}"));
    }

    let mut terminal = ratatui::try_init()?;
    if let Ok(picker) = ratatui_image::picker::Picker::from_query_stdio() {
        app.set_image_picker(picker);
    }
    // panic hook, see "Threads and Events"
    let result = event_loop(&mut terminal, &mut app, &rx);
    ratatui::restore();
    app.shutdown();
    result
}
```

Three things to notice:

* `App::new` runs **before** the terminal enters the alternate screen, so any warning it creates (for example "config.toml was invalid") ends up in the status bar rather than being lost.
* The initial search is just the same `:search` command a user could type. There is no special code path.
* The image picker asks the terminal what graphics protocol it supports by writing a query to stdout and reading the reply, so it must run after the terminal is initialised. If the terminal does not answer, `image_picker` stays `None` and the half-block preview is used.

`ratatui::restore()` runs before `app.shutdown()` so that the terminal is back to normal before shutdown hooks run and any message gets printed.

## The loop

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
fn event_loop(
    terminal: &mut DefaultTerminal,
    app: &mut App,
    rx: &mpsc::Receiver<AppEvent>,
) -> Result<()> {
    let mut screen = (app.screen_key(), terminal.size()?);
    let mut shown_sixel = None;
    while !app.should_quit {
        let current = (app.screen_key(), terminal.size()?);
        if current != screen {
            terminal.clear()?;
            screen = current;
            shown_sixel = None;
        }
        terminal.draw(|f| ui::draw(f, app))?;
        shown_sixel = show_sixel(app.sixel.take(), shown_sixel)?;

        if event::poll(Duration::from_millis(100))? {
            if let Event::Key(key) = event::read()? {
                app.on_key(key);
            }
        }
        mpris::pump();
        while let Ok(ev) = rx.try_recv() {
            app.on_event(ev);
        }
        app.on_tick();
    }
    Ok(())
}
```

Each pass does the same six things, in this order:

1. **Detect a screen change.** `screen_key()` returns the mode, view, lyrics-panel flag and layout. If any of them or the terminal size changed, the terminal is cleared. This avoids leftover glyphs from the previous screen, which matters most for images.
2. **Draw** with `ui::draw`. Drawing reads `app` and may update widget state such as scroll offsets.
3. **Show a Sixel image** if the draw produced one. Sixel output cannot go through ratatui's buffer, so `draw` detaches the image (`app.sixel`) and `show_sixel` writes the escape sequence itself, at the right cursor position, only when its fingerprint changed.
4. **Wait for input** for up to 100 ms. This is both the key-read timeout and the loop's heartbeat: with no input the loop still wakes about ten times a second.
5. **Pump and drain.** `mpris::pump()` lets the platform media-control layer process its pending work. Then every queued `AppEvent` is applied.
6. **Tick.** `on_tick` does periodic work.

## What `on_tick` does

<span class="filename">Filename: src/app/lifecycle.rs</span>

```rust,ignore
pub fn on_tick(&mut self) {
    self.tick = self.tick.wrapping_add(1);
    self.load_more();
    self.sync_lyrics();
    self.sync_cover();
    self.sync_mpris();
    self.sync_discord();
    self.sync_scrobbler();
    self.sync_hooks();
    self.check_sleep();
    // open the collection picker once nothing else is being typed
    if self.tick.is_multiple_of(50) {
        // save the session roughly every five seconds
    }
}
```

The `sync_*` methods are how Drift keeps outside systems consistent with its own state without any of them needing to know about each other. Each one compares "what should be true now" with "what I last told the outside", and only sends a change. For example `sync_hooks` remembers the previous `PlayState` and fires `pause`, `resume` or `stop` only when the state moved.

| Method | Keeps this in sync |
| --- | --- |
| `load_more` | Fetches the next result page when the cursor is within 3 rows of the end. |
| `sync_lyrics` | Starts a lyrics fetch when a lyrics view is open and the song changed. |
| `sync_cover` | Starts a cover fetch when a cover view is open. |
| `sync_mpris` | Title, artist, state and position in the system media controls. |
| `sync_discord` | Rich presence. |
| `sync_scrobbler` | Feeds position to the "has this been listened to long enough" tracker. |
| `sync_hooks` | Fires `pause`, `resume` and `stop`. |
| `check_sleep` | Stops playback when the timer expires. |

> [!NOTE]
> The tick is tied to the 100 ms poll, but it also runs right after a key press or an event, so the real rate is "at least ten times a second". Do not use `tick` counts as a clock. Use `Instant`, as the sleep timer and status messages do.

## Shutdown

Pressing `q`, running `:quit`, receiving Ctrl-C, or a media-control "quit" sets `should_quit`. The loop ends and `App::shutdown` runs: it fires the `quit` hook and **waits** for it, forces a session save, then drops the player (which quits mpv), media controls, Discord and the scrobbler. Dropping the scrobbler gives its workers a short moment to send anything still queued.
