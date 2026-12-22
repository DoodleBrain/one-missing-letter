# Validates data/words.txt against the textbook readings. Run: python3 hanja/tools/check_words.py
import pathlib, sys
d = pathlib.Path(__file__).resolve().parent.parent / 'data'
sys.path.insert(0, str(d)); sys.dont_write_bytecode = True
from textbook_extra import ALT
R, SCHOOL = {}, {}
for line in (d / 'textbook.tsv').read_text().splitlines():
    if line.startswith('#') or not line.strip(): continue
    u, shown, school, h, r = line.split('\t')
    for c in (u, shown):
        R[c] = {r} | {a.split()[-1] for a in ALT.get(u, '').split(' · ') if a}
        SCHOOL[c] = school

def initial_rule(r):
    """두음법칙: readings allowed at the start of a word."""
    c = ord(r) - 0xAC00
    cho, rest = c // 588, c % 588
    jung = rest // 28
    y = jung in (2, 3, 6, 7, 12, 17, 20)
    out = {r}
    if cho == 5: out.add(chr(0xAC00 + (11 if y else 2) * 588 + rest))
    if cho == 2 and y: out.add(chr(0xAC00 + 11 * 588 + rest))
    return out

# Readings that change for sound reasons (활음조 and the like).
EXCEPT = {('告', '곡'), ('炎', '렴'), ('六', '유'), ('十', '시'), ('難', '란'), ('怒', '로'), ('諾', '낙'), ('樂', '락'), ('率', '률'), ('列', '렬'), ('烈', '렬'), ('律', '률'), ('不', '부')}

def check():
    ok, bad = [], []
    for line in (d / 'words.txt').read_text().splitlines():
        if not line.strip() or line.startswith('#'): continue
        w, rd, mean = line.split('|')
        why = ''
        if len(w) != len(rd): why = 'length'
        else:
            for i, (c, s) in enumerate(zip(w, rd)):
                if c not in R: why = f'{c} not in 1800'; break
                allowed = set().union(*[initial_rule(x) for x in R[c]])
                if s not in allowed and (c, s) not in EXCEPT and not (i and s in {x for a in R[c] for x in (a,)}):
                    why = f'{c} reading {s} != {"/".join(R[c])}'; break
        (bad if why else ok).append((w, rd, mean) if not why else (w, rd, why))
    return ok, bad, R, SCHOOL

if __name__ == '__main__':
    ok, bad, R, SCHOOL = check()
    print(len(ok), 'ok,', len(bad), 'rejected')
    for b in bad: print(' ', *b)
    have = {c for w, _, _ in ok for c in w}
    for lv in '중고':
        miss = [l.split('\t')[1] for l in (d / 'textbook.tsv').read_text().splitlines() if l.split('\t')[2:3] == [lv] and l.split('\t')[1] not in have and l.split('\t')[0] not in have]
        total = 900
        print(lv, 'covered', total - len(miss), '/', total, ''.join(miss) if lv == '중' else '')
