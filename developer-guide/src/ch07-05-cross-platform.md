# Cross-Platform Notes

CI builds and tests on Linux, macOS and Windows, and Drift supports all three. These are the places where they differ, and how the code handles each.

| Concern | Linux | macOS | Windows |
| --- | --- | --- | --- |
| mpv IPC | Unix socket in `$XDG_RUNTIME_DIR` | Unix socket in the temp dir | Named pipe `\\.\pipe\drift-<pid>` |
| Kill mpv if Drift dies | `prctl(PR_SET_PDEATHSIG)` | Drop only | `sys::kill_on_exit` |
| Media controls | MPRIS (D-Bus) | Now Playing, needs `mpris::pump()` each loop | SMTC, needs a hidden window |
| State directory | `dirs::state_dir()` | falls back to local data dir | falls back to local data dir |
| Session lock | `flock` | `flock` | none (always owns the session) |
| Playlist file lock | `flock` | `flock` | none (merge still applies) |
| Console windows for children | n/a | n/a | suppressed with `sys::no_window` |
| Prebuilt binaries | yes | yes | no |

## Rules of thumb

* **Spawning a process?** Pass it through `sys::no_window(&mut cmd)` so Windows does not flash a console. `main.rs`, `media/player.rs`, `media/ytdlp.rs`, `media/ytmusic/mod.rs` and `integrations/hooks.rs` all do.
* **Using `libc` or `std::os::unix`?** Gate it with `#[cfg(unix)]` (or `target_os = "linux"` for Linux-only calls) and provide a no-op or alternative for the others, as `Session::claim` does.
* **Writing a file?** On Windows a rename can fail briefly while an antivirus scanner or indexer holds the file; `write_atomic` retries. Use it.
* **Typing characters?** Windows reports AltGr as Ctrl+Alt. Use `is_ctrl` rather than checking `CONTROL` yourself.
* **Paths in config?** `~` is expanded by `resolve_dir`. Do not assume `/`.
* **Hooks and external programs?** Run without a shell so behavior matches everywhere.
* **Windows named pipes** cannot be read with a blocking call while writing from a clone of the handle. Keep using the polling reader in `media/player.rs`.

## The `sys` module

<span class="filename">Filename: src/sys.rs</span>

| Function | Purpose |
| --- | --- |
| `no_window(&mut Command)` | Hide the console window on Windows. No-op elsewhere. |
| `open_url(&str)` | Open a link in the default browser (used by the Last.fm sign-in). |
| `kill_on_exit(&Child)` | On Windows, tie a child process to Drift's lifetime. No-op elsewhere. |

If you need a new per-OS behavior, add it here so callers stay free of `cfg`.

## Testing without three machines

You usually cannot run all three. CI does. Keep platform branches small, covered by compile checks on each OS, and mention in your pull request which platform you actually ran.
