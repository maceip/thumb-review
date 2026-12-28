# Widget

What Thumb puts on the home screen. Three sizes, each one job.

- `size="2x2"`: one number that matters. `value` and `label` ("3", "need you"). Tapping opens that list.
- `size="4x2"`: the run you are waiting on. `title`, `text` (the step), `progress`, and `actions`, two at most. The first is the one you would do from the home screen ("Approve").
- `size="4x1"`: ask without opening the app. `ask` is the placeholder; the mic starts dictation.

`tone="system"` takes the person's wallpaper colours, which is where a widget should start: the home screen is theirs. A Thumb hue is for a widget pinned to one place ("Inbox").

Only low-risk approvals can be done from a widget. Anything that cannot be undone opens the app. A widget shows what is true now and never animates for attention.
