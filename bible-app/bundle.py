#!/usr/bin/env python3
"""One self-contained HTML file (for sharing). usage: python3 bundle.py out.html"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
read = lambda n: open(os.path.join(here, n), encoding='utf-8').read()
html = read('index.html').replace('<title></title>', '<title>Lumen Words</title>')
for n in ('name.js', 'data.js', 'app.js'):
    html = html.replace(f'<script src="{n}"></script>', '<script>\n' + read(n).replace('</', '<\\/') + '</script>')
with open(sys.argv[1], 'w', encoding='utf-8') as f:
    f.write(html)
