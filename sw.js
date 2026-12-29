// Offline support: pages are fetched from the network when possible, otherwise from this device's copy.
const V='oml-v33';
const FILES=['./','srs.js','voc.js','favicon.svg','favicon-32.png','apple-touch-icon.png','icon-192.png','icon-512.png','icon-maskable-512.png','privacy/','map/','numbers/','numbers/read.js','numbers/app.js','start/','start/data.js','start/ex-es.js','start/ex-pl.js','start/ex-el.js','start/ex-it.js','start/ex-de.js','start/ex-ko.js','manifest.webmanifest','polish/','mock-test/','polish/manifest.webmanifest','hanja/',
  ...['english','russian','polish','french'].map(x=>`korean-for-${x}/`),...['korean','polish','english'].map(x=>`italian-for-${x}/`),'spanish-for-korean/','spanish-for-english/','greek-for-korean/','german-for-korean/'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(FILES.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const req=e.request,url=new URL(req.url);
  if(req.method!=='GET'||url.origin!==location.origin)return;
  e.respondWith((async()=>{
    const cache=await caches.open(V);
    const saved=()=>cache.match(url.pathname.replace(/index\.html$/,''),{ignoreSearch:true});
    // ask the server every time, so a new version shows at once instead of after the browser's own 10-minute copy
    const net=fetch(req,{cache:'no-cache'}).then(r=>{if(r.ok)cache.put(url.pathname.replace(/index\.html$/,''),r.clone());return r});
    try{
      // on a very slow connection fall back to the saved copy after 4 seconds
      return await Promise.race([net,new Promise((_,no)=>setTimeout(no,4000))]);
    }catch(x){return (await saved())||net}
  })());
});
