/* How numbers, ordinals, times, dates and money are read in each target language.
   Rule-made; cardinals for ko/pl/it/es are cross-checked with num2words. Not reviewed by native speakers. */
(g=>{
const W=s=>s.split(' ');
const join=(...a)=>a.filter(Boolean).join(' ');
/* Korean */
const kd=['','일','이','삼','사','오','육','칠','팔','구'];
const k4=n=>[[1000,'천'],[100,'백'],[10,'십']].reduce((s,[v,u])=>{const d=Math.floor(n/v)%10;return s+(d?(d>1?kd[d]:'')+u:'')},'')+kd[n%10];
const sino=n=>n===0?'영':n<10000?k4(n):join((n<20000?'':k4(Math.floor(n/10000)))+'만',k4(n%10000));
const nt=['','열','스물','서른','마흔','쉰','예순','일흔','여든','아흔'],no=['','하나','둘','셋','넷','다섯','여섯','일곱','여덟','아홉'],nc=['','한','두','세','네'];
const native=n=>nt[Math.floor(n/10)]+no[n%10];
const counter=n=>n===100?'백':n===20?'스무':nt[Math.floor(n/10)]+(n%10&&n%10<5?nc[n%10]:no[n%10]);
const ko={card:sino,native,counter,ord:n=>n===1?'첫 번째':counter(n)+' 번째',
  time:(h,m)=>join(counter(h)+' 시',m&&sino(m)+' 분'),
  date:(d,mo)=>join(['일','이','삼','사','오','유','칠','팔','구','시','십일','십이'][mo-1]+'월',sino(d)+' 일'),
  money:n=>sino(n)+' 원'};
/* Polish */
const p1=W('zero jeden dwa trzy cztery pięć sześć siedem osiem dziewięć dziesięć jedenaście dwanaście trzynaście czternaście piętnaście szesnaście siedemnaście osiemnaście dziewiętnaście');
const p10=W('- - dwadzieścia trzydzieści czterdzieści pięćdziesiąt sześćdziesiąt siedemdziesiąt osiemdziesiąt dziewięćdziesiąt');
const p100=W('- sto dwieście trzysta czterysta pięćset sześćset siedemset osiemset dziewięćset');
const pform=(n,one,few,many)=>n===1?one:n%10>=2&&n%10<=4&&!(n%100>=12&&n%100<=14)?few:many;
const pl999=n=>join(n>=100&&p100[Math.floor(n/100)],n%100<20?(n%100?p1[n%100]:''):join(p10[Math.floor(n%100/10)],n%10&&p1[n%10]));
const plc=n=>{if(n===0)return 'zero';const k=Math.floor(n/1000);return join(k&&(k===1?'tysiąc':pl999(k)+' '+pform(k,'tysiąc','tysiące','tysięcy')),pl999(n%1000))};
const po=W('- pierwszy drugi trzeci czwarty piąty szósty siódmy ósmy dziewiąty dziesiąty jedenasty dwunasty trzynasty czternasty piętnasty szesnasty siedemnasty osiemnasty dziewiętnasty');
const po10=W('- - dwudziesty trzydziesty czterdziesty pięćdziesiąty sześćdziesiąty siedemdziesiąty osiemdziesiąty dziewięćdziesiąty');
const plo=n=>n===100?'setny':n<20?po[n]:join(po10[Math.floor(n/10)],n%10&&po[n%10]);
const fem=s=>s.replace(/(drug)i\b/g,'$1a').replace(/(trzec)i\b/g,'$1ia').replace(/y\b/g,'a');
const pm=W('stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia');
const pl={card:plc,ord:plo,
  time:(h,m)=>'Jest '+join(fem(plo(h)),m&&(m<10?'zero ':'')+plc(m)),
  date:(d,mo)=>'Dzisiaj jest '+plo(d)+' '+pm[mo-1],
  money:(n,c)=>join(plc(n),pform(n,'złoty','złote','złotych'),c&&plc(c)+' '+pform(c,'grosz','grosze','groszy'))};
/* Italian */
const i1=W('zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove');
const i10=W('- - venti trenta quaranta cinquanta sessanta settanta ottanta novanta');
const i99=n=>{if(n<20)return n?i1[n]:'';let t=i10[Math.floor(n/10)];const u=n%10;if(u===1||u===8)t=t.slice(0,-1);return t+(u?i1[u]:'')};
const i999=n=>{const h=Math.floor(n/100),r=i99(n%100);let s=h?(h>1?i1[h]:'')+'cento':'';if(s&&r.startsWith('ott'))s=s.slice(0,-1);return s+r};
const itc=n=>{if(n===0)return 'zero';const k=Math.floor(n/1000),s=(k?(k===1?'mille':i999(k)+'mila'):'')+i999(n%1000);return s.length>3&&s.endsWith('tre')?s.slice(0,-1)+'é':s};
const io=W('- primo secondo terzo quarto quinto sesto settimo ottavo nono decimo');
const ito=n=>{if(n<=10)return io[n];const c=itc(n);return c.endsWith('tré')?c.slice(0,-1)+'eesimo':c.endsWith('sei')?c+'esimo':c.slice(0,-1)+'esimo'};
const clock=(h,m,x)=>{const nx=h+1;if(!m)return x.at(h);if(m===15)return x.at(h)+x.q;if(m===30)return x.at(h)+x.half;if(m===45)return x.at(nx)+x.lq;return m<30||m<45?x.at(h)+x.and+x.n(m):x.at(nx)+x.less+x.n(60-m)};
const im=W('gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre');
const it={card:itc,ord:ito,
  time:(h,m)=>clock(h,m,{at:h=>h===1?'È l’una':'Sono le '+itc(h),q:' e un quarto',half:' e mezza',lq:' meno un quarto',and:' e ',less:' meno ',n:itc}),
  date:(d,mo)=>(d===1?'il primo':d===8||d===11?'l’'+itc(d):'il '+itc(d))+' '+im[mo-1],
  money:(n,c)=>join(n===1?'un euro':itc(n)+' euro',c&&'e '+itc(c)+' centesimi')};
/* Spanish */
const s1=W('cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete veintiocho veintinueve');
const s10=W('- - - treinta cuarenta cincuenta sesenta setenta ochenta noventa');
const s100=W('- ciento doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos novecientos');
const s999=n=>n===100?'cien':join(n>=100&&s100[Math.floor(n/100)],n%100<30?(n%100?s1[n%100]:''):join(s10[Math.floor(n%100/10)],n%10&&'y '+s1[n%10]));
const apo=s=>s.replace(/veintiuno$/,'veintiún').replace(/uno$/,'un');
const esc=n=>{if(n===0)return 'cero';const k=Math.floor(n/1000);return join(k&&(k===1?'mil':apo(s999(k))+' mil'),s999(n%1000))};
const so=['-','primero','segundo','tercero','cuarto','quinto','sexto','séptimo','octavo','noveno','décimo','undécimo','duodécimo','decimotercero','decimocuarto','decimoquinto','decimosexto','decimoséptimo','decimoctavo','decimonoveno','vigésimo'];
const sm=W('enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre');
const es={card:esc,ord:n=>so[n],
  time:(h,m)=>clock(h,m,{at:h=>h===1?'Es la una':'Son las '+esc(h),q:' y cuarto',half:' y media',lq:' menos cuarto',and:' y ',less:' menos ',n:esc}),
  date:(d,mo)=>'el '+esc(d)+' de '+sm[mo-1],
  money:(n,c)=>join(n===1?'un euro':apo(esc(n))+' euros',c&&'con '+apo(esc(c))+' céntimos')};
/* Greek (neuter numbers for counting and money, feminine for hours and days of the month) */
const g1=W('μηδέν ένα δύο τρία τέσσερα πέντε έξι επτά οκτώ εννέα δέκα έντεκα δώδεκα δεκατρία δεκατέσσερα δεκαπέντε δεκαέξι δεκαεπτά δεκαοκτώ δεκαεννέα');
const g10=W('- - είκοσι τριάντα σαράντα πενήντα εξήντα εβδομήντα ογδόντα ενενήντα');
const g100=W('- εκατό διακόσια τριακόσια τετρακόσια πεντακόσια εξακόσια επτακόσια οκτακόσια εννιακόσια');
const g999=n=>join(n>=100&&(n<200&&n%100?'εκατόν':g100[Math.floor(n/100)]),n%100<20?(n%100?g1[n%100]:''):join(g10[Math.floor(n%100/10)],n%10&&g1[n%10]));
const gfem=s=>s.replace(/ένα$/,'μία').replace('δεκατρία','δεκατρείς').replace('δεκατέσσερα','δεκατέσσερις').replace(/(^| )τρία$/,'$1τρεις').replace(/(^| )τέσσερα$/,'$1τέσσερις');
const elc=n=>{if(n===0)return 'μηδέν';const k=Math.floor(n/1000),th=k===1?'χίλια':k&&gfem(g999(k)).replace(/κόσια/g,'κόσιες')+' χιλιάδες';return join(th,g999(n%1000))};
const go=W('- πρώτος δεύτερος τρίτος τέταρτος πέμπτος έκτος έβδομος όγδοος ένατος δέκατος ενδέκατος δωδέκατος');
const elo=n=>n<=12?go[n]:n<20?'δέκατος '+go[n-10]:join(n<30?'εικοστός':'τριακοστός',n%10&&go[n%10]);
const gm=W('Ιανουαρίου Φεβρουαρίου Μαρτίου Απριλίου Μαΐου Ιουνίου Ιουλίου Αυγούστου Σεπτεμβρίου Οκτωβρίου Νοεμβρίου Δεκεμβρίου');
const el={card:elc,ord:elo,
  time:(h,m)=>clock(h,m,{at:h=>'Είναι '+gfem(elc(h)),q:' και τέταρτο',half:' και μισή',lq:' παρά τέταρτο',and:' και ',less:' παρά ',n:elc}),
  date:(d,mo)=>(d===1?'πρώτη':gfem(elc(d)))+' '+gm[mo-1],
  money:(n,c)=>join(elc(n)+' ευρώ',c&&'και '+elc(c)+' λεπτά')};
/* Greek in Latin letters; the accent marks the stressed vowel */
const roman=s=>{const base=c=>c.normalize('NFD').replace(/\u0301/g,'').normalize('NFC'),ac={a:'á',e:'é',i:'í',o:'ó',u:'ú'};
  const two={'ου':'u','αι':'e','ει':'i','οι':'i','αυ':'av','ευ':'ev','μπ':'b','ντ':'d','γκ':'g','γγ':'ng','τσ':'ts','τζ':'dz'};
  const one={α:'a',β:'v',γ:'gh',δ:'dh',ε:'e',ζ:'z',η:'i',θ:'th',ι:'i',κ:'k',λ:'l',μ:'m',ν:'n',ξ:'ks',ο:'o',π:'p',ρ:'r',σ:'s',ς:'s',τ:'t',υ:'i',φ:'f',χ:'kh',ψ:'ps',ω:'o','ϊ':'i','ΐ':'i','ϋ':'i'};
  return s.split(' ').map(w=>{const L=[...w.toLowerCase()];let o='';for(let i=0;i<L.length;i++){const a=base(L[i]),b=L[i+1]?base(L[i+1]):'',p=two[a+b];
    let r=p||one[a]||L[i];const stressed=p?L[i+1].normalize('NFD').includes('\u0301'):L[i].normalize('NFD').includes('\u0301');
    if(p){if((a+b==='αυ'||a+b==='ευ')&&'θκξπστφχψ'.includes(base(L[i+2]||' ')))r=r[0]+'f';if(a+b==='μπ'&&o)r='mb';if(a+b==='ντ'&&o)r='nd';i++}
    if(a==='γ'&&!p&&'ειηυ'.includes(base(L[i+1]||' ')))r='y';
    if(stressed)r=r.replace(/[aeiou]/,v=>ac[v]);o+=r}return o}).join(' ')};
g.NUM={ko,pl,it,es,el,roman};
})(typeof window==='undefined'?globalThis:window);
