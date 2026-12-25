# Builds hanja/index.html from template.html + data/*.  Run: python3 hanja/build.py
import json, pathlib, sys

d = pathlib.Path(__file__).parent
sys.path.insert(0, str(d / 'data'))
from textbook_extra import RADNAME, SHAPE, ALT, PICTO, INDIC, COMPOUND, NOT_PHONO
chars = json.loads((d / 'data/chars.json').read_text())
comps = json.loads((d / 'data/comps.json').read_text())
radnum = json.loads((d / 'data/radicals.json').read_text())
TB = {}
for line in (d / 'data/textbook.tsv').read_text().splitlines():
    if line.startswith('#') or not line.strip():
        continue
    u, shown, school, h, r = line.split('\t')
    TB[u] = {'shown': shown, 'school': school, 'h': h, 'r': r}
hun = {u: t['h'] for u, t in TB.items()}

# 𮕩 (Korean education form of 衰) is missing from most fonts: show 衰.
SHOW = {u: t['shown'] for u, t in TB.items() if t['shown'] != u}

# Names of radical shapes that are not themselves among the 1,800 characters.
RAD = {
    '亻': '사람인변', '氵': '삼수변', '扌': '재방변', '忄': '심방변', '艹': '초두머리', '刂': '선칼도방',
    '礻': '보일시변', '衤': '옷의변', '犭': '개사슴록변', '糹': '실사변', '糸': '실 사', '釒': '쇠금변',
    '飠': '밥식변', '辶': '책받침', '宀': '갓머리', '冖': '민갓머리', '亠': '돼지해머리', '彳': '두인변',
    '攵': '등글월문', '攴': '칠 복', '⺮': '대죽머리', '灬': '연화발', '罒': '그물망머리', '耂': '늙을로엄',
    '疒': '병질엄', '广': '엄호', '厂': '민엄호', '尸': '주검시엄', '廴': '민책받침', '癶': '필발머리',
    '冫': '이수변', '卩': '병부절', '丿': '삐침', '丶': '점', '乚': '새을', '亅': '갈고리궐', '冂': '멀경몸',
    '几': '안석궤', '凵': '위튼입구몸', '勹': '쌀포몸', '匚': '상자방', '囗': '큰입구몸', '夂': '뒤져올치',
    '彡': '터럭삼', '彐': '튼가로왈', '廾': '밑스물입', '弋': '주살 익', '歹': '죽을사변', '殳': '갖은등글월문',
    '爫': '손톱조머리', '爿': '장수장변', '皿': '그릇 명', '隹': '새 추', '頁': '머리 혈', '隶': '미칠 이',
    '豸': '갖은돼지시변', '耒': '쟁기 뢰', '虍': '범호엄', '覀': '덮을아', '⺌': '작은소머리', '⺊': '점복',
    '⺈': '칼도머리', '⺀': '이수', '⺗': '마음심발', '⺳': '그물망', '丨': '뚫을곤', '乛': '새을', '厶': '마늘모',
    '戈': '창 과', '疋': '필 필', '缶': '장군 부', '舛': '어그러질 천', '襾': '덮을 아', '阝': '좌부변·우부방',
    '月': '달 월(육달월)', '彑': '튼가로왈', '巛': '개미허리', '丂': '공교할 교', '亼': '삼합 집', '巾': '수건 건', '网': '그물 망', '黽': '맹꽁이 맹',
}
# Radical shapes that Unihan also lists as simplified forms of other characters; they are fine as options.
RADICAL_OK = set('儿几厂广虫隶辟')
COMP_STROKES = {'⺀': 2, '⺈': 2, '⺊': 2, '⺌': 3, '⺗': 4, '⺮': 6, '⺳': 4}

def cname(x):
    if x in hun and x in {o['c'] for o in chars}:
        o = next(o for o in chars if o['c'] == x)
        return f"{hun[x]} {o['r']}"
    if x in RAD:
        return RAD[x]
    r = comps.get(x, {}).get('r')
    return r or ''

JA = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
def rhyme(x):
    c = ord(x) - 0xAC00
    return c % 588 if 0 <= c < 11172 else None
def reading(x):
    if x in TB: return TB[x]['r']
    return (comps.get(x, {}).get('r') or '')[:1]
def is_rad(x, n):
    if x in SHAPE: return n in SHAPE[x]
    return radnum.get(x) == n and x in RAD_CHARS

RAD_CHARS = json.loads((d / 'data/radicals.json').read_text())['_chars']
def classify(o):
    c = o['c']
    if c in PICTO: return '상형', '', ''
    if c in INDIC: return '지사', '', ''
    if c in COMPOUND: return '회의', '', ''
    if len(o['p']) != 2 or c in NOT_PHONO: return '', '', ''
    n = radnum[c]
    for k in (0, 1):
        se, ph = o['p'][k], o['p'][1 - k]
        if is_rad(se, n):
            a, b = reading(ph), TB[c]['r']
            if a and (a == b or rhyme(a) == rhyme(b)):
                return '형성', ph, se
    return '', '', ''

# 상형·지사 characters are taught as whole characters in Korean textbooks: do not split them.
for o in chars:
    if o['c'] in PICTO or o['c'] in INDIC:
        o['op'], o['p'] = '', []
order = sorted(chars, key=lambda o: (TB[o['c']]['school'] != '중', o['s'] or 99, o['r'], o['c']))
H = []
for o in order:
    t, ph, se = classify(o)
    n = radnum[o['c']]
    alt = ALT.get(o['c'], '')
    if alt and all(a.split()[-1] == TB[o['c']]['r'] for a in alt.split(' · ')):
        alt = ''
    H.append([SHOW.get(o['c'], o['c']), TB[o['c']]['r'], hun[o['c']], o['s'], o['op'], o['p'], ph, se, t,
              f"{RAD_CHARS[n-1]}({RADNAME.get(n, '')})", TB[o['c']]['school'], alt])
# Common words and four-character idioms (data/words.txt, checked against the readings).
sys.path.insert(0, str(d / 'tools')); sys.dont_write_bytecode = True
from check_words import check
words, bad, _, _ = check()
NORM = {u: t['shown'] for u, t in TB.items()}
shown_set = set(NORM.values())
W, EX = [], {}
for w, rd, mean in words:
    w = ''.join(NORM.get(c, c) for c in w)
    if any(x[0] == w for x in W) or not all(c in shown_set for c in w):
        continue
    W.append([w, rd, mean])
for c in sorted(shown_set):
    own = [i for i, x in enumerate(W) if c in x[0]]
    four = [i for i in own if len(W[i][0]) >= 4][:1]
    two = [i for i in own if len(W[i][0]) < 4][:2]
    if two or four:
        EX[c] = two + four
print(f'words: {len(W)} shown, {len(bad)} left out; characters with examples: {len(EX)}')
used = {x for o in order for x in o['p'] if x}
CM = {x: [cname(x), comps.get(x, {}).get('s') or COMP_STROKES.get(x, 5), 0 if x in RADICAL_OK else comps.get(x, {}).get('z', 0)] for x in sorted(used)}

tpl = (d / 'template.html').read_text()
js = json.dumps({'H': H, 'CM': CM, 'W': W, 'EX': EX}, ensure_ascii=False, separators=(',', ':'))
out = tpl.replace('/*DATA*/', js)
(d / 'index.html').write_text(out)
two = sum(1 for o in order if o['p'])
print(f'built hanja/index.html: {len(H)} characters, {two} with two parts, {len(CM)} parts')
from collections import Counter
print('types:', Counter(h[8] for h in H))
noname = [x for x in used if not CM[x][0]]
print('parts without a name or reading:', ''.join(noname) or '-')
