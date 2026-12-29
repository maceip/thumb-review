import gen
from gen import *

P, E = "data", "Data"
gen.page(P)

def ref(i):
    return (f'<span class="caption" style="width: 20px; height: 20px; flex-shrink: 0; border-radius: 50%; display: inline-grid; place-items: center; '
            f'background: var(--fill); color: var(--on-fill)">{i}</span>')

def line(w, i=None):
    bar = f'<div style="height: 10px; flex: 0 1 {w}%; border-radius: var(--radius-full); background: var(--wash-strong)"></div>'
    return rowx(bar, ref(i) if i else "", gap=10)

def hbar(name, pct, on=False):
    fill = "var(--hue-solid)" if on else "var(--wash-strong)"
    return (f'<div class="footnote" style="display: flex; align-items: center; gap: 10px; min-height: 48px"><span style="width: 56px; flex-shrink: 0; '
            f'font-weight: {600 if on else 400}">{name}</span><span aria-hidden="true" style="height: 16px; width: {pct}%; border-radius: var(--radius-full); background: {fill}"></span></div>')

def mic(): return f'<div style="display: flex; justify-content: center">{ibtn("mic", "Ask by voice", "primary", "xl", sync="data-ask")}</div>'

def chart(title, i, hs, sel, h):
    return card(rowx(tx(title, "title"), ref(i), extra="justify-content: space-between;"), bars(hs, sel, h))

WEEKS = [30, 36, 34, 40, 44, 100, 70, 52]

# ---- flow ----
add("data-1-questions.dc.html", P, 0, 0, "1 Questions", screen("Questions", E, "01",
    card(lab("Working now"), tx("Why did churn jump?", "title"), prog(70), tone="hue") +
    lab("Saved") + row("Revenue by week", spark("0,16 10,13 20,14 30,8 42,10 52,4 64,6")) +
    row("Top accounts", spark("0,5 10,8 20,7 30,12 42,10 52,15 64,14")) +
    row("Support load", spark("0,10 10,12 20,6 30,9 42,5 52,8 64,3")) +
    lab("Sources") + rowx(tag("Sales", "done"), tag("Billing", "done"), tag("Finance, no access")),
    foot(btn("Ask", "primary", ic="mic"))),
    "SOURCE  Power BI mobile: Copilot on the app's home page, answering across the reports and models you can open.\n"
    "SIZES  Rows 56 px with a 64 x 24 px sparkline at the right.\n"
    "GESTURES  Tap a saved question to rerun it. Pull to refresh.\n"
    "PARTS  The sources row shows what the answers can and cannot draw on.")

add("data-2-ask.dc.html", P, 0, 1, "2 Ask", screen("Ask", E, "02",
    rowx(tag("Sales", "done"), tag("Billing", "done")) +
    f'<div style="flex-grow: 1; display: flex; flex-direction: column; justify-content: center; gap: 20px; color: var(--hue-solid)">{wave(h=72, color="inherit", sync="data-ask")}{mic()}'
    f'{tx("Ask out loud.", "body", "var(--ink-2)", "text-align: center;")}</div>' +
    row("Why did churn jump?", ARR, dashed=True) + row("Which accounts are at risk?", ARR, dashed=True),
    composer("Or type the question")),
    "SOURCE  Power BI mobile: a full-screen Copilot chat with dictation on iPhone and iPad, and a gallery of sample prompts.\n"
    "SIZES  Mic button 72 px. Suggested rows 56 px, dashed.\n"
    "GESTURES  Tap the mic, speak, stop. The question shows as text before it runs.\n"
    "PARTS  Composer for typing. Voice is the first option, not the only one.")

add("data-3-answer.dc.html", P, 0, 2, "3 Answer", screen("Why did churn jump?", E, "03",
    col(line(92, 1), line(70), line(84, 2), line(46), gap=10) +
    chart("Churn by week", 1, WEEKS, 5, 96) + chart("Churn by plan", 2, [40, 90, 30], 1, 56) +
    row("Read it aloud", tag("1 min"), left=icon("play", 18, "var(--ink)")),
    composer("Ask a follow-up")),
    "SOURCE  Power BI mobile: a summary with citations. Tap a citation and the visual opens in focus mode. Read aloud is there too.\n"
    "SIZES  Reference circles 20 px drawn, 48 px to touch. Chart cards full width.\n"
    "GESTURES  Tap a numbered circle to jump to its chart. Tap a chart to open it.\n"
    "PARTS  The question is the screen title. Every claim in the text points at a chart you can open.")

add("data-4-chart.dc.html", P, 0, 3, "4 Chart", screen("Churn by week", E, "04",
    rowx(tag("Week 6 selected", "hue"), ref(1), extra="justify-content: space-between;") + bars(WEEKS, 5, 200) +
    col(line(90), line(62), gap=10) +
    lab("Break it down") + chips(chp("By region", single=True), chp("By plan", single=True), chp("By signup month", single=True)),
    composer("Ask about week 6")),
    "SOURCE  The focus view ships in Power BI mobile. Tapping a point to ask about it is mine, untested.\n"
    "SIZES  Each bar gets a 48 px wide hit column, even when drawn thinner.\n"
    "GESTURES  Tap a bar to select it. Pinch to change the range. Hold a bar for its exact value.\n"
    "PARTS  The tag names the selection, so the next question needs no typing.", shipped=False)

add("data-5-drill.dc.html", P, 0, 4, "5 Drill", screen("Week 6, by region", E, "05",
    card(col(hbar("West", 82, True), hbar("South", 46), hbar("East", 38), hbar("North", 22), gap=0), gap=0) +
    col(line(88), line(58), gap=10) +
    lab("Path") + rowx(chp("Churn", sm=True, single=True), icon("chevron-right", 16), chp("Week 6", sm=True, single=True), icon("chevron-right", 16), chp("West", selected=True, sm=True, single=True)) +
    row("Which West accounts left?", ARR, dashed=True),
    composer("Ask a follow-up")),
    "SOURCE  Follow-up questions ship in Power BI's chat. The breadcrumb path is mine, untested.\n"
    "SIZES  Bar rows 48 px. Path chips 28 px drawn, 48 px to hit.\n"
    "GESTURES  Tap a bar to go one level down. Tap a path chip to go back up.\n"
    "PARTS  The path is the undo. It shows how you got here.", shipped=False)

add("data-6-board.dc.html", P, 0, 5, "6 Board", screen("Board", E, "06",
    card(X("Stat", value="4.2", unit="%", label="Churn, week 6"), tone="hue") +
    card(rowx(tx("Churn by week", "title"), tag("Live", "live"), extra="justify-content: space-between;"), bars(WEEKS, 5, 80)) +
    card(tx("By region", "title"), col(hbar("West", 82, True), hbar("South", 46), gap=0), gap=4),
    foot(rowx(btn("Share", "solid", ic="share"), btn("Check daily", "ghost", grow=True)))),
    "UNTESTED  My idea: answers pin into a board that refreshes itself.\n"
    "SIZES  The one big number is 44 px. Cards full width.\n"
    "GESTURES  Hold a card to move it. Tap to reopen the question behind it.\n"
    "PARTS  Every card remembers the question that made it.", shipped=False)

# ---- states ----
add("data-s1-empty.dc.html", P, 1, 0, "Empty", state_screen("EMPTY", "Data state", "Ask anything.",
    "It answers from the data you can open.",
    row("How did last week go?", ARR, dashed=True) + row("What changed since Monday?", ARR, dashed=True) + f'<div style="padding-top: 28px">{mic()}</div>',
    composer("Or type the question")),
    "STATE  Empty. Two starter questions and the mic.\nSIZES  Mic 72 px.\nUntested.", shipped=False)

add("data-s2-working.dc.html", P, 1, 1, "Working", state_screen("WORKING", "Data state", "Checking sources.",
    "Two of three read.",
    prog(66) + row("Sales report", tag("Read", "done")) + row("Billing model", tag("Read", "done")) + row("Support tickets", tag("Reading", "live"), on=True),
    foot(btn("Stop", "ghost", ic="stop"))),
    "SOURCE  Power BI's Copilot picks the report, model or data agent it will answer from.\nSTATE  Working. Name the sources as they are read.\nSIZES  Rows 56 px.")

add("data-s3-blocked.dc.html", P, 1, 2, "Blocked", state_screen("BLOCKED", "Data state", "Which revenue?",
    "Two numbers go by that name.",
    row("Booked", tag("Sales"), on=True, pick=True) + row("Recognized", tag("Finance"), pick=True) + row("Remember my choice", tog(True, "Remember my choice")),
    foot(btn("Use booked", "primary", arrow=True))),
    "STATE  Blocked on an ambiguous word. Offer the two meanings, never guess.\nSIZES  Rows 56 px.\nUntested.", shipped=False)

add("data-s4-failed.dc.html", P, 1, 3, "Failed", state_screen("FAILED", "Data state", "No access.",
    "You can't open Finance data.",
    row("Ask the owner", ARR) + row("Answer from Sales instead", ARR, dashed=True),
    foot(btn("Ask again", "solid"))),
    "SOURCE  Power BI's Copilot answers only from content you have permission to open.\nSTATE  Failed on access. Say which source, then two ways on.\nSIZES  Rows 56 px.")
