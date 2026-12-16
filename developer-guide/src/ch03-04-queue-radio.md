# Queue, Radio and Playback Order

"What plays next?" has two answers in Drift, because there are two kinds of playback.

## Queue playback

The **queue** (`app.queue`, shown on the Queue tab) is a `Vec<Track>` with a `current` index. You build it with `a` (add), `A` (add all results), `P` (play all results), `:load name` and similar. Playing from the Queue tab, or advancing through the queue, is queue playback.

## Radio (list) playback

When you press `Enter` on a search result, you do not want that song added to the queue and the queue wiped. You want to hear this song, then the next row of the list you were looking at. Drift calls that **radio** (the name is historical; it is not the YouTube "radio" feature, though `gs` uses that to fill the list).

<span class="filename">Filename: src/app/playback.rs</span>

```rust,ignore
pub(super) fn play_result(&mut self, i: usize) {
    self.radio = self.results.clone();
    self.radio_played.clear();
    self.play_radio(i);
}
```

`play_radio(i)` plays `radio[i]` and sets:

* `on_radio = true`: the playing song comes from the list, not the queue;
* `resume_radio = true`: after a queued song ends, go back to the list;
* `result_cursor = Some(i)`: which row of `radio` is playing.

Pressing `Enter` on a row of Recently Played, Most Played or an open playlist works the same way, with `radio` set to that list (`play_history_track` and `play_playlist_from`). Pressing `Enter` on a playlist in the playlist list plays it from its first song the same way.

`:load name` is different on purpose: it **replaces the queue** with the playlist and starts queue playback at index 0. `:append name` adds the playlist to the end of the queue.

### Queue first, list second

When you start list playback while the queue has songs, the queue is treated as already played (`current = queue.len() - 1`, `played = 0..len`). Songs you add *after* that play next, in order. That gives the natural behavior: start a song from search, press `a` on three more, and those three follow it, and then the list continues.

## `advance`

`advance(auto)` in `src/app/navigation.rs` decides what comes next. `auto` is `true` when a song ended by itself and `false` when you pressed `n`.

1. **Repeat one.** If the song ended on its own and repeat is `One`, replay the same song, from the queue or the list.
2. **Pick from the queue.** With shuffle on, choose a random unplayed index. Without it, `current + 1`. If the queue is exhausted and repeat is `All`, wrap to 0. Wrapping is disabled while in list mode.
3. **Fall back to the list.** If the queue offered nothing, `advance_radio` continues from `result_cursor`, but only if `on_radio`, `resume_radio` or `autoplay` is true. This is what the `autoplay` setting controls: whether Drift continues into the results after the queue runs out when you started from the queue.
4. **Nothing left.** If it was automatic, stop and say "Finished playing". If you pressed `n`, say "End of the list".

`next_in_radio` applies shuffle and repeat to the list in the same way, with `radio_played` as the "heard already" set.

## Shuffle without repeats

Shuffle keeps a `HashSet<usize>` of played indices (`played` for the queue, `radio_played` for the list) and picks randomly from the rest. When everything has played, it only starts over if repeat is `All`. Toggling shuffle clears the sets and marks the current song as played.

Since the sets hold *indices*, every operation that reorders or removes queue items has to fix them up. That is done by `play_next`, `remove_from_queue` and `move_queue_item` in `src/app/queue.rs`. If you add another operation that changes queue indices, you must update `played` and `current` too, or shuffle will replay or skip songs.

The random numbers come from a small xorshift generator (`rand_below`) seeded from the clock. Drift has no dependency on a random-number crate.

## `prev`

`prev` restarts the current song if more than three seconds have played. Otherwise it goes back one step: one row in list mode, one queue index in queue mode (wrapping to the end if repeat is `All`), or, at the start, restarts the song.

## Queue editing rules

| Operation | Method | Notes |
| --- | --- | --- |
| Add one | `enqueue` | Appends. |
| Play next | `play_next` | Inserts after `current` and shifts `played` indices. |
| Add all | `add_all_results` | Appends every loaded result. |
| Remove | `remove_from_queue` | Deleting the playing song starts the next one (or stops if the queue is empty). In list mode it only moves `current`. |
| Move | `move_queue_item` | Swaps neighbors and swaps their entries in `played`. |
| Clear | `clear_queue` | Stops playback unless it is list playback. |

## The queue sidebar

On wide windows (100 columns or more) the Results, Recently Played and Most Played views show a 32-column **queue sidebar** (`Q` toggles it). It is purely a view of `queue`; closing it changes nothing about playback.
