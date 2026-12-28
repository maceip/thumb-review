"""The Android surfaces page: wide screens, home screen, Quick Settings, transitions, brand.
Run after run.py: python3 p_android.py"""
import os, json, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
from gen import X, row, tag, lab, btn, card, tx, rowx, STATUS, GESTURE, group_rows

PID, PNAME = "android", "Android surfaces"
BOARDS = []

def board(file, name, w, h, x, y, markup, note, hue="sky", theme=None, style=""):
    th = f' data-theme="{theme}"' if theme else ""
    root = f'<div class="g-screen tb-hue-{hue}"{th} style="{style}">{markup}</div>'
    BOARDS.append(dict(file=file, name=name, w=w, h=h, x=x, y=y, markup=group_rows(root), note=note))

def head(eyebrow, title, cls="title-1", tagname="h1"):
    return f'<span class="tb-eyebrow">{eyebrow}</span><{tagname} class="{cls}" style="margin: 0">{title}</{tagname}>'

def rail(active, items="home:Today|inbox:Inbox|code:Code|chart:Data"):
    return f'<div style="display: flex; flex-direction: column; justify-content: center">{X("TabBar", rail=gen.YES, items=items, active=active)}</div>'

# ---------- 1. open foldable: the split lands on the fold ----------
left = (f'<div style="width: 420px; box-sizing: border-box; display: flex; gap: 12px; padding: 8px 16px 40px 12px">{rail("Code")}'
        f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 12px">{head("Code", "Tasks")}'
        + row("Fix flaky login test", tag("Live", "live"), on=True) + row("Rate limiter", tag("Review", "acid")) + row("Upgrade deps", tag("Draft"))
        + lab("Done today") + row("Rename config keys", tag("Merged", "green"), muted=True) + row("Bump node to 24", tag("Merged", "green"), muted=True)
        + '</div></div>')
right = (f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 12px; padding: 8px 20px 40px">{head("Run", "Fix flaky login test", "title-2", "h2")}'
         + X("ApprovalCard", tone="hue", title="Push 3 commits", agent="Code agent", command="git push origin fix/login-timeout", facts="Where:origin/fix/login-timeout|Changes:3 files", risk="medium")
         + X("Diff", file="session.ts", lines="-  const ttl = 30|+  const ttl = clock.now() + 30")
         + f'<div style="margin-top: auto">{X("Composer", placeholder="Tell it what to change")}</div></div>')
board("android-1-foldable.dc.html", "Foldable, open", 840, 720, 0, 0,
      STATUS + f'<div style="flex: 1; min-height: 0; display: flex">{left}<div style="width: 0; border-left: 1.5px dashed var(--line-strong)"></div>{right}</div>' + GESTURE,
      "From 600dp wide: list on one half, detail on the other, tab bar stood up as a rail.\nThe dashed line is the fold. No control sits across it.")

# ---------- 2. tablet, landscape ----------
def person(av, t, right, on=False):
    return row(t, right, on=on, left=X("Avatar", initials=av, size="sm"))
lst = (f'<div class="tb-pane-list">{head("Inbox", "Needs you")}'
       + person("JL", "Refund request", tag("Draft ready", "acid"), on=True) + person("MK", "Contract question", tag("Draft ready", "acid")) + person("PS", "Intro from Priya", tag("Read"))
       + lab("Filed for you") + row("12 invoices", tag("Filed", "green"), muted=True) + row("Newsletters", tag("Archived", "green"), muted=True) + '</div>')
det = (f'<div class="tb-pane-detail">{head("Draft 1 of 3", "Refund request", "title-2", "h2")}'
       + card(X("Skeleton", lines="94,88,70,40"), tone="hue")
       + rowx(gen.chp("Shorter", suggest=True), gen.chp("Firmer", suggest=True), gen.chp("Offer a credit", suggest=True))
       + lab("It checked") + row("Order history", tag("Used", "green")) + row("Refund policy", tag("Used", "green"))
       + f'<div style="margin-top: auto; display: flex; gap: 8px; justify-content: flex-end">{btn("Later", "ghost")}{btn("Edit", "ghost")}{btn("Send", "primary", ic="arrow-up")}</div></div>')
board("android-2-tablet.dc.html", "Tablet", 1180, 820, 920, 0,
      STATUS + f'<div style="flex: 1; min-height: 0; display: flex; gap: 16px; padding: 8px 24px 40px 12px">{rail("Inbox")}<div class="tb-panes">{lst}{det}</div></div>' + GESTURE,
      "The same two panes with room to breathe: list 340px, detail takes the rest.\nThe primary action stays at the bottom trailing corner, under the right thumb.", hue="mint")

# ---------- 3. home screen: widgets and the themed icon take the wallpaper's colours ----------
SYS_WARM = "--system-tint: #f3d9c8; --system-ink: #5a2a10; --system-wash: #fbeee6; --system-solid: #a2491c;"
def app(icon):
    return f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px; width: 72px">{icon}</div>'
ghost_icon = '<span style="width: 56px; height: 56px; border-radius: 28%; background: color-mix(in srgb, #5a2a10 14%, transparent)"></span>'
home = (STATUS
        + f'<div style="flex: 1; display: flex; flex-direction: column; gap: 16px; padding: 24px 26px 0; {SYS_WARM}">'
        + X("Widget", size="4x2", tone="system", title="Fix flaky login test", text="Wants to push 3 commits", progress="68", actions="Approve|Open", style="width: 100%")
        + f'<div style="display: flex; gap: 16px">{X("Widget", size="2x2", tone="system", value="3", label="need you", style="width: 172px")}{X("Widget", size="2x2", tone="system", value="12:04", label="recording", style="width: 172px")}</div>'
        + X("Widget", size="4x1", tone="system", ask="Ask Thumb", style="width: 100%")
        + f'<div style="margin-top: auto; display: flex; justify-content: space-between; padding-bottom: 48px">{app(ghost_icon)}{app(X("Logo", variant="mono", tone="system", size="56"))}{app(ghost_icon)}{app(ghost_icon)}</div>'
        + '</div>' + GESTURE)
board("android-3-home.dc.html", "Home screen", 412, 892, 0, 900, home,
      "Three widgets: the run you are waiting on, one number, and ask.\nWidgets and the themed icon take the wallpaper's colours. Inside the app, Thumb keeps its own.",
      style="background: #ead7c8; color: #3a1c0c;")

# ---------- 4. Quick Settings and the Live Update ----------
SYS_GREEN = "--system-tint: #cfe3d4; --system-ink: #143d24; --system-wash: #e8f3ea; --system-solid: #2f7a4b;"
ghost_tile = '<span style="height: 72px; border-radius: 28px; background: var(--wash-strong)"></span>'
qs = (f'<div class="tb-statusbar"><span>9:41</span>{X("LiveUpdate", variant="chip", tone="system", icon="mic", text="12:04")}<span class="tb-statusbar-right"></span></div>'
      + f'<div style="flex: 1; display: flex; flex-direction: column; gap: 12px; padding: 16px 16px 0">'
      + f'<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px">{ghost_tile}{ghost_tile}'
      + X("QuickTile", label="Record notes", state="Recording, 12:04", icon="mic", on=gen.YES, tone="system", style="display: grid") + f'{ghost_tile}</div>'
      + '<div style="height: 8px"></div>'
      + X("LiveUpdate", tone="system", icon="mic", title="Recording Acme renewal", text="Notes fill in when you stop", segments="1", progress="40", actions="Stop|Open")
      + X("LiveUpdate", tone="system", icon="code", title="Fix flaky login test", text="Running tests, 41 of 60", segments="2,5,1", progress="62", actions="Pause|Open")
      + '</div>' + GESTURE)
board("android-4-quick.dc.html", "Quick Settings", 412, 892, 492, 900, qs,
      "One tile for the thing that starts and stops. A run someone is waiting on becomes a Live Update: a chip in the status bar and a progress notification.\nThe system draws these; Thumb supplies the words, the progress and at most two actions.",
      theme="dark", style=SYS_GREEN)

# ---------- 5. transitions, caught halfway ----------
def pane(tint, extra=""):
    return (f'<div style="position: absolute; inset: 0; background: var(--ground); padding: 14px 12px; box-sizing: border-box; display: flex; flex-direction: column; gap: 8px; {extra}">'
            f'<span style="height: 12px; width: 56px; border-radius: 6px; background: var(--ink)"></span>'
            f'<span style="height: 56px; border-radius: 14px; background: var(--{tint}-tint)"></span>'
            f'<span style="height: 8px; width: 80%; border-radius: 4px; background: var(--wash-strong)"></span><span style="height: 8px; width: 55%; border-radius: 4px; background: var(--wash-strong)"></span></div>')
def mini(a, b, word, meaning):
    return (f'<div style="display: flex; flex-direction: column; gap: 10px; width: 168px"><div style="position: relative; height: 290px; border-radius: 22px; overflow: hidden; background: var(--wash-strong); box-shadow: inset 0 0 0 1px var(--line)">{a}{b}</div>'
            f'<span class="title-3">{word}</span><span class="footnote" style="color: var(--ink-2)">{meaning}</span></div>')
SH = "box-shadow: var(--shadow-sheet);"
trans = (f'<div style="padding: 32px; display: flex; flex-direction: column; gap: 24px">{head("Motion", "Between screens")}<div style="display: flex; gap: 20px">'
         + mini(pane("sky", "opacity: .35; transform: translateX(-12px);"), pane("mint", f"transform: translateX(44px); {SH}"), "Forward", "Going deeper")
         + mini(pane("sky"), pane("mint", f"transform: translateX(8px) scale(.9); border-radius: 22px; {SH}"), "Back", "The swipe shows where it leads")
         + mini(pane("sky", "opacity: .5;"), pane("mint", f"transform: translateY(46%); border-radius: 22px 22px 0 0; {SH}"), "Up", "A sheet or task on top")
         + mini(pane("sky", "opacity: .25;"), pane("mint", "opacity: .6; transform: scale(.97);"), "Fade", "A place of equal rank")
         + mini(pane("sky"), pane("mint", f"inset: 44px 10px auto 10px; height: 150px; border-radius: 16px; {SH}"), "Grow", "Opening what you touched")
         + '</div></div>')
board("android-5-transitions.dc.html", "Transitions", 1000, 520, 984, 900, trans,
      "Five moves, each with one meaning, each drawn halfway through. Position rides a spring that may overshoot; opacity never does.\nGlass chrome stays still while content changes under it. The design system's Transition part plays them live.")

# ---------- 6. brand ----------
def sysicon(tint, ink):
    return f'<span style="--system-tint: {tint}; --system-ink: {ink}">{X("Logo", variant="mono", tone="system", size="88")}</span>'
arts = "".join(f'<span class="tb-hue-{h}">{X("EmptyArt", kind=k, tone="hue", size="104")}</span>' for k, h in
               [("code", "sky"), ("writing", "lilac"), ("inbox", "mint"), ("video", "clay"), ("data", "sun"), ("talk", "rose"), ("offline", "sky"), ("done", "mint")])
brand = (f'<div style="padding: 40px; display: flex; flex-direction: column; gap: 36px; height: 100%; box-sizing: border-box">'
         f'<div style="display: flex; align-items: center; gap: 40px">{X("Logo", size="84")}'
         f'<div style="display: flex; gap: 16px; margin-left: auto">{X("Logo", variant="icon", size="88")}{X("Logo", variant="ink", size="88")}{sysicon("#f3d9c8", "#5a2a10")}{sysicon("#cfe3d4", "#143d24")}</div></div>'
         f'<div style="display: flex; gap: 12px; justify-content: space-between; margin-top: auto">{arts}</div></div>')
board("android-6-brand.dc.html", "Brand", 1000, 420, 984, 1560, brand,
      "The mark: an upright pill with a round hole. Launcher icon on sky, on ink, and themed by the wallpaper.\nEmpty-state pictures are built from the same shapes and take the page hue.")

# ---------- write ----------
idx_path = os.path.join(gen.PROJ, "canvas.json")
idx = json.load(open(idx_path))
if not any(p["id"] == PID for p in idx["pages"]):
    idx["pages"].append({"id": PID, "name": PNAME})
for b in BOARDS:
    open(os.path.join(gen.PROJ, b["file"]), "w").write(gen.PAGE.format(title=html.escape(f'{PNAME}: {b["name"]}'), markup=b["markup"], w=b["w"], h=b["h"]))
    idx["boards"][b["file"]] = {"x": b["x"], "y": b["y"], "w": b["w"], "h": b["h"], "title": b["name"], "page": PID}
    if b["file"] not in idx["order"]:
        idx["order"].append(b["file"])
    idx["notes"]["n_" + b["file"].replace(".dc.html", "").replace("-", "_")] = {"x": b["x"], "y": b["y"] + b["h"] + 40, "w": min(b["w"], 520), "text": b["note"], "size": "s", "page": PID, "fill": "gray"}
idx["notes"]["t_android_wide"] = {"x": 0, "y": -300, "text": "Wide screens", "kind": "title1", "maxW": 2100, "page": PID}
idx["notes"]["t_android_system"] = {"x": 0, "y": 600, "text": "Outside the app, between screens, and the brand", "kind": "title1", "maxW": 2100, "page": PID}
json.dump(idx, open(idx_path, "w"), indent=1)
print(len(BOARDS), "android artboards written")
