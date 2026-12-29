#!/usr/bin/env python3
"""Rewrites renamed.tsv: compares data.js with every committed version, so that study records saved under
an older text move to today's text. Run after changing texts, then build.py again. Stops if one would be lost."""
import json, os, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
load = lambda t: json.loads(t.split('const DATA=', 1)[1].split(';\n')[0].rstrip(';\n'))
git = lambda *a: subprocess.run(['git', *a], capture_output=True, text=True, check=True).stdout
bare = lambda t: ''.join(c for c in t if c.isalnum())
now, ren, lost = load(open('data.js', encoding='utf-8').read()), {}, []
def each(d, kr):
    return [(m, x) for m in 'wpsy' for x in (d['kr'] if kr else d)[m]]
for commit in git('log', '--format=%h', '--', 'data.js').split():
    old = load(git('show', commit + ':./data.js'))
    for kr in (False, True):
        if kr and 'kr' not in old:
            continue
        p, cur, refs = 'kr:' if kr else '', {}, {}
        for m, x in each(now, kr):
            for e in x['en'].split(' / ') if kr else [x['k']]:
                cur[m, bare(e)] = x['k']
            refs.setdefault((m, x.get('r')), []).append(x['k'])
        have = {(m, x['k']) for m, x in each(now, kr)}
        for m, x in each(old, kr):
            if (m, x['k']) not in have:
                to = cur.get((m, bare(x['en'].split(' / ')[0] if kr else x['k'])))
                if not to and len(refs.get((m, x.get('r')), [])) == 1:  # the only text of that verse
                    to = refs[m, x['r']][0]
                if to: ren[f"{p}{m}:{x['k']}"] = f'{p}{m}:{to}'
                else: lost.append(f"{p}{m}:{x['k']}")
if lost:
    sys.exit('no new text for: ' + '; '.join(lost))
with open('renamed.tsv', 'w', encoding='utf-8') as f:
    f.writelines(f'{a}|{b}\n' for a, b in ren.items())
print(len(ren), 'renamed')
