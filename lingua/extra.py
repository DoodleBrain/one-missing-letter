"""Builds the "also learn" lines shown after each answer: [label, text, meaning]."""
import pathlib, re
d = pathlib.Path(__file__).parent

def tsv(name):
    p = d / name
    return [l.split('|') for l in p.read_text().splitlines() if l and not l.startswith('# ')] if p.exists() else []

def toks(text):
    return re.findall(r'[^\W\d_]+', text.lower())

def polish(lang):
    """Polish meanings kept apart from the content: sections #W #P #S (by item), #EX #PEX (by example), #WHY (by item)"""
    out, sec = {k: {} for k in ('W', 'P', 'S', 'EX', 'PEX', 'WHY')}, None
    p = d / f'{lang}_pl.tsv'
    for line in p.read_text().splitlines() if p.exists() else []:
        if line[1:] in out and line[:1] == '#':
            sec = line[1:]
        elif sec and line and not line.startswith('# '):
            k, _, v = line.partition('|')
            if k.strip() and v.strip():
                out[sec][k.strip()] = v.strip()
    return out

def rows(name, n):
    """rows of an optional data file; a wrong line is reported and left out, a missing file gives nothing"""
    out = []
    for r in tsv(name):
        if len(r) == n and all(x.strip() for x in r):
            out.append([x.strip() for x in r])
        else:
            print('warning:', name, 'skipped line:', '|'.join(r))
    return out

def known(name, found, data, secs):
    have = {r[0] for s in secs for rs in data[s].values() for r in rs}
    for k in found:
        if k not in have:
            print('warning:', name, 'no such phrase or sentence:', k)

def notes(lang, ui, data, pl=None):
    """shown after a phrase or sentence: {(sec, key): {'e': [example, meaning], 'y': grammar note}}"""
    ko = ui == 'ko'
    ex = {r[0]: [r[1], r[2 if ko else 3]] for r in rows(f'{lang}_pex.tsv', 4)}
    why = {r[0]: r[1 if ko else 2] for r in rows(f'{lang}_why.tsv', 3)}
    if pl:  # only what has a Polish translation; items hidden on this page are not reported
        have = {r[0] for s in 'ps' for rs in data[s].values() for r in rs}
        ex = {k: [e[0], pl['PEX'][e[0]]] for k, e in ex.items() if k in have and e[0] in pl['PEX']}
        why = {k: v for k, v in pl['WHY'].items() if k in have}
    known(f'{lang}_pex.tsv', ex, data, 'p')
    known(f'{lang}_why.tsv', why, data, 'ps')
    out = {}
    for sec in 'ps':
        for rs in data[sec].values():
            for r in rs:
                n = {}
                if sec == 'p' and r[0] in ex:
                    n['e'] = ex[r[0]]
                if r[0] in why:
                    n['y'] = why[r[0]]
                out[sec, r[0]] = n
    return out

def quiz(lang, ui):
    """grammar questions by level: [topic, sentence with ___, answer, wrong, wrong, wrong, meaning, note]"""
    ko = ui == 'ko'
    out, seen = {}, set()
    for r in rows(f'{lang}_gq.tsv', 11):
        level, topic, s, opts = r[0], r[1], r[2], r[3:7]
        if not re.fullmatch(r'[ABC][12]', level) or s.count('___') != 1 or len(set(opts)) != 4 or (s, opts[0]) in seen:
            print('warning:', f'{lang}_gq.tsv', 'skipped question:', '|'.join(r[:4]))
            continue
        seen.add((s, opts[0]))
        if not ko and re.search('[가-힣]', topic):
            topic = ''  # a topic name written only in Korean is not shown on the English page
        out.setdefault(level, []).append([topic, s, *opts, r[7 if ko else 8], r[9 if ko else 10]])
    return {k: out[k] for k in sorted(out)}

def talk(lang, ui, read=lambda s: ''):
    """conversation sets in file order: [{id, t: title, l: [[who, line, reading, meaning, note]]}]"""
    ko = ui == 'ko'
    sets = {}
    for r in rows(f'{lang}_talk.tsv', 9):
        if r[3] not in ('M', 'Y'):
            print('warning:', f'{lang}_talk.tsv', 'speaker must be M or Y:', '|'.join(r[:5]))
            continue
        s = sets.setdefault(r[0], dict(id=r[0], t=r[1 if ko else 2], l=[]))
        s['l'].append([r[3], r[4], read(r[4]) if ko else '', r[5 if ko else 6], r[7 if ko else 8]])
    return list(sets.values())

def extras(lang, ui, data, pl=None):
    """data: {sec: {level: rows}}; returns {(sec, key): [[label, text, meaning], ...]}"""
    ko = ui == 'ko'
    col = 2 if ko else 3
    words = {r[0]: r for rows in data['w'].values() for r in rows}
    ex = {r[0]: r for r in tsv(f'{lang}_ex.tsv')}
    verbs = {r[0]: r for r in tsv(f'{lang}_verbs.tsv')}
    if pl:  # the translations take the English columns; a missing one leaves the line out
        ex = {k: [k, r[1], '', pl['EX'].get(r[1], ''), r[4], '', pl['P'].get(r[4], '')] for k, r in ex.items() if k in words}
        verbs = {}
    labels = dict(ex='Przykład', col='Łączy się z', also='Także w', word='Słowo') if pl else dict(
        ex='예문' if ko else 'Example', col='같이 쓰는 말' if ko else 'Goes with', also='배운 표현' if ko else 'Also in', word='단어' if ko else 'Word')
    if ex and not pl:
        missing, unknown = sorted(set(words) - set(ex)), sorted(set(ex) - set(words))
        if lang == 'es':
            assert not missing and not unknown, (f'{lang}_ex.tsv', 'missing', missing, 'unknown', unknown)
        elif missing or unknown:
            print('warning:', f'{lang}_ex.tsv', 'words without an example:', len(missing), 'unknown words:', unknown[:10])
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
            if e[2 if ko else 3]:
                x.append([labels['ex'], e[1], e[2 if ko else 3]])
            if e[5 if ko else 6]:
                x.append([labels['col'], e[4], e[5 if ko else 6]])
        if k in verbs:
            r = verbs[k]
            x.append(['현재형' if ko else 'Present', r[1], '나·너·그·우리·너희·그들' if ko else 'I · you · he/she · we · you all · they'])
            x.append(['과거·과거분사' if ko else 'Past · participle', f'{r[2]}, {r[3]}', '나는 ~했다 · ~한' if ko else 'I did · done'])
        seen = {t[1] for t in x}
        hit = [p for p in phrases if k.lower() in toks(p[0]) and p[0] not in seen]
        x += [[labels['also'], p[0], p[col]] for p in hit[:1 if x else 3]]
        out['w', k] = x
    for sec in 'ps':
        for rows in data[sec].values():
            for p in rows:
                keys = dict.fromkeys(form[t] for t in toks(p[0]) if t in form)
                out[sec, p[0]] = [[labels['word'], f'{words[k][1]} {k}'.strip(), words[k][col]] for k in list(keys)[:5]]
    return out
