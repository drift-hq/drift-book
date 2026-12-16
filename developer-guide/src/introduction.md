# Introduction

If you are looking for help *using* Drift rather than working on it, see the [User Guide](../user-guide/index.html).

Drift is a Vim-style terminal music player for YouTube Music. You search, queue and play songs with no account, no login and no browser. It is a single Rust binary of about 18,000 lines that drives two external programs: [mpv](https://mpv.io) plays the audio and [yt-dlp](https://github.com/yt-dlp/yt-dlp) finds playable streams.

Small as that sounds, a player has to coordinate many things at once: a terminal UI that never freezes, a subprocess speaking JSON over a socket, network requests that take seconds, files that several running copies may write, and operating-system media controls on three platforms. Drift keeps all of that manageable with a handful of ideas that this book explains:

* **One thread owns all state.** Background threads never touch the app. They send messages, and the main thread applies them.
* **mpv is a separate process.** Drift talks to it over a Unix socket (or a named pipe on Windows) and treats its output as a stream of events.
* **Everything slow is an event.** Searching, resolving streams, downloading, fetching lyrics and cover art all run on short-lived threads that report back through one channel.
* **Files are written atomically and merged.** Playlists, history and the saved session survive crashes and multiple running copies.
* **Input is data.** Keys map to `Action` values, text commands parse into `Command` values, and both end up in ordinary methods on `App`.

## Who this book is for

This book assumes you can read Rust and have used `cargo`. You do not need to know ratatui, mpv or the YouTube Music API; each is explained where it first matters.

It is written for three kinds of reader:

* **Contributors** who want to fix a bug or add a feature and need to know where things live.
* **Maintainers and reviewers** who want a map of the code and the rules a change has to follow.
* **Curious readers** who want to see how a real, medium-sized terminal application is put together.

## How this book is organized

| Part | What you will find |
| --- | --- |
| [Getting Started](ch01-00-getting-started.md) | Setting up a toolchain, building, running safely against a sandbox, and a map of the source tree. |
| [How Drift Works](ch02-00-how-drift-works.md) | The big picture: the life of a song, threads and events, the event loop, the `App` struct. |
| [Core Subsystems](ch03-00-core-subsystems.md) | The data model, the YouTube Music client, the playback engine, queue logic, persistence and configuration. |
| [The Interface](ch04-00-interface.md) | Keys, the command line, rendering, lists and menus, lyrics and cover art, the setup wizard. |
| [Features and Integrations](ch05-00-integrations.md) | Downloads, local files, media controls, scrobbling, hooks and Discord. |
| [Cookbook](ch06-00-cookbook.md) | Step-by-step recipes for the most common changes. |
| [Contributing](ch07-00-contributing.md) | How to file issues, open pull requests, follow the LLM policy and ship releases. |
| [Appendix](appendix-00.md) | Reference tables for the command line, keys, commands, configuration, files and environment variables. |

If you are in a hurry to change something, read [Setting Up](ch01-01-setup.md), skim [Project Layout](ch01-04-project-layout.md), then jump to the matching recipe in the [Cookbook](ch06-00-cookbook.md).

## Conventions

Paths such as `src/app/engine.rs` are relative to the repository root. Code listings come from the real source, trimmed where needed, and are marked with the file they came from:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
fn main() -> ExitCode {
    let cli = Cli::parse();
    // ...
}
```

Where something differs between platforms the text says so. Tips and warnings look like this:

> [!NOTE]
> Notes point out something worth knowing before you change a piece of code.

> [!WARNING]
> Warnings flag rules that exist for a reason, such as "never block the main thread".

## A word on versions

Drift's behavior and internals change between releases. This book describes the source tree at version 1.7.0, and the [changelog](appendix-10-changelog.md) in the appendix lists what changed and when. If the book and the code ever disagree, the code is right; please open an issue or a pull request against the `drift-book` repository.
