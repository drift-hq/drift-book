# Troubleshooting

Find your symptom, try the fix. The most common cure for playback trouble is updating **yt-dlp**.

## Drift says mpv or yt-dlp is missing

Run:

```console
$ drift --check
```

It shows which one is missing. Install it from the table in [Installing Drift](install.md#installing-mpv-and-yt-dlp), then run the check again.

## `drift: command not found`

The folder with Drift isn't on your `PATH`. If you installed from source, add `~/.cargo/bin`. For a prebuilt download, move `drift` to `/usr/local/bin/` as shown in [Installing Drift](install.md).

## Songs won't play, or take a long time to start

1. **Update yt-dlp.** YouTube changes constantly, and an old yt-dlp stops working:
   ```console
   $ pipx upgrade yt-dlp
   ```
   (or `yt-dlp -U`, or your package manager).
2. Check your internet connection.
3. Still slow? Try a different streaming method. Add this to `config.toml` and restart Drift:
   ```toml
   [audio]
   stream_client = "android_vr"
   ```
4. Set up a [download-first](config.md#streaming-and-downloading) mode if your connection is flaky: `download = true`.

If one song fails, Drift skips to the next. If **three in a row** fail, it stops and shows the reason.

## "Sign in to confirm you're not a bot"

YouTube wants proof that you're a person. Tell yt-dlp to borrow your browser's login. Use a browser where you're signed in to YouTube:

```toml
[audio]
cookies_from_browser = "firefox"
```

(Use `"chrome"`, `"chromium"`, `"brave"` and so on if that's what you use.) Restart Drift. Updating yt-dlp helps too.

## Search fails

Check your internet. If the main search fails, Drift automatically tries a backup method, so you'll usually still get results. If both fail the status line shows both reasons.

## The lyrics panel doesn't open

It needs a window at least **70 characters wide**. Make the terminal wider, or press `F` for fullscreen lyrics. Not every song has lyrics; those show "No lyrics".

## Cover art looks blocky or is missing

* Press `F` twice from the player to open the cover view.
* **Blocky colored squares** means your terminal doesn't support (or doesn't report) a graphics protocol. Drift needs Kitty, iTerm2 or Sixel support to show a sharp picture. Terminals such as Kitty, WezTerm and iTerm2 have it.
* **"Cover art unavailable"** means the thumbnail couldn't be downloaded. Check your connection.
* In a very short window the cover is hidden. Make the window taller.

## Plays don't show up on Last.fm

* Did Drift show a Last.fm message in the status line?
* Are **both** `api_key` and `api_secret` set in `[lastfm]`?
* Did `drift --lastfm-login` finish (you pressed Allow, then Enter)?
* Songs under 30 seconds never scrobble. Last.fm can also take a minute to show new plays.

## Plays don't show up on ListenBrainz

* Did Drift show a ListenBrainz message?
* Is `token` under `[listenbrainz]` your *current* user token from <https://listenbrainz.org/settings/>?
* Songs under 30 seconds never scrobble, and new listens can take a minute to appear.

## Media keys or Waybar don't see Drift

* On Linux, a D-Bus session must be running (every normal desktop login has one).
* Run `playerctl -l`. Drift should be listed. If it has a number after its name (`drift.instance123`), use that full name.
* Follow the step-by-step [MPRIS reference](ref-mpris.md#troubleshooting).

## Discord doesn't show my song

* Is `client_id` set to your **Application ID**, and did you restart Drift?
* Is Discord running on the same computer?
* Local songs that aren't from YouTube never show up. Paused or stopped playback clears the status.

## `gb` opens the wrong album

Drift looks albums up by name, so it can guess wrong. Search for it yourself with `:album the album name`.

## The first-run setup didn't open

It only runs in an interactive terminal when there's **no** `config.toml`. Move your file out of the way ([Your First Launch](first-launch.md#running-the-setup-again)).

## My settings seem to be ignored

* Did you restart Drift? Changes only apply on start.
* Is the file in the right place? See [The Settings File](config.md#where-is-it).
* Look at the status line right after starting. If the file has an error, Drift says so and renames it to `config.toml.bak`.
* A setting whose section is missing from an old file just uses the default. Add the section by hand.

## Playlists or history disappeared

Drift never deletes them. If a file is damaged, Drift renames it to `playlists.json.bak` (or similar) and starts empty so it can't lose anything. Look in [Drift's folders](ref-files.md) for the `.bak` file and rename it back.

## I opened Drift twice and something looks off

That's fine. Only the first window saves and restores your session. Playlists and play counts from both are merged.

## Still stuck?

Open an issue at <https://github.com/drift-hq/drift/issues>. The more of the following you include, the faster it can be fixed.

### Collecting information for a bug report

1. **Versions.** Run these and paste the output:

   ```console
   $ drift --version
   $ drift --check
   $ mpv --version | head -1
   ```

   `drift --check` also shows your yt-dlp version.

2. **Your system.** The operating system and version, the terminal (Kitty, Alacritty, Windows Terminal...), and how you installed Drift (AUR, install script, download, Nix, source).

3. **What happened.** What you did, step by step, what you expected, and what you got instead. Copy any message from the status line word for word.

4. **Messages after quitting.** Drift has no log file. Errors that happen while it shuts down are printed in the terminal after the player closes, as lines starting with `error:`, `warning:` or `drift:`. Copy those too.

5. **Playback problems.** If a song won't play, include its YouTube link (press `G`, then `i` for Song info) and try the song directly with yt-dlp:

   ```console
   $ yt-dlp -F "https://music.youtube.com/watch?v=VIDEO_ID"
   ```

   Include the end of the output if it fails.

6. **Settings, if they might matter.** Paste the relevant part of `config.toml`. Remove `api_key`, `api_secret`, `token` and `client_id` values first.

> [!TIP]
> To check whether your settings cause the problem, start Drift with an empty, temporary folder:
>
> ```console
> $ DRIFT_CONFIG_DIR=/tmp/drift-test DRIFT_STATE_DIR=/tmp/drift-test drift
> ```
>
> If the problem goes away, it's in your settings or library files.
