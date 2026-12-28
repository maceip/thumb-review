# List

Rows that belong together, in one rounded box with hairlines between them.

You provide: `ListRow` children. `tone="wash"` for a list inside a card; `tone="ghost"` (dashed outline, no fill) for things that do not exist yet: suggestions, an empty slot.

A lone row is still a List of one. Do not stack separate boxed rows with gaps between: group them.

In a Design canvas write it as markup: `<div class="tb-list"><div class="tb-row">…</div></div>`.
