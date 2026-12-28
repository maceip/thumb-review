/* Thumb review: renders the design boards, component previews and notes, with pinned comments. */
(function () {
  'use strict';
  var h = React.createElement, F = React.Fragment, useState = React.useState, useEffect = React.useEffect, useRef = React.useRef, useMemo = React.useMemo;
  var T = window.Thumb, PREVIEWS = window.THUMB_PREVIEWS || {};

  // ---------- small helpers
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function api(path, body) {
    return fetch(path, body ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) } : { cache: 'no-store' })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error(j.error || r.status); return j; }); });
  }
  function when(iso) {
    var d = new Date(iso), s = (Date.now() - d) / 1000;
    if (s < 60) return 'now'; if (s < 3600) return Math.floor(s / 60) + 'm'; if (s < 86400) return Math.floor(s / 3600) + 'h';
    return d.toLocaleDateString(undefined, { month: 'short', day: 'numeric' });
  }

  // ---------- board source (.dc.html) to React elements
  var VALS = { yes: true, no: false };
  function camel(s) { return s.replace(/-([a-z])/g, function (_, c) { return c.toUpperCase(); }); }
  function styleObj(text) {
    var out = {}, depth = 0, start = 0, parts = [], i, ch;
    for (i = 0; i < text.length; i++) { ch = text[i]; if (ch === '(') depth++; else if (ch === ')') depth--; else if (ch === ';' && depth === 0) { parts.push(text.slice(start, i)); start = i + 1; } }
    parts.push(text.slice(start));
    parts.forEach(function (p) {
      var k = p.indexOf(':'); if (k < 0) return;
      var name = p.slice(0, k).trim(), val = p.slice(k + 1).trim(); if (!name || !val) return;
      if (name.indexOf('--') !== 0) name = camel(name.replace(/^-(webkit|moz|ms)-/, function (_, v) { return v.charAt(0).toUpperCase() + v.slice(1) + '-'; }));
      out[name] = val;
    });
    return out;
  }
  function value(v) { var m = /^\{\{\s*(\w+)\s*\}\}$/.exec(v); return m && (m[1] in VALS) ? VALS[m[1]] : v; }
  function resolve(pathName) { return pathName.split('.').reduce(function (o, k) { return o && o[k]; }, window); }
  function toReact(node, key) {
    if (node.nodeType === 3) return node.nodeValue;
    if (node.nodeType !== 1) return null;
    var tag = node.namespaceURI === 'http://www.w3.org/1999/xhtml' ? node.tagName.toLowerCase() : node.localName;
    if (tag === 'helmet' || tag === 'script') return null;
    var isImport = tag === 'x-import', props = { key: key }, comp = null, i, a, name;
    for (i = 0; i < node.attributes.length; i++) {
      a = node.attributes[i]; name = a.name;
      if (!name) continue;
      if (isImport && name === 'component-from-global-scope') { comp = resolve(a.value); continue; }
      if (isImport && name === 'kebab-props') continue;
      if (name === 'style') { props.style = styleObj(a.value); continue; }
      if (name === 'class') { props.className = a.value; continue; }
      if (isImport && !/^(aria|data)-/.test(name)) name = camel(name);
      // Boards link to each other's first screen by file name; here that is the page the screen is on.
      if (tag === 'a' && name === 'href' && /^[\w-]+\.dc\.html$/.test(a.value)) { props.href = '#/page:' + a.value.split('-')[0]; continue; }
      props[name] = value(a.value);
    }
    var kids = [], c;
    for (i = 0; i < node.childNodes.length; i++) { c = toReact(node.childNodes[i], i); if (c !== null && c !== '') kids.push(c); }
    if (isImport) {
      if (!comp) return h('span', { key: key, className: 'rv-missing' }, '?');
      return h.apply(null, [comp, props].concat(kids));
    }
    return h.apply(null, [tag, props].concat(kids));
  }
  var boardCache = {}, cssSeen = {}, cssN = 0;
  function loadBoard(file) {
    if (!boardCache[file]) boardCache[file] = fetch('boards/' + file).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).then(function (html) {
      var doc = new DOMParser().parseFromString(html, 'text/html'), root = doc.querySelector('x-dc');
      if (!root) throw new Error('no board markup');
      // Boards reuse class names with different sizes, so each board's styles apply only inside that board.
      // :where() keeps the specificity the styles had in their own page.
      var css = Array.prototype.map.call(root.querySelectorAll('helmet style'), function (s) { return s.textContent; }).join('\n');
      if (!cssSeen[css]) {
        cssSeen[css] = 'c' + (++cssN);
        var el = document.createElement('style'); el.textContent = ':where([data-css="' + cssSeen[css] + '"]){' + css + '}'; document.head.appendChild(el);
      }
      var kids = []; Array.prototype.forEach.call(root.childNodes, function (n, i) { var e = toReact(n, i); if (e !== null && (typeof e !== 'string' || e.trim())) kids.push(e); });
      return h.apply(null, ['div', { 'data-css': cssSeen[css] }].concat(kids));
    });
    return boardCache[file];
  }
  var Guard = (function () {
    function G(p) { React.Component.call(this, p); this.state = { err: null }; }
    G.prototype = Object.create(React.Component.prototype);
    G.getDerivedStateFromError = function (e) { return { err: e }; };
    G.prototype.render = function () { return this.state.err ? h('div', { className: 'rv-fail' }, 'Could not draw this: ' + this.state.err.message) : this.props.children; };
    return G;
  })();
  function BoardContent(p) {
    var st = useState(null), kids = st[0], set = st[1], er = useState(null);
    useEffect(function () { var live = true; loadBoard(p.file).then(function (k) { if (live) set(k); }, function (e) { if (live) er[1](e); }); return function () { live = false; }; }, [p.file]);
    if (er[0]) return h('div', { className: 'rv-fail' }, 'Could not load ' + p.file);
    return kids ? h(Guard, null, kids) : null;
  }

  // ---------- a commentable surface: content plus pins
  // Names what sits under a pin, so a comment can be traced to a part: the nearest Thumb class and its words.
  function describe(box, cx, cy) {
    var els = document.elementsFromPoint(cx, cy), el = null, i, n, cls;
    for (i = 0; i < els.length; i++) { n = els[i]; if (n !== box && box.contains(n) && !/\brv-(catch|pin|scale|prose)\b/.test(n.getAttribute('class') || '')) { el = n; break; } }
    for (i = 0; el && el !== box && i < 8; i++, el = el.parentElement) {
      cls = (el.getAttribute('class') || '').split(/\s+/).filter(function (c) { return /^(tb|g)-/.test(c); })[0];
      if (cls) return (cls + ' "' + (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60) + '"').slice(0, 160);
    }
    return '';
  }
  function Surface(p) {
    var box = useRef(null), seen = useState(false), ref = useRef(null);
    useEffect(function () {
      if (seen[0] || !ref.current) return;
      if (!('IntersectionObserver' in window)) { seen[1](true); return; }
      var io = new IntersectionObserver(function (es) { if (es.some(function (e) { return e.isIntersecting; })) { seen[1](true); io.disconnect(); } }, { rootMargin: '600px' });
      io.observe(ref.current); return function () { io.disconnect(); };
    }, []);
    function place(ev) {
      var r = box.current.getBoundingClientRect();
      p.onPlace({ item: p.item, title: p.title, target: describe(box.current, ev.clientX, ev.clientY), x: Math.min(1, Math.max(0, (ev.clientX - r.left) / r.width)), y: Math.min(1, Math.max(0, (ev.clientY - r.top) / r.height)) });
    }
    // An arrow button in a flow moves on to the screen that follows it.
    function next(e) {
      if (p.commenting || !/^board:/.test(p.item) || !e.target.closest || !e.target.closest('button[data-next]')) return;
      var n = ref.current.nextElementSibling;
      setTimeout(function () { if (n && n.classList.contains('rv-surface')) { n.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'smooth' }); n.classList.add('is-next'); setTimeout(function () { n.classList.remove('is-next'); }, 1400); } }, 500);
    }
    var pins = p.threads.filter(function (t) { return t.x != null; });
    var draft = p.draft && p.draft.item === p.item && p.draft.x != null ? p.draft : null;
    return h('figure', { className: 'rv-surface' + (p.active ? ' is-active' : ''), ref: ref, id: 's-' + p.item.replace(/[^\w-]/g, '_') },
      h('figcaption', null, h('span', { className: 'rv-name' }, p.title),
        h('button', { className: 'rv-count' + (p.threads.length ? ' has' : ''), onClick: function () { p.onPlace({ item: p.item, title: p.title, x: null, y: null }); }, title: 'Comment on the whole thing' },
          h(T.Icon, { name: 'chat', size: 14 }), p.threads.length ? String(p.threads.length) : '')),
      h('div', { className: 'rv-box', ref: box, style: p.boxStyle, onClick: next },
        seen[0] ? p.children : null,
        p.commenting ? h('div', { className: 'rv-catch', onClick: place }) : null,
        pins.map(function (t, i) {
          return h('button', { key: t.id, className: 'rv-pin' + (p.focus === t.id ? ' is-focus' : ''), style: { left: t.x * 100 + '%', top: t.y * 100 + '%' }, onClick: function (e) { e.stopPropagation(); p.onFocus(t.id); }, 'aria-label': 'Comment by ' + t.author }, String(i + 1));
        }),
        draft ? h('span', { className: 'rv-pin is-draft', style: { left: draft.x * 100 + '%', top: draft.y * 100 + '%' } }, '+') : null),
      p.note ? h('p', { className: 'rv-note' }, p.note) : null);
  }

  // ---------- comments panel
  function Composer(p) {
    var t = useState(''), n = useState(p.me || ''), busy = useState(false), err = useState('');
    var ta = useRef(null);
    useEffect(function () { if (p.autoFocus && ta.current) ta.current.focus(); }, [p.focusKey]);
    function submit() {
      var text = t[0].trim(), name = n[0].trim();
      if (!name) { err[1]('Add your name first'); return; }
      if (!text) { err[1]('Write a comment first'); return; }
      busy[1](true); err[1]('');
      p.onSend(text, name).then(function () { t[1](''); busy[1](false); }, function (e) { err[1](e.message); busy[1](false); });
    }
    return h('div', { className: 'rv-composer' },
      p.me ? null : h('input', { className: 'rv-input', placeholder: 'Your name', value: n[0], maxLength: 60, 'aria-label': 'Your name', onChange: function (e) { n[1](e.target.value); err[1](''); } }),
      h('textarea', { className: 'rv-input', ref: ta, rows: p.rows || 3, placeholder: p.placeholder, value: t[0], maxLength: 4000, 'aria-label': p.placeholder,
        onChange: function (e) { t[1](e.target.value); err[1](''); }, onKeyDown: function (e) { if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) submit(); } }),
      h('div', { className: 'rv-row' },
        h('span', { className: 'rv-err', 'aria-live': 'polite' }, err[0]),
        p.onCancel ? h(T.Button, { variant: 'ghost', size: 'sm', onClick: p.onCancel }, 'Cancel') : null,
        h(T.Button, { variant: 'primary', size: 'sm', disabled: busy[0], onClick: submit }, p.label || 'Send')));
  }
  function Thread(p) {
    var t = p.thread, open = useState(false);
    return h('article', { className: 'rv-thread' + (p.focus ? ' is-focus' : '') + (t.resolved ? ' is-done' : ''), id: 't-' + t.id, onClick: function () { p.onFocus(t.id); } },
      h('header', null, h('span', { className: 'rv-where' }, t.where), h('span', { className: 'rv-time' }, when(t.at))),
      [t].concat(t.replies).map(function (c) {
        return h('div', { key: c.id, className: 'rv-msg' + (c.agent ? ' is-agent' : '') }, h('b', null, c.author), c.id !== t.id ? h('span', { className: 'rv-time' }, ' ' + when(c.at)) : null, h('p', null, c.text));
      }),
      p.focus ? (open[0]
        ? h(Composer, { me: p.me, rows: 2, autoFocus: true, placeholder: 'Reply', label: 'Reply', onCancel: function () { open[1](false); }, onSend: function (text, name) { return p.onReply(t.id, text, name).then(function () { open[1](false); }); } })
        : h('div', { className: 'rv-row' },
            h('span', { className: 'rv-close' }, h(T.Button, { variant: 'ghost', size: 'sm', onClick: function (e) { e.stopPropagation(); p.onFocus(null); } }, 'Close')),
            h(T.Button, { variant: 'ghost', size: 'sm', onClick: function () { open[1](true); } }, 'Reply'),
            h(T.Button, { variant: 'ghost', size: 'sm', icon: t.resolved ? 'undo' : 'check', onClick: function () { p.onResolve(t.id, !t.resolved); } }, t.resolved ? 'Reopen' : 'Resolve'))) : null);
  }

  // ---------- notes page
  function useNotes() {
    var st = useState(null);
    useEffect(function () {
      fetch('notes.html').then(function (r) { return r.text(); }).then(function (html) {
        var doc = new DOMParser().parseFromString(html, 'text/html');
        st[1](Array.prototype.map.call(doc.querySelectorAll('section[id]'), function (s) { var t = s.querySelector('h2'); return { id: s.id, title: t ? t.textContent : s.id, html: s.innerHTML }; }));
      });
    }, []);
    return st[0];
  }

  // ---------- app
  function useWidth() {
    var w = useState(document.documentElement.clientWidth);
    useEffect(function () { function f() { w[1](document.documentElement.clientWidth); } window.addEventListener('resize', f); return function () { window.removeEventListener('resize', f); }; }, []);
    return w[0];
  }
  function App() {
    var width = useWidth(), small = width <= 980, avail = Math.max(240, width - (small ? 48 : 584));
    var cv = useState(null), comments = useState([]), view = useState(location.hash.slice(2) || 'all');
    var commenting = useState(false), draft = useState(null), focus = useState(null), showDone = useState(false);
    var zoom = useState(Number(store('rv-zoom')) || 0.7), me = useState(store('rv-name') || '');
    var notes = useNotes();

    function refresh() { return api('api/comments').then(function (j) { comments[1](j.comments); if (j.agent) me[1]('Claude'); }, function () {}); }
    useEffect(function () {
      fetch('boards/canvas.json').then(function (r) { return r.json(); }).then(cv[1]);
      refresh(); var id = setInterval(refresh, 20000);
      function onHash() { view[1](location.hash.slice(2) || 'all'); draft[1](null); focus[1](null); }
      window.addEventListener('hashchange', onHash);
      return function () { clearInterval(id); window.removeEventListener('hashchange', onHash); };
    }, []);
    useEffect(function () { store('rv-zoom', String(zoom[0])); }, [zoom[0]]);

    var canvas = cv[0];
    var roots = useMemo(function () {
      var by = {}; comments[0].forEach(function (c) { if (c.parent) (by[c.parent] = by[c.parent] || []).push(c); });
      return comments[0].filter(function (c) { return !c.parent; }).map(function (c) { return Object.assign({}, c, { replies: by[c.id] || [] }); });
    }, [comments[0]]);
    if (!canvas) return h('div', { className: 'rv-loading' }, 'Loading');

    var kind = view[0].split(':')[0], id = view[0].split(':')[1];
    var items = [];   // {item, title, node, boxStyle, note}
    if (kind === 'page' || kind === 'all') {
      var all = kind === 'all', cols = small ? 2 : Math.max(3, Math.floor((avail + 16) / 216)), fit = ((avail - 16 * (cols - 1)) / cols - 0.5) / 390;
      // Everything on one page, category by category; the two index boards go last.
      var rank = {}; canvas.pages.forEach(function (pg, i) { rank[pg.id] = pg.id === 'start' ? 99 : i; });
      var names = {}; canvas.pages.forEach(function (pg) { names[pg.id] = pg.name; });
      var files = all ? canvas.order.map(function (f, i) { return [f, i]; }).sort(function (a, b) { return rank[canvas.boards[a[0]].page] - rank[canvas.boards[b[0]].page] || a[1] - b[1]; }).map(function (x) { return x[0]; }) : canvas.order;
      var last = null;
      files.forEach(function (f) {
        var b = canvas.boards[f]; if (!all && b.page !== id) return;
        if (all && b.page !== last) { last = b.page; items.push({ item: 'head:' + b.page, head: names[b.page] }); }
        var stem = f.replace(/\.dc\.html$/, ''), s = Math.min(all ? fit : zoom[0], avail / b.w);
        var note = canvas.notes['n_' + stem.replace(/-/g, '_')];
        items.push({ item: 'board:' + stem, title: b.title, note: all ? null : note && note.text, noteW: b.w * s,
          boxStyle: { width: b.w * s, height: b.h * s },
          node: h('div', { className: 'rv-scale', style: { width: b.w, height: b.h, transform: 'scale(' + s + ')' } }, h(BoardContent, { file: f })) });
      });
    } else if (kind === 'components') {
      Object.keys(PREVIEWS).forEach(function (name) {
        var pv = PREVIEWS[name], w = /tb-stage-col/.test(pv.cls) ? 390 : 640, s = Math.min(1, avail / w);
        items.push({ item: 'comp:' + name, title: name, group: pv.group, boxStyle: { width: w * s, minHeight: pv.height * s },
          node: h(Guard, null, h('div', { className: pv.cls, style: { minHeight: pv.height, width: w, boxSizing: 'border-box', zoom: s } }, pv.render(T, h, F))) });
      });
    } else if (kind === 'notes' && notes) {
      notes.forEach(function (n) { items.push({ item: 'note:' + n.id, title: n.title, boxStyle: { width: Math.min(760, avail) }, node: h('div', { className: 'rv-prose', dangerouslySetInnerHTML: { __html: n.html } }) }); });
    }
    var here = {}; items.forEach(function (it) { if (!it.head) here[it.item] = it.title; });
    var threads = roots.filter(function (t) { return t.item in here; }).map(function (t) { return Object.assign({ where: here[t.item] }, t); });
    var shown = threads.filter(function (t) { return showDone[0] || !t.resolved; });
    var openCount = function (pred) { return roots.filter(function (t) { return !t.resolved && pred(t); }).length; };
    var pageOf = {}; canvas.order.forEach(function (f) { pageOf['board:' + f.replace(/\.dc\.html$/, '')] = canvas.boards[f].page; });

    function focusThread(tid) {
      focus[1](tid); draft[1](null); if (tid == null) return;
      var t = roots.filter(function (r) { return r.id === tid; })[0]; if (!t) return;
      var el = document.getElementById('s-' + t.item.replace(/[^\w-]/g, '_')); if (el) el.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      var card = document.getElementById('t-' + tid); if (card && !small) card.scrollIntoView({ block: 'nearest' });
    }
    function send(body, name) { if (name !== me[0]) { me[1](name); store('rv-name', name); } body.author = name; return api('api/comments', body).then(refresh); }

    var nav = [{ id: 'all', name: 'All screens', n: 0 }].concat(canvas.pages).map(function (pg) { return pg.id === 'all' ? pg : { id: 'page:' + pg.id, name: pg.name, n: openCount(function (t) { return pageOf[t.item] === pg.id; }) }; })
      .concat([{ id: 'components', name: 'Components', n: openCount(function (t) { return /^comp:/.test(t.item); }), gap: true },
               { id: 'notes', name: 'Notes', n: openCount(function (t) { return /^note:/.test(t.item); }) }]);

    return h('div', { className: 'rv-app' + (commenting[0] ? ' is-commenting' : '') },
      h('nav', { className: 'rv-nav' },
        h('div', { className: 'rv-brand' }, h(T.Logo, { variant: 'wordmark' })),
        nav.map(function (n) { return h('a', { key: n.id, href: '#/' + n.id, className: (view[0] === n.id ? 'is-on' : '') + (n.gap ? ' has-gap' : '') }, h('span', null, n.name), n.n ? h('em', null, n.n) : null); }),
        h('a', { href: 'originals/', target: '_blank', rel: 'noopener', className: 'has-gap' }, h('span', null, 'First sketches'), h(T.Icon, { name: 'link', size: 14 }))),
      h('main', { className: 'rv-main' },
        h('div', { className: 'rv-bar tb-glass' },
          h(T.Button, { variant: commenting[0] ? 'primary' : 'secondary', size: 'sm', icon: 'chat', onClick: function () { commenting[1](!commenting[0]); draft[1](null); } }, commenting[0] ? 'Click where you mean' : 'Comment'),
          kind === 'page' ? h('span', { className: 'rv-zoom' },
            h(T.Button, { variant: 'ghost', size: 'sm', iconOnly: true, icon: 'minus', 'aria-label': 'Smaller', onClick: function () { zoom[1](Math.max(0.4, Math.round((zoom[0] - 0.1) * 10) / 10)); } }),
            h('span', null, Math.round(zoom[0] * 100) + '%'),
            h(T.Button, { variant: 'ghost', size: 'sm', iconOnly: true, icon: 'plus', 'aria-label': 'Larger', onClick: function () { zoom[1](Math.min(1, Math.round((zoom[0] + 0.1) * 10) / 10)); } })) : null),
        h('div', { className: 'rv-flow rv-flow-' + kind },
          items.length ? items.map(function (it) {
            if (it.head) return h('h2', { key: it.item, className: 'rv-head' }, h('a', { href: '#/page:' + it.item.slice(5) }, it.head));
            var mine = threads.filter(function (t) { return t.item === it.item && (showDone[0] || !t.resolved); });
            return h(Surface, { key: it.item, item: it.item, title: it.title, boxStyle: it.boxStyle, note: it.note, threads: mine, commenting: commenting[0], draft: draft[0], focus: focus[0],
              active: draft[0] && draft[0].item === it.item, onPlace: function (d) { draft[1](d); focus[1](null); }, onFocus: focusThread }, it.node);
          }) : h('p', { className: 'rv-empty' }, kind === 'notes' && !notes ? 'Loading' : 'Nothing here'))),
      h('aside', { className: 'rv-panel' },
        h('header', null, h('h2', null, 'Comments'),
          h('label', { className: 'rv-toggle' }, h('input', { type: 'checkbox', checked: showDone[0], onChange: function (e) { showDone[1](e.target.checked); } }), 'Resolved')),
        draft[0] ? h('div', { className: 'rv-new' },
          h('div', { className: 'rv-where' }, draft[0].title, draft[0].x == null ? ' · whole thing' : ''),
          h(Composer, { me: me[0], autoFocus: true, focusKey: draft[0].item + draft[0].x + draft[0].y, placeholder: 'What should change?', label: 'Comment', onCancel: function () { draft[1](null); },
            onSend: function (text, name) { var d = draft[0]; return send({ item: d.item, x: d.x, y: d.y, target: d.target, text: text }, name).then(function () { draft[1](null); }); } })) : null,
        shown.length ? shown.map(function (t) {
          return h(Thread, { key: t.id, thread: t, me: me[0], focus: focus[0] === t.id, onFocus: focusThread,
            onReply: function (tid, text, name) { return send({ parent: tid, text: text }, name); },
            onResolve: function (tid, done) { api('api/resolve', { id: tid, resolved: done, author: me[0] }).then(refresh); } });
        }) : (draft[0] ? null : h('p', { className: 'rv-empty' }, 'Press Comment, then click the spot you mean.'))));
  }

  ReactDOM.createRoot(document.getElementById('app')).render(h(App));
})();
