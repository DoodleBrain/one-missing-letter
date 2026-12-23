# Flags words that a frequency list does not know (likely typos). Run: python lingua/check.py  (needs: pip install wordfreq)
import pathlib, re
from wordfreq import zipf_frequency
d = pathlib.Path(__file__).parent
for lang in ('es', 'el'):
    bad = set()
    for line in (d / f'{lang}.tsv').read_text().splitlines():
        if line and not line.startswith('#'):
            bad |= {w for w in re.findall(r'[^\W\d_]+', line.split('|')[0]) if zipf_frequency(w.lower(), lang) == 0}
    print(lang, 'unknown words:', sorted(bad))
