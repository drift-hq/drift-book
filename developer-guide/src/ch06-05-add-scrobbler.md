# Add a Scrobbling Service

**Goal:** support another service that records listens.

1. **Config.** Add a section struct to `src/config/mod.rs` (like `Listenbrainz`) with a method returning `Option<...>` that is `Some` only when the service is fully configured. Add it to `Config`.
2. **Backend module.** Create `src/integrations/yourservice.rs` with a type implementing `scrobble::Backend` (see [Scrobbling](ch05-03-scrobbling.md)) and a `connect(&Config section) -> Option<Box<dyn Backend>>` that returns `None` when not configured.
   * Use `scrobble::build_agent(TIMEOUT)` for the HTTP agent. It returns non-2xx statuses as responses so you can read the error body.
   * Map failures carefully to `ApiError::Temporary`, `Auth` or `Rejected`; the worker's behavior depends on it.
   * Choose `queue_file` (for example `yourservice_queue.json`), `batch_size`, and `max_age_secs`.
3. **Register it** in the `backends` array in `Scrobbler::new`.
4. **Declare the module** in `main.rs`.
5. **Documentation.** README section, [Appendix D](appendix-04-config.md), `CHANGELOG.md`, and the wizard if appropriate.
6. **Tests.** Test request-building and response-parsing as pure functions. The shared queue and retry logic already has tests in `integrations/scrobble/tests.rs`; you do not need to repeat them.

If the service needs a sign-in flow, follow `lastfm.rs`: `begin_login` and `finish_login`, a session file in the config directory, and a `--yourservice-login` flag in the `Cli` struct's `action` group.
