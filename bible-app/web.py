"""Verse text of the World English Bible, from github.com/TehShrike/world-english-bible (json/)."""
import json, os, re, urllib.request

BASE = 'https://raw.githubusercontent.com/TehShrike/world-english-bible/master/json/'
BOOKS = dict(Gen='genesis', Exod='exodus', Lev='leviticus', Deut='deuteronomy', Josh='joshua', Ruth='ruth',
    Ps='psalms', Prov='proverbs', Eccl='ecclesiastes', Isa='isaiah', Jer='jeremiah', Lam='lamentations',
    Mic='micah', Matt='matthew', Mark='mark', Luke='luke', John='john', Acts='acts', Rom='romans',
    **{'1Cor': '1corinthians', '2Cor': '2corinthians', 'Gal': 'galatians', 'Eph': 'ephesians',
       'Phil': 'philippians', 'Col': 'colossians', '1Thess': '1thessalonians', '2Tim': '2timothy',
       'Heb': 'hebrews', 'Jas': 'james', 'Num': 'numbers', '1Pet': '1peter', '1John': '1john', 'Rev': 'revelation'})
_cache = {}

def book(name, cache):
    if name not in _cache:
        path = os.path.join(cache, BOOKS[name] + '.json')
        if not os.path.exists(path):
            os.makedirs(cache, exist_ok=True)
            urllib.request.urlretrieve(BASE + BOOKS[name] + '.json', path)
        verses = {}
        with open(path, encoding='utf-8') as f:
            for e in json.load(f):
                if 'verseNumber' in e and 'value' in e:
                    k = (e['chapterNumber'], e['verseNumber'])
                    verses[k] = verses.get(k, '') + e['value'] + ' '
        _cache[name] = {k: re.sub(r'\s+', ' ', v).strip() for k, v in verses.items()}
    return _cache[name]

def text(ref, cache):
    """ref: 'John 3:16' or 'Luke 1:46-47'."""
    name, cv = ref.split(' ')
    ch, vs = cv.split(':')
    a, _, b = vs.partition('-')
    return ' '.join(book(name, cache)[(int(ch), v)] for v in range(int(a), int(b or a) + 1))
