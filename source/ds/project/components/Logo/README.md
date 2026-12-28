# Logo

Thumb's mark is an upright pill with a round hole near the top: a thumb, a tag, a switch that is on. One shape, one colour.

- `variant="wordmark"` (default): the mark and the name. Use it once, where the product introduces itself.
- `variant="mark"`: the mark alone, in the text colour. Anywhere under 32px.
- `variant="icon"`: the launcher icon, ink mark on sky. `variant="ink"`: the same on ink, for dark shelves.
- `variant="mono"`: the themed icon. Android paints it in the person's wallpaper colours; here it takes `tone` (use `tone="system"` on a system surface).

You provide: `size` in px. Keep clear space of half the mark's width on every side. Do not tilt it, outline it, fill the hole, or set the mark in a hue: it is ink on light and light on ink.

The launcher icon ships as an adaptive icon with three layers: the sky background, the mark as foreground inside the middle two thirds, and the mark again as the monochrome layer.
