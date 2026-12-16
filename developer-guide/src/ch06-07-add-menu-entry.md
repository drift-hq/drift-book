# Add a Menu Entry

**Goal:** a new item in the `G` menu, for example *Copy link*.

1. **Declare the action.** Add a variant to `MenuAction` in `src/app/types.rs`.
2. **Add the item** in `open_menu` in `src/app/menu.rs`, in the branch for the context it belongs to:

   ```rust,ignore
   items.push(menu_item('y', "Copy link", MenuAction::CopyLink));
   ```

   Choose a hotkey not used by another item *in the same context* (`NO_KEY` for none). Hide the item when it does not apply, as *Show album* is hidden when a song has no album.
3. **Run it.** Add an arm to `run_menu`. It receives the song as `track` (cloned before the menu closed). Prefer calling an existing method that a key or command also uses.
4. **If it needs text from the user**, call `prefill_command("name ")` so the `:` prompt opens with it.
5. **Test.** Open the menu with `press(&mut app, KeyCode::Char('G'))`, press the hotkey, assert on state.
6. **Document** in the help page for menus (`HELP_MENU`) and `CHANGELOG.md`.
