# Discord Rich Presence

`src/integrations/discord.rs` shows the current song in your Discord status. It is off unless `[discord] client_id` is set.

## Design

`Discord::new(&config::Discord)` returns `None` for an empty `client_id`. Otherwise it starts a thread named `discord`, keeps a copy of the config and a `Sender<Msg>`, where `Msg` is `Show(Presence)` or `Clear`.

The main thread calls `update(track, state, position)` every tick. `update` is deliberately cheap and decides *whether to send anything*:

* Local-file songs and anything that is paused or stopped **clear** the presence. (Only if something was shown, so no repeated clears.)
* For a playing song it computes the *start time* as `now - position`. If the same song is already shown and the start time is within 2.5 seconds of what was sent, it returns without sending. That tolerance absorbs jitter, so only real changes (a new song, a seek, a resume) cause an update.
* `build_presence` turns the track into a `Presence` of already rendered text. `details`, `state`, `large_text`, `button_label` and `button_url` are templates run through `render`, which fills `{title}`, `{artist}`, `{artists}`, `{album}`, `{duration}`, `{id}` and `{url}` and leaves unknown placeholders as written. A field that renders empty becomes `None` and is not sent. The `Presence` also carries the cover URL (`https://i.ytimg.com/vi/<id>/mqdefault.jpg`, unless `show_cover` is off), the `StatusDisplayType`, and start and end timestamps, which Discord renders as a progress bar (unless `show_progress` is off).

## The worker

The thread loop waits for a message. When one arrives it keeps reading until the stream is quiet for 750 ms (`SETTLE`), keeping only the **latest** message, so skipping through ten songs sends one update. If no message arrives for 5 seconds (`RETRY`) it tries to connect again, which is how Drift picks up Discord being started after Drift. Text fields are limited to Discord's 2 to 128 characters.

If Discord is not running, nothing is reported to the user; Drift keeps retrying quietly.

## Setup

Create a Discord application, whose name appears after "Listening to", and put its Application ID in `client_id`. See the README or [Appendix D](appendix-04-config.md).
