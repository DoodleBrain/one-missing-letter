import pathlib
d=pathlib.Path(__file__).parent
words=(d/'words.txt').read_text().strip()
assert '`' not in words
(d/'index.html').write_text((d/'template.html').read_text().replace('/*WORDS*/',words))
