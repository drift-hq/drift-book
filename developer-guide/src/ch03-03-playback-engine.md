# The Playback Engine

Drift does not decode audio. It starts **mpv** in the background and tells it what to do. Two files make up the engine: `src/media/player.rs` (mpv and its IPC, with `src/media/ytdlp.rs` beside it for yt-dlp; no knowledge of `App`) and `src/app/engine.rs` (the glue that applies mpv's events to `App`).

## Starting mpv

`Player::spawn` launches mpv as a child process:

<span class="filename">Filename: src/media/player.rs</span>

```rust,ignore
cmd.args([
    "--no-config",
    "--idle=yes",
    "--no-video",
    "--no-terminal",
    "--really-quiet",
    "--audio-display=no",
    "--force-window=no",
    "--ytdl=no",
    "--cache=yes",
    "--demuxer-max-bytes=32MiB",
])
.arg(format!("--volume={volume}"))
.arg(format!("--input-ipc-server={}", sock_path.display()));
```

* `--idle=yes` keeps mpv alive between songs, so skipping does not pay process start-up each time.
* `--no-config` makes behavior the same for everyone. Extra flags can be added through `DRIFT_MPV_ARGS`.
* `--ytdl=no` turns off mpv's own yt-dlp hook. Drift resolves URLs itself so it can cache them and pick the client.
* `--input-ipc-server` is how Drift talks to it.

### Cleaning up

A music player must not leave a stray mpv behind. Three layers make sure that does not happen:

1. `impl Drop for Player` sends `quit`, waits up to 200 ms, then kills the child and removes the socket.
2. On **Linux**, `prctl(PR_SET_PDEATHSIG, SIGTERM)` runs in the child before exec, so the kernel stops mpv if Drift dies without running destructors.
3. On **Windows**, `sys::kill_on_exit` ties the child's lifetime to Drift's.

## The IPC protocol

mpv's JSON IPC is a stream of newline-delimited JSON objects over a socket. Drift sends commands like this:

```json
{"command": ["set_property", "pause", false]}
{"command": ["loadfile", "https://...", "replace"]}
```

and reads lines such as:

```json
{"event":"property-change","id":1,"name":"time-pos","data":12.5}
{"event":"file-loaded"}
{"event":"end-file","reason":"eof"}
```

The transport differs by platform, wrapped in a private `ipc` module with the same four functions (`endpoint`, `connect`, `cleanup` and the `Reader`/`Writer` types):

| Platform | Transport | Path |
| --- | --- | --- |
| Unix | Unix domain socket | `$XDG_RUNTIME_DIR/drift-<pid>.sock`, or the temp dir |
| Windows | Named pipe | `\\.\pipe\drift-<pid>` |

Using the process id in the name lets several Drift windows run side by side.

> [!NOTE]
> On Windows the reader half of the pipe polls with `PeekNamedPipe` and sleeps 10 ms when empty. A blocking `ReadFile` on a synchronous pipe handle would also block `WriteFile` on a clone of that handle, which would deadlock the player.

### What Drift asks mpv to observe

Right after connecting, Drift subscribes to four properties and to error log messages:

| id | Property | Becomes |
| ---: | --- | --- |
| 1 | `time-pos` | `PlayerEvent::Position` |
| 2 | `duration` | `PlayerEvent::Duration` |
| 3 | `pause` | `PlayerEvent::Paused` |
| 4 | `volume` | `PlayerEvent::Volume` |

`file-loaded` becomes `FileLoaded`, `end-file` becomes `EndOfFile` (or `LoadError` when the reason is an error), and when the reader hits EOF it sends `Died`.

### Why do failures say something useful?

mpv rarely tells you *why* a load failed. The reader thread keeps the most recent `ERROR:` line from the `ytdl_hook` and the first non-empty error log line, and substitutes it into the `LoadError` message. `ytdl_reason` then trims yt-dlp noise such as "; please report this issue". That is how "Sign in to confirm you're not a bot" reaches the status bar.

### The commands

`Player` exposes small typed methods that each send one command: `load`, `load_with_agent`, `set_pause`, `set_volume`, `set_speed`, `seek_relative`, `seek_absolute`, `stop`. `load_with_agent` sets the `user-agent` property first, then unpauses, then `loadfile ... replace`. The user agent matters because a stream URL issued to one client may only be fetchable with the same User-Agent.

## Resolving a stream

`resolve_stream(id, &Audio)` (in `src/media/ytdlp.rs`) turns a video id into a URL mpv can play:

1. **Cache.** `URL_TTL` is four hours and `CACHE_CAPACITY` is 64 entries. A hit returns immediately. When the cache is full, expired entries are dropped before inserting.
2. **In-flight de-duplication.** A global set of ids being resolved means that if the prefetcher is already resolving a song and you press `Enter` on it, the second call *waits* (polling every 50 ms, up to 60 s) instead of running yt-dlp twice.
3. **yt-dlp.** It runs `yt-dlp -f bestaudio/best --no-playlist -O '%(available_at|0)s' -g <url>`. By default it tries the `visionos` player client first (no JavaScript challenge, no pre-roll), then falls back to yt-dlp's default client. If `stream_client` is set it uses only that.
4. **`available_at`.** YouTube answers 403 on a fresh URL until a given time. Drift reads that time from yt-dlp's output and sleeps until then, capped at 30 seconds.

The result is a `Stream { url, user_agent }`. Only the `visionos` client needs its own User-Agent.

`warm_stream` is the same call with the result thrown away; the prefetcher uses it to fill the cache.

## Downloading to the cache

When `audio.download = true`, `fetch_audio` runs yt-dlp to save `<id>.<ext>` under `<cache>/drift/audio/` and returns the path. After a successful download it prunes the folder to the 40 newest files. Permanent downloads use a different function, `download_track`, and a different folder. See [Downloads and Local Files](ch05-01-downloads-local.md).

## Timeouts

`run_ytdlp` runs yt-dlp with a timeout and drains stdout and stderr on helper threads so a full pipe cannot stall it. Resolving has a 60-second limit and downloading 10 minutes.

## Gluing it to `App`

`src/app/engine.rs` has the methods that call this layer.

### `ensure_player` and `with_player`

`ensure_player` creates mpv lazily, and again if the old process died. Each new player increments `player_gen`, and the event callback captures that number so its events are tagged. `on_event` drops any `Player` event whose generation is not the current one.

`with_player(f)` runs a command, and if it fails, throws the player away, starts a new one and tries once more. That is what makes "mpv crashed" recoverable without the user doing anything.

### `load_track`

<span class="filename">Filename: src/app/engine.rs</span>

```rust,ignore
pub(super) fn load_track(&mut self, id: &str, duration: Option<u32>) {
    self.want = Some(id.to_string());
    let _ = self.ensure_player();
    let on_disk = if self.local.prefer_local || local::is_local_id(id) {
        local::path_for(id)
    } else {
        None
    };
    match on_disk.or_else(|| ytdlp::cached_audio(id)) {
        Some(path) => self.on_audio(id.to_string(), Ok(path)),
        None if local::is_local_id(id) => self.on_audio(id.to_string(), Err(/* gone */)),
        None if self.audio.should_download(duration) => self.fetch_audio(id),
        None => self.resolve_stream(id),
    }
}
```

`want` is the token that makes late answers harmless: `on_stream` and `on_audio` do nothing unless `want` still equals their id.

### `on_player`

The first thing `on_player` does is ignore position, duration, load and end events while `want` is set or the state is `Stopped`. After you press `Enter` on a new song, the *old* song's last events can still arrive from mpv before the new load starts, and they must not skip or end the new one.

Then it handles each event:

| Event | Effect |
| --- | --- |
| `Position`, `Duration` | Update `position` and `duration`. |
| `Paused` | Moves between `Playing` and `Paused`, which is how pausing from outside Drift is noticed. |
| `Volume` | Stores a rounded value clamped to 0 to 130. |
| `FileLoaded` | `Playing`, reset `fail_streak`, record the play, fire `song_start`, prefetch, apply a saved resume position. |
| `EndOfFile` | Fire `song_end`, then stop (sleep-after-song) or `advance(true)`. |
| `LoadError` | Count a failure. After three in a row, stop with an error. Otherwise show the reason and skip to the next song. |
| `Died` | Forget the player. If something was playing, stop and tell the user it will restart on next play. |

### Prefetching

`prefetch_next` runs when a song starts. It does nothing in shuffle mode (the next song is not known), in list mode, or while another fetch is in flight. For local files it does nothing. For streaming it calls `warm_stream` on a thread; for download mode it fetches the next file into the cache.

### Resuming

`resume: Option<(String, f64)>` holds a saved position for the restored song. On `FileLoaded`, if the loaded song's id matches, the position is under the song's duration minus one second, and it is more than one second in, Drift seeks there.
