// Study records: resume, missed items, copy to another device, delete, two tabs, and play in an older version -> open today's.
// usage: node test-records.js   (needs playwright and git)
const {chromium}=require('playwright');const fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const OLD=fs.mkdtempSync(path.join(os.tmpdir(),'lw-'));for(const f of ['name.js','data.js','app.js','index.html'])fs.writeFileSync(path.join(OLD,f),execFileSync('git',['show','0302826:./'+f],{cwd:__dirname,maxBuffer:1e8}));
(async()=>{const b=await chromium.launch();const e=[];const out=[];const ok=(n,v)=>out.push((v?'ok   ':'FAIL ')+n);
let dir=__dirname;const mk=async()=>{const c=await b.newContext({viewport:{width:360,height:640},locale:'ko-KR'});await c.route('http://x.test/**',r=>{const f=new URL(r.request().url()).pathname.slice(1)||'index.html';r.fulfill({body:fs.readFileSync(dir+'/'+f),contentType:f.endsWith('.js')?'text/javascript':'text/html'})});return c};
const page=async c=>{const p=await c.newPage();p.on('pageerror',x=>e.push(x.message));await p.goto('http://x.test/');return p};
const right=async(p,good)=>{await p.evaluate(g=>{const c=cur.steps[cur.round].c;[...document.querySelectorAll('#opts button')].find(x=>(x.dataset.c===c)===g).click()},good);await p.waitForFunction(()=>cur.picked==null)};
const c=await mk(),p=await page(c);
for(const ui of ['ko','en']){for(const m of ['w','s','y']){await p.goto('http://x.test/#'+ui);await p.click(`[data-m=${m}]`);if(!(await p.isVisible('#opts')))await p.click('#b');await right(p,false);
 const a=await p.evaluate(()=>JSON.stringify([cur.item.k,cur.round,cur.miss.length,cur.steps.map(s=>s.hole+s.c)]));await p.reload();
 ok(`resume ${ui} ${m}`,a===await p.evaluate(()=>cur&&JSON.stringify([cur.item.k,cur.round,cur.miss.length,cur.steps.map(s=>s.hole+s.c)])))}}
await p.goto('http://x.test/#ko');await p.click('[data-m=w]');if(!(await p.isVisible('#opts')))await p.click('#b');
await right(p,false);while(await p.isVisible('#opts'))await right(p,true);
ok('missed level appears',(await p.textContent('#lvls')).includes('틀린 것 1'));
await p.selectOption('#lvls','4');await p.click('#b');while(await p.isVisible('#opts'))await right(p,true);
ok('missed cleared after a clean round',await p.evaluate(()=>!Object.values(S.log).some(x=>x.m)));await p.click('#b');ok('goes on after the last missed one',await p.evaluate(()=>S.lv===1&&!!cur));
// move to another device
await p.click('#home');await p.click('#know summary');await p.click('[data-r=copy]');await p.waitForTimeout(200);const t=await p.inputValue('#rect');
const d=await mk(),q=await page(d);await q.evaluate(()=>{S.log['w:light']={box:4,due:9e15};S.log['w:friend']={box:1,due:5};save();render()});await q.click('#know summary');
await q.fill('#rect','LW1:{"log":{"w:light":{"box":0,"due":1},"<img>":{"box":0,"due":1},"w:x":7}}');await q.click('[data-r=add]');ok('older copy does not overwrite',await q.evaluate(()=>S.log['w:light'].box===4&&!S.log['<img>']&&!S.log['w:x']));
await q.fill('#rect','hello');await q.click('[data-r=add]');ok('bad text refused',(await q.textContent('#recm')).includes('형식이 아니'));
await q.fill('#rect',t);await q.click('[data-r=add]');const want=JSON.parse(t.slice(4)).log;ok('import adds all',await q.evaluate(w=>Object.keys(w).every(k=>S.log[k])&&!!S.log['w:friend'],want));
await q.reload();ok('import survives reload',await q.evaluate(()=>Object.keys(S.log).length>=3));
// two tabs
const q2=await page(d);await q2.evaluate(()=>{S.log['w:bread']={box:0,due:7};save()});await q.waitForTimeout(200);await q.evaluate(()=>save());ok('two tabs keep both',await q.evaluate(()=>!!JSON.parse(localStorage.getItem(KEY)).log['w:bread']));
// delete
await q.click('#know summary');await q.click('[data-r=del]');ok('one tap does not delete',await q.evaluate(()=>Object.keys(S.log).length>0));await q.click('[data-r=del]');await q.reload();ok('deleted',await q.evaluate(()=>Object.keys(S.log).length===0));
// old version -> new version, really played there
const h=await mk();dir=OLD;const o=await page(h);await o.click('#start');await o.click('#b');while(await o.isVisible('#opts')){await o.click('#opts button:not([disabled]) >> nth=0');await o.waitForFunction(()=>cur.picked==null)}
const old=await o.evaluate(()=>JSON.stringify(S.log));dir=__dirname;await o.reload();ok('played in the old version, kept in the new',old.length>5&&old===await o.evaluate(()=>JSON.stringify(S.log)));
await o.evaluate(()=>localStorage.setItem(KEY,'{"log":null,"cur":{"ui":"ko","mode":"w","k":"gone","st":[],"round":0},"mode":"w"}'));await o.reload();ok('broken record does not crash',await o.evaluate(()=>!cur&&!!document.querySelector('#b')));
console.log(out.join('\n'),e);await b.close();fs.rmSync(OLD,{recursive:true});process.exit(e.length||out.some(x=>x.startsWith('FAIL'))?1:0)})();
