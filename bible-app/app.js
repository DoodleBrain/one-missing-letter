const T={
 ko:{tabs:{w:'단어',p:'구문',s:'문장',y:'기도문'},rep:'반복',src:'원문 전체',from:'영어 원문 출처:',nextTap:'넘김: 직접',next:'넘김: {n}초',intro:'빠진 글자 하나를 고르며 성경의 영어를 익혀요.',start:'시작',go:'다음',listen:'🔊 듣기',ok:'맞았어요',was:'정답: {c}',score:'{b}개 중 {a}개 맞음',learned:'공부한 항목 {k} / {t}',review:'🔁 복습',when:'다음 복습: {n}일 뒤',
  note:'영어 본문: World English Bible 가톨릭판과 1931년 이전 기도서(퍼블릭 도메인). 한국어 뜻은 직접 옮긴 것으로, 공인 성경 번역이 아니며 원어민 감수를 받지 않았습니다. 기록은 이 기기에만 저장됩니다.'},
 pl:{tabs:{w:'Słowa',p:'Zwroty',s:'Zdania',y:'Modlitwy'},rep:'Powtórki',src:'Źródła',from:'Źródło tekstu angielskiego:',nextTap:'Dalej: ręcznie',next:'Dalej: {n} s',intro:'Wybierz brakującą literę i ucz się angielskiego z Biblii.',start:'Start',go:'Dalej',listen:'🔊 Posłuchaj',ok:'Dobrze',was:'Poprawnie: {c}',score:'Dobrze: {a} z {b}',learned:'Przerobione: {k} / {t}',review:'🔁 Powtórka',when:'Następna powtórka za {n} dni',
  note:'Tekst angielski: World English Bible, wydanie katolickie, i modlitewniki sprzed 1931 r. (domena publiczna). Polskie znaczenia to własne, proste tłumaczenia, nie pochodzą z żadnego wydania Biblii i nie były sprawdzone przez native speakera. Postępy są zapisywane tylko na tym urządzeniu.'}};
const SRC='https://ebible.org/eng-web-c/';
T.en={tabs:{w:'Words',p:'Phrases',s:'Sentences',y:'Prayers'},rep:'Repeat',src:'All texts',from:'Source of the English text:',nextTap:'Next: tap',next:'Next: {n} s',intro:'Pick the missing Hangul letter (jamo). A syllable box holds a consonant and a vowel, sometimes a final consonant below.',start:'Start',go:'Next',listen:'🔊 Listen',ok:'Correct',was:'Answer: {c}',score:'{a} of {b} correct',learned:'Studied {k} / {t}',review:'🔁 Review',when:'Next review in {n} days',
  note:'English: World English Bible, Catholic edition, and prayer books from before 1931 (public domain). The Korean is a plain translation written by AI for this app, not a published Korean Bible, and has not been reviewed by a native speaker. Romanization is automatic and approximate. Progress is saved only on this device.'};
// Hangul, same letter play as One Missing Letter: initial, vowel or final of a syllable
const INIT=[...'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'],MED=[...'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'],FIN=['',...'ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ'];
const COMPOUND=new Set([...'ㄳㄵㄶㄺㄻㄼㄽㄾㄿㅀㅄ']),SIMPLEF=FIN.filter(f=>f&&!COMPOUND.has(f));
const GRPS={i:['ㄱㅋㄲ','ㄷㅌㄸ','ㅂㅍㅃ','ㅈㅊㅉ','ㅅㅆ'],v:['ㅗㅜㅓ','ㅡㅣㅏ','ㅐㅔㅒㅖ','ㅑㅕㅛㅠ','ㅘㅝㅙㅞㅚㅟㅢ'],f:['ㄱㅋㄲ','ㄷㅅㅆㅈㅊㅌㅎ','ㅂㅍ','ㄴㅇㅁ','ㄹ']};
const isH=c=>c>='가'&&c<='힣',dec=ch=>{const c=ch.charCodeAt(0)-0xAC00;return[Math.floor(c/588),Math.floor(c/28)%21,c%28]};
function jamoIn(text,s){
  if(!isH(text[s]))return [];
  const [l,v,t]=dec(text[s]),out=[{hole:s,kind:'v',c:MED[v]}];
  if(INIT[l]!=='ㅇ')out.push({hole:s,kind:'i',c:INIT[l]});
  if(t&&!COMPOUND.has(FIN[t]))out.push({hole:s,kind:'f',c:FIN[t]});
  return out;
}
function jamoOptions(step){
  const pool={i:INIT,v:MED,f:SIMPLEF}[step.kind],mates=[...(GRPS[step.kind].find(g=>g.includes(step.c))||'')].filter(x=>x!==step.c);
  const ds=shuf(mates).slice(0,3);
  for(const x of shuf(pool)){if(ds.length>=3)break;if(x!==step.c&&!ds.includes(x))ds.push(x)}
  return shuf([step.c,...ds]);
}
// a syllable drawn as a box, one cell per letter
function boxHTML(ch,step,state){
  if(!isH(ch))return `<span>${ch}</span>`;
  const [l,v,t]=dec(ch),m=MED[v],val={i:INIT[l],v:m,f:FIN[t]};
  const side='ㅏㅐㅑㅒㅓㅔㅕㅖㅣ'.includes(m),down='ㅗㅛㅜㅠㅡ'.includes(m);
  const areas=side?(t?"'i v' 'f f'":"'i v'"):(t?"'i' 'v' 'f'":"'i' 'v'"),cols=side?'1fr 1fr':'1fr';
  const rows=`repeat(${side?(t?2:1):(t?3:2)},minmax(0,1fr))`,size=side?(t?.34:.44):down?(t?.34:.4):(t?.32:.38);
  const cells=['i','v',...(t?['f']:[])].map(k=>{const hit=step&&step.kind===k,q=hit&&state==='q';return `<span class="cell${hit?' '+(q?'blank':state):''}${k==='v'&&down&&!q?' hv':''}" style="grid-area:${k}">${q?'?':val[k]}</span>`}).join('');
  return `<div class="box" style="grid-template-areas:${areas};grid-template-columns:${cols};grid-template-rows:${rows};--k:${size}">${cells}</div>`;
}
// sound tips, one per group in GRPS
const TIPS={
 "i0": "ㄱ / ㅋ / ㄲ: Korean has three \"k\" sounds, English two. The puffed ㅋ is the easy one (like English \"k\"). The hard part is plain ㄱ vs tense ㄲ (tight, no puff): English speakers tend to hear them as the same sound. Clue: the vowel after plain ㄱ starts lower in pitch.",
 "i1": "ㄷ / ㅌ / ㄸ: ㅌ (puffed) is close to English \"t\". The hard contrast is plain ㄷ vs tense ㄸ. 달 (moon), 탈 (mask) and 딸 (daughter) differ only here.",
 "i2": "ㅂ / ㅍ / ㅃ: ㅍ (puffed) is close to English \"p\". The hard contrast is plain ㅂ vs tense ㅃ; English speakers often hear both as \"b\".",
 "i3": "ㅈ / ㅊ / ㅉ: ㅊ (puffed) is the easy one. Practise hearing plain ㅈ vs tense ㅉ (tight, no puff).",
 "i4": "ㅅ / ㅆ: ㅆ is a tighter, slightly longer \"s\". Before ㅣ both sound closer to \"sh\".",
 "v0": "ㅗ / ㅜ / ㅓ: ㅗ and ㅜ are close in modern speech (some speakers nearly merge them), so learn the spelling word by word. ㅓ is an open \"uh\" with the jaw lower.",
 "v1": "ㅡ / ㅣ / ㅏ: ㅡ is made with flat, unrounded lips (like \"oo\" without rounding), ㅣ is \"ee\", ㅏ is \"ah\".",
 "v2": "ㅐ / ㅔ: for most speakers these have merged into one sound, so the spelling has to be memorised word by word.",
 "v3": "ㅑ / ㅕ / ㅛ / ㅠ: the \"y\" vowels. Find the base vowel (ㅏ ㅓ ㅗ ㅜ), then check for the extra stroke that adds \"y\".",
 "v4": "Compound vowels (ㅘ ㅝ ㅙ ㅞ ㅚ ㅟ ㅢ) are quick glides. ㅙ, ㅞ and ㅚ sound almost the same, so learn them by word.",
 "f0": "Final ㄱ / ㅋ / ㄲ: at the end of a syllable all three are the same unreleased \"k\". Only the spelling tells them apart.",
 "f1": "Final ㄷ ㅅ ㅆ ㅈ ㅊ ㅌ ㅎ: all sound like the same unreleased \"t\" (the tongue closes but does not pop open). The spelling shows up again when a vowel follows (옷이 → 오시).",
 "f2": "Final ㅂ / ㅍ: both are the same unreleased \"p\".",
 "f3": "Final ㄴ / ㅇ / ㅁ: ㄴ = \"n\", ㅁ = \"m\", ㅇ = \"ng\" as in \"sing\". Easy to mix up at the end of a syllable.",
 "f4": "Final ㄹ: a light \"l\"; do not add a vowel after it."
};
const tipKey=s=>{const g=GRPS[s.kind].findIndex(x=>x.includes(s.c));return g<0?null:s.kind+g};
// tips for the letters that were missed; after a word without mistakes, the one for its last letter
function tipsHTML(){
  if(!kr())return '';
  const keys=[...new Set((cur.miss.length?cur.miss:S.mode==='w'?cur.steps.slice(-1):[]).map(tipKey))].filter(Boolean).slice(0,2);
  return keys.length?`<div class="tips"><strong>Sound tips</strong>${keys.map(k=>`<p>${TIPS[k]}</p>`).join('')}</div>`:'';
}
function guideHTML(){
  const fig=(ch,s,cap)=>`<figure>${boxHTML(ch,s,'q')}<figcaption>${cap}</figcaption></figure>`;
  return `<details class="tips"><summary>How to read the boxes</summary><div class="gx">${fig('자',null,'ㅈ + ㅏ<br>ja')}${fig('실',null,'ㅅ + ㅣ + ㄹ<br>sil')}${fig('꽃',null,'ㄲ + ㅗ + ㅊ<br>kkot')}${fig('밥',{kind:'v',c:'ㅏ'},'ㅏ is missing<br>bap')}</div>
  <p>One box is one syllable: a consonant, a vowel, and sometimes a final consonant at the bottom.</p><p>ㅇ is silent at the start of a syllable and sounds like “ng” at the end.</p></details>`;
}
const kr=()=>S.ui==='en',data=()=>kr()?DATA.kr:DATA;
const KEY='lumen-words',ADV=[0,1,1.5,2,3,5],DAYS=[2,3,7,14,30,60];
const GROUPS=['aeo','aei','eiy','ou','uoa','bdp','pqg','mnh','nru','ckg','cse','fvw','vw','sz','lit','tfl','hk','rv','jg','xz'];
const $=id=>document.getElementById(id);
const shuf=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const day=(add=0)=>{const x=new Date();return new Date(x.getFullYear(),x.getMonth(),x.getDate()+add).getTime()};
let S={lv:1,seen:{},mode:'w',ui:{ko:'ko',pl:'pl'}[(navigator.language||'').slice(0,2)]||'en',rep:3,adv:0,log:{}},cur=null,autoT=null,waitT=null;
try{Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch{}
const plain=o=>o&&typeof o==='object'&&!Array.isArray(o);
if(!plain(S.log))S.log={};if(!plain(S.seen))S.seen={};
// a record saved under an older text moves to today's text; nothing is deleted
function rename(){for(const [a,b] of Object.entries(DATA.renamed))if(S.log[a]&&!S.log[b])S.log[b]=S.log[a]}
rename();
// add records from a copy or another open tab; for the same item the later review date wins
function mergeLog(log){
  let n=0;
  if(plain(log))for(const [k,e] of Object.entries(log)){
    if(!/^(kr:)?[wpsy]:/.test(k)||!plain(e)||!Number.isFinite(e.due)||!Number.isInteger(e.box)||e.box<0||e.box>=DAYS.length)continue;
    n++;if(!S.log[k]||e.due>S.log[k].due)S.log[k]={box:e.box,due:e.due,...(e.m?{m:1}:{})};
  }
  rename();return n;
}
// three rounds per word is the default (owner's decision; applied once to saved settings)
if(!S.r3){S.rep=3;S.r3=1}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}};
const id=x=>(kr()?'kr:':'')+S.mode+':'+x.k,isDue=e=>!!e&&e.due<=Date.now(),isL=c=>/[a-z]/.test(c);
// a word comes back after 2, 3, 7, 14, 30, 60 days; a mistake sends it back to 2; early practice keeps the date
function schedule(old,ok){
  if(!old||!ok)return {box:0,due:day(DAYS[0])};
  if(!isDue(old))return old;
  const box=Math.min(old.box+1,DAYS.length-1);return {box,due:day(DAYS[box])};
}
function options(c,text,hole){
  let a=hole,z=hole;while(a>0&&/[A-Za-z]/.test(text[a-1]))a--;while(z<text.length-1&&/[A-Za-z]/.test(text[z+1]))z++;
  const ban=(DATA.x[text.slice(a,z+1).toLowerCase()]||{})[hole-a]||'';
  const near=shuf([...new Set(GROUPS.filter(g=>g.includes(c)).join(''))].filter(x=>x!==c&&!ban.includes(x))).slice(0,3);
  const rest=shuf([...'abcdefghijklmnopqrstuvwxyz'].filter(x=>x!==c&&!near.includes(x)&&!ban.includes(x)));
  return shuf([c,...near,...rest].slice(0,4));
}
// the letters that may be asked at position i of a text
const holesAt=(text,i)=>kr()?jamoIn(text,i):isL(text[i])?[{hole:i,c:text[i]}]:[];
const any=a=>a[Math.floor(Math.random()*a.length)];
// one hole in each of up to max words
function wordHoles(text,max){
  const words=[];let w=[];[...text].forEach((c,i)=>{if(holesAt(text,i).length)w.push(i);else if(!/[A-Za-z’가-힣]/.test(c)){if(w.length)words.push(w);w=[]}});if(w.length)words.push(w);
  return shuf(words).slice(0,max).map(x=>any(holesAt(text,any(x)))).sort((a,b)=>a.hole-b.hole);
}
function steps(item){
  if(S.mode==='y')return item.parts.map(p=>({...wordHoles(p.k,1)[0],text:p.k,part:p}));
  if(S.mode!=='w')return wordHoles(item.k,5).map(h=>({...h,text:item.k,part:item}));
  const at=[...item.k].flatMap((c,i)=>holesAt(item.k,i));let bag=[];
  return Array.from({length:S.rep},()=>{if(!bag.length)bag=shuf(at);return {...bag.pop(),text:item.k,part:item}});
}
// three levels per tab, by the difficulty estimate from build.py
const missed=all=>all.filter(x=>S.log[id(x)]?.m);
const levelOf=all=>S.lv===4?missed(all):[...all].sort((a,b)=>a.d-b.d).filter((x,i)=>Math.floor(i*3/all.length)===S.lv-1);
const X={
 ko:{old:'옛 영어',level:'{n}단계',missed:'틀린 것 {n}',rec:['내 기록 {n}개','기록 복사','여기에 기록을 붙여 넣으세요','기록 넣기','기록 지우기','정말 지우기 (되돌릴 수 없어요)','복사했어요. 다른 기기의 이 칸에 붙여 넣으세요.','자동 복사가 안 돼요. 칸의 글을 직접 복사하세요.','{n}개를 넣었어요. 있던 기록은 그대로예요.','기록 형식이 아니에요. 바뀐 것은 없어요.','이 기기의 기록을 지웠어요.'],sub:'영어 · 한국어 사용자용',today:'오늘 {n} / 10',orig:'원문',home:'⌂ 메인',nat:'1. 사용 언어',tgt:'2. 배울 언어',target:'영어',desc:'단어 · 구문 · 문장 · 기도문 · 3단계',begin:'시작 →',tag:'빠진 글자 하나씩, 성경으로 언어를 배워요.',cont:'이어하기',how:'이렇게 해요',steps:['글자 하나가 빠진 단어나 문장이 나와요.','빠진 글자를 골라요. 단어는 여러 번 연속으로 나와요.','다 풀면 뜻과 성경 원문을 보여줘요.'],know:'알아 두세요',facts:['가입 없이 쓰고, 진행 상황은 이 기기에만 저장돼요.','영어 본문은 World English Bible 가톨릭판과 1931년 이전 기도서(퍼블릭 도메인)예요.','한국어·폴란드어 번역은 AI가 했고 원어민 감수를 받지 않았어요.']},
 en:{level:'Level {n}',missed:'Missed {n}',rec:['My records: {n}','Copy records','Paste records here','Add records','Delete records','Really delete (cannot be undone)','Copied. Paste it in this box on the other device.','Copying was refused. Copy the text in the box yourself.','{n} records added. Existing ones are kept.','This is not a record text. Nothing was changed.','The records on this device were deleted.'],sub:'Korean · for English speakers',today:'Today {n} / 10',orig:'Texts',home:'⌂ Home',nat:'1. I speak',tgt:'2. I want to learn',target:'Korean',desc:'Words · phrases · sentences · prayers · 3 levels',begin:'Start →',tag:'Learn a language from the Bible, one missing letter at a time.',cont:'Continue',how:'How it works',steps:['A word or sentence appears with one letter missing.','Pick the missing letter. A word comes several times in a row.','Then you see the meaning and the source verse.'],know:'Good to know',facts:['No sign-up. Progress is saved only on this device.','The English is the World English Bible, Catholic edition, and prayer books from before 1931 (public domain).','The Korean and Polish translations are by AI and not reviewed by a native speaker.']},
 pl:{old:'dawna angielszczyzna',level:'Poziom {n}',missed:'Błędne {n}',rec:['Moje postępy: {n}','Kopiuj postępy','Wklej postępy tutaj','Dodaj postępy','Usuń postępy','Na pewno usuń (nieodwracalne)','Skopiowano. Wklej tekst w tym polu na drugim urządzeniu.','Kopiowanie się nie udało. Skopiuj tekst z pola ręcznie.','Dodano: {n}. Dotychczasowe postępy zostały.','To nie jest tekst z postępami. Nic nie zmieniono.','Postępy na tym urządzeniu zostały usunięte.'],sub:'Angielski · dla mówiących po polsku',today:'Dziś {n} / 10',orig:'Źródła',home:'⌂ Home',nat:'1. Mój język',tgt:'2. Chcę się uczyć',target:'Angielski',desc:'Słowa · zwroty · zdania · modlitwy · 3 poziomy',begin:'Start →',tag:'Ucz się języka z Biblii, po jednej brakującej literze.',cont:'Kontynuuj',how:'Jak to działa',steps:['Pojawia się słowo lub zdanie bez jednej litery.','Wybierz brakującą literę. Słowo pojawia się kilka razy z rzędu.','Potem zobaczysz znaczenie i werset źródłowy.'],know:'Warto wiedzieć',facts:['Bez rejestracji. Postępy są zapisane tylko na tym urządzeniu.','Tekst angielski to World English Bible (wydanie katolickie) i modlitewniki sprzed 1931 r. (domena publiczna).','Tłumaczenia koreańskie i polskie wykonała AI; nie sprawdził ich native speaker.']}};
const NAT=[['en','English'],['ko','한국어'],['pl','Polski']];
const todayKey=()=>new Date().toDateString(),todayN=()=>S.day&&S.day.d===todayKey()?S.day.n:0;
let view='home';
function textHTML(step,state){
  const w=Math.min(innerWidth,560),one=S.mode==='w',n=[...step.text].length;
  // a short Korean word is shown entirely as syllable boxes
  if(kr()&&one&&/^[가-힣]{1,4}$/.test(step.text)){
    const sz=Math.max(52,Math.min(110,Math.floor((w-56-(n-1)*8)/n)));
    return `<div class="cells" style="--s:${sz}px">${[...step.text].map((c,i)=>boxHTML(c,i===step.hole?step:null,state)).join('')}</div>`;
  }
  const done=new Set(one?[]:cur.steps.slice(0,cur.round).map(s=>s.hole));
  const later=new Set(one?[]:cur.steps.slice(cur.round+1).filter(s=>s.text===step.text).map(s=>s.hole));
  let i=0;
  const words=step.text.split(' ').map(word=>{const h=[...word].map(c=>{const k=i++;
    if(k===step.hole)return state==='q'?`<b class="blank">${kr()?'?':'&nbsp;'}</b>`:`<b class="${state}">${c}</b>`;
    return later.has(k)&&!done.has(k)?'<b class="later">&nbsp;</b>':`<b>${c}</b>`}).join('');i++;return `<span class="wd">${h}</span>`});
  const fs=one?Math.max(18,Math.min(44,Math.floor((w-44-n*4)/n/(kr()?1.1:.74)))):kr()&&n>60?16:n>(kr()?45:90)?18:n>(kr()?24:45)?21:26;
  return `<div class="it${one&&!step.text.includes(' ')?'':' sent'}" style="font-size:${fs}px">${words.join('')}</div>`+(kr()?`<div class="cells" style="--s:${n>45?52:72}px">${boxHTML(step.text[step.hole],step,state)}</div>`:'');
}
function pick(){
  clearTimeout(autoT);clearTimeout(waitT);
  const every=data()[S.mode],last=cur&&cur.item;
  if(S.lv===4&&!missed(every).length)S.lv=1;
  let others=levelOf(every).filter(x=>x!==last);if(!others.length)others=levelOf(every);
  const due=every.filter(x=>x!==last&&isDue(S.log[id(x)])).sort((a,b)=>S.log[id(a)].due-S.log[id(b)].due).slice(0,5);
  const fresh=others.filter(x=>!S.log[id(x)]);
  const from=S.lv===4?others:due.length&&(!fresh.length||Math.random()<.5)?due:fresh.length?fresh:others;
  const item=from[Math.floor(Math.random()*from.length)];
  cur={item,steps:steps(item),round:0,ok:0,miss:[],picked:null,opts:null,fin:false,review:isDue(S.log[id(item)])};keep();render();
}
// the open question is kept, so a reload or a visit to the main page goes on where it stopped
function keep(){
  S.cur=cur&&!cur.fin?{ui:S.ui,mode:S.mode,k:cur.item.k,round:cur.round,ok:cur.ok,miss:cur.miss.map(s=>cur.steps.indexOf(s)),
    st:cur.steps.map(s=>[s.hole,s.c,s.kind||'',cur.item.parts?cur.item.parts.indexOf(s.part):0])}:null;
  save();
}
function resume(){
  const o=S.cur;if(!o||o.ui!==S.ui||o.mode!==S.mode)return null;
  try{
    const item=data()[o.mode].find(x=>x.k===o.k),st=o.st.map(([hole,c,kind,p])=>{const part=item.parts?item.parts[p]:item;
      if(!holesAt(part.k,hole).some(h=>h.c===c&&(h.kind||'')===kind))throw 0;
      return {hole,c,...(kind?{kind}:{}),text:part.k,part}});
    if(!(o.round<st.length))throw 0;
    return {item,steps:st,round:o.round,ok:o.ok,miss:o.miss.map(i=>st[i]),picked:null,opts:null,fin:false,review:isDue(S.log[id(item)])};
  }catch{S.cur=null;return null}
}
const refOf=x=>x.r+(x.q?'':' (WEB)');
// for a prayer from an old book: the book once, with a link to the page the text was taken from
const srcHTML=y=>y.src?`<p class="ref"><a href="${y.src}" target="_blank" rel="noopener">${y.parts[0].r} (Wikisource)</a>${X[S.ui].old?' · '+X[S.ui].old:''}</p>`:'';
const bare=t=>t.replace(/[“”‘’ ]/g,'');
const mark=(text,k)=>{const i=text.search(new RegExp(/^[a-z]+$/i.test(k)?`\\b${k}\\b`:k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'i'));return i<0?text:text.slice(0,i)+'<mark>'+text.slice(i,i+k.length)+'</mark>'+text.slice(i+k.length)};
// the whole verse with the studied words marked, and its Korean where there is one
function verseHTML(x){
  if(!x.v||bare(x.v)===bare(kr()?x.en:x.k))return '';
  const en=`<p class="verse">${mark(x.v,kr()?x.en.split(' / ')[0]:x.k)}</p>`;
  return kr()?`<p class="verse">${mark(x.vko,x.k)}</p>${en}`:`${en}<p class="verse">${x['v'+S.ui]}</p>`;
}
const speak=t=>{try{const u=new SpeechSynthesisUtterance(t);u.lang=kr()?'ko-KR':'en-US';u.rate=.85;speechSynthesis.cancel();speechSynthesis.speak(u)}catch{}};
function drawHome(){
  const H=X[S.ui],box=$('homev');
  const chip=(k,label,on)=>`<button type="button" data-n="${k}" aria-pressed="${on}">${label}</button>`;
  const seen=NAT.filter(([k])=>S.seen[k]);
  box.innerHTML=`<div class="uil">${chip('en','English',S.ui==='en')}${chip('ko','한국어',S.ui==='ko')}</div>
  <div class="top"><div class="logo">?</div><div><h1>${APP_NAME}</h1><p class="tag">${H.tag}</p></div></div>
  ${seen.length?`<section class="card cont"><h2>${H.cont}</h2>${seen.map(([k])=>`<a href="#${k}" data-go="${k}">${X[k].sub}</a>`).join('')}</section>`:''}
  <section class="card pick"><h2>${H.nat}</h2><div class="chips" id="native">${NAT.map(([k,l])=>chip(k,l,k===S.ui)).join('')}</div>
  <h2>${H.tgt}</h2><div class="chips">${chip(S.ui,H.target,true)}</div><p class="desc">${H.desc}</p><a class="start" id="start" href="#${S.ui}" data-go="${S.ui}">${H.begin}</a></section>
  <details class="card"><summary>${H.how}</summary><ol>${H.steps.map(t=>`<li>${t}</li>`).join('')}</ol></details>
  <details class="card" id="know"><summary>${H.know}</summary><ul>${H.facts.map(t=>`<li>${t}</li>`).join('')}</ul>
  <h2 id="recn"></h2><textarea id="rect" rows="3" placeholder="${H.rec[2]}" aria-label="${H.rec[2]}" autocomplete="off" spellcheck="false"></textarea>
  <div class="chips"><button data-r="copy">${H.rec[1]}</button><button data-r="add">${H.rec[3]}</button><button data-r="del">${H.rec[4]}</button></div><p class="tag" id="recm" role="status"></p></details>
  <footer>${APP_NAME}</footer>`;
  recCount();
}
const recCount=()=>{$('recn').textContent=X[S.ui].rec[0].replace('{n}',Object.keys(S.log).length)};
// my records: copy to another device, add, delete. Everything stays in this browser.
function records(b){
  const M=X[S.ui].rec,box=$('rect'),say=t=>{$('recm').textContent=t},sure=b.dataset.sure;
  for(const x of document.querySelectorAll('[data-r=del]')){x.textContent=M[4];delete x.dataset.sure}
  if(b.dataset.r==='copy'){
    box.value='LW1:'+JSON.stringify({log:S.log});box.select();
    const no=()=>say(M[7]);try{navigator.clipboard.writeText(box.value).then(()=>say(M[6]),no)}catch{no()}
  }else if(b.dataset.r==='add'){
    let n=0;try{const t=box.value.trim();if(t.startsWith('LW1:'))n=mergeLog(JSON.parse(t.slice(4)).log)}catch{}
    if(n){save();box.value='';recCount()}say(n?M[8].replace('{n}',n):M[9]);
  }else if(!sure){b.dataset.sure=1;b.textContent=M[5];say('')}
  else{wipe();try{localStorage.removeItem(KEY)}catch{}box.value='';recCount();say(M[10])}
}
const wipe=()=>{S.log={};S.seen={};S.cur=null;delete S.day};
// two open tabs must not overwrite each other's records
addEventListener('storage',e=>{
  if(e.key!==KEY)return;
  if(!e.newValue)wipe();else try{const o=JSON.parse(e.newValue);mergeLog(o.log);if(o.day&&o.day.d===todayKey()&&o.day.n>todayN())S.day=o.day}catch{}
  if(view==='home')recCount();
});
function render(){
  const game=view==='game',L=T[S.ui],H=X[S.ui],op=$('opts'),st=$('stage');
  document.documentElement.lang=S.ui;document.title=APP_NAME;
  $('homev').hidden=game;$('gamev').hidden=!game;$('home').hidden=!game;$('home').textContent=H.home;
  if(!game){drawHome();return}
  const doc=S.mode==='o';
  $('name').textContent=APP_NAME;$('sub').textContent=H.sub;$('today').textContent=H.today.replace('{n}',todayN());$('note').textContent=L.note;
  $('modes').innerHTML=[...Object.entries(L.tabs),['o',H.orig]].map(([m,t])=>`<button data-m="${m}" aria-pressed="${m===S.mode}">${t}</button>`).join('');
  for(const e of ['setb','foot','bar'])$(e).hidden=doc;
  st.className=doc?'doc':'';
  if(doc){
    op.hidden=true;
    const row=p=>`<p class="verse"><strong>${p.k}</strong>${p.rom?` <span class="ref">${p.rom}</span>`:''} · ${p[S.ui]}<br>${p.q&&!kr()?'':p.v+' '}${p.q?'':`<span class="ref">${refOf(p)}</span>`}${p.vko&&bare(p.v)!==bare(kr()?p.en:p.k)?`<br>${kr()?p.vko:p['v'+S.ui]}`:''}</p>`;
    st.innerHTML=`<p class="ref">${L.from} <a href="${SRC}" target="_blank" rel="noopener">${SRC.slice(8)}</a></p>${Object.entries(L.tabs).map(([m,t])=>`<details><summary>${t} (${data()[m].length})</summary>${m==='y'?data().y.map(y=>`<h3>${y.k} · ${y[S.ui]}</h3>${srcHTML(y)}${y.parts.map(row).join('')}`).join(''):data()[m].map(row).join('')}</details>`).join('')}`;
    return;
  }
  const bad=missed(data()[S.mode]).length;if(S.lv===4&&!bad&&!cur)S.lv=1;
  if(!cur)cur=resume();
  const lvName=n=>n===4?H.missed.replace('{n}',bad):H.level.replace('{n}',n);
  $('lvls').innerHTML=[1,2,3,...(bad||S.lv===4?[4]:[])].map(n=>`<option value="${n}"${n===S.lv?' selected':''}>${lvName(n)}</option>`).join('');
  $('rep').textContent=L.rep+' ×'+S.rep;$('rep').hidden=S.mode!=='w';
  $('adv').textContent=S.adv?L.next.replace('{n}',S.adv):L.nextTap;
  const all=levelOf(data()[S.mode]),kn=all.filter(x=>S.log[id(x)]).length;
  $('learned').textContent=S.lv===4?lvName(4):lvName(S.lv)+' · '+L.learned.replace('{k}',kn).replace('{t}',all.length);$('prog').style.width=(S.lv===4?0:kn/all.length*100)+'%';
  if(!cur){op.hidden=true;st.innerHTML=`<p class="hint">${L.intro}</p><button class="go" id="b">${L.start}</button>${kr()?guideHTML():''}`;$('b').onclick=pick;return}
  const x=cur.item;
  if(cur.fin){
    op.hidden=true;
    const body=S.mode==='y'
      ?`<p><strong>${x.k}</strong> · ${x[S.ui]}</p>${srcHTML(x)}<div class="full">${x.parts.map(p=>`<p class="verse">${kr()?`<strong>${p.k}</strong><br><span class="ref">${p.rom}</span><br>`:''}${p.v} ${p.q?'':`<span class="ref">${refOf(p)}</span>`}${kr()?'':'<br>'+p[S.ui]}</p>`).join('')}</div>`
      :`<div class="it sent" style="font-size:${x.k.length>40?19:28}px">${x.k}</div>${x.rom?`<p class="ref">${x.rom}</p>`:''}<p class="mean">${x[S.ui]}</p>${verseHTML(x)}<p class="ref">${refOf(x)}</p>`;
    const e=S.log[id(x)];
    st.innerHTML=`${body}<p class="hint">${L.score.replace('{a}',cur.ok).replace('{b}',cur.steps.length)} · ${L.when.replace('{n}',Math.max(1,Math.round((e.due-day())/864e5)))}</p><div class="row"><button class="ghost" id="sp">${L.listen}</button><button class="go" id="b">${L.go}</button></div>${tipsHTML()}`;
    $('sp').onclick=()=>{clearTimeout(autoT);speak(S.mode==='y'?x.parts.map(p=>p.k).join(' '):x.k)};$('b').onclick=pick;return;
  }
  const step=cur.steps[cur.round],c=step.c,state=cur.picked==null?'q':cur.picked===c?'ok':'no';
  st.innerHTML=`<div class="round">${cur.steps.map((_,i)=>`<b class="${i<=cur.round?'on':''}"></b>`).join('')}</div>${textHTML(step,state)}<p class="mean${step.part[S.ui].length>80?' small':''}">${step.part[S.ui]}</p>${S.mode==='w'?'':`<p class="ref">${step.part.r}</p>`}<p class="hint">${cur.review?L.review+' · ':''}${state==='q'?`${cur.round+1} / ${cur.steps.length}`:state==='ok'?L.ok:L.was.replace('{c}',c)}</p>`;
  op.hidden=false;
  if(!cur.opts)cur.opts=kr()?jamoOptions(step):options(c,step.text,step.hole);
  op.innerHTML=cur.opts.map(o=>`<button data-c="${o}"${state==='q'?'':' disabled'}>${o}</button>`).join('');
}
$('opts').addEventListener('click',e=>{
  const b=e.target.closest('button');if(!b||!cur||cur.picked!=null||cur.fin)return;
  const step=cur.steps[cur.round];cur.picked=b.dataset.c;const right=cur.picked===step.c;
  if(right)cur.ok++;else cur.miss.push(step);
  render();
  waitT=setTimeout(()=>{cur.round++;cur.picked=cur.opts=null;
    if(cur.round>=cur.steps.length){cur.fin=true;{const {m,...e}=schedule(S.log[id(cur.item)],!cur.miss.length);S.log[id(cur.item)]=cur.miss.length?{...e,m:1}:e}S.day={d:todayKey(),n:todayN()+1};S.seen[S.ui]=1;if(S.adv)autoT=setTimeout(pick,S.adv*1000)}
    keep();render()},right?700:1200);
});
// keyboard: 1-4 pick a letter, Enter or space goes on
addEventListener('keydown',e=>{
  if(view!=='game'||e.ctrlKey||e.metaKey||e.altKey||e.target.closest('button,a,select,summary'))return;
  if(e.key>='1'&&e.key<='4'&&!$('opts').hidden)$('opts').children[e.key-1]?.click();
  else if((e.key==='Enter'||e.key===' ')&&$('b')){e.preventDefault();$('b').click()}
});
const reset=()=>{clearTimeout(autoT);clearTimeout(waitT);cur=null};
// main page <-> game, kept in the address as #ko / #en / #pl
function route(h){
  reset();
  if(NAT.some(([k])=>k===h)){S.ui=h;view='game';save()}else view='home';
  render();scrollTo(0,0);
}
const goTo=h=>{route(h);try{history.pushState(null,'','#'+h)}catch{}};
addEventListener('popstate',()=>route(location.hash.slice(1)));
addEventListener('hashchange',()=>route(location.hash.slice(1)));
$('home').onclick=e=>{e.preventDefault();goTo('home')};
$('homev').addEventListener('click',e=>{
  const a=e.target.closest('[data-go]');if(a){e.preventDefault();goTo(a.dataset.go);return}
  const r=e.target.closest('[data-r]');if(r){records(r);return}
  const b=e.target.closest('[data-n]');if(b){S.ui=b.dataset.n;save();render()}
});
$('modes').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;reset();S.mode=b.dataset.m;save();render()});
$('lvls').onchange=()=>{reset();S.cur=null;S.lv=+$('lvls').value;save();render()};
$('rep').onclick=()=>{S.rep=S.rep%3+1;save();render()};
$('adv').onclick=()=>{S.adv=ADV[(ADV.indexOf(S.adv)+1)%ADV.length];if(!S.adv)clearTimeout(autoT);save();render()};
$('stage').addEventListener('pointerdown',()=>{if(cur&&cur.fin)clearTimeout(autoT)});
route(location.hash.slice(1));
