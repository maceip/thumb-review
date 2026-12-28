Thumb is a design system for phone apps where the work is done by an agent and steered by a person with one hand. It is quiet on purpose: white ground, ink text, hairlines, and one soft colour per screen that says where to look.

## Principles

- **The answer is the interface.** A screen is one answer or one decision, built from text, a card and a control. Do not build dashboards on a phone.
- **Quiet until it matters.** `ground`, `ink` and `line` do most of the work. One tinted card per screen carries the thing the screen is about.
- **Thumb first.** The action lives in the bottom third. The primary `Button` or the `Composer` sits at the bottom edge; nothing that must be tapped sits in the top quarter.
- **Flat content, floating chrome.** Cards and lists have no shadow and no glass. A thin layer of controls floats above it on glass: the `Composer`, a `TabBar` or `Toolbar`, a `TopBar` once content scrolls under it.
- **Useful while incomplete.** Content arrives block by block and each block works as it lands. Name the step that is running. Never a bare spinner.
- **Sizes are minimums.** People enlarge text and phone makers swap the system font. Give controls `min-height` and padding, never a fixed height, and let rows grow.

## Voice

- Sentence case everywhere, titles included: "Nothing needs you." "Run this command?"
- Buttons say what happens, verb first: "Send", "Create pull request", "Retry beat 3". Never "OK" or "Submit".
- Say what is safe before what failed: "Nothing was changed on main." "The draft is saved."
- Numbers carry their unit: "4.2 s", "2 of 3", "$180".
- The agent is "it". The person is "you". No exclamation marks, no emoji.
- A screen title is four words at most. An eyebrow is one to three. If a group explains itself, it gets no eyebrow.

## Colour

- Screens are `ground`. Cards and lists are `surface` with a `line` hairline. Controls fill with `wash`; pressed and tracks use `wash-strong`.
- Text is `ink`. Secondary text is `ink-2`. Placeholders and chevrons are `ink-3`. All three hold 4.5:1 on `ground`, `surface` and `wash` in both themes.
- `fill` with `on-fill` is the one loud pair: the primary button, the selected chip, a switch that is on, the send button. Use it once or twice per screen.
- Six hues, each in four steps: `sky`, `mint`, `sun`, `lilac`, `clay`, `rose` with `-wash`, `-tint`, `-solid`, `-ink`. Text on a `-tint` or `-wash` is that hue's `-ink` (or `ink` on a wash). `-solid` is for marks only: a bar, a dot, a progress fill. Never set text in a `-solid`.
- **A hue marks a place in the app.** Give each area one hue and put `tb-hue-<name>` on the screen root. Components asked for `tone="hue"`, selected rows and chart highlights then follow it.
- Status is a word. Done is a neutral `Tag` with a check. The thing that needs the eye is a `Tag` in the screen's hue. Failed is `critical` on `critical-wash`, always with its word.
- Tint the whole card. Never a coloured bar on one edge. No gradients.
- `line` is decoration. An edge that carries meaning (an empty check circle, a dashed suggestion) uses `line-strong`, which holds 3:1.
- Focus is a 2px `focus` ring with a 2px gap.
- Dark is the same system: set `data-theme="dark"` on the screen root. Tints go deep and their ink goes light.

## Type

- One family, Host Grotesk, for everything. Geist Mono for code, commands and file names only.
- A screen has one `title-1`. Sections inside an answer use `title-2`; cards and rows use `title-3`.
- Running text is `body`; inside cards, `callout`. Meta under a title is `footnote` in `ink-2`.
- `display` and `numeral` are for one number: a temperature, a count, a percentage. Figures are tabular.
- `eyebrow` is uppercase with open tracking, in `ink-2`. It is the only uppercase in the system.
- Titles are weight 600 with tight tracking. Do not use 700 or heavier. Do not use italics for emphasis; use `body-strong`.

## Space and shape

- Screen gutter is `space-5`. Sections sit `space-6` apart. Blocks inside a card sit `space-3` apart. Card and row padding is `space-4`.
- Everything a finger touches is at least `tap` (48px, Android's 48dp), even when it is drawn smaller: a 36px chip or a 28px slider track still answers across 48px.
- Cards, lists and bubbles are `radius-lg`. Sheets and dialogs are `radius-xl`. Fields and media are `radius-md`. Buttons, chips, tags and tracks are pills at rest.
- Corners nest. Inside a card, use the card's radius minus its padding: `radius-xs`.
- Rows in a group share one `List` with hairlines between them. Do not stack separate boxed rows.

## Depth and material

Two layers, and only two. Content is flat and scrolls. Above it floats a thin layer of controls, and that layer is glass.

- **Glass is for the floating layer only:** `Composer`, `TabBar`, `Toolbar`, a `TopBar` once content scrolls under it, a live row or a play button over media. Never a card, a list, a sheet or a dialog. Never glass on glass. At most two glass pieces on a screen.
- **What makes it glass:** a thin clear edge (`glass-edge`) where the backdrop bends and stays visible, a fuller body (`glass`, or `glass-strong` under a line of reading text) so contrast holds, a lit rim (`glass-rim` to `glass-shade`) and `shadow-float`. The bend is an edge lens about a fifth of the control's height. It is drawn where the engine can do it; elsewhere a `blur-glass` backdrop blur and the rim stand alone.
- **On glass everything is ink.** No grey text, no hue text. State is a filled pill or a shape, never a colour.
- **Glass is clear, not tinted.** The page hue shows through it; do not colour the glass itself.
- **Fallbacks:** with reduced transparency or increased contrast, glass becomes `surface` with a hairline. On Android, follow the system's "Reduce blur effects" setting the same way.
- **A tag or quiet button on a tinted card is a `veil`**, a flat translucent fill. It is not glass and has no blur.
- `shadow-sheet` is for a sheet or dialog, `shadow-knob` for a switch knob and the selected segment. Content casts no shadow.
- **In Compose:** draw the floating layer as one glass surface (see the Glass component's notes for the numbers). Judge it over a dot grid and a busy photo, never over a blank ground.

## Motion

Springs, not durations. Two kinds, three speeds.

- **Spatial springs** move position, size and shape, and may overshoot a little: `--spring-fast` (a press), `--spring` (a state change, a knob), `--spring-slow` (a sheet, a screen). Each has a matching `-dur`.
- **Effect springs** change colour and opacity and never overshoot: `--effect-fast`, `--effect`, `--effect-slow`.
- **Press is a change of shape, not a ripple.** A pill squares off to a rounded rectangle whose corner depends on its height (36 → 10, 48 → 14, 56 → 16, 72 → 20px), then springs back. Glass controls also grow 6 to 8%. A quick tap still plays the whole press.
- A new block rises 8px and fades in (`tb-stream` on the parent staggers its children by 60ms).
- **Between screens, five moves:** forward (deeper), back, up (a sheet or task on top), fade (a place of equal rank), grow (opening what you touched). Classes `tb-enter-*` and `tb-exit-*`; `Transition` plays each. Glass chrome stays still while content changes under it.
- Nothing loops except a live waveform and a live dot.
- With reduced motion on, shapes and positions change at once and looping marks stand still; colour still fades.
- **Haptics, one per event:** confirm (approve, send), reject (deny, failed), a light tick per step while dragging a slider or scrubber, toggle on and off, a long-press bump for a menu or hold-to-approve. Never on scroll, never on arrival of content.

## Android

Thumb is drawn for Android first.

- **Edge to edge.** The app draws under the status bar (`bar-top`) and the gesture bar (`bar-bottom`). Read the real insets on the device; the tokens are for drawing. Nothing tappable sits in either zone, and the bottom glass floats above the gesture bar.
- **Back is a gesture you can see.** While the thumb drags from the edge, the screen shrinks toward 90%, shifts up to a twentieth of the width less 8dp, and rounds its corners, showing where back leads. Every screen says where back goes; a sheet or dialog closes first. `Screen` draws this state.
- **Work in progress leaves the app.** A run that someone started and is waiting on becomes a Live Update: a status-bar chip of seven characters or fewer, and a progress notification with up to two actions. `LiveUpdate` is the template for what Thumb hands to the system; the system draws it.
- **Approvals come to the lock screen** as notification actions for low-risk steps. Anything that cannot be undone opens the app and asks for a hold or a fingerprint.
- **Wide screens get two panes.** From 600dp (an open foldable, a tablet), the list and its detail sit side by side in `tb-panes` and the `TabBar` stands up as a `rail`. The list pane is 340px; the detail takes the rest. A fold never runs through a control: the list sits on one half and the detail on the other. Do not lock orientation.
- **The home screen gets three widgets** (`Widget`): one number, the run you are waiting on, and ask. **Quick Settings gets one tile** (`QuickTile`) for the thing that starts and stops.
- **Dark is a real theme,** not an inversion; both are declared. The launcher icon ships a monochrome layer so the system can theme it.
- **Thumb's colours inside, the system's colours outside.** In the app a hue marks a place, so it does not follow the wallpaper. On the surfaces the system owns (the themed launcher icon, widgets, the tile) Thumb takes the person's wallpaper colours: `tone="system"`, which reads `--system-wash`, `--system-tint`, `--system-solid` and `--system-ink`. In Compose those are the dynamic colour scheme's `surfaceContainer`, `primaryContainer`, `primary` and `onPrimaryContainer`.

## Brand

- **The name is Thumb.** The mark is an upright pill with a round hole near the top. `Logo` draws it as a mark, a wordmark, the launcher icon and the themed (monochrome) icon.
- The mark is ink on light and light on ink. Never a hue, never tilted, never outlined.
- **Empty and finished states get a small picture** built from the mark's shapes (`EmptyArt`), in the page hue. One per screen. No faces, scenes or gradients.

## Icons

- Use `Icon`: 24px, 1.75 stroke, round ends, drawn in the text colour. The names are listed in its guidelines.
- An icon sits beside a word, except in a round button and in a tab. No emoji, no filled glyphs apart from play, pause, stop and the more dots.

## Screen states

Every screen that shows work has four states, and each says three things in this order.

- **Empty:** what goes here, and the one control that starts it. Two or three starters in a ghost `List`.
- **Working:** the step that is running, the steps done, and Stop.
- **Blocked:** the exact thing it needs from you, what it touches, and both answers side by side. No swipe for anything that deletes or pays.
- **Failed:** what is safe, the one line that failed, and two ways on.

## In a Design canvas

- Load `tokens.css`, then `components/bundle.css`, then `components/bundle.js`. Components mount from `window.Thumb`.
- Put `tb-hue-<name>` on each screen's root element.
- Mount controls as components: `Button`, `Chip`, `Tag`, `Switch`, `Segmented`, `Progress`, `Composer`, `Stepper`, `Check`, `Avatar`, `Icon`, `Waveform`, `MiniBars`, `Skeleton`, `Media`, `LiveActivity`.
- Write containers as markup so their contents stay editable: `tb-card` (add `tb-card-wash`, `tb-card-ink tb-on-ink`, or `tb-toned tb-on-tint`), `tb-list` holding `tb-row` children (a row's parts are `tb-row-lead`, `tb-row-main` with `tb-row-title` and `tb-row-sub`, `tb-row-trail`), `tb-bubble`, `tb-sheet`.
- Set text with the type classes: `title-1`, `title-2`, `title-3`, `body`, `body-strong`, `callout`, `footnote`, `caption`, `eyebrow`, `display`, `numeral`, `mono`.

---

## Consuming this system (generated — do not edit)

- **Namespace:** `window.Thumb`, from `project/components/bundle.js`. It expects React 18 on the page.
- **Design canvas:** copy `project/tokens.css`, `project/tokens.json`, `project/components/bundle.css`, `project/components/bundle.js` and the four files under `project/fonts/`. Load `tokens.css`, then `components/bundle.css`, then `components/bundle.js`. `bundle.css` reads its colours, spacing and radii from the variables in `tokens.css`.
- **Slides deck:** copy `project/tokens.css`, `project/tokens.json` and the files under `project/fonts/`.
- **Fonts:** Host Grotesk (`project/fonts/HostGrotesk-latin.woff2`, `HostGrotesk-latin-ext.woff2`, `HostGrotesk-extra.woff2`) and Geist Mono (`project/fonts/GeistMono-latin.woff2`). `tokens.css` declares them.
