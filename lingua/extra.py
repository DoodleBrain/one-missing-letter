"""Builds the "also learn" lines shown after each answer: [label, text, meaning]."""
import pathlib, re
d = pathlib.Path(__file__).parent

def tsv(name):
    p = d / name
    return [l.split('|') for l in p.read_text().splitlines() if l and not l.startswith('# ')] if p.exists() else []

def toks(text):
    return re.findall(r'[^\W\d_]+', text.lower())

def extras(lang, ui, data):
    """data: {sec: {level: rows}}; returns {(sec, key): [[label, text, meaning], ...]}"""
    ko = ui == 'ko'
    col = 2 if ko else 3
    words = {r[0]: r for rows in data['w'].values() for r in rows}
    ex = {r[0]: r for r in tsv(f'{lang}_ex.tsv')}
    verbs = {r[0]: r for r in tsv(f'{lang}_verbs.tsv')}
    if ex:
        missing, unknown = sorted(set(words) - set(ex)), sorted(set(ex) - set(words))
        assert not missing and not unknown, (f'{lang}_ex.tsv', 'missing', missing, 'unknown', unknown)
        assert all(len(r) == 7 and all(r) for r in ex.values()), f'{lang}_ex.tsv: 7 fields'
    form = {}
    for k, r in words.items():
        form[k.lower()] = k
        stems = [k]
        if r[1] == '' and k.endswith('o'):
            stems.append(k[:-1] + 'a')
        if lang == 'es':
            for s in stems:
                for f in (s, s + 's', s + 'es'):
                    form.setdefault(f, k)
    for v, r in verbs.items():
        for f in r[1].split(', '):
            form.setdefault(f, v)
    phrases = [r for sec in 'ps' for rows in data[sec].values() for r in rows]
    out = {}
    for k in words:
        x = []
        if k in ex:
            e = ex[k]
            x.append(['예문' if ko else 'Example', e[1], e[2] if ko else e[3]])
            x.append(['같이 쓰는 말' if ko else 'Goes with', e[4], e[5] if ko else e[6]])
        if k in verbs:
            r = verbs[k]
            x.append(['현재형' if ko else 'Present', r[1], '나·너·그·우리·너희·그들' if ko else 'I · you · he/she · we · you all · they'])
            x.append(['과거·과거분사' if ko else 'Past · participle', f'{r[2]}, {r[3]}', '나는 ~했다 · ~한' if ko else 'I did · done'])
        seen = {t[1] for t in x}
        hit = [p for p in phrases if k.lower() in toks(p[0]) and p[0] not in seen]
        x += [['배운 표현' if ko else 'Also in', p[0], p[col]] for p in hit[:1 if x else 3]]
        out['w', k] = x
    for sec in 'ps':
        for rows in data[sec].values():
            for p in rows:
                keys = dict.fromkeys(form[t] for t in toks(p[0]) if t in form)
                out[sec, p[0]] = [['단어' if ko else 'Word', f'{words[k][1]} {k}'.strip(), words[k][col]] for k in list(keys)[:5]]
    return out
