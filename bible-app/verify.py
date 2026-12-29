#!/usr/bin/env python3
"""Checks data.js independently of build.py's lists. usage: python3 verify.py [cache-dir]"""
import json, os, re, sys, web
here = os.path.dirname(os.path.abspath(__file__))
cache = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, '.web-cache')
line = {l.split('=', 1)[0]: l.split('=', 1)[1].rstrip(';') for l in open(os.path.join(here, 'data.js'), encoding='utf-8').read().split('\n') if l.startswith('const ')}
D, V = json.loads(line['const DATA']), json.loads(line['const VERSES'])
for a in (D, D['kr']):
    for m in 'wpsy':
        for x in a[m]:
            for y in x.get('parts', [x]):
                y.update({'v': y.get('en', y['k'])} if 'q' in y else V[y['r']])
items = [(m, x) for m in 'wps' for x in D[m]] + [('y', p) for y in D['y'] for p in y['parts']]
bad = []
SRC = {f"{x['book']}, {x['year']}": '' for x in json.load(open(os.path.join(here, 'prayer_sources.json'), encoding='utf-8')).values()}
for x in json.load(open(os.path.join(here, 'prayer_sources.json'), encoding='utf-8')).values():
    SRC[f"{x['book']}, {x['year']}"] += x['excerpt']
flat = lambda t: re.sub(r'\s+', '', t).lower()
def source(x):
    return x['v'] if 'q' in x and flat(x['v']) in flat(SRC[x['r']]) else '' if 'q' in x else web.text(x['r'], cache)
same = lambda a, b: a == b or (a in b and set(b.replace(a, '')) <= set('“”‘’ '))
for m, x in items:
    v, k = source(x), x['k']
    if not same(x['v'], v): bad.append(('verse', x['r']))
    if not (re.search(rf'\b{k}\b', v, re.I) if m == 'w' else k in v): bad.append(('quote', x['r'], k))
    if not re.search('[가-힣]', x['ko']) or re.search('[A-Za-z]', x['ko']): bad.append(('ko', k, x['ko']))
    if not x['pl'].strip() or re.search('[가-힣]', x['pl']): bad.append(('pl', k, x['pl']))
    if m != 'w' and (k.count('“') != k.count('”')): bad.append(('quote mark', x['r'], k))
for _, x in items:
    for f in ('ko', 'pl', 'vko', 'vpl'):
        t = x.get(f, '')
        if t.count('“') + t.count('„') != t.count('”'): bad.append(('quote mark', f, x['r'], t))
en = {m: {x['k'] for x in D[m]} for m in 'wps'}
en['s'] |= {p['k'] for y in D['y'] for p in y['parts']}
for m in 'wps':
    for x in D[m]:
        if not x['vpl'] or re.search('[가-힣]', x['vpl']): bad.append(('verse pl', x['r']))
        if not re.search('[가-힣]', x['vko']) or re.search('[A-Za-z]', x['vko']): bad.append(('verse ko', x['r']))
kr = [(m, x) for m in 'wps' for x in D['kr'][m]] + [('s', p) for y in D['kr']['y'] for p in y['parts']]
for m, x in kr:
    if any(e not in en[m] for e in x['en'].split(' / ')): bad.append(('kr english', x['r'], x['en']))
    if not same(x['v'], source(x)): bad.append(('kr verse', x['r']))
    if not re.search('[가-힣]', x['k']) or re.search('[A-Za-z]', x['k']): bad.append(('kr korean', x['k']))
    if re.search('[가-힣]', x['rom']) or not x['rom']: bad.append(('kr rom', x['k']))
items += kr
keys = {m + ':' + x['k'] for m in 'wpsy' for x in D[m]} | {'kr:' + m + ':' + x['k'] for m in 'wpsy' for x in D['kr'][m]}
for a, b in D['renamed'].items():
    if b not in keys or a in keys: bad.append(('renamed', a, b))
print(len(items), 'entries checked,', len(bad), 'problems')
for b in bad: print(*b)
sys.exit(1 if bad else 0)
