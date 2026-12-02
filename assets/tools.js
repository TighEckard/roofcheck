/* Bedrock Roof interactive tools: claim checker, repair-or-replace quiz, roof life calculator.
   Config comes from the JSON block in each widget (built by tools/quizzes.py). Answers stay in the browser
   until the visitor asks for a quote; then they are attached to that quote request. */
(function(){
var root=document.querySelector('[data-quiz]');if(!root)return;
var C;try{C=JSON.parse(root.querySelector('.qz-data').textContent)}catch(e){return}
var body=root.querySelector('.qz-body'),ans=[],i=-1,started=false;
function ev(n){try{if(window.RT&&RT.ev)RT.ev(n)}catch(e){}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function el(h){var d=document.createElement('div');d.innerHTML=h;return d}
function scrollTop(){var r=root.getBoundingClientRect();if(r.top<0||r.top>window.innerHeight*0.5)root.scrollIntoView({behavior:'smooth',block:'start'})}

function intro(){body.innerHTML='<button class="btn full qz-start" type="button">'+esc(C.start)+' &rarr;</button>';
body.querySelector('button').onclick=function(){i=0;ans=[];if(!started){started=true;ev('quiz:start '+C.id)}show()}}

function show(){var q=C.qs[i],n=C.qs.length;
var h='<div class="qz-prog" aria-hidden="true"><span style="width:'+Math.round(i/n*100)+'%"></span></div>'+
'<p class="qz-step">Question '+(i+1)+' of '+n+'</p><fieldset class="qz-q"><legend>'+esc(q.q)+'</legend>'+(q.help?'<p class="qz-help">'+esc(q.help)+'</p>':'');
if(q.type==='year'){var o='<option value="">Choose a year</option>';for(var y=C.year;y>=C.year-60;y--)o+='<option value="'+y+'">'+y+(y===C.year-60?' or earlier':'')+'</option>';
o+='<option value="0">I don\'t know</option>';var cur=ans[i]?ans[i].y:'';
h+='<label class="vh" for="qzyr">Year installed</label><select id="qzyr" class="qz-sel">'+o+'</select><button class="btn full qz-next" type="button">Next &rarr;</button>';}
else{q.opts.forEach(function(o,k){h+='<button type="button" class="qz-opt'+(ans[i]&&ans[i].k===k?' on':'')+'" data-k="'+k+'">'+esc(o.t)+'</button>'})}
h+='</fieldset>'+(i>0?'<button type="button" class="lnk qz-back">&larr; Back</button>':'');
body.innerHTML=h;
if(q.type==='year'){var s=body.querySelector('select');if(cur!==undefined&&cur!=='')s.value=String(cur);
var nx=function(){if(s.value===''){s.focus();s.classList.add('bad');return}var y=+s.value;ans[i]={y:y,t:y?String(y):"don't know",a:y?String(y):'yr?'};next()};
body.querySelector('.qz-next').onclick=nx;s.onchange=function(){s.classList.remove('bad')};s.onkeydown=function(e){if(e.key==='Enter'){e.preventDefault();nx()}}}
else body.querySelectorAll('.qz-opt').forEach(function(b){b.onclick=function(){var k=+b.getAttribute('data-k'),o=q.opts[k];ans[i]={k:k,o:o,t:o.t,a:o.a||o.t};next()}});
var bk=body.querySelector('.qz-back');if(bk)bk.onclick=function(){i--;show();scrollTop()};
var f=body.querySelector('.qz-opt,.qz-sel');if(f&&i>0)f.focus({preventScroll:true});scrollTop()}

function next(){i++;if(i<C.qs.length)show();else result()}

function pick(v){for(var r=0;r<C.results.length;r++)if(v>=C.results[r].min)return C.results[r];return C.results[C.results.length-1]}

function result(){var score=0,flags=[],need='',prop='home',extra='',res;
ans.forEach(function(a){if(!a.o)return;score+=a.o.s||0;if(a.o.f)flags.push(a.o.f);if(a.o.need&&!need)need=a.o.need;if(a.o.prop)prop=a.o.prop});
if(C.kind==='age'){var life=[15,30],m=1,c=0,yr=0;ans.forEach(function(a){if(a.o&&a.o.life)life=a.o.life;if(a.o&&a.o.m)m*=a.o.m;if(a.o&&a.o.c)c=a.o.c;if(a.y!==undefined)yr=a.y});
var lo=Math.round(life[0]*m),hi=Math.max(lo+1,Math.round(life[1]*m));
if(!yr){need='inspection';res={k:'No year',cls:'mid',h:'Your roof typically lasts about '+lo+' to '+hi+' years',p:'Without the install year we can\'t count down, but that is the typical life for your roof in your conditions. A roofer can estimate its age and condition during a free inspection.',need:'inspection',cta:'Get a free roof inspection'};
extra='<p class="qz-big">'+lo+'&ndash;'+hi+' years</p><p class="qz-sub">typical lifespan, adjusted for your answers</p>';score=null}
else{var age=Math.max(0,C.year-yr),rlo=lo-age,rhi=hi-age;if(c===1){rlo-=3;rhi-=3}if(c===2){rlo=Math.min(rlo,0);rhi=Math.min(rhi,3)}
var mid=Math.round((rlo+rhi)/2);res=pick(mid);
var pct=Math.max(0,Math.min(100,Math.round(age/((lo+hi)/2)*100)));
var big=rhi<=0?'Past its typical life':(rlo<=0?'Up to '+rhi+' years':rlo+'&ndash;'+rhi+' years');
extra='<p class="qz-big">'+big+'</p><p class="qz-sub">'+(rhi>0?'estimated life left. ':'')+'Your roof is about '+age+' year'+(age===1?'':'s')+' old; roofs like it typically last '+lo+'&ndash;'+hi+' years here.</p>'+
'<div class="qz-meter" aria-hidden="true"><span class="'+res.cls+'" style="width:'+pct+'%"></span></div>'+
(rhi>0?'<p class="qz-sub">Plan to replace it around <b>'+(C.year+Math.max(0,rlo))+'&ndash;'+(C.year+rhi)+'</b>.</p>':'');
score=mid;need=res.need}}
else{res=pick(score);var low=res===C.results[C.results.length-1];need=(low&&need)?need:res.need;if(C.id==='claim'&&low&&need==='storm')need='repair'}
var note=(C.abbr+': '+res.k+', '+ans.slice(0,2).map(function(a){return a.a}).join(', ')).slice(0,45);
var full=C.name+' -> '+res.h+(score!==null&&C.kind!=='age'?' (score '+score+')':'')+' | '+C.qs.map(function(q,k){return q.q+' '+(ans[k]?ans[k].t:'-')}).join(' | ');
try{sessionStorage.setItem('tool_ans',full.slice(0,600))}catch(e){}
ev(('quiz:result '+C.id+' '+res.k).slice(0,80));
var h='<div class="qz-res '+res.cls+'"><p class="qz-tag">Your result</p><h3>'+esc(res.h)+'</h3>'+extra+'<p>'+esc(res.p)+'</p>';
if(flags.length)h+='<h4>What we noticed</h4><ul>'+flags.map(function(f){return '<li>'+esc(f)+'</li>'}).join('')+'</ul>';
h+='<a class="btn full qz-cta" href="#quote">'+esc(res.cta)+' (free) &rarr;</a><p class="qz-fine">'+esc(C.foot)+'</p>'+
'<button type="button" class="lnk qz-again">&#8634; Start over</button></div>';
body.innerHTML=h;scrollTop();
body.querySelector('.qz-again').onclick=function(){i=0;ans=[];show()};
body.querySelector('.qz-cta').addEventListener('click',function(e){var f=document.getElementById('quote');ev('quiz:cta '+C.id);
if(!f){location.href='/get-quotes/';e.preventDefault();return}e.preventDefault();
var fm=f.querySelector('form');if(fm){var r=fm.querySelector('input[name=need][value="'+need+'"]');if(r)r.checked=true;
var p=fm.querySelector('input[name=prop][value="'+prop+'"]');if(p)p.checked=true;var mm=fm.querySelector('input[name=m]');if(mm&&!mm.value)mm.value=note}
f.scrollIntoView({behavior:'smooth',block:'start'});var z=f.querySelector('input[name=a]');if(z)setTimeout(function(){z.focus({preventScroll:true})},500)})}

intro();
})();
