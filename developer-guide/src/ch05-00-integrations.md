# Features and Integrations

These chapters cover features that reach outside the core player:

* [Downloads and Local Files](ch05-01-downloads-local.md)
* [Media Controls](ch05-02-media-controls.md)
* [Scrobbling](ch05-03-scrobbling.md)
* [Event Hooks](ch05-04-hooks.md)
* [Discord Rich Presence](ch05-05-discord.md)

They share a pattern: a small module with a narrow API, created in `App::new`, fed by a `sync_*` method on each tick, and dropped in `shutdown`. None of them may ever block or crash the player; when they fail they report through the status bar and carry on.
