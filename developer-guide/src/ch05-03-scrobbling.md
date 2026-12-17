# Scrobbling

"Scrobbling" means telling a service such as Last.fm or ListenBrainz what you listened to. Drift supports both, can run both at once, and shares one implementation of the hard parts in `src/integrations/scrobble/mod.rs`. A service only has to implement a small trait.

## Architecture

```text
 App (main thread)
   │  start(track)      tick(state, position, duration)
   ▼
 Scrobbler ── Tracker decides "has this play counted yet?" (once, for everyone)
   │  Job::NowPlaying / Job::Scrobble   (cloned to each service)
   ├──────────────► worker thread "scrobble-lastfm_queue.json"
   │                   Queue (on disk) ─► Backend (lastfm.rs)
   └──────────────► worker thread "scrobble-listenbrainz_queue.json"
                       Queue (on disk) ─► Backend (listenbrainz.rs)
```

`Scrobbler::new` builds a worker for every backend that is configured and signed in, and returns `None` when there are none, so an unconfigured Drift has no scrobbling overhead at all.

## When does a play count?

`Tracker` implements Last.fm's rules, which ListenBrainz users also expect:

<span class="filename">Filename: src/integrations/scrobble/mod.rs</span>

```rust,ignore
fn qualifies(length: Option<f64>, listened: f64) -> bool {
    match length {
        Some(len) if len <= MIN_TRACK_SECS => false,
        Some(len) => listened >= (len / 2.0).min(MAX_LISTEN_SECS),
        None => listened >= MAX_LISTEN_SECS,
    }
}
```

A song must be longer than 30 seconds, and you must have listened to half of it or 240 seconds, whichever is less. If the length is unknown, 240 seconds.

How "listened" is measured is the clever part. `tick` is called with the *position*, not the clock:

* it adds the position difference since the last tick, but only if the step is between 0 and 2 seconds;
* a seek produces a big jump, so it adds nothing;
* pausing or loading resets the baseline, so that time is not counted;
* playback speed is automatically right, because it measures song time.

Repeat-one starts a new `Play` each round (through `record_play` calling `start`), so every round can scrobble. Each play can submit only once (`submitted`).

## The `Backend` trait

<span class="filename">Filename: src/integrations/scrobble/mod.rs</span>

```rust,ignore
pub trait Backend: Send {
    fn name(&self) -> &'static str;
    fn queue_file(&self) -> &'static str;
    fn auth_hint(&self) -> &'static str;
    fn batch_size(&self) -> usize;
    fn max_age_secs(&self) -> Option<u64>;
    fn set_timeout(&mut self, timeout: Duration);
    fn now_playing(&self, play: &Scrobble) -> Result<(), ApiError>;
    fn scrobble(&self, batch: &[Scrobble]) -> Result<(), ApiError>;
}
```

and the error type that tells the worker how to react:

| `ApiError` | Meaning | Worker's reaction |
| --- | --- | --- |
| `Temporary` | Network trouble or the service is down | Keep the scrobbles, retry with backoff. |
| `Auth` | The credentials are wrong | Stop sending, notify the user once with `auth_hint`. |
| `Rejected` | The service refused *this* request | Retry the batch one scrobble at a time to isolate the bad one. |

## Reliability

* **On-disk queue.** Undelivered scrobbles are written to `lastfm_queue.json` or `listenbrainz_queue.json` in the state directory, with a cap of 2000, and survive restarts.
* **Backoff.** Retries start after 30 seconds and double up to 15 minutes.
* **Age limit.** `max_age_secs` lets a backend drop scrobbles it would reject anyway. Last.fm uses 14 days; ListenBrainz keeps them until delivered.
* **One queue per service.** An outage at one never delays the other.
* **Extra windows queue in memory.** `owns_state` (from the session lock) is false in a second Drift window, so it will not touch the shared queue files.
* **Flush on exit.** `Drop for Scrobbler` closes all channels first so the workers flush simultaneously, then joins them. Exit waits at most a few seconds (`EXIT_TIMEOUT`).
* **Messages.** `notify` sends `AppEvent::Scrobble(String)` to the status bar. Outages and credential problems are reported once rather than on every retry.

The artist submitted is the **first** of `artist_names()`, not the joined credit line.

## Last.fm specifics

`src/integrations/lastfm.rs` signs requests with the API key and shared secret (the user supplies their own), stores the session key in `lastfm.json` in the config directory, and implements the sign-in:

1. `begin_login` requests a token and builds the authorization URL;
2. the user opens it in a browser and approves;
3. `finish_login` exchanges the token for a session key and saves it.

`drift --lastfm-login` runs both with a prompt in between, and the setup wizard calls the same functions. The user's password is never seen.

## ListenBrainz specifics

`src/integrations/listenbrainz.rs` is small because ListenBrainz needs only a user token: a `Backend` that posts listens, in batches (the server allows 1000, Drift sends fewer and falls back to one at a time on rejection).

## Adding a service

See [Add a Scrobbling Service](ch06-05-add-scrobbler.md).
