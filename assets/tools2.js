/* Bedrock Roof lead tools: roof quote checker, roof damage claim letter generator and "is my roof due?" checker (tools/tools2.py).
   Everything stays in the browser; only a short summary is attached if the visitor asks for a roofer. */
(function(){
var root=document.querySelector('[data-tool]');if(!root)return;
var kind=root.getAttribute('data-tool');
function $(id){return document.getElementById(id)}
function ev(n){try{if(window.RT&&RT.ev)RT.ev(n)}catch(e){}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function num(id){var v=($(id).value||'').replace(/[^0-9.]/g,'');return parseFloat(v)||0}
function money(x){return '$'+(Math.round(x/100)*100).toLocaleString('en-US')}
function toQuote(need,note,full,e){var f=document.getElementById('quote');try{sessionStorage.setItem('tool_ans',full.slice(0,600))}catch(x){}
if(!f){return}if(e)e.preventDefault();var fm=f.querySelector('form');
if(fm){var r=fm.querySelector('input[name=need][value="'+need+'"]');if(r)r.checked=true;var mm=fm.querySelector('input[name=m]');if(mm&&!mm.value)mm.value=note.slice(0,45);
var z=fm.querySelector('input[name=a]'),qz=$('qz');if(z&&qz&&!z.value&&/^\d{5}$/.test(qz.value))z.value=qz.value}
f.scrollIntoView({behavior:'smooth',block:'start'});var a=f.querySelector('input[name=a]');if(a)setTimeout(function(){a.focus({preventScroll:true})},500)}

if(kind==='qcheck'){
var C={};try{C=JSON.parse(root.querySelector('.t2-data').textContent)}catch(e){}
var ZR=(C.zr||'').split(','),P=null,out=root.querySelector('.q-out'),started=false;
function zst(z){var n=+z.slice(0,3),r=null;for(var i=0;i<ZR.length;i++){if(+ZR[i].slice(0,3)<=n)r=ZR[i].slice(3);else break}return r&&r!=='-'?r:null}
function prices(cb){if(P)return cb(P);try{fetch('/assets/prices.json').then(function(r){return r.json()}).then(function(j){P=j;cb(P)}).catch(function(){cb(null)})}catch(e){cb(null)}}
var qu=$('qu');qu.onchange=function(){root.querySelector('.qst').hidden=qu.value!=='house'};
root.addEventListener('focusin',function(){if(!started){started=true;ev('qcheck:start')}});
function go(){var price=num('qp'),sz=num('qs'),u=qu.value,st=num('qt')||1,mt=$('qm'),add=mt.value.split(',').map(parseFloat),
mat=mt.options[mt.selectedIndex].getAttribute('data-k'),over=$('qj').value==='over',steep=$('qx').checked,z=($('qz').value||'').replace(/\D/g,'');
if(!(price>=300)){out.innerHTML='<p class="err">Enter the total price on your quote.</p>';$('qp').focus();return}
if(!(sz>0)){out.innerHTML='<p class="err">Enter the roof size from your quote, or your home\'s living space.</p>';$('qs').focus();return}
var area=u==='sq'?sz*100:(u==='house'?sz/st*1.1*1.118:sz);
if(area<200||area>60000){out.innerHTML='<p class="err">That roof size looks off. Check the number and the unit.</p>';return}
prices(function(p){var s=z.length===5?zst(z):null,f=1,sn='the U.S.';if(p&&s&&p[s]){f=p[s][1]/9500;sn=p[s][0]}
var lo=area*(4+add[0])*f+(steep?1000:0),hi=area*(11+add[1])*f+(steep?3000:0);if(over){lo*=0.8;hi*=0.85}
var mid=lo+(hi-lo)*0.4,res;
if(price<lo*0.8)res={k:'Low',cls:'mid',h:'Lower than typical for '+sn,p:'That can be a good deal, but quotes this low often leave out tear-off, new underlayment, flashing, permits or decking repairs, or come from an uninsured crew. Make sure the full scope is in writing, and compare it with a second quote.',cta:'Get a second quote to compare'};
else if(price<=mid)res={k:'Fair',cls:'good',h:'Looks fair for '+sn,p:'Your quote sits in the low to middle part of the typical range for this roof. Before you sign, check that it itemizes tear-off, underlayment, flashing, ventilation, decking and warranty, so there are no surprise charges later.',cta:'Get a second quote to be sure'};
else if(price<=hi)res={k:'Upper',cls:'mid',h:'On the high side of normal for '+sn,p:'Your quote is within the typical range but toward the top. That can be justified by premium shingles, a long workmanship warranty, a complicated roof or decking work. If it isn\'t itemized, ask why, and get a second quote for the same scope.',cta:'Get a second quote to compare'};
else if(price<=hi*1.25)res={k:'High',cls:'low',h:'Higher than typical for '+sn,p:'Your quote is above the usual range for a roof this size and material. Ask the roofer to itemize it, and get at least one more written quote for the same scope before you sign. Prices also run high right after big storms.',cta:'Get a second quote before you sign'};
else res={k:'Very high',cls:'low',h:'Much higher than typical for '+sn,p:'This is well above what roofs like yours usually cost. It may include work that isn\'t on other quotes, but don\'t sign until you\'ve seen a second written quote for the same scope.',cta:'Get a second quote before you sign'};
var sq=area/100,pos=Math.max(2,Math.min(98,Math.round((price-lo*0.8)/(hi*1.25-lo*0.8)*100)));
var h='<div class="qz-res '+res.cls+'"><p class="qz-tag">Your result</p><h3>'+esc(res.h)+'</h3>'+
'<p class="qz-big">'+money(price)+'</p><p class="qz-sub">is about <b>'+'$'+Math.round(price/sq).toLocaleString('en-US')+' per square</b> ($'+(price/area).toFixed(2)+' per sq ft) for about '+Math.round(area).toLocaleString('en-US')+' sq ft of roof.</p>'+
'<div class="qz-meter q-scale" aria-hidden="true"><span class="'+res.cls+'" style="width:'+pos+'%"></span></div>'+
'<p class="qz-sub">Typical range here for this job: <b>'+money(lo)+' to '+money(hi)+'</b>.</p><p>'+esc(res.p)+'</p>'+
'<a class="btn full qz-cta" href="#quote">'+esc(res.cta)+' (free) &rarr;</a>'+
'<p class="qz-fine">A rule of thumb from national price data adjusted for your state, not an appraisal. Storm demand, access and decking repairs can move a fair price.</p></div>';
out.innerHTML=h;var rr=out.getBoundingClientRect();if(rr.top<0||rr.top>window.innerHeight*0.6)out.scrollIntoView({behavior:'smooth',block:'start'});
ev(('qcheck:result '+res.k+' '+mat+' '+Math.round(sq)+'sq').slice(0,80));
var note='Quote check: $'+Math.round(price/1000)+'k '+Math.round(sq)+'sq '+mat+' '+res.k;
var full='Roof quote checker -> '+res.h+' | quote $'+Math.round(price)+' | '+Math.round(area)+' sq ft roof | '+mat+(over?' overlay':' tear-off')+(steep?' steep':'')+' | typical '+money(lo)+'-'+money(hi)+(z?' | ZIP '+z:'');
out.querySelector('.qz-cta').addEventListener('click',function(e){ev('qcheck:cta '+res.k);toQuote('replacement',note,full,e)})})}
root.querySelector('[data-q-go]').addEventListener('click',go);
root.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.tagName==='INPUT'&&e.target.type!=='checkbox'){e.preventDefault();go()}});
}

if(kind==='letter'){
var lo2=root.querySelector('.l-out'),st2=false;
root.addEventListener('focusin',function(){if(!st2){st2=true;ev('letter:start')}});
function v(id){return ($(id).value||'').trim()}
function make(){var cs=$('lc'),cause=cs.options[cs.selectedIndex].text.toLowerCase(),ck=cs.value,d=v('ld'),ds='[date of the storm]';
if(d){var p=d.split('-');ds=new Date(+p[0],+p[1]-1,+p[2]).toLocaleDateString('en-US',{year:'numeric',month:'long',day:'numeric'})}
var seen=[].slice.call(root.querySelectorAll('input[name=ls]:checked')).map(function(x){return x.value.toLowerCase()});
var nm=v('ln')||'[Your name]',ins=v('li')||'[Insurance company]',ad=v('la')||'[Property address]',pol=v('lp')||'[Policy number]',t=v('lt'),ph=v('lph'),em=v('le');
var today=new Date().toLocaleDateString('en-US',{year:'numeric',month:'long',day:'numeric'});
var L=today+'\n\n'+ins+'\nClaims Department\n\nRE: Notice of roof damage claim\nPolicyholder: '+nm+'\nPolicy number: '+pol+'\nProperty address: '+ad+'\nDate of loss: '+ds+'\n\nTo whom it may concern,\n\n'+
'I am writing to report damage to the roof of my property at '+ad+'. I believe the damage was caused by '+(ck==='other'?'a sudden storm event':cause)+' on or about '+ds+'.'+
(seen.length?' Since then I have noticed the following: '+seen.join('; ')+'.':'')+'\n\n'+
(t?'To prevent further damage, I have made temporary repairs ('+t+'). I have kept the receipts and photos and will provide them with my claim.\n\n':'')+
'Please open a claim under the policy above and assign an adjuster to inspect the roof. I would like to be present for the inspection and may have my roofing contractor attend as well. Please also send me a complete copy of my policy, including the declarations page, and confirm in writing the claim number, the adjuster\'s contact information and any deadlines I need to meet.\n\n'+
'I have dated photos of the damage and will share them, along with a written estimate, as part of the claim.\n\n'+
'You can reach me'+(ph?' at '+ph:'')+(ph&&em?' or':'')+(em?' by email at '+em:'')+(ph||em?'.':' at [phone] or [email].')+'\n\nThank you,\n\n'+nm;
var h='<div class="qz-res good"><p class="qz-tag">Your letter</p><label class="vh" for="ltx">Your claim letter</label><textarea id="ltx" class="ltx" rows="16">'+esc(L)+'</textarea>'+
'<div class="row"><div><button type="button" class="btn full" data-copy>Copy letter</button></div><div><button type="button" class="btn full ghost" data-print>Print</button></div></div>'+
'<h4>Before you send it</h4><p>Adjusters look for a roofer\'s dated photos and written estimate. A free inspection also tells you whether the damage is bigger than your deductible, before the claim goes on your record.</p>'+
'<a class="btn full qz-cta" href="#quote">Get a free roof damage inspection &rarr;</a>'+
'<p class="qz-fine">Send it by email or certified mail and keep a copy. General information, not legal advice.</p></div>';
lo2.innerHTML=h;lo2.scrollIntoView({behavior:'smooth',block:'start'});ev('letter:made '+ck);
lo2.querySelector('[data-copy]').onclick=function(){var ta=$('ltx'),b=this;ta.select();var ok=function(){b.textContent='Copied';ev('letter:copy')};
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(ta.value).then(ok,function(){document.execCommand('copy');ok()});else{document.execCommand('copy');ok()}};
lo2.querySelector('[data-print]').onclick=function(){var w=window.open('','_blank');if(!w)return;w.document.write('<pre style="font:15px/1.5 Georgia,serif;white-space:pre-wrap;max-width:680px;margin:40px auto">'+esc($('ltx').value)+'</pre>');w.document.close();w.focus();w.print();ev('letter:print')};
var need=(ck==='other'||ck==='ice')?'repair':'storm';
lo2.querySelector('.qz-cta').addEventListener('click',function(e){ev('letter:cta '+ck);toQuote(need,'Claim letter: '+ck+(d?' '+d:''),'Claim letter generator -> cause '+ck+(d?' on '+d:'')+(seen.length?' | noticed: '+seen.join('; '):'')+(t?' | temp repairs: '+t:''),e)})}
root.querySelector('[data-l-go]').addEventListener('click',make);
}
if(kind==='due'){
var D=null,out3=root.querySelector('.d-out'),st3=false,dc=$('dc'),help=root.querySelector('.dc-help'),NOW=new Date().getFullYear(),LBL={};
function cl3(a,b,c){try{if(window.RTcl)RTcl(a,b,c)}catch(e){}}
function load(cb){if(D)return cb(D);try{fetch('/assets/roofdue.json').then(function(r){return r.json()}).then(function(j){D=j;var o=[];for(var k in j){var l=j[k][0]+', '+j[k][1];LBL[l.toLowerCase()]=k;o.push('<option value="'+esc(l)+'">')}$('dcl').innerHTML=o.join('');cb(D)}).catch(function(){cb(null)})}catch(e){cb(null)}}
function key(){var v=(dc.value||'').trim().toLowerCase().replace(/\s+/g,' ');if(!v||!D)return null;if(LBL[v])return LBL[v];
var m=v.match(/^(.*?),?\s+([a-z]{2})$/);if(m){var k2=m[1].replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')+'-'+m[2];if(D[k2])return k2}
var hit=null,n=0;for(var l in LBL){if(l.indexOf(v)===0){hit=LBL[l];n++}}return n===1?hit:null}
root.addEventListener('focusin',function(){load(function(){});if(!st3){st3=true;ev('due:start');cl3('event','roofdue_started')}});
$('dr').onchange=function(){root.querySelector('.dry').hidden=$('dr').value!=='yes'};
var qc=(location.search.match(/[?&]c=([a-z0-9-]+)/)||[])[1];
if(qc)load(function(d){if(d&&d[qc]){dc.value=d[qc][0]+', '+d[qc][1];help.textContent='Homes in '+d[qc][0]+' have a median build year of '+d[qc][2]+'. Add your own if you know it.';help.hidden=false;ev('due:city '+qc);cl3('event','roofdue_from_city')}});
function yr(id){var v=+(($(id).value||'').replace(/\D/g,''));return v>=1700&&v<=NOW?v:0}
function go(){load(function(d){if(!d){out3.innerHTML='<p class="err">Couldn\'t load city data. Please try again.</p>';return}
var k=key();if(!k){out3.innerHTML='<p class="err">Pick your city from the list (city, state).</p>';dc.focus();return}
var c=d[k],city=c[0],yb=yr('dy'),usedMed=!yb;if(!yb)yb=c[2];
var rp=$('dr').value,ry=rp==='yes'?yr('dry'):0;if(rp==='yes'&&!ry){out3.innerHTML='<p class="err">Enter the year the roof was replaced, or pick &ldquo;Not sure&rdquo;.</p>';$('dry').focus();return}
var ms=$('dm'),mat=ms.value,base=+ms.options[ms.selectedIndex].getAttribute('data-life'),f=1,why=[];
if(c[4]===2){f*=0.85;why.push('frequent large hail (NOAA records)')}else if(c[4]===1){f*=0.93;why.push('above-average hail')}
if(c[5]&&mat!=='slate'){f*=0.9;why.push('a hot climate')}if(c[6]&&mat!=='slate'&&mat!=='tile'){f*=0.95;why.push('salt air near the coast')}
var life=Math.round(base*f),hage=NOW-yb,age=rp==='yes'?NOW-ry:hage,unk=rp==='ns'&&hage>=life*0.9;
var res,need='inspection';
if(unk)res={k:'unknown',cls:'mid',h:'Your roof has probably been replaced, but when?',p:'A home built in '+yb+' is about '+hage+' years old, longer than a roof like this typically lasts in '+city+' (about '+life+' years), so it has likely had at least one new roof. Its real age decides whether it\'s due. Check your purchase papers or your city\'s re-roof permit records, or have a roofer date it during a free inspection.',cta:'Get a free inspection to date my roof'};
else{var r=age/life,left=life-age;
if(r>=1){need='replacement';res={k:'due_now',cls:'low',h:'Your roof is due for replacement',p:'At about '+age+' years old, it\'s past the typical life of this roof in '+city+' (about '+life+' years). Older roofs leak, lose wind resistance and can make insurance harder to keep. Get a written replacement quote now, before a storm forces the timing.',cta:'Get a free roof replacement quote'}}
else if(r>=0.8){need='replacement';res={k:'due_soon',cls:'mid',h:'Your roof is due soon',p:'At about '+age+' years old, it has roughly '+left+' year'+(left===1?'':'s')+' left of a typical '+life+'-year life in '+city+'. This is the time to get it inspected and price a replacement, so you can plan the cost instead of reacting to a leak.',cta:'Get a free inspection and quote'}}
else if(r>=0.6)res={k:'plan_ahead',cls:'mid',h:'Start planning in the next few years',p:'At about '+age+' years old, it\'s past the halfway point of a typical '+life+'-year life in '+city+', with about '+left+' years to go. An inspection now catches small problems before they shorten that.',cta:'Get a free roof inspection'};
else res={k:'good',cls:'good',h:'Your roof should have years left',p:'At about '+age+' years old, it has roughly '+left+' years left of a typical '+life+'-year life in '+city+'. Have it checked after big storms, since hail and wind damage aren\'t always visible from the ground.',cta:'Get a free roof inspection'}}
var pos=unk?100:Math.max(3,Math.min(100,Math.round(age/life*100)));
var loc='In '+city+', the median home was built in '+c[2]+', and about '+c[3]+'% of homes were built before 1980, so most are on their second or third roof.'+(why.length?' Roofs here wear out faster because of '+why.join(' and ')+'.':'');
var h='<div class="qz-res '+res.cls+'"><p class="qz-tag">Your result</p><h3>'+esc(res.h)+'</h3>'+
(unk?'':'<p class="qz-big">About '+age+' years old</p><p class="qz-sub">Typical life of this roof in '+esc(city)+': <b>about '+life+' years</b>'+(usedMed&&rp!=='yes'?' (age from the city\'s median build year)':'')+'</p>')+
'<div class="qz-meter" aria-hidden="true"><span class="'+res.cls+'" style="width:'+pos+'%"></span></div>'+
'<p>'+esc(res.p)+'</p><p class="qz-sub">'+esc(loc)+'</p>'+
'<a class="btn full qz-cta" href="#quote">'+esc(res.cta)+' &rarr;</a>'+
'<p class="qz-fine">A rule of thumb from Census home-age data, NOAA storm records and typical material lifespans, not an inspection.</p></div>';
out3.innerHTML=h;var rr=out3.getBoundingClientRect();if(rr.top<0||rr.top>window.innerHeight*0.6)out3.scrollIntoView({behavior:'smooth',block:'start'});
ev(('due:result '+res.k+' '+mat+' '+(unk?'?':age)+'y '+k).slice(0,80));cl3('event','roofdue_result');cl3('event','roofdue_'+res.k);cl3('set','roofdue_verdict',res.k);
var note='Roof due check: '+(unk?'age unknown':age+'y')+' '+mat+' '+res.k;
var full='Is my roof due -> '+res.h+' | '+city+', '+c[1]+' | home built '+yb+(usedMed?' (city median)':'')+' | roof '+(rp==='yes'?'replaced '+ry:rp==='ns'?'not sure if replaced':'original')+' | '+mat+' | typical life here '+life+'y';
out3.querySelector('.qz-cta').addEventListener('click',function(e){ev('due:cta '+res.k);cl3('event','roofdue_to_quote');toQuote(need,note,full,e)})})}
root.querySelector('[data-d-go]').addEventListener('click',go);
root.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.tagName==='INPUT'){e.preventDefault();go()}});
}
})();
