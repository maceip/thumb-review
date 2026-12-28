# TopBar

Where you are, and the way back. 64px tall: a back arrow, a title, up to two actions.

- Resting, it is flat on the ground with no line under it.
- `floating`: once content scrolls under it, it becomes a glass pill inset from the edges.
- `large`: the first screen of a place. The title drops to its own line at 30px and shrinks into the bar on scroll.

You provide: `title`; optional `subtitle` (one fact: "3 runs"), `actions` ("search:Search|more:More"), `back="none"` on a top-level screen.

The arrow does what the system back gesture does, always. A third action goes in a Menu behind "more".
