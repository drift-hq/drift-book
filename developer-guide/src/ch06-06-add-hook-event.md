# Add a Hook Event

**Goal:** let users run programs on a new event, for example `queue_empty`.

1. **Declare it.** Add a variant to `Event` in `src/integrations/hooks.rs`, add it to `Event::ALL` (the array length changes), and give it a name in `Event::name`. The error message for unknown events is generated from `ALL`, so it updates itself.
2. **Fire it** at the single place the thing happens: `self.fire_hook(Event::QueueEmpty)` for song-related events, or `self.hooks.fire(event, self.hook_context(None).var("name", value))` when you need extra values.
   * Prefer firing from **state transitions** (as `sync_hooks` does) when many code paths can cause the change.
   * Fire after the change succeeded, as `set_like` does after saving.
3. **Extra values** are added with `.var("name", value)`. Names are lowercase and become both `{name}` and `DRIFT_NAME`.
4. **Document it** in `docs/hooks.md` (events table and placeholder table), the README, [Appendix G](appendix-07-hooks.md) and `CHANGELOG.md`.
5. **Test** in `hooks.rs`: parsing the new name (`"queue-empty".parse::<Event>()`), and, if you added values, that the placeholders expand.
