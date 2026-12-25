# Builds the claude.ai artifact copy of the Polish app (no site-only links, stats or feedback widget).
# Run: python3 polish/tools/artifact.py [source.html] out.html
import pathlib, re, sys
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 2 else pathlib.Path(__file__).resolve().parents[1] / 'index.html')
s = src.read_text()
s = re.sub(r'<title>.*?</title>', '<title>Your Vocabulary: One Missing Letter</title>\n<meta name="claude:search" content="Polish vocabulary game with an English or Korean interface: pick the missing letter of a Polish word, A1 to C2. Words, common phrases and sentences with case and ending explanations, a grammar tab, and a study log. 폴란드어 단어, 구문, 문장, 격 설명.">', s, count=1)
s = re.sub(r'<meta (name="(description|keywords|twitter:card)"|property="og:)[^>]*>\n', '', s)
s = re.sub(r'<link rel="(canonical|icon|apple-touch-icon|manifest)"[^>]*>\n', '', s)
s = re.sub(r'<script type="application/ld\+json">.*?</script>\n', '', s, flags=re.S)
s = re.sub(r'<p class="note" style="text-align:center"><a href="\.\./".*?</p>\n', '', s, flags=re.S)
s = re.sub(r'<section class="about">.*?</section>\n', '', s, flags=re.S)
s = re.sub(r'<script src="\.\./voc\.js"[^>]*></script>\n', '', s)
s = re.sub(r'<script data-goatcounter[^>]*></script>\n', '', s)
srs = pathlib.Path(__file__).resolve().parents[2] / 'srs.js'
assert '<script src="../srs.js"></script>' in s
s = s.replace('<script src="../srs.js"></script>', '<script>\n' + srs.read_text() + '</script>')
left = [x for x in ('../', 'goatcounter', 'voc.js') if x in s]
if left:
    raise SystemExit(f'site-only parts left: {left}')
pathlib.Path(sys.argv[-1]).write_text(s)
print('wrote', sys.argv[-1], len(s))
