# Diff

What changed in one file, small enough to read on a phone. A file name, the counts, and the changed lines.

You provide: `file` and `lines` ("+added|-removed| context": the first character is the mark). The counts are worked out unless you pass `added` and `removed`.

Added lines are mint, removed lines are critical, and each carries its plus or minus so colour is never the only signal. Long lines scroll sideways; they do not wrap.

Two more marks: `>You:Keep the old timeout` is a comment, drawn directly under the line it is about, and `@22 lines unchanged` is the gap between two changes in the same file.

Show the hunk that matters, about eight lines. More than that is a "See all changes" row that opens the file full screen. One Diff per file.
