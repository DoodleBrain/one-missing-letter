# Puts polish/data/cases.txt into polish/index.html as `const CASES=...;`.  Run: python3 polish/tools/cases.py
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parents[1]
html = (root / 'index.html').read_text()
def const(name):
    return json.loads(re.search(rf'^const {name}=(\{{.*\}});$', html, re.M).group(1))
known = {p for v in const('PHR').values() for p, *_ in v} | {p for v in const('SENT').values() for p, *_ in v}
out, bad = {}, []
for line in (root / 'data/cases.txt').read_text().splitlines():
    if not line or line.startswith('#'):
        continue
    phrase, items = line.split('~')
    rows = [i.split(':') for i in items.split(';')]
    words = re.findall(r'\w+', phrase)
    if phrase not in known:
        bad.append('unknown phrase: ' + phrase)
    for r in rows:
        if len(r) not in (5, 6) or r[0] not in words or not re.fullmatch(r'[NGDAILV]p?|-', r[2]) or r[3] not in 'pvnajsqxtif':
            bad.append(f'{phrase}: {r}')
    out[phrase] = rows
if bad:
    raise SystemExit('\n'.join(bad))
line = 'const CASES=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';'
if '\nconst CASES=' in html:
    html = re.sub(r'^const CASES=.*;$', lambda m: line, html, flags=re.M)
else:
    html = html.replace('\nconst ALPHA=', '\n' + line + '\nconst ALPHA=', 1)
(root / 'index.html').write_text(html)
print(len(out), 'annotated;', len(known - set(out)), 'phrases/sentences without notes')
