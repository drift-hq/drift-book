# Configuration

Everything the user can set lives in one TOML file, `config.toml`, in the config directory. `src/config/mod.rs` defines its shape. The user-facing reference is [Appendix D](appendix-04-config.md); this chapter explains how the code treats it.

## One struct per section

<span class="filename">Filename: src/config/mod.rs</span>

```rust,ignore
#[derive(Debug, Clone, Default, Deserialize)]
#[serde(default)]
pub struct Config {
    pub playback: Playback,
    pub artist: Artist,
    pub ui: Ui,
    pub visualizer: Visualizer,
    pub discord: Discord,
    pub lastfm: Lastfm,
    pub listenbrainz: Listenbrainz,
    pub audio: Audio,
    pub local: Local,
    pub hooks: Vec<Hook>,
    pub keys: HashMap<String, Keys>,
    #[serde(skip)]
    pub keymap: Keymap,
}
```

Every section struct is also `#[serde(default)]`, which has two effects that users depend on:

* A **missing section** uses its defaults. People with an older `config.toml` do not need to add new sections.
* A **missing key** inside a section uses that key's default.

Unknown keys are ignored (no `deny_unknown_fields`), so a config written by a newer Drift still loads in an older one.

## Loading, validating and failing softly

`Config::load` never panics and never refuses to start:

| Situation | Result |
| --- | --- |
| No file | Defaults, no warning. The setup wizard handles this case. |
| Cannot read the file | Defaults and a "cannot read" warning. |
| Invalid TOML or wrong types | The file is renamed to `config.toml.bak`, defaults are used, and the warning says why. |
| Valid TOML | Sections are sanitised, then the keymap is built. |

Sanitising fixes values that parse but make no sense:

* `playback.volume` is clamped to 100.
* `seek_step` and `volume_step` must be finite and above zero, otherwise 5; `volume_step` is capped at 100.
* `ui.layout` must be 1 or 2, otherwise 1, with a warning.
* `visualizer.command` must not be blank (otherwise `cava`) and `visualizer.bars` must be 1 to 256 (otherwise 32), with a warning.

The `[keys]` section is converted into a `Keymap` by `Keymap::build`. If it fails (unknown action, bad key name, two actions on one key, or one sequence being the prefix of another), the warning explains and **the default keys are used** so that Drift is still usable.

> [!NOTE]
> The warnings are returned, not printed, because `App::new` runs before the terminal is initialised. `App` shows the first one in the status bar.

## Colors

`ui.accent` is deserialised through `deserialize_color`, which accepts anything ratatui's `Color::from_str` does: names like `"cyan"` and `"light-green"`, and hex like `"#FF8800"`.

## Directories with `~`

`audio.download_dir` and `local.dir` go through `resolve_dir`: `~` and `~/...` expand to the home directory, `~user` is an error, relative paths are resolved from the current working directory, and an empty string is an error that names the setting. Methods like `Audio::download_directory()` return `Result<PathBuf, String>`, and the caller shows the message in the status bar.

`Local::directory()` falls back to the download directory when `dir` is empty. That is how "everything you download is playable offline" works without any extra setup.

## Helper methods keep policy out of callers

The config structs carry the small decisions, so the same rule is not repeated elsewhere:

| Method | Rule |
| --- | --- |
| `Audio::should_download(duration)` | Only when `download` is on. With a limit of 0 always; with a limit and a known duration, if short enough; with a limit and unknown duration, never (stream). |
| `Audio::cookies()` / `stream_client()` | Trimmed, `None` when empty. |
| `Lastfm::credentials()` | `Some((key, secret))` only when both are non-empty. |
| `Listenbrainz::token()` | `Some` only when non-empty. |
| `Local::playlist_name()` | The configured name, or `"Local Files"` if blank. |
| `Local::extension_set()` | Lowercased, without leading dots, for matching. |

## Config is read once

`App::new` copies what it needs (`audio`, `local`, `keymap`, steps, accent, layout) into fields, and `Hooks`, the scrobbler and Discord get their own settings at construction. Drift does not watch the file. The documented behavior is "restart Drift after editing".

## Drift does not rewrite your config

The [first-run wizard](ch04-06-setup-wizard.md) writes `config.toml`, and only when there is none. `Config::render` builds that file from the wizard's answers, with explanatory comments. That means:

* a user's own comments and ordering are never lost;
* a new setting added in a later version does **not** appear in existing files, so every new option needs a default that behaves well when absent;
* the README tells users to add new sections by hand.

There is exactly one other writer, described next.

## Legacy migration

`config::migrate_legacy()` runs at startup. Very old versions stored `volume`, `shuffle`, `repeat`, `autoplay`, the queue and the playback position as **top-level keys** in `config.toml`. The function detects that shape (no `[playback]` table, but a `queue` or `position` key), moves the queue and position into `session.json` if there is none yet, and rewrites `config.toml` in the current layout.

Together with `Store::dir()`, which renames an old `ytm-tui` folder to `drift` when the new one does not exist, this keeps people who started on the project's earlier layout from losing anything. If you change the file layout again, extend these functions instead of breaking old installs.

## Adding an option

See [Add a Config Option](ch06-03-add-config.md) for the checklist.
