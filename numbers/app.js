(()=>{
const qs=new URLSearchParams(location.search),$=id=>document.getElementById(id);
const LANGS={ko:['Korean · 한국어','ko-KR'],pl:['Polish · 폴란드어','pl-PL'],it:['Italian · 이탈리아어','it-IT'],es:['Spanish · 스페인어','es-ES'],el:['Greek · 그리스어','el-GR']};
let lang=LANGS[qs.get('l')]?qs.get('l'):'pl';
let saved=null;try{saved=localStorage.getItem('oml-home-ui')}catch(e){}
const ui=['ko','en'].includes(qs.get('ui'))?qs.get('ui'):saved||(/^ko/i.test(navigator.language)?'ko':'en');
const L=(en,ko)=>ui==='ko'?ko:en;document.documentElement.lang=ui;
const CATS=[['card','Cardinal','기수'],['ord','Ordinal','서수'],['time','Time','시간'],['date','Date','날짜'],['money','Money','돈']];
let cat=CATS.some(c=>c[0]===qs.get('c'))?qs.get('c'):'card',cur;
const R=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pick=a=>a[R(0,a.length-1)];
const MONTHS='January February March April May June July August September October November December'.split(' ');
const fmt=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,lang==='ko'?',':' ');
// levels go from small and simple to large: [min, max] or the parts used at each step
const LV={card:[[0,10],[11,20],[21,100],[101,999],[1000,9999]],
  ord:{ko:[[1,5],[6,10],[11,20],[21,100]],pl:[[1,5],[6,10],[11,20],[21,100]],it:[[1,5],[6,10],[11,20],[21,100]],es:[[1,5],[6,10],[11,20]],el:[[1,5],[6,10],[11,20],[21,31]]},
  time:[[0],[15,30],[0,15,30,45],[0,5,10,15,20,25,30,35,40,45,50,55]],
  date:[[10,4],[20,8],[28,12]],
  money:[[1,10],[11,100],[1,100],[101,999]]};
const levels=()=>cat==='ord'?LV.ord[lang]:LV[cat];
const HINT={card:['0–10','11–20','21–100','101–999','1000–9999'],time:['on the hour|정각','quarter and half past|15분·30분','quarters|15분 단위','every 5 minutes|5분 단위'],
  date:['1–10, Jan–Apr|1~10일, 1~4월','1–20, Jan–Aug|1~20일, 1~8월','any date|모든 날짜'],money:['1–10|작은 금액','11–100|11~100','with cents|소수점 금액','101–999|큰 금액']};
const hint=i=>{if(cat==='ord')return levels()[i].join('–');if(cat==='money'&&lang==='ko')return ['₩100–900','₩1,000–9,000','₩1,100–99,900','₩10,000–3,000,000'][i];const [en,ko]=(HINT[cat][i]).split('|');return ko&&ui==='ko'?ko:en};
// one value: [key, figure shown, reading]
function make(c,lv,unit){
  const N=NUM[lang],r=levels()[lv];
  if(c==='card'){
    if(lang==='ko'&&lv<4&&(unit!==undefined?unit:Math.random()<.5)){const u=typeof unit==='string'?unit:pick(['개','명','살','마리','권']),[a,b]=[[1,5],[6,10],[11,20],[21,40]][lv],n=R(a,b);
      return {k:n,fig:n+u,read:N.counter(n)+' '+u,u,n}}
    const n=R(r[0],r[1]);return {k:n,fig:fmt(n),read:N.card(n),n}}
  if(c==='ord'){const n=R(r[0],r[1]);return {k:n,fig:(lang==='ko'?'#':'')+n+(lang==='ko'?'':lang==='pl'||lang==='el'?'.':'º'),read:N.ord(n),n}}
  if(c==='time'){const max=lang==='pl'?(lv<3?12:23):lang==='ko'?12:10,h=R(1,max),m=pick(r);return {k:h*60+m,fig:h+':'+String(m).padStart(2,'0'),read:N.time(h,m),h,m}}
  if(c==='date'){const d=R(1,r[0]),mo=R(1,r[1]);return {k:mo*31+d,fig:lang!=='ko'&&ui==='ko'?mo+'월 '+d+'일':d+' '+MONTHS[mo-1],read:N.date(d,mo),d,mo}}
  if(lang==='ko'){const n=[()=>100*R(1,9),()=>1000*R(1,9),()=>100*R(11,999),()=>10000*R(1,300)][lv]();return {k:n,fig:'₩'+fmt(n),read:N.money(n),n}}
  let n=R(r[0],r[1]),ct=lv<2?0:pick([50,5*R(1,19)]);
  if(lang==='it'&&n!==1&&n%10===1&&n%100!==11)n++;
  if((lang==='it'||lang==='es'||lang==='el')&&ct%10===1)ct+=4;
  const amount=fmt(n)+(ct?','+String(ct).padStart(2,'0'):'');
  return {k:n*100+ct,fig:lang==='pl'?amount+' zł':'€'+amount,read:N.money(n,ct),n,c:ct};
}
// level, streak toward the next one and whether the basics were read, kept per language and category
let prog={};try{prog=JSON.parse(localStorage.getItem('oml-num'))||{}}catch(e){}
const P=()=>{const k=lang+':'+cat,p=prog[k]||(prog[k]={lv:0,run:0,seen:false});p.lv=Math.min(p.lv,levels().length-1);return p};
const keepP=()=>{try{localStorage.setItem('oml-num',JSON.stringify(prog))}catch(e){}};
const NEED=5;
// listening uses the device's own voice; hidden when the device has none for this language
const voices=()=>window.speechSynthesis?speechSynthesis.getVoices():[];
const voiceOf=()=>voices().find(v=>v.lang.replace('_','-').toLowerCase().startsWith(lang));
const canHear=()=>!!window.speechSynthesis&&(!voices().length||!!voiceOf());
function speak(text,queue){const u=new SpeechSynthesisUtterance(text.replace(' / ',', '));u.lang=LANGS[lang][1];u.rate=.85;const v=voiceOf();if(v)u.voice=v;if(!queue)speechSynthesis.cancel();speechSynthesis.speak(u)}
let turn=0;
function basics(){
  const N=NUM[lang],o=(n)=>(lang==='ko'?'#':'')+n+(lang==='ko'?'':lang==='pl'||lang==='el'?'.':'º'),money=(n,c)=>lang==='ko'?['₩'+fmt(n),N.money(n)]:[(lang==='pl'?'':'€')+n+(c?','+c:'')+(lang==='pl'?' zł':''),N.money(n,c)];
  if(cat==='card'){const a=[...Array(11).keys()].map(n=>[n,N.card(n)]);return lang==='ko'?a.map(([n,s])=>[n,n&&n<=10?s+' / '+N.native(n):s]):a}
  if(cat==='ord')return [...Array(10).keys()].map(i=>[o(i+1),N.ord(i+1)]);
  if(cat==='time')return [[1,0],[2,0],[3,15],[4,30],[5,45],[6,5]].map(([h,m])=>[h+':'+String(m).padStart(2,'0'),N.time(h,m)]);
  if(cat==='date')return [...Array(12).keys()].map(i=>[i+1+' / '+MONTHS[i],N.date(2,i+1)]);
  return lang==='ko'?[100,500,1000,5000,10000].map(n=>money(n)):[money(1),money(2),money(5),money(10),money(3,50)];
}
function quiet(){$('opts').innerHTML='';$('fb').textContent='';$('say').hidden=$('next').hidden=true}
function intro(){
  quiet();cur=null;$('q').textContent='';$('q').className='none';$('bar').textContent=L('Basics first','먼저 기본부터');
  const hear=canHear(),rows=basics(),t=document.createElement('table');for(const [a,b] of rows){const tr=t.insertRow();tr.insertCell().textContent=a;const c=tr.insertCell();c.lang=lang;c.textContent=b;if(lang==='el'){const d=document.createElement('div');d.className='r';d.textContent=NUM.roman(b);c.appendChild(d)}
    if(hear){tr.insertCell().textContent='🔊';tr.tabIndex=0;tr.setAttribute('role','button');tr.onclick=()=>speak(b);tr.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();speak(b)}}}}
  const all=document.createElement('button');all.type='button';all.id='all';all.textContent=hear?L('▶ Listen to all, then repeat','▶ 모두 듣고 따라 하기'):L('No voice for this language on this device','이 기기에는 이 언어의 음성이 없어요');all.disabled=!hear;
  all.onclick=()=>{speechSynthesis.cancel();rows.forEach(r=>speak(r[1],true))};
  const go=document.createElement('button');go.type='button';go.id='go';go.textContent=L('Start level '+(P().lv+1),(P().lv+1)+'단계 시작');go.onclick=()=>{window.speechSynthesis?.cancel();turn=0;P().seen=true;keepP();ask()};
  $('opts').append(go,all,t);
}
function status(){
  const p=P(),last=p.lv===levels().length-1;
  $('bar').textContent=L(`Level ${p.lv+1}`,`${p.lv+1}단계`)+' · '+hint(p.lv)+(last?'':` · ${Math.min(p.run,NEED)}/${NEED}`);
  $('lv').value=p.lv;
}
function ask(){
  const lv=P().lv,right=make(cat,lv),unit=lang==='ko'&&cat==='card'?(right.u||false):undefined,set=[right],pool=[];
  for(let i=0;i<80;i++){const x=make(cat,lv,unit);if(x.fig!==right.fig&&x.read!==right.read&&!pool.some(y=>y.read===x.read||y.fig===x.fig))pool.push(x)}
  // the closest values of the same level make the choices worth reading
  pool.sort((a,b)=>Math.abs(a.k-right.k)-Math.abs(b.k-right.k));
  const near=pool.slice(0,6).sort(()=>Math.random()-.5);set.push(...near.slice(0,3));
  set.sort(()=>Math.random()-.5);
  // on the first two levels every other question is by ear
  const ear=lv<2&&canHear()&&turn++%2===1,rev=ear||(lv>0&&Math.random()<.5);cur={right,set,rev,done:false};
  quiet();status();
  const q=$('q');q.textContent=rev?right.read:right.fig;q.className=rev?'long':'';q.lang=rev?lang:ui;
  if(ear){q.textContent='';q.className='';const h=document.createElement('button');h.type='button';h.id='ear';h.textContent=L('🔊 Listen','🔊 듣기');h.onclick=()=>speak(right.read);q.appendChild(h);speak(right.read)}
  for(const o of set){const b=document.createElement('button');b.type='button';b.textContent=rev?o.fig:o.read;if(!rev)b.lang=lang;b.onclick=()=>answer(o,b);$('opts').appendChild(b)}
}
function answer(o,b){
  if(cur.done)return;cur.done=true;
  const {right,set}=cur,ok=o===right,p=P();let up=false;p.run=ok?p.run+1:0;
  if(p.run>=NEED&&p.lv<levels().length-1){p.lv++;p.run=0;up=true}
  keepP();SRS.mark?.(Date.now(),ok);
  [...$('opts').children].forEach((x,i)=>{if(set[i]===right)x.className='good'});if(!ok)b.className='bad';
  const fb=$('fb');fb.textContent=(ok?L('Right','맞았어요'):L('Not quite','아쉬워요'))+' · '+right.fig+' = '+right.read;
  if(lang==='el'){const d=document.createElement('div');d.className='r';d.textContent=NUM.roman(right.read);fb.appendChild(d)}
  status();if(up){const d=document.createElement('div');d.textContent=L(`Level ${p.lv+1} unlocked`,`${p.lv+1}단계로 올라갔어요`);fb.appendChild(d)}
  $('say').hidden=!window.speechSynthesis;$('next').hidden=false;
}
const RULES={
 ko:{card:['Two systems: 일 이 삼 (money, minutes, dates) and 하나 둘 셋 (counting things, age, hours). Before a counter: 한, 두, 세, 네, 스무.','숫자가 두 가지예요. 일 이 삼(돈, 분, 날짜)과 하나 둘 셋(개수, 나이, 시). 단위 앞에서는 한, 두, 세, 네, 스무.'],ord:['첫 번째, then native number + 번째.','첫 번째, 그다음은 고유어 수 + 번째.'],time:['Hour in native numbers + 시, minutes in Sino numbers + 분. 30 minutes can also be 반.','시는 고유어, 분은 한자어. 30분은 반이라고도 해요.'],date:['Month + 월, day + 일. June is 유월, October is 시월.','6월은 유월, 10월은 시월.'],money:['Sino numbers + 원. 만 = 10,000; no 일 before 십, 백, 천, 만.','한자어 수 + 원. 십·백·천·만 앞의 일은 읽지 않아요.']},
 pl:{card:['2–4 take "tysiące", 5 and up "tysięcy" (12–14 too).','2~4는 tysiące, 5 이상과 12~14는 tysięcy.'],ord:['In compounds both parts are ordinal: dwudziesty pierwszy.','합성 서수는 두 부분 모두 서수예요: dwudziesty pierwszy.'],time:['Official 24-hour style: feminine ordinal hour + minutes.','공식 24시간 말하기: 시는 여성형 서수, 분은 기수.'],date:['Ordinal day + month in the genitive. "On 3 May" is trzeciego maja.','일은 서수, 달은 생격. "5월 3일에"는 trzeciego maja.'],money:['1 złoty · 2–4 złote · 5+ złotych (12–14 złotych). Same pattern for grosz.','1 złoty · 2~4 złote · 5 이상 złotych (12~14도). grosz도 같아요.']},
 it:{card:['venti + uno → ventuno. A final tre takes an accent: ventitré.','venti + uno → ventuno. 끝의 tre에는 강세 표시: ventitré.'],ord:['From 11: drop the last vowel and add -esimo.','11부터는 끝 모음을 빼고 -esimo.'],time:['È l’una, otherwise Sono le…; meno = "to".','1시만 È l’una, 나머지는 Sono le…. meno는 "~분 전".'],date:['il + cardinal, but il primo; l’otto, l’undici.','il + 기수. 1일은 il primo, 8·11일은 l’.'],money:['euro does not change in the plural.','euro는 복수에도 같아요.']},
 es:{card:['cien alone, ciento before more: ciento uno.','딱 100은 cien, 뒤에 더 있으면 ciento.'],ord:['Everyday speech mostly uses ordinals up to tenth.','일상에서는 주로 10번째까지 서수를 써요.'],time:['Es la una, otherwise Son las…; menos = "to".','1시만 Es la una, 나머지는 Son las…. menos는 "~분 전".'],date:['el + number + de + month.','el + 수 + de + 달.'],money:['Before a noun: un, veintiún.','명사 앞에서는 un, veintiún.']},
 el:{card:['1, 3 and 4 change with gender; counting and money use the neuter.','1, 3, 4는 성에 따라 바뀌어요. 개수와 돈은 중성.'],ord:['Both parts change: δέκατος τρίτος.','합성 서수는 두 부분 모두 서수.'],time:['Hours are feminine: μία, τρεις, τέσσερις. παρά = "to".','시는 여성형: μία, τρεις, τέσσερις. παρά는 "~분 전".'],date:['Feminine number (1st: πρώτη) + month in the genitive.','일은 여성형 수(1일은 πρώτη), 달은 속격.'],money:['ευρώ does not change; cents are λεπτά.','ευρώ는 변하지 않고, 센트는 λεπτά.']}};
function draw(){
  document.title=L('Numbers · One Missing Letter','숫자 공부 · One Missing Letter');
  $('title').textContent=L('Numbers','숫자 공부');$('next').textContent=L('Next →','다음 →');$('rs').textContent=L('How it works (not yet checked by native speakers)','읽는 법 (원어민 검수 전)');
  // the way back to the course the learner came from
  const q=qs.get('from')||'',home=/^[a-z-]+$/.test(q)&&!['numbers','start'].includes(q)?q:'';
  $('back').href='../'+(home?home+'/':'');$('back').textContent=L('← Back','← 돌아가기');
  $('cats').innerHTML='';for(const [k,en,ko] of CATS){const b=document.createElement('button');b.type='button';b.textContent=L(en,ko);b.setAttribute('aria-pressed',k===cat);b.onclick=()=>{cat=k;draw()};$('cats').appendChild(b)}
  $('rule').textContent=RULES[lang][cat][ui==='ko'?1:0];
  $('lv').innerHTML='';levels().forEach((x,i)=>$('lv').add(new Option(L('Level '+(i+1),(i+1)+'단계'),i)));$('lv').value=P().lv;
  $('help').textContent=L('Basics','기본 설명');P().seen?ask():intro();
}
for(const [k,[n]] of Object.entries(LANGS))$('lang').add(new Option(n,k,false,k===lang));
$('lang').onchange=e=>{lang=e.target.value;history.replaceState(null,'','?l='+lang+'&ui='+ui+(qs.get('from')?'&from='+encodeURIComponent(qs.get('from')):''));draw()};
$('next').onclick=ask;
$('help').onclick=intro;
$('lv').onchange=e=>{const p=P();p.lv=+e.target.value;p.run=0;keepP();p.seen?ask():intro()};
$('say').onclick=()=>speak(cur.right.read);
draw();
})();
