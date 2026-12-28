# Scrubber

A clip as a strip of frames, with the part you are keeping and the playhead. 56px tall.

You provide: `start` and `end` of the kept part and `at` for the playhead, all 0 to 100; `frames` (how many to draw); `start-label` and `end-label` as time labels.

Drag anywhere to move the playhead inside the kept part. Arrow keys move it by 2, with Shift by 10. A light tick per step, a firmer one at each end.

The kept part has an ink frame with a grip at each end; what is cut is dimmed, not removed, so it can come back. Put it in a Sheet so the picture above it stays put.
