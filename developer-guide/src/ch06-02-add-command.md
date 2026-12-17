# Add a Command

**Goal:** a new `:` command, for example `:mute`.

1. **Add a variant** to `enum Command` in `src/app/command.rs`. Use typed arguments (`Amount`, `Option<usize>`, a new small enum) rather than raw strings where you can.
2. **Parse it.** Add an arm to the `match` in `parse`, with its aliases:

   ```rust,ignore
   "mute" | "m" => Mute,
   ```

   Return `Err("usage: :mute ...")` for bad arguments so the status bar explains.
3. **Complete it.** Add the **primary** name to `COMMAND_NAMES` (aliases are not completed).
4. **Run it.** Add an arm to `App::exec` in `src/app/command_line.rs`. The compiler requires this.
5. **Describe it in the palette and help.** Add a line to `CMD_INFO` in `src/ui/overlays.rs` (one short phrase, with the argument forms after a `·`) and to `HELP_CMDS` in `src/ui/help.rs`.
6. **Document it.** The command table in `README.md`, [Appendix C](appendix-03-commands.md), and `CHANGELOG.md`.
7. **Test it.** `command.rs` has parser tests of the form `parse("...")` and asserting the result; add valid and invalid cases. Add an app-level test if `exec` has behavior worth pinning.

## A command that needs a name

If the user must type a free-form name, consider a menu entry that calls `prefill_command("yourcmd ")` so the user can edit the text.
