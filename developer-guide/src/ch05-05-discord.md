# Discord Rich Presence

`src/discord.rs` shows the current song in your Discord status. It is off unless `[discord] client_id` is set.

## Design

`Discord::new(client_id)` returns `None` for an empty id. Otherwise it starts a thread named `discord` and keeps a `Sender<Msg>`, where `Msg` is `Show(Presence)` or `Clear`.

The main thread calls `update(track, state, position)` every tick. `update` is deliberately cheap and decides *whether to send anything*:

* Local-file songs and anything that is paused or stopped **clear** the presence. (Only if something was shown, so no repeated clears.)
* For a playing song it computes the *start time* as `now - position`. If the same song is already shown and the start time is within 2.5 seconds of what was sent, it returns without sending. That tolerance absorbs jitter, so only real changes (a new song, a seek, a resume) cause an update.
* The `Presence` carries title, artist, album, a cover URL (`https://i.ytimg.com/vi/<id>/mqdefault.jpg`), the song URL (for the "Listen Along" button), and start and end timestamps, which Discord renders as a progress bar.

## The worker

The thread loop waits for a message. When one arrives it keeps reading until the stream is quiet for 750 ms (`SETTLE`), keeping only the **latest** message, so skipping through ten songs sends one update. If no message arrives for 5 seconds (`RETRY`) it tries to connect again, which is how Drift picks up Discord being started after Drift. Text fields are limited to Discord's 2 to 128 characters.

If Discord is not running, nothing is reported to the user; Drift keeps retrying quietly.

## Setup

Create a Discord application, whose name appears after "Listening to", and put its Application ID in `client_id`. See the README or [Appendix D](appendix-04-config.md).
