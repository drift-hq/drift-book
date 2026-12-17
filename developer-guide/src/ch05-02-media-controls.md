# Media Controls

`src/integrations/mpris.rs` makes Drift appear in the system's media UI and respond to media keys. Despite the file name (MPRIS is the Linux standard), it covers three platforms through the [souvlaki](https://crates.io/crates/souvlaki) crate:

| Platform | System feature | Notes |
| --- | --- | --- |
| Linux | MPRIS over D-Bus | `playerctl`, Waybar, GNOME and KDE widgets. Named `drift.instance<pid>`. |
| macOS | Now Playing center | |
| Windows | System Media Transport Controls | Needs a window; Drift creates a hidden one. |

## The public surface

<span class="filename">Filename: src/integrations/mpris.rs</span>

```rust,ignore
pub enum Cmd {
    Play, Pause, Toggle, Stop, Next, Prev,
    SeekBy(f64), SeekTo(f64), Quit,
}
```

* `Mpris::new(send)` returns `None` when the platform has no usable session (on Linux, no session bus). The `App` field is an `Option`, so Drift runs fine without it.
* `update(track, state, position)` pushes metadata, playback state and position to the system. It is called each tick from `sync_mpris`, and only sends changes (it remembers the track id, state and whole seconds).
* Incoming events are turned into `Cmd` and forwarded through the same `AppEvent` channel as everything else (`AppEvent::Media(cmd)`), then applied by `on_media` in `src/app/integrations.rs`, which calls the same methods as keys and commands (`toggle_pause`, `next`, `seek`, ...). A media key therefore behaves exactly like pressing the matching key.
* `pump()` is called from the event loop. On **macOS** media key events are only delivered while the main run loop turns, and Drift's own loop never does, so `pump` runs one non-blocking pass of it each iteration. On other platforms it is an empty function.

Because pausing from outside changes mpv's `pause` property, the `Paused` player event keeps `play_state` correct, and `sync_hooks` then fires the `pause` or `resume` hook, which is why those hooks fire for media keys too.

## User guide

The practical setup (Waybar, key bindings, troubleshooting) is in [Appendix H](appendix-08-mpris.md).
