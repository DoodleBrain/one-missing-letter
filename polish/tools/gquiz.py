#!/usr/bin/env python3
"""Case quizzes for the Polish grammar tab.

gquiz.py generate   choose items from the CASES notes and write polish/data/gquiz.txt (needs morfeusz2)
                    Overwrites the file, including corrections made by hand: add new lines by hand instead.
gquiz.py embed      check polish/data/gquiz.txt and write it into polish/index.html (no extra package)

Line: level|kind|phrase|form|base|case|wrong1|wrong2|wrong3
kind: p after a preposition, v after a verb, n after a noun or amount, a adjective agreeing with its noun.
The data file may be edited by hand; run "embed" afterwards.
A wrong option must be wrong in that phrase: forms that another reading would allow are left out.
"""
import json, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent.parent
PAGE, DATA = HERE / 'index.html', HERE / 'data' / 'gquiz.txt'
WANT = {'A1': 50, 'A2': 100, 'B1': 100, 'B2': 50, 'C1': 50, 'C2': 50}
SHARE = {'p': .32, 'v': .32, 'n': .18, 'a': .18}
KIND = {'p': 'p', 'v': 'v', 'x': 'v', 'n': 'n', 'q': 'n', 'a': 'a', 'j': 'a'}
CASE = {'nom': 'N', 'gen': 'G', 'dat': 'D', 'acc': 'A', 'inst': 'I', 'loc': 'L', 'voc': 'V'}
# both cases a preposition can take: neither may appear as a wrong option for the other
TWO = {**{p: 'LA' for p in ('w', 'we', 'na', 'o', 'po')}, **{p: 'IA' for p in ('za', 'przed', 'przede', 'nad', 'nade', 'pod', 'pode', 'między', 'poza', 'ponad')},
       'z': 'IG', 'ze': 'IG', 'mimo': 'GA', 'pomimo': 'GA'}

def const(name, src):
    return json.loads(re.search(rf'^const {name}=(.*?);?$', src, re.M)[1].rstrip(';'))

def generate():
    import morfeusz2
    m = morfeusz2.Morfeusz()
    src = PAGE.read_text(encoding='utf-8')
    LV, PHR, SENT, CASES = (const(n, src) for n in ('LV', 'PHR', 'SENT', 'CASES'))
    rnd = random.Random(7)

    def readings(tag):
        """subst:sg:nom.acc:m3 -> {(sg, N, m3), ...}; adj:sg:gen:m1.n:pos likewise"""
        t = tag.split(':')
        if t[0] not in ('subst', 'depr', 'adj', 'ger', 'ppas', 'pact') or len(t) < 4: return set()
        return {(n, CASE[c], g) for n in t[1].split('.') for c in t[2].split('.') if c in CASE for g in t[3].split('.')}

    def forms(base):
        out = {}
        for f, lemma, tag, _, labels in m.generate(base):
            if labels and any(x in ' '.join(labels) for x in ('daw', 'arch', 'rzad', 'przest')): continue
            if tag.startswith(('adj', 'ppas', 'pact')) and not tag.endswith((':pos', ':aff')) and not re.search(r':(imperf|perf)', tag): continue
            out.setdefault((lemma, tag.split(':')[0]), []).append((f, readings(tag)))
        return out

    def item(phrase, note):
        form, base, cc, why, gov = note[:5]
        if why not in KIND or cc[0] not in 'NGDAIL' or phrase.split().count(form) + len(re.findall(rf'(?<!\w){re.escape(form)}(?!\w)', phrase)) < 1: return None
        if len(re.findall(rf'(?<!\w){re.escape(form)}(?!\w)', phrase)) != 1: return None
        num, case, kind = ('pl' if cc[1:] == 'p' else 'sg'), cc[0], KIND[why]
        low = form.lower() if form[0].isupper() and not base[0].isupper() else form
        for (lemma, pos), fs in forms(base).items():
            mine = [r for f, rs in fs if f == low for r in rs]
            if pos in ('adj', 'ppas', 'pact'):
                if kind != 'a': continue
                heads = {r for a in m.analyse(gov) for r in readings(a[2][2]) if a[2][2].startswith(('subst', 'ger', 'depr'))}
                if not heads or not any(r in heads for r in mine): continue
                ok = {f for f, rs in fs if rs & heads}
                good = [f for f, rs in fs if f not in ok and any(r[0] == num and r[1] != 'V' for r in rs)]
                rest = []
            elif pos in ('subst', 'ger') and kind != 'a':
                if not any(r[0] == num and r[1] == case for r in mine): continue
                bar = {case} | set(TWO.get(gov.lower(), '') if kind == 'p' else '') | ({'G'} if kind == 'v' and case == 'A' else set())
                ok = {f for f, rs in fs if any(r[1] in bar for r in rs)}
                good = [f for f, rs in fs if f not in ok and any(r[0] == num and r[1] != 'V' for r in rs)]
                rest = [f for f, rs in fs if f not in ok and any(r[0] != num and r[1] != 'V' for r in rs)]
            else: continue
            good, rest = list(dict.fromkeys(good)), [f for f in dict.fromkeys(rest) if f not in good]
            rnd.shuffle(good); rnd.shuffle(rest)
            # the dictionary form is the most common mistake, so it is always offered when it is wrong
            if base in good: good.remove(base); good.insert(0, base)
            wrong = (good + rest)[:3]
            if len(wrong) < 3: continue
            if form != low: wrong = [w[0].upper() + w[1:] for w in wrong]
            return kind, form, base, cc, wrong
        return None

    lines = []
    for lv, want in WANT.items():
        pool, seen = {k: [] for k in SHARE}, set()
        src_items = [(p, 0) for w in LV[lv] for p, *_ in PHR.get(w[0], [])] + [(p, 1) for p, *_ in SENT[lv]]
        for p, sent in src_items:
            if p in seen or p not in CASES: continue
            seen.add(p)
            for note in CASES[p]:
                q = item(p, note)
                if q: pool[q[0]].append((p, q))
        for k in pool: rnd.shuffle(pool[k])
        picked, bases, used = [], {}, set()
        def take(k, n, strict):
            for p, q in list(pool[k]):
                if n <= 0: break
                if p in used or bases.get(q[2], 0) >= (1 if strict else 2): continue
                used.add(p); bases[q[2]] = bases.get(q[2], 0) + 1; picked.append((p, q)); pool[k].remove((p, q)); n -= 1
        for k, s in SHARE.items(): take(k, round(want * s), True)
        for strict in (True, False):
            for k in SHARE: take(k, (want - len(picked)) // 2 + 1 if len(picked) < want else 0, strict)
        for k in SHARE: take(k, want - len(picked), False)
        picked = picked[:want]
        picked.sort(key=lambda x: (list(SHARE).index(x[1][0]), len(x[0])))
        for p, (k, form, base, cc, wrong) in picked: lines.append('|'.join([lv, k, p, form, base, cc, *wrong]))
        print(lv, len(picked), {k: sum(q[0] == k for _, q in picked) for k in SHARE}, 'left', {k: len(v) for k, v in pool.items()})
    DATA.write_text('# level|kind|phrase|form|base|case|wrong|wrong|wrong  (see polish/tools/gquiz.py)\n' + '\n'.join(lines) + '\n', encoding='utf-8')

def embed():
    src = PAGE.read_text(encoding='utf-8')
    CASES = const('CASES', src)
    out, seen = {l: [] for l in WANT}, set()
    for n, line in enumerate(DATA.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip() or line.startswith('#'): continue
        lv, kind, p, form, base, cc, *wrong = line.split('|')
        assert lv in WANT and kind in SHARE and len(wrong) == 3, f'line {n}: fields'
        assert len({form, *wrong}) == 4, f'line {n}: options are not all different'
        assert len(re.findall(rf'(?<!\w){re.escape(form)}(?!\w)', p)) == 1, f'line {n}: the form must occur once'
        assert any(c[0] == form and c[1] == base for c in CASES.get(p, [])), f'line {n}: no case note for {p}'
        assert p not in seen, f'line {n}: {p} is used twice'
        seen.add(p); out[lv].append([p, form, base, cc, kind, wrong])
    line = 'const GQ=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';'
    if re.search(r'^const GQ=.*$', src, re.M): src = re.sub(r'^const GQ=.*$', lambda _: line, src, flags=re.M)
    else: src = re.sub(r'^(const CASES=.*)$', lambda x: x[1] + '\n' + line, src, count=1, flags=re.M)
    PAGE.write_text(src, encoding='utf-8')
    print({l: len(v) for l, v in out.items()}, 'total', len(seen))

{'generate': generate, 'embed': embed}[sys.argv[1]]()
