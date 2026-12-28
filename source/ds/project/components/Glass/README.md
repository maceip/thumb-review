# Glass

The material of the floating layer: controls that sit above scrolling content. Clear at the edge, where the backdrop bends; fuller in the body, so what is on it stays readable; a lit rim.

You rarely use this directly. `Composer`, `TabBar`, `Toolbar`, a floating `TopBar`, a glass `LiveActivity`, `variant="glass"` on a Button and the play button on `Media` are already glass. Use `Glass` to put one control of your own on the same material.

You provide: children. `pad` adds 8px around them. `strong` when it carries a line of reading text. `radius="inherit"` if it should not be a pill. `lens="off"` for a small or crowded piece.

Rules:
- Floating layer only. Never a card, list, sheet or dialog. Never glass inside glass. Two pieces a screen at most.
- Ink only on glass. No grey, no hue. State is a filled pill or a shape.
- Clear, not coloured. The page hue shows through.
- Judge it over dots and colour, as here. Over a blank ground it should nearly disappear.

Where the lens draws: the edge lens needs an SVG filter inside `backdrop-filter`, which today only Chromium (Chrome, Android WebView) draws. Other engines get a backdrop blur and the rim. Reduced transparency or more contrast: a plain surface with a hairline.

In Compose (Android 14 and up, one AGSL shader over the captured backdrop): bevel about a fifth of the control's height (32 → 6, 40 → 8, 56 → 12, 96 → 20dp), extrusion about a third of the bevel, a low 2dp blur (1dp over video), the container colour as a tint at about 75 percent. Below Android 14, and when "Reduce blur effects" is on: blur and rim, or a plain surface.
