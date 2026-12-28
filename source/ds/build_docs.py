"""Write component READMEs, previews, index.d.ts for Thumb."""
import os, json
P = '/home/claude/ds/project/components'

PREVIEW = '''<!-- @dsCard group="{group}" height={height} -->
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>{name} — preview</title>
<style>html, body {{ margin: 0; background: var(--ground); }}</style></head>
<body>
<div id="root" class="tb-stage{col}"></div>
<script>
  var T = window.Thumb, h = React.createElement, F = React.Fragment;
  ReactDOM.createRoot(document.getElementById('root')).render(h(F, null,
{body}
  ));
</script>
</body>
</html>
'''

# name: (group, height, column?, readme, preview-body, d.ts props)
C = {}

C["Button"] = ("Actions", 180, True, """# Button

The thing a screen is for. A pill, 48px tall. Pressed, it squares off to a rounded rectangle and springs back. There is no ripple.

- **primary** (ink fill): once per screen, at the bottom, inside thumb reach. Make it `block` when it stands alone.
- **secondary** (wash fill): everything else. On a tinted card it turns to a veil by itself.
- **ghost**: a text action beside a real button. **critical**: a destructive action, always with its word.
- **glass**: one floating control over media or content. It takes the glass material. On a tinted card use secondary, which turns to a veil.
- Sizes: `sm` 36px for inside cards (it still answers across 48px), `md` 48px, `lg` 56px, `xl` 72px for one round control. `icon-only` makes a circle; give it an `aria-label`.

You provide: the label (verb first, sentence case, two words if you can), `variant`, `size`, optional `icon` and `trailing-icon` (names from Icon).

Do not put two primary buttons on one screen. Do not write "Submit" or "OK": say what happens ("Send", "Create pull request").
""", """    h('div', {style: {display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center'}},
      h(T.Button, {variant: 'primary'}, 'Send'), h(T.Button, null, 'Edit'), h(T.Button, {variant: 'ghost'}, 'Later'),
      h(T.Button, {variant: 'critical', icon: 'trash'}, 'Delete'), h(T.Button, {icon: 'mic', iconOnly: true, 'aria-label': 'Dictate'})),
    h('div', {style: {display: 'flex', gap: 8, alignItems: 'center'}},
      h(T.Button, {size: 'sm', variant: 'primary'}, 'Keep'), h(T.Button, {size: 'sm'}, 'Revise'), h(T.Button, {size: 'sm'}, 'Reject')),
    h(T.Button, {variant: 'primary', size: 'lg', block: true, trailingIcon: 'arrow-right'}, 'Create pull request')""",
"variant?: 'primary' | 'secondary' | 'ghost' | 'glass' | 'critical'; size?: 'sm' | 'md' | 'lg' | 'xl'; block?: boolean; icon?: IconName; trailingIcon?: IconName; iconOnly?: boolean; disabled?: boolean; onClick?: () => void; children?: React.ReactNode")

C["Chip"] = ("Actions", 120, False, """# Chip

A choice or a suggestion you can tap. 36px tall, pill.

- A row of chips filters or picks one of a few ("All, Frame, Wheels"). The picked one is `selected` (ink fill).
- `suggest` (outlined, no fill) is a prompt the person might want: "Shorter", "Add a greeting".
- `size="sm"` (28px) only where a 48px hit area still fits around it.

You provide: one to three words, `selected`, optional `icon`.

A chip does something when tapped. A label that does nothing is a Tag.
""", """    h(T.Chip, {selected: true}, 'All'), h(T.Chip, null, 'Frame'), h(T.Chip, null, 'Wheels'), h(T.Chip, null, 'Drivetrain'),
    h(T.Chip, {suggest: true}, 'Shorter'), h(T.Chip, {suggest: true, icon: 'spark'}, 'Add a greeting')""",
"selected?: boolean; suggest?: boolean; size?: 'sm' | 'md'; icon?: IconName; onClick?: () => void; children?: React.ReactNode")

C["Toast"] = ("Actions", 96, False, """# Toast

What just happened, and the way to take it back. An ink pill that floats above the bottom edge for five seconds.

You provide: three or four words, and `action` when it can be undone ("Undo").

Every automatic or swipe action gets one. Never use it for an error that needs a decision: that is a screen state.
""", """    h(T.Toast, {action: 'Undo'}, 'Sent to Dana'), h(T.Toast, null, 'Saved on this phone')""",
"action?: string; onAction?: () => void; children?: React.ReactNode")

C["Tag"] = ("Status", 110, False, """# Tag

One or two words of status beside a title. It does nothing when tapped.

- **neutral** (default): a plain fact. Add `icon="check"` when the fact is "done".
- **hue** or a hue name (`sky`, `mint`, `sun`, `lilac`, `clay`, `rose`): the thing that needs the eye right now. One per group.
- **critical**: failed or destructive. **ink**: a count or a mode on a busy ground. **veil**: on a tint or on media (tags inside a tinted Card switch to it by themselves). A tag is content, so it is never glass.
- `dot` adds a live dot.

Status is never colour alone: the word carries it.
""", """    h(T.Tag, {icon: 'check'}, 'Done'), h(T.Tag, null, 'Draft'), h(T.Tag, {tone: 'sky', dot: true}, 'Live'), h(T.Tag, {tone: 'sun'}, 'Needs you'),
    h(T.Tag, {tone: 'lilac'}, '4 sections'), h(T.Tag, {tone: 'critical'}, 'Failed'), h(T.Tag, {tone: 'ink'}, '3 changes')""",
"tone?: 'neutral' | 'hue' | Hue | 'ink' | 'critical' | 'veil'; dot?: boolean; icon?: IconName; children?: React.ReactNode")

C["Progress"] = ("Status", 96, True, """# Progress

How far along, as a 6px bar. Use it only when you know the fraction; otherwise name the step in words.

You provide: `value` 0 to 100 and a `label` for screen readers. `tone` paints the bar in a hue; inside a tinted or ink Card it takes the card's text colour.

Never a bare spinner. Show the step beside it ("Two of three read").
""", """    h(T.Progress, {value: 66, label: 'Two of three steps'}), h(T.Progress, {value: 40, tone: 'sky', label: 'Drafting'}),
    h(T.Card, {tone: 'mint'}, h('span', {className: 'callout'}, 'Drafting replies'), h(T.Progress, {value: 55}))""",
"value: number; tone?: 'hue' | Hue; label?: string")

C["Skeleton"] = ("Status", 120, True, """# Skeleton

The shape of text that is still arriving. Bars 10px tall at the widths you give.

You provide: `lines`, the widths in percent ("92,80,56").

Use it while an answer streams and in wireframes where the words do not matter yet. Replace bars with words block by block as they arrive; never swap the whole card at once.
""", """    h(T.Skeleton, {lines: '92,80,56'}), h(T.Card, {tone: 'lilac'}, h(T.Skeleton, {lines: '94,70'}))""",
"lines?: string | number[]")

C["LiveActivity"] = ("Status", 150, True, """# LiveActivity

Work that keeps going after you leave the screen. One row: a dot, what is running, where it is, and at most one control.

It is the in-app twin of an Android Live Update (see LiveUpdate for what the system gets), so keep it to what fits there: `title` (three or four words), `detail` (the step), one trailing child.

`material="glass"` over a wallpaper or media; the default ink pill on ground. `tone` colours the dot.

One per screen. If two things are running, the row says "2 running" and opens the list.
""", """    h(T.LiveActivity, {title: 'Fix flaky login test', detail: 'Step 3 of 3', tone: 'sky'}, h(T.Button, {size: 'sm', icon: 'stop', iconOnly: true, 'aria-label': 'Stop'})),
    h(T.LiveActivity, {title: 'Recording', detail: 'Acme renewal', tone: 'rose', material: 'glass'}, h(T.Waveform, {bars: 9, height: 24, live: true}))""",
"title: string; detail?: string; material?: 'ink' | 'glass'; tone?: 'hue' | Hue; children?: React.ReactNode")

C["Card"] = ("Containers", 330, True, """# Card

One idea in a rounded box. 24px corners, 16px padding, 12px between its parts.

- **plain** (hairline outline on surface): an answer block, a group of rows.
- **wash**: a quieter box inside an answer, a quote, a preview.
- **a hue** (`tone="sky"` and so on, or `tone="hue"` to take the screen's hue): the one card the screen is about. The whole card is tinted and its text turns to that hue's ink. `soft` uses the faint wash step and keeps ink text.
- **ink**: a terminal block, a hero number.

Tint the whole card. Never a coloured edge on one side. No shadow: cards sit flat on the ground.

Corners nest: what sits inside a card uses `radius-xs` (card radius minus padding). One tinted card per screen; two at most when they are the two choices.

In a Design canvas write it as markup, `<div class="tb-card tb-toned tb-on-tint">`, so its contents stay editable.
""", """    h(T.Card, null, h(T.Eyebrow, null, 'Number of people'), h(T.Stepper, {value: 5, label: 'People'})),
    h(T.Card, {tone: 'sky'}, h('span', {className: 'title-3'}, 'Mock the clock'), h('span', {className: 'callout'}, 'Small change. Hides the cause.'), h('div', {style: {display: 'flex', gap: 8}}, h(T.Tag, null, '1 file'), h(T.Tag, null, 'Low risk'))),
    h(T.Card, {tone: 'ink'}, h(T.Stat, {value: '4.2', unit: '%', label: 'Churn, week 6'}))""",
"tone?: 'plain' | 'wash' | 'ink' | 'hue' | Hue; soft?: boolean; flush?: boolean; stream?: boolean; children?: React.ReactNode")

C["List"] = ("Containers", 250, True, """# List

Rows that belong together, in one rounded box with hairlines between them.

You provide: `ListRow` children. `tone="wash"` for a list inside a card; `tone="ghost"` (dashed outline, no fill) for things that do not exist yet: suggestions, an empty slot.

A lone row is still a List of one. Do not stack separate boxed rows with gaps between: group them.

In a Design canvas write it as markup: `<div class="tb-list"><div class="tb-row">…</div></div>`.
""", """    h(T.List, null,
      h(T.ListRow, {title: 'Fix flaky login test', selected: true}, h(T.Tag, {dot: true}, 'Live')),
      h(T.ListRow, {title: 'Rate limiter', subtitle: 'Waiting on you'}, h(T.Tag, {tone: 'sun'}, 'Review')),
      h(T.ListRow, {title: 'Bone-in leg of lamb', value: '2.0 kg'}),
      h(T.ListRow, {title: 'Open settings', chevron: true})),
    h(T.List, {tone: 'ghost'}, h(T.ListRow, {title: 'Explain this repo', chevron: true}))""",
"tone?: 'plain' | 'wash' | 'ghost'; children?: React.ReactNode")

C["ListRow"] = ("Containers", 300, True, """# ListRow

One thing you can open, pick or read across. 56px tall at least, and it grows with larger text.

You provide: `title`; optional `subtitle`, `value` (a number or short fact, right-aligned, bold), `chevron` (it opens something), a leading `icon`, `avatar` (initials) or `index` ("01"), and trailing children: a Tag, a Switch, a small Button.

- `selected`: the row takes the screen's hue as a full tint. One selected row per list.
- `tone="ink"`: the row that is failing or blocking.
- `muted`: done and no longer interesting. `strike`: crossed off.
- `mono`: the title is code or a file name.

The title is the tap target for the whole row. Put at most one control at the trailing edge.
""", """    h(T.List, null,
      h(T.ListRow, {avatar: 'JL', title: 'Refund request', subtitle: 'Order 4417'}, h(T.Tag, {tone: 'mint'}, 'Draft ready')),
      h(T.ListRow, {icon: 'lock', title: 'Ask before deleting'}, h(T.Switch, {checked: true, label: 'Ask before deleting'})),
      h(T.ListRow, {index: '03', title: 'Insight', tone: 'ink'}, h(T.Tag, null, 'Failed')),
      h(T.ListRow, {title: 'auth.test.ts', mono: true}, h(T.Tag, null, 'New')),
      h(T.ListRow, {title: 'Bump node to 24', muted: true}, h(T.Tag, {icon: 'check'}, 'Merged')))""",
"title: React.ReactNode; subtitle?: string; value?: string; chevron?: boolean; icon?: IconName; avatar?: string; index?: string; selected?: boolean; tone?: 'ink'; muted?: boolean; strike?: boolean; mono?: boolean; static?: boolean; onClick?: () => void; children?: React.ReactNode")

C["Sheet"] = ("Containers", 240, True, """# Sheet

A panel that rises over the screen for one job, with a grabber at the top. 32px top corners.

`floating` insets it from the screen edges with all four corners round, the way current phone sheets sit.

You provide: the children. Give it the height of whatever it covers, so the content above it does not jump when it opens.

One sheet at a time. A sheet never opens another sheet.
""", """    h(T.Sheet, {floating: true}, h('div', {style: {display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}, h('span', {className: 'title-3'}, 'B-roll'), h(T.Tag, null, '4.2 s')),
      h(T.Slider, {value: 62, label: 'Trim'}), h('div', {style: {display: 'flex', gap: 8}}, h(T.Chip, {size: 'sm', selected: true}, 'Snap'), h(T.Chip, {size: 'sm'}, 'Pinch to zoom')))""",
"floating?: boolean; children?: React.ReactNode")

C["Bubble"] = ("Containers", 130, True, """# Bubble

What the person said. Right-aligned, wash fill, one corner tucked.

The reply has no bubble: it is text and cards straight on the ground. Only the person's words are boxed.

You provide: their words. `tone` tints it with a hue wash.
""", """    h(T.Bubble, null, 'Give me a plan for a Sunday roast. Still figuring out numbers.'), h(T.Bubble, {tone: 'sky'}, 'Break down the design of a 7-speed bike')""",
"tone?: 'hue' | Hue; children?: React.ReactNode")

C["Composer"] = ("Inputs", 230, True, """# Composer

Where you ask. A glass pill, 64px tall, that floats above the gesture bar, over the content.

Three states: resting (placeholder, mic, send), `listening` (a live waveform and stop), `busy` (stop).

You provide: `placeholder` (what to ask here, in three or four words: "Ask about week 6"), or `value`.

Glass belongs to the floating layer: this, a TabBar or Toolbar, a TopBar once content scrolls under it. Content scrolls under it; leave 104px of padding at the bottom of the scroll so the last row can clear it.
""", """    h(T.Composer, {placeholder: 'Describe the task'}), h(T.Composer, {value: 'Fix the flaky login test'}), h(T.Composer, {listening: true})""",
"placeholder?: string; value?: string; listening?: boolean; busy?: boolean")

C["Field"] = ("Inputs", 200, True, """# Field

A typed value with its name above it. Wash fill, 16px corners, 52px tall.

You provide: `label`, and `value` or `placeholder`. `multiline` for a note.

Prefer a Chip, a Stepper or the Composer when the answer is a choice, a count or a sentence to an agent. A Field is for a name, an address, a number nobody can guess.
""", """    h(T.Field, {label: 'To', value: 'Dana Whitfield'}), h(T.Field, {label: 'Note', placeholder: 'Keep the old timeout here', multiline: true})""",
"label?: string; value?: string; placeholder?: string; multiline?: boolean")

C["Stepper"] = ("Inputs", 110, True, """# Stepper

A small count you change by one. Two 48px round buttons and the number between them.

You provide: `value`, `label` (the unit: "People"), optional `min` and `max`, `on-change`.

Everything that depends on the number updates as it changes, in place.
""", """    h(T.Card, null, h(T.Eyebrow, null, 'Number of people'), h(T.Stepper, {value: 5, label: 'People'}))""",
"value?: number; label?: string; min?: number; max?: number; onChange?: (value: number) => void")

C["Check"] = ("Inputs", 230, True, """# Check

A thing to do, and whether it is done. A 24px circle that fills with ink.

You provide: `label`; optional `meta` above it (a time), `note` under it, `checked`, `strike` to cross the text out once done.

Use it for steps and tasks. For a setting that is on or off, use Switch.
""", """    h(T.Check, {checked: true, strike: true, meta: 'Saturday', label: 'Prep ahead', note: 'Make the crumble, set the table.'}),
    h(T.Check, {meta: '12:30 PM', label: 'Prepare the lamb', note: 'Season with garlic, rosemary and lemon.'}),
    h(T.Check, {label: 'Loop in legal'})""",
"checked?: boolean; label?: string; meta?: string; note?: string; strike?: boolean; onChange?: (checked: boolean) => void")

C["Switch"] = ("Inputs", 96, False, """# Switch

A setting that is on or off, at the trailing edge of a ListRow. 52 by 32px.

You provide: `checked` and a `label` for screen readers (the row's title).

The change takes effect at once. If it needs a confirm, it is a Button, not a Switch.
""", """    h(T.Switch, {checked: true, label: 'Ask before deleting'}), h(T.Switch, {label: 'Always allow in this repo'})""",
"checked?: boolean; label?: string; onChange?: (checked: boolean) => void")

C["Segmented"] = ("Inputs", 150, True, """# Segmented

Two or three views of the same thing: Before and After, Mine and Generated.

You provide: `options` ("Before|After") and `value`. `block` fills the width; `size="sm"` sits in a card header.

Four options or more is a row of Chips. Put it above what it changes, so the content under it does not move the control.
""", """    h(T.Segmented, {options: 'Before|After', value: 'After'}), h(T.Segmented, {options: 'Idea|Script|Voice|Look|Share', value: 'Look', block: true, size: 'sm'})""",
"options: string | string[]; value?: string; block?: boolean; size?: 'sm' | 'md'; onChange?: (value: string) => void")

C["Slider"] = ("Inputs", 130, True, """# Slider

A value you drag. A fat 28px track, easy to hit with a thumb.

You provide: `value` 0 to 100, a `label`, optional `tone`.

Show the number it sets nearby. For a count under ten use a Stepper.
""", """    h(T.Slider, {value: 62, label: 'Explode'}), h(T.Slider, {value: 30, tone: 'clay', label: 'Trim'})""",
"value?: number; label?: string; tone?: 'hue' | Hue; onChange?: (value: number) => void")

C["TabBar"] = ("Navigation", 110, False, """# TabBar

The app's three to five places, floating at the bottom as a glass pill. The current place shows its name; the others are icons.

You provide: `items` ("home:Today|inbox:Inbox|code:Code") and `active`.

`rail` stands it up as a side rail of icons, for screens 600dp and wider.

It floats over content with the Composer above it or beside it. The current place is an ink pill and the others are ink icons, because nothing on glass is grey.
""", """    h(T.TabBar, {items: 'home:Today|inbox:Inbox|code:Code|chart:Data', active: 'Inbox'})""",
"items: string | { icon?: IconName; label: string }[]; active?: string; rail?: boolean")

C["Stat"] = ("Data", 150, False, """# Stat

One number that answers the question, large.

You provide: `value`, optional `unit` and `label`. Put it in an ink or tinted Card when it is the headline.

One per screen. Two numbers side by side are a comparison: give each its own card.
""", """    h(T.Stat, {value: '53', unit: '°F', label: 'Seattle, mostly sunny'}), h(T.Card, {tone: 'ink', style: {minWidth: 180}}, h(T.Stat, {value: '4.2', unit: '%', label: 'Churn, week 6'}))""",
"value: string | number; unit?: string; label?: string; children?: React.ReactNode")

C["MiniBars"] = ("Data", 180, True, """# MiniBars

A few values side by side, with one picked out.

You provide: `values` ("30,36,34,40,44,100,70,52"), `selected` (index), `height`, a `label` that says what it shows. The selected bar takes the screen's hue; the rest stay quiet.

Each bar gets a 48px-wide hit column even when drawn thinner. Name the selected bar in words next to the chart.
""", """    h(T.MiniBars, {values: '30,36,34,40,44,100,70,52', selected: 5, tone: 'sun', label: 'Churn by week, week 6 highest'})""",
"values: string | number[]; selected?: number; height?: number; tone?: 'hue' | Hue; label?: string")

C["Sparkline"] = ("Data", 96, False, """# Sparkline

The direction of a number, at the trailing edge of a row.

You provide: `values` and a `label` ("Revenue, up"). 64 by 24px unless you say otherwise.

It shows shape, not values. If the value matters, print it.
""", """    h(T.Sparkline, {values: '4,7,6,12,10,16,14', tone: 'mint', label: 'Up'}), h(T.Sparkline, {values: '15,12,13,8,10,5,6', label: 'Down'})""",
"values: string | number[]; width?: number; height?: number; tone?: 'hue' | Hue; label?: string")

C["Media"] = ("Media", 260, True, """# Media

A picture or a clip, or the place where one will be. 16px corners.

You provide: `ratio` ("16:9", "1:1", "3:4") or `height`, optional `label` (a veil tag in the corner), `play` (a glass play button), and a real image as a child when you have one.

Empty, it is a hue tint; `tone="none"` keeps it neutral. Do not lay text over a photo; captions go under it.
""", """    h(T.Media, {ratio: '16:9', tone: 'clay', play: true, label: 'Beat 02'})""",
"ratio?: string; height?: number; label?: string; play?: boolean; tone?: 'hue' | Hue | 'none'; children?: React.ReactNode")

C["Waveform"] = ("Media", 110, False, """# Waveform

Sound, drawn. Bars in the text colour.

You provide: `bars` (count), `height`, and `live` while it is listening or playing.

It moves only while sound is moving. With Reduce Motion on it stands still.
""", """    h(T.Waveform, {bars: 18, height: 48}), h('span', {style: {color: 'var(--rose-solid)'}}, h(T.Waveform, {bars: 11, height: 32, live: true}))""",
"bars?: number; height?: number; live?: boolean")

C["Avatar"] = ("Media", 96, False, """# Avatar

A person, as initials in a circle. 28, 36 or 44px.

You provide: `initials` (two letters), optional `size` and `tone` (`tone="none"` keeps it neutral inside a hue).

Wrap several in `tb-avatar-stack` to overlap them. More than three: show two and "+2".
""", """    h(T.Avatar, {initials: 'JL', tone: 'mint'}), h(T.Avatar, {initials: 'MK', tone: 'lilac'}), h(T.Avatar, {initials: 'PS', size: 'lg', tone: 'sun'}),
    h('span', {className: 'tb-avatar-stack'}, h(T.Avatar, {initials: 'DW', size: 'sm', tone: 'sky'}), h(T.Avatar, {initials: 'RM', size: 'sm', tone: 'rose'}), h(T.Avatar, {initials: '+1', size: 'sm'}))""",
"initials?: string; size?: 'sm' | 'md' | 'lg'; tone?: 'hue' | Hue | 'none'")

C["Icon"] = ("Media", 200, False, """# Icon

The system's own line icons: 24px, 1.75 stroke, round ends, drawn in the text colour.

You provide: `name`, optional `size`. Give it an `aria-label` only when it stands alone without a word.

Names: plus, minus, check, close, chevron-right, chevron-left, chevron-down, arrow-up, arrow-right, arrow-left, arrow-down, shield, terminal, mic, stop, play, pause, search, spark, undo, more, clock, lock, bell, edit, trash, link, doc, code, inbox, video, chart, chat, camera, home, user, scissors, swap, share, alert, grip.

An icon goes with a word, except in a round button and a tab. No emoji.
""", """    T.Icon.names.map(function (n) { return h('span', {key: n, title: n, style: {width: 40, height: 40, display: 'grid', placeItems: 'center', borderRadius: 12, background: 'var(--wash)'}}, h(T.Icon, {name: n, size: 22})); })""",
"name: IconName; size?: number; strokeWidth?: number")

C["Eyebrow"] = ("Type", 80, False, """# Eyebrow

A quiet name over a group: 12px, uppercase, spaced, `ink-2`.

Use few. If the group explains itself, leave the eyebrow off.
""", """    h(T.Eyebrow, null, 'Number of people')""",
"children?: React.ReactNode")

exec(open('/home/claude/ds/docs_new.py').read())

ORDER = ["Button", "Chip", "Tag", "Icon", "Card", "List", "ListRow", "Stepper", "Check", "Switch", "Segmented", "Slider", "Progress", "Bubble",
         "Composer", "TabBar", "Sheet", "Avatar", "Eyebrow", "Stat", "Skeleton", "Waveform", "MiniBars", "Sparkline", "Media", "LiveActivity", "Field", "Toast",
         "Glass", "TopBar", "Toolbar", "Menu", "ApprovalCard", "Diff", "Scrubber", "Dialog", "SwipeRow", "Screen", "LiveUpdate",
         "Logo", "EmptyArt", "Widget", "QuickTile", "Transition"]
assert set(ORDER) == set(C), set(ORDER) ^ set(C)

dts = ["import type * as React from 'react';",
       "export type Hue = 'sky' | 'mint' | 'sun' | 'lilac' | 'clay' | 'rose';",
       "export type IconName = 'plus' | 'minus' | 'check' | 'close' | 'chevron-right' | 'chevron-left' | 'chevron-down' | 'arrow-up' | 'arrow-right' | 'arrow-left' | 'arrow-down' | 'shield' | 'terminal' | 'mic' | 'stop' | 'play' | 'pause' | 'search' | 'spark' | 'undo' | 'more' | 'clock' | 'lock' | 'bell' | 'edit' | 'trash' | 'link' | 'doc' | 'code' | 'inbox' | 'video' | 'chart' | 'chat' | 'camera' | 'home' | 'user' | 'scissors' | 'swap' | 'share' | 'alert' | 'grip';"]
for name in ORDER:
    group, height, colm, readme, body, props = C[name]
    d = os.path.join(P, name); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "README.md"), "w").write(readme)
    open(os.path.join(d, "preview.html"), "w").write(PREVIEW.format(group=group, height=height, name=name, col=(" tb-stage-col" if colm is True else (colm or "")), body=body))
    dts.append(f"export interface {name}Props {{ {props} }}")
    dts.append(f"export declare function {name}(props: {name}Props): React.ReactElement;")
dts.append("declare global { interface Window { Thumb: { " + "; ".join(f"{n}: typeof {n}" for n in ORDER) + " } } }")
open(os.path.join(P, "index.d.ts"), "w").write("\n".join(dts) + "\n")
print(len(ORDER), "components written")
