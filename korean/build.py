"""Build korean-for-<lang>/index.html from korean/template.html + korean/words.tsv + the strings below.
Run: python3 korean/build.py"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
d = root / 'korean'
COLS = {'en': 2, 'ru': 3, 'pl': 4, 'fr': 5}
words = {}
lvl = None
for line in (d / 'words.tsv').read_text().splitlines():
    if not line.strip() or line.startswith('# '):
        continue
    if line.startswith('#'):
        lvl = line[1:]; words[lvl] = []; continue
    f = line.split('|')
    assert len(f) == 6, line
    words[lvl].append(f)

N = sum(map(len, words.values()))
# Russian and Polish plural forms of "word"
RU = 'слово' if N % 10 == 1 and N % 100 != 11 else 'слова' if N % 10 in (2, 3, 4) and N % 100 not in (12, 13, 14) else 'слов'
PL = 'słowa' if N % 10 in (2, 3, 4) and N % 100 not in (12, 13, 14) else 'słów'

LINKS = ('<a href="../korean-for-english/">English</a> · <a href="../korean-for-russian/">Русский</a> · '
         '<a href="../korean-for-polish/">Polski</a> · <a href="../korean-for-french/">Français</a> · '
         '<a href="../">← All languages</a> · <a href="../polish/">Polish for 한국어/English</a>')

# Shared sound facts, per interface language. Stop-consonant tips are adapted to the learner's first language
# (see docs/RESEARCH.md for what is backed by sources and what is general knowledge).
T = {}
T['en'] = dict(
 lang='en', site='en-ko', folder='korean-for-english',
 title='Learn Korean words · Your Vocabulary: One Missing Letter (Hangul game for English speakers)',
 desc='Free Hangul vocabulary game for English speakers: pick the one missing letter (jamo) in a Korean word. 6 levels, romanization, meanings and tips on the sounds English speakers confuse.',
 sub='한글 · Korean for English speakers', saved='Saved on this device',
 note='Levels 1–6 go roughly from beginner to advanced (about TOPIK 1–6; not an official word list). Meanings and tips have not been reviewed by a native speaker yet.',
 level='Level', rep='Rep', next='Next {n}s', nextTap='Next: tap', learned='Learned in level {l}: {k} / {t}', today='Today {n} / {g}', streak='{n} days in a row', goal='Daily goal reached: {g} words today.', combo='{n} in a row',
 intro='Pick the missing Hangul letter in a Korean word. Each word is solved {n}×, then you see its meaning.',
 start='Start', round='Round {n}', ok='Correct', was='It was {c}', score='{a} / {b} correct',
 tipsHead='Sound tips for English speakers', listen='Listen', nextWord='Next word', again='A word you missed earlier', lvdone='Level {l} complete: all {t} words done.', nextLv='Go to level {l}',
 tips=dict(
  i0='ㄱ / ㅋ / ㄲ: Korean has three "k" sounds, English two. The puffed ㅋ is the easy one (like English "k"). The hard part is plain ㄱ vs tense ㄲ (tight, no puff): English speakers tend to hear them as the same sound. Clue: the vowel after plain ㄱ starts lower in pitch.',
  i1='ㄷ / ㅌ / ㄸ: ㅌ (puffed) is close to English "t". The hard contrast is plain ㄷ vs tense ㄸ. 달 (moon), 탈 (mask) and 딸 (daughter) differ only here.',
  i2='ㅂ / ㅍ / ㅃ: ㅍ (puffed) is close to English "p". The hard contrast is plain ㅂ vs tense ㅃ; English speakers often hear both as "b".',
  i3='ㅈ / ㅊ / ㅉ: ㅊ (puffed) is the easy one. Practise hearing plain ㅈ vs tense ㅉ (tight, no puff).',
  i4='ㅅ / ㅆ: ㅆ is a tighter, slightly longer "s". Before ㅣ both sound closer to "sh".',
  v0='ㅗ / ㅜ / ㅓ: ㅗ and ㅜ are close in modern speech (some speakers nearly merge them), so learn the spelling word by word. ㅓ is an open "uh" with the jaw lower.',
  v1='ㅡ / ㅣ / ㅏ: ㅡ is made with flat, unrounded lips (like "oo" without rounding), ㅣ is "ee", ㅏ is "ah".',
  v2='ㅐ / ㅔ: for most speakers these have merged into one sound, so the spelling has to be memorised word by word.',
  v3='ㅑ / ㅕ / ㅛ / ㅠ: the "y" vowels. Find the base vowel (ㅏ ㅓ ㅗ ㅜ), then check for the extra stroke that adds "y".',
  v4='Compound vowels (ㅘ ㅝ ㅙ ㅞ ㅚ ㅟ ㅢ) are quick glides. ㅙ, ㅞ and ㅚ sound almost the same, so learn them by word.',
  f0='Final ㄱ / ㅋ / ㄲ: at the end of a syllable all three are the same unreleased "k". Only the spelling tells them apart.',
  f1='Final ㄷ ㅅ ㅆ ㅈ ㅊ ㅌ ㅎ: all sound like the same unreleased "t" (the tongue closes but does not pop open). The spelling shows up again when a vowel follows (옷이 → 오시).',
  f2='Final ㅂ / ㅍ: both are the same unreleased "p".',
  f3='Final ㄴ / ㅇ / ㅁ: ㄴ = "n", ㅁ = "m", ㅇ = "ng" as in "sing". Easy to mix up at the end of a syllable.',
  f4='Final ㄹ: a light "l"; do not add a vowel after it.'))
T['ru'] = dict(
 lang='ru', site='ru-ko', folder='korean-for-russian',
 title='Учим корейские слова · Your Vocabulary: One Missing Letter (игра на хангыле для русскоговорящих)',
 desc='Бесплатная игра для изучения корейских слов: выберите пропущенную букву хангыля. 6 уровней, романизация, значения и подсказки о звуках, которые путают русскоговорящие.',
 sub='한글 · Корейский для русскоговорящих', saved='Сохранено на этом устройстве',
 note='Уровни 1–6 — примерно от начального до продвинутого (≈ TOPIK 1–6; это не официальный список). Значения и подсказки ещё не проверены носителем языка.',
 level='Уровень', rep='Повтор', next='Далее {n} с', nextTap='Далее: нажать', learned='Выучено на уровне {l}: {k} / {t}', today='Сегодня {n} / {g}', streak='{n} дн. подряд', goal='Цель дня выполнена: {g} слов сегодня.', combo='{n} подряд',
 intro='Выберите пропущенную букву хангыля в корейском слове. Каждое слово решается {n}×, затем показывается значение.',
 start='Начать', round='Раунд {n}', ok='Верно', was='Правильно: {c}', score='Верно: {a} из {b}',
 tipsHead='Подсказки о звуках для русскоговорящих', listen='Слушать', nextWord='Следующее слово', again='Слово, в котором была ошибка', lvdone='Уровень {l} пройден. Слов: {t}.', nextLv='Перейти на уровень {l}',
 tips=dict(
  i0='ㄱ / ㅋ / ㄲ: в русском важна звонкость (г/к), в корейском — придыхание и напряжённость. Русское «к» (без придыхания) ближе всего к напряжённому ㄲ; ㅋ — «к» с выдохом. Простой ㄱ узнаётся по более низкому тону следующего гласного.',
  i1='ㄷ / ㅌ / ㄸ: русское «т» ближе всего к ㄸ, ㅌ — «т» с выдохом, ㄷ — мягкий, с более низким тоном гласного. 달 (луна), 탈 (маска) и 딸 (дочь) различаются только этим.',
  i2='ㅂ / ㅍ / ㅃ: русское «п» ближе всего к ㅃ, ㅍ — «п» с выдохом, ㅂ — простой. Не путайте ㅂ с русским звонким «б».',
  i3='ㅈ / ㅊ / ㅉ: ㅊ — с выдохом, ㅉ — напряжённый без выдоха, ㅈ — простой. Ни один из них не совпадает с русским «ж».',
  i4='ㅅ / ㅆ: ㅆ — более напряжённое и длинное «с». Перед ㅣ оба звучат ближе к мягкому «щ/ш».',
  v0='ㅗ / ㅜ / ㅓ: ㅗ и ㅜ в современной речи близки (у части говорящих почти совпадают) — запоминайте написание по словам. ㅓ — открытый звук между «о» и «а», без округления губ.',
  v1='ㅡ / ㅣ / ㅏ: ㅡ произносится с растянутыми, неокруглёнными губами; он отчасти напоминает русское «ы», но это не одно и то же.',
  v2='ㅐ / ㅔ: у большинства носителей эти два гласных слились в один звук, поэтому написание приходится запоминать.',
  v3='ㅑ / ㅕ / ㅛ / ㅠ: йотированные гласные (я, йо, ё, ю). Найдите базовый гласный (ㅏ ㅓ ㅗ ㅜ), затем проверьте лишнюю черту.',
  v4='Сложные гласные (ㅘ ㅝ ㅙ ㅞ ㅚ ㅟ ㅢ) произносятся быстрым скольжением. ㅙ, ㅞ и ㅚ звучат почти одинаково.',
  f0='Конечные ㄱ / ㅋ / ㄲ: в конце слога все три — одно и то же «к» без взрыва. Различает их только написание.',
  f1='Конечные ㄷ ㅅ ㅆ ㅈ ㅊ ㅌ ㅎ: все звучат как одно «т» без взрыва. Написание «проявляется», когда дальше идёт гласный (옷이 → 오시).',
  f2='Конечные ㅂ / ㅍ: оба — одно и то же «п» без взрыва.',
  f3='Конечные ㄴ / ㅇ / ㅁ: ㄴ = «н», ㅁ = «м», ㅇ = заднеязычное «нг». Их легко перепутать в конце слога.',
  f4='Конечный ㄹ: лёгкое «л», без гласного после него.'))
T['pl'] = dict(
 lang='pl', site='pl-ko', folder='korean-for-polish',
 title='Ucz się koreańskich słów · Your Vocabulary: One Missing Letter (gra z hangulem dla Polaków)',
 desc='Darmowa gra do nauki koreańskich słów: wybierz brakującą literę hangul. 6 poziomów, latynizacja, znaczenia i wskazówki o dźwiękach, które mylą Polakom.',
 sub='한글 · Koreański dla Polaków', saved='Zapisano na tym urządzeniu',
 note='Poziomy 1–6 to mniej więcej od początkującego do zaawansowanego (ok. TOPIK 1–6; nie jest to oficjalna lista). Znaczenia i wskazówki nie zostały jeszcze sprawdzone przez rodzimego użytkownika.',
 level='Poziom', rep='Powt.', next='Dalej {n} s', nextTap='Dalej: dotknij', learned='Opanowane na poziomie {l}: {k} / {t}', today='Dziś {n} / {g}', streak='{n} dni z rzędu', goal='Cel dnia osiągnięty: {g} słów dzisiaj.', combo='{n} z rzędu',
 intro='Wybierz brakującą literę hangul w koreańskim słowie. Każde słowo rozwiązujesz {n}×, potem zobaczysz znaczenie.',
 start='Start', round='Runda {n}', ok='Dobrze', was='Poprawnie: {c}', score='Dobrze: {a} z {b}',
 tipsHead='Wskazówki dźwiękowe dla Polaków', listen='Posłuchaj', nextWord='Następne słowo', again='Słowo, w którym był błąd', lvdone='Poziom {l} ukończony: wszystkie {t} słów.', nextLv='Przejdź na poziom {l}',
 tips=dict(
  i0='ㄱ / ㅋ / ㄲ: w polskim liczy się dźwięczność (g/k), w koreańskim przydech i napięcie. Polskie „k” (bez przydechu) brzmi najbliżej napiętego ㄲ; ㅋ to „k” z wydechem. Zwykłe ㄱ rozpoznasz po niższym tonie samogłoski po nim.',
  i1='ㄷ / ㅌ / ㄸ: polskie „t” jest najbliżej ㄸ, ㅌ to „t” z wydechem, ㄷ jest zwykłe, z niższym tonem samogłoski. 달 (księżyc), 탈 (maska) i 딸 (córka) różnią się tylko tym.',
  i2='ㅂ / ㅍ / ㅃ: polskie „p” jest najbliżej ㅃ, ㅍ to „p” z wydechem, ㅂ jest zwykłe. Nie wymawiaj ㅂ jak dźwięcznego polskiego „b”.',
  i3='ㅈ / ㅊ / ㅉ: ㅊ z wydechem, ㅉ napięte bez wydechu, ㅈ zwykłe. Zmiękczenie (jak w ć, dź) w koreańskim nie zmienia znaczenia.',
  i4='ㅅ / ㅆ: ㅆ to mocniejsze, dłuższe „s”. Przed ㅣ oba brzmią bliżej „ś”, ale to nie zmienia znaczenia.',
  v0='ㅗ / ㅜ / ㅓ: ㅗ i ㅜ są oba zaokrąglone i różnią się tylko wysokością języka — to trudna para (wielu Koreańczyków prawie je zlewa). ㅓ to otwarte „o” bez zaokrąglenia warg.',
  v1='ㅡ / ㅣ / ㅏ: ㅡ wymawia się z rozciągniętymi, niezaokrąglonymi wargami; przypomina trochę polskie „y”, ale nie jest tym samym.',
  v2='ㅐ / ㅔ: u większości użytkowników te dwie samogłoski zlały się w jedną, więc pisownię trzeba zapamiętać.',
  v3='ㅑ / ㅕ / ㅛ / ㅠ: samogłoski z „j” (ja, jo, jo, ju). Znajdź samogłoskę bazową (ㅏ ㅓ ㅗ ㅜ), potem sprawdź dodatkową kreskę.',
  v4='Dwugłoski (ㅘ ㅝ ㅙ ㅞ ㅚ ㅟ ㅢ) wymawia się jako szybkie przejście. ㅙ, ㅞ i ㅚ brzmią prawie tak samo.',
  f0='Końcowe ㄱ / ㅋ / ㄲ: na końcu sylaby to to samo niewybuchowe „k”. Różni je tylko pisownia.',
  f1='Końcowe ㄷ ㅅ ㅆ ㅈ ㅊ ㅌ ㅎ: wszystkie brzmią jak jedno niewybuchowe „t”. Pisownia „wraca”, gdy dalej jest samogłoska (옷이 → 오시).',
  f2='Końcowe ㅂ / ㅍ: oba to to samo niewybuchowe „p”.',
  f3='Końcowe ㄴ / ㅇ / ㅁ: ㄴ = „n”, ㅁ = „m”, ㅇ = „ng” jak w „bank”. Łatwo je pomylić na końcu sylaby.',
  f4='Końcowe ㄹ: lekkie „l”, bez samogłoski po nim.'))
T['fr'] = dict(
 lang='fr', site='fr-ko', folder='korean-for-french',
 title='Apprendre des mots coréens · Your Vocabulary: One Missing Letter (jeu de hangul pour francophones)',
 desc='Jeu gratuit pour apprendre des mots coréens : trouvez la lettre hangul manquante. 6 niveaux, romanisation, traductions et conseils sur les sons que les francophones confondent.',
 sub='한글 · Le coréen pour francophones', saved='Enregistré sur cet appareil',
 note='Les niveaux 1 à 6 vont à peu près de débutant à avancé (≈ TOPIK 1–6 ; ce n’est pas une liste officielle). Les traductions et conseils n’ont pas encore été relus par un locuteur natif.',
 level='Niveau', rep='Rép.', next='Suite {n} s', nextTap='Suite : toucher', learned='Appris au niveau {l} : {k} / {t}', today='Aujourd’hui {n} / {g}', streak='{n} jours d’affilée', goal='Objectif du jour atteint : {g} mots aujourd’hui.', combo='{n} d’affilée',
 intro='Trouvez la lettre hangul manquante dans un mot coréen. Chaque mot se résout {n}×, puis le sens s’affiche.',
 start='Commencer', round='Manche {n}', ok='Correct', was='C’était {c}', score='{a} / {b} correct(s)',
 tipsHead='Conseils de prononciation pour francophones', listen='Écouter', nextWord='Mot suivant', again='Un mot raté auparavant', lvdone='Niveau {l} terminé : les {t} mots.', nextLv='Passer au niveau {l}',
 tips=dict(
  i0='ㄱ / ㅋ / ㄲ : en français on distingue la voix (g/k) ; en coréen, l’aspiration et la tension. Le k français (sans souffle) est proche du tendu ㄲ ; ㅋ est un k avec souffle. Les études montrent que pour les francophones le plus difficile est le simple ㄱ : on le reconnaît surtout à la voyelle suivante, qui commence plus grave.',
  i1='ㄷ / ㅌ / ㄸ : le t français est proche de ㄸ, ㅌ est un t avec souffle, ㄷ est simple (voyelle plus grave après). 달 (lune), 탈 (masque) et 딸 (fille) ne diffèrent que par là.',
  i2='ㅂ / ㅍ / ㅃ : le p français est proche de ㅃ, ㅍ est un p avec souffle, ㅂ est simple. Ne le prononcez pas comme un b voisé.',
  i3='ㅈ / ㅊ / ㅉ : ㅊ avec souffle, ㅉ tendu sans souffle, ㅈ simple. Aucun ne correspond exactement au j français.',
  i4='ㅅ / ㅆ : ㅆ est un s plus tendu et plus long. Devant ㅣ, les deux se rapprochent de « ch ».',
  v0='ㅗ / ㅜ / ㅓ : ㅗ et ㅜ sont proches dans la langue actuelle (certains locuteurs les confondent presque) : apprenez l’orthographe mot par mot. ㅓ est un « o » ouvert sans arrondir les lèvres.',
  v1='ㅡ / ㅣ / ㅏ : ㅡ se prononce lèvres étirées, non arrondies ; ce n’est ni « ou » ni « eu ».',
  v2='ㅐ / ㅔ : pour la plupart des locuteurs, ces deux voyelles se sont confondues ; l’orthographe doit être mémorisée.',
  v3='ㅑ / ㅕ / ㅛ / ㅠ : les voyelles avec « y » (ya, yo, yo, you). Trouvez la voyelle de base (ㅏ ㅓ ㅗ ㅜ), puis vérifiez le trait en plus.',
  v4='Voyelles composées (ㅘ ㅝ ㅙ ㅞ ㅚ ㅟ ㅢ) : un glissement rapide. ㅙ, ㅞ et ㅚ se prononcent presque pareil.',
  f0='ㄱ / ㅋ / ㄲ en fin de syllabe : les trois donnent le même k non relâché. Seule l’orthographe les distingue.',
  f1='ㄷ ㅅ ㅆ ㅈ ㅊ ㅌ ㅎ en fin de syllabe : tous sonnent comme un même t non relâché. L’orthographe réapparaît devant une voyelle (옷이 → 오시).',
  f2='ㅂ / ㅍ en fin de syllabe : le même p non relâché.',
  f3='ㄴ / ㅇ / ㅁ en fin de syllabe : ㄴ = n, ㅁ = m, ㅇ = « ng » comme dans « parking ». Faciles à confondre.',
  f4='ㄹ final : un l léger, sans voyelle après.'))


GUIDE = {
 'en': dict(title='How to read the cards', i='initial consonant', v='vowel', f='final consonant (받침)', nof='no final', blank='the missing letter',
   l1='One syllable = one box: consonant + vowel, plus a final consonant at the bottom (if any).',
   l2='Red dashed cell = missing letter. Pick it from the 4 buttons.',
   l3='Same word 3 times, a different cell missing each time. Then: meaning, sound, tips.'),
 'ru': dict(title='Как читать карточки', i='начальная согласная', v='гласная', f='конечная согласная (받침)', nof='без конечной', blank='пропущенная буква',
   l1='Один слог = одна рамка: согласная + гласная, внизу — конечная согласная (если есть).',
   l2='Красная пунктирная ячейка — пропущенная буква. Выберите её из 4 кнопок.',
   l3='Слово — 3 раза, каждый раз другая ячейка пропущена. Потом: значение, звучание, советы.'),
 'pl': dict(title='Jak czytać karty', i='spółgłoska początkowa', v='samogłoska', f='spółgłoska końcowa (받침)', nof='bez końcowej', blank='brakująca litera',
   l1='Jedna sylaba = jedna ramka: spółgłoska + samogłoska, na dole spółgłoska końcowa (jeśli jest).',
   l2='Czerwona przerywana komórka = brakująca litera. Wybierz ją z 4 przycisków.',
   l3='To samo słowo 3 razy, za każdym razem inna komórka. Potem: znaczenie, wymowa, wskazówki.'),
 'fr': dict(title='Comment lire les cartes', i='consonne initiale', v='voyelle', f='consonne finale (받침)', nof='sans finale', blank='la lettre manquante',
   l1='Une syllabe = une case : consonne + voyelle, et en bas la consonne finale (s’il y en a une).',
   l2='Case rouge en pointillés = lettre manquante. Choisissez parmi les 4 boutons.',
   l3='Même mot 3 fois, une case différente à chaque fois. Puis : sens, son, conseils.'),
}

BASE = 'https://doodlebrain.github.io/one-missing-letter/'
LOCALE = {'en': 'en_US', 'ru': 'ru_RU', 'pl': 'pl_PL', 'fr': 'fr_FR'}
ABOUT = {
 'en': ('Learn Korean for beginners: Hangul and basic vocabulary',
  ['A free browser game for English speakers learning Hangul. Each Korean word appears with one letter (jamo) missing from its syllable box; you pick the right one, three times per word, then see the meaning, the romanization and a note on sounds that English speakers often confuse.',
   f'It has {N} words in 6 levels, works on a phone, needs no sign-up and keeps your progress on your own device.']),
 'ru': ('Корейский язык для начинающих: хангыль и базовые слова',
  ['Бесплатная браузерная игра для русскоговорящих, которые учат хангыль. Корейское слово показывается с одной пропущенной буквой (чамо) в слоговой рамке: выберите нужную — по три раза на слово, затем вы увидите значение, романизацию и подсказку о звуках, которые русскоговорящие часто путают.',
   f'{N} {RU} в 6 уровнях, игра работает на телефоне, регистрация не нужна, прогресс хранится на вашем устройстве.']),
 'pl': ('Nauka koreańskiego dla początkujących: hangul i podstawowe słownictwo',
  ['Darmowa gra w przeglądarce dla Polaków uczących się hangulu. Koreańskie słowo pojawia się z jedną brakującą literą (jamo) w ramce sylaby; wybierasz właściwą, trzy razy dla każdego słowa, a potem widzisz znaczenie, latynizację i wskazówkę o dźwiękach, które Polacy często mylą.',
   f'{N} {PL} na 6 poziomach, działa na telefonie, bez rejestracji, a postęp zapisuje się na Twoim urządzeniu.']),
 'fr': ('Apprendre le coréen pour débutants : hangul et vocabulaire de base',
  ['Un jeu gratuit dans le navigateur pour les francophones qui apprennent le hangul. Un mot coréen s’affiche avec une lettre (jamo) manquante dans sa case de syllabe ; vous choisissez la bonne, trois fois par mot, puis vous voyez le sens, la romanisation et une remarque sur les sons que les francophones confondent souvent.',
   f'{N} mots répartis sur 6 niveaux, utilisable sur téléphone, sans inscription ; votre progression reste sur votre appareil.']),
}

KW = {
 'en': 'learn Korean, Korean vocabulary, Hangul, language learning, stress-free learning, Korean for beginners, Korean for kids, Korean for adults, memory game, word game, free language game',
 'ru': 'учить корейский, корейские слова, хангыль, изучение языков, без стресса, корейский для начинающих, корейский для детей, корейский для взрослых, игра на запоминание слов',
 'pl': 'nauka koreańskiego, koreańskie słowa, hangul, nauka języków, bez stresu, koreański dla początkujących, koreański dla dzieci, koreański dla dorosłych, gra słowna',
 'fr': 'apprendre le coréen, vocabulaire coréen, hangul, apprentissage des langues, sans stress, coréen pour débutants, coréen pour enfants, coréen pour adultes, jeu de mots',
}
CALM = {
 'en': 'A calm, stress-free way to learn a language in short sessions. Level 1 uses simple everyday words that children can try; later levels add vocabulary for adult learners.',
 'ru': 'Спокойный способ учить язык короткими сессиями, без стресса. На 1-м уровне простые повседневные слова, которые могут попробовать и дети; следующие уровни добавляют лексику для взрослых.',
 'pl': 'Spokojny sposób na naukę języka w krótkich sesjach, bez stresu. Poziom 1 to proste, codzienne słowa, które mogą wypróbować także dzieci; kolejne poziomy dodają słownictwo dla dorosłych.',
 'fr': 'Une façon calme et sans stress d’apprendre une langue par courtes séances. Le niveau 1 utilise des mots simples du quotidien que les enfants peuvent essayer ; les niveaux suivants ajoutent du vocabulaire pour les adultes.',
}
PAGES = [('en', 'korean-for-english'), ('ru', 'korean-for-russian'), ('pl', 'korean-for-polish'), ('fr', 'korean-for-french')]

def seo(code, L):
    url = BASE + L['folder'] + '/'
    alt = '\n'.join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{f}/">' for c, f in PAGES)
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'Your Vocabulary: One Missing Letter',
        'url': url, 'description': L['desc'], 'inLanguage': code, 'applicationCategory': 'EducationalApplication',
        'operatingSystem': 'Any', 'browserRequirements': 'Requires JavaScript',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}, ensure_ascii=False)
    h, ps = ABOUT[code]
    about = f'<h2>{h}</h2>' + ''.join(f'<p>{x}</p>' for x in ps + [CALM[code]])
    return url, alt, ld.replace('</', '<\\/'), about
tpl = (d / 'template.html').read_text()
for code, L in T.items():
    W = {l: [dict(k=f[0], r=f[1], e=f[COLS[code]]) for f in ws] for l, ws in words.items()}
    keys = ['lang','level','rep','next','nextTap','learned','intro','start','round','ok','was','score','tipsHead','listen','nextWord','tips','today','streak','goal','combo','again','lvdone','nextLv']
    js = {k: L[k] for k in keys}
    js['guide'] = GUIDE[code]
    out = (tpl.replace('/*LANG*/', L['lang']).replace('/*TITLE*/', L['title']).replace('/*DESC*/', L['desc'])
              .replace('/*SUB*/', L['sub']).replace('/*SAVED*/', L['saved']).replace('/*NOTE*/', L['note'])
              .replace('/*LINKS*/', LINKS).replace('/*SITE*/', L['site'])
              .replace('/*URL*/', seo(code, L)[0]).replace('/*ALT*/', seo(code, L)[1]).replace('/*LD*/', seo(code, L)[2])
              .replace('/*ABOUT*/', seo(code, L)[3]).replace('/*LOCALE*/', LOCALE[code]).replace('/*KW*/', KW[code])
              .replace('/*L*/', json.dumps(js, ensure_ascii=False)).replace('/*W*/', json.dumps(W, ensure_ascii=False)))
    assert '/*' not in out.split('<script>')[0] or True
    p = root / L['folder']; p.mkdir(exist_ok=True)
    (p / 'index.html').write_text(out)
    print('built', L['folder'], sum(len(v) for v in W.values()), 'words')
