/* Solar-ready roof check (tools/solarcheck.py). Answers stay in the browser until the visitor sends the page's quote form. */
(function(){
var d=document,root=d.querySelector('[data-solarcheck]');if(!root)return;
var body=root.querySelector('.qz-body'),place=root.getAttribute('data-place'),fix=root.getAttribute('data-biz'),a={},step=0,started=false;
var Q={
type:{q:'Is this for a home or a business?',o:[['home','Home','Home'],['biz','Business or commercial building','Biz']]},
size:{q:'About how big is the roof?',o:[['s','Under 20,000 sq ft','<20k sf'],['l1','20,000 to 50,000 sq ft','20-50k sf'],['l2','50,000 to 100,000 sq ft','50-100k sf'],['l3','Over 100,000 sq ft','100k+ sf'],['u','Not sure','size ?']]},
age:{q:'How old is the roof?',o:[['a','10 years or less','0-10 yrs'],['b','11 to 15 years','11-15 yrs'],['c','16 to 20 years','16-20 yrs'],['d','More than 20 years','20+ yrs'],['u','Not sure','age ?']]},
mat:{q:'What is the roof made of?',o:[['shingle','Asphalt shingles','shingle'],['long','Metal, tile or slate','metal/tile'],['flat','Flat roof (rubber, TPO, tar)','flat'],['u','Something else, or not sure','type ?']]},
shade:{q:'How much shade does it get from trees or buildings?',o:[['none','Little or none','no shade'],['some','Some, for part of the day','some shade'],['heavy','Shaded most of the day','heavy shade']]}};
/* Building-type guides (data-biz) already know it is a business, so they skip the first question. */
function reset(){a=fix?{type:Q.type.o[1]}:{};step=0}
function steps(){if(fix)return ['size','age','mat','shade'];return a.type&&a.type[0]==='biz'?['type','size','age','mat','shade']:['type','age','mat','shade']}
function ev(n){if(window.RT&&RT.ev)RT.ev(n)}
function top(){var r=root.getBoundingClientRect();if(r.top<0||r.top>innerHeight*.5)root.scrollIntoView({behavior:'smooth',block:'start'})}

function show(){var ks=steps(),k=ks[step],q=Q[k],h='';
if(!step)h='<h2>Is your '+(place?place+' ':'')+'roof ready for solar?</h2><p class="lead">A few quick taps. No contact details needed to see the answer.</p>';
else h='<div class="qz-prog" aria-hidden="true"><span style="width:'+Math.round(step/ks.length*100)+'%"></span></div><p class="qz-step">Question '+(step+1)+' of '+ks.length+'</p>';
h+='<fieldset class="qz-q"><legend>'+q.q+'</legend>'+q.o.map(function(o,i){return '<button type="button" class="qz-opt'+(a[k]===o?' on':'')+'" data-i="'+i+'">'+o[1]+'</button>'}).join('')+'</fieldset>';
if(step)h+='<button type="button" class="lnk qz-back">&larr; Back</button>';
body.innerHTML=h;
body.querySelectorAll('.qz-opt').forEach(function(b){b.onclick=function(){if(!started){started=true;ev('solarcheck:start '+location.pathname.slice(0,55))}
a[k]=q.o[+b.getAttribute('data-i')];step++;if(step<steps().length)show();else result();focus()}});
var bk=body.querySelector('.qz-back');if(bk)bk.onclick=function(){step--;show();focus()}}
function focus(){var f=body.querySelector('.qz-opt,.qz-res h3');if(f)f.focus({preventScroll:true});top()}

/* The age cutoffs are printed on /replace-roof-before-solar/ (DECIDES in tools/solarcheck.py). Change both together. */
function verdict(){var age=a.age[0],m=a.mat[0],heavy=a.shade[0]==='heavy';
if((m==='shingle'||m==='flat')&&(age==='c'||age==='d'))return {k:'reroof',c:'low',h:'Re-roof first, then solar',p:'Panels commonly last 25 years or more, and a '+(m==='flat'?'flat':'shingle')+' roof this old probably won\'t. Replacing it first means you don\'t pay to take the panels off and put them back later.'};
if(age==='u'||m==='u')return {k:'inspect',c:'mid',h:'Needs an inspection first',p:'Without the roof\'s age and type, nobody can say if it will outlast the panels. A roofer can estimate how many years it has left.'};
if((m==='long'&&age==='d')||(m!=='long'&&age==='b'))return {k:'inspect',c:'mid',h:'Needs an inspection first',p:'Your roof is at the age where condition decides it. An inspection tells you if it can outlast panels that commonly run 25 years or more.'};
if(heavy)return {k:'inspect',c:'mid',h:'Roof age is fine, but shade needs a look',p:'Heavy shade cuts how much power panels make. Have the roof and the shading checked before you sign anything.'};
return {k:'ready',c:'good',h:'Looks solar-ready',p:'Your roof is young enough for its type to have a good share of its life left. Get its condition confirmed in writing before you sign a solar contract.'}}

function result(){var v=verdict(),ks=steps(),biz=a.type[0]==='biz',big=biz&&/^l/.test(a.size[0]);
ev('solarcheck:result_'+v.k);if(window.RTcl)RTcl('set','solarcheck',v.k+(biz?'_business':'_home'));
body.innerHTML='<div class="qz-res '+v.c+'"><p class="qz-tag">Your result</p><h3 tabindex="-1">'+v.h+'</h3><p>'+v.p+'</p>'+
(v.k==='reroof'&&a.shade[0]==='heavy'?'<p>You also said the roof is heavily shaded, so check that solar is worth it before you plan both jobs.</p>':'')+
'<a class="btn full qz-cta" href="#quote">'+(v.k==='reroof'?'Get a free roof quote before solar':'Get a free roof check before solar')+' &rarr;</a>'+
'<p class="qz-fine">Your request goes to one local roofer and one solar installer. Only want the roofer? Untick the solar box on the next step. This is a quick guide, not an inspection.</p>'+
'<button type="button" class="lnk qz-again">&#8634; Start over</button></div>';
body.querySelector('.qz-again').onclick=function(){reset();show();focus()};
body.querySelector('.qz-cta').onclick=function(e){e.preventDefault();ev('solarcheck:to_quote '+v.k);
var f=d.querySelector('#quote form[data-form]');if(!f||f.hidden){location.href='/get-quotes/?need=solar';return}
function pick(n,x){var r=f.querySelector('input[name='+n+'][value='+x+']');if(r)r.checked=true}
pick('need','solar');pick('prop',biz?fix||'commercial':'home');if(f.elements.sol)f.elements.sol.checked=true;
f._cta=0;f._sc=big?'comsolar':'solarcheck'; /* read by the submit handler in site.js */
var n=f.elements.m;if(n&&(!n.value||n.value===f._scn))n.value=f._scn=ks.map(function(k){return a[k][2]}).join(', ').slice(0,45);
try{sessionStorage.setItem('tool_ans',('solarcheck:'+location.pathname+(big?' [comsolar]':'')+' -> '+v.h+' | '+ks.map(function(k){return Q[k].q+' '+a[k][1]}).join(' | ')).slice(0,600))}catch(x){}
f.classList.remove('on2');if(window.BRquote)BRquote();else d.getElementById('quote').scrollIntoView()}}
reset();show();
})();
