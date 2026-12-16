# Releases and the Changelog

## The changelog

`CHANGELOG.md` follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and Drift uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Contributors add entries to the `[Unreleased]` section as part of their pull request, under:

* **Added**: new features;
* **Changed**: behavior changes;
* **Fixed**: bug fixes;
* **Removed**: removed features.

Write entries for users, not for developers: what they can now do, which key or command to use.

## Cutting a release

This is the maintainer's checklist, derived from the repository's workflows.

1. Move the `[Unreleased]` entries under a new version heading with the date.
2. Bump `version` in `Cargo.toml` (and let `Cargo.lock` update).
3. Check that the version in `flake.nix` matches, since the flake sets its own `version` string.
4. Run `cargo fmt`, `cargo clippy`, `cargo test` and a `cargo build --release --locked`.
5. Commit, then create and push a tag starting with `v`, for example `v1.8.0`.

```console
$ git tag v1.8.0
$ git push origin v1.8.0
```

## What the release workflow does

`.github/workflows/release.yml` runs on tags matching `v*`:

1. **Build matrix** on four runners: x86_64 Linux, ARM Linux (`ubuntu-24.04-arm`), and x86_64 and Apple Silicon macOS. Each runs `cargo build --release --locked --target <target>`.
2. **Package** a folder named `drift-<tag>-<target>` containing the binary, `LICENSE` and `README.md`, as a `.tar.gz`, with a `.sha256` file beside it (`sha256sum` on Linux, `shasum -a 256` on macOS).
3. **Publish** a GitHub release with the archives attached. The release notes are generated from pull request labels using `.github/release.yml`: `enhancement` is *Features*, `bug` is *Fixes* and everything else is *Other changes*, with Dependabot excluded.

Because `--locked` is used, `Cargo.lock` must be committed and up to date or the release build fails.

> [!NOTE]
> There is no Windows build in the release matrix. Windows users build from source, which CI verifies on every pull request.

## Other distribution channels

* **AUR:** the `driftmusic-git` package builds from the repository.
* **Nix:** `nix run github:drift-hq/drift` uses `flake.nix`.
* **install.sh:** installs dependencies for many distributions and builds with cargo.

None of these needs action at release time, apart from keeping `flake.nix` in step.
