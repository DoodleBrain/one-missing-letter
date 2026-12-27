# Builds spanish-for-{korean,english}/ and greek-for-korean/ from template.html + es.tsv / el.tsv.
# Run: python3 lingua/build.py
import json, pathlib, re, sys
d = pathlib.Path(__file__).parent
sys.path.insert(0, str(d))
from hangul import hangul
from ipa import ipa
import grammar
from pron import pron
sys.path.append(str(d.parent / 'italian'))
from tips import TIPS
from extra import extras, notes, quiz, talk, polish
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
    'it': dict(tts='it-IT', pools=['aeiou', 'àèéìòù', 'bcdfghlmnpqrstvz'], groups=['aeiou', 'àèéìòù', 'cgqkz', 'dtbp', 'vfbp', 'mnrl', 'szcx', 'hgcq', 'lrin'], daily=10),
    'de': dict(tts='de-DE', pools=['aeiou', 'äöü', 'bcdfghklmnprstvwz'], groups=['aeiou', 'äöü', 'aä', 'oö', 'uü', 'bpdt', 'gkc', 'szßx', 'fvw', 'mnrl', 'eiy']),
    'el': dict(tts='el-GR', pools=['αεηιουω', 'άέήίόύώ', 'βγδζθκλμνπρστφχ'], groups=['ηιυε', 'οω', 'αε', 'ήίύέ', 'όώ', 'άέ', 'δθτ', 'βφπ', 'γχκ', 'λρ', 'μν', 'σςζξψ']),
}
KO = dict(tabs=dict(w='단어', p='구문', s='문장', g='문법', c='회화', r='발음'), rep='반복', more='이어서 배우기', ex='예문', why='문법 설명',
          tk=dict(intro='상대의 말(👂)은 먼저 듣고 나서 펼치세요. 내 말(🗣)은 뜻을 보고 먼저 말해 본 뒤 펼치세요. 기계 음성은 실제 사람보다 또렷해요.', they='상대가 말해요', fast='🔊 실전 속도', slow='🐢 천천히', show='펼치기'), bl='빈칸 {n}', auto='자동 {v}', on='켬', off='끔',
          lvmsg=dict(streak='연속 정답 {n}/3', probe='도전 · {l} (한 단계 위)', nup='도전 2번 통과! {l}로 올라가요.', nok='도전 성공 ({l} {n}/2)', nno='{l}은 아직 어려워요. {m}로 돌아가요.', ndown='연속으로 틀려서 {l}로 내려가요.'), redo='↻ 다시 풀기',
          log='공부 기록', q='검색', none='아직 기록이 없어요.', nomatch='찾는 것이 없어요.', logHint='누르면 다시 풀 수 있어요.', sorts=['최근 공부순', '가나다(글자)순', '많이 틀린 순'], right='정답 {ok}/{n}',
          gp=dict(views=['✎ 연습', '📖 설명', '🎲 복습'], all='전체 항목', ask='알맞은 말은?', done='푼 문제', tip='💡 뜻 보기', good='맞았어요!', bad='아쉬워요. 세 문제 뒤에 다시 나와요.', next='다음',
                  test='복습 테스트', none='아직 배운 문제가 없어요. 연습을 먼저 풀어 보세요.', about='배운 {n}개 중에서 {m}문제가 랜덤으로 나와요. 틀렸던 것과 복습할 때가 된 것이 더 자주 나와요. 정답은 끝나면 보여 줘요.',
                  toq='연습하러 가기', start='시작', see='결과 보기', result='결과', again='틀린 것만 다시', fresh='새 테스트', yours='내가 고른 답'),
          mv=dict(h='공부 기록 옮기기 · 백업', from_='지금 기기에서 (보내는 쪽)', to='새 기기에서 (받는 쪽)', c='① 내보내기 (복사)', v='② 붙여넣기', i='③ 적용', ph='기록이 여기에 보여요',
                  ok='복사했어요 ({n}개). 새 기기에서 ②, ③을 누르세요.', sel='칸의 글자를 모두 선택해서 복사하세요 ({n}개).', pasted='붙여넣었어요. ③ 적용을 누르세요.', hold='칸을 길게 눌러 "붙여넣기"를 한 뒤 ③ 적용을 누르세요.',
                  got='적용했어요: {n}개', bad='이 게임의 기록이 아니거나 일부가 잘렸어요. ①부터 다시 해 주세요.'),  next='다음 {n}초', nextTap='넘김 수동', learned='{l} 학습: {k} / {t}',
          intro='빠진 글자를 골라요. 다 풀면 뜻과 발음이 나와요.', start='시작', ok='정답', was='정답은 {c}', score='{a} / {b} 정답', listen='듣기', nextWord='다음')
EN = dict(tabs=dict(w='Words', p='Phrases', s='Sentences', g='Grammar', c='Talk'), rep='Rep', more='Learn it with', ex='Example', why='Grammar note',
          tk=dict(intro='Listen before opening their lines (👂). For your lines (🗣), try saying it first. The computer voice is clearer than real people.', they='They say', fast='🔊 Fast', slow='🐢 Slow', show='Show'), bl='Blanks {n}', auto='Auto {v}', on='on', off='off',
          lvmsg=dict(streak='In a row: {n}/3', probe='Challenge · {l} (one level up)', nup='Two challenges passed. Level up to {l}!', nok='Challenge passed ({l} {n}/2)', nno='{l} is still tough. Back to {m}.', ndown='Three misses in a row. Back to {l}.'), redo='↻ Again',
          log='Study log', q='Search', none='Nothing studied yet.', nomatch='No match.', logHint='Tap an item to solve it again.', sorts=['Last studied', 'A to Z', 'Most missed'], right='{ok}/{n} right',
          gp=dict(views=['✎ Practice', '📖 Explain', '🎲 Review'], all='All topics', ask='Which fits?', done='Done', tip='💡 Show the meaning', good='Correct!', bad='Not quite. It comes back after three others.', next='Next',
                  test='Review test', none='Nothing learned yet. Try some practice first.', about='{m} random questions out of the {n} you have learned. Missed and due ones come up more often. Answers are shown at the end.',
                  toq='Go to practice', start='Start', see='See the result', result='Result', again='Missed ones again', fresh='New test', yours='Your answer'),
          mv=dict(h='Move or back up your record', from_='On this device (sending)', to='On the new device (receiving)', c='1. Export (copy)', v='2. Paste', i='3. Apply', ph='Your record appears here',
                  ok='Copied ({n}). On the new device press 2 and 3.', sel='Select all the text in the box and copy it ({n}).', pasted='Pasted. Now press 3, Apply.', hold='Press and hold the box, choose "Paste", then press 3, Apply.',
                  got='Applied: {n}', bad='This is not a record of this game, or part of it is missing. Start again from 1.'),  next='Next {n}s', nextTap='Next: tap', learned='Learned in {l}: {k} / {t}',
          intro='Pick the missing letter. Meaning and reading appear at the end.', start='Start', ok='Correct', was='It was {c}', score='{a} / {b} correct', listen='Listen', nextWord='Next')
# Italian only: daily goal, streak of days, level complete
DAILY = {'ko': dict(tipsHead='발음 팁', today='오늘 {n} / {g}', days='{n}일 연속', goal='오늘 목표 {g}개 달성!', combo='{n}번 연속', weak='전에 틀렸던 단어', lvdone='{l} 완료: 단어 {t}개를 모두 풀었어요.', nextLv='{l}로 가기'),
         'en': dict(tipsHead='Sound tips', today='Today {n} / {g}', days='{n} days in a row', goal='Daily goal reached: {g} today.', combo='{n} in a row', weak='A word you missed earlier', lvdone='Level {l} complete: all {t} words done.', nextLv='Go to level {l}'),
         'pl': dict(tipsHead='Wskazówki dźwiękowe', today='Dziś {n} / {g}', days='{n} dni z rzędu', goal='Cel dnia osiągnięty: {g}.', combo='{n} z rzędu', weak='Słowo, w którym był błąd', lvdone='Poziom {l} ukończony: wszystkie słowa ({t}).', nextLv='Przejdź na {l}')}
PL = dict(tabs=dict(w='Słowa', p='Wyrażenia', s='Zdania', g='Gramatyka', c='Rozmowy'), rep='Powt.', more='Ucz się dalej', ex='Przykład', why='Gramatyka', redo='↻ Jeszcze raz',
          next='Dalej {n} s', nextTap='Dalej: dotknij', learned='Opanowane {l}: {k} / {t}', intro='Wybierz brakującą literę. Na końcu zobaczysz znaczenie.', start='Start', ok='Dobrze', was='Poprawnie: {c}', score='Dobrze: {a} z {b}', listen='Posłuchaj', nextWord='Dalej',
          bl='Luki {n}', auto='Auto {v}', on='wł.', off='wył.',
          lvmsg=dict(streak='Z rzędu: {n}/3', probe='Wyzwanie · {l} (poziom wyżej)', nup='Dwa wyzwania zaliczone. Awans na {l}!', nok='Wyzwanie zaliczone ({l} {n}/2)', nno='{l} jest jeszcze trudny. Wracamy na {m}.', ndown='Trzy błędy z rzędu. Wracamy na {l}.'),
          tk=dict(intro='', they='Rozmówca', fast='🔊 Szybko', slow='🐢 Wolno', show='Pokaż'),
          gp=dict(views=['✎ Ćwiczenia', '📖 Objaśnienia', '🎲 Powtórka'], all='Wszystkie tematy', ask='Co pasuje?', done='Zrobione', tip='💡 Znaczenie', good='Dobrze!', bad='Niestety. Wróci za trzy pytania.', next='Dalej', test='Test', none='Jeszcze nic.', about='{m} / {n}', toq='Do ćwiczeń', start='Start', see='Wynik', result='Wynik', again='Tylko błędne', fresh='Nowy test', yours='Twoja odpowiedź'),
          log='Historia nauki', q='Szukaj', none='Jeszcze nic.', nomatch='Brak wyników.', logHint='Dotknij, aby rozwiązać jeszcze raz.', sorts=['Ostatnio', 'A–Z', 'Najczęściej błędne'], right='{ok}/{n} dobrze',
          mv=dict(h='Przenieś lub zapisz historię', from_='Na tym urządzeniu (wysyłasz)', to='Na nowym urządzeniu (odbierasz)', c='1. Eksportuj (kopiuj)', v='2. Wklej', i='3. Zastosuj', ph='Tu pojawi się historia',
                  ok='Skopiowano ({n}). Na nowym urządzeniu naciśnij 2 i 3.', sel='Zaznacz cały tekst w polu i skopiuj ({n}).', pasted='Wklejono. Teraz naciśnij 3.', hold='Przytrzymaj pole, wybierz „Wklej”, potem naciśnij 3.',
                  got='Zastosowano: {n}', bad='To nie jest historia tej gry albo brakuje fragmentu. Zacznij od 1.'))
NOTE_KO = '단어·뜻·문법 설명은 AI가 썼고 원어민 검수를 받지 않았어요. 한글 발음은 규칙으로 자동 생성한 근사치예요.'
PAGES = [
    dict(dir='spanish-for-korean', lang='es', ui='ko', site='es-ko', sub='스페인어 · 한국어 사용자용', title='스페인어 단어 게임 (빠진 글자 하나) · 한국어 사용자용', desc='스페인어 단어·구문·문장에서 빠진 글자를 고르는 무료 게임. 뜻, 한글 발음, 문법. 가입 없이.'),
    dict(dir='spanish-for-english', lang='es', ui='en', site='es-en', sub='Spanish · for English speakers', title='Spanish vocabulary game: one missing letter', desc='Free game: pick the missing letter in Spanish words, phrases and sentences. Meaning and grammar notes. No sign-up.'),
    dict(dir='greek-for-korean', lang='el', ui='ko', site='el-ko', sub='그리스어 · 한국어 사용자용', title='그리스어 단어 게임 (빠진 글자 하나) · 한국어 사용자용', desc='그리스어 단어·구문·문장에서 빠진 글자를 고르는 무료 게임. 뜻, 한글 발음, 알파벳과 격변화. 가입 없이.'),
]
# German (for Korean speakers first) joins once its content file exists
if (d / 'de.tsv').exists():
    PAGES.append(dict(dir='german-for-korean', lang='de', ui='ko', site='de-ko', sub='독일어 · 한국어 사용자용', title='독일어 단어 게임 (빠진 글자 하나) · 한국어 사용자용', desc='독일어 단어·구문·문장에서 빠진 글자를 고르는 무료 게임. 뜻, 한글 발음, 문법. 가입 없이.'))
# Italian joins once its content file exists. The pages keep their storage key (omli-<ui>), so old records stay.
if (d / 'it.tsv').exists():
    PAGES += [
        dict(dir='italian-for-korean', lang='it', ui='ko', site='it-ko', key='omli-ko', sub='이탈리아어 · 한국어 사용자용', title='이탈리아어 단어 게임 (빠진 글자 하나) · 한국어 사용자용', desc='이탈리아어 단어·구문·문장에서 빠진 글자를 고르는 무료 게임. 뜻, 한글 발음, 발음 팁, 문법. 가입 없이.'),
        dict(dir='italian-for-english', lang='it', ui='en', site='it-en', key='omli-en', sub='Italian · for English speakers', title='Italian vocabulary game: one missing letter', desc='Free game: pick the missing letter in Italian words, phrases and sentences. Meaning, sound tips and grammar. No sign-up.'),
    ]
# the Polish page needs the Polish translations too
if (d / 'it.tsv').exists() and (d / 'it_pl.tsv').exists():
    PAGES.append(dict(dir='italian-for-polish', lang='it', ui='pl', site='it-pl', key='omli-pl', sub='Włoski · dla mówiących po polsku', title='Włoskie słówka: brakująca litera · dla Polaków', desc='Darmowa gra: brakująca litera we włoskich słowach, wyrażeniach i zdaniach. Znaczenie, wskazówki, gramatyka. Bez rejestracji.'))
PL_OLD = {r[0]: r[5] for r in (l.split('|') for l in (root / 'italian/words.tsv').read_text().splitlines()) if len(r) == 6}

def translated(raw, pl):
    """rows with the Polish meaning in the English column; an item without one is not shown"""
    out = {}
    for sec, levels in raw.items():
        have = {**(PL_OLD if sec == 'w' else {}), **pl[sec.upper()]}
        out[sec] = {lv: [[*r[:3], have[r[0]]] for r in rs if r[0] in have] for lv, rs in levels.items()}
        out[sec] = {lv: rs for lv, rs in out[sec].items() if rs}
    return out

# hand-written Korean readings of the first Italian words; the rest come from the rules in hangul.py
IT_READ = {r[0]: r[2] for r in (l.split('|') for l in (root / 'italian/words.tsv').read_text().splitlines()) if len(r) == 6}

def reading(lang, text):
    return IT_READ.get(text) if lang == 'it' and text in IT_READ else hangul(lang, text)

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
    pl = polish(lang) if ui == 'pl' else None
    if pl:
        raw = translated(raw, pl)
    X = extras(lang, ui, raw, pl)
    N = notes(lang, ui, raw, pl)
    words = dict(ko=KO, en=EN, pl=PL)[ui]
    data = {sec: {lv: [dict(k=r[0], a=r[1], h=reading(lang, r[0]) if ui == 'ko' else '', m=r[2] if ui == 'ko' else r[3], x=X[sec, r[0]], **({'i': ipa(r[0])} if lang == 'el' else {}), **N.get((sec, r[0]), {})) for r in rows] for lv, rows in lv_.items()} for sec, lv_ in raw.items()}
    if lang == 'it':
        others = [(q, n) for q, n in (('korean', '한국어'), ('polish', 'Polski'), ('english', 'English'))]
        links = [f'<a href="../italian-for-{q}/">{n}</a>' for q, n in others]
    else:
        links = [f'<a href="../{q["dir"]}/">{q["sub"]}</a>' for q in PAGES if q is not P and q['lang'] != 'it']
    links = ' · '.join(links + [f'<a href="../">{dict(ko="← 모든 언어", en="← All languages", pl="← Wszystkie języki")[ui]}</a>'])
    rep = {'LANG': ui, 'TITLE': P['title'], 'DESC': P['desc'], 'URL': BASE + P['dir'] + '/', 'SUB': P['sub'],
           'SAVED': dict(ko='이 기기에 저장돼요', en='Saved on this device', pl='Zapisane na tym urządzeniu')[ui],
           'NOTE': dict(ko=NOTE_KO, en='Words, meanings and grammar notes were written by AI and have not been reviewed by a native speaker.', pl='Słowa, tłumaczenia i objaśnienia napisała AI; nie sprawdził ich native speaker.')[ui],
           'LINKS': links, 'SITE': P['site'], 'GRAM': grammar.it_pl() if ui == 'pl' else getattr(grammar, lang)(ui == 'ko'), 'PRON': pron() if lang == 'el' else '',
           'L': json.dumps(dict(site=P['site'], **words, **LANG[lang], **({'key': P['key'], 'tips': TIPS[ui], **DAILY[ui]} if lang == 'it' else {})), ensure_ascii=False),
           'DATA': json.dumps(data, ensure_ascii=False, separators=(',', ':')),
           'QUIZ': json.dumps({} if pl else quiz(lang, ui), ensure_ascii=False, separators=(',', ':')),
           'TALK': json.dumps([] if pl else talk(lang, ui, lambda s: reading(lang, s)), ensure_ascii=False, separators=(',', ':'))}
    out = tpl.replace('/*STYLE*/', STYLE)
    for k, v in rep.items():
        out = out.replace(f'/*{k}*/', v)
    (root / P['dir']).mkdir(exist_ok=True)
    (root / P['dir'] / 'index.html').write_text(out)
    print('built', P['dir'], {s: sum(map(len, v.values())) for s, v in data.items()})
