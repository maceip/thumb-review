# Card

One idea in a rounded box. 24px corners, 16px padding, 12px between its parts.

- **plain** (hairline outline on surface): an answer block, a group of rows.
- **wash**: a quieter box inside an answer, a quote, a preview.
- **a hue** (`tone="sky"` and so on, or `tone="hue"` to take the screen's hue): the one card the screen is about. The whole card is tinted and its text turns to that hue's ink. `soft` uses the faint wash step and keeps ink text.
- **ink**: a terminal block, a hero number.

Tint the whole card. Never a coloured edge on one side. No shadow: cards sit flat on the ground.

Corners nest: what sits inside a card uses `radius-xs` (card radius minus padding). One tinted card per screen; two at most when they are the two choices.

In a Design canvas write it as markup, `<div class="tb-card tb-toned tb-on-tint">`, so its contents stay editable.
