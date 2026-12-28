# Composer

Where you ask. A glass pill, 64px tall, that floats above the gesture bar, over the content.

Three states: resting (placeholder, mic, send), `listening` (a live waveform and stop), `busy` (stop).

You provide: `placeholder` (what to ask here, in three or four words: "Ask about week 6"), or `value`.

Glass belongs to the floating layer: this, a TabBar or Toolbar, a TopBar once content scrolls under it. Content scrolls under it; leave 104px of padding at the bottom of the scroll so the last row can clear it.
