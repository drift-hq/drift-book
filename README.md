<div align="center">

<h1>The Drift Book</h1>

<p align="center">
  <a href="https://drift-hq.github.io/drift-book/user-guide/">User Guide</a>
  ·
  <a href="https://drift-hq.github.io/drift-book/developer-guide/">Developer Guide</a>
  ·
  <a href="https://github.com/drift-hq/drift">Drift</a>
</p>

[![Docs](https://img.shields.io/github/actions/workflow/status/drift-hq/drift-book/docs.yml?branch=main&style=flat-square&label=docs)](https://github.com/drift-hq/drift-book/actions/workflows/docs.yml)
[![License](https://img.shields.io/github/license/drift-hq/drift-book?style=flat-square&label=license)](LICENSE)

### Documentation for Drift, a YouTube Music player for your terminal

</div>

This repository holds two [mdBook](https://rust-lang.github.io/mdBook/) books and a landing page that links them:

* **[The Drift User Guide](https://drift-hq.github.io/drift-book/user-guide/)** covers installing Drift, everyday listening, offline music, integrations (MPRIS, Last.fm, ListenBrainz, Discord, hooks), customization and a full reference.
* **[The Drift Developer Guide](https://drift-hq.github.io/drift-book/developer-guide/)** covers how Drift works inside, its core subsystems, a cookbook for common changes, and how to contribute.

## Layout

| Path | Contents |
| --- | --- |
| `user-guide/` | The User Guide. Pages are in `src/`, settings in `book.toml`. |
| `developer-guide/` | The Developer Guide, same structure. |
| `landing/index.html` | The site's front page, linking to both books. |
| `scripts/sync.py` | Refreshes pages copied or generated from the Drift source. |
| `build.sh` | Builds both books and the landing page into `site/`. |
| `.github/workflows/docs.yml` | Builds on every push and pull request, deploys `main` to GitHub Pages. |

## Building

You need [mdBook](https://rust-lang.github.io/mdBook/guide/installation.html). CI uses version 0.5.4.

```sh
cargo install mdbook
./build.sh                          # build everything into site/
python3 -m http.server -d site      # preview at http://localhost:8000
```

To preview one book with live reload:

```sh
mdbook serve user-guide --open
mdbook serve developer-guide --open
```

To build for hosting under a sub-path, set `SITE_URL`, for example `SITE_URL=/drift-book ./build.sh`.

## Editing

Each chapter is a Markdown file in `<book>/src/`, and `<book>/src/SUMMARY.md` is the table of contents. To add a page, create the file and add it to `SUMMARY.md`. Missing files are an error, not created automatically.

Style for each book:

* **User Guide:** friendly and task-first, with short pages. Say what to press and what happens.
* **Developer Guide:** explain why as well as what, and name the file or function involved. Mark Rust code fences as `rust,ignore`.

## Keeping in sync with Drift

Some pages come from the Drift repository: the hooks guide, the MPRIS guide, the changelog and the default key tables (generated from `src/config/keys.rs`). After a change to Drift, run:

```sh
scripts/sync.py /path/to/drift
```

and commit what changed.

The command tables and settings reference are written by hand. When Drift gains a command or setting, update `user-guide/src/ref-commands.md`, `user-guide/src/ref-settings.md` and the matching Developer Guide appendices (`appendix-03-commands.md`, `appendix-04-config.md`).

## Publishing

Pushes to `main` deploy to GitHub Pages at <https://drift-hq.github.io/drift-book/>. Pull requests are built but not deployed. In the repository settings, **Pages → Source** must be set to **GitHub Actions**.

## Contributing

Fixes and new pages are welcome as pull requests. For contributing to Drift itself, see the [Contributing chapter](https://drift-hq.github.io/drift-book/developer-guide/ch07-00-contributing.html) of the Developer Guide.

## License

[GPL-3.0](LICENSE), the same as Drift.
