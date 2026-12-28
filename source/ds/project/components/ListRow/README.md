# ListRow

One thing you can open, pick or read across. 56px tall at least, and it grows with larger text.

You provide: `title`; optional `subtitle`, `value` (a number or short fact, right-aligned, bold), `chevron` (it opens something), a leading `icon`, `avatar` (initials) or `index` ("01"), and trailing children: a Tag, a Switch, a small Button.

- `selected`: the row takes the screen's hue as a full tint. One selected row per list.
- `tone="ink"`: the row that is failing or blocking.
- `muted`: done and no longer interesting. `strike`: crossed off.
- `mono`: the title is code or a file name.

The title is the tap target for the whole row. Put at most one control at the trailing edge.
