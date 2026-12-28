# Dialog

A question that stops everything, in the middle of the screen. 32px corners, 24px padding, opaque.

You provide: `title` (the question, with the verb in it), a sentence of body as children, `confirm` and `cancel`. `tone="critical"` when confirming destroys something. An optional `icon`.

Buttons stack full width, confirm on top. The confirm word repeats the verb in the title: "Delete 214 rows?" and "Delete", never "OK".

Rare. If the person can undo it, do it and show a Toast with Undo instead. Back and a tap outside both cancel. Wrap it in `tb-scrim` to dim what is behind.
