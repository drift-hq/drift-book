# Last.fm

**Scrobbling** means sending what you listen to to a service, so it can keep a history and recommend music. Drift supports Last.fm. It is **off by default**.

## Why you need your own key

Last.fm gives every application its own *API key*. It is free and takes two minutes. Drift doesn't ship one.

## Setting it up

### 1. Get an API key

1. Open <https://www.last.fm/api/account/create> (sign in to Last.fm if asked).
2. Fill in any application name. The callback URL can stay empty.
3. Last.fm shows an **API key** and a **shared secret**.

### 2. Put them in your settings

Open `config.toml` and add:

```toml
[lastfm]
api_key = "your key here"
api_secret = "your secret here"
```

(If you set Last.fm up during the first-launch setup, this is already done.)

### 3. Sign in

```console
$ drift --lastfm-login
```

Drift prints a link. Open it, press **Allow access**, then come back and press `Enter`. Drift **never sees your password**.

### 4. Listen

Start Drift as usual. To sign out: `drift --lastfm-logout`.

## When does a play count?

Drift follows Last.fm's own rules:

* The song you just started is shown as **"now playing"**.
* It is **scrobbled** once the song is longer than 30 seconds and you've heard **half of it, or four minutes**, whichever comes first.
* Seeking and pausing are accounted for, so skipping through a song doesn't count as listening.
* With *repeat one*, every round counts.
* If a song lists several artists, the **first** artist is sent.

## If you're offline

Plays that can't be sent (no internet, Last.fm is down) are saved on your computer and sent later, even after restarting Drift, for up to 14 days (Last.fm doesn't accept older ones).

## Keep your settings file private

Your *shared secret* lives in `config.toml`. Don't share that file or post it online.

## It isn't working

See [Troubleshooting](troubleshooting.md#plays-dont-show-up-on-lastfm).
