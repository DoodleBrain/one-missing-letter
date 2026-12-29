"""Verse text of the World English Bible, Catholic edition, from ebible.org (public domain)."""
import io, os, re, urllib.request, zipfile

URL = 'https://ebible.org/Scriptures/eng-web-c_vpl.zip'
FILE = 'eng-web-c_vpl.txt'
CODE = {'Gen': 'GEN', 'Exod': 'EXO', 'Lev': 'LEV', 'Num': 'NUM', 'Deut': 'DEU', 'Josh': 'JOS', 'Ruth': 'RUT', 'Ps': 'PSA',
    'Prov': 'PRO', 'Eccl': 'ECC', 'Isa': 'ISA', 'Jer': 'JER', 'Lam': 'LAM', 'Mic': 'MIC', 'Matt': 'MAT', 'Mark': 'MAR',
    'Luke': 'LUK', 'John': 'JOH', 'Acts': 'ACT', 'Rom': 'ROM', '1Cor': '1CO', '2Cor': '2CO', 'Gal': 'GAL', 'Eph': 'EPH',
    'Phil': 'PHI', 'Col': 'COL', '1Thess': '1TH', 'Heb': 'HEB', 'Jas': 'JAM', '1Pet': '1PE', '1John': '1JO', 'Rev': 'REV'}
# psalm headings that this file prints before the first verse; they are not part of the sentence
HEADING = {'Ps 23:1': 'A Psalm by David. ', 'Ps 27:1': 'By David. ', 'Ps 121:1': 'A Song of Ascents. ',
    'Ps 46:1': 'For the Chief Musician. By the sons of Korah. According to Alamoth. ', 'Ps 100:1': 'A Psalm of thanksgiving. '}
_verses = {}

def verses(cache):
    if not _verses:
        path = os.path.join(cache, FILE)
        if not os.path.exists(path):
            os.makedirs(cache, exist_ok=True)
            with urllib.request.urlopen(URL) as r, open(path, 'wb') as f:
                f.write(zipfile.ZipFile(io.BytesIO(r.read())).read(FILE))
        with open(path, encoding='utf-8-sig') as f:
            for line in f:
                m = re.match(r'(\w+ \d+:\d+) (.*)', line.strip())
                if m:
                    _verses[m[1]] = m[2]
    return _verses

def text(ref, cache):
    """ref: 'John 3:16'"""
    book, cv = ref.split(' ')
    v, head = verses(cache)[f'{CODE[book]} {cv}'], HEADING.get(ref, '')
    if not v.startswith(head):
        raise ValueError(f'heading of {ref} changed: {v}')
    return v[len(head):]
