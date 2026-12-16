# ListenBrainz

[ListenBrainz](https://listenbrainz.org) is an open-source alternative to Last.fm. It is **off by default**, and you can use it at the same time as Last.fm.

It is simpler to set up, because there are no application keys and no sign-in step. You only need your **user token**.

## Setting it up

1. Sign in at <https://listenbrainz.org>.
2. Open <https://listenbrainz.org/settings/> and copy your **user token**.
3. Add it to `config.toml`:

   ```toml
   [listenbrainz]
   token = "your token here"
   ```

4. Restart Drift.

## How it works

* The same rules as [Last.fm](lastfm.md#when-does-a-play-count) decide when a play counts.
* The song being played is sent as "now playing" when it starts, with its length when known.
* If you're offline, plays are saved and sent later. ListenBrainz accepts listens of any age, so they are kept until delivered.
* If ListenBrainz rejects the token, Drift tells you and stops sending until you restart it with a working token.

> [!WARNING]
> The token gives access to your listens. Keep `config.toml` private.

## It isn't working

See [Troubleshooting](troubleshooting.md#plays-dont-show-up-on-listenbrainz).
