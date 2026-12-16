# Core Subsystems

The modules in this part are the engine room. They know nothing about the UI.

* [The Data Model](ch03-01-data-model.md): `Track`, `Collection`, ids and artist splitting.
* [Talking to YouTube Music](ch03-02-ytmusic.md): search, browse, radio and the yt-dlp fallback.
* [The Playback Engine](ch03-03-playback-engine.md): mpv, its IPC protocol, stream resolution and caching.
* [Queue, Radio and Playback Order](ch03-04-queue-radio.md): what "next" means.
* [Persistence](ch03-05-persistence.md): playlists, history, the session and safe file writes.
* [Configuration](ch03-06-configuration.md): `config.toml`, validation and defaults.
