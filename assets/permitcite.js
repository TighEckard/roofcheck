/* Bedrock Roof permit findings (tools/permitdata.py): "Copy citation" on /roofing-data/ and /roof-replacement-permit/.
   Event: data:cite permits; Clarity: data_cite_copy with data_cite=permits. */
(function(){
document.querySelectorAll('[data-pcite]').forEach(function(b){b.addEventListener('click',function(){
var v=b.getAttribute('data-pcite'),el=/^\w+$/.test(v)&&document.getElementById(v),t=el?el.textContent:v;
function done(){b.textContent='Copied';try{if(window.RT&&RT.ev)RT.ev('data:cite permits')}catch(e){}
try{if(window.RTcl){RTcl('event','data_cite_copy');RTcl('set','data_cite','permits')}}catch(e){}}
function fail(){b.textContent='Select the text above to copy';if(!el)b.textContent=t}
if(navigator.clipboard)navigator.clipboard.writeText(t).then(done,fail);else fail()})})})();
