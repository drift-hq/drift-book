# A Song's Journey

The quickest way to learn a codebase is to follow one action through it. This chapter follows what happens when you search for a song, press `Enter` on a result, and let it play until the next song starts.

<figure>
<img src="img/playback-flow.svg" alt="Sequence diagram of searching and playing a song">
<figcaption>Figure 2-1: From keypress to sound</figcaption>
</figure>

## 1. You press `/` and type a query

`/` is bound to the `search` action. `App::run_action` in `src/app/input.rs` sees `Action::Search`. On the Results view that opens the prompt in "search mode": it clears `cmd_buf`, sets `cmd_search = true`, and switches `mode` to `Mode::Command`. On the Queue and Playlists views `/` opens the live filter instead (see [Lists, Filters and Menus](ch04-04-lists-filters-menus.md)).

Every key now goes to `key_command` in `src/app/command_line.rs`. When you press `Enter`, the line becomes `search <query>` and `start_search` is called.

## 2. The search runs on another thread

`start_search` calls `spawn_loader` (`src/app/loading.rs`). It bumps `search_id`, sets the status bar's busy message, and spawns a thread that calls `ytmusic::search_page`. When the thread finishes it sends an `AppEvent::Results { id, title, result }` down the channel.

The main thread keeps drawing the whole time; the spinner in the UI is driven by `app.busy`.

## 3. The results arrive

On its next loop iteration, `main.rs` drains the channel and hands each event to `App::on_event` (`src/app/events.rs`). The `Results` arm checks that `id == self.search_id`, so a slow earlier search can never overwrite a newer one. It splits the page: the first 20 tracks become `results`, the rest wait in `buffered`, and the continuation token goes to `next_page`. Then it selects row 0 and shows "N results".

## 4. You press `Enter`

`Enter` is the `activate` action. `activate_at(View::Results, i)` calls `play_result(i)`, which:

1. copies `results` into `radio`, Drift's name for "the list you started from" (see [Queue, Radio and Playback Order](ch03-04-queue-radio.md));
2. calls `play_radio(i)`, which sets `on_radio = true`, marks `play_state = Loading`, shows `♪ Title — Artist`, and calls `load_track`.

## 5. `load_track` decides how to get audio

`load_track` in `src/app/engine.rs` sets `want = Some(id)` and immediately calls `ensure_player()` so mpv boots while the stream URL is being found. Then it picks a source in this order:

1. a file on disk, if `prefer_local` is on or the id is a local-file id;
2. a previously downloaded cache file (`<cache>/drift/audio/<id>.<ext>`);
3. a download-then-play, if `audio.download` is on and the song is short enough;
4. otherwise, a **stream**: `resolve_stream(id)` spawns a thread that runs yt-dlp.

## 6. The stream is resolved

`player::resolve_stream` returns a cached URL if it has one (they live for four hours). Otherwise it runs `yt-dlp -g` for the song with the fast `visionos` client and falls back to the default client. The thread sends `AppEvent::Stream { id, result }`.

`on_stream` checks that `want` still equals this id, since you may have skipped on, clears `want`, and tells mpv to `loadfile` the URL with the right User-Agent.

## 7. mpv reports back

mpv is a separate process. A reader thread inside `Player::spawn` turns its JSON lines into `PlayerEvent`s. When the file starts, mpv emits `file-loaded`, which arrives as `AppEvent::Player(generation, PlayerEvent::FileLoaded)`.

`on_player` handles `FileLoaded` by:

* setting `play_state = Playing` and resetting `fail_streak`;
* recording the play in history and starting the scrobbler (`record_play`);
* firing the `song_start` hook;
* prefetching the next queued song;
* seeking to the saved position if this is a restored session.

While the song plays, mpv sends `time-pos` updates. They reach `on_player` as `Position` events and update `app.position`, which the UI draws, the scrobbler measures and the media controls report.

## 8. The song ends

mpv sends `end-file`, which becomes `PlayerEvent::EndOfFile`. `on_player` fires `song_end`, then either stops (if the sleep timer says "after this song") or calls `advance(true)`. `advance` (`src/app/navigation.rs`) picks the next index from the queue, or the next row of the radio list, applying shuffle and repeat. That calls `play_index` or `play_radio`, and the story returns to step 5.

## What to take away

Every arrow in that story is one of two things: a **method call on `App`** from the main thread, or an **`AppEvent`** sent from another thread and applied by `on_event`. The next chapter explains why that split exists.
