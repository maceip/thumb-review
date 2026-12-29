# ApprovalCard

The moment the agent stops and asks. It says what will happen, where, and how risky it is, then waits.

You provide: `title` (the action, as a verb: "Push 3 commits"), `agent` (who is asking), `command` (the exact thing, in mono), `facts` ("Where:origin/main|Changes:3 files"), and `risk`:

- **low**: a neutral tag. Approve is one tap.
- **medium**: the page hue. Approve is one tap.
- **high**: critical. Approve is a hold of about a second, and the fill sweeps while the thumb stays down. Use it for anything that cannot be undone.

The risk tag has its own line under the name of who is asking. Do not add a standing "Always allow" beside a high-risk card: it cancels the hold.

Deny sits on the left, Approve on the right under the thumb. After a decision the card shows the result and an Undo for as long as undo is possible.

One at a time. If several are waiting, show the first and say how many are behind it. On Android the same card is offered as notification actions for low risk; high risk opens the app.
