# Frequently Asked Questions

## Do I need a YouTube or Google account?

No. Drift doesn't log in to anything. (If YouTube ever blocks playback, you can optionally lend yt-dlp your browser's login, see [Troubleshooting](troubleshooting.md#sign-in-to-confirm-youre-not-a-bot).)

## Does it cost anything?

No. Drift is free software under the GNU GPL, version 3 or later.

## Is this allowed by YouTube?

Drift isn't affiliated with YouTube, YouTube Music or Google. It uses the same public web interface a browser would use, plus yt-dlp. You're responsible for how you use it.

## Does Drift play video?

No. Audio only.

## Where does the sound come from?

Drift starts **mpv** in the background and gives it the audio. You don't need to configure mpv; Drift ignores your own mpv settings so it behaves the same everywhere.

## Can I use Drift without internet?

Yes, for music you downloaded or have on disk: see [Downloading Songs](downloads.md) and [Playing Your Own Music Files](local-files.md). Searching and streaming need the internet.

## What format are downloads in?

The original audio from YouTube (`.webm` or `.m4a`). Drift doesn't convert or need ffmpeg.

## Can I import my playlists?

Yes. `:import <link>` works with any YouTube or YouTube Music playlist link. See [Finding Music](finding-music.md#importing-a-playlist).

## Can I export my playlists?

They're stored in a plain JSON file, `playlists.json`, which you can copy or read with any tool. See [Where Drift Keeps Its Files](ref-files.md).

## Why does Enter not add the song to my queue?

By design: `Enter` plays the song and carries on down the list you were browsing. Use `a` to queue. See [The Queue](queue.md#queue-or-list-how-it-fits-together).

## Can I change the keys?

Yes, every key in the main view. See [Changing Keys](custom-keys.md).

## Can I use it with a mouse?

Drift is designed for the keyboard.

## Does it work over SSH?

The player and its screen work, but the sound plays on the machine where Drift runs, not on your local computer.

## Does it work on Windows?

Yes, but there's no ready-made download. You build it once from source: see [Installing Drift](install.md#windows).

## How do I update Drift?

Install it the same way you did the first time (new download, `yay -Syu`, `git pull` and `cargo install --path .`). Your settings and library are kept. Check [the changelog](https://github.com/drift-hq/drift/blob/main/CHANGELOG.md) to see what's new.

## Why is a song "Unknown" artist?

That's a local file whose name doesn't follow `Artist - Title`. Rename it, then run `:scan`.

## What's the difference between "Recently Played" and the queue?

The queue is what *will* play. Recently Played is what *did* play.

## Where can I get help or report a bug?

<https://github.com/drift-hq/drift/issues>. See [Troubleshooting](troubleshooting.md#still-stuck) for what to include.

## Can I help build Drift?

Yes! The [Drift Developer Guide](../developer-guide/index.html) and `CONTRIBUTING.md` in the repository explain how.
