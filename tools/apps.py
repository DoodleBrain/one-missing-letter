#!/usr/bin/env python3
"""Keep every list of apps in step with apps.json (the registry).

  python3 tools/apps.py         check only; exit 1 if anything is out of step
  python3 tools/apps.py --fix   run all builds, then sync landing-page word counts and sitemap.xml
"""
import datetime, json, pathlib, re, subprocess, sys

root = pathlib.Path(__file__).resolve().parent.parent
reg = json.loads((root / 'apps.json').read_text())
FIX = '--fix' in sys.argv
# apps whose word count is printed on the landing page
COUNTED = ['korean', 'italian']


def count(tsv):
    """Data rows: not blank, not a comment or level header."""
    return sum(1 for l in (root / tsv).read_text().splitlines() if l.strip() and not l.startswith('#'))


def words(n, lang):
    """'n words' with the right plural form."""
    if lang == 'ko':
        return f'단어 {n}개'
    if lang == 'ru':
        f = 'слово' if n % 10 == 1 and n % 100 != 11 else 'слова' if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else 'слов'
    elif lang == 'pl':
        f = 'słowo' if n == 1 else 'słowa' if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else 'słów'
    else:
        f = {'en': 'words', 'fr': 'mots'}[lang]
    return f'{n} {f}'


if FIX:
    for script in dict.fromkeys(a['build'] for a in reg['apps'] if a['build']):
        subprocess.run([sys.executable, str(root / script)], check=True, cwd=root)

problems = []
pages = [(a, p) for a in reg['apps'] for p in a['pages']]
landing = (root / 'index.html').read_text()
sw = (root / 'sw.js').read_text()
sitemap = (root / 'sitemap.xml').read_text()

# 1. word counts on the landing page
COUNT_RE = re.compile(r'단어 \d+개|\d+ (?:words|mots|слов[оа]?|słów|słowa|słowo)')
out = []
for line in landing.split('\n'):
    native = re.match(r'\s*(en|ko|ru|pl|fr):\[\[', line)
    if native:
        for a in reg['apps']:
            if a['id'] not in COUNTED:
                continue
            for p in a['pages']:
                entry = re.compile(r"\[[^\[\]]*'" + re.escape(p['path']) + r"/'\]")
                line = entry.sub(lambda m: COUNT_RE.sub(words(count(a['data']), native[1]), m[0]), line)
    out.append(line)
synced = '\n'.join(out)
if synced != landing:
    if FIX:
        (root / 'index.html').write_text(synced)
        landing = synced
        print('synced word counts in index.html')
    else:
        problems.append('index.html: word counts differ from the data files (run --fix)')

# 2. sitemap
missing = [p['path'] for _, p in pages if f"<loc>{reg['base']}{p['path']}/</loc>" not in sitemap]
if missing and FIX:
    today = datetime.date.today().isoformat()
    add = ''.join(f"<url><loc>{reg['base']}{m}/</loc><lastmod>{today}</lastmod></url>\n" for m in missing)
    (root / 'sitemap.xml').write_text(sitemap.replace('</urlset>', add + '</urlset>'))
    print('added to sitemap.xml:', ', '.join(missing))
elif missing:
    problems.append('sitemap.xml: missing ' + ', '.join(missing))

# 3. things a person has to edit: report only
for a, p in pages:
    path = p['path']
    if not (root / path / 'index.html').is_file():
        problems.append(f'{path}: page not built')
    if f"{path}/" not in landing:
        problems.append(f'{path}: not linked from the landing page')
    # sw.js builds some paths from a template such as `korean-for-${x}/`
    head, _, tail = path.rpartition('-for-')
    in_sw = f"'{path}/'" in sw or (head and f'`{head}-for-${{x}}/`' in sw and f"'{tail}'" in sw)
    if not in_sw:
        problems.append(f'{path}: not in sw.js FILES (offline)')

print('\n'.join(problems) if problems else f"OK: {len(reg['apps'])} apps, {len(pages)} pages")
sys.exit(1 if problems else 0)
