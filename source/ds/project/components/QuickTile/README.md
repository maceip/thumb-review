# QuickTile

Thumb's tile in Quick Settings: one switch you reach from anywhere. The system draws the tile; this is the content and the two states.

You provide: `label` (two words: "Record notes"), `state` (what it is doing: "Off", "Recording, 12:04"), `on`, and an `icon` if the mark is not right. `small` is the one-cell size, icon only.

One tile, one verb. Tapping toggles; a long press opens the app at that place. Use it for something that starts and stops (recording, a run, do not disturb for agents). A tile that only opens the app is a shortcut, and a shortcut belongs in a widget.

Off is the system's neutral. On takes the system's accent, so it uses `tone="system"` here.
