# Write an App Test

## Kinds of tests

| Kind | Where | Use for |
| --- | --- | --- |
| Pure unit tests | `#[cfg(test)] mod tests` in the module | Parsers, formatting, merging, anything that needs no `App`. Prefer these. |
| App tests | `src/app/tests/mod.rs` | Behavior across keys, state and persistence. |
| Render tests | `src/ui/tests/` tests | Layout using ratatui's `TestBackend`. |

## The app test harness

`src/app/tests/mod.rs` has two helpers:

```rust,ignore
fn track(id: &str, title: &str) -> Track { /* a Track with duration 100 */ }

fn press(app: &mut App, code: KeyCode) {
    app.on_key(KeyEvent::new(code, KeyModifiers::NONE));
}
```

Because the tests change process-wide environment variables, most checks are ordinary functions (`check_likes`, `check_sleep_timer`, ...) called in sequence from **one** `#[test]`, which first points the sandbox variables at a temporary directory:

```rust,ignore
let dir = std::env::temp_dir().join(format!("drift-test-{}", std::process::id()));
std::fs::create_dir_all(&dir).unwrap();
std::env::set_var("DRIFT_CONFIG_DIR", &dir);
std::env::set_var("DRIFT_STATE_DIR", &dir);

let (tx, _rx) = mpsc::channel();
let mut app = App::new(tx);
```

Tests run in parallel threads inside one process, so separate `#[test]`s that set environment variables would race. Add a new `check_*` function and call it from the main test, or write a separate test that does not need the environment.

## Driving the app

* **Set state directly.** Fields are visible to the `app` module's tests: `app.queue = vec![...]`, `app.view = View::Results`, `app.set_selected(0)`.
* **Send keys.** `press(&mut app, KeyCode::Char('f'))`. Remember to reset `app.keymap = Keymap::default()`, `app.pending.clear()` and `app.mode = Mode::Normal` if an earlier check left them changed.
* **Fire events yourself.** There is no mpv in tests. To simulate playback, call `app.on_event(AppEvent::Player(app.player_gen, PlayerEvent::FileLoaded))`, or `app.on_player(...)`, and assert on `play_state`.
* **Assert on status.** `app.status.as_ref().unwrap().text` is how most user-facing messages are checked.
* **Check files.** Playlists, history and session save to the sandbox directory, so a test can read `playlists.json` back.

## What good tests look like

The contributing rules say tests should check **outcomes**, not trivia:

```rust,ignore
press(&mut app, KeyCode::Char('K'));
let ids: Vec<&str> = app.store.playlists["mix"].iter().map(|t| t.id.as_str()).collect();
assert_eq!(ids, ["aaaaaaaaaaa", "ccccccccccc", "bbbbbbbbbbb"]);
```

That asserts the actual resulting order. Avoid generated-looking tests that repeat themselves or assert things that are true by construction; the [LLM policy](ch07-03-llm-policy.md) says such tests will be questioned in review.

## Test ids

`is_valid_id` requires exactly 11 characters from `A-Za-z0-9_-`, so test tracks use ids like `"aaaaaaaaaaa"`. A shorter id is silently dropped when a session or history is loaded.
