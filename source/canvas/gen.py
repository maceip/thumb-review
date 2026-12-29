"""Generate phone artboards for the Mobile workspace sketches canvas, drawn in the Thumb design system."""
import json, os, re, sys, html

ROOT = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(ROOT, "project")
NS = "Thumb"
W, H, GAP = 390, 844, 80
HUES = {"code": "sky", "writing": "lilac", "inbox": "mint", "video": "clay", "data": "sun", "talk": "rose"}
HUE = "sky"          # set by each page module through page()
YES = "{{yes}}"

def page(pid):
    global HUE
    HUE = HUES[pid]

# ---------- primitives ----------
def X(comp, inner="", style="", **props):
    attrs = "".join(f' {k.replace("_", "-")}="{v}"' for k, v in props.items() if v is not None and v is not False)
    st = f' style="{style}"' if style else ""
    return f'<x-import component-from-global-scope="{NS}.{comp}"{attrs}{st}>{inner}</x-import>'

def icon(name, size=18, color=None):
    st = f' style="color: {color}"' if color else ""
    return f'<span aria-hidden="true" class="g-ic{"" if color else " g-dim"}"{st}>{X("Icon", name=name, size=size)}</span>'

ARR = icon("chevron-right")
DOWN = f'<div style="display: flex; padding-left: 4px">{icon("arrow-down", 20)}</div>'

def mono(t="", index=None, **_):
    idx = f'<span class="mono g-dim">{index}</span>' if index else ""
    name = f'<span class="tb-eyebrow">{t}</span>' if t else ""
    return f'<span style="display: inline-flex; align-items: center; gap: 8px">{idx}{name}</span>'

TONES = {"outline": {}, "neutral": {}, "acid": {"tone": "hue"}, "hue": {"tone": "hue"}, "green": {"icon": "check"}, "done": {"icon": "check"},
         "mint": {"tone": "glass"}, "glass": {"tone": "glass"}, "ink": {"tone": "ink"}, "critical": {"tone": "critical"}, "live": {"tone": "hue", "dot": YES}}
def tag(t, tone="outline"): return X("Tag", t, **TONES[tone])

def chp(t, selected=False, suggest=False, sm=False, icon_name=None, single=False):
    return X("Chip", t, single=YES if single else None, selected=YES if selected else None, suggest=YES if suggest else None, size="sm" if sm else None, icon=icon_name)

VAR = {"primary": "primary", "solid": "primary", "inverse": "secondary", "ghost": "secondary", "secondary": "secondary", "critical": "critical", "text": "ghost"}
def btn(t, variant="solid", size="md", arrow=False, ic=None, grow=False, sync=None, choice=None):
    b = X("Button", t, sync=sync, choice=choice, variant=VAR[variant], size=size, block=YES, icon=ic, trailing_icon="arrow-right" if arrow else None)
    return f'<div class="g-btn{" g-grow" if grow or VAR[variant] == "primary" else ""}">{b}</div>'

def ibtn(ic, name, variant="secondary", size="md", sync=None):
    return X("Button", sync=sync, variant=variant, size=size, icon=ic, icon_only=YES, aria_label=name)

def lab(t, color=None): return f'<div class="tb-eyebrow">{t}</div>'

CLS = {"body-md": "body", "body-sm": "callout", "body-xs": "footnote", "mono-sm": "caption", "mono-md": "callout", "display-sm": "title-1",
       "display-md": "display", "serif-sm": "title-2", "title": "title-3", "strong": "body-strong"}
COL = {"var(--text-muted)": "var(--ink-2)", "var(--text-strong)": "var(--ink)", "var(--text-on-brand)": "inherit", "var(--text-on-dark)": "inherit",
       "var(--text-on-dark-muted)": "inherit", "var(--cream)": "inherit", "var(--ink)": "var(--ink)", "inherit": "inherit"}
def tx(t, cls="body-xs", color="inherit", extra=""):
    extra = extra.replace("font-weight: 700", "font-weight: 600")
    return f'<div class="{CLS.get(cls, cls)}" style="color: {COL.get(color, color)}; {extra}">{t}</div>'

def sk(*widths, **_): return X("Skeleton", lines=",".join(str(w) for w in widths))

def col(*items, gap=12, extra=""):
    return f'<div style="display: flex; flex-direction: column; gap: {gap}px; {extra}">{"".join(items)}</div>'

def rowx(*items, gap=8, extra=""):
    return f'<div class="g-row" style="display: flex; align-items: center; gap: {gap}px; {extra}">{"".join(items)}</div>'

def row(t, right="", on=False, ink=False, dashed=False, left="", extra="", cls="", div=False, sub="", muted=False, over="", pick=False):
    muted = muted or "text-muted" in extra
    lift = "transform" in extra
    kind = "lift" if lift else ("ghost" if dashed else "plain")
    c = "tb-row" + (" tb-row-selected tb-on-tint" if on else "") + (" tb-row-ink tb-on-ink" if ink else "") + (" tb-row-muted" if muted else "") + (" tb-row-pick" if pick else "")
    lead = f'<span class="tb-row-lead">{left}</span>' if left else ""
    subs = f'<span class="tb-row-sub">{sub}</span>' if sub else ""
    trail = f'<span class="tb-row-trail">{right}</span>' if right else ""
    st = f' data-lift="{html.escape(extra)}"' if lift else ""
    overs = f'<span class="tb-row-sub">{over}</span>' if over else ""
    return (f'<!--R:{kind}--><div class="{c}"{st}>{lead}<span class="tb-row-main">{overs}<span class="tb-row-title">{t}</span>{subs}</span>{trail}</div><!--/R-->')

def group_rows(markup):
    def wrap(kind, extra_cls="", style=""):
        pat = re.compile(r'((?:<!--R:' + kind + r'-->.*?<!--/R-->)+)', re.S)
        def rep(m):
            inner = m.group(1)
            st = style
            lm = re.search(r' data-lift="([^"]*)"', inner)
            if lm:
                st = html.unescape(lm.group(1)) + " box-shadow: var(--shadow-float);"
                inner = inner.replace(lm.group(0), "")
            inner = re.sub(r'<!--/?R(?::\w+)?-->', '', inner)
            return f'<div class="tb-list{extra_cls}"' + (f' style="{st}"' if st else "") + f'>{inner}</div>'
        return pat.sub(rep, markup)
    markup = wrap("plain"); markup = wrap("ghost", " tb-list-ghost"); markup = wrap("lift")
    return markup

CARD = {"plain": "", "soft": " tb-card-wash", "green": " tb-toned tb-on-tint", "deep": " tb-toned tb-on-tint", "hue": " tb-toned tb-on-tint",
        "hue-soft": " tb-toned tb-soft", "ink": " tb-card-ink tb-on-ink"}
def card(*items, tone="plain", gap=12, extra=""):
    return f'<div class="tb-card{CARD[tone]}" style="gap: {gap}px; {extra}">{"".join(items)}</div>'

def prog(pct, on_dark=False): return X("Progress", value=pct, tone="hue")

def pv(h=180, flag="Preview", tone="green", inner=""):
    return f'<div style="flex-shrink: 0">{X("Media", inner, height=h, label=flag, play=YES, tone="hue")}</div>'

def wave(hs=(14, 30, 44, 22, 38, 16, 28, 40, 18, 32, 12), color="var(--ink)", h=48, live=False, sync=None):
    return f'<div style="color: {COL.get(color, color)}">{X("Waveform", fill=YES, height=h, live=YES if live else None, sync=sync)}</div>'

def bars(hs, sel=None, h=130):
    return X("MiniBars", values=",".join(str(x) for x in hs), selected=sel, height=h, tone="hue")

def spark(points, color=None, w=64, h=20):
    ys = [20 - float(p.split(",")[1]) for p in points.split()]
    return X("Sparkline", values=",".join(f"{y:g}" for y in ys), tone="hue")

def strip(flexes, sel=1):
    segs = "".join(f'<span style="flex: {f} 1 0; border-radius: var(--radius-full); background: {"var(--hue-solid)" if i == sel else "var(--wash-strong)"}"></span>'
                   for i, f in enumerate(flexes))
    return f'<div aria-hidden="true" style="display: flex; gap: 4px; height: 8px; flex-shrink: 0">{segs}</div>'

def squares(states):
    m = {"ok": "background: var(--ink)", "wait": "background: var(--hue-solid)", "no": "box-shadow: inset 0 0 0 1.5px var(--line-strong)", "off": "background: var(--wash-strong)"}
    cells = "".join(f'<span style="width: 10px; height: 10px; border-radius: 50%; {m[s]}"></span>' for s in states)
    return f'<div aria-hidden="true" style="display: flex; gap: 6px">{cells}</div>'

def tests(states):
    """Test marks in run order, then a count that doubles as the key. Each result has its own shape, so colour is never the only signal."""
    svg = lambda inner, c: f'<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true" style="color: {c}; flex-shrink: 0">{inner}</svg>'
    m = {"pass": svg('<circle cx="6" cy="6" r="5" fill="currentColor"/>', "var(--ink)"),
         "fail": svg('<path d="M2 2l8 8M10 2l-8 8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/>', "var(--critical)"),
         "skip": svg('<circle cx="6" cy="6" r="4.2" fill="none" stroke="currentColor" stroke-width="1.6"/>', "var(--line-strong)")}
    words = {"pass": "passed", "fail": "failed", "skip": "skipped"}
    key = "".join(f'<span style="display: inline-flex; align-items: center; gap: 6px{"; color: var(--critical); font-weight: 600" if s == "fail" else ""}">{m[s]}{states.count(s)} {words[s]}</span>' for s in ("pass", "fail", "skip") if s in states)
    return (f'<div aria-hidden="true" style="display: flex; gap: 6px">{"".join(m[s] for s in states)}</div>'
            f'<div class="callout" style="display: flex; flex-wrap: wrap; gap: 4px 16px">{key}</div>')

def diff(lines):
    m = {"n": ("&nbsp;", "var(--wash-strong)"), "r": ("&minus;", "var(--rose-tint)"), "a": ("+", "var(--mint-tint)")}
    out = []
    for kind, w, *sel in lines:
        g, bg = m[kind]
        hl = "background: var(--hue-wash); box-shadow: 0 0 0 6px var(--hue-wash); border-radius: 4px; " if sel else ""
        out.append(f'<div style="display: flex; align-items: center; gap: 10px; {hl}"><span class="mono" style="width: 10px; color: var(--ink-2)">{g}</span>'
                   f'<span style="height: 10px; width: {w}%; border-radius: var(--radius-full); background: {bg}"></span></div>')
    return f'<div aria-hidden="true" style="display: flex; flex-direction: column; gap: 10px">{"".join(out)}</div>'

def tog(on, name): return X("Switch", checked=YES if on else None, label=name)

def seg(opts, sel, block=False): return X("Segmented", options="|".join(opts), value=opts[sel], size="sm", block=YES if block else None)

def av(initials, size="sm"): return X("Avatar", initials=initials, size=size, tone="hue")

def loadbar(pct): return f'<span style="display: block; width: 64px; flex-shrink: 0">{X("Progress", value=pct)}</span>'

def chips(*items): return f'<div class="g-chips">{"".join(items)}</div>'

def code(t): return f'<span class="mono">{t}</span>'

def term(*lines): return card("".join(f'<div class="mono">{l}</div>' for l in lines), tone="ink", gap=4)

def said(t, *more): return f'<div class="tb-bubble tb-toned" style="display: flex; flex-direction: column; gap: 8px; align-items: flex-start">{t}{"".join(more)}</div>'

def tile(t, on=False, h=64): return f'<div style="flex: 1 1 0">{X("Media", height=h, label=t, tone="hue" if on else "none")}</div>'

# Small drawn stand-ins for what the agent captured, so a thumbnail can be judged at its real size.
def shot_page(px=9):
    """The sign-in page the test opens, showing the error."""
    field = f'<span style="display: block; height: {px * 1.5:g}px; border-radius: 3px; box-shadow: inset 0 0 0 1px var(--line-strong); padding: 0 4px; font-size: {px - 2}px; line-height: {px * 1.5:g}px; color: var(--ink-2)">%s</span>'
    return (f'<span style="display: flex; flex-direction: column; gap: {px * .45:g}px; width: 100%; box-sizing: border-box; padding: {px}px; font-size: {px}px; line-height: 1.2; text-align: left; color: var(--ink)">'
            f'<span style="font-weight: 600; font-size: {px + 2}px">Sign in</span>'
            f'<span style="color: var(--critical); font-weight: 600">Session expired</span>{field % "dana@acme.co"}{field % "••••••••"}'
            f'<span style="height: {px * 1.6:g}px; border-radius: 3px; background: var(--fill); color: var(--on-fill); font-size: {px - 1}px; line-height: {px * 1.6:g}px; text-align: center">Continue</span></span>')

def shot_browser():
    """The same moment in a browser: address bar and the response."""
    dots = "".join('<span style="width: 5px; height: 5px; border-radius: 50%; background: var(--line-strong)"></span>' for _ in range(3))
    return (f'<span style="display: flex; flex-direction: column; width: 100%; height: 100%; text-align: left; color: var(--ink)">'
            f'<span style="display: flex; align-items: center; gap: 3px; padding: 6px 8px; background: var(--wash-strong)">{dots}<span class="mono" style="flex: 1 1 auto; margin-left: 4px; padding: 0 6px; border-radius: 6px; background: var(--surface); font-size: 8px; line-height: 13px">localhost:3000/me</span></span>'
            f'<span class="mono" style="display: block; padding: 8px 10px; font-size: 9px; line-height: 14px"><span style="color: var(--critical); font-weight: 600">401 Unauthorized</span><br>{{ "error":<br>&nbsp;&nbsp;"token expired" }}</span></span>')

def shot_text(*lines):
    """Lines of a log or a test report. A line that starts with ! is the one that failed."""
    out = "".join(f'<span style="display: block{"; color: var(--critical); font-weight: 600" if l[0] == "!" else ""}">{l.lstrip("!")}</span>' for l in lines)
    return f'<span class="mono" style="display: block; width: 100%; height: 100%; box-sizing: border-box; padding: 9px 10px; font-size: 10px; line-height: 14px; text-align: left; white-space: nowrap; color: var(--ink)">{out}</span>'

def thumb(name, inner, alt, h=96):
    """A captured picture with its caption under it. Neutral: nothing here is a selection."""
    pic = X("Media", inner, height=h, tone="none", aria_label=alt, style="place-items: start; background: var(--surface); box-shadow: inset 0 0 0 1px var(--line)")
    return f'<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 6px">{pic}<span class="footnote" style="color: var(--ink-2)">{name}</span></div>'

def foot(*items, pad=True): return f'<div class="g-foot">{"".join(items)}</div>'

def composer(ph, **p): return f'<div class="g-foot">{X("Composer", placeholder=ph, **p)}</div>'

def chip(t, detail=None): return X("LiveActivity", title=t, detail=detail, tone="hue")

def b(t): return f'<span style="font-weight: 600">{t}</span>'

def struck(t): return f'<s style="color: var(--ink-3)">{t}</s>'

# ---------- screen shells ----------
# Android chrome, drawn: the status bar the app draws under, and the gesture bar at the bottom edge.
STATUS = ('<div class="tb-statusbar"><span>9:41</span><span class="tb-statusbar-right"><svg width="46" height="14" viewBox="0 0 46 14" fill="currentColor" aria-hidden="true">'
          '<path d="M1 11.5L11 2.5v9z"/><path d="M14.5 5.2a7 7 0 0 1 10 0l-5 6.3z"/><rect x="29" y="2" width="15" height="10" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.3"/>'
          '<rect x="31" y="4" width="9" height="6" rx="1"/></svg></span></div>')
GESTURE = '<div class="tb-gesture" aria-hidden="true"></div>'

def screen(title, eyebrow, idx, body, footer="", fs=30, state=False, theme=None):
    th = f' data-theme="{theme}"' if theme else ""
    return group_rows(f'<div class="g-screen tb-hue-{HUE}"{th}>{STATUS}<div class="g-head"><span class="tb-eyebrow">{eyebrow}</span>'
                      f'<h1 class="title-1" style="margin: 0">{title}</h1></div><div class="g-body">{body}</div>{footer}{GESTURE}</div>')

ART = {"sky": "code", "lilac": "writing", "mint": "inbox", "clay": "video", "sun": "data", "rose": "talk"}

def sentence(s): return s[:1] + s[1:].lower() if s else s

def state_screen(title, eyebrow, line, sub, body="", footer=""):
    art = X("EmptyArt", kind=ART.get(HUE, "done"), tone="hue", size="150", align="start") if title == "EMPTY" else ""
    inner = art + tx(sub, "body", "var(--ink-2)") + body
    return screen(sentence(line), title.capitalize(), "", inner, footer, state=True)

PAGE = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="ds/thumb/tokens.css">
<link rel="stylesheet" href="ds/thumb/components/bundle.css">
<script src="ds/thumb/components/bundle.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
s{{text-decoration-thickness:1px}}
.g-screen{{position:relative;width:{w}px;height:{h}px;box-sizing:border-box;background:var(--ground);color:var(--ink);font-family:var(--font-sans);display:flex;flex-direction:column;overflow:hidden}}
.g-head{{padding:var(--space-4) var(--space-5) var(--space-3);display:flex;flex-direction:column;gap:6px}}
.g-body{{flex:1 1 auto;min-height:0;padding:var(--space-2) var(--space-5) 0;display:flex;flex-direction:column;gap:var(--space-3)}}
.g-body>.tb-eyebrow{{margin-top:var(--space-2)}}
.g-foot{{margin-top:auto;padding:var(--space-3) var(--space-5) 32px;display:flex;flex-direction:column;gap:var(--space-3)}}
.g-btn{{display:flex;flex-shrink:0}}
.g-btn>*{{flex:1 1 auto}}
.g-row>.g-btn.g-grow{{flex:1 1 auto}}
.g-chips{{display:flex;flex-wrap:wrap;gap:var(--space-2)}}
.g-ic{{display:inline-flex}}
.g-dim{{color:var(--ink-3)}}
.tb-on-tint .g-dim,.tb-on-ink .g-dim{{color:inherit}}
</style>
</helmet>
{markup}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{ yes: true, no: false }};
}}
}}
</script>
</body>
</html>
'''

SCREENS = []  # dicts: file, page, rowi, coli, title, markup, note, shipped

def add(file, page, rowi, coli, name, markup, note, shipped=True):
    SCREENS.append(dict(file=file, page=page, rowi=rowi, coli=coli, name=name, markup=markup, note=note, shipped=shipped))

def build(only_pages=None):
    import importlib
    for mod in ("p_code", "p_writing", "p_inbox", "p_video", "p_data", "p_talk"):
        importlib.import_module(mod)
    idx_path = os.path.join(PROJ, "canvas.json")
    idx = json.load(open(idx_path))
    names = {p["id"]: p["name"] for p in idx["pages"]}
    ROW_Y = [0, 1784]
    written = []
    for s in SCREENS:
        if only_pages and s["page"] not in only_pages:
            continue
        path = os.path.join(PROJ, s["file"])
        open(path, "w").write(PAGE.format(title=html.escape(f'{names[s["page"]]}: {s["name"]}'), markup=s["markup"], w=W, h=H))
        written.append(s["file"])
        x = s["coli"] * (W + GAP)
        y = ROW_Y[s["rowi"]]
        idx["boards"][s["file"]] = {"x": x, "y": y, "w": W, "h": H, "title": s["name"], "page": s["page"]}
        if s["file"] not in idx["order"]:
            idx["order"].append(s["file"])
        nid = "n_" + s["file"].replace(".dc.html", "").replace("-", "_")
        idx["notes"][nid] = {"x": x, "y": y + H + 40, "w": W, "text": s["note"], "size": "s", "page": s["page"],
                             "fill": "green" if s["shipped"] else "orange"}
    for pid in (only_pages or []):
        n = names[pid]
        idx["notes"][f"t_{pid}_flow"] = {"x": 0, "y": -300, "text": f"{n}: the flow", "kind": "title1", "maxW": 6 * W + 5 * GAP, "page": pid}
        idx["notes"][f"t_{pid}_states"] = {"x": 0, "y": ROW_Y[1] - 300, "text": f"{n}: empty, working, blocked, failed", "kind": "title1", "maxW": 4 * W + 3 * GAP, "page": pid}
        idx["notes"][f"k_{pid}"] = {"x": 6 * (W + GAP), "y": 0, "w": 320, "page": pid, "fill": "gray", "size": "s",
                                    "text": "How to read the notes\nGreen note: a shipping app already does this, named in the note.\nOrange note: my idea, untested.\nSizes are in px at 390 wide."}
    json.dump(idx, open(idx_path, "w"), indent=1)
    print(len(written), "artboards written")

if __name__ == "__main__":
    sys.path.insert(0, ROOT)
    build(sys.argv[1:] or None)
