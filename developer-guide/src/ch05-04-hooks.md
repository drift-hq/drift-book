# Event Hooks

Hooks let users run their own programs when something happens. This chapter is about the implementation in `src/integrations/hooks.rs`. For the user-facing syntax, examples and troubleshooting, see the [hooks guide](appendix-07-hooks.md).

## Pieces

| Type | Role |
| --- | --- |
| `config::Hook` | What the user wrote: `event`, `command`, `args`, `timeout`. |
| `hooks::Event` | The ten events: `Start`, `Quit`, `SongStart`, `SongEnd`, `Pause`, `Resume`, `Stop`, `Like`, `Unlike`, `DownloadFinished`. Parsed case-insensitively; `-` equals `_`. |
| `hooks::Context` | The values for one firing: a list of `(name, value)` pairs. |
| `hooks::Hooks` | The validated list, built once in `App::new`. |

`Hooks::new` returns `(Hooks, Option<String>)`. A hook with an unknown event or an empty command is skipped, and a combined warning is returned. The remaining hooks still work.

## Firing

`App::fire_hook(event)` builds a `Context` from the current song plus `position` and `volume`, and calls `hooks.fire`. `Context::track(Option<&Track>)` adds `id`, `title`, `artist`, `album`, `url` and `duration`, using empty strings where there is no song. Hooks with extra values (`download_finished`) add them with `.var(...)`. NUL bytes are stripped from every value, since they cannot appear in environment variables or arguments.

For each matching hook, `spawn` starts a thread that:

1. expands `{name}` placeholders in `args` (unknown names are left as written; values are never expanded twice);
2. also exports every value as `DRIFT_<NAME>` environment variables, including `DRIFT_EVENT`;
3. runs the command **without a shell**, with no stdin and discarded output;
4. polls the child every 50 ms and kills it after `timeout` seconds (0 means no limit);
5. reports a failure to start, a non-zero exit or a timeout through the `report` callback, which becomes `AppEvent::Hook(message)` and a status-bar error.

`fire` returns immediately. `fire_and_wait` joins the threads and is used only for `quit`, so shutdown waits for those hooks (bounded by their timeout).

## Where events are raised

| Event | Raised in |
| --- | --- |
| `start` | End of `App::new`. |
| `quit` | `App::shutdown`, with `fire_and_wait`. |
| `song_start` | `on_player(FileLoaded)`. |
| `song_end` | `on_player(EndOfFile)`. A skip does not raise it. |
| `pause`, `resume`, `stop` | `sync_hooks`, which compares `play_state` with `hooked_state` each tick, so every cause (key, command, media key, mpv) is covered. |
| `like`, `unlike` | `set_like`, after the store saved successfully. |
| `download_finished` | `on_event(DownloadFinished)`. |

Because `sync_hooks` works from state transitions, it never fires `pause` twice for the same pause, and a sequence that goes from `Playing` straight to `Stopped` fires only `stop`.

## Why no shell?

Running `sh -c` with the song title spliced in would let a title such as `$(rm -rf ~)` execute. Passing arguments and environment variables directly makes that impossible, and it makes hooks behave the same on Windows. Users who want pipes start a shell explicitly and read `$DRIFT_TITLE`, as the guide shows.

## Adding an event

See [Add a Hook Event](ch06-06-add-hook-event.md).
