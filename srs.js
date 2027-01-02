/* Spaced review shared by all games: a studied word comes back after 2, 3, 7, 14, 30, then 60 days.
   A mistake sends it back to 2 days. Practising before the date does not move the schedule.
   The dates are stored in each game's own study log. */
const SRS=(()=>{
  const DAYS=[2,3,7,14,30,60];
  const day=(t,add=0)=>{const x=new Date(t);return new Date(x.getFullYear(),x.getMonth(),x.getDate()+add).getTime()};
  // entries saved before this feature have no date: count 2 days from the last study
  const dueAt=e=>e.due??day(e.last??e.t??0,DAYS[0]);
  const isDue=(e,now=Date.now())=>!!e&&dueAt(e)<=now;
  // schedule after a word was studied; old is its entry before, ok means no mistake
  // study dates (this device only), kept only after the visitor picked a study style on the home page
  // monthly totals for the home page summary: a new key, kept on this device only
  const tally=(now,ok)=>{try{
    const x=new Date(now),ym=x.getFullYear()*100+x.getMonth()+1,h=x.getHours();
    const all=JSON.parse(localStorage.getItem('oml-stats')||'{}'),m=all[ym]||(all[ym]={d:[],n:0,g:0,ok:0,t:[0,0,0,0]});
    if(!m.d.includes(x.getDate()))m.d.push(x.getDate());
    m.n++;if(ok!==undefined){m.g++;if(ok)m.ok++}
    m.t[h>=5&&h<11?0:h>=11&&h<15?1:h>=15&&h<22?2:3]++;
    for(const k of Object.keys(all).sort().slice(0,-24))delete all[k];
    localStorage.setItem('oml-stats',JSON.stringify(all));
  }catch(e){}};
  const mark=(now=Date.now(),ok)=>{tally(now,ok);try{
    const st=JSON.parse(localStorage.getItem('oml-style')||'null');if(!st||st.s==='none')return;
    const x=new Date(now),d=x.getFullYear()*1e4+(x.getMonth()+1)*100+x.getDate();
    const a=JSON.parse(localStorage.getItem('oml-days')||'[]');
    if(a[a.length-1]!==d&&!a.includes(d))localStorage.setItem('oml-days',JSON.stringify([...a,d].slice(-60)));
  }catch(e){}};
  const next=(old,ok,now=Date.now())=>{
    mark(now,!!ok);
    if(!old||!ok)return {box:0,due:day(now,DAYS[0])};
    if(!isDue(old,now))return {box:old.box||0,due:dueAt(old)};
    const box=Math.min((old.box||0)+1,DAYS.length-1);return {box,due:day(now,DAYS[box])};
  };
  // one of the five most overdue items, or null; entryOf(item) is its log entry
  const choose=(items,entryOf,now=Date.now())=>{
    const due=[];for(const x of items){const e=entryOf(x);if(isDue(e,now))due.push([dueAt(e),x])}
    if(!due.length)return null;due.sort((a,b)=>a[0]-b[0]);
    return due[Math.floor(Math.random()*Math.min(5,due.length))][1];
  };
  const TXT={ko:['🔁 복습','다음 복습: {n}일 뒤'],en:['🔁 Review','Next review in {n} days'],ru:['🔁 Повторение','Следующее повторение через {n} дн.'],pl:['🔁 Powtórka','Następna powtórka za {n} dni'],fr:['🔁 Révision','Prochaine révision dans {n} jours']};
  const txt=l=>TXT[(l||document.documentElement.lang||'en').slice(0,2)]||TXT.en;
  const tag=l=>txt(l)[0];
  const when=(e,l)=>e&&e.due?txt(l)[1].replace('{n}',Math.max(1,Math.round((e.due-day(Date.now()))/864e5))):'';
  return {DAYS,dueAt,isDue,next,choose,tag,when,mark};
})();
// a visible keyboard focus ring and less motion for people who ask for it
(()=>{const st=document.createElement('style');st.textContent=':focus-visible{outline:3px solid #2563eb;outline-offset:2px}@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}';document.head.append(st)})();
// offline support on the website; skipped where this file is inlined (no script address)
(()=>{const s=document.currentScript&&document.currentScript.src;
  if(s&&'serviceWorker' in navigator&&/^https?:/.test(s))navigator.serviceWorker.register(new URL('sw.js',s)).catch(()=>{});})();
// a button back to the main page at the top of every game (not on the main page, not in the single-file copy)
(()=>{const s=document.currentScript&&document.currentScript.src;if(!s)return;
  const home=new URL('index.html',s);if(location.href.split(/[?#]/)[0].replace(/index\.html$/,'')===home.href.replace(/index\.html$/,''))return;
  addEventListener('DOMContentLoaded',()=>{const a=document.createElement('a');a.id='home';a.href=home.href;
    const label=()=>{const ko=(document.documentElement.lang||'').startsWith('ko');a.innerHTML='<span aria-hidden="true">⌂ </span>'+(ko?'메인':'Home')};
    a.style.cssText='display:block;width:max-content;margin:6px 0 0 10px;padding:6px 14px;border:1px solid #8886;border-radius:999px;font:600 14px system-ui,sans-serif;color:inherit;text-decoration:none';
    label();new MutationObserver(label).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});const n=document.createElement('nav');n.setAttribute('aria-label','Home');n.append(a);document.body.prepend(n)});
})();

/* Gender badge for nouns, shown next to the meaning after a word is solved.
   lang: target language; a: article (for Polish the part-of-speech letter m f n p). */
(()=>{
const words=s=>new Set(s.split(';'));
// German "die" nouns that only exist in the plural
const DE_PL=words('Eltern;Großeltern;Geschwister;Ferien;Leute;Kosten;Nebenkosten;Schulden;Umgangsformen;Lebensmittel;Möbel;Einnahmen;Ausgaben;Daten;Medien;Unterlagen;Kenntnisse;Öffnungszeiten;Lebenshaltungskosten;Spesen;Gebühren');
// Italian l' hides the gender: listed one by one, an unlisted word gets no badge
const IT_F=words('idea;aria;ape;acqua;arancia;uva;insalata;ora;isola;erba;età;azienda;acciuga;allergia;uscita;università;estate;escursione;onda;autostrada;assicurazione;ambasciata;alba;agenda;epoca;assunzione;ambulanza;alimentazione;unghia;opera;abitudine alimentare;applicazione;offerta;amicizia;abitudine;esperienza;ipotesi;indagine;impresa;economia;uguaglianza;opinione;occasione;opportunità;integrazione;emergenza;emarginazione;inflazione;occupazione;ingerenza;indole;indignazione;empatia;arroganza;umiltà;ipocrisia;epistemologia;analogia;antitesi;iperbole;ironia;alluvione;emissione;intelligenza artificiale;invenzione;egemonia;opposizione;accoglienza;evasione fiscale');
const IT_M=words('amore;amico;occhio;uomo;orecchio;olio;armadio;orologio;agosto;autobus;aereo;indirizzo;albero;animale;uccello;euro;asciugamano;uovo;ombrello;appartamento;ascensore;incrocio;angolo;arrivo;impiegato;operaio;infermiere;antipasto;aglio;aceto;esame;errore;esercizio;ingresso;asilo;aeroporto;albergo;ospedale;ufficio;autunno;inverno;anno;affitto;orario;imbarco;ostello;ombrellone;ufficio informazioni;abbonamento;arcobaleno;anticipo;istante;appuntamento di lavoro;incidente;osso;amministratore;inquilino;elettrodomestico;idraulico;elettricista;autore;attore;allenamento;ingrediente;impasto;allergene;assaggio;allegato;aggiornamento;ambulatorio;orecchino;anello;esempio;appuntamento;approccio;ambito;aspetto;argomento;aumento;investimento;obbligo;accordo;impegno;ambiente;obiettivo;atteggiamento;emendamento;auspicio;assioma;enigma;ossimoro;eufemismo;ecosistema;inquinamento;approvvigionamento;algoritmo;astensionismo;illecito;imputato');
const IT_B=words('autista;ospite;utente');
function of(lang,a,w){ // [gender, plural, note] or null
  if(lang==='pl')return {m:['m'],f:['f'],n:['n'],p:['',1]}[a]||null;
  if(lang==='es')return a==='el'?(w==='agua'||w==='aula'||w==='águila'||w==='alma'||w==='área'||w==='arma'||w==='hambre'?['f',0,'el']:['m']):{la:['f'],los:['m',1],las:['f',1]}[a]||null;
  if(lang==='el')return {'ο':['m'],'η':['f'],'το':['n'],'τα':['n',1],'οι':[/οι$/.test(w)?'m':'f',1]}[a]||null;
  if(lang==='de')return a==='die'?(DE_PL.has(w)?['',1]:['f']):{der:['m'],das:['n']}[a]||null;
  if(lang==='it')return a==="l'"?(IT_F.has(w)?['f']:IT_M.has(w)?['m']:IT_B.has(w)?['mf']:null):{il:['m'],lo:['m'],la:['f'],i:['m',1],gli:['m',1],le:['f',1]}[a]||null;
  return null;
}
const T={ko:{m:'남성 명사',f:'여성 명사',n:'중성 명사',mf:'남성·여성 명사','':'명사',pl:' · 복수',el:' (단수 앞에는 el)'},
  pl:{m:'rodzaj męski',f:'rodzaj żeński',n:'rodzaj nijaki',mf:'męski i żeński','':'rzeczownik',pl:' · l. mn.',el:' (z rodzajnikiem el)'},
  en:{m:'masculine noun',f:'feminine noun',n:'neuter noun',mf:'masculine or feminine noun','':'noun',pl:' · plural',el:' (takes el in the singular)'}};
window.GENDER=(lang,a,w,ui)=>{
  const g=of(lang,a,w);if(!g)return '';
  const t=T[ui||document.documentElement.lang]||T.en;
  if(!document.getElementById('gcss')){const s=document.createElement('style');s.id='gcss';s.textContent='.gd{display:inline-block;margin-left:8px;padding:1px 9px;border:2px solid currentColor;border-radius:999px;font:700 13px/1.5 system-ui,sans-serif;vertical-align:middle;white-space:nowrap}.gd.m{color:#1d5fd1}.gd.f{color:#c2185b}.gd.n{color:#157f3b}@media(prefers-color-scheme:dark){.gd.m{color:#7fb0ff}.gd.f{color:#ff7eb0}.gd.n{color:#5fd08a}}';document.head.appendChild(s)}
  return `<span class="gd ${g[0]}">${t[g[0]]}${g[1]?t.pl:''}${g[2]?t[g[2]]:''}</span>`;
};
})();
