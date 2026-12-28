"""Thumb tokens: the single source. build.py turns this into tokens.json and tokens.css."""
HUES = {
 #        wash-l     wash-d     tint-l     tint-d     solid-l    solid-d    ink-l      ink-d
 "sky":  ("#eaf3fe", "#0f1b2d", "#b6d6fb", "#1c3a67", "#2f7df0", "#6dabff", "#0d3a7a", "#d2e5ff"),
 "mint": ("#e5f6eb", "#0e2117", "#abe1bc", "#1b4a2e", "#1f9d57", "#62d18c", "#0f4f2c", "#cbf3d8"),
 "sun":  ("#fdf5d6", "#231d08", "#f8e18c", "#514010", "#b47a00", "#f0c94c", "#5c4300", "#fbebb2"),
 "lilac":("#f1ecfd", "#1a152f", "#d6c9fa", "#392c6d", "#7a52e0", "#aa8dff", "#3a2385", "#e3d9ff"),
 "clay": ("#fdeee4", "#27170e", "#f5c2a3", "#5b2f18", "#d2602b", "#f39565", "#6b2c0d", "#fbdac8"),
 "rose": ("#fdecf3", "#291220", "#f9bed5", "#5d2140", "#d8457f", "#f681af", "#7a1f45", "#fdd4e4"),
}
HUE_NOTE = {
 "sky": "Blue. Code and anything running live.", "mint": "Green. Inbox and things going well.",
 "sun": "Yellow. Data and things that need a look.", "lilac": "Purple. Writing.",
 "clay": "Orange. Video.", "rose": "Pink. Conversations.",
}
COLORS = [
 ("ground",      "#ffffff", "#0d0d0e", "The page. Every screen starts here."),
 ("surface",     "#ffffff", "#18181a", "Cards, lists and sheets that sit on ground. In dark it lifts one step."),
 ("wash",        "#f4f4f2", "#1f1f22", "Soft fill for controls: secondary buttons, chips, fields, user bubbles."),
 ("wash-strong", "#e8e8e5", "#2c2c30", "Pressed controls, tracks, skeleton bars, the switch when off."),
 ("line",        "#e7e7e4", "#2a2a2d", "Hairlines: card outlines and row dividers. Decoration only, never a control's edge."),
 ("line-strong", "#8c8c88", "#77777b", "Edges that carry meaning: an empty check circle, a dashed suggestion. 3:1 on ground and surface."),
 ("ink",         "#0e0e10", "#f4f4f2", "Text and icons on ground, surface, wash and every hue wash."),
 ("ink-2",       "#5a5a57", "#adadaa", "Secondary text on ground, surface and wash: subtitles, eyebrows, meta."),
 ("ink-3",       "#6e6e6b", "#8e8e8b", "Placeholders and chevrons on ground, surface and wash. Still 4.5:1."),
 ("fill",        "#0e0e10", "#f4f4f2", "The one loud fill: primary button, selected chip, switch on, send."),
 ("on-fill",     "#ffffff", "#0e0e10", "Text and icons on fill."),
 ("glass",        "rgba(255,255,255,0.60)", "rgba(31,31,34,0.70)", "Body of a glass control. The floating layer only: tab bar, toolbar, top bar once content scrolls under it. Icons and ink text only."),
 ("glass-strong", "rgba(255,255,255,0.82)", "rgba(31,31,34,0.86)", "Body of glass that carries a line of reading text: the composer, a live row."),
 ("glass-edge",   "rgba(255,255,255,0.30)", "rgba(31,31,34,0.40)", "The thin outer band of glass, where the backdrop bends and stays visible."),
 ("glass-rim",    "rgba(255,255,255,0.95)", "rgba(255,255,255,0.28)", "The lit edge of glass: top and leading side."),
 ("glass-shade",  "rgba(14,14,16,0.14)", "rgba(0,0,0,0.55)", "The far edge of glass."),
 ("veil",         "rgba(255,255,255,0.72)", "rgba(31,31,34,0.68)", "A tag or quiet button sitting on a tinted card or on media. Flat, no blur. This is not glass."),
 ("scrim",       "rgba(14,14,16,0.32)", "rgba(0,0,0,0.56)", "Behind a sheet."),
 ("focus",       "#0e0e10", "#f4f4f2", "Keyboard focus ring: 2px solid, 2px gap."),
 ("critical",    "#b3261e", "#ff9b90", "Destructive text and icons on ground, surface and critical-wash. Always with a word."),
 ("critical-wash","#fdecea", "#3a1512", "Ground for a destructive button or a failed tag."),
]
for h, (wl, wd, tl, td, sl, sd, il, idk) in HUES.items():
    n = HUE_NOTE[h]
    COLORS += [
     (f"{h}-wash",  wl, wd, f"{n} Faintest step: a selected row, a highlighted sentence. Text on it is ink or {h}-ink."),
     (f"{h}-tint",  tl, td, f"The pastel. Whole-card tint, tags, avatars. Text on it is {h}-ink."),
     (f"{h}-solid", sl, sd, f"Marks only: a chart bar, a dot, a progress fill. 3:1 on ground. Not for text."),
     (f"{h}-ink",   il, idk, f"Text and icons on {h}-tint and {h}-wash."),
    ]
SHADOWS = [
 ("shadow-float", "0 8px 30px rgba(14,14,16,0.10), 0 1px 2px rgba(14,14,16,0.06)", "0 8px 30px rgba(0,0,0,0.5), 0 1px 2px rgba(0,0,0,0.4)", "Floating chrome: composer, tab bar, toast."),
 ("shadow-sheet", "0 -8px 40px rgba(14,14,16,0.12)", "0 -8px 40px rgba(0,0,0,0.6)", "A sheet rising from the bottom edge."),
 ("shadow-knob",  "0 1px 3px rgba(14,14,16,0.18)", "0 1px 3px rgba(0,0,0,0.5)", "The switch knob and the selected segment."),
]
SPACING = [
 ("space-1", "4px", "Icon to label inside a tag."), ("space-2", "8px", "Between chips. Between a control's icon and label."),
 ("space-3", "12px", "Between stacked blocks inside a card. Row leading gap."), ("space-4", "16px", "Card and row padding."),
 ("space-5", "20px", "Screen gutter, left and right."), ("space-6", "24px", "Between sections on a screen."),
 ("space-8", "32px", "Above a screen title."), ("space-10", "40px", "Breathing room around an empty state."),
 ("tap", "48px", "Smallest touch target, Android's 48dp. Draw smaller if you must, but keep 48px to hit."),
 ("bar-top", "40px", "Status bar zone. Content draws under it; nothing tappable sits in it."),
 ("bar-bottom", "24px", "Gesture zone at the bottom edge. Content draws under it; keep targets clear of it."),
]
RADIUS = [
 ("radius-xs", "8px", "Inside a card: thumbnails, code blocks. Card radius minus card padding."),
 ("radius-sm", "12px", "Media thumbnails, small tiles."), ("radius-md", "16px", "Fields, media, nested cards."),
 ("radius-lg", "24px", "Cards, lists, bubbles."), ("radius-xl", "32px", "Sheets and hero panels."),
 ("radius-full", "999px", "Buttons, chips, tags, tracks, the composer and tab bar."),
]
BLUR = [("blur-glass", "16px", "Backdrop blur under glass where the lens is not drawn."),
        ("blur-lens", "6px", "Softening before the lens bends the backdrop. Low, so the bend stays visible.")]
FONTS = [
 {"family": "Host Grotesk", "file": "fonts/HostGrotesk-latin.woff2", "weight": "300 800", "style": "normal",
  "unicodeRange": "U+D, U+20-7E, U+A0-AC, U+AE-FF, U+131, U+152-153, U+2C6, U+2DA, U+2DC, U+300-301, U+303-304, U+308, U+2009, U+2013-2014, U+2018-201A, U+201C-201E, U+2022, U+2026, U+2039-203A, U+2044, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215"},
 {"family": "Host Grotesk", "file": "fonts/HostGrotesk-latin-ext.woff2", "weight": "300 800", "style": "normal",
  "unicodeRange": "U+100-107, U+10A-11B, U+11E-123, U+126-130, U+132-133, U+136-137, U+139-148, U+14A-151, U+154-15B, U+15E-165, U+168-17E, U+18F, U+192, U+1CD-1CE, U+1FC-1FD, U+218-21B, U+237, U+259, U+2C7, U+2DD, U+1E80-1E85, U+1E9E, U+1EF2-1EF3, U+1EF8-1EF9, U+2020, U+20B9-20BA, U+20BD"},
 {"family": "Host Grotesk", "file": "fonts/HostGrotesk-extra.woff2", "weight": "300 800", "style": "normal",
  "unicodeRange": "U+2D8-2D9, U+2DB, U+302, U+306-307, U+30A-30C, U+312, U+326-328, U+3C0, U+1EBC-1EBD, U+2021, U+2030, U+2074, U+2126, U+212E, U+2190, U+2192, U+2194-2199, U+2202, U+2206, U+220F, U+2211, U+221A, U+221E, U+222B, U+2248, U+2260, U+2264-2265, U+25CA, U+FB01-FB02"},
 {"family": "Geist Mono", "file": "fonts/GeistMono-latin.woff2", "weight": "100 900", "style": "normal"},
]
FAMILIES = {"sans": "\"Host Grotesk\", ui-sans-serif, system-ui, sans-serif",
            "mono": "\"Geist Mono\", ui-monospace, SFMono-Regular, Menlo, monospace"}
TYPE = [
 ("Display", "sans", [
  ("display",  "44px", "46px", 600, "-0.035em", "53°", "One hero number or word per screen."),
  ("numeral",  "34px", "36px", 600, "-0.03em", "5", "The value in a stepper or a stat. Tabular figures."),
 ]),
 ("Titles", "sans", [
  ("title-1", "30px", "34px", 600, "-0.03em", "Nothing needs you", "Screen title. One per screen."),
  ("title-2", "22px", "27px", 600, "-0.02em", "Your Sunday plan", "Section heading inside an answer."),
  ("title-3", "17px", "22px", 600, "-0.01em", "Cooking checklist", "Card title, row title when it leads."),
 ]),
 ("Text", "sans", [
  ("body",        "16px", "24px", 400, "-0.005em", "Rates held for a third month.", "Running text and row titles."),
  ("body-strong", "16px", "24px", 600, "-0.01em", "Only the lamb needs scaling.", "The one phrase in a paragraph that matters."),
  ("callout",     "15px", "21px", 400, "-0.005em", "Season with garlic and rosemary.", "Text inside cards."),
  ("footnote",    "13px", "18px", 400, "0", "12:30 PM", "Meta under a title: time, source, count."),
  ("caption",     "12px", "16px", 500, "0", "1 of 8", "Tags and the smallest labels."),
  ("eyebrow",     "12px", "16px", 500, "0.06em", "NUMBER OF PEOPLE", "A quiet label over a group. Uppercase, ink-2. Use few."),
 ]),
 ("Mono", "mono", [
  ("mono", "13px", "18px", 400, "0", "npm test", "Code, commands, file names. Nothing else."),
 ]),
]
