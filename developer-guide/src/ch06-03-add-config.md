# Add a Config Option

**Goal:** a new setting, for example `[playback] fade_seconds`.

1. **Add the field** to the right struct in `src/config/mod.rs`, and to its `impl Default`. Pick a default that reproduces the old behavior, because existing `config.toml` files will not contain the key.
2. **Validate** in the struct's `sanitize` (if it has one) when some values are nonsense. Prefer clamping to refusing; refusing renames the user's whole config to `.bak`.
3. **Use it.** `App::new` copies values out of `Config`. Put policy in a method on the config struct (as `Audio::should_download` does) instead of repeating it in callers.
4. **Wizard.** If new users should be asked about it, add a step in `src/config/setup/mod.rs` and render it in `Config::render`. If not, leave it to hand editing.
5. **Document it.** `README.md` (the sample config block and explanation), [Appendix D](appendix-04-config.md), and `CHANGELOG.md`.
6. **Test it.** `config.rs` has tests that parse TOML snippets. Add one for the default, one for a custom value and one for an invalid value.

> [!NOTE]
> Never make the config the only place a runtime-changed value lives. Drift does not write `config.toml` after startup, so something like the current volume belongs in `App` (and in `session.json` if it should persist).

## Per-run values vs. saved values

* **Setting** the user chooses: `config.toml`.
* **State** Drift should remember, such as the queue and position: `session.json` (or `history.json`, `playlists.json`).

Do not mix them.
