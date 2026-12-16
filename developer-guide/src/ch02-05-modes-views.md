# Modes and Views

Two enums decide what is on screen and what a key does.

## Views

`View` (`src/app/types.rs`) names the five tabs:

| View | Index | Contents | Jump key | Command |
| --- | ---: | --- | --- | --- |
| `Results` | 0 | Search results, or the songs of an opened artist, album or playlist. | `gr` | `:results` |
| `Queue` | 1 | The queue. | `gq` | `:queue` |
| `Playlists` | 2 | Liked Songs, Local Files and saved playlists; an open playlist shows its songs. | `gp` | `:playlists` |
| `RecentlyPlayed` | 3 | History, newest first. | `gh` | `:recent` |
| `MostPlayed` | 4 | History, highest count first. | `gm` | `:mostplayed` |

The index selects a `TableState` in `App.states`, so each view remembers its own cursor. `Tab` and `Shift-Tab` step through the indices with wrap-around (`View::from_idx(i % 5)`).

`set_view` clears the live filter when the view changes and closes any open playlist when you leave the Playlists tab, then re-clamps the selection.

## Modes

`Mode` is a small state machine for key handling:

| Mode | Entered by | Handler |
| --- | --- | --- |
| `Normal` | Startup, and every popup when it closes | `key_normal` |
| `Command` | `:`, or `/` on Results, Recently Played and Most Played | `key_command` |
| `Filter` | `/` on Queue or Playlists | `key_filter` |
| `Menu` | `G` | `key_menu` |
| `ArtistPick` | `ga` when a song credits several artists | `key_artist_pick` |
| `CollectionPick` | Album and playlist searches | `key_collection_pick` |
| `ConfirmDelete` | Deleting a playlist | `key_confirm_delete` |
| `Help` | `?` | `key_help` |
| `Info` | "Song info" in the menu | `key_info` |
| `Lyrics`, `LyricsArtwork`, `LyricsStage`, `LyricsCard` | `F` (cycling) or `:lyrics` | `key_lyrics` |

`App::on_key` is the single entry point:

<span class="filename">Filename: src/app/input.rs</span>

```rust,ignore
pub fn on_key(&mut self, key: KeyEvent) {
    if key.kind == KeyEventKind::Release {
        return;
    }
    if key.modifiers.contains(KeyModifiers::CONTROL) && key.code == KeyCode::Char('c') {
        self.should_quit = true;
        return;
    }
    match self.mode {
        Mode::Help => self.key_help(key),
        Mode::Command => self.key_command(key),
        // ...
        Mode::Normal => self.key_normal(key),
    }
}
```

Two decisions are visible here. Key **release** events are ignored (some terminals report them). And `Ctrl-C` always quits, from any mode, before the mode is even consulted.

Only `Normal` mode uses the configurable keymap. Every other mode has its own fixed keys, which is why [custom keys](ch04-01-keys.md) only affect the main view.

## Helpers on `Mode`

`Mode::is_lyrics()` is true for the four fullscreen lyric modes, and `Mode::shows_cover()` is true for the three that also draw the cover. The UI uses them to hide the player bar and choose a renderer.

## Panel layout vs. layouts 1, 2 and 3

Do not confuse *modes* with the **screen layout** (`app.layout`, 1, 2 or 3). Layout 1 is the classic tabs, list and player bar. Layout 2 is the grid of bordered panels. Layout 3 is the dock: a full-screen list with a now-playing band. `App::panel_layout()` is true when `layout` is 2 or 3 and the mode is not one of the fullscreen lyrics modes, because those look the same in both layouts.

## The `screen_key`

`App::screen_key()` returns `(mode, view, lyrics_panel, layout)`. The event loop compares it frame to frame and clears the terminal when it changes. If you add new state that changes the *structure* of the screen (not just its contents), add it to the key, or stale characters may remain.
