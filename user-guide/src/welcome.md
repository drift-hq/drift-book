# Welcome to Drift

Drift lets you search for any song, album or playlist on YouTube Music and play it right in your terminal. It looks roughly like this (a sketch, the real thing has your colors and more detail):

```text
 Results   Queue   Playlists   Recent   Most Played
 ──────────────────────────────────────────────────────────
   #  Title                      Artist              Time
 ▎ 1  Get Lucky                  Daft Punk           6:09
   2  One More Time              Daft Punk           5:20
   3  Instant Crush              Daft Punk           5:37
   4  Around the World           Daft Punk           3:49
 ──────────────────────────────────────────────────────────
 ▶ Get Lucky — Daft Punk  ♥          1:12 ━━━━━━────── 6:09
   vol 80   shuffle off   repeat off
```

## Why you might like it

* **No sign-in.** Just search and play. Nothing to create, nothing to log into.
* **Fast and light.** It starts instantly and the next song is prepared while the current one plays.
* **Keyboard first.** If you know Vim, you already know most of the keys: `j` and `k` to move, `/` to search, `:` for commands. If you don't, the keys are easy to learn and `?` always shows help.
* **Your music, your way.** Queues, playlists, a Liked Songs list, listening history, lyrics, cover art, downloads and offline playback.
* **Plays well with others.** Media keys, Waybar, Discord, Last.fm and ListenBrainz all work.

## What you need

Drift needs two free helper programs, which this guide shows you how to install:

* **mpv** plays the sound.
* **yt-dlp** finds the audio on YouTube.

You also need a terminal. Any modern one works. A few (Kitty, iTerm2, WezTerm and others) can show real cover art, but that is optional.

## How to read this guide

You don't have to read it in order.

* **New here?** Read [Installing Drift](install.md), then [Your First Five Minutes](first-five-minutes.md). That is all you need to start listening.
* **Looking for something?** Use the search box at the top left, or press `s` while reading. The [Cheat Sheet](cheat-sheet.md) lists every key you will use day to day on one page.
* **Want to do something specific?** [How Do I…?](how-do-i.md) lists common tasks and where they are explained.
* **Something wrong?** Go to [Troubleshooting](troubleshooting.md).

> [!TIP]
> Inside Drift, press `?` at any time to open the built-in help. It has six pages and works with the keyboard alone.

## A note on words

* A **song** is one track.
* The **queue** is your "up next" list.
* A **playlist** is a list you save and name.
* A **view** is one of the five tabs: Results, Queue, Playlists, Recently Played and Most Played.
* A **key** like `Ctrl-d` means hold Control and press `d`. `gg` means press `g` twice.
