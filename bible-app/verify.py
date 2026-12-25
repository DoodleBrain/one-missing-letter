#!/usr/bin/env python3
"""Checks data.js independently of build.py's lists. usage: python3 verify.py [cache-dir]"""
import json, os, re, sys, web
here = os.path.dirname(os.path.abspath(__file__))
cache = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, '.web-cache')
D = json.loads(open(os.path.join(here, 'data.js'), encoding='utf-8').read().split('const DATA=', 1)[1].rstrip(';\n'))
items = [(m, x) for m in 'wps' for x in D[m]] + [('y', p) for y in D['y'] for p in y['parts']]
bad = []
for m, x in items:
    v, k = web.text(x['r'], cache), x['k']
    if x['v'] != v: bad.append(('verse', x['r']))
    if not (re.search(rf'\b{k}\b', v, re.I) if m == 'w' else k in v): bad.append(('quote', x['r'], k))
    if not re.search('[가-힣]', x['ko']) or re.search('[A-Za-z]', x['ko']): bad.append(('ko', k, x['ko']))
    if not x['pl'].strip() or re.search('[가-힣]', x['pl']): bad.append(('pl', k, x['pl']))
    if m != 'w' and (k.count('“') != k.count('”')): bad.append(('quote mark', x['r'], k))
print(len(items), 'entries checked,', len(bad), 'problems')
for b in bad: print(*b)
sys.exit(1 if bad else 0)
