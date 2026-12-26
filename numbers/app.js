(()=>{
const qs=new URLSearchParams(location.search),$=id=>document.getElementById(id);
const LANGS={ko:['Korean · 한국어','ko-KR'],pl:['Polish · 폴란드어','pl-PL'],it:['Italian · 이탈리아어','it-IT'],es:['Spanish · 스페인어','es-ES'],el:['Greek · 그리스어','el-GR']};
let lang=LANGS[qs.get('l')]?qs.get('l'):'pl';
let saved=null;try{saved=localStorage.getItem('oml-home-ui')}catch(e){}
const ui=['ko','en'].includes(qs.get('ui'))?qs.get('ui'):saved||(/^ko/i.test(navigator.language)?'ko':'en');
const L=(en,ko)=>ui==='ko'?ko:en;document.documentElement.lang=ui;
const CATS=[['card','Cardinal','기수'],['ord','Ordinal','서수'],['time','Time','시간'],['date','Date','날짜'],['money','Money','돈']];
let cat=CATS.some(c=>c[0]===qs.get('c'))?qs.get('c'):'card',cur,streak=0;
const R=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pick=a=>a[R(0,a.length-1)];
const MONTHS='January February March April May June July August September October November December'.split(' ');
const fmt=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,lang==='ko'?',':' ');
// one value of a category: [key, figure shown, reading]
function make(c,near){
  const N=NUM[lang];
  if(c==='card'){
    if(lang==='ko'&&(near?near.cnt:Math.random()<.5)){const u=near?near.u:pick(['개','명','살','마리','권']),n=near?Math.max(1,near.n+pick([-10,-2,-1,1,2,10])):R(1,40);
      return {k:'c'+n,fig:n+u,read:N.counter(n)+' '+u,cnt:true,u,n}}
    let n=near?Math.abs(near.n+pick([-100,-10,-1,1,10,100,9,-9])):pick([R(0,20),R(21,100),R(101,999),R(1000,9999)]);
    return {k:n,fig:fmt(n),read:N.card(n),n}}
  if(c==='ord'){const max=lang==='es'?20:lang==='el'?31:100,n=near?Math.min(max,Math.max(1,near.n+pick([-10,-2,-1,1,2,10]))):R(1,max===100&&Math.random()<.7?31:max);
    return {k:n,fig:(lang==='ko'?'#':'')+n+(lang==='ko'?'':lang==='pl'||lang==='el'?'.':'º'),read:N.ord(n),n}}
  if(c==='time'){const max=lang==='pl'?23:lang==='ko'?12:10;let h=R(1,max),m=5*R(0,11);
    if(near){h=near.h;m=near.m;if(Math.random()<.5)h=(h-1+pick([1,max-1]))%max+1;else m=(m+pick([5,10,15,30,45,50,55]))%60}
    return {k:h*100+m,fig:h+':'+String(m).padStart(2,'0'),read:N.time(h,m),h,m}}
  if(c==='date'){let d=R(1,28),mo=R(1,12);
    if(near){d=near.d;mo=near.mo;if(Math.random()<.5)d=(d-1+pick([1,2,10,26,27]))%28+1;else mo=(mo-1+pick([1,2,10,11]))%12+1}
    return {k:mo*100+d,fig:lang!=='ko'&&ui==='ko'?mo+'월 '+d+'일':d+' '+MONTHS[mo-1],read:N.date(d,mo),d,mo}}
  if(lang==='ko'){const n=near?Math.max(100,near.n+pick([-10000,-1000,-100,100,1000,10000])):pick([100*R(1,99),100*R(100,999),10000*R(1,300)]);
    return {k:n,fig:'₩'+fmt(n),read:N.money(n),n}}
  let n=near?Math.max(1,near.n+pick([-10,-2,-1,0,1,2,10])):R(1,Math.random()<.8?100:999),ct=near?pick([near.c,(near.c+pick([5,10,50,95]))%100]):pick([0,0,50,5*R(1,19)]);
  if(lang==='it'&&n!==1&&n%10===1&&n%100!==11)n++;
  if((lang==='it'||lang==='es'||lang==='el')&&ct%10===1)ct+=4;
  const amount=fmt(n)+(ct?','+String(ct).padStart(2,'0'):'');
  return {k:n*100+ct,fig:lang==='pl'?amount+' zł':'€'+amount,read:N.money(n,ct),n,c:ct};
}
function ask(){
  const right=make(cat),set=[right];
  for(let i=0;set.length<4&&i<200;i++){const x=make(cat,right);if(x.fig!==right.fig&&x.read&&!set.some(y=>y.read===x.read||y.fig===x.fig))set.push(x)}
  set.sort(()=>Math.random()-.5);
  const rev=Math.random()<.5;cur={right,set,rev,done:false};
  const q=$('q');q.textContent=rev?right.read:right.fig;q.className=rev?'long':'';q.lang=rev?lang:ui;
  $('opts').innerHTML='';$('fb').textContent='';$('say').hidden=$('next').hidden=true;
  for(const o of set){const b=document.createElement('button');b.type='button';b.textContent=rev?o.fig:o.read;if(!rev)b.lang=lang;b.onclick=()=>answer(o,b);$('opts').appendChild(b)}
}
function answer(o,b){
  if(cur.done)return;cur.done=true;
  const {right,set,rev}=cur,ok=o===right;streak=ok?streak+1:0;
  SRS.mark?.(Date.now(),ok);
  [...$('opts').children].forEach((x,i)=>{if(set[i]===right)x.className='good'});if(!ok)b.className='bad';
  const fb=$('fb');fb.textContent=(ok?L('Right','맞았어요'):L('Not quite','아쉬워요'))+' · '+right.fig+' = '+right.read+(streak>2?` · ${streak}🔥`:'');
  if(lang==='el'){const p=document.createElement('div');p.className='r';p.textContent=NUM.roman(right.read);fb.appendChild(p)}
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
  $('cats').innerHTML='';for(const [k,en,ko] of CATS){const b=document.createElement('button');b.type='button';b.textContent=L(en,ko);b.setAttribute('aria-pressed',k===cat);b.onclick=()=>{cat=k;draw()};$('cats').appendChild(b)}
  $('rule').textContent=RULES[lang][cat][ui==='ko'?1:0];ask();
}
for(const [k,[n]] of Object.entries(LANGS))$('lang').add(new Option(n,k,false,k===lang));
$('lang').onchange=e=>{lang=e.target.value;streak=0;history.replaceState(null,'','?l='+lang+'&ui='+ui);draw()};
$('next').onclick=ask;
$('say').onclick=()=>{const u=new SpeechSynthesisUtterance(cur.right.read);u.lang=LANGS[lang][1];u.rate=.85;speechSynthesis.cancel();speechSynthesis.speak(u)};
draw();
})();
