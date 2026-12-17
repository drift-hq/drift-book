# B - Key Binding Reference

Default bindings for the main view, taken from `DEFAULTS` in `src/config/keys.rs`. The first column is the name to use in the `[keys]` section of `config.toml`. See [Key Handling and the Keymap](ch04-01-keys.md) for the rules and key syntax.

| Config name | `Action` | Default keys | Needs a row |
| --- | --- | --- | :---: |
| `move_down` | `MoveDown` | `j` `down` |  |
| `move_up` | `MoveUp` | `k` `up` |  |
| `half_page_down` | `HalfPageDown` | `ctrl+d` |  |
| `half_page_up` | `HalfPageUp` | `ctrl+u` |  |
| `page_down` | `PageDown` | `ctrl+f` `pagedown` |  |
| `page_up` | `PageUp` | `ctrl+b` `pageup` |  |
| `go_top` | `GoTop` | `gg` `home` |  |
| `go_bottom` | `GoBottom` | `ge` `end` |  |
| `menu` | `Menu` | `G` `menu` | yes |
| `delete` | `Delete` | `x` `delete` `dd` | yes |
| `next_view` | `NextView` | `tab` |  |
| `prev_view` | `PrevView` | `backtab` |  |
| `view_results` | `ViewResults` | `gr` |  |
| `view_queue` | `ViewQueue` | `gq` |  |
| `view_playlists` | `ViewPlaylists` | `gp` |  |
| `view_recent` | `ViewRecent` | `gh` |  |
| `view_most_played` | `ViewMostPlayed` | `gm` |  |
| `toggle_queue_sidebar` | `ToggleQueueSidebar` | `Q` |  |
| `activate` | `Activate` | `enter` | yes |
| `pause` | `Pause` | `space` |  |
| `next` | `Next` | `n` `>` |  |
| `prev` | `Prev` | `N` `<` |  |
| `seek_back` | `SeekBack` | `h` `left` |  |
| `seek_forward` | `SeekForward` | `l` `right` |  |
| `volume_up` | `VolumeUp` | `+` `=` |  |
| `volume_down` | `VolumeDown` | `-` `_` |  |
| `add` | `Add` | `a` | yes |
| `add_all` | `AddAll` | `A` |  |
| `play_all` | `PlayAll` | `P` |  |
| `move_item_down` | `MoveItemDown` | `J` | yes |
| `move_item_up` | `MoveItemUp` | `K` | yes |
| `shuffle` | `Shuffle` | `s` |  |
| `repeat` | `Repeat` | `r` |  |
| `search` | `Search` | `/` |  |
| `command` | `Command` | `:` |  |
| `lyrics_panel` | `LyricsPanel` | `L` |  |
| `toggle_layout` | `ToggleLayout` | `ctrl+l` |  |
| `lyrics` | `Lyrics` | `F` |  |
| `go_artist` | `GoArtist` | `ga` | yes |
| `go_similar` | `GoSimilar` | `gs` | yes |
| `go_album` | `GoAlbum` | `gb` | yes |
| `save_album` | `SaveAlbum` | `gB` | yes |
| `like` | `Like` | `f` | yes |
| `download` | `Download` | `D` |  |
| `download_selected` | `DownloadSelected` | `gd` | yes |
| `download_all` | `DownloadAll` | `gD` |  |
| `help` | `Help` | `?` |  |
| `quit` | `Quit` | `q` |  |
| `back` | `Back` | `backspace` `esc` |  |

There are 49 actions. "Needs a row" means the action is ignored when the list is empty or a filter hides every row.

## Keys that are not remappable

| Where | Keys |
| --- | --- |
| Everywhere | `Ctrl-c` quits |
| Command prompt | `Enter`, `Esc`, `Backspace`, `Ctrl-u`, `Ctrl-w`, `Tab`, `Shift-Tab`, `Ctrl-n`, `Ctrl-p`, `Up`, `Down` |
| Filter | `Enter`, `Esc`, `Backspace`, `Ctrl-u`, `Ctrl-w`, `Up`, `Down`, `Ctrl-n`, `Ctrl-p` |
| Song menu | `j`, `k`, `Up`, `Down`, `Ctrl-n`, `Ctrl-p`, `Home`, `End`, `Enter`, `Esc`, `q`, `G`, and each item's hotkey |
| Help | `Left`, `Right`, `h`, `l`, `Tab`, `1` to `6`, `j`, `k`, `q`, `Esc`, `?`, `Enter` |
| Delete confirmation | `y` confirms, anything else cancels |
| Fullscreen lyrics | `Esc`, `q`, `L` close; `F` cycles; `j`, `k` scroll; `Space`, `h`, `l`, `n`, `N`, `+`, `-`, `s`, `r`, `f`, `D` as in the player |

Key sequences cannot be prefixes of one another, a count (`5j`) works with any binding, and `0` is only a count digit after another digit.
