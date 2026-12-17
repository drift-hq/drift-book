# Talking to YouTube Music

`src/media/ytmusic/mod.rs` is the only module that knows what a YouTube Music response looks like.

## No login, no key

Drift uses the same internal JSON API (often called *innertube*) that music.youtube.com uses in a browser. It posts to three endpoints with a browser-like User-Agent and a client version derived from the current date:

| Endpoint | Used for |
| --- | --- |
| `/youtubei/v1/search` | Song, album and playlist search, and continuation pages. |
| `/youtubei/v1/browse` | The tracks of an album or playlist, and artist pages. |
| `/youtubei/v1/next` | "Radio": songs similar to a given song. |

Search type is chosen with a filter parameter (`SONGS_FILTER`, `ALBUMS_FILTER`, `PLAYLISTS_FILTER`, `ARTISTS_FILTER`). They are opaque strings copied from what the website sends.

## Public functions

| Function | Returns | Behavior |
| --- | --- | --- |
| `search(query)` / `search_page(query)` | `Page` | Songs for a query, plus a continuation token. Falls back to yt-dlp if the API fails or finds nothing. |
| `search_more(token)` | `Page` | The next page of a search. |
| `search_collections(query, Kind)` | `Vec<Collection>` | Albums or playlists. |
| `browse_tracks(browse_id, album, artist)` | `Vec<Track>` | The songs of a collection (follows continuations). |
| `artist_top_songs(name)` | `Vec<Track>` | Searches artists, prefers an exact name match (else the first hit), then reads that artist's page. |
| `radio(seed_id)` | `Vec<Track>` | Similar songs, asked for with the automix playlist `RDAMVM<id>`. Stops at about 50 songs or four pages. |
| `import(url)` | `Vec<Track>` | Lists a YouTube or YouTube Music playlist with `yt-dlp --flat-playlist`. Needs a full `http(s)` URL. |

Every function returns `Result<_, String>`. The error is already a message fit for the status bar, because the caller is a background thread that will forward it unchanged inside an `AppEvent`.

## Responses are parsed defensively

The JSON is deeply nested and changes without notice. The parsing code does not model it with `serde` structs. It treats the response as a `serde_json::Value` and *searches* it:

* `collect_items` walks the tree gathering every object that looks like a list item;
* `find_str` looks for a key at any depth;
* `column_runs` and `column_segments` pull text out of a row's flex columns;
* `artist_names_from_runs` reads the artist links so each credited artist becomes a separate entry in `Track::artists`.

That is why a layout change by YouTube usually breaks one parse function instead of everything. `parse_item`, `parse_panel_item`, `parse_collections`, `parse_search_response` and `parse_radio_response` are public so they can be tested against saved JSON.

## Paging

`search_page` returns a `Page { tracks, next }`. `next` is a continuation token found by `find_continuation`. The app shows 20 tracks first (`FIRST_PAGE`), keeps the rest in `buffered`, and reveals 10 at a time (`NEXT_PAGE`) as the cursor comes within 3 rows (`LOAD_AHEAD`) of the end. When the buffer is empty it calls `search_more(token)`. A repeated token is treated as the end, which prevents an endless loop.

## The yt-dlp fallback

If the API call errors or returns no tracks, `ytdlp_search` runs `yt-dlp` on a search query and `parse_ytdlp_lines` turns its output into tracks (25 of them, `FALLBACK_COUNT`). Those tracks have no structured artist list. If both fail, the error shows both reasons.

yt-dlp subprocesses have timeouts, because an unresponsive child would otherwise hang a worker thread forever.

## Writing a parser test

The parse functions take `&Value`, so a test can load a trimmed JSON sample with `serde_json::json!` or `from_str` and assert on the tracks. Look at the tests in `src/media/ytmusic/tests.rs` for the pattern. Keep samples small: include only the keys the parser reads.
