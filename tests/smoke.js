// Smoke test: every page loads without errors, a word can be played through, and the VOC widget opens.
const {chromium}=require('playwright');const path=require('path');
const root=path.resolve(__dirname,'..');
const pages=[['polish/index.html','pl-ko-en'],...['english','russian','polish','french'].map(l=>[`korean-for-${l}/index.html`,l]),...['korean','polish','english'].map(l=>[`italian-for-${l}/index.html`,'it']),['spanish-for-korean/index.html','es-ko'],['spanish-for-english/index.html','es-en'],['greek-for-korean/index.html','el-ko'],['german-for-korean/index.html','de-ko']];
(async()=>{const b=await chromium.launch();let fail=0;
for(const [f,site] of pages){
  const p=await (await b.newContext({viewport:{width:360,height:740}})).newPage();const errs=[];
  p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/fonts\.|net::ERR|Failed to load resource/.test(m.text()))errs.push(m.text())});
  await p.goto('file://'+path.join(root,f));await p.waitForTimeout(500);
  try{
    await p.click('#b');await p.waitForTimeout(300);
    for(let i=0;i<3;i++){await p.evaluate(()=>document.querySelector('#opts button').click());await p.waitForTimeout(1350)}
    const fin=await p.waitForSelector('#sp',{timeout:4000}).then(()=>true).catch(()=>false);
    await p.click('#voc-b');const vocOpen=await p.$eval('#voc-d',d=>d.open);
    const ok=fin&&vocOpen&&!errs.length;if(!ok)fail++;
    console.log(ok?'PASS':'FAIL',f,'finished:',fin,'voc:',vocOpen,errs.join(' | '));
  }catch(e){fail++;console.log('FAIL',f,e.message,errs.join(' | '))}
}
// landing page: picker renders, switching native language updates the links
{const p=await (await b.newContext({viewport:{width:360,height:740},locale:'en-US'})).newPage();const errs=[];
 p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://gc.zgo.at/**',r=>r.abort());
 try{await p.goto('file://'+path.join(root,'index.html'));await p.waitForTimeout(300);
  const has=async()=>p.$$eval('#target button',a=>a.map(x=>x.textContent));
  const href=()=>p.$eval('#start',x=>x.getAttribute('href'));const nth=(box,i)=>p.click(`#${box} button:nth-child(${i})`);
  const t1=await href();await nth('target',3);const t2=await href();
  await nth('native',2);const t3=await href();const lang=await p.evaluate(()=>document.documentElement.lang);
  await nth('native',3);const t4=await href();
  const ok=t1==='korean-for-english/'&&t2==='italian-for-english/'&&t3==='italian-for-korean/'&&t4==='korean-for-russian/'&&lang==='ko'&&!errs.length;
  console.log(ok?'PASS':'FAIL','index.html (landing)',ok?'':JSON.stringify({t1,t2,t3,t4,lang,errs}));if(!ok)fail++}
 catch(e){fail++;console.log('FAIL landing',e.message)}}
// hanja page: play one character through its three steps and reach the reveal
{const p=await (await b.newContext({viewport:{width:360,height:740}})).newPage();const errs=[];
 p.on('pageerror',e=>errs.push(e.message));await p.route('https://gc.zgo.at/**',r=>r.abort());
 try{await p.goto('file://'+path.join(root,'hanja/index.html'));await p.waitForTimeout(300);
  for(const lv of ['0','3']){await p.selectOption('#lv',lv);await p.click('#go');
   for(let k=0;k<3;k++){await p.click('#opts button[data-r="1"]');await p.waitForTimeout(1200)}
   if(!(await p.$('#next')))throw new Error('no reveal at level '+lv)}
  const ok=!errs.length;console.log(ok?'PASS':'FAIL','hanja/index.html',ok?'':errs.join(' | '));if(!ok)fail++}
 catch(e){fail++;console.log('FAIL hanja',e.message,errs.join(' | '))}}
// study records saved by earlier versions must still import. Never edit an old fixture: add a new one.
for(const name of require('fs').readdirSync(path.join(__dirname,'fixtures')).filter(x=>x.startsWith('record-'))){
 const p=await (await b.newContext()).newPage();const errs=[];
 p.on('pageerror',e=>errs.push(e.message));await p.route('https://gc.zgo.at/**',r=>r.abort());
 try{const code=require('fs').readFileSync(path.join(__dirname,'fixtures',name),'utf8').trim(),want=JSON.parse(code.replace(/^OML\d+:/,''));
  await p.goto('file://'+path.join(root,'polish/index.html'));await p.click('#mvh');await p.fill('#mvt',code);await p.click('#mvi');
  await p.reload();await p.waitForTimeout(300);
  const got=await p.evaluate(()=>JSON.parse(localStorage.getItem('wordgap-pl-en')));
  const lost=['log','slog'].flatMap(k=>Object.entries(want[k]).filter(([w,v])=>!got[k][w]||['l','n','ok','last','due'].some(f=>v[f]!==undefined&&got[k][w][f]!==v[f])).map(([w])=>w));
  const ok=!lost.length&&got.lv===want.lv&&!errs.length;console.log(ok?'PASS':'FAIL',name,ok?'':JSON.stringify({lost,lv:got.lv,errs}));if(!ok)fail++}
 catch(e){fail++;console.log('FAIL',name,e.message)}}
// mock test: it reads its questions from the study app, so it needs a web server
{const http=require('http'),fs=require('fs');
 const srv=http.createServer((q,r)=>{let f=path.join(root,q.url.split('?')[0]);if(f.endsWith('/'))f+='index.html';fs.readFile(f,(e,d)=>{if(e){r.statusCode=404;return r.end()}r.setHeader('content-type',f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html; charset=utf-8':'application/octet-stream');r.end(d)})});
 await new Promise(ok=>srv.listen(0,ok));
 const p=await (await b.newContext({serviceWorkers:'block'})).newPage();const errs=[];
 p.on('pageerror',e=>errs.push(e.message));await p.route('https://gc.zgo.at/**',r=>r.abort());
 try{await p.goto(`http://localhost:${srv.address().port}/mock-test/`);await p.waitForSelector('[data-ver="1"]',{timeout:8000});
  const bad=await p.evaluate(()=>{const out=[];for(const l of ['A1','A2','B1','B2','C1','C2'])for(let v=0;v<=15;v++){const q=__mock.build(l,'all',v);if(q.length!==50||q.some(x=>new Set(x.o).size!==4||!x.o.includes(x.a)))out.push(l+v)}return out});
  const ok=!bad.length&&!errs.length;console.log(ok?'PASS':'FAIL','mock-test',ok?'':JSON.stringify({bad,errs}));if(!ok)fail++}
 catch(e){fail++;console.log('FAIL mock-test',e.message,errs.join(' | '))}
 srv.close()}
{const fs=require('fs'),want=fs.readdirSync(root,{withFileTypes:true}).filter(d=>d.isDirectory()&&fs.existsSync(path.join(root,d.name,'index.html'))).map(d=>d.name+'/').concat('').sort();
  const got=[...fs.readFileSync(path.join(root,'sitemap.xml'),'utf8').matchAll(/<loc>https:\/\/[^/]+\/one-missing-letter\/(.*?)<\/loc>/g)].map(m=>m[1]).sort();
  const ok=JSON.stringify(want)===JSON.stringify(got);console.log(ok?'PASS':'FAIL','sitemap lists every page',ok?'':JSON.stringify({want,got}));if(!ok)fail++}
  {const p=await (await b.newContext({serviceWorkers:'block'})).newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/gc\.zgo\.at|fonts\./,r=>r.abort());
  let ok=false,why='';
  try{await p.goto('file://'+path.join(root,'polish/index.html'));await p.click('#mineh');await p.fill('#minew','reklamówka');await p.fill('#minem','bag');await p.click('#minea');await p.click('#mines');
    const asking=await p.isVisible('#opts button'),rec=await p.evaluate(()=>{document.querySelector('#mvc').click();return document.querySelector('#mvt').value});
    await p.reload();ok=asking&&JSON.parse(rec.slice(5)).my[0].w==='reklamówka'&&/\(1\)/.test(await p.textContent('#mineh'))&&!errs.length}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','polish my words',ok?'':why+' '+errs.join(' | '));if(!ok)fail++}
  // study records must survive an update: kept on the device, or only in the account (a new device or a new artifact version)
{const fs=require('fs'),old={lv:'B1',mode:'w',rep:3,adv:0,auto:true,at:1000,slog:{},log:{}};
  for(const w of ['woda','chleb','mleko'])old.log[w]={w,l:'A1',done:true,n:3,ok:3,first:1,last:2,m:w};
  const open=async seed=>{const p=await (await b.newContext({serviceWorkers:'block'})).newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/gc\.zgo\.at|fonts\./,r=>r.abort());
    await p.addInitScript(seed,old);await p.goto('file://'+path.join(root,'polish/index.html'));return {p,errs}};
  const state=p=>p.evaluate(()=>({lv:document.querySelector('#lvls').value,rows:document.querySelectorAll('#rows .wb').length,sent:window.__state||[]}));
  for(const [name,seed,wait] of [
    ['record on this device survives update',o=>{if(!localStorage.getItem('wordgap-pl-en'))localStorage.setItem('wordgap-pl-en',JSON.stringify(o))},500],
    ['record in the account is restored',o=>{window.__state=[];const docs=[{kind:'state',at:o.at,lv:o.lv,mode:'w'},...Object.values(o.log)];
      window.claude={use:async n=>n==='db'?{collection:()=>({get:()=>new Promise(r=>setTimeout(()=>r({docs:docs.map(d=>({data:()=>d}))}),800))}),doc:()=>({set:async v=>{if(v.kind==='state')window.__state.push(v.lv)}})}:{id:async()=>'u'}}},3500]]){
    let ok=false,why='';
    try{const {p,errs}=await open(seed);await p.waitForTimeout(wait);const r=await state(p);ok=r.lv==='B1'&&r.rows===3&&r.sent.every(x=>x==='B1')&&!errs.length;why=JSON.stringify({r,errs})}catch(e){why=e.message}
    console.log(ok?'PASS':'FAIL',name,ok?'':why);if(!ok)fail++}}
  {const p=await (await b.newContext({viewport:{width:360,height:640},serviceWorkers:'block'})).newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/gc\.zgo\.at|fonts\./,r=>r.abort());
  let ok=false,why='';
  try{await p.goto('file://'+path.join(root,'polish/index.html'));await p.click('[data-m="g"]');
    const early=await p.isVisible('.prac .gm'),other=await p.isVisible('#stage');await p.click('.go4 button');
    const done=await p.isVisible('.prac .gr')&&await p.isVisible('.go4 .ok');await p.reload();
    const kept=await p.evaluate(()=>Object.keys(JSON.parse(localStorage.getItem('wordgap-pl-en')).glog).length);
    ok=!early&&!other&&done&&kept===1&&!errs.length;why=JSON.stringify({early,other,done,kept,errs})}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','polish grammar practice',ok?'':why);if(!ok)fail++}
  {const p=await (await b.newContext({viewport:{width:360,height:640},serviceWorkers:'block'})).newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/gc\.zgo\.at|fonts\./,r=>r.abort());
  let ok=false,why='';
  try{await p.goto('file://'+path.join(root,'polish/index.html'));await p.click('[data-m="g"]');
    const empty=await (async()=>{await p.click('[data-pr="view"][data-v="t"]');const n=await p.$$eval('[data-pr="tnew"]',a=>a.length);await p.click('[data-pr="view"][data-v="q"]');return n===0})();
    for(let i=0;i<12;i++){await p.click('.go4 button');await p.click('#gnext')}
    const known=await p.evaluate(()=>Object.keys(JSON.parse(localStorage.getItem('wordgap-pl-en')).glog));
    await p.click('[data-pr="view"][data-v="t"]');await p.click('[data-pr="tnew"]');let n=0,leak=0;
    while(await p.$('.go4')){n++;await p.click('.go4 button');if(await p.$('.go4 .ok, .prac .gr, .prac .gm'))leak++;await p.click('#gnext')}
    const rows=await p.$$eval('.tres',a=>a.length),after=await p.evaluate(()=>Object.keys(JSON.parse(localStorage.getItem('wordgap-pl-en')).glog));
    ok=empty&&n===Math.min(10,known.length)&&rows===n&&!leak&&after.length===known.length&&!errs.length;why=JSON.stringify({empty,n,known:known.length,after:after.length,rows,leak,errs})}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','polish grammar review test',ok?'':why);if(!ok)fail++}
  for(const l of ['ko','pl','it','es','el']){const p=await (await b.newContext({viewport:{width:360,height:640},serviceWorkers:'block'})).newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/gc\.zgo\.at|fonts\./,r=>r.abort());
  let ok=false,why='';
  try{await p.goto('file://'+path.join(root,'numbers/index.html')+'?l='+l+'&ui=en');const bad=[];
    for(const c of ['card','ord','time','date','money']){await p.goto('file://'+path.join(root,'numbers/index.html')+'?l='+l+'&ui=en&c='+c);
      const n=await p.$$eval('#lv option',a=>a.length);
      for(let lv=0;lv<n;lv++){await p.selectOption('#lv',String(lv));if(await p.$('#go'))await p.click('#go');
        const o=await p.$$eval('#opts button',a=>a.map(x=>x.textContent));await p.click('#opts button >> nth=0');
        const good=await p.$$eval('#opts .good',a=>a.length),fb=await p.textContent('#fb'),y=await p.$eval('#next',x=>x.getBoundingClientRect().bottom);
        if(o.length!==4||new Set(o).size!==4||good!==1||/undefined|NaN/.test(o.join()+fb)||y>640)bad.push([c,lv,o,good,y])}}
    const before=await p.evaluate(()=>localStorage.getItem('oml-num'));await p.reload();const after=await p.evaluate(()=>localStorage.getItem('oml-num'));
    ok=!bad.length&&!!before&&before===after&&!errs.length;why=JSON.stringify({bad:bad.slice(0,2),kept:before===after,errs})}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','numbers '+l,ok?'':why);if(!ok)fail++}
  for(const [dir,key] of [['spanish-for-korean','oml-es-ko'],['greek-for-korean','oml-el-ko'],['german-for-korean','oml-de-ko']])for(const m of ['p','s']){const p=await (await b.newContext({viewport:{width:360,height:640},serviceWorkers:'block'})).newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/gc\.zgo\.at|fonts\./,r=>r.abort());
  let ok=false,why='';
  try{await p.goto('file://'+path.join(root,dir,'index.html'));await p.click('[data-m="'+m+'"]');await p.click('#b');
    const get=()=>p.evaluate(k=>JSON.parse(localStorage.getItem(k)),key);let S=await get();const word=S.cur.w.k,first=S.cur.holes.length;let n=0;
    while(!S.cur.fin&&n<200){const c=[...S.cur.w.k][S.cur.holes[S.cur.round]];const at=S.cur.pass+':'+S.cur.round;await p.click('#opts button[data-c="'+c+'"]');n++;
      await p.waitForFunction(([k,at])=>{const x=JSON.parse(localStorage.getItem(k)).cur;return x.fin||x.pass+':'+x.round!==at},[key,at]);S=await get()}
    ok=S.rep===3&&n===first*3&&S.cur.pass===2&&!!S.log[word]&&!errs.length;why=JSON.stringify({rep:S.rep,n,first,pass:S.cur.pass,errs})}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL',dir+' '+m+' asked 3 times',ok?'':why);if(!ok)fail++}
  {const p=await (await b.newContext({viewport:{width:360,height:640},serviceWorkers:'block'})).newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/gc\.zgo\.at|fonts\./,r=>r.abort());
  let ok=false,why='';
  try{const bad=[];for(const l of ['es','pl','it','el','de','ko']){
      for(const t of ['abc','num','word','talk']){await p.goto('file://'+path.join(root,'start/index.html')+'?l='+l+'&ui=ko&t='+t);const txt=await p.textContent('#view');
        if(/undefined|NaN/.test(txt)||await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))bad.push([l,t]);
        if(t==='word'){const n=await p.$$eval('.li.w',a=>a.length),ex=await p.$$eval('.ex',a=>a.length);if(n!==47||(['es','pl'].includes(l)&&ex!==94))bad.push([l,t,n,ex])}}
      await p.goto('file://'+path.join(root,'start/index.html')+'?l='+l+'&ui=ko&t=quiz');
      const kinds=await p.$$eval('#kinds button',a=>a.length);
      for(let k=0;k<kinds;k++){await p.click('#kinds button >> nth='+k);for(let i=0;i<6;i++){const o=await p.$$eval('#opts button',a=>a.map(x=>x.textContent));await p.click('#opts button >> nth=0');
        const good=await p.$$eval('#opts .good',a=>a.length),y=await p.$eval('#next',x=>x.getBoundingClientRect().bottom);if(o.length!==4||new Set(o).size!==4||good!==1||y>640)bad.push([l,k,o,good,y]);await p.click('#next')}}}
    // served like the real site: folder addresses such as start/ do not open over file://
    await p.route('http://app.test/**',r=>{let f=decodeURIComponent(new URL(r.request().url()).pathname);if(f.endsWith('/'))f+='index.html';const file=path.join(root,f);return require('fs').existsSync(file)?r.fulfill({path:file}):r.fulfill({status:404,body:''})});
    await p.goto('http://app.test/spanish-for-korean/');await p.waitForSelector('#lvls option[value="A0"]',{state:'attached'});const [r1,r2]=await p.evaluate(()=>['num-b','a0-b'].map(i=>{const r=document.getElementById(i).getBoundingClientRect();return [r.left,r.right]}));if(r2[0]<r1[1])bad.push(['buttons overlap',r1,r2]);const own=errs.length;
    await p.selectOption('#lvls','A0');await p.waitForURL(/start\//);const went=p.url().includes('l=es');
    // the A0 page has the same level list: picking a level continues in the course at that level
    const offered=await p.$$eval('#lvls option',a=>a.map(o=>o.value));await p.selectOption('#lvls','B1');await p.waitForURL(/spanish-for-korean/);await p.waitForSelector('#lvls option[value="A0"]',{state:'attached'});const lv=await p.$eval('#lvls',x=>[x.value,[...x.options].map(o=>o.value)]);if(lv[0]!=='B1'||String(lv[1])!==String(offered)||p.url().includes('lv='))bad.push(['level not carried',lv,offered,p.url()]);
    for(const [l,ui,dir] of [['es','ko','spanish-for-korean'],['pl','ko','polish'],['el','ko','greek-for-korean'],['de','ko','german-for-korean'],['it','ko','italian-for-korean'],['ko','en','korean-for-english']]){const o=[];for(const u of ['http://app.test/start/?l='+l+'&ui='+ui,'http://app.test/'+dir+'/']){await p.goto(u);await p.waitForSelector('#lvls option[value="A0"]',{state:'attached'});o.push(await p.$$eval('#lvls option',a=>a.map(x=>x.value).join()))}if(o[0]!==o[1])bad.push(['level list differs',dir,o])}
    await p.goto('http://app.test/spanish-for-korean/');await p.waitForSelector('#lvls option[value="A0"]',{state:'attached'});await p.selectOption('#lvls','A0');await p.waitForURL(/start\//);
    await p.goBack();await p.waitForURL(/spanish-for-korean/);await p.waitForSelector('#lvls');const lv2=await p.$eval('#lvls',x=>x.value);if(lv2==='A0')bad.push(['level stuck on A0']);
    await p.click('#num-b');await p.waitForURL(/numbers/);await p.click('#back');await p.waitForURL(/spanish-for-korean/);errs.length=own;
    ok=!bad.length&&went&&!errs.length;why=JSON.stringify({bad:bad.slice(0,3),went,errs})}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','A0 first steps',ok?'':why);if(!ok)fail++}
  // features fed by optional data files: serve a built page with some data put in, so they are testable before the files exist
  const withData=async(dir,change,quiz,talk)=>{const fs=require('fs'),html=fs.readFileSync(path.join(root,dir,'index.html'),'utf8').replace(/^const D=(.*);$/m,(_,j)=>{const D=JSON.parse(j);change(D);return 'const D='+JSON.stringify(D)+';'}).replace(/^const G=(.*);$/m,(m,j)=>quiz?'const G='+JSON.stringify(quiz)+';':m).replace(/^const TALK=(.*);$/m,(m,j)=>talk?'const TALK='+JSON.stringify(talk)+';':m);
    const p=await (await b.newContext({viewport:{width:360,height:640},serviceWorkers:'block'})).newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));
    await p.route('**/*',r=>{const u=new URL(r.request().url());if(u.host!=='oml.test')return r.abort();
      if(u.pathname==='/'+dir+'/')return r.fulfill({contentType:'text/html; charset=utf-8',body:html});
      const f=path.join(root,u.pathname);fs.existsSync(f)?r.fulfill({path:f}):r.fulfill({status:404,body:''})});
    await p.goto('http://oml.test/'+dir+'/');return {p,errs}};
  const solve=async(p,key)=>{let S=await p.evaluate(k=>JSON.parse(localStorage.getItem(k)),key),n=0;
    while(!S.cur.fin&&n++<200){const c=[...S.cur.w.k][S.cur.holes[S.cur.round]],at=(S.cur.pass||0)+':'+S.cur.round;await p.click('#opts button[data-c="'+c+'"]');
      await p.waitForFunction(([k,at])=>{const x=JSON.parse(localStorage.getItem(k)).cur;return x.fin||(x.pass||0)+':'+x.round!==at},[key,at]);S=await p.evaluate(k=>JSON.parse(localStorage.getItem(k)),key)}
    return S};
  for(const [m,has] of [['p',true],['p',false],['s',true]]){let ok=false,why='';
  try{const {p,errs}=await withData('spanish-for-korean',D=>{for(const sec of ['p','s'])for(const w of Object.values(D[sec]).flat()){delete w.e;delete w.y;if(has){if(sec==='p')w.e=['Ejemplo <uno>.','예시'];w.y='설명 & 메모'}}});
    await p.click('[data-m="'+m+'"]');await p.click('#b');await solve(p,'oml-es-ko');
    const r=await p.evaluate(()=>({ex:document.querySelector('.ex b')?.textContent||'',y:document.querySelector('.why p')?.textContent||'',wide:document.documentElement.scrollWidth}));
    ok=(has?r.y==='설명 & 메모'&&r.ex===(m==='p'?'Ejemplo <uno>.':''):!r.ex&&!r.y)&&r.wide<=360&&!errs.length;why=JSON.stringify({r,errs})}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','lingua '+m+' example and grammar note '+(has?'shown':'hidden without data'),ok?'':why);if(!ok)fail++}
  // lingua study log: an old entry is listed and kept, an item can be searched and solved again, the record moves to an empty device
  {let ok=false,why='';
  try{const open=async()=>{const p=await (await b.newContext({viewport:{width:360,height:640},serviceWorkers:'block'})).newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/gc\.zgo\.at|fonts\./,r=>r.abort());
      await p.goto('file://'+path.join(root,'spanish-for-korean/index.html'));return {p,errs}};
    const read=p=>p.evaluate(()=>JSON.parse(localStorage.getItem('oml-es-ko')));
    const a=await open();await a.p.evaluate(()=>localStorage.setItem('oml-es-ko',JSON.stringify({mode:'w',lv:'A1',rep:1,log:{'un vaso de agua':{last:1000,box:2,due:2000}}})));await a.p.reload();
    await a.p.click('#logh');await a.p.fill('#q','물 한');const found=await a.p.$$eval('#rows button',x=>x.length);
    await a.p.click('#rows button');await solve(a.p,'oml-es-ko');await a.p.click('#again');const again=(await read(a.p)).cur;
    const e=(await read(a.p)).log['un vaso de agua'];
    await a.p.click('#mvh');await a.p.click('#mvc');const code=await a.p.inputValue('#mvt');
    const n=await open();await n.p.click('#mvh');await n.p.fill('#mvt',code);await n.p.click('#mvi');await n.p.reload();const got=(await read(n.p)).log;
    await n.p.click('#mvh');await n.p.fill('#mvt',code.replace('es-ko','el-ko'));await n.p.click('#mvi');const refused=(await n.p.textContent('#mvm')).includes('아니거나');
    const wide=await n.p.evaluate(()=>document.documentElement.scrollWidth);
    ok=found===1&&again.mode==='p'&&!again.fin&&e.n===4&&e.ok===4&&['last','box','due','n','ok'].every(f=>got['un vaso de agua'][f]===e[f])&&refused&&wide<=360&&!a.errs.length&&!n.errs.length;why=JSON.stringify({found,again:again.mode,e,got,refused,wide,errs:[a.errs,n.errs]})}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','lingua study log, redo, record moves',ok?'':why);if(!ok)fail++}
  // grammar practice and review test; without questions the tab shows only the explanation
  for(const n of [6,0]){let ok=false,why='';
  try{const quiz={};if(n)quiz.A1=Array.from({length:n},(_,i)=>['ser','Yo ___ '+i+' <x>.','soy','eres','es','son','뜻 '+i,'설명 '+i]);
    const {p,errs}=await withData('spanish-for-english',()=>{},n?quiz:{});await p.click('[data-m="g"]');
    const tabs=await p.$$eval('[data-g="view"]',a=>a.length),shown=await p.isVisible('#gx');
    if(n){
      for(let i=0;i<3;i++){await p.click('.go4 [data-v="soy"]');await p.click('#gnext')}
      await p.click('[data-g="view"][data-v="t"]');await p.click('[data-g="tnew"]');let asked=0;
      while(await p.$('.go4')){asked++;await p.click('.go4 [data-v="eres"]');await p.click('#gnext')}
      const rows=await p.$$eval('.tres',a=>a.length),log=await p.evaluate(()=>JSON.parse(localStorage.getItem('oml-es-en')).glog);
      await p.click('#mvh');await p.click('#mvc');const code=await p.inputValue('#mvt');
      await p.evaluate(()=>localStorage.clear());await p.reload();await p.click('#mvh');await p.fill('#mvt',code);await p.click('#mvi');
      const back=await p.evaluate(()=>JSON.parse(localStorage.getItem('oml-es-en')).glog);
      const wide=await p.evaluate(()=>document.documentElement.scrollWidth),keys=Object.keys(log);
      ok=tabs===3&&!shown&&keys.length===3&&asked===3&&rows===3&&keys.every(k=>back[k]?.n===log[k].n&&back[k].due===log[k].due)&&wide<=360&&!errs.length;why=JSON.stringify({tabs,shown,asked,rows,keys:keys.length,wide,errs})}
    else{ok=tabs===0&&shown&&!errs.length;why=JSON.stringify({tabs,shown,errs})}}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','lingua grammar '+(n?'practice and review test':'hidden without questions'),ok?'':why);if(!ok)fail++}
  // lingua: blanks per word, and the level moving up after clean answers
  {let ok=false,why='';
  try{const {p,errs}=await withData('spanish-for-korean',()=>{});const get=()=>p.evaluate(()=>JSON.parse(localStorage.getItem('oml-es-ko')));
    await p.click('#bl');await p.click('#b');let S=await get();const gs=S.cur.gs,blanks=await p.$$eval('#stage .it b.blank, #stage .it b.later',a=>a.length),len=[...S.cur.w.k].filter(c=>/\p{Ll}/u.test(c)).length;
    await solve(p,'oml-es-ko');let turns=1,probed=false,first=(await get()).lv;
    while(turns<8){await p.click('#b');S=await get();probed=probed||S.cur.probe;await solve(p,'oml-es-ko');turns++}
    S=await get();const wide=await p.evaluate(()=>document.documentElement.scrollWidth);
    ok=gs===Math.max(1,Math.min(2,len-2))&&blanks===gs&&first==='A1'&&probed&&S.lv==='A2'&&wide<=360&&!errs.length;why=JSON.stringify({gs,blanks,len,first,probed,lv:S.lv,wide,errs})}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','lingua blanks setting and auto level',ok?'':why);if(!ok)fail++}
  // conversation tab: only with data
  for(const has of [true,false]){let ok=false,why='';
  try{const talk=has?['one','two'].map(id=>({id,t:'묶음 '+id,l:[['Y','¿Hola <'+id+'>?','올라','안녕하세요?','메모'],['M','Sí.','시','네.','메모']]})):[];
    const {p,errs}=await withData('greek-for-korean',()=>{},null,talk);
    const tab=await p.$$eval('[data-m="c"]',a=>a.length);
    if(has){await p.click('[data-m="c"]');await p.click('[data-set="two"]');const hidden=!(await p.isVisible('#talk .tl'));await p.click('#talk summary');
      const line=await p.textContent('#talk .tl');await p.click('#talk [data-r="0.65"]');const game=await p.isVisible('#stage'),wide=await p.evaluate(()=>document.documentElement.scrollWidth);
      ok=tab===1&&hidden&&line==='¿Hola <two>?'&&!game&&wide<=360&&!errs.length;why=JSON.stringify({tab,hidden,line,game,wide,errs})}
    else{ok=tab===0&&!errs.length;why=JSON.stringify({tab,errs})}}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','lingua conversation '+(has?'tab':'hidden without data'),ok?'':why);if(!ok)fail++}
  // Italian pages moved to the shared engine: a record saved by the old page is kept, listed and built on
  for(const ui of ['korean','english','polish']){if(!require('fs').readFileSync(path.join(root,'italian-for-'+ui,'index.html'),'utf8').includes('const D='))continue;
  let ok=false,why='';
  try{const p=await (await b.newContext({viewport:{width:360,height:640},serviceWorkers:'block'})).newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/gc\.zgo\.at|fonts\./,r=>r.abort());
    const key='omli-'+{korean:'ko',english:'en',polish:'pl'}[ui],old={lv:'3',rep:1,adv:0,mv:1,streak:4,day:{d:'2020-1-1',n:3},last:'cane',log:{cane:{m:2,done:true,box:1,due:1000,last:2000},gatto:{m:0,done:true,last:1000}},cur:{w:{k:'cane'},rounds:[0],round:0}};
    await p.goto('file://'+path.join(root,'italian-for-'+ui,'index.html'));await p.evaluate(([k,o])=>localStorage.setItem(k,JSON.stringify(o)),[key,old]);await p.reload();
    const get=()=>p.evaluate(k=>JSON.parse(localStorage.getItem(k)),key);
    await p.click('#logh');await p.waitForSelector('#rows button'); // the list is drawn on the toggle event, a moment after the click
    const listed=await p.$$eval('#rows button',a=>a.length);
    await p.click('#rows button[data-k="cane"]');await solve(p,key);const S=await get(),c=S.log.cane,g=S.log.gatto;
    const tabs=await p.$$eval('#modes button',a=>a.length),wide=await p.evaluate(()=>document.documentElement.scrollWidth);
    ok=listed===2&&c.done===true&&c.m===1&&c.box===2&&c.n>0&&g.m===0&&g.done===true&&g.last===1000&&S.day.n===1&&S.streak===1&&tabs>=3&&wide<=360&&!errs.length;why=JSON.stringify({listed,c,g,day:S.day,streak:S.streak,tabs,wide,errs})}
  catch(e){why=e.message}
  console.log(ok?'PASS':'FAIL','italian-for-'+ui+' keeps the old record',ok?'':why);if(!ok)fail++}
  // tab labels stay inside their tabs on narrow phones
  for(const w of [360,320]){const bad=[];const dirs=require('fs').readdirSync(root).filter(d=>/-for-/.test(d)&&require('fs').existsSync(path.join(root,d,'index.html')));
    const p=await (await b.newContext({viewport:{width:w,height:640},serviceWorkers:'block'})).newPage();await p.route(/gc\.zgo\.at|fonts\./,r=>r.abort());
    for(const d of dirs){await p.goto('file://'+path.join(root,d,'index.html'));bad.push(...await p.$$eval('.tabs button',(a,d)=>a.filter(x=>x.offsetParent&&(x.scrollWidth>x.clientWidth+1||x.getBoundingClientRect().right>innerWidth)).map(x=>d+':'+x.textContent),d))}
    console.log(bad.length?'FAIL':'PASS','tab labels fit at '+w+'px',bad.join(' '));if(bad.length)fail++}
  await b.close();process.exit(fail?1:0)})();
