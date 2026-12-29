window.THUMB_PREVIEWS = {
  "ApprovalCard": {group: "Agent", height: 640, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.ApprovalCard, {tone: 'sky', title: 'Push 3 commits', agent: 'Code agent, api-server', command: 'git push origin fix/login-timeout', facts: 'Where:origin/fix/login-timeout|Changes:3 files, +41 \u221212', risk: 'medium'}),
    h(T.ApprovalCard, {tone: 'sky', title: 'Delete 214 rows', agent: 'Data agent, sales', command: 'DELETE FROM leads WHERE stale = true', facts: 'Where:production|Undo:None', risk: 'high', approve: 'Delete'})
  ); }},
  "Avatar": {group: "Media", height: 96, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Avatar, {initials: 'JL', tone: 'mint'}), h(T.Avatar, {initials: 'MK', tone: 'lilac'}), h(T.Avatar, {initials: 'PS', size: 'lg', tone: 'sun'}),
    h('span', {className: 'tb-avatar-stack'}, h(T.Avatar, {initials: 'DW', size: 'sm', tone: 'sky'}), h(T.Avatar, {initials: 'RM', size: 'sm', tone: 'rose'}), h(T.Avatar, {initials: '+1', size: 'sm'}))
  ); }},
  "Bubble": {group: "Containers", height: 130, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Bubble, null, 'Give me a plan for a Sunday roast. Still figuring out numbers.'), h(T.Bubble, {tone: 'sky'}, 'Break down the design of a 7-speed bike')
  ); }},
  "Button": {group: "Actions", height: 230, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h('div', {style: {display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center'}},
      h(T.Button, {variant: 'primary'}, 'Send'), h(T.Button, null, 'Edit'), h(T.Button, {variant: 'ghost'}, 'Later'),
      h(T.Button, {variant: 'critical', icon: 'trash'}, 'Delete'), h(T.Button, {icon: 'mic', iconOnly: true, 'aria-label': 'Dictate'}), h(T.Button, {icon: 'play', iconOnly: true, 'aria-label': 'Play'}), h(T.Button, {icon: 'stop', iconOnly: true, 'aria-label': 'Stop'})),
    h('div', {style: {display: 'flex', gap: 8, alignItems: 'center'}},
      h(T.Button, {size: 'sm', variant: 'primary'}, 'Keep'), h(T.Button, {size: 'sm'}, 'Revise'), h(T.Button, {size: 'sm'}, 'Reject')),
    h(T.Button, {variant: 'primary', size: 'lg', block: true, trailingIcon: 'arrow-right'}, 'Create pull request')
  ); }},
  "Card": {group: "Containers", height: 330, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Card, null, h(T.Eyebrow, null, 'Number of people'), h(T.Stepper, {value: 5, label: 'People'})),
    h(T.Card, {tone: 'sky'}, h('span', {className: 'title-3'}, 'Mock the clock'), h('span', {className: 'callout'}, 'Small change. Hides the cause.'), h('div', {style: {display: 'flex', gap: 8}}, h(T.Tag, null, '1 file'), h(T.Tag, null, 'Low risk'))),
    h(T.Card, {tone: 'ink'}, h(T.Stat, {value: '4.2', unit: '%', label: 'Churn, week 6'}))
  ); }},
  "Check": {group: "Inputs", height: 230, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Check, {checked: true, strike: true, meta: 'Saturday', label: 'Prep ahead', note: 'Make the crumble, set the table.'}),
    h(T.Check, {meta: '12:30 PM', label: 'Prepare the lamb', note: 'Season with garlic, rosemary and lemon.'}),
    h(T.Check, {label: 'Loop in legal'})
  ); }},
  "Chip": {group: "Actions", height: 120, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Chip, {single: true, selected: true}, 'All'), h(T.Chip, {single: true}, 'Frame'), h(T.Chip, {single: true}, 'Wheels'), h(T.Chip, {single: true}, 'Drivetrain'),
    h(T.Chip, {suggest: true}, 'Shorter'), h(T.Chip, {suggest: true, icon: 'spark'}, 'Add a greeting'),
    h(T.Chip, {removable: true, icon: 'doc'}, 'auth.test.ts')
  ); }},
  "Composer": {group: "Inputs", height: 230, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Composer, {placeholder: 'Describe the task'}), h(T.Composer, {value: 'Fix the flaky login test'}), h(T.Composer, {listening: true})
  ); }},
  "Dialog": {group: "Containers", height: 330, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Dialog, {tone: 'critical', icon: 'trash', title: 'Delete 214 rows?', confirm: 'Delete', cancel: 'Keep them'}, 'They leave production now. This cannot be undone.')
  ); }},
  "Diff": {group: "Agent", height: 260, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Diff, {file: 'src/auth/session.ts', lines: ' export async function refresh(token) {|-  const ttl = 30|+  const ttl = clock.now() + 30|+  if (expired(token, ttl)) return renew(token)|   return token| }'})
  ); }},
  "EmptyArt": {group: "Brand", height: 420, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    T.EmptyArt.kinds.map(function (k, i) { return h('div', {key: k, className: 'tb-hue-' + ['sky', 'lilac', 'mint', 'clay', 'sun', 'rose', 'sky', 'mint'][i], style: {display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 6}}, h(T.EmptyArt, {kind: k, size: 140}), h('span', {className: 'caption', style: {color: 'var(--ink-2)'}}, k)); })
  ); }},
  "Eyebrow": {group: "Type", height: 80, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Eyebrow, null, 'Number of people')
  ); }},
  "Field": {group: "Inputs", height: 200, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Field, {label: 'To', value: 'Dana Whitfield'}), h(T.Field, {label: 'Note', placeholder: 'Keep the old timeout here', multiline: true})
  ); }},
  "Glass": {group: "Material", height: 430, cls: "tb-stage tb-stage-col tb-stage-busy", render: function (T, h, F) { return h(F, null,
    h('div', {className: 'tb-busy', 'aria-hidden': true}, h('i', {style: {background: 'var(--sky-tint)'}}), h('i', {style: {background: 'var(--fill)'}}), h('i', {style: {background: 'var(--sun-tint)'}}), h('i', {style: {background: 'var(--rose-tint)'}})),
    h(T.TopBar, {floating: true, title: 'api-server', subtitle: '3 runs', actions: 'search:Search|more:More'}),
    h('div', {style: {display: 'flex', gap: 12, justifyContent: 'center'}}, h(T.Glass, {pad: true}, h(T.Button, {variant: 'ghost', icon: 'play', iconOnly: true, 'aria-label': 'Play'})), h(T.Button, {variant: 'glass'}, 'Glass button')),
    h('div', {style: {display: 'flex', justifyContent: 'center'}}, h(T.Toolbar, {items: 'undo:Undo|scissors:Split|trash:Delete|-', active: 'Split', primary: 'Export'})),
    h(T.Composer, {placeholder: 'Ask anything'})
  ); }},
  "Icon": {group: "Media", height: 200, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    T.Icon.names.map(function (n) { return h('span', {key: n, title: n, style: {width: 40, height: 40, display: 'grid', placeItems: 'center', borderRadius: 12, background: 'var(--wash)'}}, h(T.Icon, {name: n, size: 22})); })
  ); }},
  "List": {group: "Containers", height: 250, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.List, null,
      h(T.ListRow, {title: 'Fix flaky login test', selected: true}, h(T.Tag, {dot: true}, 'Live')),
      h(T.ListRow, {title: 'Rate limiter', subtitle: 'Waiting on you'}, h(T.Tag, {tone: 'sun'}, 'Review')),
      h(T.ListRow, {title: 'Bone-in leg of lamb', value: '2.0 kg'}),
      h(T.ListRow, {title: 'Open settings', chevron: true})),
    h(T.List, {tone: 'ghost'}, h(T.ListRow, {title: 'Explain this repo', chevron: true}))
  ); }},
  "ListRow": {group: "Containers", height: 300, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.List, null,
      h(T.ListRow, {avatar: 'JL', title: 'Refund request', subtitle: 'Order 4417'}, h(T.Tag, {tone: 'mint'}, 'Draft ready')),
      h(T.ListRow, {icon: 'lock', title: 'Ask before deleting'}, h(T.Switch, {checked: true, label: 'Ask before deleting'})),
      h(T.ListRow, {index: '03', title: 'Insight', tone: 'ink'}, h(T.Tag, null, 'Failed')),
      h(T.ListRow, {title: 'auth.test.ts', mono: true}, h(T.Tag, null, 'New')),
      h(T.ListRow, {title: 'Bump node to 24', muted: true}, h(T.Tag, {icon: 'check'}, 'Merged')))
  ); }},
  "LiveActivity": {group: "Status", height: 340, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.LiveActivity, {title: 'Fix flaky login test', detail: 'Step 3 of 3', tone: 'sky', control: 'pause'}),
    h(T.LiveActivity, {title: 'Recording', detail: 'Acme renewal', tone: 'rose', material: 'glass', wave: true, time: 724, control: 'stop'}),
    h(T.LiveActivity, {title: 'Recording', detail: 'Acme renewal', tone: 'rose', size: 'lg', wave: true, time: 724, control: 'stop'})
  ); }},
  "LiveUpdate": {group: "Android", height: 330, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h('div', {style: {display: 'flex', gap: 8, alignItems: 'center'}}, h(T.LiveUpdate, {variant: 'chip', tone: 'sky', icon: 'code', text: '41/60'}), h(T.LiveUpdate, {variant: 'chip', tone: 'clay', icon: 'video', text: '2 min'}), h(T.LiveUpdate, {variant: 'chip', tone: 'rose', icon: 'mic', text: '12:04'})),
    h(T.LiveUpdate, {tone: 'sky', icon: 'code', title: 'Fix flaky login test', text: 'Running tests, 41 of 60', segments: '2,5,1', progress: 62, actions: 'Pause|Open'})
  ); }},
  "Logo": {group: "Brand", height: 250, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Logo, {size: 44}), h(T.Logo, {variant: 'mark', size: 40}),
    h(T.Logo, {variant: 'icon', size: 72}), h(T.Logo, {variant: 'ink', size: 72}),
    h('span', {style: {'--system-tint': '#f3d9c8', '--system-ink': '#5a2a10'}}, h(T.Logo, {variant: 'mono', tone: 'system', size: 72})),
    h('span', {style: {'--system-tint': '#cfe3d4', '--system-ink': '#143d24'}}, h(T.Logo, {variant: 'mono', tone: 'system', size: 72}))
  ); }},
  "Media": {group: "Media", height: 260, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Media, {ratio: '16:9', tone: 'clay', play: true, label: 'Beat 02'})
  ); }},
  "Menu": {group: "Navigation", height: 290, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Menu, {items: 'edit:Rename|share:Share|link:Copy link|-|trash:Delete!'})
  ); }},
  "MiniBars": {group: "Data", height: 180, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.MiniBars, {values: '30,36,34,40,44,100,70,52', selected: 5, tone: 'sun', label: 'Churn by week, week 6 highest'})
  ); }},
  "OptionCards": {group: "Agent", height: 360, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.OptionCards, {tone: 'sky', choice: 'preview-options', label: 'Two ways forward', options: 'Mock the clock:Small change. Hides the cause.:3 files,Low risk|Rewrite the token cache:Bigger change. Fixes the cause.:6 files,Needs review'}),
    h(T.Button, {variant: 'primary', block: true, choice: 'preview-options', trailingIcon: 'arrow-right'}, 'Mock the clock')
  ); }},
  "Progress": {group: "Status", height: 96, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Progress, {value: 66, label: 'Two of three steps'}), h(T.Progress, {value: 40, tone: 'sky', label: 'Drafting'}),
    h(T.Card, {tone: 'mint'}, h('span', {className: 'callout'}, 'Drafting replies'), h(T.Progress, {value: 55}))
  ); }},
  "QuickTile": {group: "Android", height: 190, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h('span', {style: {display: 'contents', '--system-tint': '#cfe3d4', '--system-ink': '#143d24'}},
      h(T.QuickTile, {label: 'Record notes', state: 'Off', icon: 'mic'}), h(T.QuickTile, {label: 'Record notes', state: 'Recording, 12:04', icon: 'mic', on: true, tone: 'system'}),
      h(T.QuickTile, {label: 'Thumb', small: true}), h(T.QuickTile, {label: 'Thumb', small: true, on: true, tone: 'system'}))
  ); }},
  "Screen": {group: "Android", height: 560, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Screen, {tone: 'sky', live: '41/60', width: 264, height: 500},
      h(T.TopBar, {large: true, title: 'api-server', back: 'none', actions: 'search:Search'}),
      h('div', {style: {padding: '0 16px', display: 'flex', flexDirection: 'column', gap: 12, flex: 1}}, h(T.Card, {tone: 'hue'}, h('span', {className: 'title-3'}, 'Fix flaky login test'), h(T.Progress, {value: 68})), h(T.List, null, h(T.ListRow, {title: 'Rate limiter', chevron: true}), h(T.ListRow, {title: 'Upgrade deps', chevron: true}))),
      h('div', {style: {padding: '0 12px 32px'}}, h(T.Composer, {placeholder: 'Describe the task'}))),
    h(T.Screen, {tone: 'sky', back: 0.8, width: 264, height: 500},
      h(T.TopBar, {title: 'Fix flaky login test'}),
      h('div', {style: {padding: '0 20px', display: 'flex', flexDirection: 'column', gap: 12}}, h(T.Diff, {file: 'session.ts', lines: '-  const ttl = 30|+  const ttl = clock.now() + 30'})))
  ); }},
  "Scrubber": {group: "Media", height: 150, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Scrubber, {tone: 'clay', start: 14, end: 78, at: 40, frames: 11, startLabel: '0:04', endLabel: '0:23'})
  ); }},
  "Segmented": {group: "Inputs", height: 150, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Segmented, {options: 'Before|After', value: 'After'}), h(T.Segmented, {options: 'Idea|Script|Voice|Look|Share', value: 'Look', block: true, size: 'sm'})
  ); }},
  "Sheet": {group: "Containers", height: 240, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Sheet, {floating: true}, h('div', {style: {display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}, h('span', {className: 'title-3'}, 'B-roll'), h(T.Tag, null, '4.2 s')),
      h(T.Slider, {value: 62, label: 'Trim'}), h('div', {style: {display: 'flex', gap: 8}}, h(T.Chip, {size: 'sm', selected: true}, 'Snap'), h(T.Chip, {size: 'sm'}, 'Pinch to zoom')))
  ); }},
  "Skeleton": {group: "Status", height: 120, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Skeleton, {lines: '92,80,56'}), h(T.Card, {tone: 'lilac'}, h(T.Skeleton, {lines: '94,70'}))
  ); }},
  "Slider": {group: "Inputs", height: 130, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Slider, {value: 62, label: 'Explode'}), h(T.Slider, {value: 30, tone: 'clay', label: 'Trim'})
  ); }},
  "Sparkline": {group: "Data", height: 96, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Sparkline, {values: '4,7,6,12,10,16,14', tone: 'mint', label: 'Up'}), h(T.Sparkline, {values: '15,12,13,8,10,5,6', label: 'Down'})
  ); }},
  "Stat": {group: "Data", height: 150, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Stat, {value: '53', unit: '°F', label: 'Seattle, mostly sunny'}), h(T.Card, {tone: 'ink', style: {minWidth: 180}}, h(T.Stat, {value: '4.2', unit: '%', label: 'Churn, week 6'}))
  ); }},
  "Stepper": {group: "Inputs", height: 110, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Card, null, h(T.Eyebrow, null, 'Number of people'), h(T.Stepper, {value: 5, label: 'People'}))
  ); }},
  "SwipeRow": {group: "Containers", height: 250, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.SwipeRow, {avatar: 'JL', title: 'Refund request', subtitle: 'Draft ready', leading: 'check:Send', trailing: 'trash:Discard', open: 'leading'}),
    h(T.SwipeRow, {icon: 'code', title: 'Rate limiter', subtitle: 'Waiting on you', leading: 'check:Approve', trailing: 'close:Deny', open: 'trailing'}),
    h(T.SwipeRow, {icon: 'doc', title: 'Q4 plan, section 2', subtitle: 'Drag me', leading: 'check:Keep', trailing: 'trash:Discard'})
  ); }},
  "Switch": {group: "Inputs", height: 96, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Switch, {checked: true, label: 'Ask before deleting'}), h(T.Switch, {label: 'Always allow in this repo'})
  ); }},
  "TabBar": {group: "Navigation", height: 110, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.TabBar, {items: 'home:Today|inbox:Inbox|code:Code|chart:Data', active: 'Inbox'})
  ); }},
  "Tag": {group: "Status", height: 110, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Tag, {icon: 'check'}, 'Done'), h(T.Tag, null, 'Draft'), h(T.Tag, {tone: 'sky', dot: true}, 'Live'), h(T.Tag, {tone: 'sun'}, 'Needs you'),
    h(T.Tag, {tone: 'lilac'}, '4 sections'), h(T.Tag, {tone: 'critical'}, 'Failed'), h(T.Tag, {tone: 'ink'}, '3 changes')
  ); }},
  "Toast": {group: "Actions", height: 96, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h(T.Toast, {action: 'Undo'}, 'Sent to Dana'), h(T.Toast, null, 'Saved on this phone')
  ); }},
  "Toolbar": {group: "Navigation", height: 300, cls: "tb-stage tb-stage-col tb-stage-busy", render: function (T, h, F) { return h(F, null,
    h('div', {className: 'tb-busy', 'aria-hidden': true}, h('i', {style: {background: 'var(--sky-tint)'}}), h('i', {style: {background: 'var(--fill)'}}), h('i', {style: {background: 'var(--sun-tint)'}}), h('i', {style: {background: 'var(--rose-tint)'}})),
    h('div', {style: {display: 'flex', justifyContent: 'center'}}, h(T.Toolbar, {items: 'undo:Undo|scissors:Split|swap:Replace|trash:Delete|-', active: 'Split', primary: 'Export'})),
    h('div', {style: {display: 'flex', justifyContent: 'center', marginTop: 'auto'}}, h(T.Toolbar, {items: "edit:Edit|share:Share|more:More"}))
  ); }},
  "TopBar": {group: "Navigation", height: 430, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h('div', {className: 'tb-stage-busy', style: {overflow: 'visible', zIndex: 2, padding: 16, borderRadius: 24, height: 128, boxSizing: 'border-box', display: 'flex', alignItems: 'center'}},
      h('div', {className: 'tb-busy', 'aria-hidden': true}, h('i', {style: {background: 'var(--sky-tint)'}}), h('i', {style: {background: 'var(--fill)'}})),
      h('div', {style: {flex: 1, minWidth: 0}}, h(T.TopBar, {floating: true, title: 'Fix flaky login test', subtitle: 'api-server', actions: 'share:Share|more:More'}))),
    h(T.TopBar, {large: true, title: 'Inbox', back: 'none', actions: 'search:Search'}),
    h(T.TopBar, {title: 'Settings', back: 'close', backLabel: 'Close'})
  ); }},
  "Transition": {group: "Motion", height: 560, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    ['forward', 'back', 'up', 'fade', 'grow'].map(function (k) {
      function pane(t, tone) { return h('div', {style: {padding: 16, display: 'flex', flexDirection: 'column', gap: 10, height: '100%', boxSizing: 'border-box'}}, h('span', {className: 'title-3'}, t), h(T.Card, {tone: tone}, h(T.Skeleton, {lines: '90,60'})), h(T.Skeleton, {lines: '80,70,40'})); }
      return h('div', {key: k, style: {width: 180, display: 'flex', flexDirection: 'column', gap: 6}}, h(T.Transition, {kind: k, height: 220}, pane('Tasks', 'sky'), pane('Run', 'mint')), h('span', {className: 'caption', style: {color: 'var(--ink-2)'}}, k));
    })
  ); }},
  "Waveform": {group: "Media", height: 170, cls: "tb-stage tb-stage-col", render: function (T, h, F) { return h(F, null,
    h(T.Waveform, {fill: true, height: 48}), h('div', {style: {display: 'flex', gap: 16, alignItems: 'center', color: 'var(--rose-solid)'}}, h(T.Waveform, {fill: true, height: 40, live: true, sync: 'wave-demo'}), h(T.Button, {icon: 'stop', iconOnly: true, sync: 'wave-demo', 'aria-label': 'Stop'}))
  ); }},
  "Widget": {group: "Android", height: 400, cls: "tb-stage", render: function (T, h, F) { return h(F, null,
    h('span', {style: {display: 'contents', '--system-tint': '#f3d9c8', '--system-ink': '#5a2a10', '--system-wash': '#fbeee6', '--system-solid': '#a2491c'}},
      h(T.Widget, {size: '2x2', tone: 'system', value: '3', label: 'need you'}),
      h(T.Widget, {size: '4x2', tone: 'system', title: 'Fix flaky login test', text: 'Wants to push 3 commits', progress: 68, actions: 'Approve|Open'})),
    h(T.Widget, {size: '4x1', tone: 'mint', ask: 'Ask about your inbox'}), h(T.Widget, {size: '2x2', tone: 'sky', value: '41/60', label: 'tests passed'})
  ); }}
};
