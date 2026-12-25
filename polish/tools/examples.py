#!/usr/bin/env python3
"""Example sentence for each phrase: one everyday spoken sentence.

  examples.py   check polish/data/examples.txt and write it into polish/index.html (const EX)

One line per phrase:  phrase|Polish sentence|Korean|English
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / 'index.html'


def const(page, name):
    return json.loads(re.search(rf'^const {name}=(.*?);?$', page, re.M)[1])


page = PAGE.read_text(encoding='utf-8')
levels, phrases = const(page, 'LV'), const(page, 'PHR')
known = {p[0] for l in levels.values() for w in l for p in phrases.get(w[0], [])}
ex, bad = {}, []
for n, line in enumerate((ROOT / 'data/examples.txt').read_text(encoding='utf-8').splitlines(), 1):
    if not line.strip() or line.startswith('#'):
        continue
    f = [x.strip() for x in line.split('|')]
    if len(f) != 4 or not all(f):
        bad.append(f'{n}: needs 4 parts: {line}')
    elif f[0] not in known:
        bad.append(f'{n}: no such phrase: {f[0]}')
    elif f[0] in ex:
        bad.append(f'{n}: twice: {f[0]}')
    elif not re.search('[가-힣]', f[2]) or f[1][-1] not in '.!?':
        bad.append(f'{n}: check the Korean or the full stop: {line}')
    else:
        ex[f[0]] = f[1:]
if bad:
    sys.exit('\n'.join(bad))
new = 'const EX=' + json.dumps(ex, ensure_ascii=False, separators=(',', ':')) + ';'
page, n = re.subn(r'^const EX=.*$', lambda m: new, page, flags=re.M)
assert n == 1
PAGE.write_text(page, encoding='utf-8')
print('examples', len(ex), 'of', len(known), 'phrases')
for l, words in levels.items():
    ps = {p[0] for w in words for p in phrases.get(w[0], [])}
    print(l, len(ps & ex.keys()), '/', len(ps))
