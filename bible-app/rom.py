"""Revised Romanization with the main sound changes between syllables (approximate, automatic)."""
INI = 'g kk n d tt r m b pp s ss _ j jj ch k t p h'.split()
VOW = 'a ae ya yae eo e yeo ye o wa wae oe yo u wo we wi yu eu ui i'.split()
# final consonant: (sound at the end, what stays, what moves before a vowel)
FIN = [('', '', ''), ('k', '', 'g'), ('k', '', 'kk'), ('k', 'k', 's'), ('n', '', 'n'), ('n', 'n', 'j'), ('n', '', 'n'),
    ('t', '', 'd'), ('l', '', 'r'), ('k', 'l', 'g'), ('m', 'l', 'm'), ('l', 'l', 'b'), ('l', 'l', 's'), ('l', 'l', 't'),
    ('p', 'l', 'p'), ('l', '', 'r'), ('m', '', 'm'), ('p', '', 'b'), ('p', 'p', 's'), ('t', '', 's'), ('t', '', 'ss'),
    ('ng', 'ng', ''), ('t', '', 'j'), ('t', '', 'ch'), ('k', '', 'k'), ('t', '', 't'), ('p', '', 'p'), ('t', '', '')]
H = {'g': 'k', 'd': 't', 'b': 'p', 'j': 'ch'}

def word(w):
    s = [list(divmod((ord(c) - 0xAC00), 588)) for c in w]
    s = [[i, r // 28, r % 28] for i, r in s]
    on = [INI[i].replace('_', '') for i, _, _ in s]
    coda = [FIN[f][0] for _, _, f in s]
    for n in range(len(s) - 1):
        f, nxt, v = s[n][2], on[n + 1], s[n + 1][1]
        if not f:
            continue
        if s[n + 1][0] == 11:  # next syllable starts with a vowel: the consonant moves over
            if f == 21:
                continue
            _, stay, move = FIN[f]
            if v == 20 and f in (7, 25):
                move = 'j' if f == 7 else 'ch'
            coda[n], on[n + 1] = stay, move
        elif f in (27, 6, 15) and nxt in H:
            coda[n], on[n + 1] = {27: '', 6: 'n', 15: 'l'}[f], H[nxt]
        elif nxt == 'h' and coda[n] in ('k', 't', 'p'):
            coda[n], on[n + 1] = '', {'k': 'k', 'p': 'p', 't': 'ch' if f == 22 else 't'}[coda[n]]
        elif nxt in ('n', 'm', 'r'):
            c = coda[n]
            if nxt == 'r' and c in ('m', 'ng', 'k', 'p'):
                on[n + 1] = nxt = 'n'
            if (c == 'n' and nxt == 'r') or (c == 'l' and nxt in ('n', 'r')):
                coda[n], on[n + 1] = 'l', 'l'
            elif nxt in ('n', 'm'):
                coda[n] = {'k': 'ng', 't': 'n', 'p': 'm'}.get(c, c)
    return ''.join(on[n] + VOW[s[n][1]] + coda[n] for n in range(len(s)))

def text(t):
    import re
    return re.sub('[가-힣]+', lambda m: word(m.group()), t)
