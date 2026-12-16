# Discord Rich Presence

Let your friends see what you're listening to. Your Discord status shows:

* the song, artist and album;
* the **cover art**;
* a **progress bar**;
* a **Listen Along** button that opens the song.

It is **off by default**.

## Setting it up (two minutes)

1. Go to <https://discord.com/developers/applications> and create a **New Application**. Its **name** is what Discord shows after "Listening to", so something like "Drift" is a good choice.
2. Copy the **Application ID**.
3. Add it to `config.toml`:

   ```toml
   [discord]
   client_id = "123456789012345678"
   ```

4. Restart Drift.

## Good to know

* Discord needs to be **running** on the same computer. If it isn't, Drift quietly tries again every few seconds, so starting Discord later works too.
* The status clears when you **pause** or **stop**, and comes back when you resume.
* Songs from your own **local files** that aren't from YouTube don't show a status (there's no cover or link to share).
* Skipping quickly only sends one update, so Discord isn't flooded.
