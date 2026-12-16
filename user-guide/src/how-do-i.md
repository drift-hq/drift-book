# How Do I…?

Find the task, follow the link. For keys alone, see the [Cheat Sheet](cheat-sheet.md).

## Play music

| I want to… | Quick answer | Details |
| --- | --- | --- |
| Play a song | `/`, type, `Enter`, then `Enter` on a song | [Finding Music](finding-music.md) |
| Play a whole album | `/`, `↓` to switch to albums, `Enter` | [Finding Music](finding-music.md#songs-albums-or-playlists) |
| Play everything I searched for | `P` on the results | [The Queue](queue.md) |
| Find music like a song I love | `gs` on the song | [Finding Music](finding-music.md#discovering-more) |
| See more by an artist | `ga` on the song | [Finding Music](finding-music.md#discovering-more) |
| Jump to a time in a song | `:seek 1:30` | [Playing and Controlling Music](playing.md#seeking-to-an-exact-time) |
| Slow a song down | `:speed 0.75` | [Playing and Controlling Music](playing.md#playback-speed) |
| Stop playing after a while | `:sleep 30` | [Playing and Controlling Music](playing.md#sleep-timer) |
| Shuffle or repeat | `s` / `r` | [Playing and Controlling Music](playing.md#shuffle-and-repeat) |

## Queue and library

| I want to… | Quick answer | Details |
| --- | --- | --- |
| Play a song next | `G`, then `n` (`a` adds to the end) | [The Queue](queue.md#adding-songs) |
| Reorder or remove queued songs | `J` / `K`, `dd` in the Queue tab | [The Queue](queue.md#seeing-and-editing-the-queue) |
| Save my queue as a playlist | `:save name` | [Playlists and Liked Songs](playlists.md#from-the-queue) |
| Like a song | `f` | [Playlists and Liked Songs](playlists.md#liked-songs) |
| Add a song to a playlist | `G`, then `l` | [The Song Menu](song-menu.md#add-to-playlist) |
| Import a YouTube Music playlist | `:import URL` | [Finding Music](finding-music.md#importing-a-playlist) |
| See what I played recently | `gh` (or `gm` for most played) | [History](history.md) |
| Back up my playlists | Copy `playlists.json` and `history.json` | [Where Drift Keeps Its Files](ref-files.md) |

## Offline

| I want to… | Quick answer | Details |
| --- | --- | --- |
| Download the song that's playing | `D` | [Downloading Songs](downloads.md) |
| Download an album or playlist | Open it, then `gD` | [Downloading Songs](downloads.md#what-gd-downloads) |
| Listen with no internet | Download first, then play **Local Files** | [Tips and Tricks](tips.md#go-offline) |
| Play my own music folder | Set `dir` under `[local]` | [Playing Your Own Music Files](local-files.md#using-a-different-folder) |

## Looks

| I want to… | Quick answer | Details |
| --- | --- | --- |
| Show lyrics | `L` | [Lyrics and Cover Art](lyrics-cover.md#lyrics) |
| Go fullscreen with lyrics or cover art | `F` | [Lyrics and Cover Art](lyrics-cover.md#fullscreen-views) |
| Switch layout | `Ctrl-L` | [Layouts and Colors](layouts.md#switching) |
| Change the accent color | `accent` under `[ui]` | [Layouts and Colors](layouts.md#accent-color) |

## Connect and customize

| I want to… | Quick answer | Details |
| --- | --- | --- |
| Use my keyboard's media keys | Works through MPRIS on Linux | [Media Keys](media-keys.md) |
| Show the song in Waybar | Add the `mpris` module | [Media Keys](media-keys.md#showing-the-current-song-in-waybar) |
| Scrobble to Last.fm | Add keys, run `drift --lastfm-login` | [Last.fm](lastfm.md) |
| Scrobble to ListenBrainz | Add your token | [ListenBrainz](listenbrainz.md) |
| Show my song on Discord | Set `client_id` | [Discord Rich Presence](discord.md) |
| Get a notification for each song | A `song_start` hook | [Running Programs with Hooks](hooks.md#your-first-hook) |
| Change a key | Add it under `[keys]` | [Changing Keys](custom-keys.md) |
| Change any setting | Edit `config.toml` | [The Settings File](config.md) |
| Run the setup again | Move `config.toml` away | [Your First Launch](first-launch.md#running-the-setup-again) |

## When something's wrong

| I want to… | Details |
| --- | --- |
| Fix songs not playing | [Troubleshooting](troubleshooting.md#songs-wont-play-or-take-a-long-time-to-start) |
| Report a bug | [Collecting information for a bug report](troubleshooting.md#collecting-information-for-a-bug-report) |
