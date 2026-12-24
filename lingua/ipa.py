"""Rule-based IPA for Modern Greek (broad transcription, generated, not native-checked)."""
import unicodedata

VOWEL = {'α': 'a', 'ε': 'e', 'η': 'i', 'ι': 'i', 'υ': 'i', 'ο': 'o', 'ω': 'o'}
PAIR = {'ου': 'u', 'αι': 'e', 'ει': 'i', 'οι': 'i', 'υι': 'i'}
CONS = dict(β='v', γ='ɣ', δ='ð', ζ='z', θ='θ', κ='k', λ='l', μ='m', ν='n', π='p', ρ='r', σ='s', τ='t', φ='f', χ='x')
VOICELESS = 'θκξπστφχψ'
FRONT = {'k': 'c', 'ɣ': 'ʝ', 'x': 'ç', 'g': 'ɟ'}
ONSET_FIRST = {'p', 'b', 't', 'd', 'k', 'c', 'g', 'ɟ', 'f', 'v', 'θ', 'ð', 'x', 'ç', 'ɣ', 'ʝ'}


def letters(word):
    out = []  # [letter, accented, diaeresis]
    for ch in unicodedata.normalize('NFD', word.lower()):
        if unicodedata.combining(ch):
            if out:
                out[-1][1] |= ch == '\u0301'
                out[-1][2] |= ch == '\u0308'
        elif ch.isalpha():
            out.append(['σ' if ch == 'ς' else ch, False, False])
    return out


def phones(word):
    L = letters(word)
    s = ''.join(x[0] for x in L)
    p, i = [], 0  # phones: [symbol, is_vowel, accented]
    add = lambda sym, v=False, a=False: p.append([sym, v, a])
    while i < len(s):
        c, two = s[i], s[i:i + 2]
        split = len(two) < 2 or L[i][1] or L[i + 1][2]
        if not split and two in PAIR:
            add(PAIR[two], True, L[i + 1][1])
            i += 2
        elif not split and two in ('αυ', 'ευ'):
            add(VOWEL[c], True, L[i + 1][1])
            add('f' if s[i + 2:i + 3] and s[i + 2] in VOICELESS else 'v')
            i += 2
        elif two in ('μπ', 'ντ', 'γκ', 'γγ'):
            nasal, stop = {'μπ': ('m', 'b'), 'ντ': ('n', 'd'), 'γκ': ('ŋ', 'g'), 'γγ': ('ŋ', 'g')}[two]
            if i:
                add(nasal)
            add(stop)
            i += 2
        elif two == 'γχ':
            add('ŋ'), add('x')
            i += 2
        elif two in ('τσ', 'τζ'):
            add('ts' if two == 'τσ' else 'dz')
            i += 2
        elif c in VOWEL:
            add(VOWEL[c], True, L[i][1])
            i += 1
        else:
            if c == 'ξ':
                add('k'), add('s')
            elif c == 'ψ':
                add('p'), add('s')
            elif c == 'σ' and s[i + 1:i + 2] in tuple('βγδμρ'):
                add('z')
            elif not (i and s[i - 1] == c) and c in CONS:
                add(CONS[c])
            i += 1
    # soften k g ɣ x before e/i, and shorten an unstressed i before another vowel
    out = []
    for n, (sym, v, a) in enumerate(p):
        nxt = p[n + 1] if n + 1 < len(p) else None
        if sym == 'i' and not a and out and not out[-1][1] and nxt and nxt[1]:
            if out[-1][0] in ('k', 'g', 'ɣ', 'x', 'c', 'ɟ', 'ʝ', 'ç'):
                out[-1][0] = FRONT.get(out[-1][0], out[-1][0])
                continue
            out.append(['j', False, False])
            continue
        if sym in FRONT and nxt and nxt[0] in ('e', 'i'):
            sym = FRONT[sym]
        out.append([sym, v, a])
    return out


def word_ipa(word):
    p = phones(word)
    if sum(v for _, v, _ in p) > 1:
        for n, (_, v, a) in enumerate(p):
            if v and a:
                k = n
                while k and p[k - 1][0] == 'j':
                    k -= 1
                if k and not p[k - 1][1]:
                    k -= 1
                    # two-consonant onsets: stop/fricative + r or l, s + stop
                    if k and not p[k - 1][1] and ((p[k][0] in ('r', 'l') and p[k - 1][0] in ONSET_FIRST)
                                                  or (p[k - 1][0] in ('s', 'z') and p[k][0] in ONSET_FIRST | {'m'})):
                        k -= 1
                p.insert(k, ['ˈ', False, False])
                break
    return ''.join(x[0] for x in p)


def ipa(text):
    return ' '.join(w for w in (word_ipa(t) for t in text.split()) if w)
