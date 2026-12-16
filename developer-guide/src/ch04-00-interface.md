# The Interface

Drift's interface has three layers:

1. **Input** turns terminal key events into meaning: [Key Handling and the Keymap](ch04-01-keys.md) and [The Command Line](ch04-02-commands.md).
2. **State** decides what that meaning does. That is the `App` you met in the last part.
3. **Output** draws the state: [Rendering with ratatui](ch04-03-rendering.md), [Lists, Filters and Menus](ch04-04-lists-filters-menus.md) and [Lyrics and Cover Art](ch04-05-lyrics-cover.md).

The first-run wizard in [The First-Run Setup](ch04-06-setup-wizard.md) is a separate mini-application with its own event loop.
