# Builds spanish-for-{korean,english}/ and greek-for-korean/ from template.html + es.tsv / el.tsv.
# Run: python3 lingua/build.py
import json, pathlib, re, sys
d = pathlib.Path(__file__).parent
sys.path.insert(0, str(d))
from hangul import hangul
from ipa import ipa
import grammar
from pron import pron
from extra import extras, notes
root = d.parent
BASE = 'https://doodlebrain.github.io/one-missing-letter/'
STYLE = re.search(r'<style>.*?</style>', (root / 'korean/template.html').read_text(), re.S).group(0)
STYLE = STYLE.replace('</style>', '''.it{display:flex;justify-content:center;max-width:100%;font-weight:700;gap:2px;line-height:1.3}
.it b{min-width:.62em;text-align:center}.it b.blank{border-bottom:4px solid var(--acc);min-width:.8em;margin:0 2px}
.it b.ok{background:var(--ok);color:var(--bg);border-radius:6px;padding:0 3px}.it b.no{background:var(--acc);color:#fff;border-radius:6px;padding:0 3px}
.it.big{display:block;font-size:clamp(28px,9vw,44px);text-align:center;overflow-wrap:anywhere}
.opts button{font-size:28px}
</style>''')
LANG = {
    'es': dict(tts='es-ES', pools=['aeiou', 'áéíóú', 'bcdfghjlmnprstvz'], groups=['bv', 'cszqk', 'gjh', 'lyr', 'nñm', 'dtpb', 'eiaou', 'éíáóú']),
    'el': dict(tts='el-GR', pools=['αεηιουω', 'άέήίόύώ', 'βγδζθκλμνπρστφχ'], groups=['ηιυε', 'οω', 'αε', 'ήίύέ', 'όώ', 'άέ', 'δθτ', 'βφπ', 'γχκ', 'λρ', 'μν', 'σςζξψ']),
}
KO = dict(tabs=dict(w='단어', p='구문', s='문장', g='문법', r='발음'), rep='반복', more='이어서 배우기', ex='예문', why='문법 설명',  next='다음 {n}초', nextTap='넘김 수동', learned='{l} 학습: {k} / {t}',
          intro='빠진 글자를 골라요. 다 풀면 뜻과 발음이 나와요.', start='시작', ok='정답', was='정답은 {c}', score='{a} / {b} 정답', listen='듣기', nextWord='다음')
EN = dict(tabs=dict(w='Words', p='Phrases', s='Sentences', g='Grammar'), rep='Rep', more='Learn it with', ex='Example', why='Grammar note',  next='Next {n}s', nextTap='Next: tap', learned='Learned in {l}: {k} / {t}',
          intro='Pick the missing letter. Meaning and reading appear at the end.', start='Start', ok='Correct', was='It was {c}', score='{a} / {b} correct', listen='Listen', nextWord='Next')
NOTE_KO = '단어·뜻·문법 설명은 AI가 썼고 원어민 검수를 받지 않았어요. 한글 발음은 규칙으로 자동 생성한 근사치예요.'
PAGES = [
    dict(dir='spanish-for-korean', lang='es', ui='ko', site='es-ko', sub='스페인어 · 한국어 사용자용', title='스페인어 단어 게임 (빠진 글자 하나) · 한국어 사용자용', desc='스페인어 단어·구문·문장에서 빠진 글자를 고르는 무료 게임. 뜻, 한글 발음, 문법. 가입 없이.'),
    dict(dir='spanish-for-english', lang='es', ui='en', site='es-en', sub='Spanish · for English speakers', title='Spanish vocabulary game: one missing letter', desc='Free game: pick the missing letter in Spanish words, phrases and sentences. Meaning and grammar notes. No sign-up.'),
    dict(dir='greek-for-korean', lang='el', ui='ko', site='el-ko', sub='그리스어 · 한국어 사용자용', title='그리스어 단어 게임 (빠진 글자 하나) · 한국어 사용자용', desc='그리스어 단어·구문·문장에서 빠진 글자를 고르는 무료 게임. 뜻, 한글 발음, 알파벳과 격변화. 가입 없이.'),
]

def read(lang):
    out, sec, lv = {'w': {}, 'p': {}, 's': {}}, None, None
    for line in (d / f'{lang}.tsv').read_text().splitlines():
        if not line.strip() or line.startswith('# '):
            continue
        m = re.fullmatch(r'#([WPS]) (\w\d)', line)
        if m:
            sec, lv = m[1].lower(), m[2]
            out[sec].setdefault(lv, [])
        else:
            r = line.split('|')
            assert len(r) == 4 and r[0] and r[2] and r[3], (lang, line)
            out[sec][lv].append(r)
    for sec in out:
        keys = [r[0] for rows in out[sec].values() for r in rows]
        assert len(keys) == len(set(keys)), (lang, sec, sorted(k for k in set(keys) if keys.count(k) > 1))
    return out

tpl = (d / 'template.html').read_text()
for P in PAGES:
    ui, lang = P['ui'], P['lang']
    raw = read(lang)
    X = extras(lang, ui, raw)
    N = notes(lang, ui, raw)
    data = {sec: {lv: [dict(k=r[0], a=r[1], h=hangul(lang, r[0]) if ui == 'ko' else '', m=r[2] if ui == 'ko' else r[3], x=X[sec, r[0]], **({'i': ipa(r[0])} if lang == 'el' else {}), **N.get((sec, r[0]), {})) for r in rows] for lv, rows in lv_.items()} for sec, lv_ in raw.items()}
    links = ' · '.join([f'<a href="../{q["dir"]}/">{q["sub"]}</a>' for q in PAGES if q is not P] + [f'<a href="../">{"← 모든 언어" if ui == "ko" else "← All languages"}</a>'])
    rep = {'LANG': ui, 'TITLE': P['title'], 'DESC': P['desc'], 'URL': BASE + P['dir'] + '/', 'SUB': P['sub'],
           'SAVED': '이 기기에 저장돼요' if ui == 'ko' else 'Saved on this device',
           'NOTE': NOTE_KO if ui == 'ko' else 'Words, meanings and grammar notes were written by AI and have not been reviewed by a native speaker.',
           'LINKS': links, 'SITE': P['site'], 'GRAM': getattr(grammar, lang)(ui == 'ko'), 'PRON': pron() if lang == 'el' else '',
           'L': json.dumps(dict(site=P['site'], **(KO if ui == 'ko' else EN), **LANG[lang]), ensure_ascii=False),
           'DATA': json.dumps(data, ensure_ascii=False, separators=(',', ':'))}
    out = tpl.replace('/*STYLE*/', STYLE)
    for k, v in rep.items():
        out = out.replace(f'/*{k}*/', v)
    (root / P['dir']).mkdir(exist_ok=True)
    (root / P['dir'] / 'index.html').write_text(out)
    print('built', P['dir'], {s: sum(map(len, v.values())) for s, v in data.items()})
