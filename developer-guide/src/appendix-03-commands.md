# C - Command Reference

Commands are typed after `:`. Names are case-insensitive. Arguments with spaces may be quoted. This table is derived from the `parse` function in `src/app/command.rs`. Only the **primary** name is completed with Tab; aliases still work.

| Command | Aliases | Arguments | What it does |
| --- | --- | --- | --- |
| `:search` | `s`, `find` | `"query"` | Search YouTube Music songs. |
| `:play` |  | `[N]` | Play or resume; with `N`, play row `N` of the current list. |
| `:pause` |  |  | Pause. |
| `:resume` | `unpause` |  | Resume. |
| `:toggle` |  |  | Toggle pause. |
| `:stop` |  |  | Stop playback (the queue is kept). |
| `:next` | `n` |  | Next track. |
| `:prev` | `previous` |  | Previous track, or restart if more than 3 s in. |
| `:quit` | `q`, `exit`, `q!`, `qa`, `wq` |  | Exit. |
| `:add` | `a` | `[N]` | Queue the selected song, or result `N`. |
| `:addall` |  |  | Queue all results. |
| `:playall` |  |  | Play all results. |
| `:download` | `dl` | `[current|selected|all]` | Download audio files. Defaults to the current song. |
| `:remove` | `rm`, `del` | `[N]` | Remove from the queue (row `N`, or the selected row in the Queue view). |
| `:clear` |  |  | Empty the queue. |
| `:results` | `res` |  | Switch to Results. |
| `:queue` |  |  | Switch to Queue. |
| `:playlists` | `pls` |  | Switch to Playlists. |
| `:recent` | `history` |  | Switch to Recently Played. |
| `:mostplayed` | `most` |  | Switch to Most Played. |
| `:volume` | `vol`, `v` | `50` `+5` `-5` | Set or change volume (0 to 100). |
| `:speed` | `spd` | `1.25` `+0.25` `reset` | Playback speed, 0.25x to 4x. |
| `:sleep` |  | `[minutes|song|off]` | Stop after 1 to 1440 minutes or after the current song; no argument shows the timer. |
| `:seek` |  | `90` `1:30` `+10` `-10` | Absolute or relative seek. |
| `:shuffle` |  |  | Toggle shuffle. |
| `:repeat` |  | `[off|all|one]` | Set or cycle repeat. Also accepts `none`/`no`, `queue`, `track`/`1`. |
| `:save` | `w` | `name` | Save the queue as a playlist; refuses to overwrite. |
| `:save!` | `w!` | `name` | Save and overwrite. |
| `:savealbum` | `sa` | `[name]` | Save the album of the selected song as a playlist. |
| `:saveresults` | `sr` | `[name]` | Save the current results as a playlist. |
| `:load` | `e` | `name` | Replace the queue with a playlist and play it. |
| `:append` |  | `name` | Append a playlist to the queue. |
| `:delpl` | `deletepl`, `delete` | `name` | Delete a playlist. |
| `:rename` |  | `"old" "new"` | Rename a playlist. |
| `:addto` |  | `name` | Add the selected song to a playlist (creating it if needed). |
| `:like` | `love` |  | Add the selected (or playing) song to Liked Songs. Not a toggle. |
| `:unlike` |  |  | Remove it from Liked Songs. Not a toggle. |
| `:import` |  | `URL` | Import a YouTube or YouTube Music playlist. Needs a full http(s) URL. |
| `:artist` | `ar` |  | Songs by the selected song's artist. |
| `:similar` | `radio`, `sim` |  | Songs similar to the selected one. |
| `:album` | `albums`, `al` | `[query]` | Open the selected song's album, or search albums. |
| `:playlist` |  | `query` | Search YouTube Music playlists. |
| `:lyrics` | `ly` |  | Toggle the lyrics panel. |
| `:layout` |  | `[1|2|3]` | Switch screen layout, or cycle with no argument. |
| `:scan` | `rescan` |  | Rescan the music folder for local songs. |
| `:help` | `h` |  | Open the help. |

Row numbers are one-based. Errors are shown in the status bar with a usage hint.

See [The Command Line](ch04-02-commands.md) for how commands are parsed and run.