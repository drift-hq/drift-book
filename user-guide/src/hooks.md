# Running Programs with Hooks

A **hook** runs a program of your choice when something happens in Drift. Think of it as "when X happens, do Y." Some ideas:

* show a **desktop notification** when a new song starts;
* write the current song to a file for your status bar or stream overlay;
* keep a log of what you listen to;
* run a script when a download finishes.

## Your first hook

Add this to `config.toml` (on Linux you'll need `notify-send`, which comes with `libnotify`):

```toml
[[hooks]]
event = "song_start"
command = "notify-send"
args = ["{title}", "{artist}"]
```

Restart Drift. Now every new song pops up a notification with its title and artist.

Each `[[hooks]]` block is one hook. Add as many as you like.

## The pieces

| Setting | Meaning |
| --- | --- |
| `event` | When to run. |
| `command` | The program to run. |
| `args` | A list of arguments. `{title}` and friends are filled in for you. |
| `timeout` | Seconds before a stuck hook is stopped (default 30; `0` means no limit). |

## The events

| Event | Runs when |
| --- | --- |
| `start` | Drift has started |
| `quit` | Drift is closing (Drift waits for it to finish) |
| `song_start` | A song begins |
| `song_end` | A song played to the end (skipping doesn't count) |
| `pause` / `resume` | You pause or resume, from anywhere, including media keys |
| `stop` | Playback stopped |
| `like` / `unlike` | You liked or unliked a song |
| `download_finished` | A download batch finished |

## The information you can use

Write these between braces in `args`: `{title}`, `{artist}`, `{album}`, `{id}`, `{url}`, `{duration}`, `{position}`, `{volume}`, `{event}`. For `download_finished` you also get `{directory}`, `{saved}`, `{failed}` and `{error}`.

Programs can also read them as environment variables: `DRIFT_TITLE`, `DRIFT_ARTIST`, and so on.

## Safe by design

Drift runs your command **directly, with no shell**. That means a song named `$(rm -rf ~)` can't do anything nasty. If you want pipes or redirects, start a shell on purpose, as the examples in the reference show.

## More examples and details

The [Hooks Reference](ref-hooks.md) has ready-to-copy examples for Linux, macOS and Windows notifications, writing the current song to a file, logging, and troubleshooting.

## If a hook fails

Drift shows a message in the status line (the program couldn't start, it exited with an error, or it timed out), and keeps playing.
