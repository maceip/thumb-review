#!/usr/bin/env python3
"""Rebuild public/ assets from the design sources.
Usage: python3 tools/build.py [DS_DIR] [CANVAS_DIR] [SKETCHES_DIR] [REACT_NODE_MODULES]
Defaults point at source/ inside this repo."""
import json, os, re, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
arg = lambda i, d: sys.argv[i] if len(sys.argv) > i else d
DS = arg(1, ROOT + '/source/ds/project'); CV = arg(2, ROOT + '/source/canvas/project')
SK = arg(3, ROOT + '/source/originals'); NM = arg(4, '')
PUB = ROOT + '/public'

def fresh(p):
    shutil.rmtree(p, ignore_errors=True); os.makedirs(p)

# 1. Thumb: tokens, fonts, component bundle
fresh(PUB + '/thumb'); os.makedirs(PUB + '/thumb/components')
shutil.copy(DS + '/tokens.css', PUB + '/thumb/'); shutil.copytree(DS + '/fonts', PUB + '/thumb/fonts')
for f in ('bundle.css', 'bundle.js'): shutil.copy(f'{DS}/components/{f}', PUB + '/thumb/components/')

# 2. Boards: every artboard plus the canvas index
fresh(PUB + '/boards')
canvas = json.load(open(CV + '/canvas.json'))
for f in canvas['order']: shutil.copy(f'{CV}/{f}', PUB + '/boards/')
json.dump({k: canvas[k] for k in ('title', 'pages', 'boards', 'order', 'notes')}, open(PUB + '/boards/canvas.json', 'w'))

# 3. Component previews as render functions
out = []
for name in sorted(os.listdir(DS + '/components')):
    p = f'{DS}/components/{name}/preview.html'
    if not os.path.isfile(p) or name == 'Cover': continue
    s = open(p).read()
    card = re.search(r'@dsCard group="([^"]*)" height=(\d+)', s); cls = re.search(r'<div id="root" class="([^"]*)"', s)
    body = re.search(r"render\(h\(F, null,\n(.*)\n  \)\);", s, re.S)
    if not (card and cls and body): print('skipped preview', name); continue
    out.append(f'  {json.dumps(name)}: {{group: {json.dumps(card.group(1))}, height: {card.group(2)}, cls: {json.dumps(cls.group(1))}, render: function (T, h, F) {{ return h(F, null,\n{body.group(1)}\n  ); }}}}')
open(PUB + '/previews.js', 'w').write('window.THUMB_PREVIEWS = {\n' + ',\n'.join(out) + '\n};\n')

# 4. First-round sketches, as their own static page
if os.path.isdir(SK):
    shutil.rmtree(PUB + '/originals', ignore_errors=True); shutil.copytree(SK, PUB + '/originals')

# 5. React (vendored so the site has no outside dependency)
if NM:
    os.makedirs(PUB + '/vendor', exist_ok=True)
    shutil.copy(NM + '/react/umd/react.production.min.js', PUB + '/vendor/'); shutil.copy(NM + '/react-dom/umd/react-dom.production.min.js', PUB + '/vendor/')
print('boards', len(canvas['order']), 'previews', len(out))
