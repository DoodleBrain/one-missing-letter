def table(head, rows):
    return '<table><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r.split('|')) + '</tr>' for r in rows) + '</table>'

def es(ko):
    t = lambda a, b: a if ko else b
    who = ['yo', 'tú', 'él / ella', 'nosotros', 'vosotros', 'ellos']
    return ''.join([
        f'<h2>{t("명사의 성과 관사", "Gender and articles")}</h2>',
        table(['', t('남성', 'masc.'), t('여성', 'fem.')], [t('정관사', 'the') + '|el libro · los libros|la casa · las casas', t('부정관사', 'a') + '|un libro|una casa']),
        f'<p>{t("-o는 대체로 남성, -a·-ción은 대체로 여성. 예외: el día, la mano.", "-o is usually masculine, -a and -ción feminine. Exceptions: el día, la mano.")}</p>',
        f'<h2>{t("규칙동사 현재형", "Regular present tense")}</h2>',
        table(['', 'hablar', 'comer', 'vivir'], [f'{w}|{a}|{b}|{c}' for w, a, b, c in zip(who, 'hablo hablas habla hablamos habláis hablan'.split(), 'como comes come comemos coméis comen'.split(), 'vivo vives vive vivimos vivís viven'.split())]),
        f'<h2>{t("과거 두 시제", "Two past tenses")}</h2><p>{t("단순과거(indefinido)는 끝난 한 번의 일(ayer comí), 불완료과거(imperfecto)는 과거의 습관·배경·상태(de niño comía).", "Preterite: a finished event (ayer comí). Imperfect: habit, background, state (de niño comía).")} Mientras cocinaba, llamaron. ({t("내가 요리하는 동안 전화가 왔어요.", "While I was cooking, they called.")})</p>',
        table(['', 'indefinido', 'imperfecto'], [f'{w}|{a}|{b}' for w, a, b in zip(who, 'hablé hablaste habló hablamos hablasteis hablaron'.split(), 'hablaba hablabas hablaba hablábamos hablabais hablaban'.split())]),
        f'<h2>ser · estar</h2><p>{t("ser: 정체·성질 / estar: 위치·상태", "ser: identity and qualities / estar: place and state")}</p>',
        table(['', 'ser', 'estar', 'tener', 'ir'], [f'{w}|{a}|{b}|{c}|{d}' for w, a, b, c, d in zip(who, 'soy eres es somos sois son'.split(), 'estoy estás está estamos estáis están'.split(), 'tengo tienes tiene tenemos tenéis tienen'.split(), 'voy vas va vamos vais van'.split())]),
        f'<h2>{t("전치사", "Prepositions")}</h2>',
        table(['', t('뜻', 'meaning'), t('예', 'example')], [f'a|{t("~로, ~에게", "to")}|voy a casa', f'de|{t("~의, ~에서", "of, from")}|soy de Corea', f'en|{t("~에, ~로(교통)", "in, on, by")}|en la mesa', f'con|{t("~와 함께", "with")}|café con leche', f'por|{t("~때문에, ~동안, ~을 통해", "because of, through")}|por la noche', f'para|{t("~를 위해, ~용", "for")}|para ti']),
        f'<h2>{t("발음 메모", "Sound notes")}</h2><p>{t("h는 소리가 없어요. j, ge, gi는 ㅎ, ll은 야·예 계열, ñ은 냐 계열, rr은 굴리는 소리예요. c(e,i)·z는 중남미식 ㅅ으로 적었어요(스페인에서는 영어 th에 가까워요).", "h is silent; j and ge/gi sound like h; ll like y; ñ like ny; rr is rolled. c(e,i) and z are shown Latin American style (in Spain, like th).")}</p>',
    ])

def el(ko):
    return ''.join([
        '<h2>격변화 (관사와 함께)</h2><p>주격: 주어 · 속격: ~의 · 대격: 목적어, 전치사 뒤 · 호격: 부를 때</p>',
        table(['', '남성 (친구)', '여성 (고양이)', '중성 (아이)'], ['주격|ο φίλος|η γάτα|το παιδί', '속격|του φίλου|της γάτας|του παιδιού', '대격|τον φίλο|τη γάτα|το παιδί', '호격|φίλε|γάτα|παιδί', '복수 주격|οι φίλοι|οι γάτες|τα παιδιά', '복수 속격|των φίλων|των γατών|των παιδιών', '복수 대격|τους φίλους|τις γάτες|τα παιδιά']),
        '<h2>동사 현재형</h2>', table(['', 'είμαι (~이다)', 'έχω (가지다)', 'μιλάω (말하다)'], ['나|είμαι|έχω|μιλάω', '너|είσαι|έχεις|μιλάς', '그/그녀|είναι|έχει|μιλάει', '우리|είμαστε|έχουμε|μιλάμε', '너희|είστε|έχετε|μιλάτε', '그들|είναι|έχουν|μιλάνε']),
        '<h2>동사의 상: 미완료 / 완료</h2><p>미완료: 반복·진행 (διάβαζα 읽고 있었다) · 완료: 한 번 끝냄 (διάβασα 다 읽었다)</p>',
        table(['', '미완료 (반복·진행)', '완료 (한 번)'], ['과거|διάβαζα, έγραφα|διάβασα, έγραψα', '미래|θα διαβάζω, θα γράφω|θα διαβάσω, θα γράψω', 'να + 동사|να διαβάζω, να γράφω|να διαβάσω, να γράψω']),
        '<p>완료형(διαβάσω, γράψω)은 혼자 못 쓰고 θα, να, αν, όταν 같은 말 뒤에 와요.</p>',
        table(['예문', '뜻'], ['Κάθε μέρα διαβάζω εφημερίδα.|매일 신문을 읽어요.', 'Χθες διάβασα όλο το βιβλίο.|어제 책 한 권을 다 읽었어요.', 'Αύριο θα σου γράψω.|내일 너에게 쓸게.', 'Έγραφα αυτό το email πολλή ώρα.|이 메일을 오래 쓰고 있었어요.']),
        '<p>흔한 실수: Χθες διάβαζα όλο το βιβλίο → Χθες διάβασα όλο το βιβλίο (끝낸 일은 완료)</p>',
        '<p>그리스어의 물음표는 ; 예요.</p>',
    ])

def it(ko):
    t = lambda a, b: a if ko else b
    ex = ['Ho mangiato una pizza.|피자를 먹었어요.|I ate a pizza.', 'Maria è andata a Roma.|마리아는 로마에 갔어요.|Maria went to Rome.', 'I ragazzi sono arrivati.|아이들이 도착했어요.|The boys have arrived.', 'Mi sono svegliato alle sette.|7시에 깼어요.|I woke up at seven.']
    return ''.join([
        '<h2>passato prossimo: essere / avere</h2>',
        f'<p>{t("대부분의 동사는 avere를 써요. andare·venire·arrivare 같은 이동 동사, 상태 변화, 재귀동사는 essere를 써요(camminare·viaggiare는 avere). essere를 쓰면 과거분사를 주어의 성·수에 맞춰요.", "Most verbs take avere. Verbs like andare, venire, arrivare, change of state and reflexive verbs take essere (but camminare, viaggiare take avere). With essere, the participle agrees with the subject.")}</p>',
        table([t('예문', 'Example'), t('뜻', 'Meaning')], [f"{a}|{t(b, c)}" for a, b, c in (x.split('|') for x in ex)]),
        f'<h2>{t("과거 두 시제", "Two past tenses")}</h2><p>{t("passato prossimo는 끝난 일(ieri ho mangiato), imperfetto는 과거의 습관·배경·상태(da bambino mangiavo).", "Passato prossimo: a finished event (ieri ho mangiato). Imperfetto: habit, background, state (da bambino mangiavo).")} Mentre cucinavo, hanno chiamato. ({t("내가 요리하는 동안 전화가 왔어요.", "While I was cooking, they called.")})</p>',
        table(['parlare', 'passato prossimo', 'imperfetto'], ['io|ho parlato|parlavo', 'tu|hai parlato|parlavi', 'lui / lei|ha parlato|parlava', 'noi|abbiamo parlato|parlavamo', 'voi|avete parlato|parlavate', 'loro|hanno parlato|parlavano']),
        f'<p>{t("흔한 실수", "Common mistake")}: Ho andato → Sono andato</p>',
    ])

def de(ko):
    t = lambda a, b: a if ko else b
    return ''.join([
        f'<h2>{t("명사의 성과 정관사", "Gender and the definite article")}</h2>',
        table(['', t('남성', 'masc.'), t('여성', 'fem.'), t('중성', 'neut.'), t('복수', 'plural')], [f'{t("1격 (주격)", "Nom.")}|der|die|das|die', f'{t("4격 (대격)", "Acc.")}|den|die|das|die', f'{t("3격 (여격)", "Dat.")}|dem|der|dem|den', f'{t("2격 (속격)", "Gen.")}|des|der|des|der']),
        f'<p>{t("명사는 대문자로 쓰고, 관사와 함께 외워요.", "Nouns are written with a capital; learn each with its article.")}</p>',
        f'<h2>{t("현재형", "Present tense")}</h2>',
        table(['', 'machen', 'sein', 'haben'], ['ich|mache|bin|habe', 'du|machst|bist|hast', 'er / sie / es|macht|ist|hat', 'wir|machen|sind|haben', 'ihr|macht|seid|habt', 'sie / Sie|machen|sind|haben']),
        f'<h2>{t("어순", "Word order")}</h2><p>{t("평서문에서 동사는 두 번째 자리에 와요. 종속절에서는 동사가 맨 끝에 와요.", "In a main clause the verb is in second place; in a subordinate clause it goes to the end.")}</p>',
    ])

def it_pl():
    return ''.join([
        '<h2>passato prossimo: essere / avere</h2>',
        '<p>Większość czasowników łączy się z avere. Czasowniki ruchu, takie jak andare, venire, arrivare, czasowniki zmiany stanu i zwrotne łączą się z essere (ale camminare, viaggiare z avere). Przy essere imiesłów zgadza się z podmiotem.</p>',
        table(['Przykład', 'Znaczenie'], ['Ho mangiato una pizza.|Zjadłem pizzę.', 'Maria è andata a Roma.|Maria pojechała do Rzymu.', 'I ragazzi sono arrivati.|Chłopcy przyjechali.', 'Mi sono svegliato alle sette.|Obudziłem się o siódmej.']),
        '<h2>Dwa czasy przeszłe</h2><p>Passato prossimo: zakończone zdarzenie (ieri ho mangiato). Imperfetto: zwyczaj, tło, stan (da bambino mangiavo). Mentre cucinavo, hanno chiamato. (Kiedy gotowałem, zadzwonili.)</p>',
        table(['parlare', 'passato prossimo', 'imperfetto'], ['io|ho parlato|parlavo', 'tu|hai parlato|parlavi', 'lui / lei|ha parlato|parlava', 'noi|abbiamo parlato|parlavamo', 'voi|avete parlato|parlavate', 'loro|hanno parlato|parlavano']),
        '<p>Częsty błąd: Ho andato → Sono andato</p>',
    ])
