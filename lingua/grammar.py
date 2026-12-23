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
        f'<h2>ser · estar</h2><p>{t("ser: 정체·성질 / estar: 위치·상태", "ser: identity and qualities / estar: place and state")}</p>',
        table(['', 'ser', 'estar', 'tener', 'ir'], [f'{w}|{a}|{b}|{c}|{d}' for w, a, b, c, d in zip(who, 'soy eres es somos sois son'.split(), 'estoy estás está estamos estáis están'.split(), 'tengo tienes tiene tenemos tenéis tienen'.split(), 'voy vas va vamos vais van'.split())]),
        f'<h2>{t("전치사", "Prepositions")}</h2>',
        table(['', t('뜻', 'meaning'), t('예', 'example')], [f'a|{t("~로, ~에게", "to")}|voy a casa', f'de|{t("~의, ~에서", "of, from")}|soy de Corea', f'en|{t("~에, ~로(교통)", "in, on, by")}|en la mesa', f'con|{t("~와 함께", "with")}|café con leche', f'por|{t("~때문에, ~동안, ~을 통해", "because of, through")}|por la noche', f'para|{t("~를 위해, ~용", "for")}|para ti']),
        f'<h2>{t("발음 메모", "Sound notes")}</h2><p>{t("h는 소리가 없어요. j, ge, gi는 ㅎ, ll은 야·예 계열, ñ은 냐 계열, rr은 굴리는 소리예요. c(e,i)·z는 중남미식 ㅅ으로 적었어요(스페인에서는 영어 th에 가까워요).", "h is silent; j and ge/gi sound like h; ll like y; ñ like ny; rr is rolled. c(e,i) and z are shown Latin American style (in Spain, like th).")}</p>',
    ])

def el(ko):
    abc = 'Α α|알파|ㅏ;Β β|비따|ㅂ(v);Γ γ|가마|ㄱ·이;Δ δ|델따|ㄷ(th);Ε ε|엡실론|ㅔ;Ζ ζ|지따|ㅈ(z);Η η|이따|ㅣ;Θ θ|씨따|ㅆ(th);Ι ι|이오따|ㅣ;Κ κ|까빠|ㄲ;Λ λ|람다|ㄹ(l);Μ μ|미|ㅁ;Ν ν|니|ㄴ;Ξ ξ|끄시|ㄱㅅ;Ο ο|오미끄론|ㅗ;Π π|삐|ㅃ;Ρ ρ|로|ㄹ(r);Σ σ ς|시그마|ㅅ;Τ τ|따프|ㄸ;Υ υ|입실론|ㅣ;Φ φ|피|ㅍ(f);Χ χ|히|ㅎ;Ψ ψ|프시|ㅍㅅ;Ω ω|오메가|ㅗ'
    return ''.join([
        '<h2>알파벳</h2>', table(['글자', '이름', '소리'], abc.split(';')),
        '<h2>소리 조합</h2>', table(['쓰기', '소리', '예'], ['ου|ㅜ|μου', 'αι|ㅔ|και', 'ει · οι|ㅣ|είμαι', 'μπ|ㅂ (단어 중간 ㅁㅂ)|μπύρα', 'ντ|ㄷ (단어 중간 ㄴㄷ)|ντομάτα', 'γκ · γγ|ㄱ / ㅇㄱ|αγγλικά', 'αυ · ευ|아ㅂ·아ㅍ / 에ㅂ·에ㅍ|αυτό, ευχαριστώ']),
        '<h2>격변화 (관사와 함께)</h2><p>주격: 주어 · 속격: ~의 · 대격: 목적어, 전치사 뒤 · 호격: 부를 때</p>',
        table(['', '남성 (친구)', '여성 (고양이)', '중성 (아이)'], ['주격|ο φίλος|η γάτα|το παιδί', '속격|του φίλου|της γάτας|του παιδιού', '대격|τον φίλο|τη γάτα|το παιδί', '호격|φίλε|γάτα|παιδί', '복수 주격|οι φίλοι|οι γάτες|τα παιδιά', '복수 속격|των φίλων|των γατών|των παιδιών', '복수 대격|τους φίλους|τις γάτες|τα παιδιά']),
        '<h2>동사 현재형</h2>', table(['', 'είμαι (~이다)', 'έχω (가지다)', 'μιλάω (말하다)'], ['나|είμαι|έχω|μιλάω', '너|είσαι|έχεις|μιλάς', '그/그녀|είναι|έχει|μιλάει', '우리|είμαστε|έχουμε|μιλάμε', '너희|είστε|έχετε|μιλάτε', '그들|είναι|έχουν|μιλάνε']),
        '<p>그리스어의 물음표는 ; 예요.</p>',
    ])
