#!/usr/bin/env python3
"""Writes sitemap.xml and map/index.html from the list below. Run after adding a page."""
import html, pathlib, subprocess, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://doodlebrain.github.io/one-missing-letter/'
# (heading, language of the heading, [(path, link text)])
GROUPS = [
    ('한국어 사용자', 'ko', [('polish/', '폴란드어'), ('mock-test/', '폴란드어 모의고사'),
        ('italian-for-korean/', '이탈리아어'), ('spanish-for-korean/', '스페인어'),
        ('greek-for-korean/', '그리스어'), ('german-for-korean/', '독일어'), ('hanja/', '한자 1800자')]),
    ('For English speakers', 'en', [('polish/', 'Polish'), ('mock-test/', 'Polish mock test'),
        ('korean-for-english/', 'Korean'), ('italian-for-english/', 'Italian'), ('spanish-for-english/', 'Spanish')]),
    ('Dla Polaków', 'pl', [('korean-for-polish/', 'Koreański'), ('italian-for-polish/', 'Włoski')]),
    ('Для русскоязычных', 'ru', [('korean-for-russian/', 'Корейский')]),
    ('Pour les francophones', 'fr', [('korean-for-french/', 'Coréen')]),
    ('About', 'en', [('', 'Main page · 메인'), ('map/', 'All pages · 전체 메뉴'), ('privacy/', 'Privacy · 개인정보처리방침')]),
]

def lastmod(path):
    f = path + 'index.html'
    git = lambda *a: subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    today = datetime.date.today().isoformat()
    return today if git('status', '--porcelain', '--', f) else git('log', '-1', '--format=%cs', '--', f) or today

def build():
    items = []
    for name, lang, links in GROUPS:
        li = ''.join(f'<li><a href="../{p}">{html.escape(t)}</a></li>' for p, t in links)
        items.append(f'<section lang="{lang}"><h2>{html.escape(name)}</h2><ul>{li}</ul></section>')
    (ROOT / 'map').mkdir(exist_ok=True)
    (ROOT / 'map/index.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>All pages · Your Vocabulary: One Missing Letter</title>
<meta name="description" content="Every page of Your Vocabulary: One Missing Letter, grouped by the language you speak.">
<link rel="canonical" href="{SITE}map/">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<style>:root{{color-scheme:light dark}}body{{max-width:720px;margin:0 auto;padding:12px 16px 32px;font:16px/1.4 system-ui,'Noto Sans KR',sans-serif}}
h1{{font-size:22px}}h2{{font-size:16px;margin:18px 0 8px}}ul{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:8px}}
section a{{display:flex;align-items:center;min-height:48px;padding:0 12px;border:1px solid #8886;border-radius:10px;color:inherit;text-decoration:none}}</style>
</head>
<body>
<main>
<h1>All pages · 전체 메뉴</h1>
{chr(10).join(items)}
</main>
<script src="../srs.js"></script>
</body>
</html>
''', encoding='utf-8')
    paths = list(dict.fromkeys(p for _, _, links in GROUPS for p, _ in links))
    paths.sort(key=lambda p: p != '')
    urls = '\n'.join(f'  <url><loc>{SITE}{p}</loc><lastmod>{lastmod(p)}</lastmod></url>' for p in paths)
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n', encoding='utf-8')
    print(len(paths), 'pages')

build()
