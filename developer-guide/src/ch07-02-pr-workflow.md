# The Pull Request Workflow

## 1. Fork and branch

Fork the repository, clone your fork and create a branch named for the change:

```console
$ git clone https://github.com/<you>/drift.git
$ cd drift
$ git switch -c fix-seek-past-end
```

## 2. Make a small, focused change

The project's rule is **small and focused**. A pull request should do one thing. Drive-by cleanups, mass renames and unrelated reformatting are closed. If you see something else worth fixing, make it a separate pull request.

Follow the [code conventions](ch07-04-conventions.md) and the matching [cookbook](ch06-00-cookbook.md) recipe so that help text, README and changelog are updated together with the code.

## 3. Test it, and show that you tested it

`CONTRIBUTING.md` says: *make sure to test the feature or bugfix that you have implemented and show this in the PR.* Concretely:

* add or update tests where the behavior can be tested without a network;
* run the player yourself, in a [sandbox](ch01-03-sandbox.md), and try the thing;
* say what you ran in the pull request: OS, terminal, what you checked.

## 4. Check before you push

```console
$ cargo fmt
$ cargo clippy
$ cargo build      # no new warnings
$ cargo test
```

CI builds and tests on Linux, macOS and Windows, so avoid platform assumptions (see [Cross-Platform Notes](ch07-05-cross-platform.md)).

## 5. Write the commit messages

The checklist asks for **conventional commits**:

```text
fix: do not seek past the end of a song
feat: add :mute command
docs: explain the session lock
refactor: split engine.rs into load and event handling
```

The release notes are generated from labels (`.github/release.yml` groups pull requests into *Features*, *Fixes* and *Other changes*), so be accurate about what kind of change it is.

## 6. Open the pull request

The template has these sections. Fill every one, in your own words:

| Section | What to write |
| --- | --- |
| **What** | A short description of the change. |
| **Why** | The motivation, or a link such as `Closes #123`. |
| **How it was tested** | OS and terminal, what you ran, what you checked. |
| **AI usage** | One of three boxes, and the tool and purpose. See the [LLM policy](ch07-03-llm-policy.md). |
| **Checklist** | Builds cleanly, `fmt` and `clippy` clean, tested locally, conventional commits, docs and README updated, policy read. |

## 7. Review

Expect questions. You are expected to be able to explain why the code works the way it does. Push follow-up commits to the same branch; the pull request updates itself.

Dependabot is configured for dependency updates (`.github/dependabot.yml`), and its pull requests are excluded from the release notes.
