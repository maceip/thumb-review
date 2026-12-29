import gen
from gen import *

P, E = "writing", "Writing"
gen.page(P)

def grip(): return icon("grip")

def rec_btn(ic="stop", name="Stop recording"):
    return f'<div style="display: flex; justify-content: center">{ibtn(ic, name, "primary", "xl", sync="dictate" if ic == "stop" else None)}</div>'

# ---- flow ----
add("writing-1-drafts.dc.html", P, 0, 0, "1 Drafts", screen("Drafts", E, "01",
    lab("Open") + row("Reply to Dana", tag("Mail"), on=True) +
    lab("Drafts") + row("Launch memo", tag("4 sections")) + row("Board update", tag("Notes")) + row("Offer letter", tag("Doc")) +
    lab("Sent") + row("Vendor follow-up", tag("Sent", "done"), muted=True),
    foot(btn("New draft", "primary", ic="mic"))),
    "SOURCE  Standard list. The destination tag (Mail, Doc, Notes) is mine, untested.\n"
    "SIZES  Rows 56 px. One primary button, 48 px.\n"
    "GESTURES  Tap to open. Swipe a draft left to archive.\n"
    "PARTS  Each draft carries where it is going, so the voice step can format for it.", shipped=False)

add("writing-2-dictate.dc.html", P, 0, 1, "2 Dictate", screen("Dictate", E, "02",
    chips(chp("Mail", selected=True, single=True), chp("Messages", single=True), chp("Docs", single=True), chp("Slack", single=True)) +
    row("Dana Whitfield", left=av("DW")) +
    f'<div style="flex-grow: 1; display: flex; flex-direction: column; justify-content: center; gap: 16px; color: var(--hue-solid)">{wave(h=72, color="inherit", live=True, sync="dictate")}'
    f'{tx("Talk. It writes.", "body", "var(--ink-2)", "text-align: center;")}</div>',
    foot(rec_btn(), f'<div style="display: flex; justify-content: center; gap: 8px">{chp("Whisper mode", sm=True)}{chp("English + Spanish", sm=True)}</div>')),
    "SOURCE  Wispr Flow: a voice keyboard that works inside any app and adapts tone to the app.\n"
    "SIZES  Record button 72 px, centred, bottom third. Waveform 72 px high.\n"
    "GESTURES  Tap to start and stop. Hold for push-to-talk. Pauses do not end the recording.\n"
    "PARTS  Destination chips first: the app decides the tone before you speak.")

add("writing-3-clean.dc.html", P, 0, 2, "3 Clean", screen("Clean", E, "03",
    lab("Heard") +
    tx(f'So {struck("um")} I think we should{struck(", like,")} ship {struck("on")} Friday {struck("you know")} and tell the vendors today.',
       "body", "var(--ink-2)") + DOWN +
    card(tx("I think we should ship Friday and tell the vendors today.", "title-2", extra="font-weight: 500;"), tone="hue") +
    lab("Say a change") + chips(chp("Shorter", suggest=True), chp("Warmer", suggest=True), chp("Add a greeting", suggest=True)),
    foot(rowx(btn("Use it", "primary"), btn("Redo", "ghost", ic="undo")))),
    "SOURCE  Wispr Flow removes filler words and returns polished text. Voice editing commands are listed for it too.\n"
    "SIZES  Result text 22 px. Change chips 36 px tall, 48 px to hit.\n"
    "GESTURES  Tap a chip or say the change. Tap struck words to put one back.\n"
    "PARTS  Show what was cut. People trust the clean text more when they can see the mess it came from.")

add("writing-4-outline.dc.html", P, 0, 3, "4 Outline", screen("Outline", E, "04",
    lab("Launch memo") +
    row("Summary", tag("Short"), left=grip()) +
    row("Risks", tag("Moving"), left=grip(), on=True, extra="transform: translate(10px, -2px) rotate(-1deg);") +
    row("Timeline", tag("Long"), left=grip()) +
    row("Asks", tag("Empty"), left=grip(), dashed=True) +
    lab("Tap a section to") + chips(chp("Rewrite"), chp("Split"), chp("Cut")),
    composer("Say what to change")),
    "UNTESTED  My idea: a long piece is edited as sections, never as a wall of text.\n"
    "SIZES  Section rows 56 px. Drag handle 48 px wide at the left edge.\n"
    "GESTURES  Hold 430 ms to lift (FableCut's value), drag to move, haptic tick on each slot.\n"
    "PARTS  Length tag on every section. The lifted row floats on a shadow. The dashed row is a section with nothing in it yet.", shipped=False)

add("writing-5-review.dc.html", P, 0, 4, "5 Review", screen("Review", E, "05",
    rowx(lab("AI changes"), squares(["ok", "wait", "wait", "no"]), extra="justify-content: space-between;") +
    card(rowx(tx("Risks", "title"), seg(["Before", "After"], 1), extra="justify-content: space-between;"),
         tx("Two vendors are late. One is critical.", "body"),
         rowx(btn("Keep", "primary", "sm"), btn("Revise", "ghost", "sm"), btn("Reject", "ghost", "sm"))) +
    row("Timeline", tag("1 change", "hue")) + row("Summary", tag("Kept", "done")) + row("Asks", tag("Rejected"), muted=True),
    foot(btn("Keep the rest", "solid"))),
    "SOURCE  Scarlet, a desktop video editor: a dot per change, Before and After, then Keep, Revise or Reject. Porting it to text on a phone is untested.\n"
    "SIZES  Three buttons 36 px drawn, 48 px to hit. The Before and After switch sits in the card header so it never moves the buttons.\n"
    "GESTURES  Tap the switch to flip. Revise opens the composer aimed at this one change.\n"
    "PARTS  Dots at top right: black kept, coloured waiting, hollow rejected.", shipped=False)

add("writing-6-send.dc.html", P, 0, 5, "6 Send", screen("Send", E, "06",
    row("Mail to Dana", tag("Ready"), on=True, left=av("DW"), pick=True) + row("Slack, #launch", pick=True) + row("Copy the text", pick=True) +
    row("Export as a doc", ARR, dashed=True) +
    lab("Preview") + card(sk(94, 82, 60, 76), tone="soft"),
    foot(btn("Send", "primary", ic="arrow-up"))),
    "SOURCE  Standard share step. Untested as drawn.\n"
    "SIZES  Destination rows 56 px. Preview shows four lines.\n"
    "GESTURES  Tap a destination to select. Sending needs the button, never a swipe.\n"
    "PARTS  One selected destination at a time.", shipped=False)

# ---- states ----
add("writing-s1-empty.dc.html", P, 1, 0, "Empty", state_screen("EMPTY", "Writing state", "Nothing drafted.",
    "Tap the button and talk.",
    row("A reply to your last email", ARR, dashed=True) + row("Notes from today", ARR, dashed=True),
    foot(rec_btn("mic", "Start dictating"))),
    "STATE  Empty. The record button is the whole screen's point.\nSIZES  Button 72 px.\nUntested.", shipped=False)

add("writing-s2-working.dc.html", P, 1, 1, "Working", state_screen("WORKING", "Writing state", "Cleaning up.",
    "Filler out. Format in.",
    prog(70) + card(sk(92, 80, 64, 40), tone="soft") + chip("Formatting for Mail", "Reply to Dana"),
    foot(btn("Cancel", "ghost"))),
    "STATE  Working. Text fills in as it is cleaned.\nSIZES  Progress 6 px.\nUntested.", shipped=False)

add("writing-s3-blocked.dc.html", P, 1, 2, "Blocked", state_screen("BLOCKED", "Writing state", "Can't hear you.",
    "The microphone is off for this app.",
    row("Open settings", ARR) + row("Type instead", ARR, dashed=True),
    foot(btn("Try again", "solid"))),
    "STATE  Blocked. Name the cause and give the fix and a way around it.\nSIZES  Rows 56 px.\nUntested.", shipped=False)

add("writing-s4-failed.dc.html", P, 1, 3, "Failed", state_screen("FAILED", "Writing state", "Offline.",
    "Your recording is saved on this phone. It cleans up when you are back.",
    card(lab("Saved"), wave(color="inherit", h=40), tone="ink") + row("Keep the raw text", ARR),
    foot(btn("Retry", "solid"))),
    "STATE  Failed. Say first that nothing was lost.\nSIZES  Rows 56 px.\nUntested.", shipped=False)
