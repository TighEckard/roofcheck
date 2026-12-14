/* Bedrock Roof open roof-risk data page (/roofing-data/, tools/datahub.py): city lookup, CSV download and citation tracking.
   Clarity events: data_lookup_used, data_to_quote, data_csv_download, data_cite_copy. */
(function(){
var root=document.querySelector('[data-tool="data"]');if(!root)return;
function ev(n){try{if(window.RT&&RT.ev)RT.ev(n)}catch(e){}}
function cl(a,b,c){try{if(window.RTcl)RTcl(a,b,c)}catch(e){}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function parse(t){var rows=[],row=[],f='',q=false;for(var i=0;i<t.length;i++){var c=t[i];
if(q){if(c==='"'){if(t[i+1]==='"'){f+='"';i++}else q=false}else f+=c}
else if(c==='"')q=true;else if(c===','){row.push(f);f=''}else if(c==='\n'){row.push(f);rows.push(row);row=[];f=''}else if(c!=='\r')f+=c}
if(f||row.length){row.push(f);rows.push(row)}return rows}
var D=null,H=null,loading=false,used=false,inp=document.getElementById('dq'),list=root.querySelector('.d-list'),out=root.querySelector('.d-out');
function load(cb){if(D)return cb();if(loading)return;loading=true;
fetch(root.getAttribute('data-csv')).then(function(r){return r.text()}).then(function(t){var r=parse(t);H=r.shift();D=r.filter(function(x){return x.length===H.length});cb()}).catch(function(){loading=false})}
function v(x,k){return x[H.indexOf(k)]}
function norm(s){return s.toLowerCase().replace(/[^a-z0-9, ]/g,'').replace(/\s+/g,' ').trim()}
function search(){var q=norm(inp.value);list.innerHTML='';if(q.length<2||!D)return;
var p=q.split(','),cq=p[0].trim(),sq=(p[1]||'').trim(),m=[];
for(var i=0;i<D.length&&m.length<8;i++){var n=norm(D[i][0]);if(n.indexOf(cq)===0&&(!sq||D[i][1].toLowerCase()===sq))m.push(D[i])}
if(m.length<8)for(i=0;i<D.length&&m.length<8;i++){n=norm(D[i][0]);if(n.indexOf(cq)>0&&(!sq||D[i][1].toLowerCase()===sq)&&m.indexOf(D[i])<0)m.push(D[i])}
if(!m.length){list.innerHTML='<p class="small">No match yet. Try the city name only.</p>';return}
m.forEach(function(x){var b=document.createElement('button');b.type='button';b.setAttribute('role','option');b.textContent=x[0]+', '+x[1];b.onclick=function(){show(x)};list.appendChild(b)})}
function row(a,b){return b===''||b==null?'':'<tr><td>'+a+'</td><td><b>'+esc(b)+'</b></td></tr>'}
function show(x){list.innerHTML='';var c=x[0],s=x[1],h1=v(x,'hail_1in_reports'),val=v(x,'median_home_value_usd'),yb=v(x,'median_year_built'),pre=v(x,'pct_built_before_2000');
var page=v(x,'city_page').replace(/^https?:\/\/[^\/]+/,''),key=page.split('/')[2]||'';
var t=row('Hail 1"+ reports within 10 mi (10 yrs)',h1)+row('Hail 2"+ reports',v(x,'hail_2in_reports'))+row('Largest hail',v(x,'largest_hail_in')?v(x,'largest_hail_in')+' in.':'')+
row('Damaging wind reports (58 mph+)',v(x,'wind_58mph_reports'))+row('Median year homes were built',yb)+row('Homes built before 2000',pre?pre+'%':'')+
row('Median home value',val?'$'+(+val).toLocaleString('en-US'):'');
var hint=(+pre>=70?'Most homes here are 25+ years old, so many roofs are due. ':'')+(+h1>=20?'Hail an inch or larger is common here and can damage shingles without visible signs from the ground.':'');
out.innerHTML='<h3>'+esc(c)+', '+esc(s)+'</h3><table><tbody>'+t+'</tbody></table>'+(hint?'<p>'+hint+'</p>':'')+
'<p><a href="'+esc(page)+'">Roof risks, prices and roofers in '+esc(c)+' &rarr;</a><br><a href="/is-my-roof-due/?c='+esc(key)+'">Is my roof due? Check it for '+esc(c)+' &rarr;</a></p>'+
'<p><a class="btn full" href="#quote" data-d-cta>Get a free roof inspection in '+esc(c)+'</a></p>';
if(!used){used=true;cl('event','data_lookup_used')}ev(('data:lookup '+c+' '+s).slice(0,80));cl('set','data_city',(c+', '+s).slice(0,40));
out.querySelector('[data-d-cta]').addEventListener('click',function(e){ev(('data:cta '+c+' '+s).slice(0,80));cl('event','data_to_quote');
var f=document.getElementById('quote');if(!f)return;e.preventDefault();var fm=f.querySelector('form');
if(fm){var r=fm.querySelector('input[name=need][value=inspection]');if(r)r.checked=true;var mm=fm.querySelector('input[name=m]');if(mm&&!mm.value)mm.value=('Data lookup: '+c+', '+s).slice(0,45)}
try{sessionStorage.setItem('tool_ans',('Roof data lookup for '+c+', '+s+': hail 1in+ reports '+h1+', median year built '+yb+', built before 2000 '+pre+'%').slice(0,600))}catch(x){}
f.scrollIntoView({behavior:'smooth',block:'start'});var a=f.querySelector('input[name=a]');if(a)setTimeout(function(){a.focus({preventScroll:true})},500)})}
inp.addEventListener('focus',function(){load(search)});
inp.addEventListener('input',function(){load(search)});
document.querySelectorAll('[data-dl]').forEach(function(a){a.addEventListener('click',function(){ev('data:download '+a.getAttribute('data-dl'));cl('event','data_csv_download');cl('set','data_download',a.getAttribute('data-dl'))})});
var cb=document.querySelector('[data-cite-copy]');if(cb)cb.addEventListener('click',function(){var t=document.getElementById('cite').textContent;
function done(){cb.textContent='Copied';ev('data:cite');cl('event','data_cite_copy')}
if(navigator.clipboard)navigator.clipboard.writeText(t).then(done,done);else done()});
})();
