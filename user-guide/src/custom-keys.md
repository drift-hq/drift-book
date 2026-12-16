# Changing Keys

Every key in the main view can be changed, in a section called `[keys]` in your [settings file](config.md). Each line says: *this action uses these keys*.

```toml
[keys]
quit = "ctrl+q"
```

Now `Ctrl-q` quits, and `q` doesn't any more (a line **replaces** the action's default keys). Anything you don't mention keeps its default.

## Several keys for one action

Use a list:

```toml
[keys]
move_down = ["j", "down", "ctrl+n"]
move_up = ["k", "up", "ctrl+p"]
```

## Removing a key

An empty list unbinds the action:

```toml
[keys]
shuffle = []
```

## Two-key combos

Write the keys one after the other:

```toml
[keys]
go_top = ["gg", "home"]
view_queue = "gq"
download_all = "ctrl+x d"
```

`"ctrl+x d"` means Control-X, then `d`.

## How to write a key

| You want | Write |
| --- | --- |
| A letter, digit or symbol | `"x"`, `"G"`, `"/"`, `"?"` (capital letters mean Shift) |
| Control plus a key | `"ctrl+d"` |
| A special key | `space`, `enter`, `esc`, `tab`, `backtab` (Shift-Tab), `backspace`, `delete`, `insert`, `home`, `end`, `pageup`, `pagedown`, `up`, `down`, `left`, `right`, `menu` |
| Function keys | `f1` to `f12` |
| A sequence | `"gg"`, `"ctrl+x g"` |

## Which names to use

Each action has a name, listed in [All Keys](ref-keys.md). Some common ones:

| Name | What it does | Default |
| --- | --- | --- |
| `pause` | Pause / resume | `space` |
| `next`, `prev` | Next / previous song | `n` `>` and `N` `<` |
| `seek_forward`, `seek_back` | Seek | `l` `→` / `h` `←` |
| `volume_up`, `volume_down` | Volume | `+` `=` / `-` `_` |
| `like` | Like the song | `f` |
| `add` | Add to queue | `a` |
| `lyrics_panel` | Lyrics side panel | `L` |
| `quit` | Quit | `q` |

## Rules to know

* **Counts still work.** `5j` keeps working with whatever keys you choose.
* **A key can only do one thing.** If you give a key to one action that another action uses by default, the other action loses it.
* **No overlapping combos.** If `g` does something by itself, `gg` could never be reached, so Drift won't allow it.
* **Only the main view changes.** Pop-ups (the song menu, help, pickers), the command line and the fullscreen lyrics views keep their own fixed keys. The in-app help (`?`) shows the *default* keys.
* In the **Playlists** tab, the seek-forward key opens the highlighted playlist, and seek-back (or `Esc`) leaves it.
* **Mistakes are safe.** If something's wrong in `[keys]`, Drift tells you at startup and uses the default keys.

## Example: arrow-free, Emacs-flavored

```toml
[keys]
move_down = ["j", "ctrl+n"]
move_up = ["k", "ctrl+p"]
page_down = ["ctrl+v", "pagedown"]
quit = ["q", "ctrl+q"]
```

## Example: a simpler player

```toml
[keys]
pause = ["space", "p"]
next = ["n", "right"]
prev = ["b", "left"]
```

> [!TIP]
> Not sure what an action is called? Open [All Keys](ref-keys.md) and search the table.
