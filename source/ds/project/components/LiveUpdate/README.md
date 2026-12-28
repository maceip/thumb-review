# LiveUpdate

What Thumb hands to Android for a run in progress. The system draws it: a chip in the status bar, and a progress notification on the lock screen and in the shade. This is the template for the content, not a copy of the system's look.

- `variant="chip"`: an icon and seven characters or fewer, the one fact that changes ("41/60", "2 min").
- The card (default): `title` (what is running), `text` (the step, in words), `progress` 0 to 100 over `segments` (the stages, by weight: "2,5,1"), and `actions`, two at most ("Pause|Open").

Use it only for work someone started and is waiting on: a run, a render, a recording. Not for news, not as a shortcut into the app. It ends when the work ends, with a normal notification that says how it went.

Inside the app the same run is a `LiveActivity` row. Keep the words identical in both.
