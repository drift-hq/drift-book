# Moving Around Like a Vim User

You don't need to know Vim to use Drift, but its style is worth learning because it makes moving around very fast. Every key here can be changed. See [Changing Keys](custom-keys.md).

## Moving

| Key | What it does |
| --- | --- |
| `j` / `k` (or `↓` / `↑`) | Down / up one row |
| `Ctrl-d` / `Ctrl-u` | Half a page down / up |
| `Ctrl-f` / `Ctrl-b` (or `PgDn` / `PgUp`) | A full page down / up |
| `gg` or `Home` | Top of the list |
| `ge` or `End` | Bottom of the list |

## Counts

Type a number first to repeat an action:

* `5j` goes down five rows.
* `5gg` goes to row 5.
* `6l` seeks forward six steps.

The number you are typing shows in the status area. A wrong key cancels it.

## Two-key combos

Keys beginning with `g` are "go" commands. Press `g`, then another key:

| Keys | Go to |
| --- | --- |
| `gr` `gq` `gp` `gh` `gm` | Results, Queue, Playlists, Recent, Most played |
| `ga` `gs` `gb` | Artist, similar songs, album |
| `gd` `gD` | Download the song / everything |

If you press `g` and then nothing useful, the combo is cancelled. Nothing bad happens.

## The command line

Press `:` to type a command (`:vol 50`, `:save mix`). As you type, a pop-up lists matching commands with a one-line description.

| Key | What it does |
| --- | --- |
| `Tab` / `Shift-Tab` | Complete the command name, cycling through matches |
| `↑` / `↓` | Earlier commands |
| `Ctrl-u` | Clear the line |
| `Ctrl-w` | Delete the last word |
| `Esc` | Cancel |

Almost every command has a short alias: `:vol`, `:dl`, `:ar`. The full list is in [All Commands](ref-commands.md).

## Filtering a list

On the **Queue** and **Playlists** tabs, `/` filters the list as you type:

* Type some words. Only rows that contain **all** of them (in the title, artist or album) stay visible.
* `Enter` leaves the typing box but **keeps** the filter.
* `Esc` (or `Backspace` on an empty box) clears it.

With a filter active, moving and playing work on what you can see. You can't reorder songs while filtering, to avoid confusion. Clear the filter first.

## Going back

`Esc` or `Backspace` always means "back": it closes pop-ups, clears a filter, and leaves an open playlist.

## Quitting

* `q` quits Drift.
* `Ctrl-c` quits too, from anywhere.
