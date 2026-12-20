/* Bedrock Roof permit table on /roof-replacement-permit/ (tools/permitdata.py): city filter, CSV download and quote CTA.
   Clarity events: permit_search_used, permit_state_open, permit_csv_download, permit_to_quote, permit_source_click. */
(function(){
var root=document.querySelector('[data-tool="permits"]');if(!root)return;
function ev(n){try{if(window.RT&&RT.ev)RT.ev(n)}catch(e){}}
function cl(a,b,c){try{if(window.RTcl)RTcl(a,b,c)}catch(e){}}
function norm(s){return s.toLowerCase().replace(/[^a-z0-9 ]/g,' ').replace(/\s+/g,' ').trim()}
var inp=document.getElementById('pq'),none=root.querySelector('.p-none'),cta=root.querySelector('.p-cta'),btn=root.querySelector('[data-p-cta]'),
det=[].slice.call(root.querySelectorAll('details.pst')),used=false,pick='',t=null;
function filter(){var q=norm(inp.value),hits=0,first=null;
det.forEach(function(d){var n=0;[].forEach.call(d.querySelectorAll('li'),function(li){var ok=!q||li.getAttribute('data-pc').indexOf(q)>=0;li.hidden=!ok;if(ok){n++;if(!first)first=li}});
d.hidden=q&&!n;d.open=!!(q&&n&&n<=12);hits+=n});
none.hidden=!(q&&!hits);pick=q&&first?first.querySelector('b').textContent+', '+first.closest('details').getAttribute('data-st'):'';
cta.hidden=!(q&&hits&&hits<=5);if(pick)btn.textContent='Get a free quote in '+pick+' (roofer pulls the permit)';
if(q.length>=3){if(!used){used=true;cl('event','permit_search_used')}clearTimeout(t);t=setTimeout(function(){ev(('permit:search '+q).slice(0,80))},1200)}}
inp.addEventListener('input',filter);
det.forEach(function(d){d.addEventListener('toggle',function(){if(d.open&&!inp.value){ev('permit:state '+d.getAttribute('data-st'));cl('event','permit_state_open');cl('set','permit_state',d.getAttribute('data-st'))}})});
root.querySelectorAll('[data-pdl]').forEach(function(a){a.addEventListener('click',function(){ev('permit:download');cl('event','permit_csv_download')})});
root.querySelectorAll('[data-psrc]').forEach(function(a){a.addEventListener('click',function(){cl('event','permit_source_click')})});
btn.addEventListener('click',function(e){ev(('permit:cta '+pick).slice(0,80));cl('event','permit_to_quote');
var f=document.getElementById('quote');if(!f)return;e.preventDefault();var fm=f.querySelector('form');
if(fm){var r=fm.querySelector('input[name=need][value=replacement]');if(r)r.checked=true;var mm=fm.querySelector('input[name=m]');if(mm&&!mm.value)mm.value=('Permit table: '+pick).slice(0,45)}
try{sessionStorage.setItem('tool_ans',('Came from the roof permit table for '+pick).slice(0,600))}catch(x){}
f.scrollIntoView({behavior:'smooth',block:'start'});var a=f.querySelector('input[name=a]');if(a)setTimeout(function(){a.focus({preventScroll:true})},500)});
})();
