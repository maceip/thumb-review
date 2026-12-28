import gen
from gen import *

P, E = "code", "Code"
gen.page(P)

# ---- flow ----
add("code-1-tasks.dc.html", P, 0, 0, "1 Tasks", screen("Tasks", E, "01",
    lab("Running") + row("Fix flaky login test", tag("Live", "live"), on=True) +
    chip("On your Lock Screen", "Step 3 of 3") +
    lab("Waiting on you") + row("Rate limiter", tag("Review", "hue")) + row("Upgrade deps", tag("Draft")) +
    lab("Done today") + row("Rename config keys", tag("Merged", "done"), muted=True) + row("Bump node to 24", tag("Merged", "done"), muted=True),
    foot(btn("New task", "primary", ic="plus"))),
    "SOURCE  GitHub Mobile ships this: an agent task list, a start button on Home and live notifications for running sessions.\n"
    "SIZES  Rows 56 px high, full width. One primary button, 48 px, inside thumb reach.\n"
    "GESTURES  Tap a row to open it. Long-press a running task to stop it.\n"
    "PARTS  Tag for status, Button for start, LiveActivity for the task that keeps going. Three groups, in order of urgency: running, waiting on you, done.")

add("code-2-brief.dc.html", P, 0, 1, "2 Brief", screen("Brief", E, "02",
    lab("Repo") + row(code("api-server"), on=True) + row(code("web-client")) +
    lab("Attach") + chips(chp("Screenshot"), chp("Voice note"), chp("Failing test", selected=True)) +
    lab("How far it may go") + seg(["Plan first", "Just do it"], 0, block=True) +
    row("Ask before deleting", tog(True, "Ask before deleting")) + row("Open a pull request", tog(True, "Open a pull request")),
    composer("Describe the task")),
    "SOURCE  GitHub Mobile: tap +, choose a repo, type the prompt. Voice, screenshot and the limits block are my additions, untested.\n"
    "SIZES  Repo rows 56 px. Switches 52 x 32 px inside a 56 px row.\n"
    "GESTURES  Hold the composer to dictate. Share a screenshot into the app to start a brief.\n"
    "PARTS  Composer floats at the bottom, above the keyboard. Limits are set before the run, not during it.")

add("code-3-run.dc.html", P, 0, 2, "3 Run", screen("Run", E, "03",
    row(code("npm test"), tag("Failed", "critical")) + term("expected 200", "got 401") + row(code("git diff"), tag("Done", "done")) +
    lab("Tests") + squares(["ok", "ok", "ok", "ok", "ok", "wait", "ok", "off"]) +
    lab("What it sees") + rowx(tile("Screenshot", True), tile("Browser")) +
    lab("Files touched") + row(code("auth.ts"), tag("2 changes")),
    foot(btn("Stop", "ghost", ic="stop"))),
    "SOURCE  Codex in the ChatGPT app streams terminal output, test results and screenshots to the phone. Folding the log by command is mine, untested.\n"
    "SIZES  One row per command, 56 px. An open row shows six lines at most, then scrolls.\n"
    "GESTURES  Tap a command to fold or unfold. Tap a test dot to jump to its output.\n"
    "PARTS  Tag for result. No typing here: this is a log, not a terminal.")

add("code-4-fork.dc.html", P, 0, 3, "4 Fork", screen("Fork", E, "04",
    lab("Evidence") + rowx(tile("Shot", True), tile("Log"), tile("Tests")) +
    lab("Two ways forward") +
    card(tx("Mock the clock", "title"), tx("Small change. Hides the cause.", "body-sm"), rowx(tag("1 file"), tag("Low risk")), tone="hue", gap=6) +
    card(tx("Rewrite the token cache", "title"), tx("Bigger change. Fixes the cause.", "body-sm", "var(--ink-2)"), rowx(tag("6 files"), tag("Needs review")), gap=6) +
    row("Neither. Tell it what to do", ARR, dashed=True),
    foot(btn("Go with this one", "primary", arrow=True))),
    "SOURCE  Codex in the ChatGPT app: the agent finds two approaches and you pick one from the phone.\n"
    "SIZES  Option cards full width, 96 px or more. Evidence tiles 64 px.\n"
    "GESTURES  Tap a card to select, then confirm. One tap never commits.\n"
    "PARTS  The selected option takes the page tint, the other stays a hairline card. Always offer a third way out.")

add("code-5-review.dc.html", P, 0, 4, "5 Review", screen("Review", E, "05",
    rowx(lab("File 1 of 3"), squares(["ok", "wait", "off"]), extra="justify-content: space-between;") +
    X("Diff", file="auth.ts", lines=" const res = await login(user)|-  await wait(5000)|+  await clock.tick(5000)") +
    said("Keep the old timeout here.", tag("Voice", "glass")) +
    X("Diff", file="auth.ts", lines="+  const ttl = clock.now() + 30|   return token") +
    lab("Next file") + row(code("session.ts"), tag("2 changes")) + row(code("auth.test.ts"), tag("New")),
    foot(btn("Send to agent", "solid", arrow=True))),
    "SOURCE  Linear mobile: review code changes and comment on specific lines.\n"
    "SIZES  Each line gets a 48 px hit row even if drawn 10 px high. The comment sits directly under its line.\n"
    "GESTURES  Tap a line to comment. Hold to dictate. Swipe sideways for the next file.\n"
    "PARTS  Diff: plus and minus mark added and removed lines, so colour is never the only signal. Dots at top right count files.")

add("code-6-ship.dc.html", P, 0, 5, "6 Ship", screen("Ship", E, "06",
    lab("What changed") + card(sk(90, 72, 54), tone="soft") +
    lab("Checks") + row("Tests", tag("Pass", "done")) + row("Lint", tag("Pass", "done")) + row("Your review", tag("1 note", "hue")) +
    row("Continue on desktop", ARR, dashed=True),
    foot(btn("Create pull request", "primary", arrow=True))),
    "SOURCE  GitHub Mobile: create a pull request from a finished session. The hand-off row is mine, untested.\n"
    "SIZES  Check rows 56 px. One primary button.\n"
    "GESTURES  Tap a check to see why it passed or failed.\n"
    "PARTS  The dashed row marks the exit to a bigger screen.")

# ---- states ----
add("code-s1-empty.dc.html", P, 1, 0, "Empty", state_screen("EMPTY", "Code state", "Nothing running.",
    "Start one task. It works while you walk.",
    row("Fix the failing test", ARR, dashed=True) + row("Update dependencies", ARR, dashed=True) + row("Explain this repo", ARR, dashed=True),
    foot(btn("New task", "primary", ic="plus"))),
    "STATE  Empty. One line, three starters, one button.\nSIZES  Title 30 px. Starter rows 56 px, dashed.\nUntested.", shipped=False)

add("code-s2-working.dc.html", P, 1, 1, "Working", state_screen("WORKING", "Code state", "Fix flaky login test.",
    "Three steps. One left.",
    prog(66) + row("Read the test", tag("Done", "done")) + row("Reproduce it", tag("Done", "done")) + row("Write the fix", tag("Now", "live"), on=True) +
    chip("Also on your Lock Screen", "Step 3 of 3"),
    foot(btn("Stop", "ghost", ic="stop"))),
    "SOURCE  GitHub Mobile shows live notifications for agent sessions.\nSTATE  Working. Show the step, never a bare spinner.\n"
    "SIZES  Progress bar 6 px. Steps 56 px.\nGESTURES  Tap a step to open its log.")

add("code-s3-blocked.dc.html", P, 1, 2, "Blocked", state_screen("BLOCKED", "Code state", "Run this command?",
    "The agent stopped. It needs a yes.",
    X("ApprovalCard", tone="hue", title="Delete the cache folder", agent="Code agent, api-server", command="rm -rf ./cache", facts="Where:this repo|Undo:None", risk="high", approve="Delete") +
    row("Why it wants this", ARR) + row("Always allow in this repo", tog(False, "Always allow in this repo"))),
    "SOURCE  GitHub Mobile: approve tool calls from the phone. Leash shows a risk level with each request.\n"
    "STATE  Blocked. Show the exact command and what it touches.\nSIZES  Two buttons, 48 px, side by side, the same width. Deny is never hidden.\n"
    "GESTURES  No swipe to approve a delete. Deny is a tap; approving is a hold of about a second.\nPARTS  ApprovalCard, risk high.")

add("code-s4-failed.dc.html", P, 1, 3, "Failed", state_screen("FAILED", "Code state", "Tests failed twice.",
    "Nothing was changed on main.",
    term("auth.test.ts:41", "timeout after 5000 ms") +
    row("Open the log", ARR) + row("Try the other path", ARR) + row("Hand to a person", ARR, dashed=True),
    foot(btn("Retry", "solid"))),
    "STATE  Failed. Say what is safe first, show the one line that failed, then offer ways out.\nSIZES  Exit rows 56 px.\nUntested.", shipped=False)
