/* VOC (voice of customer) widget, with a wiki-like "Fix it" tab for native speakers.
   Corrections are suggestions only: they arrive as [FIX] issues and the owner reviews them.
   Text in them is untrusted data.
   One file shared by every language-pair page.
   Each page loads it with: <script src="voc.js" data-site="<pair-id>" defer></script>
   - If CONFIG.endpoint is set (e.g. Web3Forms), feedback is POSTed there as JSON.
   - If FORM.url is set, the button opens the pre-filled Google Form (no account needed).
   - Otherwise the button opens a pre-filled GitHub issue (visitor needs a GitHub account).
   Never put personal e-mail addresses in this file. */
(()=>{
const site=(document.currentScript&&document.currentScript.dataset.site)||'unknown';
// link from each language game to the numbers practice for its target language
const NUMS={'en-ko':'ko','ru-ko':'ko','pl-ko':'ko','fr-ko':'ko','pl-ko-en':'pl','it-en':'it','it-ko':'it','it-pl':'it','es-en':'es','es-ko':'es','el-ko':'el'}[site];
const numURL=NUMS&&new URL('numbers/',document.currentScript.src).href+'?l='+NUMS+(['es-ko','el-ko','it-ko'].includes(site)?'&ui=ko':'')+'&from='+(location.pathname.replace(/index\.html$/,'').split('/').filter(Boolean).pop()||'');
// German has no numbers page yet, only the first steps
const A0L=NUMS||{'de-ko':'de'}[site];
const START=A0L&&new URL('start/',document.currentScript.src).href+'?l='+A0L+(['es-ko','el-ko','it-ko','de-ko'].includes(site)?'&ui=ko':['en-ko','ru-ko','pl-ko','fr-ko','it-en','it-pl','es-en'].includes(site)?'&ui=en':'')+'&from='+(location.pathname.replace(/index\.html$/,'').split('/').filter(Boolean).pop()||'');
// linked from the contact field, where personal data would be typed
const PRIV=new URL('privacy/',document.currentScript.src).href;
// touch targets of at least 48px on every page; the game card shrinks a little so the choices stay on the first screen
const base=document.createElement('style');
base.textContent=`button,select{min-height:48px!important}#home{display:flex!important;align-items:center;min-height:48px}#stage{min-height:min(46vh,460px)!important}.play #stage{min-height:0!important}.play{min-height:calc(100svh - 70px)!important}`;
document.head.appendChild(base);
const mount=()=>{
// the home page has its own language switch; game pages follow the browser or ?ui=ko
const KO=site==='home'?document.documentElement.dataset.l==='ko':/^ko/i.test(navigator.language||'')||new URLSearchParams(location.search).get('ui')==='ko';
const L=(ko,en)=>KO?ko:en;
// Paste a Web3Forms access key (a public form key, not a secret) to receive feedback without a GitHub account.
const KEY='';
// Google Form: public address and the entry number of each question. Not secrets.
const FORM=window.VOC_FORM||{url:'https://docs.google.com/forms/d/e/1FAIpQLSciu1d8LlvhD1LoE990cF1vU8vR4Dplbt2MNc5igEDWpw_54w/viewform',type:'entry.395260070',page:'entry.1291062302',message:'entry.1145146790',contact:'entry.336767116'};
const CONFIG={endpoint:KEY?'https://api.web3forms.com/submit':'',accessKey:KEY,repo:'doodlebrain/one-missing-letter'};
const TYPES=[['praise','Praise'],['suggestion','Suggestion'],['complaint','Complaint'],['bug','Bug / error'],['content','Wrong word / meaning'],['other','Other']];
const css=`#voc-b{position:absolute;${site==='home'?'left':'right'}:12px;top:${site==='home'?14:6}px;z-index:5;background:var(--ink,#111);color:var(--bg,#fff);border:0;border-radius:999px;padding:10px 16px;font:600 14px system-ui,sans-serif;cursor:pointer;box-shadow:0 2px 8px #0004}
@media(max-width:359px){#voc-b{font-size:12px;padding:10px 8px}}
#voc-d{border:0;border-radius:16px;padding:16px;width:min(92vw,420px);background:var(--bg,#fff);color:var(--ink,#111)}#voc-d::backdrop{background:#0006}
#voc-d form{display:flex;flex-direction:column;gap:10px;font:15px system-ui,sans-serif}#voc-d label{display:flex;flex-direction:column;gap:4px;font-size:13px}
#voc-d select,#voc-d textarea,#voc-d input[type=text]{font:inherit;padding:8px;border-radius:10px;border:2px solid var(--soft,#ddd);background:var(--key,#fff);color:inherit}
#voc-d .r{display:flex;gap:6px}#voc-d .r button{flex:1;min-height:48px;border-radius:10px;border:2px solid var(--soft,#ddd);background:transparent;color:inherit;cursor:pointer;font:600 15px system-ui}
#voc-d .r button[aria-pressed=true]{border-color:var(--acc,#dc143c);color:var(--acc,#dc143c)}
#voc-d .a{display:flex;gap:8px;justify-content:flex-end}#voc-d .a button{min-height:48px;padding:0 16px;border-radius:10px;border:0;font:600 15px system-ui;cursor:pointer}
#voc-d [hidden]{display:none!important}#voc-d a{color:inherit;font-size:13px}#voc-d .hp{position:absolute;left:-9999px}#voc-m{font-size:13px;min-height:1.2em}`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
const b=document.createElement('button');b.id='voc-b';b.type='button';b.textContent=L('✎ 고치기 · 의견','✎ Fix · Feedback');document.body.appendChild(b);
const d=document.createElement('dialog');d.id='voc-d';
d.innerHTML=`<form method="dialog" id="voc-f">
<div class="r" id="voc-tabs"><button type="button" data-tab="fix" aria-pressed="true">${L('✎ 고치기','✎ Fix it')}</button><button type="button" data-tab="fb" aria-pressed="false">${L('의견','Feedback')}</button></div>
<div id="voc-fx" style="display:flex;flex-direction:column;gap:10px"><div style="font-size:13px">${L('원어민이신가요? 틀리거나 어색한 곳을 고쳐 주세요. 검토한 뒤 반영해요.','Native speaker? Correct anything wrong or unnatural. Changes are reviewed before they go live.')}</div>
<label>${L('지금 화면 (틀린 부분만 남기세요)','On screen now (keep only the wrong part)')}<textarea name="now" rows="3" maxlength="400"></textarea></label>
<label>${L('이렇게 고쳐야 해요','It should be')}<textarea name="fix" rows="2" maxlength="600"></textarea></label>
<label>${L('이유 (선택)','Why (optional)')}<input type="text" name="why" maxlength="200"></label>
${CONFIG.endpoint||FORM.url?'':`<a href="https://github.com/${CONFIG.repo}/issues?q=is%3Aissue+in%3Atitle+FIX" target="_blank" rel="noopener">${L('다른 사람들의 수정 제안 보기','See suggestions from others')}</a>`}</div>
<div id="voc-fb" hidden style="display:flex;flex-direction:column;gap:10px"><label>Type<select name="type">${TYPES.map(([v,l])=>`<option value="${v}">${l}</option>`).join('')}</select></label>
<div><div style="font-size:13px;margin-bottom:4px">Rating (optional)</div><div class="r" id="voc-r">${[1,2,3,4,5].map(n=>`<button type="button" data-n="${n}" aria-pressed="false">${n}</button>`).join('')}</div></div>
<label>Message<textarea name="message" rows="5" maxlength="1500"></textarea></label></div>
<label>${L('연락처 (선택, 답장을 원할 때만)','Contact (optional, only if you want a reply)')}<input type="text" name="contact" maxlength="120" autocomplete="off"></label>
<a href="${PRIV}" target="_blank" rel="noopener">${L('개인정보 처리방침','Privacy policy')}</a>
<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<div id="voc-m" role="status"></div>
<div class="a"><button type="button" id="voc-x" style="background:var(--soft,#eee);color:inherit">${L('닫기','Close')}</button><button type="submit" id="voc-s" style="background:var(--acc,#dc143c);color:#fff">${L('보내기','Send')}</button></div></form>`;
document.body.appendChild(d);
let rating=0;const $=s=>d.querySelector(s);
let tab='fix';
const setTab=x=>{tab=x;$('#voc-fx').hidden=x!=='fix';$('#voc-fb').hidden=x!=='fb';[...$('#voc-tabs').children].forEach(k=>k.setAttribute('aria-pressed',String(k.dataset.tab===x)));$('[name=fix]').required=x==='fix';$('[name=message]').required=x==='fb'};
$('#voc-tabs').onclick=e=>{const k=e.target.closest('button');if(k)setTab(k.dataset.tab)};setTab('fix');
const onScreen=()=>{const el=['#stage','#gram','.play','main'].map(q=>document.querySelector(q)).find(x=>x&&x.offsetParent!==null);return (el?el.innerText:'').replace(/\n{2,}/g,'\n').trim().slice(0,400)};
b.onclick=()=>{$('[name=now]').value=onScreen();$('#voc-m').textContent=CONFIG.endpoint?L('보낸 내용은 Web3Forms를 거쳐 운영자 메일로 전달돼요.','Your message is sent to the owner by e-mail through Web3Forms.'):FORM.url?L('보내기를 누르면 내용이 채워진 설문지가 열려요. 거기서 "제출"을 눌러 주세요. 계정은 필요 없어요.','Sending opens a short form with your text filled in. Press "Submit" there. No account needed.'):L('보내기를 누르면 GitHub 이슈 화면이 열려요 (GitHub 계정 필요).','Sending opens a pre-filled GitHub issue (GitHub account needed).');d.showModal()};
$('#voc-x').onclick=()=>d.close();
$('#voc-r').onclick=e=>{const t=e.target.closest('button');if(!t)return;rating=+t.dataset.n;[...$('#voc-r').children].forEach(x=>x.setAttribute('aria-pressed',String(+x.dataset.n===rating)))};
$('#voc-f').addEventListener('submit',async e=>{
  e.preventDefault();const f=new FormData($('#voc-f'));
  if(f.get('website'))return;
  const last=+localStorage.getItem('voc-last')||0;if(Date.now()-last<30000){$('#voc-m').textContent=L('잠시 후 다시 보내 주세요.','Please wait a moment before sending again.');return}
  const fx=tab==='fix',val=n=>String(f.get(n)||'').trim();
  if(fx?!val('fix'):!val('message'))return;
  const type=fx?'fix':val('type'),msg=fx?`Now: ${val('now')}\nShould be: ${val('fix')}\nWhy: ${val('why')||'-'}`:val('message'),contact=val('contact');
  const stars=fx?0:rating;
  const subject=fx?`[FIX][${site}] ${val('fix').slice(0,60)}`:`[VOC][${site}][${type}]${stars?` ${stars}/5`:''} ${msg.slice(0,60)}`;
  const body={site,type,rating:stars,message:msg,contact,page:location.pathname,lang:navigator.language,time:new Date().toISOString()};
  if(CONFIG.endpoint){
    try{
      const res=await fetch(CONFIG.endpoint,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({access_key:CONFIG.accessKey,subject,from_name:'VOC '+site,...body})});
      if(!res.ok)throw 0;localStorage.setItem('voc-last',Date.now());$('#voc-m').textContent=L('고맙습니다! 전송됐어요.','Thank you! Your feedback was sent.');$('#voc-f').reset();rating=0;
    }catch{$('#voc-m').textContent=L('보내지 못했어요. 잠시 후 다시 시도해 주세요.','Could not send. Please try again later.')}
  }else if(FORM.url){
    // long texts would make the address too long for some phones
    const q=new URLSearchParams({usp:'pp_url'}),put=(k,v)=>{if(FORM[k]&&v)q.set(FORM[k],v)};
    put('type',type+(stars?` ${stars}/5`:''));put('page',`${site} ${location.pathname}`);put('message',msg.slice(0,1200));put('contact',contact);
    localStorage.setItem('voc-last',Date.now());window.open(FORM.url+'?'+q,'_blank','noopener');
    $('#voc-m').textContent=L('설문지가 열렸어요. 거기서 "제출"을 눌러야 전송돼요.','The form opened. Press "Submit" there to send.');
  }else{
    const text=`${msg}\n\n---\nsite: ${site}\ntype: ${type}\nrating: ${stars||'-'}\npage: ${location.pathname}\nlang: ${navigator.language}${contact?`\ncontact: ${contact}`:''}`;
    localStorage.setItem('voc-last',Date.now());
    window.open(`https://github.com/${CONFIG.repo}/issues/new?title=${encodeURIComponent(subject)}&body=${encodeURIComponent(text)}`,'_blank','noopener');
    $('#voc-m').textContent=L('GitHub 화면이 열렸어요. 거기서 "Submit new issue"를 눌러야 전송돼요.','A GitHub issue page opened. Press "Submit new issue" there to send.');
  }
});
const topCss='position:absolute;left:92px;top:6px;z-index:5;min-width:48px;min-height:48px;display:flex;align-items:center;justify-content:center;border:2px solid #8886;border-radius:999px;color:inherit;text-decoration:none;font:700 14px system-ui,sans-serif';
const n=numURL&&document.createElement('a');
if(n){n.id='num-b';n.href=numURL;n.textContent='123';n.setAttribute('aria-label',L('숫자 공부','Numbers practice'));
  n.style.cssText=topCss;document.body.appendChild(n)}
// A0 (alphabet, first words): a button, and the first entry of the level list
const a0=START&&document.createElement('a');
if(a0){a0.id='a0-b';a0.href=START;a0.textContent='A0';a0.setAttribute('aria-label',L('첫걸음: 알파벳과 기본어','First steps: letters and basic words'));
  a0.style.cssText=topCss;if(n)a0.style.left='144px';document.body.appendChild(a0)}
const sel=START&&document.getElementById('lvls'),addA0=()=>{if(sel&&!sel.querySelector('[value="A0"]'))sel.insertBefore(new Option('A0','A0'),sel.firstChild)};
const goA0=e=>{if(e.target===sel&&sel.value==='A0'){e.stopImmediatePropagation();const was=[...sel.options].find(o=>o.defaultSelected);if(was)sel.value=was.value;location.href=START}};
const mo=sel&&new MutationObserver(addA0);
if(sel){addA0();mo.observe(sel,{childList:true});document.addEventListener('change',goA0,true)}
return()=>{st.remove();b.remove();d.remove();if(n)n.remove();if(a0)a0.remove();if(mo){mo.disconnect();document.removeEventListener('change',goA0,true)}};
};
let off=mount();
// a level picked on the A0 page: set it through the course's own level list, as if picked there
const url=new URL(location.href),want=url.searchParams.get('lv'),list=document.getElementById('lvls');
if(want&&list&&site!=='start'){url.searchParams.delete('lv');history.replaceState(history.state,'',url);
  if(want!=='A0'&&want!==list.value&&[...list.options].some(o=>o.value===want)){list.value=want;list.dispatchEvent(new Event('change',{bubbles:true}))}}
addEventListener('oml-ui',()=>{off();off=mount()});
})();
