// Smoke test: every page loads without errors, a word can be played through, and the VOC widget opens.
const {chromium}=require('playwright');const path=require('path');
const root=path.resolve(__dirname,'..');
const pages=[['index.html','pl-ko-en'],...['english','russian','polish','french'].map(l=>[`korean-for-${l}/index.html`,l])];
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
await b.close();process.exit(fail?1:0)})();
