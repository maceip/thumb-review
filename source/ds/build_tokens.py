import json, re, sys
sys.path.insert(0, '/home/claude/ds')
import tokens_src as T
TITLE = "Thumb"
def lum(hexv):
    hexv = hexv.lstrip('#'); r, g, b = [int(hexv[i:i+2], 16)/255 for i in (0, 2, 4)]
    f = lambda c: c/12.92 if c <= .03928 else ((c+.055)/1.055)**2.4
    return .2126*f(r)+.7152*f(g)+.0722*f(b)
def cr(a, b):
    la, lb = lum(a), lum(b); hi, lo = max(la, lb), min(la, lb); return (hi+.05)/(lo+.05)
col = {n: (l, d) for n, l, d, _ in T.COLORS}
def check():
    bad = []
    pairs = []  # (fg, bg, min)
    for g in ("ground", "surface", "wash"):
        pairs += [("ink", g, 4.5), ("ink-2", g, 4.5), ("ink-3", g, 4.5), ("critical", g, 4.5)]
    pairs += [("ink", "wash-strong", 4.5), ("on-fill", "fill", 4.5), ("critical", "critical-wash", 4.5),
              ("line-strong", "ground", 3), ("line-strong", "surface", 3), ("focus", "ground", 3), ("focus", "wash", 3)]
    for h in T.HUES:
        pairs += [(f"{h}-ink", f"{h}-tint", 4.5), (f"{h}-ink", f"{h}-wash", 4.5), ("ink", f"{h}-wash", 4.5), ("ink", f"{h}-tint", 4.5),
                  (f"{h}-solid", "ground", 3), (f"{h}-solid", "surface", 3), (f"{h}-solid", f"{h}-wash", 3)]
    for fg, bg, m in pairs:
        for ti, th in enumerate(("light", "dark")):
            a, b = col[fg][ti], col[bg][ti]
            if a.startswith('#') and b.startswith('#'):
                c = cr(a, b)
                if c < m: bad.append(f"{th}: {fg} on {bg} = {c:.2f} (< {m})")
    return bad
def tokens_json():
    return {
     "name": TITLE, "version": 1,
     "color": {"themes": [{"id": "light", "name": "Light"}, {"id": "dark", "name": "Dark"}],
               "tokens": [{"name": n, "value": {"light": l, "dark": d}, "usage": u} for n, l, d, u in T.COLORS]},
     "type": {"fonts": T.FONTS, "families": T.FAMILIES,
              "groups": [{"name": g, "family": fam, "styles": [
                  {"name": n, "fontSize": fs, "lineHeight": lh, "fontWeight": fw, "letterSpacing": ls, "sample": smp, "usage": u}
                  for n, fs, lh, fw, ls, smp, u in styles]} for g, fam, styles in T.TYPE]},
     "spacing": {"tokens": [{"name": n, "value": v, "usage": u} for n, v, u in T.SPACING]},
     "radius": {"tokens": [{"name": n, "value": v, "usage": u} for n, v, u in T.RADIUS]},
     "shadow": {"tokens": [{"name": n, "value": {"light": l, "dark": d}, "usage": u} for n, l, d, u in T.SHADOWS]},
     "blur": {"tokens": [{"name": n, "value": v, "usage": u} for n, v, u in T.BLUR]},
    }
def tokens_css():
    o = [f"/* {TITLE} — generated from tokens.json */", ""]
    o.append(':root, [data-theme="light"] {')
    o += [f"  --{n}: {l};" for n, l, d, _ in T.COLORS] + [f"  --{n}: {l};" for n, l, d, _ in T.SHADOWS] + ["}", ""]
    o.append('[data-theme="dark"] {')
    o += [f"  --{n}: {d};" for n, l, d, _ in T.COLORS] + [f"  --{n}: {d};" for n, l, d, _ in T.SHADOWS] + ["}", ""]
    o.append(":root {")
    o += [f"  --{n}: {v};" for n, v, _ in T.SPACING + T.RADIUS + T.BLUR]
    o += [f"  --font-{k}: {v};" for k, v in T.FAMILIES.items()] + ["}", ""]
    for g, fam, styles in T.TYPE:
        for n, fs, lh, fw, ls, smp, u in styles:
            o.append(f".{n} {{ font-family: var(--font-{fam}); font-size: {fs}; line-height: {lh}; letter-spacing: {ls}; font-weight: {fw}; }}")
    o.append("")
    for f in T.FONTS:
        ur = f" unicode-range: {f['unicodeRange']};" if f.get("unicodeRange") else ""
        o.append(f'@font-face {{ font-family: "{f["family"]}"; src: url("{f["file"]}") format("woff2"); font-weight: {f["weight"]}; font-style: {f["style"]}; font-display: swap;{ur} }}')
    return "\n".join(o) + "\n"
if __name__ == "__main__":
    bad = check()
    print("CONTRAST FAILS:" if bad else "contrast ok", *bad, sep="\n")
    json.dump(tokens_json(), open('/home/claude/ds/project/tokens.json', 'w'), indent=1, ensure_ascii=False)
    open('/home/claude/ds/project/tokens.css', 'w').write(tokens_css())
    print(len(T.COLORS), "colors")
