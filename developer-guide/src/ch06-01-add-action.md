# Add a Key Binding Action

**Goal:** a new main-view action, for example `toggle_mute` bound to `m`.

1. **Declare it.** Add a variant to `enum Action` in `src/config/keys.rs`.
2. **Name and default it.** Add a row to `DEFAULTS`:

   ```rust,ignore
   ("toggle_mute", Action::ToggleMute, &["m"]),
   ```

   The first column is the name users put in `[keys]`. Pick a key that is unused and is not a prefix of (or prefixed by) another binding. `Keymap::default()` builds the defaults with `expect`, so a default that is a prefix of another (or the reverse) panics and fails `cargo test`.
3. **Handle it.** Add an arm in `run_action` in `src/app/input.rs`, calling a method on `App`. The compiler will point you there because the `match` is exhaustive. Put the method in the `app/` file that matches its topic.
4. **Say whether it needs a row.** If it makes no sense on an empty list or when a filter hides every row, add it to `Action::needs_row()`.
5. **Use the count if it makes sense.** `run_action` receives `n: Option<usize>`; actions such as `MoveDown` and `SeekForward` use it.
6. **Document it.**
   * the help tables in `src/ui/help.rs` (`HELP_NAV`, `HELP_PLAY`, `HELP_LIBRARY`, ...);
   * the keybind tables and the *Custom keys* action table in `README.md`;
   * [Appendix B](appendix-02-keys.md) of this book;
   * `CHANGELOG.md`.
7. **Test it.** See [Write an App Test](ch06-08-write-test.md). Press the key with `press(&mut app, KeyCode::Char('m'))` and assert on state. Add a case to the custom-key test if the action has unusual binding rules.

> [!WARNING]
> A key that is already another action's default is not an error when both are defaults: `Keymap::build` silently skips the second one, so your new binding would simply not work. Check the table in Appendix B before choosing.

## Fixed-key contexts

Popups, the prompt and fullscreen lyrics do not use `Action`s. To add a key there, edit that mode's handler (`key_menu`, `key_lyrics`, ...) and its on-screen hint.
