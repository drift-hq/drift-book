# Installing Drift

Installing takes two steps: get **Drift** itself, and make sure **mpv** and **yt-dlp** are installed. Pick the section that matches your computer.

| If you use... | The easiest way |
| --- | --- |
| Arch Linux or a derivative | [Arch (AUR)](#arch-linux-aur) |
| Debian, Ubuntu, Fedora, openSUSE, Void, Alpine or Gentoo | [The install script](#the-install-script) |
| Any Linux or macOS, no building | [A prebuilt download](#a-prebuilt-download) |
| NixOS or Nix | [Nix](#nix) |
| Windows | [Windows](#windows) |
| You like Rust | [Build from source](#build-from-source) |

## Arch Linux (AUR)

```console
$ yay -S driftmusic-git
```

Any AUR helper works. `mpv` and `yt-dlp` are installed for you.

## The install script

This works on Arch, Debian and Ubuntu, Fedora, openSUSE, Void, Alpine and Gentoo. It installs mpv and yt-dlp and then builds Drift.

```console
$ git clone https://github.com/drift-hq/drift.git
$ cd drift
$ ./install.sh
```

## A prebuilt download

1. Go to the [latest release](https://github.com/drift-hq/drift/releases/latest) and download the file for your computer: Linux or macOS, Intel/AMD (x86_64) or ARM.
2. Unpack it and put `drift` somewhere on your `PATH`:

   ```console
   $ tar xzf drift-*.tar.gz
   $ sudo mv drift-*/drift /usr/local/bin/
   ```

3. Install mpv and yt-dlp, see [below](#installing-mpv-and-yt-dlp).

Each download has a `.sha256` file beside it, if you want to verify it.

## Nix

```console
$ nix run github:drift-hq/drift
```

The flake already makes `mpv` and `yt-dlp` available to Drift, so there is nothing else to install.

## Windows

There is no ready-made Windows download yet, so you build Drift once from source:

1. Install [Rust](https://rustup.rs/) (version 1.88 or newer).
2. Install the helpers: `winget install mpv.net yt-dlp.yt-dlp` (or `scoop install mpv yt-dlp`).
3. In a terminal:

   ```console
   > git clone https://github.com/drift-hq/drift.git
   > cd drift
   > cargo install --path .
   ```

## Build from source

You need [Rust](https://rustup.rs/) 1.88 or newer, plus mpv and yt-dlp.

```console
$ git clone https://github.com/drift-hq/drift.git
$ cd drift
$ cargo install --path .
```

This puts `drift` in `~/.cargo/bin/`. If your shell says `drift: command not found`, add that folder to your `PATH`.

## Installing mpv and yt-dlp

If you used the AUR, the install script or Nix, skip this. Otherwise:

| System | Commands |
| --- | --- |
| Debian / Ubuntu | `sudo apt install mpv` then `pipx install yt-dlp` |
| Arch | `sudo pacman -S mpv yt-dlp` |
| macOS (Homebrew) | `brew install mpv yt-dlp` |
| Windows | `winget install mpv.net yt-dlp.yt-dlp` or `scoop install mpv yt-dlp` |

## Check that it worked

```console
$ drift --check
ok       mpv: mpv 0.38.0 Copyright © 2000-2024 mpv/MPlayer/mplayer2 projects
ok       yt-dlp: 2026.11.01
```

If a line starts with `MISSING`, that program isn't installed (or isn't on your `PATH`). Install it and run the check again.

> [!TIP]
> yt-dlp needs updating from time to time, because YouTube changes often. If songs suddenly stop playing, updating yt-dlp is the first thing to try.

## Tab completion for your shell (optional)

Drift can print completion scripts so that pressing Tab completes `drift --che…`:

```console
$ drift --completions bash > ~/.local/share/bash-completion/completions/drift
$ drift --completions zsh  > ~/.zfunc/_drift
$ drift --completions fish > ~/.config/fish/completions/drift.fish
```

For zsh, `~/.zfunc` must be in your `fpath` before `compinit` runs. Restart your shell afterwards. `elvish` and `powershell` also work.

Next: [Your First Launch](first-launch.md).
