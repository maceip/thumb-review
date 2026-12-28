# New in Thumb 2: glass, the Android layer and the parts the first review found missing.
# Loaded by build_docs.py, which defines C.
BUSY = "    h('div', {className: 'tb-busy', 'aria-hidden': true}, h('i', {style: {background: 'var(--sky-tint)'}}), h('i', {style: {background: 'var(--fill)'}}), h('i', {style: {background: 'var(--sun-tint)'}}), h('i', {style: {background: 'var(--rose-tint)'}})),\n"
GLASS_STAGE = " tb-stage-col tb-stage-busy"

C["Glass"] = ("Material", 430, GLASS_STAGE, """# Glass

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
""", BUSY + """    h(T.TopBar, {floating: true, title: 'api-server', subtitle: '3 runs', actions: 'search:Search|more:More'}),
    h('div', {style: {display: 'flex', gap: 12, justifyContent: 'center'}}, h(T.Glass, {pad: true}, h(T.Button, {variant: 'ghost', icon: 'play', iconOnly: true, 'aria-label': 'Play'})), h(T.Button, {variant: 'glass'}, 'Glass button')),
    h('div', {style: {display: 'flex', justifyContent: 'center'}}, h(T.Toolbar, {items: 'undo:Undo|scissors:Split|trash:Delete|-', active: 'Split', primary: 'Export'})),
    h(T.Composer, {placeholder: 'Ask anything'})""",
"strong?: boolean; pad?: boolean; radius?: 'full' | 'inherit'; lens?: 'on' | 'off'; children?: React.ReactNode")

C["TopBar"] = ("Navigation", 430, True, """# TopBar

Where you are, and the way back. 64px tall: a back arrow, a title, up to two actions.

- Resting, it is flat on the ground with no line under it.
- `floating`: once content scrolls under it, it becomes a glass pill inset from the edges.
- `large`: the first screen of a place. The title drops to its own line at 30px and shrinks into the bar on scroll.

You provide: `title`; optional `subtitle` (one fact: "3 runs"), `actions` ("search:Search|more:More"), `back="none"` on a top-level screen.

The arrow does what the system back gesture does, always. A third action goes in a Menu behind "more".
""", """    h('div', {className: 'tb-stage-busy', style: {padding: 16, borderRadius: 24, height: 128, boxSizing: 'border-box', display: 'flex', alignItems: 'center'}},
      h('div', {className: 'tb-busy', 'aria-hidden': true}, h('i', {style: {background: 'var(--sky-tint)'}}), h('i', {style: {background: 'var(--fill)'}})),
      h('div', {style: {flex: 1, minWidth: 0}}, h(T.TopBar, {floating: true, title: 'Fix flaky login test', subtitle: 'api-server', actions: 'share:Share|more:More'}))),
    h(T.TopBar, {large: true, title: 'Inbox', back: 'none', actions: 'search:Search'}),
    h(T.TopBar, {title: 'Settings', back: 'close', backLabel: 'Close'})""",
"title: string; subtitle?: string; actions?: string | string[]; back?: IconName | 'none'; backLabel?: string; floating?: boolean; large?: boolean; onBack?: () => void; children?: React.ReactNode")

C["Toolbar"] = ("Navigation", 230, GLASS_STAGE, """# Toolbar

The tools for what is selected, floating at the bottom as a glass pill. 64px tall, 8px padding, 48px tools.

You provide: `items` ("undo:Undo|scissors:Split|trash:Delete", a "-" for a divider), optional `active` (the tool that is on), and one `primary` action as a word ("Export").

It follows the selection: pick a clip and the clip's tools appear; pick nothing and it goes back to the screen's tools. Five tools at most, then "more". The primary sits at the trailing end, under the thumb.

Pressed, a tool squares off and grows a little; there is no ripple. Use it where a TabBar is not showing: an editor has a Toolbar, a home screen has a TabBar.
""", BUSY + """    h('div', {style: {display: 'flex', justifyContent: 'center'}}, h(T.Toolbar, {items: 'undo:Undo|scissors:Split|swap:Replace|trash:Delete|-', active: 'Split', primary: 'Export'})),
    h('div', {style: {display: 'flex', justifyContent: 'center'}}, h(T.Toolbar, {items: 'edit:Edit|share:Share|more:More'}))""",
"items: string | string[]; active?: string; primary?: string; primaryIcon?: IconName; onSelect?: (label: string) => void; onPrimary?: () => void; children?: React.ReactNode")

C["Menu"] = ("Navigation", 290, False, """# Menu

A short list of actions on one thing, opened from "more" or a long press. Opaque surface, 20px corners, 48px rows.

You provide: `items` ("edit:Rename|share:Share|-|trash:Delete!"). A "-" is a divider; a trailing "!" marks the destructive item, which goes last and in `critical`.

It opens from the thing it acts on and is not glass: you read it. Six items at most. A choice among values is a Segmented or Chips, not a Menu.
""", """    h(T.Menu, {items: 'edit:Rename|share:Share|link:Copy link|-|trash:Delete!'})""",
"items: string | string[]; onSelect?: (label: string) => void")

C["ApprovalCard"] = ("Agent", 640, True, """# ApprovalCard

The moment the agent stops and asks. It says what will happen, where, and how risky it is, then waits.

You provide: `title` (the action, as a verb: "Push 3 commits"), `agent` (who is asking), `command` (the exact thing, in mono), `facts` ("Where:origin/main|Changes:3 files"), and `risk`:

- **low**: a neutral tag. Approve is one tap.
- **medium**: the page hue. Approve is one tap.
- **high**: critical. Approve is a hold of about a second, and the fill sweeps while the thumb stays down. Use it for anything that cannot be undone.

Deny sits on the left, Approve on the right under the thumb. After a decision the card shows the result and an Undo for as long as undo is possible.

One at a time. If several are waiting, show the first and say how many are behind it. On Android the same card is offered as notification actions for low risk; high risk opens the app.
""", """    h(T.ApprovalCard, {tone: 'sky', title: 'Push 3 commits', agent: 'Code agent, api-server', command: 'git push origin fix/login-timeout', facts: 'Where:origin/fix/login-timeout|Changes:3 files, +41 \\u221212', risk: 'medium'}),
    h(T.ApprovalCard, {tone: 'sky', title: 'Delete 214 rows', agent: 'Data agent, sales', command: 'DELETE FROM leads WHERE stale = true', facts: 'Where:production|Undo:None', risk: 'high', approve: 'Delete'})""",
"title: string; agent?: string; command?: string; facts?: string | string[]; risk?: 'low' | 'medium' | 'high'; riskLabel?: string; hold?: boolean; approve?: string; deny?: string; state?: 'waiting' | 'approved' | 'denied'; tone?: 'hue' | Hue; icon?: IconName; onApprove?: () => void; onDeny?: () => void; children?: React.ReactNode")

C["Diff"] = ("Agent", 260, True, """# Diff

What changed in one file, small enough to read on a phone. A file name, the counts, and the changed lines.

You provide: `file` and `lines` ("+added|-removed| context": the first character is the mark). The counts are worked out unless you pass `added` and `removed`.

Added lines are mint, removed lines are critical, and each carries its plus or minus so colour is never the only signal. Long lines scroll sideways; they do not wrap.

Show the hunk that matters, about eight lines. More than that is a "See all changes" row that opens the file full screen. One Diff per file.
""", """    h(T.Diff, {file: 'src/auth/session.ts', lines: ' export async function refresh(token) {|-  const ttl = 30|+  const ttl = clock.now() + 30|+  if (expired(token, ttl)) return renew(token)|   return token| }'})""",
"file: string; lines: string | string[]; added?: number; removed?: number; children?: React.ReactNode")

C["Scrubber"] = ("Media", 150, True, """# Scrubber

A clip as a strip of frames, with the part you are keeping and the playhead. 56px tall.

You provide: `start` and `end` of the kept part and `at` for the playhead, all 0 to 100; `frames` (how many to draw); `start-label` and `end-label` as time labels.

Drag anywhere to move the playhead inside the kept part. Arrow keys move it by 2, with Shift by 10. A light tick per step, a firmer one at each end.

The kept part has an ink frame with a grip at each end; what is cut is dimmed, not removed, so it can come back. Put it in a Sheet so the picture above it stays put.
""", """    h(T.Scrubber, {tone: 'clay', start: 14, end: 78, at: 40, frames: 11, startLabel: '0:04', endLabel: '0:23'})""",
"start?: number; end?: number; at?: number; frames?: number; startLabel?: string; endLabel?: string; tone?: 'hue' | Hue; label?: string; onChange?: (at: number) => void")

C["Dialog"] = ("Containers", 330, False, """# Dialog

A question that stops everything, in the middle of the screen. 32px corners, 24px padding, opaque.

You provide: `title` (the question, with the verb in it), a sentence of body as children, `confirm` and `cancel`. `tone="critical"` when confirming destroys something. An optional `icon`.

Buttons stack full width, confirm on top. The confirm word repeats the verb in the title: "Delete 214 rows?" and "Delete", never "OK".

Rare. If the person can undo it, do it and show a Toast with Undo instead. Back and a tap outside both cancel. Wrap it in `tb-scrim` to dim what is behind.
""", """    h(T.Dialog, {tone: 'critical', icon: 'trash', title: 'Delete 214 rows?', confirm: 'Delete', cancel: 'Keep them'}, 'They leave production now. This cannot be undone.')""",
"title: string; icon?: IconName; confirm?: string; cancel?: string; tone?: 'critical'; onConfirm?: () => void; onCancel?: () => void; children?: React.ReactNode")

C["SwipeRow"] = ("Containers", 250, True, """# SwipeRow

A row you can deal with by swiping. Drag it right for the usual action, left for the other one.

You provide: what a ListRow takes (`title`, `subtitle`, `icon` or `avatar`, trailing children), plus `leading` ("check:Approve") and `trailing` ("trash:Discard"). `open` shows it part-way for a spec.

The leading action is the common, safe one, on ink. The trailing one is the destructive one, on critical. Each shows its word as well as its icon. Past half way it commits on release; short of that it springs back.

Every swipe action is also in the row's Menu, because a swipe cannot be discovered or done with a switch. Arrow keys open either side; Escape closes it.
""", """    h(T.SwipeRow, {avatar: 'JL', title: 'Refund request', subtitle: 'Draft ready', leading: 'check:Send', trailing: 'trash:Discard', open: 'leading'}),
    h(T.SwipeRow, {icon: 'code', title: 'Rate limiter', subtitle: 'Waiting on you', leading: 'check:Approve', trailing: 'close:Deny', open: 'trailing'}),
    h(T.SwipeRow, {icon: 'doc', title: 'Q4 plan, section 2', subtitle: 'Drag me', leading: 'check:Keep', trailing: 'trash:Discard'})""",
"title: React.ReactNode; subtitle?: string; icon?: IconName; avatar?: string; value?: string; leading?: string; trailing?: string; open?: 'leading' | 'trailing'; onSwipe?: (side: 'leading' | 'trailing') => void; children?: React.ReactNode")

C["Screen"] = ("Android", 560, False, """# Screen

An Android phone screen, edge to edge: a status bar at the top, the gesture bar at the bottom, and your content drawing under both.

You provide: children (they fill the screen as a column), optional `tone` (the page hue), `theme`, `time`, and `live` (the text of a Live Update chip in the status bar, seven characters or fewer).

`back` shows a predictive back swipe part-way, from 0 to 1: the screen shrinks toward 90 percent, shifts and rounds, and the screen behind shows. Use it to spec where back leads.

Sizes are 360 by 760 unless you pass `width` and `height`. The bars here are drawings: on a device, read the real insets. Keep targets out of both bars; let content and the page tint run under them.
""", """    h(T.Screen, {tone: 'sky', live: '41/60', width: 264, height: 500},
      h(T.TopBar, {large: true, title: 'api-server', back: 'none', actions: 'search:Search'}),
      h('div', {style: {padding: '0 16px', display: 'flex', flexDirection: 'column', gap: 12, flex: 1}}, h(T.Card, {tone: 'hue'}, h('span', {className: 'title-3'}, 'Fix flaky login test'), h(T.Progress, {value: 68})), h(T.List, null, h(T.ListRow, {title: 'Rate limiter', chevron: true}), h(T.ListRow, {title: 'Upgrade deps', chevron: true}))),
      h('div', {style: {padding: '0 12px 32px'}}, h(T.Composer, {placeholder: 'Describe the task'}))),
    h(T.Screen, {tone: 'sky', back: 0.8, width: 264, height: 500},
      h(T.TopBar, {title: 'Fix flaky login test'}),
      h('div', {style: {padding: '0 20px', display: 'flex', flexDirection: 'column', gap: 12}}, h(T.Diff, {file: 'session.ts', lines: '-  const ttl = 30|+  const ttl = clock.now() + 30'})))""",
"tone?: 'hue' | Hue; theme?: 'light' | 'dark'; time?: string; live?: string; liveIcon?: IconName; back?: number; width?: number; height?: number; children?: React.ReactNode")

C["LiveUpdate"] = ("Android", 330, True, """# LiveUpdate

What Thumb hands to Android for a run in progress. The system draws it: a chip in the status bar, and a progress notification on the lock screen and in the shade. This is the template for the content, not a copy of the system's look.

- `variant="chip"`: an icon and seven characters or fewer, the one fact that changes ("41/60", "2 min").
- The card (default): `title` (what is running), `text` (the step, in words), `progress` 0 to 100 over `segments` (the stages, by weight: "2,5,1"), and `actions`, two at most ("Pause|Open").

Use it only for work someone started and is waiting on: a run, a render, a recording. Not for news, not as a shortcut into the app. It ends when the work ends, with a normal notification that says how it went.

Inside the app the same run is a `LiveActivity` row. Keep the words identical in both.
""", """    h('div', {style: {display: 'flex', gap: 8, alignItems: 'center'}}, h(T.LiveUpdate, {variant: 'chip', tone: 'sky', icon: 'code', text: '41/60'}), h(T.LiveUpdate, {variant: 'chip', tone: 'clay', icon: 'video', text: '2 min'}), h(T.LiveUpdate, {variant: 'chip', tone: 'rose', icon: 'mic', text: '12:04'})),
    h(T.LiveUpdate, {tone: 'sky', icon: 'code', title: 'Fix flaky login test', text: 'Running tests, 41 of 60', segments: '2,5,1', progress: 62, actions: 'Pause|Open'})""",
"variant?: 'card' | 'chip'; title?: string; text?: string; app?: string; time?: string; icon?: IconName; segments?: string | number[]; progress?: number; actions?: string | string[]; tone?: 'hue' | Hue; children?: React.ReactNode")

# ---- round three: brand, system surfaces, transitions ----
C["Logo"] = ("Brand", 250, False, """# Logo

Thumb's mark is an upright pill with a round hole near the top: a thumb, a tag, a switch that is on. One shape, one colour.

- `variant="wordmark"` (default): the mark and the name. Use it once, where the product introduces itself.
- `variant="mark"`: the mark alone, in the text colour. Anywhere under 32px.
- `variant="icon"`: the launcher icon, ink mark on sky. `variant="ink"`: the same on ink, for dark shelves.
- `variant="mono"`: the themed icon. Android paints it in the person's wallpaper colours; here it takes `tone` (use `tone="system"` on a system surface).

You provide: `size` in px. Keep clear space of half the mark's width on every side. Do not tilt it, outline it, fill the hole, or set the mark in a hue: it is ink on light and light on ink.

The launcher icon ships as an adaptive icon with three layers: the sky background, the mark as foreground inside the middle two thirds, and the mark again as the monochrome layer.
""", """    h(T.Logo, {size: 44}), h(T.Logo, {variant: 'mark', size: 40}),
    h(T.Logo, {variant: 'icon', size: 72}), h(T.Logo, {variant: 'ink', size: 72}),
    h('span', {style: {'--system-tint': '#f3d9c8', '--system-ink': '#5a2a10'}}, h(T.Logo, {variant: 'mono', tone: 'system', size: 72})),
    h('span', {style: {'--system-tint': '#cfe3d4', '--system-ink': '#143d24'}}, h(T.Logo, {variant: 'mono', tone: 'system', size: 72}))""",
"variant?: 'wordmark' | 'mark' | 'icon' | 'ink' | 'mono'; size?: number; tone?: 'hue' | Hue | 'system'")

C["EmptyArt"] = ("Brand", 420, False, """# EmptyArt

A small picture for a screen with nothing on it yet, drawn from the mark's own shapes: pills, discs and one ink line.

You provide: `kind` (`code`, `writing`, `inbox`, `video`, `data`, `talk`, `offline`, `done`), optional `size` (width in px, 160 by default) and `tone`. It takes the page hue, so the same picture belongs to whichever place it is in.

One per screen, above the headline, and only on empty and finished states. It is decoration: the headline and the first action carry the meaning, so give it a `label` only if it replaces words.

No faces, no scenes, no gradients. If a state needs a new picture, build it from the same pieces.
""", """    T.EmptyArt.kinds.map(function (k, i) { return h('div', {key: k, className: 'tb-hue-' + ['sky', 'lilac', 'mint', 'clay', 'sun', 'rose', 'sky', 'mint'][i], style: {display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 6}}, h(T.EmptyArt, {kind: k, size: 140}), h('span', {className: 'caption', style: {color: 'var(--ink-2)'}}, k)); })""",
"kind: 'code' | 'writing' | 'inbox' | 'video' | 'data' | 'talk' | 'offline' | 'done'; size?: number; tone?: 'hue' | Hue; label?: string")

C["Widget"] = ("Android", 400, False, """# Widget

What Thumb puts on the home screen. Three sizes, each one job.

- `size="2x2"`: one number that matters. `value` and `label` ("3", "need you"). Tapping opens that list.
- `size="4x2"`: the run you are waiting on. `title`, `text` (the step), `progress`, and `actions`, two at most. The first is the one you would do from the home screen ("Approve").
- `size="4x1"`: ask without opening the app. `ask` is the placeholder; the mic starts dictation.

`tone="system"` takes the person's wallpaper colours, which is where a widget should start: the home screen is theirs. A Thumb hue is for a widget pinned to one place ("Inbox").

Only low-risk approvals can be done from a widget. Anything that cannot be undone opens the app. A widget shows what is true now and never animates for attention.
""", """    h('span', {style: {display: 'contents', '--system-tint': '#f3d9c8', '--system-ink': '#5a2a10', '--system-wash': '#fbeee6', '--system-solid': '#a2491c'}},
      h(T.Widget, {size: '2x2', tone: 'system', value: '3', label: 'need you'}),
      h(T.Widget, {size: '4x2', tone: 'system', title: 'Fix flaky login test', text: 'Wants to push 3 commits', progress: 68, actions: 'Approve|Open'})),
    h(T.Widget, {size: '4x1', tone: 'mint', ask: 'Ask about your inbox'}), h(T.Widget, {size: '2x2', tone: 'sky', value: '41/60', label: 'tests passed'})""",
"size?: '2x2' | '4x2' | '4x1'; title?: string; text?: string; value?: string; label?: string; progress?: number; actions?: string | string[]; ask?: string; app?: string; tone?: 'hue' | Hue | 'system'; children?: React.ReactNode")

C["QuickTile"] = ("Android", 190, False, """# QuickTile

Thumb's tile in Quick Settings: one switch you reach from anywhere. The system draws the tile; this is the content and the two states.

You provide: `label` (two words: "Record notes"), `state` (what it is doing: "Off", "Recording, 12:04"), `on`, and an `icon` if the mark is not right. `small` is the one-cell size, icon only.

One tile, one verb. Tapping toggles; a long press opens the app at that place. Use it for something that starts and stops (recording, a run, do not disturb for agents). A tile that only opens the app is a shortcut, and a shortcut belongs in a widget.

Off is the system's neutral. On takes the system's accent, so it uses `tone="system"` here.
""", """    h('span', {style: {display: 'contents', '--system-tint': '#cfe3d4', '--system-ink': '#143d24'}},
      h(T.QuickTile, {label: 'Record notes', state: 'Off', icon: 'mic'}), h(T.QuickTile, {label: 'Record notes', state: 'Recording, 12:04', icon: 'mic', on: true, tone: 'system'}),
      h(T.QuickTile, {label: 'Thumb', small: true}), h(T.QuickTile, {label: 'Thumb', small: true, on: true, tone: 'system'}))""",
"label: string; state?: string; icon?: IconName; on?: boolean; small?: boolean; tone?: 'hue' | Hue | 'system'")

C["Transition"] = ("Motion", 560, False, """# Transition

How one screen replaces another. Five moves, each with one meaning. Tap a specimen to play it.

- **forward**: going deeper. The new screen slides in 32px from the trailing edge on `--spring-slow` while the old one fades back. Class `tb-enter-forward` on the arriving screen, `tb-exit-forward` on the leaving one.
- **back**: the reverse, and the release of a back swipe. `tb-enter-back`, `tb-exit-back`.
- **up**: a sheet or a task that sits on top. It rises from the bottom edge; what is behind dims and stays put. `tb-enter-up`, `tb-exit-up`.
- **fade**: switching between places of equal rank (tabs). A short fade through, no direction. `tb-enter-fade`, `tb-exit-fade`.
- **grow**: opening the thing you touched. The row or card grows into the screen. `tb-enter-grow`, `tb-exit-grow`.

Position and size ride a spatial spring; opacity rides an effect spring. Glass chrome does not move with the screens: the tab bar and composer stay where they are and the content changes under them.

With reduced motion on, every one of these becomes an instant swap.

You provide (for a specimen): `kind`, two children, `height`.
""", """    ['forward', 'back', 'up', 'fade', 'grow'].map(function (k) {
      function pane(t, tone) { return h('div', {style: {padding: 16, display: 'flex', flexDirection: 'column', gap: 10, height: '100%', boxSizing: 'border-box'}}, h('span', {className: 'title-3'}, t), h(T.Card, {tone: tone}, h(T.Skeleton, {lines: '90,60'})), h(T.Skeleton, {lines: '80,70,40'})); }
      return h('div', {key: k, style: {width: 180, display: 'flex', flexDirection: 'column', gap: 6}}, h(T.Transition, {kind: k, height: 220}, pane('Tasks', 'sky'), pane('Run', 'mint')), h('span', {className: 'caption', style: {color: 'var(--ink-2)'}}, k));
    })""",
"kind?: 'forward' | 'back' | 'up' | 'fade' | 'grow'; height?: number; children?: React.ReactNode")
