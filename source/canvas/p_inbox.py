import gen
from gen import *

P, E = "inbox", "Inbox"
gen.page(P)

def pager(n, i):
    return rowx(*[f'<span aria-hidden="true" style="width: 6px; height: 6px; border-radius: 50%; background: currentColor; opacity: {1 if k == i else .35}"></span>'
                  for k in range(n)], gap=6)

def draft(i=0, lines=(94, 82, 58)):
    return card(rowx(lab(f"Draft {i + 1} of 3"), pager(3, i), extra="justify-content: space-between;"), sk(*lines), tone="hue")

def mail(who, subject, lines=(92, 84, 60)):
    return card(rowx(av(who), tx(subject, "title")), sk(*lines), tone="soft")

def pile(pct, color="var(--ink)"):
    return f'<div aria-hidden="true" style="height: 8px; width: {pct}%; border-radius: var(--radius-full); background: {color}"></div>'

# ---- flow ----
add("inbox-1-queues.dc.html", P, 0, 0, "1 Queues", screen("Queues", E, "01",
    card(lab("Working now"), tx("Drafting replies", "title"), prog(55), tone="hue") +
    row("Support", loadbar(80)) + row("Invoices", loadbar(35)) + row("Hiring", loadbar(15)) + row("Everything else", loadbar(60)) +
    lab("Rules running") + rowx(tag("File invoices", "done"), tag("Auto-archive", "done")),
    foot(btn("Open what needs you", "primary", arrow=True))),
    "SOURCE  Superhuman: split inboxes. Bar length in place of a count is mine, untested.\n"
    "SIZES  Queue rows 56 px. Load bar 64 x 6 px, right-aligned.\n"
    "GESTURES  Tap a queue to open it. Pull down to refresh.\n"
    "PARTS  The tinted card is the agent at work. It is always first.")

add("inbox-2-triage.dc.html", P, 0, 1, "2 Triage", screen("Triage", E, "02",
    lab("Needs you") +
    row("Refund request", tag("Draft ready", "hue"), left=av("JL")) +
    row("Contract question", tag("Draft ready", "hue"), left=av("MK")) +
    row("Intro from Priya", tag("Read"), left=av("PS")) +
    f'<div style="flex-grow: 1"></div>' +
    card(lab("Filed for you"), pile(100), lab("No reply needed"), pile(70, "var(--ink-3)"), tone="soft"),
    foot(btn("Start with the first", "primary", arrow=True))),
    "SOURCE  Superhuman: Auto Archive and Auto Labels. Superhuman says its labels single out the 4% of email that needs a reply.\n"
    "SIZES  Rows 56 px with a 28 px sender circle.\n"
    "GESTURES  Tap to open. Swipe right to send the ready draft unread: off by default.\n"
    "PARTS  The short list is the screen. The filed pile is a bar, not a list.")

add("inbox-3-draft.dc.html", P, 0, 2, "3 Draft", screen("Draft", E, "03",
    mail("JL", "Refund request") + draft(0) +
    chips(chp("Shorter", suggest=True), chp("Firmer", suggest=True), chp("Offer a credit", suggest=True)) +
    lab("It checked") + row("Order history", tag("Used", "done")) + row("Refund policy", tag("Used", "done")),
    foot(rowx(btn("Send", "primary", ic="arrow-up"), btn("Edit", "ghost"), btn("Later", "ghost")))),
    "SOURCE  Superhuman Auto Drafts: a draft in your tone plus two alternatives. Its test figures put same-day sends at 40%.\n"
    "SIZES  Draft card full width. Pager dots 6 px with a 48 px hit strip.\n"
    "GESTURES  Swipe the draft sideways to flip between the three. Tap a chip to restyle.\n"
    "PARTS  'It checked' lists what the draft was built from. Untested.")

add("inbox-4-swipe.dc.html", P, 0, 3, "4 Swipe", screen("Swipe", E, "04",
    f'<div style="position: relative; height: 300px; flex-shrink: 0">'
    f'<div class="body-strong" style="position: absolute; inset: 0; border-radius: var(--radius-lg); background: var(--hue-tint); color: var(--hue-ink); display: flex; align-items: center; gap: 8px; padding-left: 20px">{icon("arrow-up", 20, "inherit")}Send</div>'
    f'<div class="tb-card" style="position: absolute; inset: 0; transform: translateX(112px) rotate(1.5deg); box-shadow: var(--shadow-float), inset 0 0 0 1px var(--line)">'
    f'{rowx(av("JL"), tx("Refund request", "title"))}{sk(92, 84, 60)}{draft(1, (90, 70))}</div></div>' +
    row("Right", tag("Send", "hue")) + row("Left", tag("Later")) + row("Up", tag("Hand to a person")),
    foot(f'<div style="display: flex; justify-content: center">{X("Toast", "Sent to JL", action="Undo")}</div>')),
    "SOURCE  Superhuman: customizable swipes and a triage bar.\n"
    "SIZES  Card commits past 35% of the width (my number, untested). Below that it springs back.\n"
    "GESTURES  Right sends, left defers, up hands off. Haptic tick at the commit point. Undo stays for 5 s.\n"
    "PARTS  The colour behind the card names the action before you let go. A Toast carries the undo.")

add("inbox-5-rules.dc.html", P, 0, 4, "5 Rules", screen("Rules", E, "05",
    card(tx("You sent three refunds the same way.", "title"),
         rowx(tag("Refund under $50"), icon("arrow-right", 16, "inherit"), tag("Send draft")),
         rowx(btn("Make it a rule", "primary", "sm"), btn("Not now", "ghost", "sm")), tone="hue") +
    lab("Running") +
    row("File invoices", tog(True, "File invoices")) + row("Archive newsletters", tog(True, "Archive newsletters")) +
    row("Book interviews", tog(False, "Book interviews")) +
    lab("Every rule") + chips(tag("Has a limit", "done"), tag("Can be undone", "done"), tag("Shows its work", "done")),
    ""),
    "UNTESTED  My idea: repeated swipes become an offered rule.\n"
    "SIZES  Offer card first. Rule rows 56 px with a 52 x 32 px switch.\n"
    "GESTURES  Tap a rule to see the last ten things it did.\n"
    "PARTS  A rule is offered after three identical actions, never created silently.", shipped=False)

add("inbox-6-digest.dc.html", P, 0, 5, "6 Digest", screen("Digest", E, "06",
    lab("Done for you today") +
    row("Sent 3 refunds", btn("Undo", "ghost", "sm")) + row("Filed 12 invoices", btn("Undo", "ghost", "sm")) +
    row("Archived newsletters", btn("Undo", "ghost", "sm")) +
    lab("Left for you") + row("Contract question", tag("Draft ready", "hue"), left=av("MK")) +
    lab("Skipped") + row("Refund over the limit", tag("Asked you"), muted=True),
    foot(btn("Looks right", "solid"))),
    "UNTESTED  My idea: a daily receipt of every automatic action.\n"
    "SIZES  Rows 56 px. Undo 36 px drawn, 48 px to hit.\n"
    "GESTURES  Tap a row for the items behind it. Undo works for a day.\n"
    "PARTS  Three groups: done, left for you, skipped and why.", shipped=False)

# ---- states ----
add("inbox-s1-empty.dc.html", P, 1, 0, "Empty", state_screen("EMPTY", "Inbox state", "Nothing needs you.",
    "Everything else was filed.",
    card(lab("Filed for you"), pile(100), tone="soft") + row("See what was done", ARR), ""),
    "STATE  Empty is the goal here. Say so and stop.\nSIZES  One row to the digest.\nUntested.", shipped=False)

add("inbox-s2-working.dc.html", P, 1, 1, "Working", state_screen("WORKING", "Inbox state", "Drafting replies.",
    "Four left. The first is ready.",
    prog(40) + row("Refund request", tag("Ready", "hue"), left=av("JL")) + row("Contract question", tag("Writing"), left=av("MK")) +
    row("Intro from Priya", tag("Queued"), left=av("PS"), muted=True),
    foot(btn("Open the first", "primary", arrow=True))),
    "STATE  Working. Let people start on what is ready.\nSIZES  Rows 56 px.\nUntested.", shipped=False)

add("inbox-s3-blocked.dc.html", P, 1, 2, "Blocked", state_screen("BLOCKED", "Inbox state", "Over your limit.",
    "This refund is $180. Your rule stops at $50.",
    X("ApprovalCard", tone="hue", title="Refund $180", agent="Inbox agent, Support", facts="To:J. Lee, order 4417|Your rule:Stops at $50", risk="medium", **{"risk-label": "Over your limit"}, approve="Approve once") +
    row("Raise the limit to $200", tog(False, "Raise the limit"))),
    "STATE  Blocked. State the rule that stopped it and the number that broke it.\nSIZES  Two buttons 48 px, the same width.\nGESTURES  Tap only. No swipe on money.\nPARTS  ApprovalCard, risk medium.\nUntested.", shipped=False)

add("inbox-s4-failed.dc.html", P, 1, 3, "Failed", state_screen("FAILED", "Inbox state", "Not sent.",
    "No connection. The draft is saved.",
    draft(0) + row("Send when back online", tog(True, "Send when back online")),
    foot(btn("Retry", "solid"))),
    "STATE  Failed. Say what happened to the message, then the fix.\nSIZES  Rows 56 px.\nUntested.", shipped=False)
