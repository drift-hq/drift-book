# Key Handling and the Keymap

Normal-mode keys are *data*, not a giant `match` on characters. `src/config/keys.rs` defines the vocabulary and `src/app/input.rs` acts on it.

## Pieces

| Type | Role |
| --- | --- |
| `Action` | An enum of everything the main view can do: `MoveDown`, `Pause`, `Like`, `Quit`, and so on (49 actions). |
| `Key` | One keypress: a `KeyCode` and a `ctrl` flag. |
| `Keymap` | A list of `(Vec<Key>, Action)` pairs. A binding is a **sequence** of keys, so `gg` is two keys. |
| `Keys` | What the user writes in `config.toml`: one string or a list of strings. |
| `DEFAULTS` | A table of `("config name", Action, &["default keys"])`. The single source of truth for names and defaults. |

<span class="filename">Filename: src/config/keys.rs</span>

```rust,ignore
const DEFAULTS: &[(&str, Action, &[&str])] = &[
    ("move_down", Action::MoveDown, &["j", "down"]),
    ("move_up", Action::MoveUp, &["k", "up"]),
    ("half_page_down", Action::HalfPageDown, &["ctrl+d"]),
    // ...
    ("back", Action::Back, &["backspace", "esc"]),
];
```

The first column is the name a user writes in `[keys]`. The full table is in [Appendix B](appendix-02-keys.md).

## Key sequences, counts and the pending buffer

`key_normal` handles one key at a time:

<span class="filename">Filename: src/app/input.rs</span>

```rust,ignore
pub(super) fn key_normal(&mut self, key: KeyEvent) {
    let key = Key::from(key);

    if self.pending.is_empty() {
        if let Some(d) = key.digit().filter(|&d| d != 0 || self.count.is_some()) {
            self.count = Some((self.count.unwrap_or(0) * 10 + d).min(9999));
            return;
        }
    }

    self.pending.push(key);
    match self.keymap.lookup(&self.pending) {
        Lookup::Pending => {}
        Lookup::Run(action) => {
            self.pending.clear();
            let n = self.count.take();
            self.run_action(action, n);
        }
        Lookup::Nothing => {
            self.pending.clear();
            self.count = None;
        }
    }
}
```

1. **Digits build a count**, but only when no sequence is in progress. A leading `0` is not a count, so `0` stays free for a binding. The count caps at 9999.
2. The key is **appended to `pending`**, and `Keymap::lookup` answers one of three things:
    * `Run(action)`: exactly one binding matches. Clear the buffer, take the count, run it.
    * `Pending`: no binding matches yet, but one begins with these keys (the first `g` of `gg`). Wait for more.
    * `Nothing`: dead end. Throw away both the sequence and the count.
3. The UI shows `count` and `pending` in the status area, which is how you see `5` or `g` waiting.

Counts are passed to `run_action(action, Some(n))`. Each action decides what a count means: `MoveDown` moves `n` rows, `SeekForward` seeks `n` steps, `GoTop` with a count goes to row `n` (`5gg` is row 5).

## Building and validating the keymap

`Keymap::build(custom)` is run once at config load:

1. An unknown action name in `[keys]` is an error.
2. For each action the user customised, each key string is parsed into a sequence. If a sequence is already bound to a *different* action, that is an error ("bound to two actions").
3. For actions the user did **not** customise, their default keys are added, **skipping any key already taken**. This is the rule the README states: binding a key that is another action's default takes it away from that action.
4. Finally, no sequence may be a prefix of another. If `g` were bound, `gg` could never be reached, so the build fails with "key sequences cannot be prefixes of one another".

`DEFAULTS` is built with `expect`, so a typo there fails every test immediately.

### Key syntax

`parse_sequence` splits on whitespace. Each token is a key name, or a single character, or a run of characters meaning a sequence. So `"gg"` is `g`, `g` and `"ctrl+x g"` is Ctrl-X then `g`.

| Token | Meaning |
| --- | --- |
| a single character | that character (`"x"`, `"G"`, `"/"`) |
| `ctrl+<char>` | Ctrl plus a character (case-insensitive) |
| `space`, `enter` (`return`), `esc` (`escape`), `tab`, `backtab`, `backspace`, `delete` (`del`), `insert`, `home`, `end`, `pageup`, `pagedown`, `up`, `down`, `left`, `right`, `menu` | named keys |
| `f1` to `f12` | function keys |

Shift is expressed by the character itself (`"G"`, `"Q"`). `backtab` is Shift-Tab.

`Key::from(KeyEvent)` sets `ctrl` only when Control is held **without Alt**. Windows reports AltGr as Ctrl+Alt, and people on many keyboard layouts type `@`, `\` or `{` with AltGr, which must still count as typing. The helper `is_ctrl` in `src/app/mod.rs` applies the same rule to the popups.

## `run_action`

`run_action` is a single `match` that maps each `Action` to a method on `App`. Before the `match`, it handles three cross-cutting rules:

1. `Back` clears an active list filter first.
2. If a filter hides every row, actions that need a row (`Action::needs_row()`) are ignored.
3. On the Playlists view, `SeekForward` opens the highlighted playlist and `SeekBack` or `Back` leaves it. That is why the README says those two keys do double duty there.

> [!NOTE]
> Only the main view is remappable. Popups (menu, help, pickers), the command prompt and the fullscreen lyrics views have fixed keys, matched directly on `KeyCode` in their own handlers. The in-app help screen (`?`) lists the *default* keys, not the user's.

## Adding or changing a binding

See [Add a Key Binding Action](ch06-01-add-action.md).
