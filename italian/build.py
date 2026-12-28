# Builds italian-for-{korean,polish,english}/index.html from template.html + words.tsv.
# Run: python3 italian/build.py
import json, pathlib, re, sys

d = pathlib.Path(__file__).parent
root = d.parent
sys.path.insert(0, str(d))
from tips import TIPS
BASE = 'https://doodlebrain.github.io/one-missing-letter/'
# style is shared with the Korean pages
STYLE = re.search(r'<style>.*?</style>', (root / 'korean/template.html').read_text(), re.S).group(0)
STYLE = STYLE.replace('</style>', '''.it{display:flex;justify-content:center;max-width:100%;font-weight:700;gap:2px;line-height:1.3}
.it b{min-width:.62em;text-align:center}.it b.blank{border-bottom:4px solid var(--acc);min-width:.8em;margin:0 2px}
.it b.ok{background:var(--ok);color:var(--bg);border-radius:6px;padding:0 3px}.it b.no{background:var(--acc);color:#fff;border-radius:6px;padding:0 3px}
.it.big{display:block;font-size:clamp(28px,9vw,44px);text-align:center;overflow-wrap:anywhere}
.opts button{font-size:28px}
</style>''')

PAGES = {
    'ko': dict(dir='italian-for-korean', col=3, sub='이탈리아어 · 한국어 사용자용',
        title='이탈리아어 단어 게임 (빠진 글자 하나) · 한국어 사용자용',
        desc='이탈리아어 단어에서 빠진 글자 하나를 고르는 무료 게임. 뜻, 한글 발음, 발음 팁, 6단계 210단어. 가입 없이.',
        saved='이 기기에 저장돼요', note='단어, 뜻, 한글 발음, 팁은 AI가 쓴 것으로 원어민 검수를 받지 않았어요. 단계는 대략적인 추정이에요.',
        back='← 모든 언어',
        L=dict(level='단계', rep='반복', next='다음 {n}초', nextTap='다음: 누르기', learned='{l}단계 학습: {k} / {t}',
            intro='이탈리아어 단어에서 빠진 글자를 골라요. 한 단어를 {n}번 푼 뒤 뜻과 발음이 나와요.', start='시작', round='{n}번째', ok='정답', was='정답은 {c}',
            score='{a} / {b} 정답', tipsHead='발음 팁', listen='듣기', nextWord='다음 단어', today='오늘 {n} / {g}', streak='{n}일 연속',
            goal='오늘 목표 {g}단어 달성!', combo='{n}번 연속', again='전에 틀렸던 단어', lvdone='{l}단계 완료: {t}단어를 모두 풀었어요.', nextLv='{l}단계로 가기',
            tips=TIPS['ko'])),
    'pl': dict(dir='italian-for-polish', col=5, sub='Włoski · dla mówiących po polsku',
        title='Włoskie słówka: brakująca litera · dla Polaków',
        desc='Darmowa gra: wybierz brakującą literę we włoskim słowie. Znaczenie, wymowa, wskazówki, 210 słów w 6 poziomach. Bez rejestracji.',
        saved='Zapisane na tym urządzeniu', note='Słowa, tłumaczenia i wskazówki napisała AI; nie sprawdził ich native speaker. Poziomy są orientacyjne.',
        back='← Wszystkie języki',
        L=dict(level='Poziom', rep='Powt.', next='Dalej {n} s', nextTap='Dalej: dotknij', learned='Opanowane na poziomie {l}: {k} / {t}',
            intro='Wybierz brakującą literę we włoskim słowie. Każde słowo rozwiązujesz {n}×, potem zobaczysz znaczenie.', start='Start', round='Runda {n}', ok='Dobrze', was='Poprawnie: {c}',
            score='Dobrze: {a} z {b}', tipsHead='Wskazówki dźwiękowe', listen='Posłuchaj', nextWord='Następne słowo', today='Dziś {n} / {g}', streak='{n} dni z rzędu',
            goal='Cel dnia osiągnięty: {g} słów dzisiaj.', combo='{n} z rzędu', again='Słowo, w którym był błąd', lvdone='Poziom {l} ukończony: wszystkie {t} słów.', nextLv='Przejdź na poziom {l}',
            tips=TIPS['pl'])),
    'en': dict(dir='italian-for-english', col=4, sub='Italian · for English speakers',
        title='Italian vocabulary game: one missing letter',
        desc='Free game: pick the missing letter of an Italian word. Meaning, pronunciation tips, 210 words in 6 levels. No sign-up.',
        saved='Saved on this device', note='Words, meanings and tips were written by AI and have not been reviewed by a native speaker. Levels are rough estimates.',
        back='← All languages',
        L=dict(level='Level', rep='Rep', next='Next {n}s', nextTap='Next: tap', learned='Learned in level {l}: {k} / {t}',
            intro='Pick the missing letter in an Italian word. Each word is solved {n}×, then you see its meaning.', start='Start', round='Round {n}', ok='Correct', was='It was {c}',
            score='{a} / {b} correct', tipsHead='Sound tips', listen='Listen', nextWord='Next word', today='Today {n} / {g}', streak='{n} days in a row',
            goal='Daily goal reached: {g} words today.', combo='{n} in a row', again='A word you missed earlier', lvdone='Level {l} complete: all {t} words done.', nextLv='Go to level {l}',
            tips=TIPS['en'])),
}

levels, lv = {}, None
for line in (d / 'words.tsv').read_text().splitlines():
    if not line.strip() or line.startswith('# '):
        continue
    if re.fullmatch(r'#\d+', line):
        lv = line[1:]
        levels[lv] = []
    else:
        levels[lv].append(line.split('|'))

tpl = (d / 'template.html').read_text()
# once lingua/it.tsv exists, lingua/build.py builds the Korean and English pages (phrases, sentences, grammar)
moved = ('ko', 'en') if (root / 'lingua' / 'it.tsv').exists() else ()
if moved and (root / 'lingua' / 'it_pl.tsv').exists():
    moved += ('pl',)
for lang, P in PAGES.items():
    if lang in moved:
        continue
    W = {l: [dict(k=r[0], a=r[1], m=r[P['col']], **({'h': r[2]} if lang == 'ko' else {})) for r in rows] for l, rows in levels.items()}
    links = ' · '.join([f'<a href="../{q["dir"]}/">{n}</a>' for q, n in zip(PAGES.values(), ['한국어', 'Polski', 'English'])] + [f'<a href="../">{P["back"]}</a>'])
    rep = {'LANG': lang, 'TITLE': P['title'], 'DESC': P['desc'], 'URL': BASE + P['dir'] + '/', 'SUB': P['sub'], 'SAVED': P['saved'],
           'NOTE': P['note'], 'LINKS': links, 'SITE': 'it-' + lang,
           'L': json.dumps(dict(lang=lang, **P['L']), ensure_ascii=False), 'W': json.dumps(W, ensure_ascii=False, separators=(',', ':'))}
    out = tpl.replace('/*STYLE*/', STYLE)
    for k, v in rep.items():
        out = out.replace(f'/*{k}*/', v)
    (root / P['dir']).mkdir(exist_ok=True)
    (root / P['dir'] / 'index.html').write_text(out)
    print('built', P['dir'], sum(map(len, W.values())), 'words')
