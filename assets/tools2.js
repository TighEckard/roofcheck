/* Bedrock Roof lead tools: roof quote checker, roof damage claim letter generator and "is my roof due?" checker and roof help finder (tools/tools2.py).
   Everything stays in the browser; only a short summary is attached if the visitor asks for a roofer. */
(function(){
var root=document.querySelector('[data-tool]');if(!root)return;
var kind=root.getAttribute('data-tool'),ES=document.documentElement.lang==='es';
function T(a,b){return ES?b:a}
function $(id){return document.getElementById(id)}
function ev(n){try{if(window.RT&&RT.ev)RT.ev(n)}catch(e){}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function num(id){var v=($(id).value||'').replace(/[^0-9.]/g,'');return parseFloat(v)||0}
function money(x){return '$'+(Math.round(x/100)*100).toLocaleString('en-US')}
function toQuote(need,note,full,e){var f=document.getElementById('quote');try{sessionStorage.setItem('tool_ans',full.slice(0,600))}catch(x){}
if(!f){return}if(e)e.preventDefault();var fm=f.querySelector('form');
if(fm){var r=fm.querySelector('input[name=need][value="'+need+'"]');if(r)r.checked=true;var mm=fm.querySelector('input[name=m]');if(mm&&(!mm.value||mm.value===fm._an))mm.value=fm._an=note.slice(0,45);
var z=fm.querySelector('input[name=a]'),qz=$('qz');if(z&&qz&&!z.value&&/^\d{5}$/.test(qz.value))z.value=qz.value}
f.scrollIntoView({behavior:'smooth',block:'start'});var a=f.querySelector('input[name=a]');if(a)setTimeout(function(){a.focus({preventScroll:true})},500)}

if(kind==='qcheck'){
var C={};try{C=JSON.parse(root.querySelector('.t2-data').textContent)}catch(e){}
var ZR=(C.zr||'').split(','),P=null,out=root.querySelector('.q-out'),started=false;
function zst(z){var n=+z.slice(0,3),r=null;for(var i=0;i<ZR.length;i++){if(+ZR[i].slice(0,3)<=n)r=ZR[i].slice(3);else break}return r&&r!=='-'?r:null}
function prices(cb){if(P)return cb(P);try{fetch('/assets/prices.json').then(function(r){return r.json()}).then(function(j){P=j;cb(P)}).catch(function(){cb(null)})}catch(e){cb(null)}}
/* typical range for a job and where a price falls in it */
function band(price,area,add,over,steep,f){var lo=area*(4+add[0])*f+(steep?1000:0),hi=area*(11+add[1])*f+(steep?3000:0);if(over){lo*=0.8;hi*=0.85}
return {lo:lo,hi:hi,k:price<lo*0.8?'Low':price<=lo+(hi-lo)*0.4?'Fair':price<=hi?'Upper':price<=hi*1.25?'High':'Very high'}}
function sizeErr(sz,area){return !(sz>0)?T('Enter the roof size from your quote, or your home\'s living space.','Escriba el tamaño del techo que dice la cotización, o los pies cuadrados de su casa.'):area<200||area>60000?T('That roof size looks off. Check the number and the unit.','Ese tamaño de techo no parece correcto. Revise el número y la unidad.'):''}
function areaOf(sz){var u=qu.value;return u==='sq'?sz*100:(u==='house'?sz/(num('qt')||1)*1.1*1.118:sz)}
function fail(m,id){out.innerHTML='<p class="err">'+m+'</p>';if(id)$(id).focus()}
var qu=$('qu');qu.onchange=function(){root.querySelector('.qst').hidden=qu.value!=='house'};
root.addEventListener('focusin',function(){if(!started){started=true;ev('qcheck:start')}});
function go(){var price=num('qp'),sz=num('qs'),mt=$('qm'),add=mt.value.split(',').map(parseFloat),
mat=mt.options[mt.selectedIndex].getAttribute('data-k'),over=$('qj').value==='over',steep=$('qx').checked,z=($('qz').value||'').replace(/\D/g,''),area=areaOf(sz),bad;
if(!(price>=300))return fail(T('Enter the total price on your quote.','Escriba el precio total de su cotización.'),'qp');
if((bad=sizeErr(sz,area)))return fail(bad,'qs');
prices(function(p){var s=z.length===5?zst(z):null,f=1,sn=T('the U.S.','EE. UU.');if(p&&s&&p[s]){f=p[s][1]/9500;sn=p[s][0]}
var bd=band(price,area,add,over,steep,f),lo=bd.lo,hi=bd.hi,res;
var en=T('for ','en ');
if(bd.k==='Low')res={k:'Low',cls:'mid',h:T('Lower than typical','Más baja de lo normal')+' '+en+sn,p:T('That can be a good deal, but quotes this low often leave out tear-off, new underlayment, flashing, permits or decking repairs, or come from an uninsured crew. Make sure the full scope is in writing, and compare it with a second quote.','Puede ser una buena oferta, pero las cotizaciones así de bajas muchas veces no incluyen quitar el techo viejo, la membrana nueva, los tapajuntas, el permiso o el cambio de madera podrida, o vienen de una cuadrilla sin seguro. Pida que todo el trabajo quede por escrito y compárela con una segunda cotización.'),cta:T('Get a second quote to compare','Pida una segunda cotización para comparar')};
else if(bd.k==='Fair')res={k:'Fair',cls:'good',h:T('Looks fair','Parece justa')+' '+en+sn,p:T('Your quote sits in the low to middle part of the typical range for this roof. Before you sign, check that it itemizes tear-off, underlayment, flashing, ventilation, decking and warranty, so there are no surprise charges later.','Su cotización está en la parte baja o media del rango normal para este techo. Antes de firmar, revise que detalle por separado quitar el techo viejo, la membrana, los tapajuntas, la ventilación, la madera y la garantía, para que no haya cobros sorpresa después.'),cta:T('Get a second quote to be sure','Pida una segunda cotización para estar seguro')};
else if(bd.k==='Upper')res={k:'Upper',cls:'mid',h:T('On the high side of normal','En la parte alta de lo normal')+' '+en+sn,p:T('Your quote is within the typical range but toward the top. That can be justified by premium shingles, a long workmanship warranty, a complicated roof or decking work. If it isn\'t itemized, ask why, and get a second quote for the same scope.','Su cotización está dentro del rango normal, pero cerca del tope. Eso se puede justificar por tejas de mejor calidad, una garantía de mano de obra larga, un techo complicado o cambio de madera. Si no viene detallada, pregunte por qué y pida una segunda cotización por el mismo trabajo.'),cta:T('Get a second quote to compare','Pida una segunda cotización para comparar')};
else if(bd.k==='High')res={k:'High',cls:'low',h:T('Higher than typical','Más alta de lo normal')+' '+en+sn,p:T('Your quote is above the usual range for a roof this size and material. Ask the roofer to itemize it, and get at least one more written quote for the same scope before you sign. Prices also run high right after big storms.','Su cotización está por encima del rango normal para un techo de este tamaño y material. Pídale al techero que la detalle y consiga al menos otra cotización por escrito por el mismo trabajo antes de firmar. Los precios también suben justo después de las tormentas grandes.'),cta:T('Get a second quote before you sign','Pida otra cotización antes de firmar')};
else res={k:'Very high',cls:'low',h:T('Much higher than typical','Mucho más alta de lo normal')+' '+en+sn,p:T('This is well above what roofs like yours usually cost. It may include work that isn\'t on other quotes, but don\'t sign until you\'ve seen a second written quote for the same scope.','Está muy por encima de lo que suele costar un techo como el suyo. Puede incluir trabajo que otras cotizaciones no tienen, pero no firme hasta ver una segunda cotización por escrito por el mismo trabajo.'),cta:T('Get a second quote before you sign','Pida otra cotización antes de firmar')};
var sq=area/100,pos=Math.max(2,Math.min(98,Math.round((price-lo*0.8)/(hi*1.25-lo*0.8)*100)));
var h='<div class="qz-res '+res.cls+'"><p class="qz-tag">'+T('Your result','Su resultado')+'</p><h3>'+esc(res.h)+'</h3>'+
'<p class="qz-big">'+money(price)+'</p><p class="qz-sub">'+T('is about <b>','son unos <b>')+'$'+Math.round(price/sq).toLocaleString('en-US')+T(' per square</b> ($',' por square</b> ($')+(price/area).toFixed(2)+T(' per sq ft) for about ',' por pie cuadrado) para unos ')+Math.round(area).toLocaleString('en-US')+T(' sq ft of roof.',' pies cuadrados de techo.')+'</p>'+
'<div class="qz-meter q-scale" aria-hidden="true"><span class="'+res.cls+'" style="width:'+pos+'%"></span></div>'+
'<p class="qz-sub">'+T('Typical range here for this job: <b>','Rango normal para este trabajo en su zona: <b>')+money(lo)+T(' to ',' a ')+money(hi)+'</b>.</p><p>'+esc(res.p)+'</p>'+
'<a class="btn full qz-cta" href="#quote">'+esc(res.cta)+T(' (free) &rarr;',' (gratis) &rarr;')+'</a>'+
'<p class="qz-fine">'+T('A rule of thumb from national price data adjusted for your state, not an appraisal. Storm demand, access and decking repairs can move a fair price.','Es una regla general basada en precios nacionales ajustados a su estado, no un avalúo. La demanda después de una tormenta, el acceso y el cambio de madera pueden mover un precio justo.')+'</p></div>';
out.innerHTML=h;var rr=out.getBoundingClientRect();if(rr.top<0||rr.top>window.innerHeight*0.6)out.scrollIntoView({behavior:'smooth',block:'start'});
ev(('qcheck:result '+res.k+' '+mat+' '+Math.round(sq)+'sq').slice(0,80));
var note='Quote check: $'+Math.round(price/1000)+'k '+Math.round(sq)+'sq '+mat+' '+res.k;
var full=(ES?'[Spanish speaker] ':'')+'Roof quote checker -> '+res.h+' | quote $'+Math.round(price)+' | '+Math.round(area)+' sq ft roof | '+mat+(over?' overlay':' tear-off')+(steep?' steep':'')+' | typical '+money(lo)+'-'+money(hi)+(z?' | ZIP '+z:'');
out.querySelector('.qz-cta').addEventListener('click',function(e){ev('qcheck:cta '+res.k);toQuote('replacement',note,full,e)})})}
root.querySelector('[data-q-go]').addEventListener('click',go);
root.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.tagName==='INPUT'&&e.target.type!=='checkbox'){e.preventDefault();if(cmp)compare();else go()}});

/* Compare my bids: bid 1 is the main form, bids 2 and 3 are extra cards. English page only (needs the .bc markup). */
var cmp=false,bc=root.querySelector('.bc'),addB=root.querySelector('[data-b-add]'),goB=root.querySelector('[data-b-go]');
var ITEMS={permit:['the permit','Is the permit included in this price, and who pulls it?'],under:['new underlayment','What underlayment will you use, and is it new across the whole roof?'],
flash:['new flashing','Will you replace the flashing around chimneys, walls and vents, or reuse the old pieces?'],deck:['a price for bad decking','What do you charge per sheet if you find rotten decking?'],
warr:['a written workmanship warranty','How many years is your workmanship warranty, and can I have it in writing?']},IK=Object.keys(ITEMS);
var VL={Low:['Below typical','mid'],Fair:['Fair','good'],Upper:['High side','mid'],High:['Above typical','low'],'Very high':['Far above typical','low']};
var ROWL={permit:'Permit',under:'New underlayment',flash:'New flashing',deck:'Decking price per sheet',warr:'Written workmanship warranty'};
function cards(){return [].slice.call(root.querySelectorAll('.bc-bid'))}
function mode(){var open=cards().filter(function(c){return !c.hidden}).length;cmp=open>0;bc.hidden=!cmp;goB.hidden=!cmp;root.querySelector('[data-q-go]').hidden=cmp;
addB.hidden=open===2;addB.textContent=cmp?'+ Add a third bid':'Have another bid? Compare up to 3 side by side';out.innerHTML=''}
function addBid(focus){var c=cards().filter(function(x){return x.hidden})[0];if(!c)return;if(!cmp)ev('bidcompare:start');c.hidden=false;
var n=c.getAttribute('data-bid');$('b'+n+'m').value=$('qm').value;$('b'+n+'j').value=$('qj').value;mode();if(focus)(num('qp')?$('b'+n+'p'):$('qp')).focus()}
function join(a){return a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1]}
function readBid(n){var m=$(n===1?'qm':'b'+n+'m'),o=m.options[m.selectedIndex],has={};
[].forEach.call(root.querySelectorAll('input[name=b'+n+'c]:checked'),function(x){has[x.value]=1});
return {n:n,price:num(n===1?'qp':'b'+n+'p'),add:m.value.split(',').map(parseFloat),mat:o.getAttribute('data-k'),matT:o.text,over:$(n===1?'qj':'b'+n+'j').value==='over',has:has,miss:IK.filter(function(k){return !has[k]})}}
function headline(B){var s=B.slice().sort(function(a,b){return a.price-b.price}),c=s[0],top=s[s.length-1],gap=top.price-c.price,mats=B.some(function(b){return b.mat!==c.mat}),jobs=B.some(function(b){return b.over!==c.over});
var only=c.miss.filter(function(k){return B.some(function(b){return b.has[k]})}),ref=s.slice(1).sort(function(a,b){var n=function(x){return only.filter(function(k){return x.has[k]}).length};return n(b)-n(a)})[0],names=function(a){return join(a.map(function(k){return ITEMS[k][0]}))},r;
if(mats||jobs)r={c:'mid',h:'These bids aren\'t for the same roof',p:'They differ on '+(mats&&jobs?'the material and the type of job':mats?'the material':'tear-off versus a new layer on top')+', so don\'t compare the totals directly. Each price below is judged against its own material and job. Ask the roofers to price the same work.'};
else if(gap<c.price*0.01){var full=B.slice().sort(function(a,b){return a.miss.length-b.miss.length}),tie=full[0].miss.length===full[1].miss.length;
r={c:'mid',h:'Almost the same price, so look at what\'s included',p:tie?'The bids spell out the same number of items. Use the questions below to separate them.':'Bid '+full[0].n+' spells out the most. Ask the others about what theirs leave out.'}}
else if(only.length)r={c:'mid',h:'The lowest bid leaves things out',p:'Bid '+c.n+' is '+money(ref.price-c.price)+' less than bid '+ref.n+', but it doesn\'t mention '+names(only)+'. Get that in writing before you count the savings.'};
else if(c.k==='Low')r={c:'mid',h:'Bid '+c.n+' is lowest, and unusually low',p:'It\'s '+money(gap)+' less than bid '+top.n+' and well below the typical range for this roof. Ask what isn\'t included before you sign.'};
else if(!c.miss.length)r={c:'good',h:'Bid '+c.n+' looks strongest on paper',p:'It has the lowest price and spells out all five items. Before you sign, check the roofer\'s license, insurance and references.'};
else r={c:'mid',h:'Bid '+c.n+' is lowest, but there are gaps to fill',p:'It\'s '+money(gap)+' less than bid '+top.n+'. None of your bids mention '+names(c.miss)+', so ask about '+(c.miss.length>1?'those':'that')+' first.'};
if(B.every(function(b){return b.k==='High'||b.k==='Very high'}))r.p+=' All of these prices are above the typical range, so one more written quote is worth getting.';
return r}
function questions(b){var q=b.miss.map(function(k){return ITEMS[k][1]});if(b.over)q.unshift('How many layers are on the roof now, and how will you check the decking before covering it?');
if(b.k==='Low')q.unshift('This price is well below typical. What isn\'t included?');if(b.k==='High'||b.k==='Very high')q.unshift('Can you itemize the price so I can see what\'s driving it?');
q.push('Can you send me your license number, if one is required here, and proof of insurance?');return q}
function compare(){var B=[1].concat(cards().filter(function(c){return !c.hidden}).map(function(c){return +c.getAttribute('data-bid')})).map(readBid),sz=num('qs'),area=areaOf(sz),steep=$('qx').checked,z=($('qz').value||'').replace(/\D/g,''),bad;
for(var i=0;i<B.length;i++)if(!(B[i].price>=300))return fail('Enter the total price on bid '+B[i].n+'.',B[i].n===1?'qp':'b'+B[i].n+'p');
if((bad=sizeErr(sz,area)))return fail(bad,'qs');
prices(function(p){var s=z.length===5?zst(z):null,f=1,sn='the U.S.';if(p&&s&&p[s]){f=p[s][1]/9500;sn=p[s][0]}
B.forEach(function(b){var d=band(b.price,area,b.add,b.over,steep,f);b.k=d.k;b.lo=d.lo;b.hi=d.hi});
var r=headline(B),sol=$('bsol').checked,sq=area/100;
function row(t,fn){return '<tr><th scope="row">'+t+'</th>'+B.map(function(b){return '<td>'+fn(b)+'</td>'}).join('')+'</tr>'}
var h='<div class="qz-res '+r.c+'"><p class="qz-tag">Your bids compared</p><h3>'+esc(r.h)+'</h3><p>'+esc(r.p)+'</p>'+
'<div class="bc-wrap"><table class="bc-t"><thead><tr><td></td>'+B.map(function(b){return '<th scope="col">Bid '+b.n+'</th>'}).join('')+'</tr></thead><tbody>'+
row('Price',function(b){return '<b>$'+Math.round(b.price).toLocaleString('en-US')+'</b>'})+row('Per square',function(b){return '$'+Math.round(b.price/sq).toLocaleString('en-US')})+
row('Compared with typical prices in '+esc(sn),function(b){return '<span class="hf-b '+VL[b.k][1]+'">'+VL[b.k][0]+'</span>'})+row('Typical range',function(b){return money(b.lo)+' to '+money(b.hi)})+
row('Material',function(b){return esc(b.matT)})+row('Old roof',function(b){return b.over?'Stays on':'Torn off'})+
IK.map(function(k){return row(ROWL[k],function(b){return b.has[k]?'<span class="bc-y">Yes</span>':'<span class="bc-n">Not listed</span>'})}).join('')+'</tbody></table></div>'+
'<h4>What to ask each roofer</h4>'+B.map(function(b){return '<div class="bc-q"><p><b>Bid '+b.n+'</b> <button type="button" class="lnk" data-copy="'+b.n+'">Copy questions</button></p><ul>'+questions(b).map(function(q){return '<li>'+esc(q)+'</li>'}).join('')+'</ul></div>'}).join('')+
(sol?'<p><b>Planning solar?</b> Have the roof done first if it\'s near the end of its life, and tell each roofer panels are coming. See <a href="/replace-roof-before-solar/">replacing a roof before solar</a>.</p>':'')+
'<a class="btn full qz-cta" href="#quote">Get one more free quote &rarr;</a>'+
'<p class="qz-fine">A rule of thumb from national price data adjusted for your state, not an appraisal. &ldquo;Not listed&rdquo; means you didn\'t tick it, not that the roofer won\'t do it.</p></div>';
out.innerHTML=h;out.scrollIntoView({behavior:'smooth',block:'start'});ev('bidcompare:result '+B.length+' '+B.map(function(b){return b.k}).join('/'));
[].forEach.call(document.querySelectorAll('form[data-form]'),function(fm){fm._bc=1}); /* read by the submit handler in site.js */
[].forEach.call(out.querySelectorAll('[data-copy]'),function(btn){btn.addEventListener('click',function(){var b=B.filter(function(x){return x.n===+btn.getAttribute('data-copy')})[0],t='A few questions about your roofing bid:\n'+questions(b).map(function(q){return '- '+q}).join('\n');
var ok=function(){btn.textContent='Copied';ev('bidcompare:copy')},old=function(){var ta=document.createElement('textarea');ta.value=t;ta.style.position='fixed';ta.style.opacity=0;document.body.appendChild(ta);ta.select();var done=document.execCommand('copy');ta.remove();if(done)ok();else btn.textContent='Press and hold to copy'};
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,old);else old()})});
var note='Has '+B.length+' bids: '+B.map(function(b){return b.price>=1e5?'$'+Math.round(b.price/1000)+'k':'$'+Math.round(b.price).toLocaleString('en-US')}).join(', ');
var full='Compared '+B.length+' bids | '+Math.round(area)+' sq ft roof'+(steep?' steep':'')+(z?' | ZIP '+z:'')+(sol?' | planning solar':'')+B.map(function(b){return ' | Bid '+b.n+': $'+Math.round(b.price)+' '+b.mat+(b.over?' overlay':' tear-off')+', '+b.k+(b.miss.length?', not listed: '+b.miss.join('/'):', lists everything')}).join('');
out.querySelector('.qz-cta').addEventListener('click',function(e){ev('bidcompare:to_quote '+B.length);
var fm=document.querySelector('#quote form[data-form]'),c=fm&&fm.elements.sol;if(c){if(sol){if(!c.checked)c._auto=1;c.checked=true}else if(c._auto){c.checked=false;c._auto=0}}
toQuote('replacement',note,full,e)})})}
if(bc){addB.addEventListener('click',function(){addBid(true)});goB.addEventListener('click',compare);
cards().forEach(function(c){c.querySelector('[data-b-rm]').addEventListener('click',function(){[].forEach.call(c.querySelectorAll('input'),function(x){if(x.type==='checkbox')x.checked=false;else x.value=''});c.hidden=true;mode();addB.focus()})});
var hash=function(){if(location.hash==='#compare'){if(!cmp)addBid(false);root.scrollIntoView({block:'start'})}};document.addEventListener('DOMContentLoaded',hash);window.addEventListener('hashchange',hash)}
}

if(kind==='letter'){
var lo2=root.querySelector('.l-out'),st2=false;
root.addEventListener('focusin',function(){if(!st2){st2=true;ev('letter:start')}});
function v(id){return ($(id).value||'').trim()}
function fd(d,loc){var p=d.split('-');return new Date(+p[0],+p[1]-1,+p[2]).toLocaleDateString(loc,{year:'numeric',month:'long',day:'numeric'})}
function make(){var cs=$('lc'),op=cs.options[cs.selectedIndex],cause=(op.getAttribute('data-en')||op.text).toLowerCase(),causeEs=op.text.toLowerCase(),ck=cs.value,d=v('ld'),ds='[date of the storm]',dsE='[fecha de la tormenta]';
if(d){ds=fd(d,'en-US');dsE=fd(d,'es-US')}
var box=[].slice.call(root.querySelectorAll('input[name=ls]:checked')),seen=box.map(function(x){return x.value.toLowerCase()}),seenEs=box.map(function(x){return (x.getAttribute('data-es')||x.value).toLowerCase()});
var nm=v('ln')||'[Your name]',ins=v('li')||'[Insurance company]',ad=v('la')||'[Property address]',pol=v('lp')||'[Policy number]',t=v('lt'),ph=v('lph'),em=v('le');
var today=new Date().toLocaleDateString('en-US',{year:'numeric',month:'long',day:'numeric'});
var L=today+'\n\n'+ins+'\nClaims Department\n\nRE: Notice of roof damage claim\nPolicyholder: '+nm+'\nPolicy number: '+pol+'\nProperty address: '+ad+'\nDate of loss: '+ds+'\n\nTo whom it may concern,\n\n'+
'I am writing to report damage to the roof of my property at '+ad+'. I believe the damage was caused by '+(ck==='other'?'a sudden storm event':cause)+' on or about '+ds+'.'+
(seen.length?' Since then I have noticed the following: '+seen.join('; ')+'.':'')+'\n\n'+
(t?'To prevent further damage, I have made temporary repairs ('+t+'). I have kept the receipts and photos and will provide them with my claim.\n\n':'')+
'Please open a claim under the policy above and assign an adjuster to inspect the roof. I would like to be present for the inspection and may have my roofing contractor attend as well. Please also send me a complete copy of my policy, including the declarations page, and confirm in writing the claim number, the adjuster\'s contact information and any deadlines I need to meet.\n\n'+
'I have dated photos of the damage and will share them, along with a written estimate, as part of the claim.\n\n'+
(ES?'My preferred language is Spanish. If possible, please assign a Spanish-speaking adjuster or provide an interpreter.\n\n':'')+
'You can reach me'+(ph?' at '+ph:'')+(ph&&em?' or':'')+(em?' by email at '+em:'')+(ph||em?'.':' at [phone] or [email].')+'\n\nThank you,\n\n'+nm;
var LE='';if(ES){var nmE=v('ln')||'[Su nombre]',insE=v('li')||'[Compañía de seguros]',adE=v('la')||'[Dirección de la propiedad]',polE=v('lp')||'[Número de póliza]',todayE=new Date().toLocaleDateString('es-US',{year:'numeric',month:'long',day:'numeric'});
LE=todayE+'\n\n'+insE+'\nDepartamento de reclamos\n\nAsunto: Aviso de reclamo por daños en el techo\nAsegurado: '+nmE+'\nNúmero de póliza: '+polE+'\nDirección de la propiedad: '+adE+'\nFecha del daño: '+dsE+'\n\nA quien corresponda:\n\n'+
'Le escribo para reportar daños en el techo de mi propiedad en '+adE+'. Creo que los daños fueron causados por '+(ck==='other'?'un evento repentino de tormenta':causeEs)+' alrededor del '+dsE+'.'+
(seenEs.length?' Desde entonces he notado lo siguiente: '+seenEs.join('; ')+'.':'')+'\n\n'+
(t?'Para evitar más daños, hice reparaciones temporales ('+t+'). Guardé los recibos y las fotos y los entregaré con mi reclamo.\n\n':'')+
'Por favor abran un reclamo bajo la póliza indicada y asignen un ajustador para inspeccionar el techo. Quisiera estar presente en la inspección y es posible que mi contratista de techos también asista. Por favor envíenme una copia completa de mi póliza, incluida la página de declaraciones, y confirmen por escrito el número de reclamo, los datos de contacto del ajustador y cualquier plazo que deba cumplir.\n\n'+
'Tengo fotos fechadas de los daños y las compartiré, junto con un estimado por escrito, como parte del reclamo.\n\n'+
'Mi idioma preferido es el español. Si es posible, por favor asignen un ajustador que hable español o un intérprete.\n\n'+
'Pueden comunicarse conmigo'+(ph?' al '+ph:'')+(ph&&em?' o':'')+(em?' por correo electrónico a '+em:'')+(ph||em?'.':' al [teléfono] o [correo].')+'\n\nGracias,\n\n'+nmE}
var h='<div class="qz-res good"><p class="qz-tag">'+T('Your letter','Su carta')+'</p>'+
(ES?'<p class="qz-sub">La carta está en inglés porque casi todas las aseguradoras de EE. UU. tramitan los reclamos en inglés. La carta también pide un ajustador que hable español. Abajo puede leer lo que dice en español.</p>':'')+
'<label class="vh" for="ltx">'+T('Your claim letter','Su carta de reclamo')+'</label><textarea id="ltx" class="ltx" rows="16">'+esc(L)+'</textarea>'+
'<div class="row"><div><button type="button" class="btn full" data-copy>'+T('Copy letter','Copiar carta')+'</button></div><div><button type="button" class="btn full ghost" data-print>'+T('Print','Imprimir')+'</button></div></div>'+
(ES?'<details class="les"><summary>Ver la carta en español</summary><label class="vh" for="ltxe">Su carta en español</label><textarea id="ltxe" class="ltx" rows="16">'+esc(LE)+'</textarea></details>':'')+
'<h4>'+T('Before you send it','Antes de enviarla')+'</h4><p>'+T('Adjusters look for a roofer\'s dated photos and written estimate. A free inspection also tells you whether the damage is bigger than your deductible, before the claim goes on your record.','Los ajustadores buscan fotos fechadas y un estimado por escrito de un techero. Una inspección gratis también le dice si el daño es mayor que su deducible, antes de que el reclamo quede en su historial.')+'</p>'+
'<a class="btn full qz-cta" href="#quote">'+T('Get a free roof damage inspection','Pida una inspección gratis de los daños')+' &rarr;</a>'+
'<p class="qz-fine">'+T('Send it by email or certified mail and keep a copy. General information, not legal advice.','Envíela por correo electrónico o por correo certificado y guarde una copia. Información general, no es asesoría legal.')+'</p></div>';
lo2.innerHTML=h;lo2.scrollIntoView({behavior:'smooth',block:'start'});ev('letter:made '+ck);
lo2.querySelector('[data-copy]').onclick=function(){var ta=$('ltx'),b=this;ta.select();var ok=function(){b.textContent=T('Copied','Copiada');ev('letter:copy')};
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(ta.value).then(ok,function(){document.execCommand('copy');ok()});else{document.execCommand('copy');ok()}};
lo2.querySelector('[data-print]').onclick=function(){var w=window.open('','_blank');if(!w)return;w.document.write('<pre style="font:15px/1.5 Georgia,serif;white-space:pre-wrap;max-width:680px;margin:40px auto">'+esc($('ltx').value)+'</pre>');w.document.close();w.focus();w.print();ev('letter:print')};
var need=(ck==='other'||ck==='ice')?'repair':'storm';
lo2.querySelector('.qz-cta').addEventListener('click',function(e){ev('letter:cta '+ck);toQuote(need,(ES?'Carta de reclamo: ':'Claim letter: ')+ck+(d?' '+d:''),(ES?'[Spanish speaker] ':'')+'Claim letter generator -> cause '+ck+(d?' on '+d:'')+(seen.length?' | noticed: '+seen.join('; '):'')+(t?' | temp repairs: '+t:''),e)})}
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
if(kind==='help'){
var H={};try{H=JSON.parse(root.querySelector('.t2-data').textContent)}catch(e){}
var out4=root.querySelector('.h-out'),st4=false,hd=$('hd'),hx=$('hx');
function cl4(a,b,c){try{if(window.RTcl)RTcl(a,b,c)}catch(e){}}
root.addEventListener('focusin',function(){if(!st4){st4=true;ev('help:start');cl4('event','help_started')}});
hd.onchange=function(){hx.disabled=hd.value==='no'};
var qs=(location.search.match(/[?&]s=([A-Z]{2})/)||[])[1];if(qs&&H.st&&H.st[qs]){$('hs').value=qs;ev('help:from_state '+qs)}
var X=' rel="nofollow noopener" target="_blank"';
function L(u,t){return '<a href="'+u+'"'+(u.charAt(0)==='/'?'':X)+'>'+t+'</a>'}
function go(){var s=$('hs').value,o=$('ho').value,a=$('ha').value,inc=$('hi').value,r=$('hr').value,d=hd.value,x=hd.value==='no'?'no':hx.value,p=$('hp').value;
if(!s){out4.innerHTML='<p class="err">Choose your state.</p>';$('hs').focus();return}
var sn=H.st[s]||s,own=o!=='renter',live=o==='own',low=inc==='vlow'||inc==='low'||inc==='ns',R=[];
function add(k,tier,t,txt,links){R.push({k:k,tier:tier,t:t,x:txt,l:links})}
if(d!=='no')add('insurance',d==='yes'?1:2,'Homeowners insurance claim',(d==='yes'?'Storm damage is usually covered':'If a storm caused it, it may be covered')+' by homeowners insurance, minus your deductible. Take dated photos, cover any openings, and file before you sign a repair contract. A roofer\'s written damage report helps the adjuster.',L('/roof-insurance-claim/','How a roof claim works')+' &middot; '+L('/roof-insurance-claim-letter/','Write your claim letter free'));
if(d!=='no'&&x!=='no'&&live){add('fema',x==='yes'?1:2,'FEMA disaster assistance','After a presidentially declared disaster, FEMA\'s Individuals and Households Program can pay for home repairs that insurance doesn\'t cover.'+(x==='ns'?' Check whether your county is included first.':''),L('https://www.disasterassistance.gov/','DisasterAssistance.gov')+' &middot; FEMA Helpline 800-621-3362');
add('sba',x==='yes'?1:2,'SBA disaster home loan','Homeowners in a declared disaster area can borrow up to $500,000 to repair their primary home, at low fixed rates (as low as 3% in recent disasters) for up to 30 years. You don\'t have to wait for your insurance settlement to apply.',L('https://legacy.sba.gov/article/2025/11/21/dont-wait-insurance-settlement-apply-low-interest-sba-loans','SBA disaster loans'))}
var sp=H.p&&H.p[s];
if(sp&&own){add('state_'+s,live?1:2,sp[0]+' ('+sn+')',sp[0]+' offers '+sp[1]+', for '+sp[2]+'.'+(live?'':' Most state roof grants require that you live in the home, so check the rules for rentals.')+' Apply before you sign a roofing contract.',L(sp[3],'Rules, amounts and how to apply in '+sn))}
if(live&&(inc==='vlow'||inc==='ns')&&r!=='city'){var gr=a==='62';
add('usda504',inc==='vlow'&&r==='rural'?1:2,'USDA Section 504 home repair '+(gr?'grant and loan':'loan'),(gr?'Because you\'re 62 or older, you may qualify for a grant of up to $10,000, plus a 1% loan of up to $40,000 (up to $50,000 combined). ':'You may qualify for a loan of up to $40,000 at a fixed 1% for 20 years. Grants of up to $10,000 are for owners 62 and older. ')+'It\'s for very-low-income homeowners in eligible rural areas, and a failing roof is a common reason to apply.'+(r==='ns'||inc==='ns'?' Check your address and county income limit on the USDA site.':''),L('https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-repair-loans-grants','USDA Rural Development'))}
if(live&&low){add('local',2,'Local home repair programs','Many cities, counties and states use federal HOME and CDBG money for owner-occupied repair programs, often grants or deferred loans for households at or below 80% of area median income. Call your city or county housing or community development office and ask about emergency or roof repair help'+(a==='62'?'. As a senior, also ask your area agency on aging (Eldercare Locator: 800-677-1116).':'.'),L('https://www.everycrsreport.com/files/2026-01-30_R48544_b6d9c1009405013c3a8be3982b45caf8a7bc2d52.html','Federal home repair programs (CRS)'));
add('wap',3,'Weatherization Assistance','For households up to 200% of the federal poverty level. It mainly pays for insulation and air sealing, not roofs, but ask your local provider what repairs they can do.',L('https://www.energy.gov/scep/wap/how-apply-weatherization-assistance','How to apply (Energy.gov)'))}
if(own){add('title1',3,'FHA Title I home improvement loan','Up to $25,000 for a single-family home, with no income limit, through FHA-approved lenders. Loans over $7,500 are secured by your home.',L('https://www.everycrsreport.com/files/2026-01-30_R48544_b6d9c1009405013c3a8be3982b45caf8a7bc2d52.html','Program details (CRS)'));
add('finance',3,'Roofer financing or a home equity line','Many roofers offer payment plans. Compare the APR and total cost with a home equity line from your bank or credit union.',L('/roof-financing/','Roof financing options'))}
if(!own)add('landlord',1,'Ask your landlord','In most places the landlord is responsible for keeping the roof watertight. Report leaks in writing with photos and keep a copy. Your local housing or code enforcement office can help if repairs don\'t happen.','');
R.sort(function(a,b){return a.tier-b.tier});
var keys=R.map(function(z){return z.k}),n1=R.filter(function(z){return z.tier===1}).length;
var need=d==='yes'?'storm':(p==='leak'?'repair':'replacement'),cta=!own?'Get a free roof inspection':(d==='yes'?'Get a free storm damage inspection':'Get the free written estimate programs ask for');
var lab={1:'Strong match',2:'Worth checking',3:'Also an option'},cls={1:'good',2:'mid',3:''};
var h='<div class="qz-res good"><p class="qz-tag">Your roof help in '+esc(sn)+'</p><h3>'+R.length+' option'+(R.length===1?'':'s')+' to look at'+(n1?', '+n1+' strong match'+(n1===1?'':'es'):'')+'</h3>'+
(p==='leak'?'<p><b>Leaking now?</b> Cover it first so the damage doesn\'t spread: '+L('/emergency-roof-tarp/','emergency roof tarping')+'. Most programs and insurers expect you to prevent further damage.</p>':'')+
'<ol class="hf-list">'+R.map(function(z){return '<li><p class="hf-t"><b>'+esc(z.t)+'</b> <span class="hf-b '+cls[z.tier]+'">'+lab[z.tier]+'</span></p><p>'+esc(z.x)+'</p>'+(z.l?'<p class="hf-l">'+z.l+'</p>':'')+'</li>'}).join('')+'</ol>'+
(own?'<h4>Your next step</h4><p>Almost every program, lender and insurer asks for a written roofer\'s estimate. Get one free, with no obligation, from an independent roofer serving your ZIP code.</p>':'')+
'<a class="btn full qz-cta" href="#quote">'+esc(cta)+' &rarr;</a>'+
'<p class="qz-fine">General information from official program pages, not a promise of eligibility. Rules and funding change; confirm on each official site before you sign a contract.</p></div>';
out4.innerHTML=h;var rr=out4.getBoundingClientRect();if(rr.top<0||rr.top>window.innerHeight*0.6)out4.scrollIntoView({behavior:'smooth',block:'start'});
ev(('help:result '+s+' '+o+' '+keys.join(',')).slice(0,80));cl4('event','help_result');cl4('set','help_state',s);
var note=('Help finder: '+keys.slice(0,4).join(',')).slice(0,45);
var full='Roof help finder -> '+sn+' | '+o+' | age '+(a==='62'?'62+':'under 62')+' | income '+inc+' | area '+r+' | storm '+d+(d!=='no'?' (declared '+x+')':'')+' | need '+p+' | options: '+R.map(function(z){return z.t}).join('; ');
out4.querySelector('.qz-cta').addEventListener('click',function(e){ev('help:cta '+need);cl4('event','help_to_quote');toQuote(need,note,full,e)})}
root.querySelector('[data-h-go]').addEventListener('click',go);
}
})();
