/* @ds-bundle: {"format":4,"namespace":"Thumb","components":[{"name":"Button"},{"name":"Chip"},{"name":"Tag"},{"name":"Icon"},{"name":"Card"},{"name":"List"},{"name":"ListRow"},{"name":"Stepper"},{"name":"Check"},{"name":"Switch"},{"name":"Segmented"},{"name":"Slider"},{"name":"Progress"},{"name":"Bubble"},{"name":"Composer"},{"name":"TabBar"},{"name":"Sheet"},{"name":"Avatar"},{"name":"Eyebrow"},{"name":"Stat"},{"name":"Skeleton"},{"name":"Waveform"},{"name":"MiniBars"},{"name":"Sparkline"},{"name":"Media"},{"name":"LiveActivity"},{"name":"Field"},{"name":"Toast"},{"name":"Glass"},{"name":"TopBar"},{"name":"Toolbar"},{"name":"ApprovalCard"},{"name":"Diff"},{"name":"Scrubber"},{"name":"Dialog"},{"name":"Menu"},{"name":"SwipeRow"},{"name":"Screen"},{"name":"LiveUpdate"},{"name":"Logo"},{"name":"EmptyArt"},{"name":"Widget"},{"name":"QuickTile"},{"name":"Transition"}]} */
(function () {
  "use strict";
  var React = window.React;
  var h = React.createElement;
  var HUES = ["sky", "mint", "sun", "lilac", "clay", "rose"];

  function cx() {
    var out = [];
    for (var i = 0; i < arguments.length; i++) if (arguments[i]) out.push(arguments[i]);
    return out.join(" ");
  }
  function bool(v) { return v === true || v === "" || v === "true"; }
  function list(v) {
    if (Array.isArray(v)) return v;
    if (v == null || v === "") return [];
    return String(v).split("|").map(function (s) { return s.trim(); });
  }
  function nums(v) {
    if (Array.isArray(v)) return v.map(Number);
    if (v == null || v === "") return [];
    return String(v).split(",").map(Number);
  }
  // tone: a hue name sets that hue here; "hue" takes whatever hue an ancestor set
  function toneClass(tone) {
    if (!tone) return "";
    if (tone === "hue") return "tb-toned";
    if (HUES.indexOf(tone) >= 0) return "tb-toned tb-hue-" + tone;
    if (tone === "system") return "tb-toned tb-hue-system";   // the device's own colours; see .tb-hue-system
    return "";
  }
  function label(p) { return p["aria-label"] || p.ariaLabel; }

  /* ---------- Glass ----------
     The edge lens bends the backdrop through a displacement map built from the shape's own outline
     (a rounded-rectangle distance field, bevel about a fifth of the height). It needs an SVG filter
     inside backdrop-filter, which today only Chromium draws, so it is switched on there and nowhere else.
     Everywhere else, and under reduced transparency or more contrast, the CSS blur and rim stand alone. */
  var LENS = (function () {
    try {
      return typeof navigator !== "undefined" && /Chrom(e|ium)\//.test(navigator.userAgent) &&
        typeof CSS !== "undefined" && !!CSS.supports && CSS.supports("backdrop-filter", "url(#a)");
    } catch (e) { return false; }
  })();
  var lensSeq = 0, lensCache = {};
  function lensMap(w, hh, r, bevel) {
    var key = [w, hh, r, bevel].join("x");
    if (lensCache[key]) return lensCache[key];
    var c = document.createElement("canvas"); c.width = w; c.height = hh;
    var g = c.getContext("2d"), img = g.createImageData(w, hh), d = img.data;
    var hx = w / 2, hy = hh / 2;
    for (var y = 0; y < hh; y++) for (var x = 0; x < w; x++) {
      var px = x + .5 - hx, py = y + .5 - hy, qx = Math.abs(px) - (hx - r), qy = Math.abs(py) - (hy - r);
      var ox = Math.max(qx, 0), oy = Math.max(qy, 0), out = Math.sqrt(ox * ox + oy * oy);
      var depth = -(out + Math.min(Math.max(qx, qy), 0) - r);            // distance in from the edge
      var nx = 0, ny = 0;                                                 // unit vector pointing inward
      if (depth > 0 && depth < bevel) {
        if (qx > 0 && qy > 0 && out > 0) { nx = -(ox / out) * (px < 0 ? -1 : 1); ny = -(oy / out) * (py < 0 ? -1 : 1); }
        else if (qx > qy) nx = px < 0 ? 1 : -1; else ny = py < 0 ? 1 : -1;
        var t = 1 - depth / bevel, m = t * t;                             // strongest at the rim, none at the body
        nx *= m; ny *= m;
      }
      var i = (y * w + x) * 4;
      d[i] = Math.round(128 + 127 * nx); d[i + 1] = Math.round(128 + 127 * ny); d[i + 2] = 128; d[i + 3] = 255;
    }
    g.putImageData(img, 0, 0);
    return (lensCache[key] = c.toDataURL());
  }
  function useLens(on) {
    var ref = React.useRef(null), idRef = React.useRef(null);
    if (!idRef.current) idRef.current = "tb-lens-" + (++lensSeq);
    var st = React.useState(null), box = st[0], setBox = st[1];
    React.useEffect(function () {
      var el = ref.current;
      if (!on || !LENS || !el) return;
      var mm = window.matchMedia;
      if (mm && (mm("(prefers-reduced-transparency: reduce)").matches || mm("(prefers-contrast: more)").matches)) return;
      function measure() {
        var w = Math.round(el.offsetWidth), hh = Math.round(el.offsetHeight);
        if (!w || !hh || w > 1200 || hh > 320) { setBox(null); return; }
        var r = Math.min(parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0, w / 2, hh / 2);
        var bevel = Math.max(5, Math.min(14, Math.round(hh / 5)));
        setBox(function (b) { return b && b.w === w && b.h === hh && b.r === r ? b : { w: w, h: hh, r: r, bevel: bevel, url: lensMap(w, hh, r, bevel) }; });
      }
      measure();
      if (typeof ResizeObserver === "undefined") return;
      var ro = new ResizeObserver(measure); ro.observe(el);
      return function () { ro.disconnect(); };
    }, [on]);
    var style = null, svg = null;
    if (box) {
      var f = "url(#" + idRef.current + ") saturate(1.5)";
      style = { WebkitBackdropFilter: f, backdropFilter: f, "--bevel": box.bevel + "px" };
      svg = h("svg", { key: "lens", className: "tb-lens-defs", "aria-hidden": true, focusable: "false" },
        h("filter", { id: idRef.current, x: 0, y: 0, width: box.w, height: box.h, filterUnits: "userSpaceOnUse", primitiveUnits: "userSpaceOnUse", colorInterpolationFilters: "sRGB" },
          h("feImage", { href: box.url, x: 0, y: 0, width: box.w, height: box.h, preserveAspectRatio: "none", result: "map" }),
          h("feGaussianBlur", { in: "SourceGraphic", stdDeviation: 3, edgeMode: "duplicate", result: "soft" }),
          h("feDisplacementMap", { in: "soft", in2: "map", scale: Math.round(box.bevel * 1.7), xChannelSelector: "R", yChannelSelector: "G" })));
    }
    return { ref: ref, style: style, svg: svg };
  }
  // internal: any element drawn in the glass material
  function GlassBox(p) {
    var L = useLens(p.lens !== false);
    var props = Object.assign({}, p.attrs, { ref: L.ref, className: cx("tb-glass", bool(p.strong) && "tb-glass-strong", p.className), style: Object.assign({}, p.style, L.style) });
    return h(p.tag || "div", props, L.svg, p.children);
  }
  function Glass(p) {
    return h(GlassBox, { strong: p.strong, lens: p.lens === "off" || p.lens === false ? false : true, style: p.style,
      className: cx(p.radius !== "inherit" && "tb-glass-pill", bool(p.pad) && "tb-glass-pad", p.className) }, p.children);
  }

  /* ---------- Icon ---------- */
  var F = { fill: "currentColor", stroke: "none" };
  var ICONS = {
    plus: ["M12 5v14M5 12h14"],
    minus: ["M5 12h14"],
    check: ["M5 12.5l4.5 4.5L19 7.5"],
    close: ["M6 6l12 12M18 6L6 18"],
    "chevron-right": ["M9 5l7 7-7 7"],
    "chevron-left": ["M15 5l-7 7 7 7"],
    "chevron-down": ["M5 9l7 7 7-7"],
    "arrow-up": ["M12 19V5M6 11l6-6 6 6"],
    "arrow-right": ["M5 12h14M13 6l6 6-6 6"],
    "arrow-left": ["M19 12H5M11 6l-6 6 6 6"],
    shield: ["M12 3.5l7 2.6v5.4c0 4.3-2.9 7.6-7 9-4.1-1.4-7-4.7-7-9V6.1z", "M9 12l2.2 2.2L15.2 10"],
    terminal: [["rect", { x: 3.5, y: 5, width: 17, height: 14, rx: 2.5 }], "M7.5 10l2.5 2-2.5 2M12.5 14.5h4"],
    "arrow-down": ["M12 5v14M6 13l6 6 6-6"],
    mic: [["rect", { x: 9, y: 3, width: 6, height: 11, rx: 3 }], "M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"],
    stop: [["rect", Object.assign({ x: 6.5, y: 6.5, width: 11, height: 11, rx: 2.5 }, F)]],
    play: [["path", Object.assign({ d: "M8.5 5.2v13.6a.8.8 0 0 0 1.2.7l11-6.8a.8.8 0 0 0 0-1.4l-11-6.8a.8.8 0 0 0-1.2.7z" }, F)]],
    pause: [["rect", Object.assign({ x: 6.5, y: 5, width: 4, height: 14, rx: 1.2 }, F)], ["rect", Object.assign({ x: 13.5, y: 5, width: 4, height: 14, rx: 1.2 }, F)]],
    search: [["circle", { cx: 11, cy: 11, r: 6.5 }], "M16 16l4.5 4.5"],
    spark: ["M11 3.5c.6 4.1 2.4 5.9 6.5 6.5-4.1.6-5.9 2.4-6.5 6.5-.6-4.1-2.4-5.9-6.5-6.5 4.1-.6 5.9-2.4 6.5-6.5z", "M18.5 15.5v5M16 18h5"],
    undo: ["M8.5 6.5L4.5 10.5l4 4", "M4.5 10.5h9.5a5.5 5.5 0 0 1 0 11h-2.5"],
    more: [["circle", Object.assign({ cx: 5.5, cy: 12, r: 1.5 }, F)], ["circle", Object.assign({ cx: 12, cy: 12, r: 1.5 }, F)], ["circle", Object.assign({ cx: 18.5, cy: 12, r: 1.5 }, F)]],
    clock: [["circle", { cx: 12, cy: 12, r: 8.5 }], "M12 7.5V12l3 2"],
    lock: [["rect", { x: 5.5, y: 10.5, width: 13, height: 9.5, rx: 2.5 }], "M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"],
    bell: ["M6.5 16.5V11a5.5 5.5 0 0 1 11 0v5.5l1.5 2h-14z", "M10 20.5a2 2 0 0 0 4 0"],
    edit: ["M4.5 19.5l1-4L16 5a2.1 2.1 0 0 1 3 3L8.5 18.5z"],
    trash: ["M5 7h14M9.5 7V5h5v2M7 7l.8 12.5h8.4L17 7"],
    link: ["M10.5 13.5a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1", "M13.5 10.5a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"],
    doc: ["M7 3.5h7l4 4v13H7z", "M14 3.5v4h4M9.5 12.5h6M9.5 16h6"],
    code: ["M9 7.5L4.5 12 9 16.5M15 7.5l4.5 4.5-4.5 4.5"],
    inbox: ["M4 13.5l2.2-8h11.6l2.2 8v5a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 18.5z", "M4 13.5h4.5a3.5 3.5 0 0 0 7 0H20"],
    video: [["rect", { x: 3.5, y: 6.5, width: 12, height: 11, rx: 2.5 }], "M15.5 10.5l5-3v9l-5-3"],
    chart: ["M5 19.5V11M10 19.5V5M15 19.5v-6M20 19.5V8.5"],
    chat: ["M5 6.5A2.5 2.5 0 0 1 7.5 4h9A2.5 2.5 0 0 1 19 6.5v7a2.5 2.5 0 0 1-2.5 2.5H11l-4.5 3.5V16A2.5 2.5 0 0 1 5 13.5z"],
    camera: [["rect", { x: 3.5, y: 7, width: 17, height: 12.5, rx: 2.5 }], ["circle", { cx: 12, cy: 13, r: 3.5 }], "M8.5 7l1.2-2.5h4.6L15.5 7"],
    home: ["M4.5 11l7.5-6.5 7.5 6.5V19a1 1 0 0 1-1 1h-4.5v-5.5h-4V20H5.5a1 1 0 0 1-1-1z"],
    user: [["circle", { cx: 12, cy: 8.5, r: 3.5 }], "M5 20a7 7 0 0 1 14 0"],
    scissors: [["circle", { cx: 6.5, cy: 7, r: 2.5 }], ["circle", { cx: 6.5, cy: 17, r: 2.5 }], "M8.5 8.5L20 18M8.5 15.5L20 6"],
    swap: ["M5 8h12M14 4.5L17.5 8 14 11.5M19 16H7M10 12.5L6.5 16l3.5 3.5"],
    share: ["M12 15V4M8 7.5l4-4 4 4", "M6 12v6.5A1.5 1.5 0 0 0 7.5 20h9a1.5 1.5 0 0 0 1.5-1.5V12"],
    alert: ["M12 4l9 15.5H3z", "M12 10v4.5M12 17.3v.2"],
    grip: ["M8 9h8M8 15h8"]
  };
  function Icon(p) {
    var size = Number(p.size) || 24;
    var parts = ICONS[p.name] || ICONS.more;
    return h("svg", {
      className: cx("tb-icon", p.className), width: size, height: size, viewBox: "0 0 24 24", fill: "none",
      stroke: "currentColor", strokeWidth: Number(p.strokeWidth) || 1.75, strokeLinecap: "round", strokeLinejoin: "round",
      "aria-hidden": label(p) ? undefined : true, role: label(p) ? "img" : undefined, "aria-label": label(p)
    }, parts.map(function (s, i) {
      return typeof s === "string" ? h("path", { key: i, d: s }) : h(s[0], Object.assign({ key: i }, s[1]));
    }));
  }
  Icon.names = Object.keys(ICONS);

  /* ---------- Button ---------- */
  function Button(p) {
    var variant = p.variant || "secondary", size = p.size || "md", iconOnly = bool(p.iconOnly);
    var isz = size === "sm" ? 16 : size === "xl" ? 28 : 20;
    return h("button", {
      type: "button", className: cx("tb-btn", "tb-btn-" + variant, variant === "glass" && "tb-glass", "tb-btn-" + size, bool(p.block) && "tb-btn-block", iconOnly && "tb-btn-icon", p.className),
      disabled: bool(p.disabled) || undefined, "aria-label": label(p), onClick: p.onClick
    },
      p.icon ? h(Icon, { name: p.icon, size: isz }) : null,
      !iconOnly && p.children != null ? h("span", null, p.children) : null,
      p.trailingIcon ? h(Icon, { name: p.trailingIcon, size: isz }) : null);
  }

  /* ---------- Chip ---------- */
  function Chip(p) {
    return h("button", {
      type: "button", "aria-pressed": bool(p.selected),
      className: cx("tb-chip", bool(p.selected) && "tb-chip-selected", bool(p.suggest) && "tb-chip-suggest", p.size === "sm" && "tb-chip-sm", p.className), onClick: p.onClick
    }, p.icon ? h(Icon, { name: p.icon, size: 16 }) : null, p.children);
  }

  /* ---------- Tag ---------- */
  function Tag(p) {
    var tone = p.tone || "neutral";
    if (tone === "glass") tone = "veil";   // older name; a tag is content, so it is never glass
    return h("span", { className: cx("tb-tag", toneClass(tone), (tone === "ink" || tone === "critical" || tone === "veil") && "tb-tag-" + tone, bool(p.dot) && "tb-tag-dot", p.className) },
      p.icon ? h(Icon, { name: p.icon, size: 12, strokeWidth: 2.4 }) : null, p.children);
  }

  /* ---------- Card ---------- */
  function Card(p) {
    var tone = p.tone || "plain", toned = toneClass(tone), soft = bool(p.soft);
    return h("div", {
      className: cx("tb-card", toned, tone === "wash" && "tb-card-wash", tone === "ink" && "tb-card-ink tb-on-ink",
        toned && soft && "tb-soft", toned && !soft && "tb-on-tint", bool(p.flush) && "tb-card-flush", bool(p.stream) && "tb-stream", p.className), style: p.style
    }, p.children);
  }

  /* ---------- List and ListRow ---------- */
  function List(p) {
    return h("div", { role: "list", className: cx("tb-list", p.tone === "wash" && "tb-list-wash", p.tone === "ghost" && "tb-list-ghost", p.className) }, p.children);
  }
  function ListRow(p) {
    var selected = bool(p.selected), ink = p.tone === "ink";
    var lead = null;
    if (p.avatar) lead = h(Avatar, { initials: p.avatar, size: "sm" });
    else if (p.icon) lead = h("span", { className: "tb-row-icon" }, h(Icon, { name: p.icon, size: 18 }));
    else if (p.index) lead = h("span", { className: "mono", style: { opacity: .6 } }, p.index);
    return h("div", {
      role: "listitem", tabIndex: bool(p.static) ? undefined : 0,
      className: cx("tb-row", selected && "tb-row-selected tb-on-tint", ink && "tb-row-ink tb-on-ink", bool(p.muted) && "tb-row-muted", bool(p.strike) && "tb-row-strike", p.className), onClick: p.onClick
    },
      lead ? h("span", { className: "tb-row-lead" }, lead) : null,
      h("span", { className: "tb-row-main" },
        h("span", { className: bool(p.mono) ? "tb-row-title mono" : "tb-row-title" }, p.title),
        p.subtitle ? h("span", { className: "tb-row-sub" }, p.subtitle) : null),
      h("span", { className: "tb-row-trail" },
        p.value != null && p.value !== "" ? h("span", { className: "tb-row-value" }, p.value) : null,
        p.children,
        bool(p.chevron) ? h(Icon, { name: "chevron-right", size: 18, className: "tb-row-chev" }) : null));
  }

  /* ---------- Stepper ---------- */
  function Stepper(p) {
    var min = p.min != null ? Number(p.min) : 0, max = p.max != null ? Number(p.max) : 99;
    var st = React.useState(p.value != null ? Number(p.value) : 1), v = st[0], set = st[1];
    function step(d) { var n = Math.max(min, Math.min(max, v + d)); set(n); if (p.onChange) p.onChange(n); }
    return h("div", { className: cx("tb-stepper", p.className), role: "group", "aria-label": label(p) || p.label },
      h("button", { type: "button", className: "tb-stepper-btn", "aria-label": "Fewer", onClick: function () { step(-1); } }, h(Icon, { name: "minus", size: 20 })),
      h("div", { className: "tb-stepper-val", "aria-live": "polite" }, h("span", { className: "tb-stepper-num" }, v), p.label ? h("span", { className: "tb-stepper-label" }, p.label) : null),
      h("button", { type: "button", className: "tb-stepper-btn", "aria-label": "More", onClick: function () { step(1); } }, h(Icon, { name: "plus", size: 20 })));
  }

  /* ---------- Check ---------- */
  function Check(p) {
    var st = React.useState(bool(p.checked)), on = st[0], set = st[1];
    var text = p.label || p.meta || p.note || p.children;
    return h("button", {
      type: "button", role: "checkbox", "aria-checked": on, "aria-label": text ? undefined : label(p) || "Done",
      className: cx("tb-check", on && "tb-check-on", bool(p.strike) && "tb-check-strike", p.className),
      onClick: function () { set(!on); if (p.onChange) p.onChange(!on); }
    },
      h("span", { className: "tb-check-box" }, h(Icon, { name: "check", size: 14, strokeWidth: 2.6 })),
      text ? h("span", { className: "tb-check-text" },
        p.meta ? h("span", { className: "tb-check-meta" }, p.meta) : null,
        p.label ? h("span", { className: "tb-check-label" }, p.label) : null,
        p.note ? h("span", { className: "tb-check-note" }, p.note) : null,
        p.children) : null);
  }

  /* ---------- Switch ---------- */
  function Switch(p) {
    var st = React.useState(bool(p.checked)), on = st[0], set = st[1];
    return h("button", {
      type: "button", role: "switch", "aria-checked": on, "aria-label": label(p) || p.label,
      className: cx("tb-switch", on && "tb-switch-on", p.className), onClick: function () { set(!on); if (p.onChange) p.onChange(!on); }
    });
  }

  /* ---------- Segmented ---------- */
  function Segmented(p) {
    var opts = list(p.options);
    var st = React.useState(p.value != null ? String(p.value) : opts[0]), val = st[0], set = st[1];
    return h("div", { role: "radiogroup", "aria-label": label(p), className: cx("tb-seg", bool(p.block) && "tb-seg-block", p.size === "sm" && "tb-seg-sm", p.className) },
      opts.map(function (o) {
        return h("button", { key: o, type: "button", role: "radio", "aria-checked": o === val, className: cx("tb-seg-opt", o === val && "tb-seg-on"), onClick: function () { set(o); if (p.onChange) p.onChange(o); } }, o);
      }));
  }

  /* ---------- Slider ---------- */
  function Slider(p) {
    var st = React.useState(p.value != null ? Number(p.value) : 50), v = st[0], set = st[1];
    function at(e) {
      var r = e.currentTarget.getBoundingClientRect();
      var n = Math.round(Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)) * 100);
      set(n); if (p.onChange) p.onChange(n);
    }
    function key(e) {
      var d = e.key === "ArrowRight" || e.key === "ArrowUp" ? 5 : e.key === "ArrowLeft" || e.key === "ArrowDown" ? -5 : 0;
      if (d) { e.preventDefault(); var n = Math.max(0, Math.min(100, v + d)); set(n); if (p.onChange) p.onChange(n); }
    }
    return h("div", {
      role: "slider", tabIndex: 0, "aria-valuemin": 0, "aria-valuemax": 100, "aria-valuenow": v, "aria-label": label(p) || p.label,
      className: cx("tb-slider", toneClass(p.tone), p.className), onPointerDown: at, onKeyDown: key
    }, h("div", { className: "tb-slider-fill", style: { width: "max(28px, " + v + "%)" } }));
  }

  /* ---------- Progress ---------- */
  function Progress(p) {
    var v = Math.max(0, Math.min(100, Number(p.value) || 0));
    return h("span", { role: "progressbar", "aria-valuemin": 0, "aria-valuemax": 100, "aria-valuenow": v, "aria-label": label(p) || p.label || "Progress", className: cx("tb-progress", toneClass(p.tone), p.className) },
      h("i", { style: { width: v + "%" } }));
  }

  /* ---------- Bubble ---------- */
  function Bubble(p) { return h("div", { className: cx("tb-bubble", toneClass(p.tone), p.className) }, p.children); }

  /* ---------- Waveform ---------- */
  var WAVE = [8, 18, 26, 12, 22, 10, 16, 28, 9, 20, 14, 24, 11, 19, 7, 23, 13, 17];
  function Waveform(p) {
    var n = Number(p.bars) || 11, height = Number(p.height) || 40, out = [];
    for (var i = 0; i < n; i++) out.push(h("i", { key: i, style: { height: Math.round(WAVE[i % WAVE.length] / 28 * height) + "px" } }));
    return h("div", { "aria-hidden": true, className: cx("tb-wave", bool(p.live) && "tb-wave-live", p.className), style: { height: height + "px" } }, out);
  }

  /* ---------- Composer ---------- */
  function Composer(p) {
    var listening = bool(p.listening), busy = bool(p.busy);
    return h(GlassBox, { strong: true, className: cx("tb-composer", p.className) },
      h("button", { type: "button", className: "tb-composer-btn", "aria-label": "Attach" }, h(Icon, { name: "plus", size: 22 })),
      listening
        ? h("div", { className: "tb-composer-wave" }, h(Waveform, { bars: 24, height: 28, live: true }))
        : h("div", { className: cx("tb-composer-text", !p.value && "tb-composer-ph") }, p.value || p.placeholder || "Ask anything"),
      !p.value && !listening && !busy ? h("button", { type: "button", className: "tb-composer-btn", "aria-label": "Dictate" }, h(Icon, { name: "mic", size: 22 })) : null,
      h("button", { type: "button", className: "tb-composer-btn tb-composer-send", "aria-label": busy || listening ? "Stop" : "Send" }, h(Icon, { name: busy || listening ? "stop" : "arrow-up", size: 20, strokeWidth: 2.2 })));
  }

  /* ---------- TabBar ---------- */
  function TabBar(p) {
    // items: "icon:Label|icon:Label" or [{icon, label}]
    var items = list(p.items).map(function (it) {
      if (typeof it !== "string") return it;
      var i = it.indexOf(":"); return i < 0 ? { label: it } : { icon: it.slice(0, i), label: it.slice(i + 1) };
    });
    var st = React.useState(p.active != null ? String(p.active) : (items[0] || {}).label), act = st[0], set = st[1];
    var rail = bool(p.rail);
    return h(GlassBox, { tag: "nav", className: cx("tb-tabbar", rail && "tb-tabbar-rail", p.className), attrs: { "aria-label": label(p) || "Sections" } },
      items.map(function (it) {
        var on = it.label === act;
        return h("button", { key: it.label, type: "button", "aria-current": on ? "page" : undefined, "aria-label": it.label, className: cx("tb-tab", on && "tb-tab-on"), onClick: function () { set(it.label); } },
          it.icon ? h(Icon, { name: it.icon, size: 22 }) : null, (on && !rail) || !it.icon ? h("span", null, it.label) : null);
      }));
  }

  /* ---------- Sheet ---------- */
  function Sheet(p) {
    return h("div", { className: cx("tb-sheet", bool(p.floating) && "tb-sheet-float", p.className), style: p.style },
      h("div", { className: "tb-sheet-grab", "aria-hidden": true }), p.children);
  }

  /* ---------- Avatar ---------- */
  function Avatar(p) {
    return h("span", { className: cx("tb-avatar", toneClass(p.tone), p.tone === "none" && "tb-avatar-plain", p.size === "sm" && "tb-avatar-sm", p.size === "lg" && "tb-avatar-lg", p.className), "aria-label": label(p) }, p.initials || p.children);
  }

  /* ---------- Eyebrow ---------- */
  function Eyebrow(p) { return h("span", { className: cx("tb-eyebrow", p.className) }, p.children); }

  /* ---------- Stat ---------- */
  function Stat(p) {
    return h("div", { className: cx("tb-stat", p.className) },
      h("span", { className: "tb-stat-num" }, p.value, p.unit ? h("span", { className: "tb-stat-unit" }, p.unit) : null),
      p.label ? h("span", { className: "tb-stat-label" }, p.label) : null, p.children);
  }

  /* ---------- Skeleton ---------- */
  function Skeleton(p) {
    var ws = nums(p.lines); if (!ws.length) ws = [92, 80, 56];
    return h("div", { "aria-hidden": true, className: cx("tb-skel", p.className) }, ws.map(function (w, i) { return h("i", { key: i, style: { width: w + "%" } }); }));
  }

  /* ---------- MiniBars ---------- */
  function MiniBars(p) {
    var vs = nums(p.values), max = Math.max.apply(null, vs.concat([1])), sel = p.selected != null && p.selected !== "" ? Number(p.selected) : -1;
    return h("div", { role: "img", "aria-label": label(p) || p.label || "Bar chart", className: cx("tb-bars", toneClass(p.tone), p.className), style: { height: (Number(p.height) || 120) + "px" } },
      vs.map(function (v, i) { return h("i", { key: i, className: i === sel ? "tb-bars-on" : undefined, style: { height: Math.max(3, v / max * 100) + "%" } }); }));
  }

  /* ---------- Sparkline ---------- */
  function Sparkline(p) {
    var vs = nums(p.values), w = Number(p.width) || 64, ht = Number(p.height) || 24;
    var max = Math.max.apply(null, vs), min = Math.min.apply(null, vs), span = max - min || 1;
    var pts = vs.map(function (v, i) { return (2 + i * (w - 4) / Math.max(1, vs.length - 1)).toFixed(1) + "," + (ht - 3 - (v - min) / span * (ht - 6)).toFixed(1); }).join(" ");
    return h("svg", { role: "img", "aria-label": label(p) || p.label || "Trend", className: cx("tb-spark", toneClass(p.tone), p.className), width: w, height: ht, viewBox: "0 0 " + w + " " + ht },
      h("polyline", { points: pts, fill: "none", stroke: "currentColor", strokeWidth: 2, strokeLinecap: "round", strokeLinejoin: "round" }));
  }

  /* ---------- Media ---------- */
  function Media(p) {
    var style = Object.assign({}, p.style);
    if (p.ratio) style.aspectRatio = String(p.ratio).replace(":", " / ");
    if (p.height) { style.height = Number(p.height) + "px"; style.aspectRatio = "auto"; }
    return h("div", { className: cx("tb-media", toneClass(p.tone), p.tone === "none" && "tb-media-plain", p.className), style: style, role: "img", "aria-label": label(p) || p.label || "Preview" },
      p.label ? h("span", { className: "tb-media-tag" }, h(Tag, { tone: "veil" }, p.label)) : null,
      bool(p.play) ? h("span", { className: "tb-media-play tb-glass" }, h(Icon, { name: "play", size: 22 })) : null, p.children);
  }

  /* ---------- LiveActivity ---------- */
  function LiveActivity(p) {
    var glass = p.material === "glass";
    var kids = [h("span", { key: "d", className: "tb-live-dot", "aria-hidden": true }),
      h("span", { key: "m", className: "tb-live-main" }, h("span", { className: "tb-live-title" }, p.title), p.detail ? h("span", { className: "tb-live-detail" }, p.detail) : null),
      p.children ? h("span", { key: "t", className: "tb-live-trail" }, p.children) : null];
    var cls = cx("tb-live", glass && "tb-live-glass", toneClass(p.tone), p.className);
    return glass ? h(GlassBox, { strong: true, className: cls, attrs: { role: "status" } }, kids) : h("div", { role: "status", className: cls }, kids);
  }

  /* ---------- Field ---------- */
  function Field(p) {
    return h("label", { className: cx("tb-field", bool(p.multiline) && "tb-field-multi", p.className) },
      p.label ? h("span", { className: "tb-field-label" }, p.label) : null,
      h("span", { className: cx("tb-field-box", !p.value && "tb-field-ph") }, p.value || p.placeholder || ""));
  }

  /* ---------- Toast ---------- */
  function Toast(p) {
    return h("div", { role: "status", className: cx("tb-toast", p.className) }, h("span", null, p.children),
      p.action ? h("button", { type: "button", className: "tb-toast-action", onClick: p.onAction }, p.action) : null);
  }

  /* ---------- TopBar ---------- */
  function TopBar(p) {
    var float = bool(p.floating), large = bool(p.large);
    var kids = [
      p.back !== "none" ? h("button", { key: "b", type: "button", className: "tb-tool", "aria-label": p.backLabel || "Back", onClick: p.onBack }, h(Icon, { name: p.back || "arrow-left", size: 22 })) : null,
      h("div", { key: "m", className: "tb-topbar-main" }, h("span", { className: "tb-topbar-title", role: "heading", "aria-level": 1 }, p.title), p.subtitle ? h("span", { className: "tb-topbar-sub" }, p.subtitle) : null),
      h("div", { key: "t", className: "tb-topbar-trail" }, list(p.actions).map(function (a) {
        var i = a.indexOf(":"), icon = i < 0 ? a : a.slice(0, i), lab = i < 0 ? a : a.slice(i + 1);
        return h("button", { key: a, type: "button", className: "tb-tool", "aria-label": lab }, h(Icon, { name: icon, size: 22 }));
      }), p.children)];
    var cls = cx("tb-topbar", large && "tb-topbar-large", float && "tb-topbar-float", p.className);
    return float ? h(GlassBox, { tag: "header", className: cls }, kids) : h("header", { className: cls }, kids);
  }

  /* ---------- Toolbar ---------- */
  function Toolbar(p) {
    // items: "icon:Label|icon:Label|-" ; "-" is a divider
    var st = React.useState(p.active != null ? String(p.active) : ""), act = st[0], set = st[1];
    return h(GlassBox, { className: cx("tb-toolbar", p.className), attrs: { role: "toolbar", "aria-label": label(p) || "Tools" } },
      list(p.items).map(function (it, n) {
        if (it === "-") return h("span", { key: n, className: "tb-toolbar-sep", "aria-hidden": true });
        var i = it.indexOf(":"), icon = i < 0 ? it : it.slice(0, i), lab = i < 0 ? it : it.slice(i + 1), on = lab === act;
        return h("button", { key: n, type: "button", "aria-label": lab, "aria-pressed": on, className: cx("tb-tool", on && "tb-tool-on"), onClick: function () { set(on ? "" : lab); if (p.onSelect) p.onSelect(lab); } }, h(Icon, { name: icon, size: 22 }));
      }),
      p.primary ? h("button", { type: "button", className: "tb-tool tb-tool-primary", onClick: p.onPrimary }, p.primaryIcon ? h(Icon, { name: p.primaryIcon, size: 20 }) : null, h("span", null, p.primary)) : null, p.children);
  }

  /* ---------- ApprovalCard ---------- */
  var RISK = { low: ["neutral", "Low risk"], medium: ["hue", "Changes things"], high: ["critical", "Can't be undone"] };
  function ApprovalCard(p) {
    var st = React.useState(p.state || "waiting"), state = st[0], set = st[1];
    var hs = React.useState(false), holding = hs[0], setHolding = hs[1], timer = React.useRef(null);
    var risk = RISK[p.risk] || RISK.low, hold = bool(p.hold) || p.risk === "high";
    function decide(v) { set(v); if (v === "approved" && p.onApprove) p.onApprove(); if (v === "denied" && p.onDeny) p.onDeny(); }
    function down() { if (!hold) return; setHolding(true); timer.current = setTimeout(function () { setHolding(false); decide("approved"); }, 900); }
    function up() { if (timer.current) clearTimeout(timer.current); timer.current = null; setHolding(false); }
    React.useEffect(function () { return up; }, []);
    var facts = list(p.facts).map(function (f) { var i = f.indexOf(":"); return i < 0 ? ["", f] : [f.slice(0, i), f.slice(i + 1)]; });
    return h("section", { className: cx("tb-approval", toneClass(p.tone), p.className), "aria-label": label(p) || "Approval needed" },
      h("div", { className: "tb-approval-head" },
        h("span", { className: "tb-approval-who" }, h(Icon, { name: p.icon || "shield", size: 20 })),
        h("div", { className: "tb-approval-titles" }, h("span", { className: "tb-approval-title" }, p.title), p.agent ? h("span", { className: "tb-approval-meta" }, p.agent) : null),
        h(Tag, { tone: risk[0] }, p.riskLabel || risk[1])),
      p.command ? h("pre", { className: "tb-approval-what" }, p.command) : null,
      facts.length ? h("dl", { className: "tb-approval-facts" }, facts.map(function (f, i) { return [h("dt", { key: "t" + i }, f[0]), h("dd", { key: "d" + i }, f[1])]; })) : null,
      p.children,
      state === "waiting"
        ? h("div", { className: "tb-approval-actions" },
            h(Button, { onClick: function () { decide("denied"); } }, p.deny || "Deny"),
            h("button", { type: "button", className: cx("tb-btn tb-btn-primary tb-btn-md", hold && "tb-hold", holding && "tb-holding"),
              onClick: hold ? undefined : function () { decide("approved"); }, onPointerDown: down, onPointerUp: up, onPointerLeave: up, onPointerCancel: up,
              onKeyDown: function (e) { if (hold && (e.key === "Enter" || e.key === " ") && !e.repeat) down(); }, onKeyUp: up },
              h("span", null, hold ? (p.approve ? "Hold to " + String(p.approve).toLowerCase() : "Hold to approve") : (p.approve || "Approve"))))
        : h("div", { className: "tb-approval-done", role: "status" }, h(Icon, { name: state === "approved" ? "check" : "close", size: 18 }), state === "approved" ? (p.approvedLabel || "Approved") : (p.deniedLabel || "Denied"),
            h(Button, { variant: "ghost", size: "sm", onClick: function () { set("waiting"); } }, "Undo")));
  }

  /* ---------- Diff ---------- */
  function Diff(p) {
    // lines: "+added|-removed| context" (first character is the mark)
    var rows = Array.isArray(p.lines) ? p.lines : String(p.lines == null ? "" : p.lines).split("|"), add = 0, del = 0;   // not trimmed: a leading space marks a context line
    rows.forEach(function (l) { if (l.charAt(0) === "+") add++; else if (l.charAt(0) === "-") del++; });
    return h("figure", { className: cx("tb-diff", p.className), style: { margin: 0 }, "aria-label": label(p) || ("Changes to " + (p.file || "file")) },
      h("figcaption", { className: "tb-diff-head" }, h(Icon, { name: "doc", size: 18 }), h("span", { className: "tb-diff-file" }, p.file),
        h("span", { className: "tb-diff-n tb-diff-n-add" }, "+" + (p.added != null ? p.added : add)), h("span", { className: "tb-diff-n tb-diff-n-del" }, "\u2212" + (p.removed != null ? p.removed : del)), p.children),
      h("div", { className: "tb-diff-body", tabIndex: 0, role: "group", "aria-label": "Changed lines" }, rows.map(function (l, i) {
        var m = l.charAt(0), kind = m === "+" ? "add" : m === "-" ? "del" : "ctx";
        return h("div", { key: i, className: cx("tb-diff-line", kind !== "ctx" && "tb-diff-" + kind) }, h("b", { "aria-label": kind === "add" ? "added" : kind === "del" ? "removed" : undefined }, kind === "add" ? "+" : kind === "del" ? "\u2212" : " "), h("span", null, l.slice(1)));
      })));
  }

  /* ---------- Scrubber ---------- */
  function Scrubber(p) {
    var a = p.start != null ? Number(p.start) : 0, b = p.end != null ? Number(p.end) : 100;
    var st = React.useState(p.at != null ? Number(p.at) : a), at = st[0], set = st[1], n = Number(p.frames) || 9, frames = [];
    var startLabel = p.startLabel || p.from, endLabel = p.endLabel || p.to;   // "from" is taken by the canvas's import tag, so the labels have their own names
    for (var i = 0; i < n; i++) frames.push(h("i", { key: i }));
    function go(v) { v = Math.max(a, Math.min(b, Math.round(v))); set(v); if (p.onChange) p.onChange(v); }
    function ptr(e) { if (e.type === "pointermove" && !e.buttons) return; var r = e.currentTarget.getBoundingClientRect(); go((e.clientX - r.left) / r.width * 100); }
    function key(e) { var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0; if (d) { e.preventDefault(); go(at + d * (e.shiftKey ? 10 : 2)); } }
    return h("div", { className: cx("tb-scrub-wrap", toneClass(p.tone), p.className) },
      h("div", { className: "tb-scrub", role: "slider", tabIndex: 0, "aria-label": label(p) || p.label || "Playhead", "aria-valuemin": a, "aria-valuemax": b, "aria-valuenow": at, onPointerDown: ptr, onPointerMove: ptr, onKeyDown: key },
        h("div", { className: "tb-scrub-frames" }, frames),
        h("div", { className: "tb-scrub-dim", style: { left: 0, width: a + "%" } }), h("div", { className: "tb-scrub-dim", style: { right: 0, width: (100 - b) + "%" } }),
        h("div", { className: "tb-scrub-trim", style: { left: a + "%", width: (b - a) + "%" } }),
        h("div", { className: "tb-scrub-head", style: { left: at + "%" } })),
      startLabel || endLabel ? h("div", { className: "tb-scrub-times" }, h("span", null, startLabel), h("span", null, endLabel)) : null);
  }

  /* ---------- Dialog ---------- */
  function Dialog(p) {
    var critical = p.tone === "critical";
    return h("div", { role: "alertdialog", "aria-modal": true, "aria-label": p.title, className: cx("tb-dialog", critical && "tb-dialog-critical", p.className) },
      p.icon ? h("span", { className: "tb-dialog-icon" }, h(Icon, { name: p.icon, size: 22 })) : null,
      h("span", { className: "tb-dialog-title" }, p.title), p.children ? h("div", { className: "tb-dialog-body" }, p.children) : null,
      h("div", { className: "tb-dialog-actions" },
        p.confirm ? h(Button, { variant: critical ? "critical" : "primary", block: true, onClick: p.onConfirm }, p.confirm) : null,
        p.cancel ? h(Button, { variant: "ghost", block: true, onClick: p.onCancel }, p.cancel) : null));
  }

  /* ---------- Menu ---------- */
  function Menu(p) {
    // items: "icon:Label|-|icon:Label!" ; "-" is a divider, a trailing "!" marks a destructive item
    return h("div", { role: "menu", "aria-label": label(p) || "Actions", className: cx("tb-menu", p.className) },
      list(p.items).map(function (it, n) {
        if (it === "-") return h("div", { key: n, className: "tb-menu-sep", role: "separator" });
        var danger = it.slice(-1) === "!"; if (danger) it = it.slice(0, -1);
        var i = it.indexOf(":"), icon = i < 0 ? null : it.slice(0, i), lab = i < 0 ? it : it.slice(i + 1);
        return h("button", { key: n, type: "button", role: "menuitem", className: cx("tb-menu-item", danger && "tb-menu-item-danger"), onClick: function () { if (p.onSelect) p.onSelect(lab); } },
          icon ? h(Icon, { name: icon, size: 20 }) : null, h("span", null, lab));
      }));
  }

  /* ---------- SwipeRow ---------- */
  function SwipeRow(p) {
    function parse(v) { if (!v) return null; var i = v.indexOf(":"); return i < 0 ? { label: v } : { icon: v.slice(0, i), label: v.slice(i + 1) }; }
    var lead = parse(p.leading), trail = parse(p.trailing), OPEN = 112;
    var st = React.useState(p.open === "leading" ? OPEN : p.open === "trailing" ? -OPEN : 0), dx = st[0], set = st[1];
    var ds = React.useState(false), drag = ds[0], setDrag = ds[1], from = React.useRef(null);
    function down(e) { from.current = { x: e.clientX, dx: dx }; setDrag(true); if (e.currentTarget.setPointerCapture) { try { e.currentTarget.setPointerCapture(e.pointerId); } catch (err) {} } }
    function move(e) { if (!from.current) return; var v = from.current.dx + e.clientX - from.current.x; set(Math.max(trail ? -OPEN * 1.4 : 0, Math.min(lead ? OPEN * 1.4 : 0, v))); }
    function up() { if (!from.current) return; from.current = null; setDrag(false); var v = dx > OPEN / 2 ? OPEN : dx < -OPEN / 2 ? -OPEN : 0; set(v); if (v && p.onSwipe) p.onSwipe(v > 0 ? "leading" : "trailing"); }
    function key(e) { if (e.key === "ArrowRight" && lead) set(dx < 0 ? 0 : OPEN); else if (e.key === "ArrowLeft" && trail) set(dx > 0 ? 0 : -OPEN); else if (e.key === "Escape") set(0); }
    return h("div", { className: cx("tb-swipe", dx < 0 && "tb-swipe-trailing", drag && "tb-swipe-drag", p.className) },
      h("div", { className: "tb-swipe-under", "aria-hidden": true },
        h("span", null, lead && dx >= 0 ? [lead.icon ? h(Icon, { key: "i", name: lead.icon, size: 18 }) : null, lead.label] : null),
        h("span", null, trail && dx < 0 ? [trail.label, trail.icon ? h(Icon, { key: "i", name: trail.icon, size: 18 }) : null] : null)),
      h("div", { className: "tb-swipe-top", style: { transform: "translateX(" + dx + "px)" }, onPointerDown: down, onPointerMove: move, onPointerUp: up, onPointerCancel: up, onKeyDown: key,
        "aria-description": [lead && "Right arrow: " + lead.label, trail && "Left arrow: " + trail.label].filter(Boolean).join(". ") || undefined },
        h(ListRow, { title: p.title, subtitle: p.subtitle, icon: p.icon, avatar: p.avatar, value: p.value }, p.children)));
  }

  /* ---------- Screen ---------- */
  function StatusGlyphs() {
    return h("svg", { width: 46, height: 14, viewBox: "0 0 46 14", fill: "currentColor", "aria-hidden": true },
      h("path", { d: "M1 11.5L11 2.5v9z" }), h("path", { d: "M14.5 5.2a7 7 0 0 1 10 0l-5 6.3z" }),
      h("rect", { x: 29, y: 2, width: 15, height: 10, rx: 2.5, fill: "none", stroke: "currentColor", strokeWidth: 1.3 }), h("rect", { x: 31, y: 4, width: 9, height: 6, rx: 1 }));
  }
  function Screen(p) {
    // back: 0 to 1, how far a predictive back swipe has gone. At 1 the page sits at 90%, shifted and rounded.
    var w = Number(p.width) || 360, ht = Number(p.height) || 760, back = Math.max(0, Math.min(1, Number(p.back) || 0));
    var shift = (w / 20 - 8) * back, scale = 1 - .1 * back;
    return h("div", { className: cx("tb-screen", toneClass(p.tone), p.className), "data-theme": p.theme || undefined, style: Object.assign({ width: w + "px", height: ht + "px" }, p.style) },
      back > 0 ? h("div", { className: "tb-screen-behind", "aria-hidden": true }, h("i"), h("i"), h("i")) : null,
      h("div", { className: "tb-screen-page", style: back > 0 ? { transform: "translateX(" + shift.toFixed(1) + "px) scale(" + scale.toFixed(3) + ")", borderRadius: "32px" } : undefined },
        h("div", { className: "tb-statusbar" }, h("span", null, p.time || "9:41"), p.live ? h(LiveUpdate, { variant: "chip", icon: p.liveIcon, text: p.live }) : null, h("span", { className: "tb-statusbar-right" }, h(StatusGlyphs))),
        h("div", { className: "tb-screen-body" }, p.children)),
      h("div", { className: "tb-gesture", "aria-hidden": true }));
  }

  /* ---------- LiveUpdate ---------- */
  function LiveUpdate(p) {
    if (p.variant === "chip") return h("span", { className: cx("tb-livechip", toneClass(p.tone), p.className) }, h(Icon, { name: p.icon || "spark", size: 14, strokeWidth: 2.2 }), String(p.text || "").slice(0, 7));
    var segs = nums(p.segments); if (!segs.length) segs = [1];
    var total = segs.reduce(function (a, b) { return a + b; }, 0), done = Math.max(0, Math.min(100, Number(p.progress) || 0)) / 100 * total, seen = 0;
    return h("div", { className: cx("tb-liveup", toneClass(p.tone), p.className), role: "status" },
      h("div", { className: "tb-liveup-top" }, h("span", { className: "tb-liveup-app" }, h(Icon, { name: p.icon || "spark", size: 12, strokeWidth: 2.4 })), h("span", null, [p.app || "Thumb", p.time || "now"].join(" \u00b7 "))),
      h("div", null, h("div", { className: "tb-liveup-title" }, p.title), p.text ? h("div", { className: "tb-liveup-text" }, p.text) : null),
      h("div", { className: "tb-liveup-track", role: "progressbar", "aria-valuemin": 0, "aria-valuemax": 100, "aria-valuenow": Number(p.progress) || 0, "aria-label": p.title },
        segs.map(function (s, i) { var f = Math.max(0, Math.min(1, (done - seen) / s)); seen += s; return h("i", { key: i, style: { flex: s + " 1 0" } }, h("b", { style: { width: (f * 100) + "%" } })); })),
      p.actions ? h("div", { className: "tb-liveup-actions" }, list(p.actions).map(function (a) { return h(Button, { key: a, size: "sm" }, a); })) : null, p.children);
  }

  /* ---------- Logo ---------- */
  // The mark: an upright pill with a round hole near the top. A thumb, a tag, a switch that is on.
  var MARK = "M24 4a10 10 0 0 1 10 10v20a10 10 0 0 1-20 0V14A10 10 0 0 1 24 4zm0 6.5a5.5 5.5 0 1 0 0 11 5.5 5.5 0 0 0 0-11z";
  function Mark(p) { return h("svg", { width: p.size, height: p.size, viewBox: "0 0 48 48", fill: "currentColor", "aria-hidden": true }, h("path", { fillRule: "evenodd", d: MARK })); }
  function Logo(p) {
    var v = p.variant || "wordmark", size = Number(p.size) || (v === "wordmark" ? 32 : 48);
    if (v === "mark") return h("span", { className: cx("tb-logo", p.className), role: "img", "aria-label": "Thumb" }, h(Mark, { size: size }));
    if (v === "icon" || v === "mono" || v === "ink") {
      return h("span", { role: "img", "aria-label": "Thumb app icon", className: cx("tb-appicon", v === "mono" && "tb-appicon-mono", v === "ink" && "tb-appicon-ink", toneClass(p.tone), p.className), style: { width: size + "px", height: size + "px" } }, h(Mark, { size: Math.round(size * .62) }));
    }
    return h("span", { className: cx("tb-logo", p.className), role: "img", "aria-label": "Thumb", style: { fontSize: size + "px" } }, h(Mark, { size: Math.round(size * 1.12) }), h("span", { "aria-hidden": true }, "Thumb"));
  }

  /* ---------- EmptyArt ---------- */
  function pill(c, x, y, w, ht, hole) {
    var r = w / 2, d = "M" + (x + r) + " " + y + "a" + r + " " + r + " 0 0 1 " + r + " " + r + "v" + (ht - w) + "a" + r + " " + r + " 0 0 1-" + w + " 0v-" + (ht - w) + "a" + r + " " + r + " 0 0 1 " + r + "-" + r + "z";
    if (hole) { var hr = w * .27, cy = y + r + 1; d += "M" + (x + r) + " " + (cy - hr) + "a" + hr + " " + hr + " 0 1 0 0 " + (2 * hr) + "a" + hr + " " + hr + " 0 0 0 0-" + (2 * hr) + "z"; }
    return h("path", { key: "p" + x + y, className: c, fillRule: "evenodd", d: d });
  }
  var ART = {
    code: function () { return [pill("a", 62, 20, 36, 64, true), h("path", { key: 1, className: "s", d: "M44 38L28 54l16 16M116 38l16 16-16 16" })]; },
    writing: function () { return [h("rect", { key: 0, className: "a", x: 28, y: 24, width: 84, height: 12, rx: 6 }), h("rect", { key: 1, className: "w", x: 28, y: 44, width: 104, height: 12, rx: 6 }), h("rect", { key: 2, className: "w", x: 28, y: 64, width: 56, height: 12, rx: 6 }), h("rect", { key: 3, className: "b", x: 92, y: 60, width: 4, height: 20, rx: 2 })]; },
    inbox: function () { return [pill("a", 66, 8, 28, 52, true), h("path", { key: 1, className: "s", d: "M36 52v18a10 10 0 0 0 10 10h68a10 10 0 0 0 10-10V52" })]; },
    video: function () { return [h("rect", { key: 0, className: "a", x: 30, y: 16, width: 100, height: 64, rx: 16 }), h("path", { key: 1, className: "k", d: "M72 36v24l20-12z" }), h("rect", { key: 2, className: "w", x: 30, y: 86, width: 100, height: 4, rx: 2 }), h("rect", { key: 3, className: "b", x: 30, y: 86, width: 38, height: 4, rx: 2 })]; },
    data: function () { return [h("rect", { key: 0, className: "w", x: 34, y: 56, width: 18, height: 28, rx: 6 }), h("rect", { key: 1, className: "w", x: 58, y: 44, width: 18, height: 40, rx: 6 }), h("rect", { key: 2, className: "b", x: 82, y: 16, width: 18, height: 68, rx: 6 }), h("rect", { key: 3, className: "w", x: 106, y: 36, width: 18, height: 48, rx: 6 }), h("circle", { key: 4, className: "k", cx: 91, cy: 8, r: 4 })]; },
    talk: function () { return [14, 30, 52, 68, 40, 60, 26, 44, 18].map(function (v, i) { return h("rect", { key: i, className: i === 3 ? "k" : i % 2 ? "a" : "b", x: 30 + i * 12, y: 48 - v / 2, width: 7, height: v, rx: 3.5 }); }); },
    offline: function () { return [h("g", { key: 0, transform: "rotate(-90 80 60)" }, pill("w", 62, 8, 36, 104, true)), h("path", { key: 1, className: "s", d: "M62 22l36 0", strokeDasharray: "2 10" })]; },
    done: function () { return [h("circle", { key: 0, className: "a", cx: 80, cy: 48, r: 36 }), h("path", { key: 1, className: "s", d: "M64 49l11 11 22-23" })]; }
  };
  function EmptyArt(p) {
    var size = Number(p.size) || 160, f = ART[p.kind] || ART.done;
    return h("svg", { className: cx("tb-art", toneClass(p.tone), p.className), width: size, height: Math.round(size * .6), viewBox: "0 0 160 96", role: "img", "aria-label": label(p) || p.label || "" }, f());
  }
  EmptyArt.kinds = Object.keys(ART);

  /* ---------- Widget ---------- */
  function Widget(p) {
    var size = p.size || "4x2", tone = cx(toneClass(p.tone), p.tone === "system" && "tb-toned tb-hue-system");
    var top = h("div", { className: "tb-widget-top" }, h(Mark, { size: 16 }), h("span", null, p.app || "Thumb"));
    if (size === "4x1") return h("div", { className: cx("tb-widget tb-widget-4x1", tone, p.className), style: p.style }, h(Mark, { size: 22 }), h("span", { className: "tb-widget-ask" }, p.ask || "Ask Thumb"), h(Button, { icon: "mic", iconOnly: true, "aria-label": "Dictate" }));
    if (size === "2x2") return h("div", { className: cx("tb-widget tb-widget-2x2", tone, p.className), style: p.style }, top, h("div", { className: "tb-widget-value" }, p.value), h("div", { className: "tb-widget-text" }, p.label));
    return h("div", { className: cx("tb-widget", tone, p.className), style: p.style }, top,
      h("div", null, h("div", { className: "tb-widget-title" }, p.title), p.text ? h("div", { className: "tb-widget-text" }, p.text) : null),
      p.progress != null ? h(Progress, { value: p.progress, label: p.title }) : null,
      p.actions ? h("div", { className: "tb-widget-actions" }, list(p.actions).map(function (a, i) { return h(Button, { key: a, size: "sm", variant: i === 0 ? "primary" : "secondary" }, a); })) : null, p.children);
  }

  /* ---------- QuickTile ---------- */
  function QuickTile(p) {
    var on = bool(p.on), small = bool(p.small);
    return h("span", { role: "switch", "aria-checked": on, "aria-label": p.label, className: cx("tb-qstile", on && "tb-qstile-on", small && "tb-qstile-small", toneClass(p.tone), p.tone === "system" && "tb-hue-system", p.className) },
      p.icon ? h(Icon, { name: p.icon, size: 22 }) : h(Mark, { size: 24 }),
      small ? null : h("span", { className: "tb-qstile-main" }, h("span", { className: "tb-qstile-label" }, p.label), p.state ? h("span", { className: "tb-qstile-state" }, p.state) : null));
  }

  /* ---------- Transition ---------- */
  // A live specimen: tap it to play one screen replacing another. kind: forward, back, up, fade, grow.
  function Transition(p) {
    var kind = p.kind || "forward", kids = React.Children.toArray(p.children);
    var st = React.useState(0), n = st[0], set = st[1], cur = n % 2, prev = 1 - cur;
    return h("div", { className: cx("tb-trans", p.className), style: Object.assign({ height: (Number(p.height) || 200) + "px" }, p.style), role: "button", tabIndex: 0, "aria-label": "Play the " + kind + " transition",
      onClick: function () { set(n + 1); }, onKeyDown: function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); set(n + 1); } } },
      n > 0 ? h("div", { key: "out" + n, className: "tb-exit-" + kind }, kids[prev]) : null,
      h("div", { key: "in" + n, className: n > 0 ? "tb-enter-" + kind : undefined }, kids[cur]));
  }

  window.Thumb = Object.assign(window.Thumb || {}, {
    Button: Button, Chip: Chip, Tag: Tag, Icon: Icon, Card: Card, List: List, ListRow: ListRow, Stepper: Stepper, Check: Check,
    Switch: Switch, Segmented: Segmented, Slider: Slider, Progress: Progress, Bubble: Bubble, Composer: Composer, TabBar: TabBar,
    Sheet: Sheet, Avatar: Avatar, Eyebrow: Eyebrow, Stat: Stat, Skeleton: Skeleton, Waveform: Waveform, MiniBars: MiniBars,
    Sparkline: Sparkline, Media: Media, LiveActivity: LiveActivity, Field: Field, Toast: Toast,
    Glass: Glass, TopBar: TopBar, Toolbar: Toolbar, ApprovalCard: ApprovalCard, Diff: Diff, Scrubber: Scrubber, Dialog: Dialog,
    Menu: Menu, SwipeRow: SwipeRow, Screen: Screen, LiveUpdate: LiveUpdate,
    Logo: Logo, EmptyArt: EmptyArt, Widget: Widget, QuickTile: QuickTile, Transition: Transition
  });
})();
