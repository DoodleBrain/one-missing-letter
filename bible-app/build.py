#!/usr/bin/env python3
"""Builds data.js from the *.tsv / prayers.txt lists. All English verse text comes from the downloaded
World English Bible (Catholic edition); a quotation that is not found word for word stops the build.
usage: python3 build.py [cache-dir]   (--check: only verify that data.js is up to date)"""
import json, math, os, re, sys, rom, web
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if a != '--check']
CACHE = args[0] if args else os.path.join(HERE, '.web-cache')
bad = []

def rows(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return [l.rstrip('\n').split('|') for l in f if l.strip()]

def trim(s):
    s = s.strip()
    for o, c in (('“', '”'), ('„', '”'), ('‘', '’')):
        if s.startswith(o) and s.count(c) < s.count(o):
            s = s[1:]
        if o == '“' and '„' not in s and s.endswith(c) and s.count(o) < s.count(c):
            s = s[:-1]
    return s

def quote(ref, part):
    if part not in web.text(ref, CACHE):
        bad.append(f'{ref}: "{part}" not in: {web.text(ref, CACHE)}')

data = dict(w=[], p=[], s=[], y=[])
for word, ref, ko, pl in rows('words.tsv'):
    v = web.text(ref, CACHE)
    if not re.search(rf'\b{word}\b', v, re.I):
        bad.append(f'{ref}: word "{word}" not in: {v}')
    data['w'].append(dict(k=word, r=ref, v=trim(v), ko=ko, pl=pl))
for mode, name in (('p', 'phrases.tsv'), ('s', 'sentences.tsv')):
    for ref, en, ko, pl in rows(name):
        en = trim(en)
        quote(ref, en)
        data[mode].append(dict(k=en, r=ref, v=trim(web.text(ref, CACHE)), ko=trim(ko), pl=trim(pl)))
for row in rows('prayers.txt'):
    if row[0].startswith('# '):
        data['y'].append(dict(k=row[0][2:], ko=row[1], pl=row[2], parts=[]))
        continue
    ref, start, ko, pl = row
    v = web.text(ref, CACHE)
    if start:
        v = v[v.index(start):]
    v = v.strip('“”‘’ ')  # only the dialogue quotation marks around the prayer
    quote(ref, v)
    data['y'][-1]['parts'].append(dict(k=trim(v), r=ref, v=trim(web.text(ref, CACHE)), ko=trim(ko), pl=trim(pl)))
# prayers from old public-domain books: every line must stand in the excerpt taken from the source page
SRC = json.load(open(os.path.join(HERE, 'prayer_sources.json'), encoding='utf-8'))
flat = lambda t: re.sub(r'\s+', '', t).lower()  # line breaks and decorative capitals of the page do not count
for row in rows('prayers_other.txt'):
    if row[0].startswith('# '):
        src = SRC[row[3]]
        data['y'].append(dict(k=row[0][2:], ko=row[1], pl=row[2], src=src['url'], parts=[]))
        continue
    if flat(row[0]) not in flat(src['excerpt']):
        bad.append(f'{src["book"]}: "{row[0]}" not in: {src["excerpt"]}')
    data['y'][-1]['parts'].append(dict(k=row[0], r=f'{src["book"]}, {src["year"]}', q=1, ko=row[1], pl=row[2]))
for mode, items in list(data.items()):
    keys = [x['k'] for x in items]
    bad += [f'duplicate in {mode}: {k}' for k in set(keys) if keys.count(k) > 1]
# vko, vpl: plain translations of the whole verse shown with a word, phrase or sentence
for lang in ('ko', 'pl'):
    V = dict(rows(f'verses_{lang}.tsv'))
    for x in data['w'] + data['p'] + data['s']:
        t = trim(V.get(x['r'], ''))
        if not t:
            bad.append(f'no {lang} for verse {x["r"]}')
        if t.count('“') + t.count('„') > t.count('”'):  # the speech goes on in the next verse
            t += '”'
        x['v' + lang] = t

# kr: the same entries the other way round, for English speakers learning Korean.
# The Korean is this app's own plain translation (the ko column); the English is the WEB quotation.
FIX = {'season': '계절', 'well': '우물'}

def korean(mode, items):
    out = {}
    for x in items:
        k = FIX.get(x['k'], x['ko'].split(',')[0].strip() if mode == 'w' else x['ko'])
        if k in out:
            out[k]['en'] += ' / ' + x['k']
        else:
            out[k] = dict(k=k, en=x['k'], rom=rom.text(k), r=x['r'], **{f: x[f] for f in ('v', 'vko', 'q') if f in x})
    return list(out.values())

data['kr'] = {m: korean(m, data[m]) for m in 'wps'}
data['kr']['y'] = [dict(k=y['ko'], en=y['k'], **({'src': y['src']} if 'src' in y else {}), parts=korean('s', y['parts'])) for y in data['y']]
# x[word] = per letter position, other letters that give another Bible word (never offered as wrong choices)
count = Counter()
for v in web.verses(CACHE).values():
    count.update(re.findall(r'[a-z]+', v.lower()))
vocab = set(count)
# d: difficulty for the three levels. Rare words in the WEB count as harder, then length
# (an estimate, not an exam list).
def rare(text):
    r = sorted((-math.log(count[w] + 1) for w in re.findall(r'[a-z]+', text.lower())), reverse=True)[:3]
    return sum(r) / len(r)
for m in 'wpsy':
    for x in data[m]:
        x['d'] = round(sum(len(p['k']) for p in x['parts']) if m == 'y' else rare(x['k']) + len(x['k']) / 25, 2)
    for x in data['kr'][m]:
        x['d'] = round(sum(len(p['k']) for p in x['parts']) if m == 'y' else rare(x['en']) + len(x['k']) / (2 if m == 'w' else 12), 2)
data['x'] = {}
texts = [x['k'] for m in 'wps' for x in data[m]] + [p['k'] for y in data['y'] for p in y['parts']]
for t in sorted({w for s in texts for w in re.findall(r'[a-z]+', s.lower())}):
    alt = {i: ''.join(c for c in 'abcdefghijklmnopqrstuvwxyz' if c != t[i] and t[:i] + c + t[i + 1:] in vocab)
           for i in range(len(t))}
    alt = {i: a for i, a in alt.items() if a}
    if alt:
        data['x'][t] = alt
if bad:
    sys.exit('\n'.join(bad))
# old study-record keys -> today's keys, so that a changed text keeps its record (add a line for every change)
data['renamed'] = dict(rows('renamed.tsv'))
# each verse is stored once; the last line of data.js puts it back on the items
verses = {}
def lift(items):
    for x in items:
        lift(x.get('parts', []))
        if 'r' in x and 'q' not in x:
            verses.setdefault(x['r'], {}).update({f: x.pop(f) for f in ('v', 'vko', 'vpl') if f in x})
for a in (data, data['kr']):
    for m in 'wpsy':
        lift(a[m])
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
out = ('// generated by build.py — do not edit\nconst VERSES=' + js(verses) + ';\nconst DATA=' + js(data) + ';\n'
       "for(const a of [DATA,DATA.kr])for(const m of 'wpsy')for(const x of a[m])for(const y of x.parts||[x])y.q?y.v=y.en||y.k:Object.assign(y,VERSES[y.r]);\n")
path = os.path.join(HERE, 'data.js')
if '--check' in sys.argv:
    with open(path, encoding='utf-8') as f:
        if f.read() != out:
            sys.exit('data.js does not match the lists and the source text')
else:
    with open(path, 'w', encoding='utf-8') as f:
        f.write(out)
print('OK', {m: len(data[m]) for m in 'wpsy'}, 'Korean', {m: len(data['kr'][m]) for m in 'wpsy'})
