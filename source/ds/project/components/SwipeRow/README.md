# SwipeRow

A row you can deal with by swiping. Drag it right for the usual action, left for the other one.

You provide: what a ListRow takes (`title`, `subtitle`, `icon` or `avatar`, trailing children), plus `leading` ("check:Approve") and `trailing` ("trash:Discard"). `open` shows it part-way for a spec.

The leading action is the common, safe one, on ink. The trailing one is the destructive one, on critical. Each shows its word as well as its icon. Past half way it commits on release; short of that it springs back.

Every swipe action is also in the row's Menu, because a swipe cannot be discovered or done with a switch. Arrow keys open either side; Escape closes it.
