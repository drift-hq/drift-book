# Lists, Filters and Menus

## Selection

Every view has a cursor. `selection.rs` is the one place that moves it:

| Method | Purpose |
| --- | --- |
| `selected()` | The cursor row (zero if none). |
| `set_selected(i)` | Clamp and set; clears the selection when the list is empty. |
| `move_sel(delta)` | Move by rows. With an active filter, moves among the *visible* rows. |
| `select_position(n)` | Jump to a row (`gg`, `ge`). |
| `selected_track()` | The song under the cursor in any view (results, queue, open playlist, history). |
| `target_track()` | The song an action should apply to: the cursor's song if there is one, otherwise the song playing now. Used by `f`, `ga`, `gs`. |
| `now_track()` | The song playing now: from `queue[current]` or from the list in radio mode. |

`len_of(view)`, `cur_len()` and `open_len()` give list lengths, and `playlist_name(i)` maps a row on the playlist list to a name (in `Store::names()` order).

The two "song" helpers solve a common question: *which song does `f` mean?* When the cursor is on a song, that one. On the playlist list, with nothing highlighted, the one that is playing.

## The live filter

`/` on the **Queue** or **Playlists** tab (including inside an open playlist) opens an incremental filter instead of a search. The code is in `src/app/filtering.rs` and `src/data/filter.rs`.

### Matching

<span class="filename">Filename: src/data/filter.rs</span>

```rust,ignore
pub fn parse(text: &str) -> Option<Query> {
    let words: Vec<String> = text.split_whitespace().map(str::to_lowercase).collect();
    (!words.is_empty()).then_some(Query { words })
}

pub fn matches_track(&self, track: &Track) -> bool {
    let album = track.album.as_deref().unwrap_or("");
    let haystack = format!("{}\n{}\n{album}", track.title, track.artist);
    self.matches_text(&haystack)
}
```

A query is a list of lowercase words. A row matches when **every** word appears somewhere in `title`, `artist` or `album` (or, for the playlist list, in the playlist name). It is substring matching, not fuzzy matching, and word order does not matter. A blank query means "no filter".

### State

`filter_buf` holds the text. `visible_rows()` returns the indices of rows that match; with no filter it is every row. All movement and activation goes through the *real* index of a row, so reordering and deleting keep working on the underlying data while the display is narrowed.

| Key (in Filter mode) | Effect |
| --- | --- |
| characters | Append and re-filter |
| `Backspace` | Delete; on an empty box, leave filter mode |
| `Ctrl-u`, `Ctrl-w` | Clear, delete word |
| `Up` / `Down`, `Ctrl-p` / `Ctrl-n` | Move through matches while typing |
| `Enter` | Leave typing mode but **keep** the filter |
| `Esc` | Clear the filter and leave |

After `Enter`, the filter stays active in `Normal` mode, and `Back` (`Esc` or `Backspace`) clears it. Other rules:

* Switching views clears the filter (`set_view`).
* Reordering (`J`/`K`) is refused while a filter is active ("Clear the filter before reordering"), because "move down" is ambiguous among hidden rows.
* If a filter matches nothing, actions that need a row are ignored (`no_rows_shown`), and running a `:` command clears it.

## The song menu (`G`)

`open_menu` builds a `Vec<MenuItem>` that depends on where the cursor is:

* On the playlist list, you get playlist actions: open, play, download, append, rename, delete.
* Anywhere else you get song actions. Entries come and go with context: *Play next* and *Add to queue* are hidden in the Queue, *Show album* appears only when the song has an album, *Remove* depends on whether you are in the queue or an open playlist, and the *Download all* label changes with the view ("Download album", "Download queue" and so on).

<span class="filename">Filename: src/app/types.rs</span>

```rust,ignore
pub struct MenuItem {
    pub key: char,
    pub label: String,
    pub detail: String,
    pub action: MenuAction,
}
```

`key` is the hotkey shown in the menu (`NO_KEY`, which is `'\0'`, means none). `run_menu` closes the menu and does a `match` on `MenuAction`. Most arms call a method that already exists for a key or command, so the menu stays a thin layer.

The **Add to playlist…** entry opens a second-level menu built by `open_playlist_menu`, with number hotkeys for the first nine playlists, a "✓ already in it" note, and *New playlist…*, which pre-fills the `:addto ` prompt. `Esc` from a submenu goes back to the first menu.

## Pickers

Two popups let the user choose among several results:

* **Artist picker** (`ga`). If a song credits one artist, Drift searches for it straight away. With several, `Mode::ArtistPick` lists them (plus the full credit line) and `1` to `9` choose directly.
* **Collection picker** for album and playlist search. `Enter` opens the collection's songs as the Results view, `d` downloads the whole collection, and a save key stores it as a playlist (`confirm_collection`, `download_picked_collection`, `save_picked_collection` in `pickers.rs`).

The collection picker is opened from `on_tick`, not from the event handler: when `picks` is non-empty and the mode is `Normal`, the tick switches to `CollectionPick`. That way a popup never steals keystrokes in the middle of typing a command.

## Confirmations

Only deleting a whole playlist asks first. `Mode::ConfirmDelete` stores the name in `pending_delete` and `key_confirm_delete` deletes only on `y`; any other key cancels.
