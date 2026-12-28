/* /ask/ one-step help form (growth experiment 2026-12-17). Same lead destinations as the quote form in site.js:
   Supabase signups row (slot roofing) + FormSubmit email. Lead source = "bedrock-<src>" where src is ?src= (default "ask"). */
(function(){
var d=document,w=window,f=d.getElementById('askf');if(!f)return;
var U='https://yhsxxblilclylzgejehk.supabase.co/rest/v1/signups',K='sb_publishable_9BiONVmj8Ht4k7lBsxGkkA_Yajbl8Rj';
var q=new URLSearchParams(location.search),asrc=(q.get('src')||q.get('utm_source')||'ask').toLowerCase().replace(/[^a-z0-9_-]+/g,'-').slice(0,30)||'ask';
function ev(n){if(w.RT&&RT.ev)RT.ev(n)}
function cl(){if(w.RTcl)RTcl.apply(null,arguments)}
cl('set','ask_src',asrc);ev('ask:view '+asrc);
var started=false;function st(){if(!started){started=true;ev('ask:started '+asrc)}}
f.addEventListener('focusin',st);f.addEventListener('change',st);
f.addEventListener('change',function(e){var t=e.target;if((t.name==='k'&&t.value==='solar')||(t.name==='sol'&&t.checked))ev('ask:solar '+asrc)});
var er=f.querySelector('.err'),b=f.querySelector('button[type=submit]'),bl=b.textContent,box=f.parentNode.querySelector('.okbox');
try{var z0=localStorage.getItem('q_zip');if(z0&&/^\d{5}$/.test(z0))f.elements.z.value=z0}catch(x){}
/* Prefilled links for chats: /ask/?src=fb-dm&zip=08002&k=leak. Only a 5-digit zip and a known problem key are used, and the
   link beats the ZIP saved on this device. With both set, those fields fold into one line so the phone box is on screen. */
var pz=q.get('zip')||'',pk=q.get('k')||'',pr=null;pz=/^\d{5}$/.test(pz)?pz:'';
f.querySelectorAll('input[name=k]').forEach(function(r){if(r.value===pk)pr=r});
if(pz)f.elements.z.value=pz;if(pr)pr.checked=true;
if(pz||pr)ev('ask:prefill '+asrc+(pz?' zip':'')+(pr?' '+pk:''));
var pf=f.querySelector('.pf'),town=null,ownz='';
function fold(){pf.querySelector('span').textContent=pr.parentNode.textContent+' \u00b7 '+(town?town.name+(pz?' '+pz:''):'ZIP '+pz);pf.hidden=false;f.classList.add('short')}
if(pr)pf.querySelector('button').addEventListener('click',function(){pf.hidden=true;f.classList.remove('short');if(!f.elements.z.value)f.elements.z.value=ownz;pr.focus()});
if(pz&&pr)fold();
/* Town links: /ask/?src=fb-dm&c=cherry-hill-nj&k=leak (c = town-state). Shows the town in the headline and its sourced local facts
   under the form; the town then stands in for the ZIP. Data (tools/ask.py): /ask/towns/<state>.json = towns with a page; any other
   town is looked up in /ask/places/<state>.json (Census names): headline and any statewide rule only, and a name shared by places
   far apart ("dup") still needs the ZIP. Only names from those files are shown, never the text in the link. */
var pc=(q.get('c')||'').toLowerCase(),pm=/^([a-z0-9-]+)-([a-z]{2})$/.exec(pc);
function key(s,sep){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').replace(/\bsaint\b/g,'st').replace(/\bmount\b/g,'mt').replace(/\bfort\b/g,'ft').trim().replace(/ /g,sep||'')}
function get(u){return fetch(u).then(function(r){if(r.status===404)return {};if(!r.ok)throw 0;return r.json()})}
/* spaces and hyphens are ignored, but the exact spelling wins where a state has both (Lake View and Lakeview, AL) */
function pick(a,s){var hit;for(var i=0;i<(a||[]).length;i++){if(key(a[i],'-')===key(s,'-'))return a[i];if(!hit&&key(a[i])===key(s))hit=a[i]}return hit}
/* t = [name, permit text, source name, source url, local note headings]; pg = the town's page slug, '' if it has none */
function showTown(t,pg,dup){town={name:t[0],dup:dup};
d.querySelector('.ask h1').textContent='Roof help in '+town.name;d.getElementById('ak_zo').textContent=dup?'(there is more than one '+town.name+')':'(optional if the roof is in '+town.name+')';
if(pr&&!dup&&!started&&!f.hidden){if(!pz){ownz=f.elements.z.value;f.elements.z.value=''}fold()}else if(!pf.hidden)fold();
var s=d.getElementById('askt'),ul=s.querySelector('ul'),u='/roofers/'+pg+'/';
function li(a,x,h,n){var e=d.createElement('li');if(a)e.appendChild(d.createTextNode(a+' '));if(x){var l=d.createElement('a');l.href=h;l.textContent=x;if(n)l.rel='nofollow noopener';l.addEventListener('click',function(){cl('event','ask_town_link')});e.appendChild(l)}ul.appendChild(e)}
if(t[1])li('Permits: '+t[1]+' Source:',t[2],t[3],1);
if(pg)(t[4]||[]).forEach(function(h){li('',h,u+'#local')});
if(ul.children.length){s.querySelector('h2').textContent='Good to know in '+town.name;s.hidden=false}
cl('set','ask_town',pg||pc);cl('event','ask_town_shown');if(!pg)cl('event','ask_town_fallback')}
if(pm)get('/ask/towns/'+pm[2]+'.json').then(function(j){
var pg=pick(Object.keys(j),pc);
if(pg)return showTown(j[pg],pg,false);
return get('/ask/places/'+pm[2]+'.json').then(function(o){
var n=pick(o.n,pm[1]),dup=!n&&pick(o.dup,pm[1]);if(!n&&!dup){cl('event','ask_town_unknown');return}
showTown([(n||dup)+', '+pm[2].toUpperCase()].concat(o.rule||[]),'',!!dup)})}).catch(function(){});
f.addEventListener('submit',function(e){e.preventDefault();var RT=w.RT||{src:'bedrock-direct',vid:''},ft=RT.ft;
var v=function(n){return (f.elements[n].value||'').trim()};
var k=f.querySelector('input[name=k]:checked'),kind=k?k.value:'',need=k?k.getAttribute('data-need'):'inspection',kt=k?k.parentNode.textContent:'';var SOL=kind==='solar'||!!(f.elements.sol&&f.elements.sol.checked);if(need==='solar')need='roof check before solar';else if(SOL)need+=' + solar interest';
var zip=v('z').replace(/\D/g,''),ph=v('p').replace(/\D/g,'').replace(/^1(?=\d{10}$)/,''),em=v('e'),nm=v('n'),msg=v('m');
var bad=[];if(zip.length!==5&&!(town&&!town.dup&&!zip))bad.push('a 5-digit ZIP code');if(ph.length!==10&&!/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(em))bad.push('a 10-digit mobile number or an email');
if(bad.length){er.textContent='Please enter '+bad.join(' and ')+'.';er.hidden=false;ev('ask:invalid '+bad.length);return}
er.hidden=true;ev('ask:submit_attempt '+asrc);b.disabled=true;b.textContent='Sending...';
var place=zip||town.name;try{if(zip)localStorage.setItem('q_zip',zip)}catch(x){}
var note=('ASK PAGE'+(kt?': '+kt:'')+(msg?' | '+msg:'')+(ph&&em?' | email '+em:''));
var ua=navigator.userAgent||'',dv=(/Mobi|iPhone|Android/.test(ua)?'phone':'computer')+(/FBAN|FBAV/.test(ua)?' (Facebook app)':/Instagram/.test(ua)?' (Instagram app)':'');
var srcv='bedrock-'+asrc;
var mail=fetch('https://formsubmit.co/ajax/bedrockroofs@gmail.com',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({_subject:'New Bedrock Roof lead (ask page): '+(SOL?'SOLAR ':'')+(kt||need)+' '+place,Solar:SOL?'YES':'no',_template:'table',_captcha:'false',Name:nm,Phone:ph,Email:em,ZIP:zip,Town:town?town.name:'',Need:need,Problem:kt,Note:msg,Page:location.pathname,Source:srcv,'Visit source':RT.ssrc||'','First found us':ft?(ft.s+', landed on '+ft.l+', '+ft.d):'',Device:dv})}).then(function(r){if(!r.ok)throw 0;return r});
var db=fetch(U,{method:'POST',headers:{apikey:K,'Content-Type':'application/json',Prefer:'return=minimal'},
body:JSON.stringify({name:((SOL?'SOLAR | ':'')+(nm||'Ask page')+(zip?' | ZIP '+zip:'')+(town?' | '+town.name:'')+' | '+need+' | '+note).slice(0,100),email:ph.length===10?ph+'@roofing.lead':em.slice(0,80),slot:'roofing',source:SOL?(srcv+'|'+(RT.vid||'').slice(0,12)+'|'+location.pathname).slice(0,71)+'|solar=1':(srcv+'|'+(RT.vid||'').slice(0,12)+'|'+location.pathname).slice(0,79)})}).then(function(r){if(!r.ok)throw 0;return r});
Promise.all([db.then(function(){return 1},function(){return 0}),mail.then(function(){return 1},function(){return 0})]).then(function(ok){if(!ok[0]&&!ok[1])throw 0;
ev('ask:submitted '+asrc+' '+(kind||'none'));if(SOL){ev('ask:solar_submitted '+asrc);cl('set','solar','yes')}if(ft)ev(('lead:first '+ft.s+' '+ft.l).slice(0,80));try{localStorage.setItem('lead_sent','1')}catch(x){}
cl('event','quote_submitted');if(town)cl('event','ask_town_submitted');cl('set','lead','yes');cl('upgrade','lead');if(w.RTga)RTga('generate_lead',{page:location.pathname,need:need,src:asrc});
f.hidden=true;if(w.RTshare)RTshare(box);box.hidden=false;box.scrollIntoView({behavior:'smooth',block:'center'})})
.catch(function(){ev('ask:failed '+asrc);b.disabled=false;b.textContent=bl;er.innerHTML='Something went wrong. Please try again, or email your ZIP, number and the problem to <a href="mailto:hello@bedrockroof.com?subject=Roof%20help">hello@bedrockroof.com</a>.';er.hidden=false})});
})();
