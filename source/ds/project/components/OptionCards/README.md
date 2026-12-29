# OptionCards

Two or three ways forward, with one picked. Use it when the agent found more than one answer and the person has to choose.

You provide: `options` ("Name:One line:tag,tag|Name:One line:tag"), optional `value` (the name picked at first, the first one by default), `tone="hue"` and a `label` for screen readers.

- The picked card takes the hue as a full tint and shows a tick, so the choice does not rest on colour.
- A tap picks and never commits. Put one primary Button below and give both the same `choice`: the button then reads the name of the picked option, so nobody has to guess what it does.

Name each option as an action ("Mock the clock"). Say the trade-off in one line. For more than three, use a List with `pick` rows.
