const T={
 ko:{tabs:{w:'단어',p:'구문',s:'문장',y:'기도문'},rep:'반복',src:'원문 전체',from:'영어 원문 출처:',nextTap:'넘김: 직접',next:'넘김: {n}초',intro:'빠진 글자 하나를 고르며 성경의 영어를 익혀요.',start:'시작',go:'다음',listen:'🔊 듣기',ok:'맞았어요',was:'정답: {c}',score:'{b}개 중 {a}개 맞음',learned:'공부한 항목 {k} / {t}',review:'🔁 복습',when:'다음 복습: {n}일 뒤',
  note:'영어 본문: World English Bible(퍼블릭 도메인). 한국어 뜻은 직접 옮긴 것으로, 공인 성경 번역이 아니며 원어민 감수를 받지 않았습니다. 기록은 이 기기에만 저장됩니다.'},
 pl:{tabs:{w:'Słowa',p:'Zwroty',s:'Zdania',y:'Modlitwy'},rep:'Powtórki',src:'Źródła',from:'Źródło tekstu angielskiego:',nextTap:'Dalej: ręcznie',next:'Dalej: {n} s',intro:'Wybierz brakującą literę i ucz się angielskiego z Biblii.',start:'Start',go:'Dalej',listen:'🔊 Posłuchaj',ok:'Dobrze',was:'Poprawnie: {c}',score:'Dobrze: {a} z {b}',learned:'Przerobione: {k} / {t}',review:'🔁 Powtórka',when:'Następna powtórka za {n} dni',
  note:'Tekst angielski: World English Bible (domena publiczna). Polskie znaczenia to własne, proste tłumaczenia, nie pochodzą z żadnego wydania Biblii i nie były sprawdzone przez native speakera. Postępy są zapisywane tylko na tym urządzeniu.'}};
const SRC='https://github.com/TehShrike/world-english-bible';
let list=false;
T.en={tabs:{w:'Words',p:'Phrases',s:'Sentences',y:'Prayers'},rep:'Repeat',src:'All texts',from:'Source of the English text:',nextTap:'Next: tap',next:'Next: {n} s',intro:'Pick the missing Hangul letter (jamo). A syllable box holds a consonant and a vowel, sometimes a final consonant below.',start:'Start',go:'Next',listen:'🔊 Listen',ok:'Correct',was:'Answer: {c}',score:'{a} of {b} correct',learned:'Studied {k} / {t}',review:'🔁 Review',when:'Next review in {n} days',
  note:'English: World English Bible (public domain). The Korean is a plain translation written by AI for this app, not a published Korean Bible, and has not been reviewed by a native speaker. Romanization is automatic and approximate. Progress is saved only on this device.'};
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
const kr=()=>S.ui==='en',data=()=>kr()?DATA.kr:DATA;
const KEY='lumen-words',ADV=[0,1,1.5,2,3,5],DAYS=[2,3,7,14,30,60];
const GROUPS=['aeo','aei','eiy','ou','uoa','bdp','pqg','mnh','nru','ckg','cse','fvw','vw','sz','lit','tfl','hk','rv','jg','xz'];
const $=id=>document.getElementById(id);
const shuf=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const day=(add=0)=>{const x=new Date();return new Date(x.getFullYear(),x.getMonth(),x.getDate()+add).getTime()};
let S={mode:'w',ui:{ko:'ko',pl:'pl'}[(navigator.language||'').slice(0,2)]||'en',rep:3,adv:0,log:{}},cur=null,autoT=null,waitT=null;
try{Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch{}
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
function pick(){
  clearTimeout(autoT);clearTimeout(waitT);
  const all=data()[S.mode],last=cur&&cur.item,others=all.filter(x=>x!==last);
  const due=others.filter(x=>isDue(S.log[id(x)])).sort((a,b)=>S.log[id(a)].due-S.log[id(b)].due).slice(0,5);
  const fresh=others.filter(x=>!S.log[id(x)]);
  const from=due.length&&(!fresh.length||Math.random()<.5)?due:fresh.length?fresh:others;
  const item=from[Math.floor(Math.random()*from.length)];
  cur={item,steps:steps(item),round:0,ok:0,picked:null,opts:null,fin:false,review:isDue(S.log[id(item)])};render();
}
function textHTML(step,state){
  // a short Korean word is shown entirely as syllable boxes
  if(kr()&&S.mode==='w'&&/^[가-힣]{1,4}$/.test(step.text))
    return `<div class="cells">${[...step.text].map((c,i)=>boxHTML(c,i===step.hole?step:null,state)).join('')}</div>`;
  const done=new Set(S.mode==='w'?[]:cur.steps.slice(0,cur.round).map(s=>s.hole));
  const later=new Set(S.mode==='w'?[]:cur.steps.slice(cur.round+1).filter(s=>s.text===step.text).map(s=>s.hole));
  let i=0;
  const words=step.text.split(' ').map(word=>{const h=[...word].map(c=>{const n=i++;
    if(n===step.hole)return kr()?`<b class="${state==='q'?'blank':state}">${state==='q'?'?':c}</b>`:state==='q'?'<b class="blank">&nbsp;</b>':`<b class="${state}">${c}</b>`;
    return later.has(n)&&!done.has(n)?'<b class="later">&nbsp;</b>':c}).join('');i++;return `<span class="wd">${h}</span>`});
  const cls=S.mode==='w'?' word':step.text.length>(kr()?30:70)?' long':'';
  return `<div class="it${cls}">${words.join(' ')}</div>`+(kr()?`<div class="cells">${boxHTML(step.text[step.hole],step,state)}</div>`:'');
}
const speak=t=>{try{const u=new SpeechSynthesisUtterance(t);u.lang=kr()?'ko-KR':'en-US';u.rate=.85;speechSynthesis.cancel();speechSynthesis.speak(u)}catch{}};
function render(){
  const L=T[S.ui],op=$('opts'),st=$('stage');
  document.documentElement.lang=S.ui;document.title=$('name').textContent=APP_NAME;
  $('modes').innerHTML=Object.entries(L.tabs).map(([m,t])=>`<button data-m="${m}" aria-pressed="${m===S.mode}">${t}</button>`).join('');
  $('ui').value=S.ui;$('rep').textContent=L.rep+' ×'+S.rep;$('rep').hidden=S.mode!=='w';
  $('adv').textContent=S.adv?L.next.replace('{n}',S.adv):L.nextTap;$('note').textContent=L.note;
  const all=data()[S.mode],kn=all.filter(x=>S.log[id(x)]).length;
  $('learned').textContent=L.learned.replace('{k}',kn).replace('{t}',all.length);$('prog').style.width=kn/all.length*100+'%';
  $('src').textContent=L.src;$('src').setAttribute('aria-pressed',list);
  if(list){
    op.hidden=true;
    const row=p=>`<p class="verse"><strong>${p.k}</strong>${p.rom?` <span class="ref">${p.rom}</span>`:''} · ${p[S.ui]}<br>${p.v} <span class="ref">${p.r} (WEB)</span></p>`;
    st.innerHTML=`<p class="ref">${L.from} <a href="${SRC}" target="_blank" rel="noopener">${SRC.slice(8)}</a></p><div class="full all">${S.mode==='y'?all.map(y=>`<h2>${y.k} · ${y[S.ui]}</h2>${y.parts.map(row).join('')}`).join(''):all.map(row).join('')}</div>`;
    return;
  }
  if(!cur){op.hidden=true;st.innerHTML=`<p class="hint">${L.intro}</p><button class="go" id="b">${L.start}</button>`;$('b').onclick=pick;return}
  const x=cur.item;
  if(cur.fin){
    op.hidden=true;
    const body=S.mode==='y'
      ?`<p><strong>${x.k}</strong> · ${x[S.ui]}</p><div class="full">${x.parts.map(p=>`<p class="verse">${kr()?`<strong>${p.k}</strong><br><span class="ref">${p.rom}</span><br>`:''}${p.v} <span class="ref">${p.r} (WEB)</span>${kr()?'':'<br>'+p[S.ui]}</p>`).join('')}</div>`
      :`<div class="it${S.mode==='w'?' word':x.k.length>(kr()?30:70)?' long':''}">${x.k}</div>${x.rom?`<p class="ref">${x.rom}</p>`:''}<p class="mean">${x[S.ui]}</p>${x.v?`<p class="verse">${x.v}</p>`:''}<p class="ref">${x.r} (WEB)</p>`;
    const e=S.log[id(x)];
    st.innerHTML=`${body}<p class="hint">${L.score.replace('{a}',cur.ok).replace('{b}',cur.steps.length)} · ${L.when.replace('{n}',Math.max(1,Math.round((e.due-day())/864e5)))}</p><div class="set"><button id="sp">${L.listen}</button><button class="go" id="b">${L.go}</button></div>`;
    $('sp').onclick=()=>{clearTimeout(autoT);speak(S.mode==='y'?x.parts.map(p=>p.k).join(' '):x.k)};$('b').onclick=pick;return;
  }
  const step=cur.steps[cur.round],c=step.c,state=cur.picked==null?'q':cur.picked===c?'ok':'no';
  st.innerHTML=`${textHTML(step,state)}<p class="mean">${step.part[S.ui]}</p>${S.mode==='w'?'':`<p class="ref">${step.part.r}</p>`}<p class="hint">${cur.review?L.review+' · ':''}${state==='q'?`${cur.round+1} / ${cur.steps.length}`:state==='ok'?L.ok:L.was.replace('{c}',c)}</p>`;
  op.hidden=false;
  if(!cur.opts)cur.opts=kr()?jamoOptions(step):options(c,step.text,step.hole);
  op.innerHTML=cur.opts.map(o=>`<button data-c="${o}"${state==='q'?'':' disabled'}>${o}</button>`).join('');
}
$('opts').addEventListener('click',e=>{
  const b=e.target.closest('button');if(!b||!cur||cur.picked!=null||cur.fin)return;
  const step=cur.steps[cur.round];cur.picked=b.dataset.c;const right=cur.picked===step.c;
  if(right)cur.ok++;
  render();
  waitT=setTimeout(()=>{cur.round++;cur.picked=cur.opts=null;
    if(cur.round>=cur.steps.length){cur.fin=true;S.log[id(cur.item)]=schedule(S.log[id(cur.item)],cur.ok===cur.steps.length);save();if(S.adv)autoT=setTimeout(pick,S.adv*1000)}
    render()},right?700:1200);
});
$('src').onclick=()=>{const v=!list;reset();list=v;render()};
const reset=()=>{list=false;clearTimeout(autoT);clearTimeout(waitT);cur=null};
$('modes').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;reset();S.mode=b.dataset.m;save();render()});
$('ui').onchange=()=>{reset();S.ui=$('ui').value;save();render()};
$('rep').onclick=()=>{S.rep=S.rep%3+1;save();render()};
$('adv').onclick=()=>{S.adv=ADV[(ADV.indexOf(S.adv)+1)%ADV.length];if(!S.adv)clearTimeout(autoT);save();render()};
$('stage').addEventListener('pointerdown',()=>{if(cur&&cur.fin)clearTimeout(autoT)});
render();
