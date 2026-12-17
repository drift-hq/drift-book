# Threads and Events

Drift has one rule that explains most of its structure:

> [!WARNING]
> **Only the main thread touches `App`.** Any work that can take more than a few milliseconds runs on another thread and reports back with an `AppEvent`.

<figure>
<img src="img/architecture.svg" alt="Architecture diagram: main thread, worker threads, mpv and external services">
<figcaption>Figure 2-2: The main thread, its workers and the outside world</figcaption>
</figure>

## The channel

`main.rs` creates one `std::sync::mpsc` channel before anything else:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
fn run(initial_query: Option<String>) -> Result<()> {
    let (tx, rx) = mpsc::channel::<AppEvent>();
    let mut app = App::new(tx);
    // ...
    let result = event_loop(&mut terminal, &mut app, &rx);
    // ...
}
```

`App` keeps the `Sender` as `self.tx`. Every time it starts background work it clones the sender, moves the clone into a thread, and the thread sends exactly one event when it is done. The receiver stays in the event loop.

## The event type

`AppEvent` in `src/app/types.rs` is the complete list of things a background thread may say:

| Variant | Sent by | Meaning |
| --- | --- | --- |
| `Player(generation, PlayerEvent)` | mpv reader thread | Position, duration, pause state, volume, file loaded, end of file, load error, mpv died. |
| `Results { id, title, result }` | search, import and "similar" loaders | A page of tracks for the Results view. |
| `More { generation, result }` | the paging loader | The next page of the current search. |
| `Collections { id, title, result }` | album and playlist search | Albums or playlists for the picker popup. |
| `SavePlaylist { name, result }` | album saver | Tracks of an album to store as a playlist. |
| `Lyrics { id, result }` | lyrics fetcher | Lyrics for the song with this id. |
| `Cover { id, image }` | cover fetcher | A decoded thumbnail. |
| `Stream { id, result }` | stream resolver | A playable URL for mpv. |
| `Audio { id, result }` | download-then-play fetcher | A file path in the cache. |
| `DownloadProgress { completed, total }` | download thread | Progress of a batch. |
| `DownloadFinished { directory, result }` | download thread | The summary of a batch. |
| `Media(Cmd)` | media controls | Play, pause, next, seek and so on from the OS. |
| `Scrobble(String)` | scrobbling workers | A message worth showing, such as bad credentials. |
| `Hook(String)` | hook runner | A hook failed or timed out. |

On the way in, `App::on_event` (`src/app/events.rs`) is a single `match` over this enum.

## Stale answers: ids and generations

A thread cannot be cancelled once it is running, and results may arrive late. Drift handles that with tags instead of cancellation: every request carries a number or an id, and `on_event` ignores answers that no longer match.

| Tag | Where | What it protects against |
| --- | --- | --- |
| `search_id` | `Results`, `Collections` | An old search finishing after a new one started. |
| `results_gen` | `More` | A page-2 response for results that were replaced. |
| `player_gen` | `Player` | Events from an mpv process that has since been replaced. |
| `want` (a track id) | `Stream`, `Audio` | A stream that resolved after you skipped to another song. |
| `lyrics_id`, `cover_id` | `Lyrics`, `Cover` | Lyrics or art for a song that is no longer playing. |

Here is the guard from the `Results` arm:

<span class="filename">Filename: src/app/events.rs</span>

```rust,ignore
AppEvent::Results { id, title, result } => {
    if id != self.search_id {
        return;
    }
    self.busy = None;
    // ...
}
```

When you add a new background task, you almost always need a tag like this. The [Add a Background Task](ch06-04-add-background-task.md) recipe walks through it.

## Threads that exist

| Thread | Lifetime | Started by |
| --- | --- | --- |
| Main thread | The whole run | The OS. Owns `App`, the terminal and all drawing. |
| mpv reader | While mpv runs | `Player::spawn`. Parses mpv's JSON lines into `PlayerEvent`s. |
| Loaders (search, import, lyrics, cover, stream, audio, album) | One request | `std::thread::spawn` in the `App` method that needs the data. |
| Download worker | One batch | `start_download`. Only one batch runs at a time. |
| Prefetcher | One request | `prefetch_next`, to warm the stream cache for the next song. |
| Scrobbler workers | Whole run, one per service | `Scrobbler::new`. Own their on-disk retry queues. |
| Hook runner | One process per fired hook | `Hooks::fire`. |
| Discord and media-control threads | Whole run | Their crates. |

## Why a channel and not shared state?

A shared `Arc<Mutex<App>>` would be simpler to write at first. It would also mean every draw could block on a lock held by a slow thread, and every method would have to think about concurrent changes. With a channel:

* the UI never waits on the network;
* `App`'s fields need no locks, so most of the code is plain `&mut self` methods;
* tests can build an `App`, call methods and inspect fields directly.

The few pieces of truly shared data are small and process-wide: the stream URL cache and the in-flight set in `media/ytdlp.rs`, and the local file index in `media/local.rs`. Each is behind a `Mutex` or `RwLock` and is only touched in short critical sections.

## Panics in workers

`main.rs` installs a panic hook that only prints a panic message when it happens on the thread named `main`:

```rust,ignore
std::panic::set_hook(Box::new(move |info| {
    if std::thread::current().name() == Some("main") {
        hook(info);
    }
}));
```

A panic in a background thread would otherwise scribble over the terminal UI. That thread simply ends; its event never arrives, and the UI carries on. If you add code that can panic on a worker thread, expect that failure to be silent, and prefer returning a `Result` that you send back as an error event.
