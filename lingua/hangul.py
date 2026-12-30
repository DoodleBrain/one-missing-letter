"""Rule-based Hangul reading hints for Spanish, Greek, Italian and German (approximate, for Korean learners)."""
import re, unicodedata
import de_read

CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
JUNG = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'
JONG = ['', 'ㄱ', 'ㄲ', 'ㄳ', 'ㄴ', 'ㄵ', 'ㄶ', 'ㄷ', 'ㄹ', 'ㄺ', 'ㄻ', 'ㄼ', 'ㄽ', 'ㄾ', 'ㄿ', 'ㅀ', 'ㅁ', 'ㅂ', 'ㅄ', 'ㅅ', 'ㅆ', 'ㅇ']
V = {'a': 'ㅏ', 'e': 'ㅔ', 'i': 'ㅣ', 'o': 'ㅗ', 'u': 'ㅜ', 'W': 'ㅟ', 'O': 'ㅚ', 'E': 'ㅓ'}
GLIDE = {'a': 'ㅑ', 'e': 'ㅖ', 'i': 'ㅣ', 'o': 'ㅛ', 'u': 'ㅠ', 'W': 'ㅟ', 'O': 'ㅚ', 'E': 'ㅕ'}

def compose(ph):
    """ph: list of vowels ('a'..), 'Y' (glide), or consonant jamo."""
    out, i, n = [], 0, len(ph)
    syl = lambda c, v, f='': chr(0xAC00 + (CHO.index(c) * 21 + JUNG.index(v)) * 28 + JONG.index(f))
    while i < n:
        c = 'ㅇ'
        if ph[i] not in V and ph[i] != 'Y':
            c = ph[i]; i += 1
        if i < n and ph[i] == 'Y' and i + 1 < n and ph[i + 1] in V:
            v = GLIDE[ph[i + 1]]; i += 2
        elif i < n and ph[i] in V:
            v = V[ph[i]]; i += 1
        else:  # consonant with no vowel
            v = 'ㅣ' if c == 'ㅊ' and i - 1 not in getattr(ph, 'eu', ()) else 'ㅡ'
            if c == 'ㅇ':
                i += 1
                continue
        f = ''
        if i < n and ph[i] in ('ㄴ', 'ㅁ', 'ㅇ', 'ㄹ') and i not in getattr(ph, 'sep', ()):
            nxt = ph[i + 1] if i + 1 < n else None
            vowel_next = nxt in V or nxt == 'Y'
            if not vowel_next:
                f = ph[i]; i += 1
            elif ph[i] == 'ㄹ' and ph[i] != 'r' and getattr(ph, 'lat', None) and i in ph.lat:
                f = 'ㄹ'  # clear l between vowels is doubled: hola -> 올라
        if not f and i < n and ph[i][0] == '=':  # first half of a doubled consonant
            f = ph[i][1]; i += 1
        out.append(syl(c, v, f))
    return ''.join(out)

class P(list):
    def __init__(self):
        super().__init__(); self.lat = set(); self.sep = set(); self.eu = set()
    def r(self):  # an r that keeps its own syllable (Italian)
        self.sep.add(len(self)); self.append('ㄹ')
    def l(self):
        self.lat.add(len(self)); self.append('ㄹ')

def es_word(w):
    w, p, i = w.lower(), P(), 0
    plain = lambda ch: {'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u'}.get(ch, ch)
    at = lambda k: plain(w[k]) if 0 <= k < len(w) else ''
    while i < len(w):
        c, nx = at(i), at(i + 1)
        if c in V: p.append(c)
        elif c == 'ü': p.append('u')
        elif c == 'c' and nx == 'h': p.append('ㅊ'); i += 1
        elif c == 'l' and nx == 'l': p.append('Y'); i += 1
        elif c == 'r' and nx == 'r': p.append('ㄹ'); i += 1
        elif c == 'q': p.append('ㄲ'); i += 1 if nx == 'u' else 0
        elif c == 'c': p.append('ㅅ' if nx in ('e', 'i') else 'ㄲ')
        elif c == 'g':
            if nx in ('e', 'i'): p.append('ㅎ')
            else:
                p.append('ㄱ')
                if nx == 'u' and at(i + 2) in ('e', 'i'): i += 1
        elif c == 'h': pass
        elif c == 'j': p.append('ㅎ')
        elif c == 'ñ': p += ['ㄴ', 'Y']
        elif c == 'y': p.append('Y' if nx in V else 'i')
        elif c == 'l': p.l()
        elif c == 'x': p += ['ㄱ', 'ㅅ']
        elif c == 'w': p.append('u')
        elif c == 'n': p.append('ㅇ' if nx in ('c', 'g', 'q', 'k', 'j') and at(i + 2) not in ('e', 'i') else 'ㄴ')
        else:
            j = dict(p='ㅃ', t='ㄸ', k='ㄲ', b='ㅂ', v='ㅂ', d='ㄷ', f='ㅍ', s='ㅅ', z='ㅅ', m='ㅁ', r='ㄹ').get(c)
            if j: p.append(j)
        i += 1
    return compose(p)

def el_word(w):
    d = unicodedata.normalize('NFD', w.lower())
    L = []  # (base letter, accented, diaeresis)
    for ch in d:
        if unicodedata.combining(ch):
            if L:
                b, a, t = L[-1]
                L[-1] = (b, a or ch == '\u0301', t or ch == '\u0308')
        else:
            L.append(('σ' if ch == 'ς' else ch, False, False))
    s = ''.join(x[0] for x in L)
    pair = lambda i: s[i:i + 2] if i + 1 < len(s) and not L[i][1] and not L[i + 1][2] else ''
    front = lambda i: s[i:i + 1] in ('ε', 'ι', 'η', 'υ') or pair(i) in ('ει', 'οι', 'αι', 'υι')
    p, i = P(), 0
    while i < len(s):
        c, two = s[i], pair(i)
        if two == 'ου': p.append('u'); i += 2; continue
        if two == 'αι': p.append('e'); i += 2; continue
        if two in ('ει', 'οι', 'υι'): p.append('i'); i += 2; continue
        if two in ('αυ', 'ευ'):
            p.append('a' if c == 'α' else 'e')
            p.append('ㅍ' if s[i + 2:i + 3] and s[i + 2] in 'πτκφθχσξψ' else 'ㅂ'); i += 2; continue
        cl = s[i:i + 2]
        if cl in ('μπ', 'ντ', 'γκ', 'γγ') and s[i:i + 3] != 'μπτ':  # σύμπτωμα keeps μ + π
            nasal, stop = {'μπ': ('ㅁ', 'ㅂ'), 'ντ': ('ㄴ', 'ㄷ'), 'γκ': ('ㅇ', 'ㄱ'), 'γγ': ('ㅇ', 'ㄱ')}[cl]
            if i: p.append(nasal)
            p.append(stop); i += 2; continue
        if cl == 'γχ': p += ['ㅇ', 'ㅎ']; i += 2; continue
        if s[i:i + 3] == 'νγκ': i += 1; continue  # πάρκινγκ: ν is absorbed into γκ
        if cl == 'τσ': p.append('ㅊ'); i += 2; continue
        if cl == 'τζ': p.append('ㅈ'); i += 2; continue
        if c == 'σ' and s[i + 1:i + 2] in tuple('βγδμ'): p.append('ㅈ'); i += 1; continue
        if c == 'γ':  # για, γιο, γεια: unaccented i-sound before a vowel is only a glide
            n = 2 if pair(i + 1) in ('ει', 'οι') and not L[i + 2][1] else 1 if s[i + 1:i + 2] in ('ι', 'η', 'υ') and not L[i + 1][1] else 0
            if n and s[i + 1 + n:i + 2 + n] in tuple('αεηιουω'): p.append('Y'); i += 1 + n; continue
        if c == 'γ' and front(i + 1): p.append('Y')
        elif c == 'ξ': p += ['ㄱ', 'ㅅ']
        elif c == 'ψ': p += ['ㅍ', 'ㅅ']
        elif c == 'λ': p.l()
        elif c in 'αεηιουω': p.append(dict(α='a', ε='e', η='i', ι='i', ο='o', υ='i', ω='o')[c])
        else:
            j = dict(β='ㅂ', γ='ㄱ', δ='ㄷ', ζ='ㅈ', θ='ㅆ', κ='ㄲ', μ='ㅁ', ν='ㄴ', π='ㅃ', ρ='ㄹ', σ='ㅅ', τ='ㄸ', φ='ㅍ', χ='ㅎ').get(c)
            if j and not (i and s[i - 1] == c and c != 'γ'):
                if c == 'ρ': p.r()  # ρ keeps its own syllable: κάρτα 까르따, not 깔따
                else: p.append(j)
        i += 1
    return compose(p)

def it_word(w):
    """checked against the hand-written readings in italian/words.tsv"""
    w = w.lower()
    s = ''.join({'à': 'a', 'è': 'e', 'é': 'e', 'ì': 'i', 'í': 'i', 'ò': 'o', 'ó': 'o', 'ù': 'u', 'ú': 'u'}.get(c, c) for c in w)
    stressed = {i for i, c in enumerate(w) if c in 'àèéìíòóùú'}
    at = lambda k: s[k] if 0 <= k < len(s) else ''
    vowel = lambda k: at(k) != '' and at(k) in 'aeiou'
    # words where the i of -cia, -gia, -cie- is its own syllable
    keep_i = w.endswith(('logia', 'rgia', 'magia', 'bugia', 'farmacia')) or w.startswith('societ')
    p, i = P(), 0
    while i < len(s):
        c, nx = s[i], at(i + 1)
        if c == 'c' and nx == 'q': pass  # acqua
        elif c in V: p.append(c)
        elif c == 's' and nx == 'c' and at(i + 2) in ('e', 'i'):  # sc(e,i): 셰, 시
            p.append('ㅅ')
            if at(i + 2) == 'i' and not (vowel(i + 3) and i + 2 not in stressed):
                p.append('W'); i += 2
            else:
                p.append('Y'); i += 2 if at(i + 2) == 'i' else 1
        elif c == 'g' and nx == 'l' and at(i + 2) == 'i':  # gli
            p.l()
            if vowel(i + 3): p.append('Y'); i += 2
            else: i += 1
        elif c == 'g' and nx == 'n': p += ['ㄴ', 'Y']; i += 1
        elif c in 'cg':
            double = nx == c
            after = at(i + 1 + double)
            soft = after in ('e', 'i')
            jamo = ('ㅊ' if soft else 'ㄲ') if c == 'c' else ('ㅈ' if soft else 'ㄱ')
            if double and p: p.append('=' + ('ㅅ' if soft or c == 'g' else 'ㄱ'))
            p.append(jamo)
            i += double
            if after == 'h': i += 1
            elif soft and after == 'i' and vowel(i + 2) and i + 1 not in stressed and not keep_i: i += 1  # silent i: gio, cia
        elif c == 'q':
            p.append('ㄲ')
            if nx == 'u' and at(i + 2) == 'i': p.append('W'); i += 2
        elif c == 'h': pass
        elif c == 'z':
            if nx == 'z':
                if p: p.append('=ㅅ')
                i += 1
            p.append('ㅉ')
        elif c == 'l':
            if nx == 'l': i += 1
            p.l()
        elif c == 'r':
            p.r()
        elif c == 's':
            if nx == 's':
                if p: p.append('=ㅅ')
                p.append('ㅅ'); i += 1
            elif nx and nx in 'bdgvmnlr' or (vowel(i - 1) and vowel(i + 1)): p.append('ㅈ')
            else: p.append('ㅅ')
        elif c in 'ptkbdfvmnjwxy':
            double = nx == c
            if double and p:
                if c in 'ptkbd': p.append('=' + dict(p='ㅂ', t='ㅅ', k='ㄱ', b='ㅂ', d='ㅅ')[c])
                elif c in 'mn': p.append(dict(m='ㅁ', n='ㄴ')[c])
            if c == 'n' and nx and nx in 'cgqk' and at(i + 2) not in ('e', 'i', 'n', 'h'): p.append('ㅇ')
            elif c == 'x': p += ['ㄱ', 'ㅅ']
            elif c in 'jy': p.append('Y' if vowel(i + 1) else 'i')
            elif c == 'w': p.append('u')
            else: p.append(dict(p='ㅃ', t='ㄸ', k='ㄲ', b='ㅂ', d='ㄷ', f='ㅍ', v='ㅂ', m='ㅁ', n='ㄴ')[c])
            i += double
        i += 1
    return compose(p)

def de_word(w):
    """spelling rules; compounds and loan words come from the hand lists in de_read.py"""
    w = w.lower()
    if w in de_read.READ: return de_read.READ[w]
    parts = de_read.PARTS.get(w)
    if not parts:  # -lich, -heit, -keit, -schaft start a new part wherever they are
        m = re.fullmatch(r'(\w{3,}?)(lich|heit|keit|schaft)(e|en|er|es|em|ste|sten)?', w)
        parts = [m[1], m[2] + (m[3] or '')] if m else None
    if not parts and (m := re.fullmatch(r'(ver|zer)([^aeiouäöü]\w{2,})', w)): parts = [m[1], m[2]]
    if not parts: return de_part(w)
    out = ''
    for x in parts:
        r = de_word(x)
        if x[0] == 'l' and out and (ord(out[-1]) - 0xAC00) % 588 == 504:  # 트 + 리 -> 틀리
            out = out[:-1] + chr(ord(out[-1]) + JONG.index('ㄹ'))
        out += r
    return out

def de_part(s):
    at = lambda k: s[k] if 0 <= k < len(s) else ''
    vowel = lambda k: at(k) != '' and at(k) in 'aeiouäöüy'
    p, i = P(), 0
    V1 = dict(a='a', e='e', i='i', o='o', u='u', ä='e', ö='O', ü='W', y='W')
    while i < len(s):
        c, nx = s[i], at(i + 1)
        two, three = s[i:i + 2], s[i:i + 3]
        end = i + 1 >= len(s)
        if i and c == 'h' and s[i - 2:i] in ('ie', 'ei', 'au', 'eu', 'äu') and at(i + 1) in ('', 'e', 'u', 'n', 't'): i += 1; continue  # ziehen, Verzeihung
        if s[i:i + 4] == 'tsch': p.append('ㅊ'); i += 4; continue
        if two == 'ti' and at(i + 2) == 'o': p += ['ㅊ', 'i']; i += 2  # Station: 치온
        elif two == 'er' and s[i + 2:] in ('', 'n', 's', 'm') and any(vowel(k) for k in range(i)): p.append('E'); i += 2  # aber: 아버
        elif two == 'ig' and not vowel(i + 2) and i: p += ['i', 'ㅎ', 'i']; i += 2
        elif two in ('ei', 'ai', 'ey', 'ay'): p += ['a', 'i']; i += 2
        elif two in ('eu', 'äu'): p += ['o', 'i']; i += 2
        elif two == 'ie': p.append('i'); i += 2
        elif two in ('aa', 'ee', 'oo'): p.append(V1[c]); i += 2
        elif c in V1:
            p.append(V1[c]); i += 1
            if at(i) == 'h' and not vowel(i + 1): i += 1  # long vowel: Uhr
            elif at(i) == 'h' and i + 1 < len(s): i += 1  # silent h: sehen
        elif three == 'sch':
            p.append('ㅅ'); i += 3
            if vowel(i):
                if at(i) in 'aou' or s[i:i + 2] in ('ei', 'ai'): p.append('Y')
                elif at(i) == 'e': p.append('Y')
            else: p += ['Y', 'u']
        elif c == 's' and nx in ('p', 't') and s[:i] in ('', 'ver', 'ge', 'be', 'auf', 'an', 'ab', 'aus', 'ein', 'vor', 'zu', 'ent', 'um', 'mit') and not s.startswith('gestern'): p += ['ㅅ', 'Y', 'u']; i += 1
        elif two == 'ch':
            back = i > 0 and s[i - 1] in 'aou'
            if at(i + 2) == 's' and p: p += ['=ㄱ', 'ㅅ']; i += 3; continue
            if i == 0 or at(i + 2) == 'r': p.append('ㅋ')
            else: p += ['ㅎ'] if back or vowel(i + 2) else ['ㅎ', 'i']
            i += 2
        elif two == 'ck': p.append('ㅋ'); i += 2
        elif two == 'ph': p.append('ㅍ'); i += 2
        elif two == 'pf': p += ['ㅍ', 'ㅍ']; i += 2
        elif two == 'qu': p += ['ㅋ', 'ㅂ']; i += 2
        elif two == 'th': p.append('ㅌ'); i += 2
        elif two == 'tz' or c == 'z': p.eu.add(len(p)); p.append('ㅊ'); i += 2 if two == 'tz' else 1 + (nx == 'z')
        elif two == 'ng':
            p.append('=ㅇ' if p else 'ㅇ'); i += 2
            if at(i) in ('a', 'o'): p.append('ㄱ')
        elif c == 'n' and nx == 'k' and p: p.append('=ㅇ'); i += 1
        elif c == 'r':
            # at the end of a word r sounds like 어: vier 피어, Uhr 우어
            if end and (vowel(i - 1) or at(i - 1) == 'h' and vowel(i - 2)): p.append('E')
            else: p.r()
            i += 1 + (nx == 'r')
        elif c == 's':
            if nx == 's': p.append('ㅅ'); i += 2
            else: p.append('ㅈ' if vowel(i + 1) else 'ㅅ'); i += 1
        elif c == 'ß': p.append('ㅅ'); i += 1
        elif c == 'l':
            p.l(); i += 1 + (nx == 'l')
        elif c == 'j': p.append('Y' if vowel(i + 1) else 'i'); i += 1
        elif c in 'bdgptkfvwmnhxc':
            final = end or (not vowel(i + 1) and nx not in 'rl' and nx != c and c in 'bdg')
            # v is f in German words, v in loan words (Universität, Video)
            f_v = end or (i == 0 and s.startswith(('ver', 'vor', 'viel', 'vier', 'vieh', 'von', 'vom', 'voll', 'vat', 'vät', 'vog', 'vög', 'volk', 'völk')))
            j = dict(b='ㅂ', d='ㄷ', g='ㄱ', p='ㅍ', t='ㅌ', k='ㅋ', f='ㅍ', v='ㅍ' if f_v else 'ㅂ', w='ㅂ', m='ㅁ', n='ㄴ', h='ㅎ', c='ㅋ')
            if c == 'x': p += ['ㄱ', 'ㅅ']
            else: p.append(dict(b='ㅍ', d='ㅌ', g='ㅋ').get(c, j[c]) if final else j[c])
            i += 1 + (nx == c or (c == 'd' and nx == 't'))
        else:
            i += 1
    r = compose(p)
    return r[:-1] + '른' if s.endswith('eln') and r.endswith('느') else r  # Kartoffeln: 카르토펠른

def hangul(lang, text):
    f = dict(es=es_word, el=el_word, it=it_word, de=de_word)[lang]
    words = [''.join(ch for ch in t if ch.isalpha() or unicodedata.combining(ch)) for t in text.split()]
    return ' '.join(f(x) for x in words if x)
