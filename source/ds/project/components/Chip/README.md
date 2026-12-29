# Chip

A choice or a suggestion you can tap. 36px tall, pill.

- A row of chips filters or picks one of a few ("All, Frame, Wheels"). The picked one is `selected` (ink fill).
- `suggest` (outlined, no fill) is a prompt the person might want: "Shorter", "Add a greeting".
- `size="sm"` (28px) only where a 48px hit area still fits around it.

- `removable` is something already attached: it shows a close mark, and a tap takes it off and leaves an Undo.

You provide: one to three words, `selected`, optional `icon`.

A chip does something when tapped. A label that does nothing is a Tag.
