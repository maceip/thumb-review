# Toolbar

The tools for what is selected, floating at the bottom as a glass pill. 64px tall, 8px padding, 48px tools.

You provide: `items` ("undo:Undo|scissors:Split|trash:Delete", a "-" for a divider), optional `active` (the tool that is on), and one `primary` action as a word ("Export").

It follows the selection: pick a clip and the clip's tools appear; pick nothing and it goes back to the screen's tools. Five tools at most, then "more". The primary sits at the trailing end, under the thumb.

Pressed, a tool squares off and grows a little; there is no ripple. Use it where a TabBar is not showing: an editor has a Toolbar, a home screen has a TabBar.
