# LiveActivity

Work that keeps going after you leave the screen. One row: a dot, what is running, where it is, and at most one control.

It is the in-app twin of an Android Live Update (see LiveUpdate for what the system gets), so keep it to what fits there: `title` (three or four words), `detail` (the step), one trailing child.

`material="glass"` over a wallpaper or media; the default ink pill on ground. `tone` colours the dot.

One per screen. If two things are running, the row says "2 running" and opens the list.

`control="stop"` adds the button. Stopped, it turns into play, the title reads Paused, the clock waits and the wave holds still. `wave` runs a waveform across the free width; `size="lg"` gives it its own line. A Button or Waveform with the same `sync` id follows along.
