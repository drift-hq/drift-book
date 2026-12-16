# Ways to Contribute

## Report a bug or suggest an idea

Open an issue on [GitHub](https://github.com/drift-hq/drift). The repository has templates for a **bug report** and a **feature request** in `.github/ISSUE_TEMPLATE/`. Before opening one:

* search the existing issues, so you do not file a duplicate;
* only report things that are about Drift. Problems that live in mpv, yt-dlp or YouTube itself belong with those projects, although it is fine to mention them if Drift handles them badly.

A useful bug report contains the Drift version (`drift --version`), your OS and terminal, the output of `drift --check`, what you did, what you expected and what happened. For playback problems, note any message in the status line, and whether updating yt-dlp changes it.

## Improve the documentation

Drift has two books, the [User Guide](../user-guide/index.html) and this Developer Guide. Both live in the **`drift-book`** repository, next to the Drift code's own README and `docs/` folder. Documentation fixes are small, easy to review and valuable. See [Building these books](#building-these-books) below.

## Fix a bug or add a feature

1. Look through open issues for something you want to take, or open one to discuss your idea first. For anything larger than a small fix, talking first saves you from building something that will not be accepted.
2. Read the relevant chapter of this book and the [Cookbook](ch06-00-cookbook.md).
3. Follow the [pull request workflow](ch07-02-pr-workflow.md).

Read the [LLM policy](ch07-03-llm-policy.md) before you start if you plan to use an AI tool at all.

## Add yourself to CONTRIBUTORS.md

If this is your first contribution, the pull request template asks you to add yourself to `CONTRIBUTORS.md`.

## Building these books

Both books are [mdBook](https://rust-lang.github.io/mdBook/) projects, the same tool that produces the Rust book. In the `drift-book` repository:

```console
$ cargo install mdbook         # once; or download a release binary
$ ./build.sh                   # builds both books and a landing page into site/
$ mdbook serve user-guide --open        # live preview of one book
$ mdbook serve developer-guide --open
```

Chapters are Markdown files in `user-guide/src/` and `developer-guide/src/`. Each has a `SUMMARY.md` that is the table of contents. Add a chapter by creating the file and listing it in `SUMMARY.md`. Use `rust,ignore` on Rust code fences, since the snippets are excerpts, not complete programs.

Some pages are copied or generated from the Drift source: the hooks guide, the MPRIS guide, the changelog and the default key tables. After a Drift release, refresh them with:

```console
$ scripts/sync.py /path/to/drift
```
