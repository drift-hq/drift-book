# Playing and Controlling Music

## The essentials

| Key | What it does |
| --- | --- |
| `Enter` | Play the highlighted song |
| `Space` | Pause or resume |
| `n` / `N` | Next / previous song |
| `l` or `→` | Seek forward (5 seconds) |
| `h` or `←` | Seek back (5 seconds) |
| `+` / `-` | Volume up / down |
| `s` | Turn **shuffle** on or off |
| `r` | Cycle **repeat**: off, all, one |

Counts work with these. `6l` jumps forward 30 seconds (six steps of five). `3+` raises the volume three steps.

> [!NOTE]
> `N` restarts the current song if you are more than 3 seconds into it. Press it again quickly to go to the previous one.

## What happens when a song ends

Drift keeps playing. Where it goes next depends on how you started:

* If you pressed `Enter` on a **search result**, a **playlist** song or a song in **history**, Drift continues down *that list*.
* If you have songs in your **queue**, those play first (see [The Queue](queue.md)).
* When there is nothing left, it stops and says "Finished playing".

## Shuffle and repeat

**Shuffle** plays in random order without repeating a song until all have played.

**Repeat** has three settings:

| Setting | Meaning |
| --- | --- |
| off | Stop at the end. |
| all | Go back to the start when the queue ends. |
| one | Play the same song over and over. |

The player bar always shows both.

## Seeking to an exact time

Use the command line:

```text
:seek 90        go to 1 minute 30
:seek 1:30      same thing
:seek +10       10 seconds forward
:seek -10       10 seconds back
```

## Volume

```text
:vol 50         set to 50
:vol +5         louder by 5
:vol -5         quieter by 5
```

## Playback speed

Slow a song down to learn it, or speed up a podcast-like track:

```text
:speed 1.25     25% faster
:speed +0.25    a little faster
:speed reset    back to normal
```

Speeds from 0.25× to 4× work.

## Sleep timer

Falling asleep to music? Let Drift stop for you:

| Command | What happens |
| --- | --- |
| `:sleep 30` | Stop after 30 minutes (any number from 1 to 1440). |
| `:sleep song` | Stop when the current song ends, even if repeat-one is on. |
| `:sleep off` | Cancel the timer. |
| `:sleep` | Show what is set. |

The time left shows in the player bar. The timer is forgotten when you quit Drift, and stopping by hand cancels it. Your queue stays exactly as it was.

## Stopping

`:stop` stops playback but keeps your queue. `q` quits Drift entirely.

## Remember where you were

If *restore session* is on (it is by default), Drift saves your queue and position about every five seconds, and brings them back when you start again. If you run Drift in several windows, only the first window saves the session.
