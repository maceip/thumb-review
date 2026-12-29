import gen
from gen import *

P, E = "video", "Video"
gen.page(P)
STAGES = ["Idea", "Script", "Voice", "Look", "Share"]

def stage(i): return seg(STAGES, i, block=True)

def n(i): return f'<span class="mono g-dim">0{i}</span>'

def beat(i, name, lines=(88, 60), right=""):
    return card(rowx(rowx(n(i), tx(name, "title")), right, extra="justify-content: space-between;"), sk(*lines), gap=10)

def frames(k, on=False, w=34):
    bg = "var(--hue-tint)" if on else "var(--wash-strong)"
    return "".join(f'<span style="width: {w}px; height: 52px; flex-shrink: 0; border-radius: 6px; background: {bg}"></span>' for _ in range(k))

def clipper():
    return (f'<div style="position: relative; height: 64px; overflow: hidden; border-radius: var(--radius-xs)">'
            f'<div style="position: absolute; left: -18px; top: 6px; display: flex; gap: 2px">{frames(2)}'
            f'<span style="display: flex; gap: 2px; padding: 0 2px; border-radius: 10px; box-shadow: 0 0 0 3px var(--ink); border-left: 8px solid var(--ink); border-right: 8px solid var(--ink)">{frames(5, True)}</span>'
            f'{frames(3)}</div>'
            f'<div aria-hidden="true" style="position: absolute; left: 0; top: 0; bottom: 0; width: 46px; background: var(--hue-solid); opacity: .22"></div>'
            f'<div aria-hidden="true" style="position: absolute; right: 0; top: 0; bottom: 0; width: 46px; background: var(--hue-solid); opacity: .22"></div>'
            f'<div aria-hidden="true" style="position: absolute; left: 50%; top: 0; bottom: 0; width: 2px; background: var(--ink)"></div></div>')

def actions(): return rowx(btn("Trim", "ghost", "sm", ic="scissors"), btn("Replace", "ghost", "sm", ic="swap"), btn("Delete", "ghost", "sm", ic="trash"), extra="justify-content: center;")

def toolbar(active=None):
    return f'<div style="display: flex; justify-content: center">{X("Toolbar", items="scissors:Trim|swap:Replace|trash:Delete", active=active)}</div>'

def layers(sel):
    t = lambda i, s: tag(s)
    return (row("Anchor", t(0, "Lip-synced"), on=sel == 0) + row("B-roll", t(1, "2 clips"), on=sel == 1) +
            row("Overlays", t(2, "Lower third"), on=sel == 2) + row("Captions", t(3, "On"), on=sel == 3))

# ---- flow ----
add("video-1-idea.dc.html", P, 0, 0, "1 Idea", screen("Idea", E, "01",
    stage(0) + card(tx("Rates held for a third month.", "title-2", extra="font-weight: 500;"), tone="hue") + DOWN +
    row("Hook", tag("8 s"), left=n(1)) + row("Context", tag("14 s"), left=n(2)) +
    row("Insight", tag("12 s"), left=n(3)) + row("Takeaway", tag("6 s"), left=n(4)),
    composer("Type or say the idea")),
    "SOURCE  Your plan: one idea becomes four beats (Hook, Context, Insight, Takeaway). The clip is a list of beats, never a free timeline.\n"
    "SIZES  Beat rows 56 px. Stage switch 32 px, always in the same place.\n"
    "GESTURES  Tap a beat to open it in Script. Hold the composer to dictate.\n"
    "PARTS  Composer at the bottom. The stage switch is the only navigation.")

add("video-2-script.dc.html", P, 0, 1, "2 Script", screen("Script", E, "02",
    stage(1) + beat(1, "Hook") +
    card(rowx(rowx(n(2), tx("Context", "title")), seg(["Before", "After"], 1), extra="justify-content: space-between;"),
         tx("Rates held for a third month. Borrowers get no relief yet.", "body"),
         rowx(btn("Keep", "primary", "sm"), btn("Revise", "ghost", "sm"), btn("Reject", "ghost", "sm")), tone="hue") +
    beat(3, "Insight", right=tag("Edited")) + beat(4, "Takeaway", (70, 44)),
    composer("Ask for a rewrite")),
    "SOURCE  Scarlet, on desktop: Before and After, then Keep, Revise or Reject. Your plan puts the pending change on its beat card. Untested on a phone.\n"
    "SIZES  Decision buttons 36 px drawn, 48 px to hit. The switch sits in the card header so the text below never jumps.\n"
    "GESTURES  Tap the switch to flip. Revise aims the composer at this one change.\n"
    "PARTS  The beat with a pending change takes the page tint. One AI change is one undo step. A stale or bad batch changes nothing.", shipped=False)

add("video-3-voice.dc.html", P, 0, 2, "3 Voice", screen("Voice", E, "03",
    stage(2) +
    row("Hook", tag("8 s", "done"), left=n(1)) +
    card(rowx(rowx(n(2), tx("Context", "title")), tag("Recording", "live"), extra="justify-content: space-between;"),
         wave(color="inherit", h=44, live=True, sync="beat"), tone="hue") +
    row("Insight", tag("Not yet"), left=n(3), dashed=True) + row("Takeaway", tag("Not yet"), left=n(4), dashed=True) +
    lab("Voice") + seg(["Mine", "Generated"], 0),
    foot(rowx(btn("Stop", "primary", ic="stop", sync="beat"), btn("Redo beat", "ghost", ic="undo")))),
    "SOURCE  Your plan: the voice sets each beat's length, so re-voicing one beat moves nothing in the others.\n"
    "SIZES  Beat rows 56 px. The live beat grows to show its waveform.\n"
    "GESTURES  Tap a beat to record it. Tap again to stop.\n"
    "PARTS  One beat is live at a time. Dashed rows have no voice yet.")

add("video-4-look.dc.html", P, 0, 3, "4 Look", screen("Look", E, "04",
    stage(3) + pv(190, "Beat 02") + strip([2, 3, 4, 2], 1) + layers(1),
    foot(toolbar())),
    "SOURCE  FableCut's phone layout: a tool bar that follows the selection and one sheet at a time. Roles in place of tracks come from WeftCut.\n"
    "SIZES  Preview full width. Rundown strip 8 px drawn, 48 px to hit. Four role rows, 224 px together: that height is the sheet's height.\n"
    "GESTURES  Tap a rundown segment to pick a beat, drag it to scrub. Tap a role row to open its sheet.\n"
    "PARTS  No track headers, so clips get the whole width. The bar shows Add actions when nothing is selected.")

add("video-5-clipper.dc.html", P, 0, 4, "5 Clipper", screen("Clipper", E, "05",
    stage(3) + pv(190, "Beat 02") + strip([2, 3, 4, 2], 1) +
    f'<div class="tb-sheet tb-sheet-float" style="height: 224px; padding-bottom: 16px">'
    f'<div class="tb-sheet-grab" aria-hidden="true"></div>'
    f'{rowx(tx("B-roll", "title"), tag("4.2 s"), extra="justify-content: space-between;")}{X("Scrubber", tone="hue", start="18", end="76", at="50", frames="11", start_label="0:04", end_label="0:08")}'
    f'{rowx(chp("Snap", selected=True, sm=True), chp("Pinch to zoom", sm=True))}</div>',
    foot(toolbar("Trim"))),
    "SOURCE  FableCut's touch layer, read from its code: 9 px tap slop, 430 ms hold, 320 ms double tap, 46 px edge zones.\n"
    "SIZES  The sheet is exactly as tall as the role list it covers, so the preview never moves. Grips 8 px drawn, 48 px to touch.\n"
    "GESTURES  Drag to scrub: the strip moves, the playhead stays. Drag a grip to trim, with a haptic tick on each snap. Near an edge the strip keeps running.\n"
    "PARTS  Scrubber: the kept part has an ink frame with a grip at each end; what is cut is dimmed. Toolbar: glass, floating, follows the selection.")

add("video-6-share.dc.html", P, 0, 5, "6 Share", screen("Share", E, "06",
    stage(4) + pv(170, "40 s") +
    card(rowx(tx("Exporting", "title"), tag("Keeps going if you leave", "done"), extra="justify-content: space-between;"), prog(62), tone="soft") +
    row("Save to this phone", on=True, pick=True) + row("Post as a short", pick=True) + row("Send a link", ARR, dashed=True),
    foot(btn("Share", "primary", ic="share"))),
    "SOURCE  Your plan: export runs as a foreground job that survives leaving the screen, from the same compiled description the preview plays.\n"
    "SIZES  Progress 6 px. Destination rows 56 px.\n"
    "GESTURES  Tap a destination. Leaving the screen does not cancel.\n"
    "PARTS  Export progress also belongs in a live update on the lock screen.")

# ---- states ----
add("video-s1-empty.dc.html", P, 1, 0, "Empty", state_screen("EMPTY", "Video state", "No clip yet.",
    "One sentence is enough.",
    row("Rates held for a third month", ARR, dashed=True) + row("Our launch moved to March", ARR, dashed=True),
    composer("Type or say the idea")),
    "STATE  Empty. The composer is the only control that matters.\nSIZES  Starter rows 56 px.\nUntested.", shipped=False)

add("video-s2-working.dc.html", P, 1, 1, "Working", state_screen("WORKING", "Video state", "Building the clip.",
    "Beat by beat. Two are done.",
    row("Hook", tag("Done", "done"), left=n(1)) + row("Context", tag("Done", "done"), left=n(2)) +
    card(rowx(rowx(n(3), tx("Insight", "title")), tag("Lip-sync", "live"), extra="justify-content: space-between;"), prog(45), tone="hue") +
    row("Takeaway", tag("Queued"), left=n(4), muted=True),
    foot(btn("Stop", "ghost", ic="stop"))),
    "SOURCE  Your plan: generation jobs land per beat through the one writer.\nSTATE  Working. Progress is per beat, so a finished beat can be opened early.\nSIZES  Rows 56 px.")

add("video-s3-blocked.dc.html", P, 1, 2, "Blocked", state_screen("BLOCKED", "Video state", "Wide or close?",
    "The agent has two shots for beat three.",
    rowx(tile("Wide", True, 150), tile("Close", False, 150)) + rowx(tag("Needs your answer", "hue")),
    foot(rowx(btn("Wide", "primary"), btn("Close", "ghost", grow=True), btn("You pick", "ghost")))),
    "SOURCE  Scarlet, on desktop: the agent's question sits on the card and 'Needs your answer' stands where the decisions were. Untested on a phone.\n"
    "STATE  Blocked. Show the two things, not a paragraph about them.\nSIZES  Choice tiles 150 px.", shipped=False)

add("video-s4-failed.dc.html", P, 1, 3, "Failed", state_screen("FAILED", "Video state", "Beat three failed.",
    "Lip-sync did not finish. The other beats are fine.",
    row("Hook", tag("Done", "done"), left=n(1)) + row("Context", tag("Done", "done"), left=n(2)) +
    row("Insight", tag("Failed", "critical"), left=n(3)) + row("Takeaway", tag("Done", "done"), left=n(4)),
    foot(rowx(btn("Retry beat 3", "solid"), btn("Re-voice it", "ghost", grow=True)))),
    "STATE  Failed. Retry one beat, never the whole clip.\nSIZES  Rows 56 px.\nUntested.", shipped=False)
