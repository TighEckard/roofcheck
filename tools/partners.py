"""Partner program (added 2026-12-06): one page for people who meet roof buyers every week
(real-estate agents, home inspectors, property managers, HOA boards, insurance agents, solar and
remodeling pros), plus an embeddable roof cost calculator other sites can put on their pages.

Why: each partner can send many clients over time, and every embed carries a credit link back.
Referral links use ?src=partner-<slug>, which site.js already records as the lead's first-touch
source, so each lead email says which partner sent it. The referral form adds a `ref` field.
"""
import html, os

GUIDE_SETS = [
 ("agents", "Real-estate agents", "Your buyer's inspection says the roof is near the end of its life, or your seller's roof is 20 years old. A free written quote from a local roofer turns that into a number you can negotiate with, usually before the contingency deadline.",
  [("/roof-problems-home-inspection/", "Roof problems on a home inspection"), ("/roof-certification/", "Roof certification for a home sale"), ("/selling-house-old-roof/", "Selling a house with an old roof"), ("/new-roof-home-value/", "Does a new roof add home value?")]),
 ("inspectors", "Home inspectors", "When your report says \"evaluate by a licensed roofer\", give your client a next step that's free and fast instead of a blank. You stay neutral: we connect them with an independent local roofer and you never vouch for a contractor.",
  [("/roof-inspection-before-buying/", "Roof inspection before buying a house"), ("/four-point-inspection/", "Florida 4-point inspection"), ("/signs-you-need-a-new-roof/", "Signs you need a new roof"), ("/how-long-does-a-roof-last/", "How long does a roof last?")]),
 ("managers", "Property managers and HOA boards", "Leaks, aging flat roofs and reserve studies. Send owners or the board a free inspection and written quote from an independent commercial or multifamily roofer, so the budget conversation starts with real numbers.",
  [("/hoa-roof-replacement/", "HOA and condo roof replacement"), ("/commercial-roof-budget/", "Budgeting for a commercial roof"), ("/commercial-roof-maintenance/", "Commercial roof maintenance checklist"), ("/rental-property-roofing/", "Roofing for rental properties")]),
 ("insurance", "Insurance agents", "Clients with older roofs face higher premiums or non-renewal, and after a storm they don't know who to call. A free inspection gives them facts about the roof before they file or shop coverage. We never promise a claim will be paid.",
  [("/old-roof-insurance/", "Old roof and home insurance"), ("/roof-insurance-claim-checker/", "Roof insurance claim checker"), ("/hail-risk-by-city/", "Hail risk by city"), ("/roof-insurance-claim/", "How to file a roof claim")]),
 ("pros", "Solar, gutter and remodeling pros", "Solar installers, gutter crews and remodelers often see a worn roof first. Refer the roof part of the job so your project isn't stuck waiting on it.",
  [("/replace-roof-before-solar/", "Replace your roof before solar?"), ("/gutter-replacement/", "Gutter replacement"), ("/skylight-replacement/", "Skylight replacement"), ("/roof-cost-calculator/", "Roof cost calculator")]),
]

PARTNER_FAQ = [
 ("Does it cost my client anything?", "No. Inspections and quotes through Bedrock Roof are free for property owners, with no obligation. Roofing contractors may pay us for introductions, which is how the service stays free."),
 ("Will my client get a flood of calls?", "No. We try to match each request with one independent local roofer instead of selling it to a list."),
 ("Do you pay referral fees?", "Not at this time. Referral rules differ by profession and state (real-estate and insurance licensees in particular have strict rules), so this is simply a free service you can offer your clients. Your link lets us tell you how many people you've helped if you ask."),
 ("Are you a roofing contractor?", "No. Bedrock Roof is a referral service. Roofers are independent businesses; your client should still check license, insurance and references before signing anything."),
 ("Can I put your calculator or guides on my website?", "Yes. Copy the embed code below for the free roof cost calculator, or link to any guide. Please keep the credit link."),
 ("Do you work outside my city?", "We take requests from anywhere in the United States, for homes, apartments, HOAs and commercial buildings. If we can't find a roofer for a ZIP code, we tell the person."),
]

REF_FORM = """<div class="card" id="refer"><form class="qform" novalidate data-form data-clarity-mask="true">
<h2>Refer a client now</h2><p class="lead">With your client's OK, send us their details and a local roofer will reach out to them. Takes 30 seconds.</p>
<input type="radio" name="need" value="REFERRAL" checked hidden>
<label for="rfr">Your name and company</label><input id="rfr" name="ref" required maxlength="60" autocomplete="organization" placeholder="e.g. Jane Smith, Smith Realty">
<fieldset class="need prop"><legend>Property type</legend>
<label><input type="radio" name="prop" value="home" checked><span>Home</span></label>
<label><input type="radio" name="prop" value="commercial"><span>Commercial</span></label>
<label><input type="radio" name="prop" value="multifamily"><span>Apts / HOA</span></label></fieldset>
<div class="row"><div><label for="rfn">Client's full name</label><input id="rfn" name="n" required maxlength="40" autocomplete="off" placeholder="Client name"></div>
<div><label for="rfa">Property ZIP code</label><input id="rfa" name="a" required inputmode="numeric" maxlength="5" autocomplete="off" placeholder="12345"></div></div>
<label for="rfp">Client's mobile phone</label><input id="rfp" name="p" required type="tel" inputmode="tel" maxlength="20" autocomplete="off" placeholder="(555) 555-5555">
<label for="rfm">What does the roof need? <span class="opt">(optional, e.g. closing date, leak, inspection note)</span></label><input id="rfm" name="m" maxlength="45" autocomplete="off" placeholder="e.g. closing Jan 15, roof 22 yrs old">
<p class="err" role="alert" hidden></p>
<button class="btn full" type="submit">Send referral</button>
<p class="fine">By sending, you confirm your client asked you to share their name, phone and ZIP so that Bedrock Roof and an independent roofing contractor serving that ZIP can call or text them about their roof, including by automated means. Consent is not a condition of any purchase. They can reply STOP to opt out. See our <a href="/privacy/">privacy policy</a>.</p>
</form><div class="okbox" hidden><h2>Thanks, referral received.</h2><p>A local roofer should reach out to your client soon, usually by call or text. If we can't find a roofer for that ZIP, we'll let your client know. Questions: hello@bedrockroof.com.</p></div></div>"""

LINK_TOOL = """<div class="card ptool qform" id="link">
<h2>Get your referral link and printable card</h2>
<p class="lead">Type your name or business. Share the link in emails, texts or your website; print the card for listing packets, inspection reports and move-in folders. Requests through your link are tagged with your name.</p>
<label for="pname">Your name or business</label><input id="pname" maxlength="60" placeholder="e.g. Smith Realty">
<div class="pout" hidden>
<label for="plink">Your link</label><div class="prow"><input id="plink" readonly><button type="button" class="btn" data-copy>Copy</button></div>
<div class="pcard" id="pcard"><img alt="QR code for your referral link" width="132" height="132" data-qr>
<div><p class="pc-h">Roof question? Get a free inspection and written quote from a local roofer.</p>
<p class="pc-s">Free, no obligation, one local roofer (not a flood of calls). Homes, HOAs and commercial buildings, anywhere in the U.S.</p>
<p class="pc-u">Scan or visit <b>bedrockroof.com</b></p><p class="pc-r">Referred by <b data-pn></b></p></div></div>
<button type="button" class="btn sec" data-print>Print cards</button></div></div>"""

EMBED_SNIPPET = ('<iframe src="https://bedrockroof.com/embed/roof-cost-calculator/" title="Roof replacement cost calculator" '
                 'width="100%" height="700" style="border:0;max-width:560px" loading="lazy"></iframe>\n'
                 '<p style="font-size:13px"><a href="https://bedrockroof.com/roof-cost-calculator/">Roof replacement cost calculator</a> by Bedrock Roof</p>')

STYLE = """<style>
.btn.sec{background:#fff;color:#12294a;border:2px solid #12294a}.ptool .prow{display:flex;gap:8px}.ptool .prow input{flex:1}
.pcard{display:flex;gap:16px;align-items:center;border:2px dashed #12294a;border-radius:12px;padding:16px;margin:16px 0;background:#fff}
.pcard img{flex:none;width:132px;height:132px}.pc-h{font-weight:700;font-size:1.05rem;margin:0 0 6px}.pc-s,.pc-r{margin:0 0 6px;font-size:.9rem}.pc-u{margin:0 0 6px}
.aud{display:grid;gap:16px}.aud .card h3{margin-top:0}.aud ul{margin:.4em 0 0;padding-left:1.2em}
pre.embed{white-space:pre-wrap;word-break:break-all;background:#f3f5f8;border-radius:8px;padding:12px;font-size:.85rem}
@media print{body *{visibility:hidden}.pprint,.pprint *{visibility:visible}.pprint{position:absolute;left:0;top:0;width:100%}.pprint .pcard{break-inside:avoid;margin:0 0 12px}}
</style>"""

SCRIPT = """<script>
(function(){var d=document,n=d.getElementById('pname'),out=d.querySelector('.pout'),l=d.getElementById('plink'),q=d.querySelector('[data-qr]'),pn=d.querySelector('[data-pn]'),t;
function slug(s){return s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,40)}
function upd(){var v=n.value.trim(),s=slug(v);if(!s){out.hidden=true;return}var u='https://bedrockroof.com/get-quotes/?src=partner-'+s+'&utm_campaign=partner';l.value=u;pn.textContent=v;out.hidden=false;clearTimeout(t);t=setTimeout(function(){q.src='https://api.qrserver.com/v1/create-qr-code/?size=264x264&margin=0&data='+encodeURIComponent(u);if(window.RT&&RT.ev)RT.ev('partner:link '+s)},500)}
n.addEventListener('input',upd);
d.querySelector('[data-copy]').addEventListener('click',function(){l.select();try{navigator.clipboard.writeText(l.value)}catch(e){d.execCommand('copy')}this.textContent='Copied'});
d.querySelector('[data-print]').addEventListener('click',function(){var c=d.getElementById('pcard'),w=d.createElement('div');w.className='pprint';for(var i=0;i<4;i++)w.appendChild(c.cloneNode(true));d.body.appendChild(w);window.print();setTimeout(function(){w.remove()},500)});
var e=d.querySelector('[data-embed-copy]');if(e)e.addEventListener('click',function(){var p=d.getElementById('embedcode');try{navigator.clipboard.writeText(p.textContent)}catch(x){}this.textContent='Copied'});
})();
</script>"""


def build(b):
    SITE, P = b.SITE, b.P
    aud = "".join(
        f'<div class="card" id="{k}"><h3>{t}</h3><p>{blurb}</p><p><b>Pages to send your clients:</b></p><ul>'
        + "".join(f'<li><a href="{u}">{x}</a></li>' for u, x in links) + "</ul></div>"
        for k, t, blurb, links in GUIDE_SETS)
    body = f"""{STYLE}<section class="phero"><div class="wrap narrow"><p class="kick">For partners</p>
<h1>Refer clients who need a roof inspection or quote</h1>
<p class="sub">Real-estate agents, home inspectors, property managers, HOA boards and insurance agents meet people with roof questions every week. Give them a free, fast next step: an inspection and written quote from an independent local roofer, anywhere in the U.S.</p>
<p><a class="btn" href="#refer">Refer a client</a> <a class="btn sec" href="#link">Get your referral link</a></p></div></section>
<div class="wrap narrow prose">
<div class="callout quick"><b>How it works:</b> you send a client to your personal link (or fill in the short form below with their OK). We match the request with one independent local roofer, who calls or texts to set up a free inspection and written quote. Your client pays nothing and doesn't have to hire anyone. Bedrock Roof is a referral service, not a contractor. <a href="/how-it-works/">More on how we work</a>.</div>
<h2>Why partners use Bedrock Roof</h2>
<ul><li><b>Free for your client</b>, homes and commercial buildings alike.</li>
<li><b>One roofer, not a lead auction.</b> Your client's number isn't sold to a list, so the referral reflects well on you.</li>
<li><b>Nationwide.</b> Useful for out-of-town buyers, investors and multi-site property managers.</li>
<li><b>You stay neutral.</b> You're pointing to a free service, not vouching for a specific contractor.</li>
<li><b>Ready-made explainers.</b> Plain-English guides on inspections, certifications, insurance and costs that you can send instead of writing them yourself.</li></ul>
</div>
<div class="wrap narrow">{LINK_TOOL}</div>
<div class="wrap narrow inform">{REF_FORM}</div>
<div class="wrap narrow prose"><h2>What to send, by profession</h2></div>
<div class="wrap narrow aud">{aud}</div>
<div class="wrap narrow prose" id="embed"><h2>Free roof cost calculator for your website</h2>
<p>Add our <a href="/roof-cost-calculator/">roof replacement cost calculator</a> to a blog post, a buyer or seller resources page, or an HOA site. It shows a ballpark range by home size, pitch and material, and visitors who want a real price can request a free quote. Paste this code where you want it to appear:</p>
<pre class="embed" id="embedcode">{html.escape(EMBED_SNIPPET)}</pre>
<p><button type="button" class="btn sec" data-embed-copy>Copy embed code</button></p>
<p>Writing about roofs, storms or housing? Our <a href="/roofing-data/">free roof risk data</a> (NOAA hail and wind reports and Census home age for every city we cover) is a CSV you can use with a credit link.</p>
<h2>Questions or a bigger partnership?</h2>
<p>Brokerages, inspection companies, management firms and associations: email <a href="mailto:hello@bedrockroof.com?subject=Partner%20with%20Bedrock%20Roof">hello@bedrockroof.com</a> and we'll set up links for your whole team, co-branded cards or a guide written for your clients.</p></div>
{b.faq_block(PARTNER_FAQ, "Partner questions")}{SCRIPT}"""
    sch = [{"@type": "WebPage", "@id": SITE + "/partners/", "url": SITE + "/partners/", "name": "Bedrock Roof partner referrals",
            "audience": {"@type": "BusinessAudience", "audienceType": "Real-estate agents, home inspectors, property managers, HOA boards, insurance agents"}},
           b.faq_schema(PARTNER_FAQ)]
    doc = b.page("/partners/", "Refer Clients for Free Roof Quotes: Partner Program | Bedrock Roof",
                 "For real-estate agents, home inspectors, property managers, HOA boards and insurance agents: refer clients for a free roof inspection and quote from a local roofer. Free referral links, printable cards and an embeddable cost calculator.",
                 body, sch, [("Partners", "/partners/")], og_img=P["couple"])
    return [("/partners/", doc, "0.6")]


def embed_page(b):
    """Standalone, noindex page meant to load in an iframe on partner sites (not in the sitemap)."""
    import guides3
    w = guides3.CALC_WIDGET.replace('href="#quote" data-calc-cta', 'href="https://bedrockroof.com/get-quotes/?utm_source=embed" target="_blank" rel="noopener" data-calc-cta data-embed-cta')
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Roof replacement cost calculator | Bedrock Roof</title><meta name="robots" content="noindex,follow">
<link rel="canonical" href="{b.SITE}/roof-cost-calculator/">
<link rel="stylesheet" href="/assets/site.css?v={b.CSS_V}"><style>body{{background:transparent;margin:0;padding:8px}}.calc{{margin:0}}.ecr{{font-size:12px;text-align:center;margin:8px 0 0}}</style>
</head><body>{w}
<p class="ecr">Free calculator by <a href="https://bedrockroof.com/roof-cost-calculator/" target="_blank" rel="noopener">Bedrock Roof</a></p>
<script>(function(){{var h='';try{{h=document.referrer?new URL(document.referrer).hostname.replace(/^www\\./,''):''}}catch(e){{}}
var a=document.querySelector('[data-embed-cta]');if(a)a.href='https://bedrockroof.com/get-quotes/?utm_source=embed&utm_campaign='+encodeURIComponent(('embed:'+(h||'unknown')).slice(0,60));}})();</script>
<script src="/assets/site.js?v={b.JS_V}" defer></script></body></html>
"""


def write_extra(b, root):
    d = os.path.join(root, "embed", "roof-cost-calculator")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(b.rebase(embed_page(b)))
