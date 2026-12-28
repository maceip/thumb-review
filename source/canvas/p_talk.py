import gen
from gen import *

P, E = "talk", "Conversations"
gen.page(P)

def check(done=False): return X("Check", checked=YES if done else None, aria_label="Done")

def jot(title, text, pending=()):
    """Your words in bold; what the transcript adds sits quietly underneath."""
    more = sk(*pending) if pending else ""
    return col(tx(title, "title-2"), tx(text, "body", "var(--ink-2)") if text else "", more, gap=4)

def field(name, old, new):
    was = f'{struck(old)} {icon("arrow-right", 14)} ' if old else ""
    return row(f'<span style="display: inline-flex; align-items: center; gap: 6px; flex-wrap: wrap">{was}'
               f'<span style="background: var(--hue-wash); color: var(--hue-ink); padding: 1px 8px; border-radius: 6px">{new}</span></span>', over=name)

def live(sync, material=None, control="stop", time=724):
    return X("LiveActivity", title="Recording", detail="Acme renewal", tone="hue", material=material, size="lg", wave=YES, time=time, sync=sync, control=control)

def heard(who, text): return f'<div style="display: flex; gap: 10px; align-items: flex-start">{av(who)}{tx(text, "callout", "var(--ink-2)", "padding-top: 4px;")}</div>'

def people(*names): return f'<span class="tb-avatar-stack">{"".join(av(x) for x in names)}</span>'

LOCK = (f'<div class="g-screen tb-hue-rose" data-theme="dark" style="padding: 72px 20px 28px; gap: 12px">'
        f'<span class="tb-eyebrow">Tuesday</span>'
        f'<h1 class="display" style="margin: 0; font-size: 88px; line-height: 84px; font-weight: 500">9:41</h1>'
        f'{tx("Acme renewal at ten.", "body", "var(--ink-2)")}'
        f'<div style="margin-top: auto; display: flex; flex-direction: column; gap: 12px">'
        f'{live("lock", "glass")}'
        f'<!--R:ghost--><div class="tb-row"><span class="tb-row-main"><span class="tb-row-title">New note</span></span>'
        f'<span class="tb-row-trail">{icon("plus", 20)}</span></div><!--/R-->'
        f'{rowx(tag("Watch"), tag("Widget"), tag("Action button"), extra="justify-content: center;")}</div></div>')

# ---- flow ----
add("talk-1-lock.dc.html", P, 0, 0, "1 Lock screen", group_rows(LOCK),
    "SOURCE  Granola: start and stop notes from the Lock Screen, a Live Activity while recording, widgets, and an Apple Watch app.\n"
    "SIZES  Stop control 48 px. The waveform runs edge to edge on its own line.\n"
    "GESTURES  Tap the square to stop: it becomes play, the wave holds still and the clock waits. Tap play to carry on. No unlock needed.\n"
    "PARTS  This is the system's surface, not the app's: one glass card and one control.")

add("talk-2-record.dc.html", P, 0, 1, "2 Record", screen("Acme renewal", E, "02",
    live("rec", control=None) +
    lab("Hearing now") + heard("DW", "If we start in February, does the pilot price carry over?") + heard("RM", "Finance will ask. Send me the terms and I can take it to them.") +
    lab("Your notes") + tx("Pricing pushback", "title-2") + tx("Wants pilot in Feb", "title-2") +
    f'<div aria-hidden="true" style="width: 2px; height: 26px; border-radius: 1px; background: var(--hue-solid)"></div>' +
    f'<div style="flex-grow: 1"></div>' +
    rowx(people("DW", "RM", "+1"), tag("In person"), tag("Everyone agreed", "done")),
    foot(btn("Stop", "primary", ic="stop", sync="rec"))),
    "SOURCE  Granola: you jot what matters and it fills in the rest from the transcript. Phones cannot capture other apps' audio, so this is for in-person talk and calls placed from the app.\n"
    "SIZES  Your notes are 22 px bold. Nothing else competes with them.\n"
    "GESTURES  Type a few words. Do not make people format during a meeting.\n"
    "PARTS  The consent tag stays visible the whole time.")

add("talk-3-notes.dc.html", P, 0, 2, "3 Notes", screen("Acme renewal", E, "03",
    jot("Pricing pushback", "12% is above their cap. Dana can sign up to 8% without finance.") + jot("Wants pilot in Feb", "Two teams, six weeks. Success is 30% fewer escalations.") +
    lab("Actions") + row("Send pilot terms", left=check()) + row("Loop in legal", left=check()) +
    row("What did they say about price?", ARR, dashed=True),
    composer("Ask about this meeting")),
    "SOURCE  Granola: your jots are expanded from the transcript, and you can chat with the notes afterwards.\n"
    "SIZES  Your words stay bold. The filled-in text sits in a quiet block under each, so you can tell them apart.\n"
    "GESTURES  Tap a block to see the transcript behind it. Tick an action to hand it on.\n"
    "PARTS  Composer for questions about the meeting.")

add("talk-4-actions.dc.html", P, 0, 3, "4 Actions", screen("Actions", E, "04",
    lab("Hand to an agent") + row("Send pilot terms", tag("Agent"), left=check(True), on=True) +
    row("Update the deal record", tag("Agent"), left=check(True), on=True) +
    lab("Keep for me") + row("Loop in legal", tag("You"), left=check()) + row("Book the follow-up", tag("You"), left=check()) +
    lab("The agent may") + row("Draft, not send", tog(True, "Draft, not send")),
    foot(btn("Start two tasks", "primary", arrow=True))),
    "UNTESTED  My idea: actions from a meeting are split between you and an agent before anything runs.\n"
    "SIZES  Rows 56 px with a 24 px tick circle.\n"
    "GESTURES  Tap to move an action between the two groups.\n"
    "PARTS  The limit switch sits on this screen, so the default is drafts only.", shipped=False)

add("talk-5-update.dc.html", P, 0, 4, "5 Update", screen("Update the deal", E, "05",
    rowx(tx("Acme renewal", "title"), tag("3 changes", "hue"), extra="justify-content: space-between;") +
    field("Stage", "Proposal", "Negotiation") + field("Close date", "Jan 15", "Feb 1") + field("Next step", "", "Send pilot terms") +
    lab("From") + row("Today's meeting notes", ARR),
    foot(rowx(btn("Confirm", "primary"), btn("Edit", "ghost"), btn("Dictate", "ghost", ic="mic")))),
    "SOURCE  Microsoft's Sales agent in Outlook mobile: update opportunity fields by voice, then review, confirm and save.\n"
    "SIZES  One row per field. New value on the page tint, old value struck through.\n"
    "GESTURES  Tap a field to edit it. Hold to dictate a correction.\n"
    "PARTS  Nothing is written to the record until Confirm.")

add("talk-6-follow.dc.html", P, 0, 5, "6 Follow up", screen("Follow up", E, "06",
    rowx(people("DW", "RM"), tag("2 people")) +
    card(rowx(lab("Draft 1 of 3"), tag("Your tone"), extra="justify-content: space-between;"), tx("Hi Dana, thanks for this morning.", "body") + tx("Here are the pilot terms: two teams, six weeks from February 1, at the 8% rate. If escalations drop 30%, we roll the price into the renewal.", "body") + tx("Can Ravi confirm finance is fine with it by Friday?", "body"), tone="hue") +
    chips(chp("Shorter", suggest=True), chp("Add the pilot terms", suggest=True)) +
    lab("Attached") + row("Meeting summary", tag("1 page"), left=icon("doc", 20, "var(--ink)")),
    foot(rowx(btn("Send", "primary", ic="arrow-up"), btn("Later", "ghost")))),
    "SOURCE  Granola: send summaries to attendees. Three draft variants come from Superhuman's auto drafts.\n"
    "SIZES  Draft card full width. Recipient circles 28 px.\n"
    "GESTURES  Swipe the draft sideways for the next variant.\n"
    "PARTS  Sending is a button. Never a swipe.")

# ---- states ----
add("talk-s1-empty.dc.html", P, 1, 0, "Empty", state_screen("EMPTY", "Talk state", "No notes yet.",
    "Start from the Lock Screen. Or here.",
    lab("Next up") + row("Acme renewal", tag("In person", "done"), sub="10:00") + row("Design review", tag("Video call"), sub="14:00", muted=True),
    foot(btn("Start notes", "primary", ic="mic"))),
    "SOURCE  Granola says phones cannot record virtual meetings from other apps, so those are greyed here.\nSTATE  Empty. Show the next meeting it can help with.\nSIZES  Rows 56 px.")

add("talk-s2-working.dc.html", P, 1, 1, "Working", state_screen("WORKING", "Talk state", "Writing it up.",
    "Your two notes, filled in.",
    prog(60) + jot("Pricing pushback", "12% is above their cap. Dana can sign up to 8% without finance.") + jot("Wants pilot in Feb", "Two teams, six", (86, 54)), ""),
    "STATE  Working. Notes fill in under your own words as they are written.\nSIZES  Progress 6 px.\nUntested as drawn.", shipped=False)

add("talk-s3-blocked.dc.html", P, 1, 2, "Blocked", state_screen("BLOCKED", "Talk state", "Tell the room.",
    "Recording needs a yes from everyone here.",
    rowx(people("DW", "RM", "+1")) + row("Remind me every time", tog(True, "Remind me every time")),
    foot(rowx(btn("They agreed", "primary"), btn("Notes only", "ghost", grow=True)))),
    "STATE  Blocked on consent. The app stops and asks before it records.\nSIZES  Two buttons 48 px, the same width.\nPARTS  'Notes only' keeps your typing and drops the audio.\nUntested.", shipped=False)

add("talk-s4-failed.dc.html", P, 1, 3, "Failed", state_screen("FAILED", "Talk state", "Too quiet.",
    "Half the meeting was not clear enough. The audio is saved.",
    card(lab("Heard clearly"), wave(color="inherit", h=40), prog(50), tone="ink") + row("Write up what it heard", ARR) + row("Type the rest yourself", ARR, dashed=True),
    foot(btn("Try again", "solid"))),
    "STATE  Failed in part. Say how much is usable before offering a fix.\nSIZES  Rows 56 px.\nUntested.", shipped=False)
