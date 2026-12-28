# Screen

An Android phone screen, edge to edge: a status bar at the top, the gesture bar at the bottom, and your content drawing under both.

You provide: children (they fill the screen as a column), optional `tone` (the page hue), `theme`, `time`, and `live` (the text of a Live Update chip in the status bar, seven characters or fewer).

`back` shows a predictive back swipe part-way, from 0 to 1: the screen shrinks toward 90 percent, shifts and rounds, and the screen behind shows. Use it to spec where back leads.

Sizes are 360 by 760 unless you pass `width` and `height`. The bars here are drawings: on a device, read the real insets. Keep targets out of both bars; let content and the page tint run under them.
