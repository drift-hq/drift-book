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

## Customizing the status

Everything under `[discord]` besides `client_id` is optional. The defaults give the look described above.

```toml
[discord]
client_id = "123456789012345678"
details = "{title}"            # first line
state = "{artist}"             # second line
large_text = "{album}"         # hover text on the cover
status_display = "details"     # which line follows "Listening to": "name", "details" or "state"
show_cover = true
show_progress = true           # progress bar and elapsed time
button_label = "Listen Along"  # an empty label or url hides the button
button_url = "{url}"
```

These placeholders work in any text setting:

| Placeholder | Replaced with |
| --- | --- |
| `{title}` | The song title. |
| `{artist}` | The artist as displayed. |
| `{artists}` | Each credited artist, separated by commas. |
| `{album}` | The album, or nothing if the song has none. |
| `{duration}` | The length, like `3:05`. |
| `{id}` | The YouTube id. |
| `{url}` | The link to the song. |

For example, `details = "{artist} - {title}"` with `state = "{album}"` puts the artist and title on the first line and the album on the second.

A line that ends up empty is left out. Discord cuts text to 128 characters and button labels to 32. Unknown placeholders are shown as written. Restart Drift after editing.

## Good to know

* Discord needs to be **running** on the same computer. If it isn't, Drift quietly tries again every few seconds, so starting Discord later works too.
* The status clears when you **pause** or **stop**, and comes back when you resume.
* Songs from your own **local files** that aren't from YouTube don't show a status (there's no cover or link to share).
* Skipping quickly only sends one update, so Discord isn't flooded.
