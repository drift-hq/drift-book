# I - Glossary

**Action**: a named thing the main view can do (`move_down`, `like`). Keys map to actions. See [Key Handling](ch04-01-keys.md).

**AppEvent**: a message from a background thread to the main thread. See [Threads and Events](ch02-02-threads-and-events.md).

**Atomic write**: writing to a temporary file and renaming it over the target, so a crash cannot leave a half-written file.

**Backend**: an implementation of `scrobble::Backend` for one scrobbling service.

**Collection**: an album or playlist found by search, before its songs are loaded.

**Command**: a `:` line parsed into a `Command` value.

**Generation**: a counter attached to a resource (mpv process, result set) so answers for an old one can be ignored.

**Hook**: a user-configured program run on an event.

**innertube**: the internal JSON API used by YouTube Music clients.

**IPC**: inter-process communication; here, mpv's JSON protocol over a socket or named pipe.

**Layout**: the screen structure, 1 (classic) or 2 (panels). Not the same as a *mode*.

**Local id**: a made-up 11-character id starting with `_L` for a music file that has no YouTube id.

**LRC**: a lyrics file format with `[mm:ss.xx]` timestamps. LRCLIB serves it.

**Mode**: how the next key is interpreted (`Normal`, `Command`, `Menu`, ...).

**MPRIS**: the Linux D-Bus standard for media players.

**Pending**: keys of an unfinished sequence, such as the first `g` of `gg`.

**Radio**: list playback. The song plays from a list (results, playlist, history) rather than the queue. Also the name of the YouTube feature behind `gs`.

**Scrobble**: a record of a listen sent to Last.fm or ListenBrainz.

**Session**: the saved queue, current song and position.

**Sixel**: a terminal image protocol that sends images as escape sequences.

**State directory**: where Drift keeps data that is state, not settings: session, history, scrobble queues.

**Stream**: a temporary URL, resolved by yt-dlp, that mpv can play directly.

**Tick**: one pass of `App::on_tick`, about every 100 ms or sooner.

**View**: a tab: Results, Queue, Playlists, Recently Played, Most Played.

**Video id**: the 11-character YouTube identifier that identifies a `Track`.
