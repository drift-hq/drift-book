# Cookbook

Step-by-step recipes for the changes people make most often. Each one lists *every* place that needs to change, because the commonest bug in a pull request is a feature that works but is missing from the help screen, the README or the tests.

* [Add a Key Binding Action](ch06-01-add-action.md)
* [Add a Command](ch06-02-add-command.md)
* [Add a Config Option](ch06-03-add-config.md)
* [Add a Background Task](ch06-04-add-background-task.md)
* [Add a Scrobbling Service](ch06-05-add-scrobbler.md)
* [Add a Hook Event](ch06-06-add-hook-event.md)
* [Add a Menu Entry](ch06-07-add-menu-entry.md)
* [Write an App Test](ch06-08-write-test.md)

Whatever you change, finish with `cargo fmt && cargo clippy && cargo test`, and add a line to the `[Unreleased]` section of `CHANGELOG.md`.
