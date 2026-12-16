# Add a Background Task

**Goal:** do something slow (network, disk, a subprocess) without freezing the UI. Example: fetch an artist biography.

## The template

1. **Add an event** to `AppEvent` in `src/app/types.rs` carrying a tag and a `Result`:

   ```rust,ignore
   Bio { id: u64, result: Result<String, String> },
   ```

2. **Add a tag field** to `App` (`bio_id: u64`), and initialise it in `App::new`.
3. **Start the task** in a method on `App`. Bump the tag, clone the sender, spawn a thread, send one event:

   ```rust,ignore
   pub(super) fn start_bio(&mut self, artist: String) {
       self.bio_id += 1;
       let id = self.bio_id;
       self.busy = Some(format!("Loading {artist}"));
       let tx = self.tx.clone();
       std::thread::spawn(move || {
           let result = bio::fetch(&artist);
           let _ = tx.send(AppEvent::Bio { id, result });
       });
   }
   ```

4. **Apply it** in `on_event` in `src/app/events.rs`, **ignoring stale answers**:

   ```rust,ignore
   AppEvent::Bio { id, result } => {
       if id != self.bio_id {
           return;
       }
       self.busy = None;
       match result {
           Ok(text) => self.bio = Some(text),
           Err(e) => self.error(e),
       }
   }
   ```

5. **Put the I/O in its own module** (`src/bio.rs`) with no dependency on `App`. Return `Result<_, String>` with messages written for the status bar, and give any subprocess or network call a timeout. Declare the module in `main.rs`.
6. **Test the module** without `App`: parse functions take strings or `Value`s so tests need no network.

## Checklist

* The thread sends **exactly one** event, even on failure.
* The thread never touches `App`; it only owns what you moved into the closure.
* The handler tolerates the event arriving after the user moved on (tag mismatch, view changed, track changed).
* If the work is triggered by the tick (like lyrics), guard it so it does not start again every 100 ms: remember what you already requested (`lyrics_id`, `cover_id`).
* Something that must be one-at-a-time (like downloads) checks a status field before starting.
* A panic in the thread is silent, so convert expected failures to `Err`.
