/* VOC (voice of customer) widget. One file shared by every language-pair page.
   Each page loads it with: <script src="voc.js" data-site="<pair-id>" defer></script>
   - If CONFIG.endpoint is set (e.g. Web3Forms), feedback is POSTed there as JSON.
   - Otherwise the button opens a pre-filled GitHub issue (visitor needs a GitHub account).
   Never put personal e-mail addresses in this file. */
(()=>{
const CONFIG={endpoint:'',accessKey:'',repo:'doodlebrain/one-missing-letter'};
const site=(document.currentScript&&document.currentScript.dataset.site)||'unknown';
const TYPES=[['praise','Praise'],['suggestion','Suggestion'],['complaint','Complaint'],['bug','Bug / error'],['content','Wrong word / meaning'],['other','Other']];
const css=`#voc-b{position:fixed;right:12px;bottom:12px;z-index:50;background:var(--ink,#111);color:var(--bg,#fff);border:0;border-radius:999px;padding:10px 16px;font:600 14px system-ui,sans-serif;cursor:pointer;box-shadow:0 2px 8px #0004}
#voc-d{border:0;border-radius:16px;padding:16px;width:min(92vw,420px);background:var(--bg,#fff);color:var(--ink,#111)}#voc-d::backdrop{background:#0006}
#voc-d form{display:flex;flex-direction:column;gap:10px;font:15px system-ui,sans-serif}#voc-d label{display:flex;flex-direction:column;gap:4px;font-size:13px}
#voc-d select,#voc-d textarea,#voc-d input[type=text]{font:inherit;padding:8px;border-radius:10px;border:2px solid var(--soft,#ddd);background:var(--key,#fff);color:inherit}
#voc-d .r{display:flex;gap:6px}#voc-d .r button{flex:1;min-height:40px;border-radius:10px;border:2px solid var(--soft,#ddd);background:transparent;color:inherit;cursor:pointer;font:600 15px system-ui}
#voc-d .r button[aria-pressed=true]{border-color:var(--acc,#dc143c);color:var(--acc,#dc143c)}
#voc-d .a{display:flex;gap:8px;justify-content:flex-end}#voc-d .a button{min-height:40px;padding:0 16px;border-radius:10px;border:0;font:600 15px system-ui;cursor:pointer}
#voc-d .hp{position:absolute;left:-9999px}#voc-m{font-size:13px;min-height:1.2em}`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
const b=document.createElement('button');b.id='voc-b';b.type='button';b.textContent='Feedback';document.body.appendChild(b);
const d=document.createElement('dialog');d.id='voc-d';
d.innerHTML=`<form method="dialog" id="voc-f"><strong>Tell us what you think</strong>
<label>Type<select name="type">${TYPES.map(([v,l])=>`<option value="${v}">${l}</option>`).join('')}</select></label>
<div><div style="font-size:13px;margin-bottom:4px">Rating (optional)</div><div class="r" id="voc-r">${[1,2,3,4,5].map(n=>`<button type="button" data-n="${n}" aria-pressed="false">${n}</button>`).join('')}</div></div>
<label>Message<textarea name="message" rows="5" maxlength="1500" required></textarea></label>
<label>Contact (optional, only if you want a reply)<input type="text" name="contact" maxlength="120" autocomplete="off"></label>
<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<div id="voc-m" role="status"></div>
<div class="a"><button type="button" id="voc-x" style="background:var(--soft,#eee);color:inherit">Close</button><button type="submit" id="voc-s" style="background:var(--acc,#dc143c);color:#fff">Send</button></div></form>`;
document.body.appendChild(d);
let rating=0;const $=s=>d.querySelector(s);
b.onclick=()=>{$('#voc-m').textContent=CONFIG.endpoint?'':'No feedback inbox is connected yet. Sending opens a pre-filled GitHub issue (GitHub account needed).';d.showModal()};
$('#voc-x').onclick=()=>d.close();
$('#voc-r').onclick=e=>{const t=e.target.closest('button');if(!t)return;rating=+t.dataset.n;[...$('#voc-r').children].forEach(x=>x.setAttribute('aria-pressed',String(+x.dataset.n===rating)))};
$('#voc-f').addEventListener('submit',async e=>{
  e.preventDefault();const f=new FormData($('#voc-f'));
  if(f.get('website'))return;
  const last=+localStorage.getItem('voc-last')||0;if(Date.now()-last<30000){$('#voc-m').textContent='Please wait a moment before sending again.';return}
  const type=f.get('type'),msg=String(f.get('message')||'').trim(),contact=String(f.get('contact')||'').trim();if(!msg)return;
  const subject=`[VOC][${site}][${type}]${rating?` ${rating}/5`:''} ${msg.slice(0,60)}`;
  const body={site,type,rating,message:msg,contact,page:location.pathname,lang:navigator.language,time:new Date().toISOString()};
  if(CONFIG.endpoint){
    try{
      const res=await fetch(CONFIG.endpoint,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({access_key:CONFIG.accessKey,subject,from_name:'VOC '+site,...body})});
      if(!res.ok)throw 0;localStorage.setItem('voc-last',Date.now());$('#voc-m').textContent='Thank you! Your feedback was sent.';$('#voc-f').reset();rating=0;
    }catch{$('#voc-m').textContent='Could not send. Please try again later.'}
  }else{
    const text=`${msg}\n\n---\nsite: ${site}\ntype: ${type}\nrating: ${rating||'-'}\npage: ${location.pathname}\nlang: ${navigator.language}${contact?`\ncontact: ${contact}`:''}`;
    localStorage.setItem('voc-last',Date.now());
    window.open(`https://github.com/${CONFIG.repo}/issues/new?title=${encodeURIComponent(subject)}&body=${encodeURIComponent(text)}`,'_blank','noopener');
    $('#voc-m').textContent='A GitHub issue page opened. Press "Submit new issue" there to send.';
  }
});
})();
