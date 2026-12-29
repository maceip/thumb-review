import gen
from gen import *

P, E = "code", "Code"
gen.page(P)

# ---- flow ----
add("code-1-tasks.dc.html", P, 0, 0, "1 Tasks", screen("Tasks", E, "01",
    lab("Running") + row("Fix flaky login test", tag("Live", "live"), on=True, sub="Step 3 of 3") +
    lab("Waiting on you") + row("Rate limiter", tag("Review", "hue")) + row("Upgrade deps", tag("Draft")) +
    lab("Done today") + row("Rename config keys", tag("Merged", "done"), muted=True) + row("Bump node to 24", tag("Merged", "done"), muted=True),
    foot(btn("New task", "primary", ic="plus"))),
    "SOURCE  GitHub Mobile ships this: an agent task list, a start button on Home and live notifications for running sessions.\n"
    "SIZES  Rows 56 px high, full width. One primary button, 48 px, inside thumb reach.\n"
    "GESTURES  Tap a row to open it. Long-press a running task to stop it.\n"
    "PARTS  Tag for status, Button for start. The running row says which step it is on. Three groups, in order of urgency: running, waiting on you, done.")

add("code-2-brief.dc.html", P, 0, 1, "2 Brief", screen("Brief", E, "02",
    lab("Repo") + row(code("api-server"), on=True, pick=True) + row(code("web-client"), pick=True) +
    lab("Attached") + chips(X("Chip", "auth.test.ts", removable=YES, icon="doc")) +
    lab("How far it may go") + seg(["Plan first", "Just do it"], 0, block=True) +
    row("Ask before deleting", tog(True, "Ask before deleting")) + row("Open a pull request", tog(True, "Open a pull request")),
    composer("Describe the task")),
    "SOURCE  GitHub Mobile: tap +, choose a repo, type the prompt. Attachments and the limits block are my additions, untested.\n"
    "SIZES  Repo rows 56 px. Switches 52 x 32 px inside a 56 px row.\n"
    "GESTURES  Hold the composer to dictate. Share a screenshot into the app to start a brief. Tap an attachment to take it off.\n"
    "PARTS  Composer floats at the bottom, above the keyboard. Its plus is the one way to attach; what is attached shows as a chip. The picked repo has a tick as well as the tint. Limits are set before the run, not during it.")

add("code-3-run.dc.html", P, 0, 2, "3 Run", screen("Run", E, "03",
    row(code("npm test"), tag("Failed", "critical")) + term("expected 200", "got 401") + row(code("git diff"), tag("Done", "done")) +
    lab("Tests") + tests(["pass", "pass", "pass", "pass", "pass", "fail", "pass", "skip"]) +
    lab("What it sees") + rowx(thumb("Screenshot", shot_page(), "Screenshot: the sign-in page says Session expired"), thumb("Browser", shot_browser(), "Browser: localhost:3000/me returned 401 Unauthorized, token expired"), extra="align-items: flex-start;") +
    lab("Files touched") + row(code("auth.ts"), tag("2 changes")),
    foot(btn("Stop", "ghost", ic="stop"))),
    "SOURCE  Codex in the ChatGPT app streams terminal output, test results and screenshots to the phone. Folding the log by command is mine, untested.\n"
    "SIZES  One row per command, 56 px. An open row shows six lines at most, then scrolls. Thumbnails 96 px high.\n"
    "GESTURES  Tap a command to fold or unfold. Tap a test mark to jump to its output. Tap a thumbnail to open it full screen.\n"
    "PARTS  Tag for result. The counts under the test marks are the key: dot passed, cross failed, ring skipped. No typing here: this is a log, not a terminal.")

add("code-4-fork.dc.html", P, 0, 3, "4 Fork", screen("Fork", E, "04",
    lab("Evidence") + rowx(thumb("Screenshot", shot_page(8), "Screenshot: the sign-in page says Session expired", h=84),
         thumb("Log", shot_text("09:41:02", "GET /me", "!401 expired", "ttl = 0"), "Log: GET /me returned 401, expired, ttl 0", h=84),
         thumb("Tests", shot_text("auth.test.ts", "6 passed", "!1 failed", "1 skipped"), "Tests: auth.test.ts, 6 passed, 1 failed, 1 skipped", h=84), extra="align-items: flex-start;") +
    lab("Two ways forward") +
    X("OptionCards", tone="hue", choice="fork", label="Two ways forward",
      options="Mock the clock:Small change. Hides the cause.:3 files,Low risk|Rewrite the token cache:Bigger change. Fixes the cause.:6 files,Needs review") +
    row("Neither. Tell it what to do", ARR, dashed=True),
    foot(btn("Mock the clock", "primary", arrow=True, choice="fork"))),
    "SOURCE  Codex in the ChatGPT app: the agent finds two approaches and you pick one from the phone.\n"
    "SIZES  Option cards full width, 96 px or more. Evidence thumbnails 84 px high.\n"
    "GESTURES  Tap a card to select, then confirm. One tap never commits. The button always names the card that is picked.\n"
    "PARTS  OptionCards. The selected option takes the page tint and a tick, the other stays a hairline card. Always offer a third way out.")

add("code-5-review.dc.html", P, 0, 4, "5 Review", screen("Review", E, "05",
    lab("File 1 of 3") +
    X("Diff", tone="hue", file="auth.ts", lines=" const res = await login(user)|-  await wait(5000)|+  await clock.tick(5000)|>You, by voice:Keep the old timeout here.|@22 lines unchanged|+  const ttl = clock.now() + 30|   return token") +
    lab("Next file") + row(code("session.ts"), tag("2 changes")) + row(code("auth.test.ts"), tag("New")),
    foot(btn("Send to agent", "solid", arrow=True))),
    "SOURCE  Linear mobile: review code changes and comment on specific lines.\n"
    "SIZES  Each line gets a 48 px hit row even if drawn 10 px high. The comment sits directly under its line.\n"
    "GESTURES  Tap a line to comment. Hold to dictate. Swipe sideways for the next file.\n"
    "PARTS  Diff: plus and minus mark added and removed lines, so colour is never the only signal. One card per file: a grey strip marks the lines skipped between two changes, and a comment sits inside, under its line.")

add("code-6-ship.dc.html", P, 0, 5, "6 Ship", screen("Ship", E, "06",
    lab("What changed") + card(tx("The login test no longer waits five real seconds. It moves a test clock forward instead, and tokens now expire by that same clock.", "body-md"), tx("3 files changed: auth.ts, session.ts, auth.test.ts", "body-xs", "var(--ink-2)"), tone="soft", gap=8) +
    lab("Checks") + row("Tests", tag("Pass", "done")) + row("Lint", tag("Pass", "done")) + row("Your review", tag("1 open", "hue"), sub="Keep the old timeout here.") +
    row("Continue on desktop", ARR, dashed=True),
    foot(tx("1 note is still open. It goes out with the pull request.", "body-xs", "var(--ink-2)", "text-align: center"), btn("Create pull request", "primary", arrow=True))),
    "SOURCE  GitHub Mobile: create a pull request from a finished session. The hand-off row is mine, untested.\n"
    "SIZES  Check rows 56 px. One primary button.\n"
    "GESTURES  Tap a check to see why it passed or failed. Tap Your review to settle the open note first.\n"
    "PARTS  The dashed row marks the exit to a bigger screen. An open note does not block the button; the line above it says what happens to the note.")

# ---- states ----
add("code-s1-empty.dc.html", P, 1, 0, "Empty", state_screen("EMPTY", "Code state", "Nothing running.",
    "Start one task. It works while you walk.",
    row("Fix the failing test", ARR, dashed=True) + row("Update dependencies", ARR, dashed=True) + row("Explain this repo", ARR, dashed=True),
    foot(btn("New task", "primary", ic="plus"))),
    "STATE  Empty. One line, three starters, one button.\nSIZES  Title 30 px. Starter rows 56 px, dashed.\nUntested.", shipped=False)

add("code-s2-working.dc.html", P, 1, 1, "Working", state_screen("WORKING", "Code state", "Fix flaky login test.",
    "Three steps. One left.",
    prog(66) + row("Read the test", tag("Done", "done")) + row("Reproduce it", tag("Done", "done")) + row("Write the fix", tag("Now", "live"), on=True),
    foot(btn("Stop", "ghost", ic="stop"))),
    "SOURCE  GitHub Mobile shows live notifications for agent sessions.\nSTATE  Working. Show the step, never a bare spinner.\n"
    "SIZES  Progress bar 6 px. Steps 56 px.\nGESTURES  Tap a step to open its log.")

add("code-s3-blocked.dc.html", P, 1, 2, "Blocked", state_screen("BLOCKED", "Code state", "Run this command?",
    "The agent stopped. It needs a yes.",
    X("ApprovalCard", tone="hue", title="Delete the cache folder", agent="Code agent, api-server", command="rm -rf ./cache", facts="Where:this repo|Undo:None", risk="high", approve="Delete") +
    row("Why it wants this", ARR)),
    "SOURCE  GitHub Mobile: approve tool calls from the phone. Leash shows a risk level with each request.\n"
    "STATE  Blocked. Show the exact command and what it touches.\nSIZES  Two buttons, 48 px, side by side, the same width. Deny is never hidden.\n"
    "GESTURES  No swipe to approve a delete. Deny is a tap; approving is a hold of about a second.\nPARTS  ApprovalCard, risk high. No Always allow here: a standing yes would cancel the hold.")

add("code-s4-failed.dc.html", P, 1, 3, "Failed", state_screen("FAILED", "Code state", "Tests failed twice.",
    "Nothing was changed on main.",
    term("auth.test.ts:41", "timeout after 5000 ms") +
    row("Open the log", ARR) + row("Retry the same way", ARR) + row("Hand to a person", ARR, dashed=True),
    foot(btn("Try the other path", "solid"))),
    "STATE  Failed. Say what is safe first, show the one line that failed, then offer ways out. After two failures the other path leads and Retry is one of the rows.\nSIZES  Exit rows 56 px.\nUntested.", shipped=False)
