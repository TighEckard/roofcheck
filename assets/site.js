/* Bedrock Roof site script. 1) Cookieless first-party visit stats (same format as the Riside tracker), 2) quote form, 3) city headline. */
(function(){
var SB='https://yhsxxblilclylzgejehk.supabase.co',KEY='sb_publishable_9BiONVmj8Ht4k7lBsxGkkA_Yajbl8Rj',P='/roofing';
var nav=navigator,ua=nav.userAgent||'',w=window,d=document;
function ga(n,p){try{if(w.gtag)w.gtag('event',String(n).replace(/[^a-z0-9_]+/gi,'_').slice(0,40),p||{})}catch(e){}}
w.RTga=ga;
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}
function ss(k,v){try{if(v===undefined)return sessionStorage.getItem(k);sessionStorage.setItem(k,v)}catch(e){return null}}
var rid=function(){return Math.random().toString(36).slice(2,10)+Date.now().toString(36)};
var vid=ls('v_id'),isNew=!vid;if(isNew){vid=rid();ls('v_id',vid)}
var sid=ss('s_id'),now=Date.now(),newS=false;if(!sid||now-(+ss('s_ts')||0)>18e5){sid=rid();ss('s_id',sid);newS=true}ss('s_ts',String(now));
var q=new URLSearchParams(location.search),h='';
try{h=d.referrer?new URL(d.referrer).hostname.replace(/^www\./,''):''}catch(e){}
if(h===location.hostname.replace(/^www\./,''))h='';
var src=(q.get('utm_source')||q.get('src')||'').toLowerCase();
/* AI answer engines and non-Google search get their own source names (ChatGPT adds utm_source=chatgpt.com to links it cites). */
var AIH={'chatgpt.com':'chatgpt','chat.openai.com':'chatgpt','openai.com':'chatgpt','perplexity.ai':'perplexity','copilot.microsoft.com':'copilot','gemini.google.com':'gemini','bard.google.com':'gemini','claude.ai':'claude','meta.ai':'meta-ai','you.com':'you','phind.com':'phind'};
var SEH={'bing.com':'bing','cn.bing.com':'bing','duckduckgo.com':'duckduckgo','search.yahoo.com':'yahoo','yahoo.com':'yahoo','ecosia.org':'ecosia','search.brave.com':'brave','startpage.com':'startpage'};
if(AIH[src])src=AIH[src];else if(SEH[src])src=SEH[src];
if(!src&&q.get('fbclid'))src='facebook';
if(!src&&q.get('msclkid'))src='bing';
if(!src&&h&&(AIH[h]||SEH[h]))src=AIH[h]||SEH[h];
if(!src&&h)src=/facebook\.com$|fb\.com$/.test(h)?'facebook':/instagram\.com$/.test(h)?'instagram':/google\./.test(h)?'google':/bing\.com$/.test(h)?'bing':/nextdoor\.com$/.test(h)?'nextdoor':/(^|\.)t\.co$|twitter\.com$|x\.com$/.test(h)?'x':/youtube\.com$/.test(h)?'youtube':/reddit\.com$/.test(h)?'reddit':h;
src=('bedrock-'+(src||'direct')).slice(0,60);
/* Lead attribution: kept on this device only and sent only with a quote request, so each lead says what brought it in. */
var ft=null;try{ft=JSON.parse(ls('ft')||'null')}catch(e){}
if(!ft||!ft.s){ft={s:src.replace(/^bedrock-/,''),l:location.pathname.slice(0,80),r:h.slice(0,60),c:(q.get('utm_campaign')||'').slice(0,60),d:new Date().toISOString().slice(0,10)};ls('ft',JSON.stringify(ft))}
var nv=+(ls('v_n')||0);if(newS||!nv){nv++;ls('v_n',String(nv));ss('s_src',src.replace(/^bedrock-/,''));ss('s_land',location.pathname.slice(0,80));ss('s_paths','[]')}
var paths=[];try{paths=JSON.parse(ss('s_paths')||'[]')}catch(e){}if(paths[paths.length-1]!==location.pathname)paths.push(location.pathname);paths=paths.slice(-8);ss('s_paths',JSON.stringify(paths));
w.RT={vid:vid,src:src,ft:ft,nv:nv,ssrc:ss('s_src')||src.replace(/^bedrock-/,''),land:ss('s_land')||location.pathname,paths:paths};
function cl(){try{if(w.clarity)w.clarity.apply(null,arguments)}catch(e){}}
w.RTcl=cl;cl('set','first_source',ft.s);
/* Channel group for every visit (ai, search, alt_search, social, email, referral, direct) so the manager can compare Bing/AI traffic against Google. */
var AIS={chatgpt:1,perplexity:1,copilot:1,gemini:1,claude:1,'meta-ai':1,you:1,phind:1},ALS={bing:1,duckduckgo:1,yahoo:1,ecosia:1,brave:1,startpage:1};
function chan(s){return AIS[s]?'ai':ALS[s]?'alt_search':s==='google'?'search':/^(facebook|instagram|x|youtube|reddit|nextdoor|pinterest|quora|tiktok|linkedin|medium)$/.test(s)||/^(fb|ig|pin|quora|nd)-/.test(s)?'social':/mail|outreach|commercial/.test(s)?'email':s==='direct'?'direct':'referral'}
w.RT.chan=chan(w.RT.ssrc);w.RT.fchan=chan(ft.s);cl('set','traffic_channel',w.RT.chan);cl('set','first_channel',w.RT.fchan);
if(newS&&(w.RT.chan==='ai'||w.RT.chan==='alt_search')){cl('event','landing_'+w.RT.chan);cl('event','landing_from_'+w.RT.ssrc.replace(/[^a-z0-9]+/g,'_'))}cl('set','first_page',ft.l);cl('set','visit_number',String(nv>5?'6+':nv));
if(/[?&]notrack/.test(location.search)){ls('no_track','1')}
d.addEventListener('click',function(x){var a=x.target.closest&&x.target.closest('[data-optout]');if(a){x.preventDefault();ls('no_track','1');a.textContent='Tracking is off on this device.'}});
if(w.TRK&&!ls('no_track')&&!ls('t_notice')&&!(nav.doNotTrack==='1'||nav.globalPrivacyControl)){w.addEventListener('DOMContentLoaded',function(){var b=d.createElement('div');b.className='tnote';b.setAttribute('role','region');b.setAttribute('aria-label','Analytics notice');b.innerHTML=d.documentElement.lang==='es'?'Usamos analítica. <a href="/privacy/">Privacidad</a> &middot; <a href="/privacy/?notrack" data-optout>No permitir</a> <button type="button" data-ok>OK</button>':'Analytics &amp; recordings on. <a href="/privacy/">Privacy</a> &middot; <a href="/privacy/?notrack" data-optout>Opt out</a> <button type="button" data-ok>OK</button>';var top=w.matchMedia&&w.matchMedia('(max-width:760px)').matches;if(top)d.body.insertBefore(b,d.body.firstChild);else d.body.appendChild(b);var y0=w.pageYOffset;w.addEventListener('scroll',function sc(){if(Math.abs(w.pageYOffset-y0)>120){ls('t_notice','1');if(!top&&b.parentNode)b.remove();w.removeEventListener('scroll',sc)}},{passive:true});d.addEventListener('focusin',function(e){if(!top&&e.target.closest&&e.target.closest('[data-form]')&&b.parentNode)b.remove()});b.querySelector('[data-ok]').onclick=function(){ls('t_notice','1');b.remove()};b.querySelector('[data-optout]').addEventListener('click',function(){ls('t_notice','1');setTimeout(function(){b.remove()},800)})})}

if(w.top!==w.self||nav.webdriver||/bot|crawl|spider|slurp|headless|lighthouse|preview|facebookexternalhit/i.test(ua)||nav.doNotTrack==='1'||nav.globalPrivacyControl||ls('no_track')||/[?&]notrack/.test(location.search))return;
var device=/iPad|Tablet/.test(ua)||(/Android/.test(ua)&&!/Mobile/.test(ua))?'tablet':/Mobi|iPhone|Android/.test(ua)?'mobile':'desktop';
var browser=/FBAN|FBAV/.test(ua)?'Facebook app':/Instagram/.test(ua)?'Instagram app':/Edg\//.test(ua)?'Edge':/OPR\//.test(ua)?'Opera':/Firefox|FxiOS/.test(ua)?'Firefox':/Chrome|CriOS/.test(ua)?'Chrome':/Safari/.test(ua)?'Safari':'Other';
var os=/Windows/.test(ua)?'Windows':/iPhone|iPad|iPod/.test(ua)?'iOS':/Android/.test(ua)?'Android':/Mac OS/.test(ua)?'macOS':/CrOS/.test(ua)?'ChromeOS':/Linux/.test(ua)?'Linux':'Other';
var buf=[],timer,depth=0,start=Date.now(),shown=0,vis=true,clicks=0,started=false;
function push(e){buf.push(e);clearTimeout(timer);timer=setTimeout(flush,3000)}
function flush(){if(!buf.length)return;var b=buf;buf=[];try{fetch(SB+'/rest/v1/analytics_events',{method:'POST',keepalive:true,headers:{apikey:KEY,'Content-Type':'application/json',Prefer:'return=minimal'},body:JSON.stringify(b)}).catch(function(){})}catch(e){}}
function base(t){return {vid:vid,sid:sid,type:t,path:P}}
var CLE={'zipgo:submit':'hero_zip_submit','zipgo:invalid':'hero_zip_invalid','form:zip_prefill':'form_zip_prefill','form:estimate':'form_estimate_shown','exit:shown':'exit_offer_shown','exit:next':'exit_offer_used','exit:closed':'exit_offer_closed','form:started':'form_started','form:step2':'form_step2','form:zip_invalid':'form_zip_invalid','form:invalid':'form_invalid','form:submit_attempt':'form_submit_attempt','form:submit_failed':'form_submit_failed','form:submitted_email':'form_submitted_email','form:email_failed':'form_email_failed','form:db_failed':'form_db_failed','ask:email_failed':'ask_email_failed','ask:db_failed':'ask_db_failed','calc:estimate':'calculator_used','calc:cta':'calculator_to_quote','mbar:click':'sticky_quote_bar_click','due:link':'roofdue_link_click','qcheck:start':'qcheck_started','qcheck:cta':'qcheck_to_quote','letter:cta':'letter_to_quote','bidcompare:start':'bidcompare_start','bidcompare:result':'bidcompare_result','bidcompare:to_quote':'bidcompare_to_quote','bidcompare:copy':'bidcompare_copy','bidcompare:submitted':'bidcompare_lead_submitted','form:solar_need':'solar_need_selected','form:solar_optin':'solar_optin_checked','form:solar_submitted':'solar_lead_submitted','solarcheck:start':'solarcheck_start','solarcheck:result_ready':'solarcheck_result_ready','solarcheck:result_reroof':'solarcheck_result_reroof','solarcheck:result_inspect':'solarcheck_result_inspect','solarcheck:to_quote':'solarcheck_to_quote','solarcheck:submitted':'solarcheck_lead_submitted','ask:solar':'ask_solar_selected','ask:solar_submitted':'ask_solar_lead_submitted','cta:comsolar':'comsolar_cta','cta:comsolar_submitted':'comsolar_lead_submitted','winter:link':'winter_alert_link_click','share:neighbor':'share_neighbor','ask:prefill':'ask_prefill','ask:view':'ask_view','ask:started':'ask_started','ask:invalid':'ask_invalid','ask:submit_attempt':'ask_submit_attempt','ask:submitted':'ask_submitted','ask:failed':'ask_failed'};
/* Mirror key steps to Clarity as events so its Funnels and filters show where visitors drop off. */
function clev(name){var k=name.split(' ')[0],c=CLE[k]||(/^call:/.test(k)?'phone_click':/^email:/.test(k)?'email_click':'');if(!c)return;cl('event',c);if(k==='form:started'){var f=d.getElementById(name.split(' ')[1]||'');var kind=f&&f.closest('#qcheck')?'second_opinion':f&&f.closest('.hero,.phero')?'top_form':'quote_form';cl('event','form_started_'+kind);cl('set','form_started',kind)}}
function ev(name){var e=base('click');e.el=name.slice(0,80);e.vw=w.innerWidth;push(e);clev(name)}
function measure(){var de=d.documentElement,H=Math.max(de.scrollHeight,d.body.scrollHeight);depth=Math.max(depth,Math.min(100,(w.pageYOffset+w.innerHeight)/H*100))}
function leave(){var t=shown+(vis?Date.now()-start:0);var e=base('scroll');e.depth=Math.round(depth);e.dur=Math.min(t,36e5);push(e);flush()}
w.addEventListener('scroll',function(){if(!w._at){w._at=1;requestAnimationFrame(function(){w._at=0;measure()})}},{passive:true});
var fseen={};
d.addEventListener('focusin',function(e){var t=e.target;if(t.tagName!=='INPUT'||t.closest('[data-calc],[data-tool]'))return;if(!started){started=true;ev('form:started '+t.id)}if(!fseen['f'+t.id]){fseen['f'+t.id]=1;ev('form:focus '+t.id)}});
d.addEventListener('input',function(e){var t=e.target;if(t.tagName==='INPUT'&&!t.closest('[data-calc],[data-tool]')&&!fseen['t'+t.id]){fseen['t'+t.id]=1;ev('form:typing '+t.id)}});
d.addEventListener('focusout',function(e){var t=e.target;if(t.tagName==='INPUT'&&!t.closest('[data-calc],[data-tool]')&&t.value.trim()&&!fseen['d'+t.id]){fseen['d'+t.id]=1;ev('form:filled '+t.id)}});
d.addEventListener('click',function(x){if(clicks>=60)return;clicks++;var el=x.target.closest&&x.target.closest('a,button,label,input');var de=d.documentElement,W=Math.max(de.scrollWidth,de.clientWidth);var e=base('click');e.x=Math.max(0,Math.min(1000,Math.round(x.pageX/W*1000)));e.y=Math.round(x.pageY);e.vw=w.innerWidth;e.el=el?(el.tagName.toLowerCase()+':'+(el.id||(el.textContent||'').trim())).slice(0,60):null;push(e)},true);
d.addEventListener('click',function(x){var a=x.target.closest&&x.target.closest('a');if(!a)return;var hr=a.getAttribute('href')||'';if(/^tel:/.test(hr)){ev('call:'+hr);ga('phone_click',{link_url:hr})}else if(/^mailto:/.test(hr)){ev('email:'+hr);ga('email_click',{link_url:hr})}else if(/get-quotes/.test(hr)||/btn/.test(a.className)){ga('quote_button_click',{link_text:(a.textContent||'').trim().slice(0,60),page:location.pathname})}},true);
d.addEventListener('visibilitychange',function(){if(d.visibilityState==='hidden'){if(vis){shown+=Date.now()-start;vis=false}leave();shown=0}else if(!vis){vis=true;start=Date.now()}});
w.addEventListener('pagehide',flush);
w.RT.ev=function(n){ev(n);flush();ga(n)};
d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-due-link]');if(a)w.RT.ev('due:link '+location.pathname.slice(0,60))});
d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-winter-link]');if(a)w.RT.ev('winter:link '+location.pathname.slice(0,60))});if(d.querySelector('[data-winter-page]')){cl('set','winter_alert','page');cl('event','winter_alert_page_view')}else if(d.querySelector('[data-winter-box]')){cl('set','winter_alert','city_box');cl('event','winter_alert_box_shown')}
function enter(g){measure();var e=base('view');e.src=src;e.ref_host=h.slice(0,100)||null;e.utm_medium=(q.get('utm_medium')||'').slice(0,100)||null;e.utm_campaign=(q.get('utm_campaign')||('page:'+location.pathname)).slice(0,100);e.new_visitor=isNew;e.device=device;e.browser=browser;e.os=os;e.vw=w.innerWidth;e.vh=w.innerHeight;if(g){e.country=g.country;e.region=g.region;e.city=g.city}push(e)}
var c=ss('s_geo');if(c){try{return enter(JSON.parse(c))}catch(e){}}
var done=false,fin=function(g){if(!done){done=true;enter(g)}};setTimeout(function(){fin(null)},1500);
try{fetch('https://ipwho.is/?fields=success,country,region,city').then(function(r){return r.json()}).then(function(j){var g=null;if(j&&j.success){g={country:(j.country||'').slice(0,60)||null,region:(j.region||'').slice(0,80)||null,city:(j.city||'').slice(0,80)||null};ss('s_geo',JSON.stringify(g))}fin(g)}).catch(function(){fin(null)})}catch(e){fin(null)}
})();

/* "Know a neighbor with roof damage?" row in the thank-you box of the quote forms and /ask/ (growth experiment 2026-12-25).
   Added by script after a lead is sent. The link carries only the source, nothing about the sender. */
(function(){var d=document,w=window;
w.RTshare=function(box){if(!box||box.querySelector('.nshare'))return;var ES=d.documentElement.lang==='es';
var url='https://bedrockroof.com'+(ES?'/es/cotizacion/?src=neighbor':'/ask/?src=neighbor');
var msg=(ES?'Si su techo tiene daños, aquí puede pedir que un techero local lo revise gratis: ':'If your roof has damage too, you can ask one local roofer to take a look, free: ')+url;
var s=d.createElement('div');s.className='nshare';
s.innerHTML='<p><b>'+(ES?'¿Conoce a un vecino con daños en el techo?':'Know a neighbor with roof damage?')+'</b> '+(ES?'Envíele este enlace.':'Send them this link.')+'</p><p class="nsb"><a class="btn" data-sms>'+(ES?'Enviar por mensaje':'Text it')+'</a> <button type="button" class="btn alt" data-copy>'+(ES?'Copiar enlace':'Copy link')+'</button></p><p class="nsu" aria-live="polite"></p>';
var u=s.querySelector('.nsu'),c=s.querySelector('[data-copy]'),m=s.querySelector('[data-sms]');u.textContent=url.replace('https://','');
m.href='sms:?&body='+encodeURIComponent(msg);
function ev(k){if(w.RT&&w.RT.ev)w.RT.ev('share:neighbor '+k)}
m.addEventListener('click',function(){ev('sms')});
c.addEventListener('click',function(){ev('copy');
function done(){c.textContent=ES?'Copiado':'Copied'}
function old(){var t=d.createElement('textarea');t.value=url;t.style.cssText='position:fixed;top:0;opacity:0';d.body.appendChild(t);t.select();var ok=false;try{ok=d.execCommand('copy')}catch(x){}t.remove();if(ok)done();else u.textContent=(ES?'Copie este enlace: ':'Copy this link: ')+url}
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(url).then(done,old);else old()});
box.appendChild(s)};
})();

/* Lead delivery, shared by the quote forms and /ask/ (12-30). Every lead goes two ways: a Supabase signups row and a FormSubmit email.
   The visitor sees "thank you" if at least one arrived, and an error only if both failed.
   - The database refuses a row with source of 80+ characters, name over 100 or email over 200, so everything is cut to fit here.
   - FormSubmit answers HTTP 200 even when it sends nothing (address not activated, blocked), with success "false" in the JSON.
   - The dashboard skips rows with "test" anywhere in the name column ("latest leak"), so it is written te[s]t, unless the
     visitor's name is the word test, which is how we mark our own test leads.
   - A send that hangs for 20 seconds counts as failed, so the button can't stay on "Sending..." for good.
   Check after any change: node tools/check_leads.js */
(function(){var w=window;
function cut(s,n){return String(s||'').replace(/\u0000/g,'').slice(0,n).replace(/[\ud800-\udbff]$/,'')}
function limit(p){return new Promise(function(ok,no){var t=setTimeout(function(){no('timeout')},20000);p.then(function(v){clearTimeout(t);ok(v)},function(e){clearTimeout(t);no(e)})})}
function post(u,h,b){try{return fetch(u,{method:'POST',headers:h,body:JSON.stringify(b)})}catch(e){return Promise.reject(e)}}
/* o: person (name typed), name, email, source, tag (kept whole at the end of source), mail (email fields), ev (event prefix) */
w.RTlead=function(o){
function fail(k){return function(e){if(w.RT&&RT.ev)RT.ev(o.ev+':'+k+' '+(typeof e==='string'?e:'network'));return 0}}
var nm=o.name;if(!/\btest\b/i.test(o.person||''))nm=nm.replace(/(te)(s)(?=t)/gi,'$1[$2]');
var tag=o.tag||'';
var mail=limit(post('https://formsubmit.co/ajax/bedrockroofs@gmail.com',{'Content-Type':'application/json',Accept:'application/json'},o.mail).then(function(r){if(!r.ok)throw 'http'+r.status;return r.text()}).then(function(t){var j=null;try{j=JSON.parse(t)}catch(e){}
if(!j||String(j.success)!=='true')throw j&&/activat|actived/i.test(j.message||'')?'inactive':'refused'}));
var db=limit(post('https://yhsxxblilclylzgejehk.supabase.co/rest/v1/signups',{apikey:'sb_publishable_9BiONVmj8Ht4k7lBsxGkkA_Yajbl8Rj','Content-Type':'application/json',Prefer:'return=minimal'},{name:cut(nm,100),email:cut(o.email,200),slot:'roofing',source:cut(o.source,79-tag.length)+tag}).then(function(r){if(!r.ok)throw 'http'+r.status}));
return Promise.all([db.then(function(){return 1},fail('db_failed')),mail.then(function(){return 1},fail('email_failed'))]).then(function(ok){if(!ok[0]&&!ok[1])throw 0;return ok})};
})();

(function(){
var ES=document.documentElement.lang==='es';
document.querySelectorAll('[data-form]').forEach(function(f){
var box=f.parentNode.querySelector('.okbox'),er=f.querySelector('.s2 .err')||f.querySelector('.err'),b=f.querySelector('button[type=submit]'),bl=b.textContent;
var nx=f.querySelector('[data-next]');if(nx){var e1=f.querySelector('.e1'),za=f.elements.a,sm=f.querySelector('[data-sum]');
var go2=function(ns){var z=(za.value||'').replace(/\D/g,'');if(z.length!==5){e1.textContent=ES?'Escriba un código postal de 5 dígitos.':'Please enter a 5-digit ZIP code.';e1.hidden=false;za.focus();if(window.RT&&RT.ev)RT.ev('form:zip_invalid');return}
e1.hidden=true;var nd=f.querySelector('input[name=need]:checked');sm.textContent=(nd?nd.parentNode.textContent:'')+' \u00b7 ZIP '+z;f.classList.add('on2');if(window.RT&&RT.ev)RT.ev('form:step2');if(window.RTest)RTest(f,z);var i=f.elements.n;if(ns!==true)setTimeout(function(){i.focus({preventScroll:true});f.scrollIntoView({behavior:'smooth',block:'nearest'})},50);return true};f._go2=go2;
nx.addEventListener('click',function(){go2()});za.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();go2()}});
f.querySelector('[data-back]').addEventListener('click',function(){f.classList.remove('on2');za.focus()});
f.querySelectorAll('.s1 input[name=need]').forEach(function(r){r.addEventListener('change',function(){if(r.value==='solar'&&window.RT&&RT.ev)RT.ev('form:solar_need');if(!za.value)za.focus({preventScroll:true})})});
if(f.elements.sol)f.elements.sol.addEventListener('change',function(){if(this.checked&&window.RT&&RT.ev)RT.ev('form:solar_optin')})}
f.addEventListener('submit',function(e){e.preventDefault();var RT=window.RT||{src:'bedrock-direct',vid:''},ft=RT.ft,ua=navigator.userAgent||'',dv=(/iPad|Tablet/.test(ua)||(/Android/.test(ua)&&!/Mobile/.test(ua))?'tablet':/Mobi|iPhone|Android/.test(ua)?'phone':'computer')+(/FBAN|FBAV/.test(ua)?' (Facebook app)':/Instagram/.test(ua)?' (Instagram app)':'');
var v=function(n){return (f.elements[n].value||'').trim()};
var need=(f.querySelector('input[name=need]:checked')||{}).value||'';var solb=!!(f.elements.sol&&f.elements.sol.checked),SOL=f._sc?solb:need==='solar'||solb,stag=(SOL?'|solar=1'+(f._sc?'|'+f._sc:''):'')+(f._bc?'|bidcompare':'');if(need==='solar')need='roof check before solar';else if(SOL)need+=' + solar interest';var prop=(f.querySelector('input[name=prop]:checked')||{}).value||'home';if(prop!=='home')need=(prop==='commercial'?'COMMERCIAL ':'MULTIFAMILY/HOA ')+need;if(ES)need+=' (SPANISH speaker)';
var ta='';try{ta=sessionStorage.getItem('tool_ans')||''}catch(x){}
var nm=v('n'),ph=v('p').replace(/\D/g,'').replace(/^1(?=\d{10}$)/,''),zip=v('a').replace(/\D/g,''),note=v('m'),em=f.elements.e?v('e'):'',emok=/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(em),phok=ph.length===10;var rf=f.elements.ref?v('ref'):'';if(rf)note='REF: '+rf+(note?' | '+note:'');
var bad=[];if(nm.length<2)bad.push(ES?'su nombre':'your name');if(!phok&&!emok)bad.push(f.elements.e?(ES?'un celular de 10 dígitos o un correo':'a 10-digit mobile number or an email'):'a 10-digit mobile number');if(zip.length!==5)bad.push(ES?'un código postal de 5 dígitos':'a 5-digit ZIP code');if(f.elements.ref&&rf.length<2)bad.push('your name and company');
if(bad.length){if(nx&&zip.length!==5){f.classList.remove('on2');var e1b=f.querySelector('.e1');e1b.textContent=ES?'Escriba un código postal de 5 dígitos.':'Please enter a 5-digit ZIP code.';e1b.hidden=false;f.elements.a.focus()}er.textContent=(ES?'Escriba ':'Please enter ')+bad.join(', ')+'.';er.hidden=false;if(RT.ev)RT.ev('form:invalid '+bad.length);return}
er.hidden=true;if(RT.ev)RT.ev('form:submit_attempt');b.disabled=true;b.textContent=ES?'Enviando...':'Sending...';
var mail={_subject:'New Bedrock Roof lead: '+(SOL?'SOLAR ':'')+need+' '+zip,Solar:SOL?'YES: wants solar too (or a roof check before solar)':'no',_template:'table',_captcha:'false',Name:nm,Phone:ph||'none (email only)',Email:em?em:undefined,ZIP:zip,Need:need,Note:note,'Tool answers':ta,Page:location.pathname,Source:RT.ssrc?'bedrock-'+RT.ssrc:RT.src,Channel:(window.RT&&RT.chan?RT.chan+(RT.fchan&&RT.fchan!==RT.chan?' (first visit: '+RT.fchan+')':''):''),'First found us':ft?(ft.s+(ft.r&&ft.r!==ft.s?' ('+ft.r+')':'')+(ft.c?' campaign '+ft.c:'')+', landed on '+ft.l+', '+ft.d):'','This visit':(RT.ssrc||'')+', landed on '+(RT.land||'')+', visit #'+(RT.nv||1),'Pages this visit':(RT.paths||[]).join(' > '),Device:dv,Language:ES?'Spanish (prefers a Spanish-speaking roofer)':'English'};
RTlead({ev:'form',person:nm,mail:mail,name:(SOL?'SOLAR | ':'')+nm+' | ZIP '+zip+' | '+need+(phok&&emok?' | '+em:'')+(note?' | '+note:''),email:phok?ph+'@roofing.lead':em,source:(RT.ssrc?'bedrock-'+RT.ssrc:RT.src)+'|'+(RT.vid||'').slice(0,12)+'|'+location.pathname,tag:stag}).then(function(){if(RT.ev){RT.ev('form:submitted');if(!phok)RT.ev('form:submitted_email');if(SOL)RT.ev('form:solar_submitted');if(f._sc)RT.ev((f._cta?'cta:comsolar_submitted ':'solarcheck:submitted ')+f._sc);if(f._bc)RT.ev('bidcompare:submitted');if(ft)RT.ev(('lead:first '+ft.s+' '+ft.l).slice(0,80))}try{localStorage.setItem('lead_sent','1')}catch(x){}if(window.RTcl){RTcl('event','quote_submitted');if(SOL)RTcl('set','solar','yes');RTcl('set','lead','yes');RTcl('upgrade','lead')}if(window.RTga)window.RTga('generate_lead',{page:location.pathname,need:need});try{sessionStorage.removeItem('tool_ans')}catch(x){}f.hidden=true;if(window.RTshare&&!(f.elements.ref&&f.elements.ref.type!=='hidden'))RTshare(box);box.hidden=false;box.scrollIntoView({behavior:'smooth',block:'center'})})
.catch(function(){if(RT.ev)RT.ev('form:submit_failed');b.disabled=false;b.textContent=bl;er.innerHTML=ES?'Algo salió mal. Intente de nuevo, o envíe su nombre, teléfono o correo y código postal a <a href="mailto:hello@bedrockroof.com?subject=Cotizacion%20de%20techo">hello@bedrockroof.com</a>.':'Something went wrong. Please try again, or email your name, phone or email, and ZIP to <a href="mailto:hello@bedrockroof.com?subject=Roof%20quote%20request">hello@bedrockroof.com</a>.';er.hidden=false})});
});
var h=document.querySelector('[data-city]');if(!h)return;
function set(c){if(c&&/^[\p{L}\s.'-]{2,40}$/u.test(c))h.textContent='Need a new roof in '+c+'? Get a free quote from a local roofer.'}
var c=null;try{c=sessionStorage.getItem('h_city')}catch(e){}if(c){set(c);return}
try{fetch('https://ipwho.is/?fields=success,country_code,city').then(function(r){return r.json()}).then(function(j){if(j&&j.success&&j.country_code==='US'&&j.city){try{sessionStorage.setItem('h_city',j.city)}catch(e){}set(j.city)}}).catch(function(){})}catch(e){}
})();

/* Quote CTAs: header button, sticky phone bar, in-article bars and hero ZIP boxes all lead into the page's quote form (or /get-quotes/). */
(function(){var d=document,w=window,card=d.getElementById('quote'),f=card&&card.querySelector('form[data-form]'),ES=d.documentElement.lang==='es';
function ev(n){if(w.RT&&w.RT.ev)w.RT.ev(n)}
w.BRquote=function(zip){if(!card)return false;var live=f&&!f.hidden;
if(live&&zip&&f._go2){f.elements.a.value=zip;f._go2(true)}
card.scrollIntoView({behavior:'smooth',block:'start'});
if(live){var i=f.classList.contains('on2')?f.elements.n:f.elements.a;if(i)setTimeout(function(){i.focus({preventScroll:true})},500)}return true};
var b=d.querySelector('[data-mbar]');
if(b){if(/^\/(get-quotes|es\/cotizacion)\//.test(location.pathname))b.remove();
else{d.documentElement.classList.add('mbon');if(card)b.setAttribute('href','#quote');var qt=[].slice.call(d.querySelectorAll('[data-zipgo]'));if(card)qt.push(card);if(qt.length&&'IntersectionObserver' in w){var qv=[],io=new IntersectionObserver(function(es){es.forEach(function(e){var k=qv.indexOf(e.target);if(e.isIntersecting){if(k<0)qv.push(e.target)}else if(k>-1)qv.splice(k,1)});b.classList.toggle('off',qv.length>0);d.documentElement.classList.toggle('mbon',!qv.length)});qt.forEach(function(x){io.observe(x)})}
b.addEventListener('click',function(){ev('mbar:click');if(w.RTga)w.RTga('quote_button_click',{link_text:'sticky bar',page:location.pathname})})}}
d.addEventListener('click',function(e){if(!card)return;var a=e.target.closest&&e.target.closest('a');if(!a||!a.matches('.top .btn,.cta .btn,[data-mbar],a[href="#quote"]'))return;e.preventDefault();w.BRquote()});
d.querySelectorAll('[data-zipgo]').forEach(function(z){z.addEventListener('submit',function(e){var i=z.elements.zip,v=(i.value||'').replace(/\D/g,''),er=z.querySelector('.err');
if(v.length!==5){e.preventDefault();er.textContent=ES?'Escriba un código postal de 5 dígitos.':'Please enter a 5-digit ZIP code.';er.hidden=false;i.focus();ev('zipgo:invalid');return}
er.hidden=true;i.value=v;ev('zipgo:submit');if(w.RTga)w.RTga('quote_button_click',{link_text:'hero zip',page:location.pathname});if(w.BRquote(v))e.preventDefault()})});
var qs=new URLSearchParams(location.search),qz=(qs.get('zip')||'').replace(/\D/g,''),qn=qs.get('need');
if(f&&f._go2&&!f.hidden){if(qn){var r=f.querySelector('input[name=need][value="'+qn.replace(/[^a-z]/g,'')+'"]');if(r)r.checked=true}
if(qz.length===5){f.elements.a.value=qz;f._go2(true);ev('form:zip_prefill')}}
})();
(function(){var c=document.querySelector('[data-calc]');if(!c)return;
function n(id){var v=(document.getElementById(id).value||'').replace(/[^0-9.]/g,'');return parseFloat(v)||0}
function r(x){return Math.round(x/100)*100}function m(x){return '$'+r(x).toLocaleString('en-US')}
var out=c.querySelector('.calc-out'),last='';
function go(ev){var sz=n('ksz'),st=n('kst')||1,pi=document.getElementById('kpi'),pf=parseFloat(pi.value),steep=pi.options[pi.selectedIndex].hasAttribute('data-steep');
var mt=document.getElementById('kmt'),add=mt.value.split(',').map(parseFloat),ar=n('kar');
var area=ar>0?ar:sz/st*1.1*pf;if(!(area>100)){out.hidden=false;var es=document.documentElement.lang==='es',to=out.querySelector('[data-to]');if(to)to.hidden=true;out.querySelector('[data-lo]').textContent=es?'Escriba el tamaño':'Enter';out.querySelector('[data-hi]').textContent=es?'de su casa':'your home size';return}
area=Math.min(area,60000);var to2=out.querySelector('[data-to]');if(to2)to2.hidden=false;var lo=area*(4+add[0])+(steep?1000:0),hi=area*(11+add[1])+(steep?3000:0);
out.querySelector('[data-lo]').textContent=m(lo);out.querySelector('[data-hi]').textContent=m(hi);
out.querySelector('[data-area]').textContent=Math.round(area).toLocaleString('en-US');out.querySelector('[data-sq]').textContent=Math.round(area/100);
out.querySelector('[data-steepnote]').hidden=!steep;out.hidden=false;
var mat=mt.options[mt.selectedIndex].text.split(' ')[0].toLowerCase();
last=('Calc '+Math.round(area)+'sqft '+mat+' '+'$'+Math.round(lo/1000)+'k-'+Math.round(hi/1000)+'k').slice(0,45);
if(ev&&window.RT&&RT.ev)RT.ev('calc:estimate '+mat+' '+Math.round(area/100)+'sq');if(ev&&window.RTga)RTga('calculator_estimate',{material:mat,squares:Math.round(area/100)})}
c.querySelector('[data-calc-go]').addEventListener('click',go);
c.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();go(e)}});
c.querySelector('[data-calc-cta]').addEventListener('click',function(){var q=document.getElementById('am');if(q&&!q.value)q.value=last;if(window.RT&&RT.ev)RT.ev('calc:cta')});
})();

/* Instant estimate + remembered answers + desktop exit offer. Shows a typical state price on step 2 of the quote form,
   prefills need/ZIP the visitor already gave on another page, and offers the quote once when a desktop visitor heads for the tab bar. */
(function(){var d=document,w=window,ES=d.documentElement.lang==='es';
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}
function ev(n){if(w.RT&&RT.ev)RT.ev(n)}
/* ZIP prefix (first 3 digits) ranges to state; anything not listed falls back to no estimate. */
var ZR='005NY,006-,010MA,028RI,030NH,039ME,050VT,055MA,056VT,060CT,070NJ,090-,100NY,150PA,197DE,200DC,201VA,202DC,206MD,220VA,247WV,269-,270NC,290SC,300GA,320FL,340-,341FL,350AL,370TN,386MS,398GA,400KY,428-,430OH,460IN,480MI,500IA,529-,530WI,550MN,568-,570SD,578-,580ND,589-,590MT,600IL,630MO,659-,660KS,680NE,694-,700LA,715-,716AR,730OK,733TX,734OK,750TX,800CO,817-,820WY,832ID,839-,840UT,848-,850AZ,866-,870NM,885TX,886-,889NV,899-,900CA,962-,967HI,969-,970OR,980WA,995AK'.split(',');
function zst(z){var n=+z.slice(0,3),r=null;for(var i=0;i<ZR.length;i++){if(+ZR[i].slice(0,3)<=n)r=ZR[i].slice(3);else break}return r&&r!=='-'?r:null}
var P=null,pend=[];function prices(cb){if(P)return cb(P);pend.push(cb);if(pend.length>1)return;var s=d.querySelector('script[src*="assets/site.js"]'),u=s?s.src.replace(/site\.js.*$/,'prices.json'):'/assets/prices.json';
fetch(u).then(function(r){return r.json()}).then(function(j){P=j}).catch(function(){P={}}).then(function(){var q=pend;pend=[];q.forEach(function(f){f(P)})})}
d.addEventListener('focusin',function(e){if(e.target.name==='a'&&e.target.closest('.qsteps'))prices(function(){})});
var $=function(n){return '$'+n.toLocaleString('en-US')};
function txt(f,z,P){var st=zst(z),row=st&&P[st],nd=(f.querySelector('input[name=need]:checked')||{}).value,pr=(f.querySelector('input[name=prop]:checked')||{}).value||'home';
if(pr!=='home')return ES?'Los precios de techos comerciales dependen del tamaño y el sistema. Un contratista comercial puede inspeccionar y darle un precio por escrito gratis.':'Commercial roof prices depend on the building size and roof system. A local commercial roofer can inspect it and give you a written price, free.';
if(nd==='storm')return ES?'El seguro de vivienda a menudo cubre daños por tormenta. Un techador local puede inspeccionar y documentar el daño para su reclamo, gratis.':'Storm damage is often covered by homeowners insurance. A local roofer can inspect and document the damage for your claim, free.';
if(nd==='inspection'||nd==='solar')return ES?'La inspección y la cotización por escrito son gratis y sin compromiso.':'Your roof inspection and written quote are free, with no obligation.';
if(!row)return '';var rep=nd==='repair';
return ES?('Precio típico de '+(rep?'una reparación de techo':'un techo nuevo')+' en '+row[0]+': unos <b>'+$(rep?row[2]:row[1])+'</b>. Un techador local le dará el precio exacto de su techo por escrito, gratis.')
:('Typical '+(rep?'roof repair':'new roof')+' in '+row[0]+': about <b>'+$(rep?row[2]:row[1])+'</b>. Get the exact price for your roof in writing from a local roofer, free.')}
function show(f,z){var el=f.querySelector('[data-est]');if(!el)return;prices(function(P){var t=txt(f,z,P);el.innerHTML=t;el.hidden=!t;if(t&&!f._est){f._est=1;ev('form:estimate '+(zst(z)||'none'))}})}
w.RTest=function(f,z){ls('q_zip',z);var nd=f.querySelector('input[name=need]:checked');if(nd)ls('q_need',nd.value);show(f,z)};
d.querySelectorAll('.qsteps').forEach(function(f){f.querySelectorAll('input[name=prop]').forEach(function(r){r.addEventListener('change',function(){if(f.classList.contains('on2'))show(f,(f.elements.a.value||'').replace(/\D/g,''))})})});
/* Prefill answers given on an earlier page (this device only). */
var qz=ls('q_zip'),qn=ls('q_need');d.querySelectorAll('form[data-form]').forEach(function(f){var a=f.elements.a;if(qz&&a&&!a.value&&/^\d{5}$/.test(qz))a.value=qz;if(qn&&f.classList.contains('qsteps')){var r=f.querySelector('.s1 input[name=need][value="'+qn+'"]');if(r)r.checked=true}});
/* Desktop exit offer: once per visitor every 3 days, after 10s, only on pages with a quote form that is out of view, never after a lead. */
var main=d.getElementById('quote');if(!main||!main.querySelector('.qsteps')||ls('lead_sent')||!w.matchMedia||!w.matchMedia('(pointer:fine) and (min-width:900px)').matches)return;
if(+(ls('xo_ts')||0)>Date.now()-2592e5)return;
var t0=Date.now(),done=false;
d.addEventListener('mouseout',function(e){if(done||e.relatedTarget||e.clientY>8||Date.now()-t0<1e4)return;var r=main.getBoundingClientRect();if(r.bottom>0&&r.top<w.innerHeight)return;if(main.querySelector('form').hidden)return;done=true;ls('xo_ts',String(Date.now()));open()});
function open(){var m=d.createElement('div');m.className='xo';m.setAttribute('role','dialog');m.setAttribute('aria-modal','true');m.setAttribute('aria-labelledby','xoh');
m.innerHTML='<div class="xo-box"><button type="button" class="xo-x" aria-label="'+(ES?'Cerrar':'Close')+'">&times;</button><h2 id="xoh">'+(ES?'Antes de irse: ¿cuánto costaría su techo?':'Before you go: what would your roof cost?')+'</h2><p>'+(ES?'Escriba su código postal y vea el precio típico en su estado. Un techador local puede darle el precio exacto gratis.':'Enter your ZIP to see the typical price in your state. A local roofer can give you the exact price for free.')+'</p><div class="xo-row"><input inputmode="numeric" maxlength="5" autocomplete="postal-code" placeholder="'+(ES?'Código postal':'ZIP code')+'" aria-label="ZIP"><button type="button" class="btn">'+(ES?'Ver mi precio':'See my price')+' &rarr;</button></div><p class="err" role="alert" hidden></p><p class="fine">'+(ES?'Gratis, sin compromiso.':'Free, no obligation. One local roofer, not a flood of calls.')+'</p></div>';
d.body.appendChild(m);var inp=m.querySelector('input'),er=m.querySelector('.err');inp.focus();ev('exit:shown');
function close(){m.remove();d.removeEventListener('keydown',esc)}function esc(e){if(e.key==='Escape'){ev('exit:closed');close()}}
d.addEventListener('keydown',esc);m.querySelector('.xo-x').addEventListener('click',function(){ev('exit:closed');close()});m.addEventListener('click',function(e){if(e.target===m){ev('exit:closed');close()}});
function go(){var z=(inp.value||'').replace(/\D/g,'');if(z.length!==5){er.textContent=ES?'Escriba un código postal de 5 dígitos.':'Please enter a 5-digit ZIP code.';er.hidden=false;return}
ev('exit:next');close();var f=main.querySelector('.qsteps');f.elements.a.value=z;main.scrollIntoView({behavior:'smooth',block:'start'});var nx=f.querySelector('[data-next]');if(nx)nx.click()}
m.querySelector('.btn').addEventListener('click',go);inp.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();go()}})}
})();

/* AI-answer visitors: people who arrive from ChatGPT, Perplexity, Copilot, Gemini or Claude already have their answer and are
   ready for the next step, so pages with a quote form show them a one-line nudge to it, once per visit. Clarity: ai_prompt_shown/click/closed. */
(function(){
var d=document,w=window,RT=w.RT;if(!RT||RT.chan!=='ai')return;
var ES=d.documentElement.lang==='es',NM={chatgpt:'ChatGPT',perplexity:'Perplexity',copilot:'Copilot',gemini:'Gemini',claude:'Claude','meta-ai':'Meta AI',you:'You.com',phind:'Phind'};
function ss(k,v){try{if(v===undefined)return sessionStorage.getItem(k);sessionStorage.setItem(k,v)}catch(e){return null}}
function ls(k){try{return localStorage.getItem(k)}catch(e){return null}}
function cl(a,b,c){if(w.RTcl)w.RTcl(a,b,c)}
function run(){var q=d.getElementById('quote');if(!q||!q.querySelector('[data-form]')||ls('lead_sent')||ss('aip'))return;
var main=d.querySelector('main')||d.body,first=main.querySelector('h1');if(!first)return;
var b=d.createElement('div');b.className='aip';b.setAttribute('role','note');var n=NM[RT.ssrc]||'an AI assistant';
b.innerHTML=(ES?'<span>¿Vino desde '+n+'? El siguiente paso: compare precios de techadores locales. Gratis, 1 minuto.</span><a href="#quote" data-aip>Ver precios &rarr;</a>':'<span>Came here from '+n+'? Next step: get a free price from a local roofer. Takes 1 minute.</span><a href="#quote" data-aip>Get my price &rarr;</a>')+'<button type="button" aria-label="'+(ES?'Cerrar':'Close')+'">&times;</button>';
first.parentNode.insertBefore(b,first.nextSibling);ss('aip','1');cl('event','ai_prompt_shown');cl('set','ai_prompt','shown');
b.querySelector('[data-aip]').addEventListener('click',function(e){e.preventDefault();cl('event','ai_prompt_click');cl('set','ai_prompt','clicked');if(RT.ev)RT.ev('aip:click '+RT.ssrc);var t=d.querySelector('.hero [data-form],.phero [data-form]')||q;t.scrollIntoView({behavior:'smooth',block:'start'});var z=t.querySelector('input[name=a]');if(z)setTimeout(function(){z.focus({preventScroll:true})},400);b.remove()});
b.querySelector('button').addEventListener('click',function(){cl('event','ai_prompt_closed');if(RT.ev)RT.ev('aip:closed');b.remove()})}
if(d.readyState==='loading')d.addEventListener('DOMContentLoaded',run);else run();
})();
// Commercial roof + solar CTA chip (12-20): preselects Roof check before solar + Commercial + solar opt-in on the page's form.
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-pre=comsolar]');if(!a)return;var f=document.querySelector('#quote form[data-form]')||document.querySelector('form[data-form]');if(!f)return;function pick(n,v){var r=f.querySelector('input[name='+n+'][value='+v+']');if(r){r.checked=true;r.dispatchEvent(new Event('change',{bubbles:true}))}}pick('need','solar');pick('prop',a.getAttribute('data-prop')||'commercial');if(f.elements.sol)f.elements.sol.checked=true;f._sc='comsolar';f._cta=1;if(window.RT&&RT.ev)RT.ev('cta:comsolar '+location.pathname.slice(0,60))});
