// Plays a word, a phrase, a sentence and a prayer at 360x640; fails on page errors or sideways scrolling.
// usage: node test.js   (needs playwright)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();let fail=0;
await Promise.all(['ko','en','pl'].map(async ui=>{
  const p=await (await b.newContext({viewport:{width:360,height:640}})).newPage();const errs=[];
  p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.goto('file://'+path.join(__dirname,'index.html'));
  await p.click(`#native [data-n=${ui}]`);await p.click('#start');
  for(const m of ['w','p','s','y'])try{
    await p.click(`#modes [data-m=${m}]`);await p.click('#b');
    const fits=await p.evaluate(()=>document.querySelector('#opts').getBoundingClientRect().bottom<=innerHeight&&document.documentElement.scrollWidth<=360);
    for(let i=0;i<30&&!(await p.$('#sp'));i++){await p.click('#opts button:not([disabled]) >> nth=0');await p.waitForFunction(()=>cur.picked==null)}
    const fin=!!(await p.$('#sp'));const ok=fin&&fits&&!errs.length;if(!ok)fail++;
    console.log(ok?'PASS':'FAIL',ui,m,JSON.stringify({fin,fits,errs}));
  }catch(e){fail++;console.log('FAIL',ui,m,e.message)}
}));
await b.close();process.exit(fail?1:0)})();
