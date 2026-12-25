# Writes the conversation tab data (polish/data/talk.txt) into polish/index.html.
# Run: python3 polish/tools/talk.py
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parents[1]
sections = []
for line in (root / 'data/talk.txt').read_text().splitlines():
    if not line.strip():
        continue
    if line.startswith('#'):
        sid, ko, en = line[1:].split('|')
        sections.append(dict(id=sid, ko=ko, en=en, l=[]))
    else:
        r = [x.replace('**', '') for x in line.split('|')]
        assert len(r) == 6 and r[0] in 'YM', line
        sections[-1]['l'].append(r)
page = root / 'index.html'
s = page.read_text()
new = 'const TALK=' + json.dumps(sections, ensure_ascii=False, separators=(',', ':')) + ';'
s, n = re.subn(r'^const TALK=.*$', lambda m: new, s, flags=re.M)
assert n == 1
page.write_text(s)
print('talk lines', sum(len(x['l']) for x in sections))
