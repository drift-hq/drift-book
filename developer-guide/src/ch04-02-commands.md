# The Command Line

Pressing `:` opens a prompt that accepts text commands. The same prompt, opened with `/`, is the search box. Both are handled by `key_command` in `src/app/command_line.rs`. Parsing lives in `src/app/command.rs`, which has no dependency on `App`.

## From text to `Command` to behavior

<span class="filename">Filename: src/app/command.rs</span>

```rust,ignore
pub fn parse(line: &str) -> Result<Option<Command>, String> {
    let line = line.trim().trim_start_matches(':').trim();
    if line.is_empty() {
        return Ok(None);
    }
    let end = line
        .find(|c: char| !(c.is_ascii_alphabetic() || c == '!'))
        .unwrap_or(line.len());
    let (name, rest) = line.split_at(end);
    // ...
    let cmd = match name.to_ascii_lowercase().as_str() {
        "search" | "s" | "find" => { /* ... */ Search(arg.to_string()) }
        "play" => Play(index_arg(arg, "play")?),
        "volume" | "vol" | "v" => Volume(parse_amount(arg, "volume")?),
        // ...
        other => return Err(format!("unknown command: :{other}  (try :help)")),
    };
    Ok(Some(cmd))
}
```

The result is one of three things: `Ok(None)` for an empty line, `Ok(Some(Command))` for a valid command, and `Err(String)` with a usage message for the status bar. `Command` is an enum with one variant per command (about 50). Arguments are already parsed into typed values:

| Type | Used for |
| --- | --- |
| `Amount::Abs(f64)` / `Amount::Delta(f64)` | `:seek`, `:volume`, `:speed`. A leading `+` or `-` makes a delta. |
| `DownloadTarget` | `Current`, `Selected` or `All`. |
| `SleepArg` | `Show`, `Minutes(1..=1440)`, `AfterSong`, `Off`. |
| `Option<usize>` | Row numbers, one-based on the command line, converted to zero-based by `exec`. |

The command name is matched case-insensitively and may contain `!`, which is how `:save!` is its own command. Quotes around arguments are stripped by `unquote`. `:rename` takes two arguments, so it parses them itself, accepting a quoted old name.

Then `App::exec` turns each `Command` into method calls:

<span class="filename">Filename: src/app/command_line.rs</span>

```rust,ignore
pub(super) fn exec(&mut self, cmd: Command) {
    match cmd {
        Command::Search(q) => self.start_search(q),
        Command::Play(None) => self.play_default(),
        Command::Play(Some(n)) => { /* bounds-check, then activate_at */ }
        Command::Volume(a) => self.set_volume(a),
        Command::Sleep(a) => self.set_sleep(a),
        // ...
    }
}
```

`run_command(line)` ties the two together. It is also what the CLI uses for the initial search (`app.run_command("search daft punk")`) and what the menu uses when it pre-fills the prompt.

> [!NOTE]
> Because `exec` has no wildcard arm, adding a `Command` variant makes the compiler list every place you must handle it. Lean on that.

## Tab completion

`COMMAND_NAMES` is the list of **primary** names. It is what Tab completes. Aliases (`:vol`, `:sa`, `:dl`) parse but are not offered.

`complete(dir)` implements the cycling behavior. The first Tab remembers the typed prefix in `cmd_cycle`, then each Tab steps through the matches and writes the pick into `cmd_buf`. When there is exactly one match it completes with a trailing space and stops cycling. Completion only works while typing the command *name*: once the line has a space, or in search mode, Tab does nothing.

`command_matches()` feeds the palette popup in the UI, which also shows a one-line description for each command from the `CMD_INFO` table in `ui/overlays.rs`.

## Prompt editing keys

| Key | Action |
| --- | --- |
| `Enter` | Run |
| `Esc` | Cancel |
| `Backspace` | Delete a character; on an empty line, close the prompt |
| `Ctrl-u` | Clear the line |
| `Ctrl-w` | Delete the last word |
| `Tab` / `Shift-Tab` / `Ctrl-n` / `Ctrl-p` | Cycle completions |
| `Up` / `Down` | Step through command history |

In **search mode** (`/`), `Up` and `Down` switch between searching songs, albums and playlists (`SearchKind`), and `Ctrl-Up` / `Ctrl-Down` step through earlier searches.

## History

`App.history` is a `Vec<String>` of what was run, in memory only. Search mode stores entries with a prefix (`search `, `album `, `playlist `) so one history serves both modes: `recent_searches` strips the prefix to list earlier queries in the `/` popup, and stepping through history in search mode restores the `SearchKind` that the entry was made with. Consecutive duplicates are not stored.

## Pre-filled prompts

Several menu items do not act directly but open the prompt with text already typed, so you can edit it: *Save queue as playlist* opens `save `, *Rename* opens `rename "Old name" `. That is `prefill_command`. If you want a feature that needs a name from the user, prefer this over building a new input widget.

## Adding a command

See [Add a Command](ch06-02-add-command.md). The full command list with aliases is in [Appendix C](appendix-03-commands.md).
