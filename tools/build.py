#!/usr/bin/env python3
"""Builds the static Bedrock Roof site into the repo root.
Run: python3 tools/build.py   (set PREVIEW=0 to drop the noindex tag at launch)
"""
import json, os, html, re
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from places import CLIMATES, STATES, CITIES, slug
from local import STATE_LICENSE, CITY_LOCAL
from states2 import STATE_NOTES
import citygen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://bedrockroof.com"
BRAND = "Bedrock Roof"
EMAIL = "hello@bedrockroof.com"
PREVIEW = os.environ.get("PREVIEW", "1") == "1"
BASE = os.environ.get("BASE", "")  # "/roofcheck" for the github.io preview, "" on bedrockroof.com
PHONE = os.environ.get("PHONE", "")  # e.g. "+13055550123" once the Twilio number exists
UPDATED = "2026-11-26"
INDEXNOW_KEY = "6a9a6bc3df0969e92c11df1a8493d526"  # public key for IndexNow (Bing, Yandex, etc.); the matching file is served at /<key>.txt

def img(id_, w, h=None, q=60):
    s = f"https://images.unsplash.com/photo-{id_}?fm=webp&fit=crop&q={q}&w={w}"
    return s + (f"&h={h}" if h else "")

def pic(id_, alt, w=900, ratio=0.75, cls="", lazy=True, sizes="(min-width:900px) 33vw, 100vw"):
    ws = [480, 720, w] if w > 720 else [480, w]
    srcset = ", ".join(f"{img(id_, x, int(x*ratio))} {x}w" for x in ws)
    return (f'<img class="{cls}" src="{img(id_, w, int(w*ratio))}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{int(w*ratio)}" alt="{html.escape(alt)}"'
            + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + '>')

P = {  # Unsplash photos (Unsplash License: free for commercial use, no attribution required)
 "hero": "1755114203680-d39d95efa82c",
 "crew1": "1635424709961-f3a150459ad4", "crew2": "1635424824849-1b09bdcc55b1",
 "crew3": "1635424709845-3a85ad5e1f5e", "shingles": "1643225523483-e2c434191bba",
 "tearoff": "1633759593085-1eaeb724fc88", "metal": "1780445392484-5fb7d5610708",
 "home1": "1792454005492-cb3b09be9d02", "home2": "1789683037479-44602dbee028",
 "home3": "1761013320045-d29e4f10bcbc", "home4": "1773427657182-4776c4f5b363",
 "home5": "1584738766473-61c083514bf4", "roofsky": "1563993356056-b23a9cd265ad",
 "couple": "1758691031787-90867cb6fb2c", "kitchen": "1556909115-3f381036bcb3",
}

LOGO = ('<svg width="30" height="30" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#12294a"/>'
        '<path d="M5 17.5 16 8l11 9.5" fill="none" stroke="#e8a33d" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M9 16v8h14v-8" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/></svg>')

NAV = [("/how-it-works/", "How it works"), ("/guides/", "Guides"),
       ("/commercial-roofing/", "Commercial"), ("/roofers/", "Find a roofer"), ("/faq/", "FAQ")]

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": BRAND, "alternateName": ["Bedrock Roofing", "BedrockRoof", "bedrockroof.com"], "url": SITE + "/",
       "sameAs": ["https://www.facebook.com/profile.php?id=61596870171615"],
       "areaServed": {"@type": "Country", "name": "United States"},
       "logo": SITE + "/assets/logo.svg", "email": EMAIL,
       "disambiguatingDescription": "Nationwide roofing referral website (bedrockroof.com); not a roofing contractor and not affiliated with roofing companies that have similar names.",
       "knowsAbout": ["Roof replacement", "Roof repair", "Roof inspection", "Storm and hail damage", "Roof insurance claims", "Commercial roofing", "Flat roofs (TPO, EPDM, PVC)", "Roofing materials"], **({"telephone": PHONE} if PHONE else {}),
       "description": "Bedrock Roof is a free referral service that connects U.S. homeowners with independent local roofing contractors for inspections and quotes. Bedrock Roof does not perform roofing work."}

def fmt_phone(p):
    d = p[-10:]
    return f"({d[:3]}) {d[3:6]}-{d[6:]}"

def phone_link(cls="tel"):
    return f'<a class="{cls}" href="tel:{PHONE}">Call {fmt_phone(PHONE)}</a>' if PHONE else ""

import hashlib
GA_ID = os.environ.get("GA_ID", "")  # Google Analytics 4 measurement ID (G-XXXX). Empty = off.
CLARITY_ID = os.environ.get("CLARITY_ID", "zr11cur8tj")  # Microsoft Clarity project ID (session recordings + heatmaps). Empty = off.
# Third-party analytics load only when the visitor hasn't opted out (Do Not Track, Global Privacy Control, or our opt-out link).
_OK = "var n=navigator,o=n.doNotTrack==='1'||n.globalPrivacyControl;try{o=o||localStorage.getItem('no_track')}catch(e){}"
_GA = (f"var g=document.createElement('script');g.async=1;g.src='https://www.googletagmanager.com/gtag/js?id={GA_ID}';document.head.appendChild(g);"
       f"window.dataLayer=window.dataLayer||[];window.gtag=function(){{dataLayer.push(arguments)}};gtag('js',new Date());gtag('config','{GA_ID}');") if GA_ID else ""
_CL = ("(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;"
       f"t.src='https://www.clarity.ms/tag/'+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)}})(window,document,'clarity','script','{CLARITY_ID}');") if CLARITY_ID else ""
GA_TAG = f"<script>window.TRK=1;(function(){{{_OK}if(o)return;{_GA}{_CL}}})();</script>" if (GA_ID or CLARITY_ID) else ""
JS_V = hashlib.md5(open(os.path.join(ROOT, "assets", "site.js"), "rb").read()).hexdigest()[:8]
CSS_V = hashlib.md5(open(os.path.join(ROOT, "assets", "site.css"), "rb").read()).hexdigest()[:8]
DATA_JS_V = hashlib.md5(open(os.path.join(ROOT, "assets", "datahub.js"), "rb").read()).hexdigest()[:8]

def short_title(t):
    """Search results cut titles near 60 characters; drop the brand suffix on long ones so the topic stays visible."""
    return t[:-len(" | Bedrock Roof")] if len(t) > 60 and t.endswith(" | Bedrock Roof") else t

def page(path, title, desc, body, schema=None, crumbs=None, og_img=P["hero"]):
    url = SITE + path
    graph = [ORG, {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": BRAND, "publisher": {"@id": SITE + "/#org"}}]
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate([("Home", "/")] + crumbs)]})
    graph += schema or []
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u == path else ""}>{n}</a>' for u, n in NAV)
    robots = '<meta name="robots" content="noindex,nofollow">' if PREVIEW else '<meta name="robots" content="index,follow,max-image-preview:large">'
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(html.unescape(short_title(title)))}</title>
<meta name="description" content="{html.escape(html.unescape(desc))}">
{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{html.escape(html.unescape(title))}"><meta property="og:description" content="{html.escape(html.unescape(desc))}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{img(og_img, 1200, 630)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}"><script>document.documentElement.className+=" js"</script>{GA_TAG}
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, separators=(",", ":"))}</script>
</head><body>
<header class="top"><div class="wrap bar"><a class="logo" href="/">{LOGO}<span>Bedrock<b>Roof</b></span></a>
<nav class="nav" aria-label="Main">{nav}</nav>{phone_link()}<a class="btn sm" href="/get-quotes/">Get a free quote</a></div></header>
<main>{body}</main>
<footer class="foot"><div class="wrap fgrid">
<div><a class="logo" href="/">{LOGO}<span>Bedrock<b>Roof</b></span></a>
<p>A free referral service that connects homeowners across the U.S. with independent local roofing contractors.</p>
<p class="disc"><b>Bedrock Roof is not a roofing contractor</b> and does not perform, guarantee or warranty any roofing work. Contractors are independent businesses and may pay us for introductions. Always check a contractor's license, insurance and references before you sign anything.</p></div>
<div><h2 class="fh">Homeowners</h2><a href="/get-quotes/">Get a free quote</a><a href="/free-roof-inspection/">Free roof inspection</a><a href="/commercial-roof-inspection/">Commercial inspection</a><a href="/how-it-works/">How it works</a><a href="/roofers/">Find a roofer by state</a><a href="/faq/">FAQ</a></div>
<div><h2 class="fh">Guides</h2><a href="/roof-replacement-cost/">Roof replacement cost</a><a href="/roof-cost-calculator/">Roof cost calculator</a><a href="/roof-insurance-claim-checker/">Insurance claim checker</a><a href="/repair-or-replace-roof-quiz/">Repair or replace quiz</a><a href="/roof-life-calculator/">Roof life calculator</a><a href="/roof-repair-cost/">Roof repair cost</a><a href="/choosing-a-roofer/">How to choose a roofer</a><a href="/storm-damage/">After storm damage</a><a href="/hail-damage-roof/">Hail damage</a><a href="/roof-leak/">Roof leaks</a><a href="/roof-insurance-claim/">Filing a roof claim</a><a href="/roofing-scams/">Roofing scams</a><a href="/roofing-materials/">Roofing materials</a><a href="/roofing-glossary/">Roofing glossary</a><a href="/guides/">All guides</a></div>
<div><h2 class="fh">Company</h2><a href="/about/">About us</a><a href="/partners/">Partners: refer a client</a><a href="/editorial-policy/">Editorial policy</a><a href="/privacy/">Privacy policy</a><a href="/terms/">Terms of use</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div><div class="wrap legal">&copy; 2026 {BRAND}. Photos from <a href="https://unsplash.com" rel="nofollow">Unsplash</a>, shown for illustration.</div></footer>
<a class="mbar" href="/get-quotes/" data-mbar>Get a free roof quote</a>
<script src="/assets/site.js?v={JS_V}" defer></script>
</body></html>
"""

FORM = """<form class="qform qsteps" novalidate data-form data-clarity-mask="true">
<h2>{h}</h2><p class="lead">Free, no obligation. Takes about 30 seconds.</p>
<div class="s1">
<fieldset class="need"><legend>What do you need?</legend>
<label><input type="radio" name="need" value="replacement" checked><span>New roof</span></label>
<label><input type="radio" name="need" value="repair"><span>Repair or leak</span></label>
<label><input type="radio" name="need" value="storm"><span>Storm damage</span></label>
<label><input type="radio" name="need" value="inspection"><span>Inspection</span></label>{solchip}</fieldset>
<label for="{p}a">ZIP code of the property</label><input id="{p}a" name="a" required inputmode="numeric" maxlength="5" autocomplete="postal-code" placeholder="12345">
<p class="err e1" role="alert" hidden></p>
<button class="btn full nx" type="button" data-next>Next: get my free quote &rarr;</button>
</div>
<div class="s2">
<p class="back"><button type="button" class="lnk" data-back>&larr; Back</button> <span data-sum></span></p>
<p class="est" data-est hidden></p>
<fieldset class="need prop"><legend>Property type</legend>
<label><input type="radio" name="prop" value="home" checked><span>Home</span></label>
<label><input type="radio" name="prop" value="commercial"><span>Commercial</span></label>
<label><input type="radio" name="prop" value="multifamily"><span>Apts / HOA</span></label></fieldset>
{solchk}<label for="{p}n">Full name</label><input id="{p}n" name="n" required maxlength="40" autocomplete="name" placeholder="Jane Smith">
{contact}
<label for="{p}m">Anything the roofer should know? <span class="opt">(optional)</span></label><input id="{p}m" name="m" maxlength="45" autocomplete="off" placeholder="e.g. leak in the kitchen, roof is 20 years old">
<p class="err" role="alert" hidden></p>
<button class="btn full" type="submit">Get my free quote</button>
<ol class="nextsteps"><li>We send your request to one independent roofer who serves your ZIP code.</li><li>They call, text or email to set up a free inspection.</li><li>You get a written quote. You never have to hire them.</li></ol>
<p class="fine">By tapping &ldquo;Get my free quote&rdquo; you agree that Bedrock Roof may share your request with an independent roofing contractor serving your ZIP code{solfine}, and that Bedrock Roof and that contractor {consent} Consent is not a condition of any purchase. Msg &amp; data rates may apply. Reply STOP to opt out. See our <a href="/privacy/">privacy policy</a>.</p>
</div>
<ul class="trust"><li>100% free</li><li>No obligation</li><li>One local roofer, not a flood of calls</li><li>Never sold to marketing lists</li></ul>
</form>
<div class="okbox" hidden><h2>Thanks, we got your request.</h2><p>A local roofer should reach out soon by call, text or email. If we can't find a roofer serving your area, we'll let you know.</p><p><a href="/choosing-a-roofer/">While you wait: 7 questions to ask any roofer &rarr;</a></p></div>"""

# Solar flag (growth experiment 2026-12-19): a "roof check before solar" need chip and an optional
# "also interested in solar" checkbox. site.js tags those leads SOLAR (email subject, Supabase name, source "|solar=1").
# page_dates() strips these three bits so adding them doesn't re-date every page.
SOLAR_CHIP = '\n<label class="sol"><input type="radio" name="need" value="solar"><span>Roof check before solar</span></label>'
SOLAR_CHK = '<label class="solchk"><input type="checkbox" name="sol" value="1"><span>Also interested in solar panels? <span class="opt">(we can pass your request to one solar installer too)</span></span></label>\n'
SOLAR_FINE = ' (and, if you ask about solar, one solar installer)'
FORM = FORM.replace("{solchip}", SOLAR_CHIP).replace("{solchk}", SOLAR_CHK).replace("{solfine}", SOLAR_FINE)

# Phone or email (growth experiment 2026-12-24): the quote forms take a 10-digit phone OR an email (checked in site.js).
# CONTACT_SWAPS lists (new text, text before) so page_dates() doesn't re-date every page for a form change.
CONTACT = ('<label for="{p}p">Mobile phone <span class="opt">(or just give an email below)</span></label><input id="{p}p" name="p" type="tel" inputmode="tel" maxlength="20" autocomplete="tel" placeholder="(555) 555-5555">\n'
           '<label for="{p}e">Email <span class="opt">(optional if you gave a phone)</span></label><input id="{p}e" name="e" type="email" inputmode="email" maxlength="80" autocomplete="email" placeholder="you@example.com">')
CONTACT_OLD = '<label for="{p}p">Mobile phone <span class="opt">(the roofer calls or texts to set a time)</span></label><input id="{p}p" name="p" required type="tel" inputmode="tel" maxlength="20" autocomplete="tel" placeholder="(555) 555-5555">'
QCONTACT_OLD = '<label for="qcp">Mobile phone</label><input id="qcp" name="p" required type="tel" inputmode="tel" maxlength="20" autocomplete="tel" placeholder="(555) 555-5555">'
CONSENT = 'may contact you about your roof by email or, if you give a phone number, by call or text at that number, including by automated means.'
CONTACT_SWAPS = [(CONTACT.replace("{p}", "qc"), QCONTACT_OLD), (CONTACT, CONTACT_OLD),
    (CONSENT, 'may call or text you at the number you entered about your roof, including by automated means.'),
    ('reach out soon by call, text or email', 'reach out soon, usually by call or text'),
    ('The roofer calls, texts or emails you to book', 'The roofer calls or texts you to book'),
    ('a local roofer will get back to you with a free second opinion', 'a local roofer will call or text you with a free second opinion')]
FORM = FORM.replace("{contact}", CONTACT).replace("{consent}", CONSENT)

def undo_contact(body):
    """The page with the pre-12-24 form wording, for page_dates() only."""
    for new, old in CONTACT_SWAPS + es.CONTACT_SWAPS:
        if "{p}" in new: body = re.sub(re.escape(new).replace(re.escape("{p}"), r"(\w+?)", 1).replace(re.escape("{p}"), r"\1"), lambda m: old.replace("{p}", m.group(1)), body)
        else: body = body.replace(new, old)
    return body

def zipgo(label="Get a free quote from a local roofer"):
    """Small ZIP box for page heroes. With JS it fills the page's quote form and opens step 2;
    without JS (or on pages with no form) it sends the visitor to /get-quotes/?zip=12345."""
    return (f'<form class="zipgo" action="/get-quotes/" method="get" novalidate data-zipgo data-clarity-mask="true"><label for="zg">{label}</label>'
            '<div class="zrow"><input id="zg" name="zip" required inputmode="numeric" maxlength="5" autocomplete="postal-code" placeholder="Your ZIP code">'
            '<button class="btn" type="submit">Get my free quote</button></div><p class="err" role="alert" hidden></p>'
            '<p class="zfine">Free &middot; No obligation &middot; One local roofer</p></form>')

def guess_need(path):
    """Most likely need for a guide topic (pre-selected in its quote form; visitors can change it)."""
    if path in ("/roof-repair-or-replace/", "/roof-replacement-cost/", "/repair-or-replace-roof-quiz/", "/roof-life-calculator/"): return "replacement"
    if path == "/insurance-roof-replacement/": return "storm"
    if "solar" in path: return "solar"
    for n, keys in (("inspection", ("inspection",)), ("storm", ("storm", "hail", "claim", "insurance", "tarp", "wind", "adjuster", "tree-fell")),
                    ("repair", ("leak", "repair", "flashing", "ice-dams", "algae", "emergency", "missing-shingles", "cracked", "curling", "nail-pops", "sagging", "pipe-boot", "ridge-cap", "granules", "ceiling-water-stain", "animals-in-roof"))):
        if any(k in path for k in keys): return n
    return "replacement"

def form(h="Get a free roof quote", p="q", prop="home", need="replacement"):
    f = FORM.format(h=h, p=p)
    if need != "replacement":
        f = f.replace('value="replacement" checked', 'value="replacement"').replace(f'name="need" value="{need}"', f'name="need" value="{need}" checked')
    if prop != "home":
        f = f.replace('value="home" checked', 'value="home"').replace(f'value="{prop}"', f'value="{prop}" checked')
    return '<div class="card" id="quote">' + f + '</div>'

QCHECK = """<div class="card qcheck" id="qcheck"><form class="qform" novalidate data-form data-clarity-mask="true">
<h2>Already have a roofing quote?</h2><p class="lead">Not sure it's fair? Send us the price and what's included and a local roofer will get back to you with a free second opinion. No obligation.</p>
<input type="radio" name="need" value="second opinion on a quote" checked hidden>
<div class="row"><div><label for="qcn">Full name</label><input id="qcn" name="n" required maxlength="40" autocomplete="name" placeholder="Jane Smith"></div>
<div><label for="qca">ZIP code</label><input id="qca" name="a" required inputmode="numeric" maxlength="5" autocomplete="postal-code" placeholder="12345"></div></div>
{qcontact}
<label for="qcm">Quoted price and what it covers <span class="opt">(optional)</span></label><input id="qcm" name="m" maxlength="45" autocomplete="off" placeholder="e.g. $14,500, full tear-off, architectural">
<p class="err" role="alert" hidden></p>
<button class="btn full" type="submit">Get a free second opinion</button>
<p class="fine">By tapping &ldquo;Get a free second opinion&rdquo; you agree that Bedrock Roof may share your request with an independent roofing contractor serving your ZIP code, and that Bedrock Roof and that contractor {consent} Consent is not a condition of any purchase. Msg &amp; data rates may apply. Reply STOP to opt out. See our <a href="/privacy/">privacy policy</a>.</p>
</form><div class="okbox" hidden><h2>Thanks, we got it.</h2><p>A local roofer should reach out soon by call, text or email, to go over your quote.</p></div></div>"""
QCHECK = QCHECK.replace("{qcontact}", CONTACT.replace("{p}", "qc")).replace("{consent}", CONSENT)

def cta(t="Ready for a quote?", s="Tell us about your roof and a local roofer will reach out. Free, no obligation."):
    return f'<section class="cta"><div class="wrap"><h2>{t}</h2><p>{s}</p><a class="btn lg" href="/get-quotes/">Get a free quote</a></div></section>'

def faq_block(items, h="Frequently asked questions"):
    out = "".join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in items)
    return f'<section class="faq wrap narrow" id="faq"><h2>{h}</h2>{out}</section>'

def faq_schema(items):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}

import datetime as _dt0
def _early_cta(body, com=False):
    bar = ('<div class="ctabar"><p>' + ("Want a real number for your building?" if com else "Want a real price for your roof?") +
           ' A local roofer can inspect it and give you a free written quote.</p><a class="btn" href="#quote">Get a free quote</a></div>')
    if body.lstrip().startswith('<div class="callout'):
        i = body.index("</div>") + len("</div>")
        return body[:i] + bar + body[i:]
    return bar + body

COM_EXTRA, CMP_EXTRA = set(), set()  # filled from guides7a (building types) and guides7b (comparisons)
def article(path, title, h1, desc, intro, body, crumb, photo, faq=None):
    sch = [{"@type": "Article", "headline": h1, "description": desc, "datePublished": "@@PUB@@", "dateModified": "@@MOD@@",
            "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path,
            "image": img(photo, 1200, 630)}]
    if faq: sch.append(faq_schema(faq))
    _com = path.startswith("/commercial") or path in ("/flat-roof-types/", "/tpo-vs-epdm/", "/hoa-roof-replacement/") or path in COM_EXTRA
    _fh = {"/free-roof-inspection/": "Request your free roof inspection", "/commercial-roof-inspection/": "Request a free commercial roof inspection"}.get(path)
    _calc = path == "/roof-cost-calculator/"
    _zg = "" if _calc else zipgo("Get a free commercial roof quote" if _com else "Get a free quote from a local roofer")
    _top = body if _calc else '<figure class="lead-img">' + pic(photo, h1, 1200, 0.5, lazy=False, sizes="(min-width:760px) 720px, 100vw") + '</figure>' + _early_cta(body, _com)
    b = f"""<section class="phero"><div class="wrap narrow"><p class="kick">{"Commercial roofing" if path.startswith("/commercial") or path == "/flat-roof-types/" or path in COM_EXTRA else ("Comparison" if path in CMP_EXTRA else "Homeowner guide")}</p><h1>{h1}</h1><p class="sub">{intro}</p>{_zg}<p class="meta">Updated <time datetime="@@MOD@@">@@MODH@@</time> &middot; By the {BRAND} team</p></div></section>
<div class="wrap narrow prose">{_top}</div>
<div class="wrap narrow inform">{form(_fh or ("Talk to a commercial roofer" if _com else "Get a free quote from a local roofer"), "a", "commercial" if _com else "home", "inspection" if _fh else guess_need(path))}</div>
<div class="wrap narrow inform">{"" if _com else QCHECK}</div>
<div class="wrap narrow prose"><h2>Related guides</h2><p class="links">RELATED</p></div>
NEARCITIES
{faq_block(faq) if faq else ''}{cta()}"""
    return page(path, title, desc, b, sch, [(crumb, path)], og_img=photo)

# ------------------------------------------------------------------ pages
HOME_FAQ = [
 ("Is Bedrock Roof free for homeowners?", "Yes. You never pay Bedrock Roof anything. Roofing contractors may pay us for introductions, which is how we keep the service free for you."),
 ("Is Bedrock Roof a roofing company?", "No. We are a referral service. We don't install or repair roofs. We connect you with an independent local roofing contractor, and any work is between you and that contractor."),
 ("How many roofers will contact me?", "We try to match each request with one local roofer instead of sending your number to a long list of companies. You can always get more quotes on your own, and we recommend at least two or three for a full replacement."),
 ("Do I have to hire the roofer?", "No. The inspection and quote are free and there's no obligation to hire anyone."),
 ("Do you help with commercial roofs?", "Yes. Owners and managers of commercial buildings, apartments, condos and HOAs can request a free inspection and quote from an independent commercial roofer. See our <a href=\"/commercial-roofing/\">commercial roofing guide</a>."),
 ("Which areas do you serve?", "Homeowners anywhere in the United States can send a request. If we can't find a roofer serving your ZIP code, we'll tell you."),
 ("Can a roofer help with an insurance claim?", "Many roofers will document storm damage with photos and a written estimate you can give your insurer. Whether a claim is covered is up to your insurance company, and nobody can promise approval."),
]

home = f"""
<section class="hero">{pic(P['hero'], 'Suburban house with a newly replaced asphalt shingle roof', 1600, 0.5625, 'bg', lazy=False, sizes='100vw')}
<div class="wrap hgrid"><div class="hcopy"><p class="kick light">Free roof quotes, anywhere in the U.S.</p>
<h1 data-city>Need a new roof? Get a free quote from a local roofer.</h1>
<p class="sub">Tell us what's going on with your roof. We'll connect you with an independent roofing contractor near you for a free inspection and a written quote.</p>
<ul class="ticks"><li>Free for homeowners</li><li>No obligation to hire</li><li>One local roofer, not a flood of calls</li></ul>
<p class="qlink"><a href="#qcheck">Already have a quote? Get a free second opinion &rarr;</a> or <a href="/roof-quote-checker/">check if it&rsquo;s fair</a><br><a href="/roof-cost-calculator/">Or estimate your roof cost in 20 seconds &rarr;</a></p></div>
{form()}</div></section>

<section class="band"><div class="wrap three">
<div><h3>Replacement</h3><p>Old, curling or missing shingles? Get a written quote for a full tear-off and new roof.</p></div>
<div><h3>Repairs and leaks</h3><p>Water stains on the ceiling or a drip in the attic? Get a roofer out before it spreads.</p></div>
<div><h3>Storm damage</h3><p>Hail or wind damage? A roofer can inspect and document it for your insurance claim.</p></div></div>
<div class="wrap"><p class="center"><b>Own or manage a commercial building, apartments or an HOA?</b> We connect you with commercial roofers too. <a href="/commercial-roofing/">Commercial roofing &rarr;</a></p></div></section>

<section class="how wrap"><p class="kick">How it works</p><h2>Three simple steps</h2><div class="steps">
<div class="step"><b>1</b><h3>Tell us about your roof</h3><p>Pick what you need and enter your name, phone and ZIP code.</p></div>
<div class="step"><b>2</b><h3>A local roofer reaches out</h3><p>An independent contractor serving your area calls or texts to book a free inspection.</p></div>
<div class="step"><b>3</b><h3>Get a written quote</h3><p>Compare it, ask questions and decide on your own time. No pressure, no obligation.</p></div>
</div><p class="center"><a href="/how-it-works/">More about how it works &rarr;</a></p></section>

<section class="wrap narrow"><p class="kick">Why homeowners use Bedrock Roof</p><h2>Straight answers, no runaround</h2>
<div class="feat"><div><h3>Honest about how we work</h3><p>We're a referral service, not a contractor, and we say so on every page. Roofers may pay us for introductions. You never do.</p></div>
<div><h3>Your number isn't blasted out</h3><p>We aim to share your request with one roofer serving your ZIP code, not a dozen.</p></div>
<div><h3>Know what to check</h3><p>Our free guides show you how to verify a license and insurance, read a quote and spot red flags.</p></div></div></section>

<section class="wrap narrow inform">{QCHECK}</section>

<section class="cities wrap"><p class="kick">Find a roofer near you</p><h2>Popular cities</h2><p class="chips">TOPCITIES</p><p><a href="/roofers/">All states and cities &rarr;</a></p>RECENTCITIES</section>

<section class="guides wrap"><p class="kick">Free homeowner guides</p><h2>Know before you hire</h2><div class="gcards">
<a class="gcard" href="/roof-cost-calculator/">{pic(P['tearoff'], 'Old shingles being removed', 720, 0.6)}<h3>What will a new roof cost?</h3><p>Free calculator: a ballpark range by home size, pitch and material in 20 seconds.</p></a>
<a class="gcard" href="/choosing-a-roofer/">{pic(P['crew3'], 'Roofing crew on a residential roof', 720, 0.6)}<h3>How to choose a roofer</h3><p>Check the license, insurance and warranty, and the red flags to avoid.</p></a>
<a class="gcard" href="/storm-damage/">{pic(P['roofsky'], 'Roof against a blue sky', 720, 0.6)}<h3>What to do after storm damage</h3><p>Safety, photos, insurance and how to avoid storm chasers.</p></a>
</div></section>
{faq_block(HOME_FAQ)}
{cta()}"""

how = f"""<section class="phero"><div class="wrap narrow"><p class="kick">How it works</p><h1>How Bedrock Roof works</h1><p class="sub">A free, simple way to get a roofer out to look at your roof. Here's exactly what happens, and how we're paid.</p>{zipgo()}</div></section>
<div class="wrap narrow prose">
<h2>1. You send a request</h2><p>Choose what you need (new roof, repair, storm damage or inspection) and enter your name, mobile number and ZIP code. A short note helps the roofer come prepared.</p>
<h2>2. We match you with a local roofer</h2><p>We pass your request to an independent roofing contractor that serves your ZIP code. We aim to send each request to one roofer so your phone doesn't ring off the hook. If we can't find anyone in your area, we'll let you know.</p>
<h2>3. The roofer contacts you</h2><p>The roofer calls or texts to set up a free inspection. They'll look at the roof, answer your questions and give you a written quote.</p>
<h2>4. You decide</h2><p>There's no obligation. Compare the quote with others, check the contractor's license and insurance (<a href="/choosing-a-roofer/">here's how</a>) and hire only if it's right for you. Any contract is between you and the roofer.</p>
<figure>{pic(P['home3'], 'Farmhouse with a wrap-around porch', 1200, 0.5, sizes='(min-width:760px) 720px, 100vw')}</figure>
<h2>How we make money</h2><p>Bedrock Roof is free for homeowners. Roofing contractors may pay us a fee for introductions to homeowners who asked to be contacted. That fee never gets added to your bill by us, and it doesn't change your right to say no.</p>
<h2>What we are not</h2><p>We are not a roofing contractor and we don't perform, inspect, guarantee or warranty roofing work. We don't handle insurance claims and can't promise any claim will be approved. Roofers are independent businesses, so always verify a roofer's license and insurance yourself before signing.</p>
</div>{cta()}"""

def state_money(rpp):
    f = rpp / 100
    return dict(avg=int(round(9500 * f / 500) * 500), lo=int(round(5800 * f / 100) * 100), hi=int(round(46000 * f / 1000) * 1000),
                rep=int(round(1155 * f / 50) * 50), rlo=int(round(393 * f / 10) * 10), rhi=int(round(1934 * f / 10) * 10))

def _cost_by_state_table():
    rows = []
    for st in sorted(STATES, key=lambda k: STATES[k][0]):
        nm = STATES[st][0]; m = state_money(STATE_NOTES[st]["rpp"])
        rows.append(f'<tr><td><a href="/roofers/{slug(nm)}/">Roof replacement cost in {nm}</a></td><td>${m["avg"]:,}</td><td>${m["lo"]:,} to ${m["hi"]:,}</td><td>${m["rep"]:,}</td></tr>')
    return ('<table class="snap"><thead><tr><th>State</th><th>Typical new roof</th><th>Most jobs</th><th>Typical repair</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table>")

def _cost_by_size_table():
    out = []
    for sq in (10, 15, 20, 25, 30, 40):
        a = sq * 100
        out.append(f"<tr><td>{sq} squares ({a:,} sq ft)</td><td>${a*4:,} to ${a*11:,}</td><td>${a*9:,} to ${a*26:,}</td></tr>")
    return ('<table class="snap"><thead><tr><th>Roof size</th><th>Asphalt shingles</th><th>Metal</th></tr></thead><tbody>' + "".join(out) + "</tbody></table>")

cost_faq = [
 ("What's the average cost to replace a roof?", "About $9,600, according to Angi's October 2026 update, with most homeowners paying between about $5,900 and $13,400. Large roofs and materials such as tile or slate can cost several times that."),
 ("How much does a roof cost per square foot?", "About $4 to $11 per square foot for a typical replacement, according to Angi data cited by NerdWallet. Premium materials like slate and clay tile cost more."),
 ("Is $20,000 too much for a new roof?", "Not necessarily. On a 28-square roof, $20,000 is about $714 per square, inside the usual $400 to $1,100 range for asphalt shingles. On a 14-square roof it is about $1,429 per square, which is high for asphalt. Divide the quote by the number of squares before you judge it."),
 ("Why are my quotes so different?", "Quotes vary with the materials, how many layers come off, whether decking needs replacing, ventilation and flashing work, the warranty offered, and the contractor's overhead. Ask each roofer to itemize so you compare the same scope."),
 ("How much does a new roof cost for a 2,000 sq ft house?", "A 2,000 sq ft single-story house usually has about 2,300 to 3,100 sq ft of roof once overhangs and pitch are added, so asphalt shingles typically run about $9,000 to $34,000 at $4 to $11 per square foot. A two-story house with the same living space has about half the roof area and costs much less. Our <a href=\"/roof-cost-calculator/\">roof cost calculator</a> does this math for your home."),
 ("How much does a roofing square cost?", "A roofing square is 100 square feet of roof. At the national $4 to $11 per square foot for a typical asphalt roof, that is about $400 to $1,100 per square installed, including labor."),
 ("Which state has the cheapest roof replacement?", "Prices track local costs. By our estimate, states with the lowest overall price levels, such as Mississippi, Arkansas, West Virginia and Alabama, typically come in around $8,000 to $8,500 for a new roof, while Hawaii, Massachusetts, New Jersey, New York, Washington state and Washington, D.C. run about $10,500. See the state table above."),
 ("Does homeowners insurance pay for a roof replacement?", "Only for sudden covered damage such as hail, wind or a fallen tree, not for age or wear. If a claim is approved you usually pay your deductible. See <a href=\"/insurance-roof-replacement/\">when insurance pays for a new roof</a>."),
 ("How much does a commercial roof replacement cost?", "Commercial single-ply roofs (TPO, EPDM, PVC) run about $9 to $15 per square foot with tear-off, so a 10,000 sq ft building is roughly $94,000 to $154,000. See <a href=\"/commercial-roof-replacement-cost/\">commercial roof replacement cost</a>."),
]
cost = article("/roof-replacement-cost/", "Roof Replacement Cost 2026: Prices by Size, Material & State", "How much does a roof replacement cost?",
 "Roof replacement cost in 2026: about $9,600 on average ($4 to $11 per sq ft). Prices by roof size, material and all 50 states, plus how to compare quotes.",
 "Here are typical national price ranges, the factors that move the number up or down, and how to compare quotes so you're not overpaying.",
 """<div class="callout"><b>Quick answer:</b> A full roof replacement in the U.S. averages about <b>$9,600</b>, and most homeowners pay between about <b>$5,900 and $13,400</b>. Large, steep or premium-material roofs can reach $46,000 or more. The usual price is <b>$4 to $11 per square foot</b> of roof. <span class="src">Sources: <a href="https://www.angi.com/articles/how-much-does-roof-replacement-cost.htm" rel="nofollow noopener">Angi, updated October 2026</a> (32,999 projects); <a href="https://www.nerdwallet.com/article/mortgage/roof-replacement-cost" rel="nofollow noopener">NerdWallet</a>.</span></div>
<p><a class="btn" href="/roof-cost-calculator/">Estimate your roof with our free calculator &rarr;</a></p>
<h2 id="above-average">Why your quote may be well above the average</h2>
<p>An "average" roof is smaller than many people expect. At $4 to $11 per square foot, $9,600 buys roughly 900 to 2,400 square feet of roof. A single-story house with 2,000 square feet of living space often has 2,300 to 3,100 square feet of roof, so a quote of $15,000 or $20,000 can be perfectly normal.</p>
<p>Compare the price <b>per square</b> instead. Divide the quote by the number of roofing squares written on it:</p>
<table class="snap"><thead><tr><th>Example quote</th><th>Roof size</th><th>Price per square</th><th>Where it falls</th></tr></thead><tbody>
<tr><td>$9,800</td><td>14 squares</td><td>$700</td><td>Middle of the $400 to $1,100 range</td></tr>
<tr><td>$16,800</td><td>28 squares</td><td>$600</td><td>Lower per square, though the total is higher</td></tr>
<tr><td>$18,200</td><td>14 squares</td><td>$1,300</td><td>Above the usual asphalt range: ask why</td></tr></tbody></table>
<p>If the quote doesn't list squares, ask. Our free <a href="/roof-quote-checker/">roof quote checker</a> does this comparison for you.</p>
<h2>What drives the cost</h2>
<ul><li><b>Roof size.</b> Roofers price by the "square" (100 sq ft of roof). Your roof area is usually larger than your home's floor area.</li>
<li><b>Material.</b> Asphalt shingles are the most affordable. Metal, wood shakes, clay or concrete tile and slate cost more but can last longer.</li>
<li><b>Pitch and complexity.</b> Steep roofs, multiple levels, chimneys, skylights and valleys take more labor. NerdWallet notes steep pitches can add roughly $1,000 to $3,000.</li>
<li><b>Tear-off and repairs.</b> Removing old layers and replacing rotted decking adds cost. Ask how decking repairs are priced before you sign.</li>
<li><b>Labor and location.</b> Labor is often more than half the bill and is higher in high-cost areas and after big storms. Angi puts roofing workers at $40 to $90 an hour each, with at least two on site. <span class="src">Source: <a href="https://www.angi.com/articles/how-much-does-roof-replacement-cost.htm" rel="nofollow noopener">Angi, updated October 2026</a>.</span></li>
<li><b>Permits and warranty.</b> Many areas require a permit. Extended manufacturer warranties are optional extras.</li></ul>
<h2 id="size">Roof replacement cost by roof size</h2>
<p>Roofers price by the "square," 100 square feet of roof. Your roof is usually bigger than your floor plan because of overhangs and pitch: a 2,000 sq ft single-story home often has 23 to 31 squares of roof, while a two-story home with the same living space has about half that.</p>
""" + _cost_by_size_table() + """
<p class="small">Asphalt uses the national $4 to $11 per sq ft installed range (Angi via NerdWallet). Metal adds the difference in material cost per that source, about $9 to $26 per sq ft installed. Steep roofs can add $1,000 to $3,000.</p>
<h2 id="material">Roof replacement cost by material</h2>
<table class="snap"><thead><tr><th>Material</th><th>Estimated installed cost</th><th>2,000 sq ft roof</th><th>Good to know</th></tr></thead><tbody>
<tr><td><a href="/asphalt-shingle-roofing/">Asphalt shingle</a></td><td>$4 to $11 / sq ft</td><td>$8,000 to $22,000</td><td>Most common in the U.S. and the most budget-friendly.</td></tr>
<tr><td><a href="/synthetic-roofing/">Synthetic shingle</a></td><td>$8 to $22 / sq ft</td><td>$16,000 to $44,000</td><td>Looks like slate or shake at less weight.</td></tr>
<tr><td><a href="/cedar-shake-roof/">Wood shake</a></td><td>$9 to $25 / sq ft</td><td>$18,000 to $50,000</td><td>Natural look. Needs more upkeep and may face fire-code limits.</td></tr>
<tr><td><a href="/metal-roof-cost/">Metal</a></td><td>$9 to $26 / sq ft</td><td>$18,000 to $52,000</td><td>Long-lasting and sheds snow and rain well. Costs more up front.</td></tr>
<tr><td><a href="/tile-roof-cost/">Clay or concrete tile</a></td><td>$13 to $30 / sq ft</td><td>$26,000 to $60,000</td><td>Popular in warm climates. Heavy, so the structure must support it.</td></tr>
<tr><td><a href="/slate-roof-cost/">Slate</a></td><td>$13 to $40 / sq ft</td><td>$26,000 to $80,000</td><td>Premium and very long-lived. Needs a specialist installer.</td></tr></tbody></table>
<p class="small">Estimates add each material's cost difference over asphalt (NerdWallet, citing Angi) to the $4 to $11 installed asphalt range, the same method as our <a href="/roof-cost-calculator/">calculator</a>. Treat them as ballparks.</p>
<h2 id="state">Roof replacement cost by state</h2>
<p>Labor and materials cost more in some states than others. This table scales the national average by each state's overall price level (U.S. Bureau of Economic Analysis Regional Price Parities), rounded. Click a state for its storm risks, roofer licensing rules and city guides.</p>
""" + _cost_by_state_table() + """
<h2 id="extras">Extra costs to ask about</h2>
<ul><li><b>Rotted decking:</b> usually priced per sheet of plywood or OSB; ask for the per-sheet price in writing. See <a href="/roof-decking-replacement/">roof decking replacement</a>.</li>
<li><b>Extra layers:</b> tearing off two or more old layers costs more than one. See <a href="/roof-overlay-vs-tear-off/">overlay vs. tear-off</a>.</li>
<li><b>Permit:</b> about $100 to $1,400 depending on the city (<a href="https://www.angi.com/articles/how-much-does-roof-replacement-cost.htm" rel="nofollow noopener">Angi, updated October 2026</a>). See <a href="/roof-replacement-permit/">roof replacement permits</a>.</li>
<li><b>Extended warranty:</b> about $500 to $5,000. See <a href="/roof-warranty/">roof warranties</a>.</li>
<li><b>Gutters, skylights and solar:</b> priced separately. See <a href="/gutter-replacement/">gutter replacement</a> and <a href="/solar-panel-removal-reinstall/">solar panel removal and reinstall</a>.</li></ul>
<p><a class="btn" href="#quote">Get a free written quote from a local roofer &rarr;</a></p>
<h2>How to compare quotes</h2>
<ol><li>Get at least two or three written quotes for a full replacement.</li>
<li>Make sure each one covers the same scope: tear-off, underlayment, flashing, vents, drip edge, cleanup and disposal.</li>
<li>Ask how decking replacement is priced (per sheet is common).</li>
<li>Compare warranties: the manufacturer's warranty on materials and the contractor's warranty on workmanship.</li>
<li>Be wary of a quote far below the others. It may leave things out.</li></ol>
<h2 id="solar">Replacing the roof before solar panels?</h2>
<p>If panels are in your plans, do the roof first when it is more than about halfway through its life. Taking an existing system off and putting it back runs about $200 to $300 per panel, so 20 panels adds roughly $4,000 to $6,000 to a later roof job. <span class="src">Source: EnergySage, via our guide to <a href="/solar-panel-removal-reinstall/">solar panel removal and reinstall</a>.</span> See <a href="/replace-roof-before-solar/">should you replace your roof before solar?</a></p>
<h2>Can insurance pay for it?</h2><p>It may cover sudden damage such as hail, wind or a fallen tree, but not age or wear. Check two things in your policy: the deductible, and whether the roof is covered at <b>replacement cost</b> or <b>actual cash value</b>. Actual cash value subtracts depreciation, so an older roof can pay out far less than a new one costs. No roofer can promise approval. See <a href="/recoverable-depreciation/">recoverable depreciation</a> and <a href="/storm-damage/">what to do after storm damage</a>.</p>""",
 "Roof replacement cost", P["tearoff"], cost_faq)

choose_faq = [
 ("How do I check a roofer's license?", "Search your state's contractor licensing board website using the company's name or license number. Licensing rules vary by state, and in some states roofers are licensed by the city or county instead."),
 ("Should I pay a deposit up front?", "A reasonable deposit for materials is common, but be cautious with anyone who wants most or all of the money before work starts, or wants cash only. Check whether your state limits deposits."),
 ("How many quotes should I get?", "For a full replacement, two or three written quotes covering the same scope is a good rule of thumb."),
 ("How do I find a good roofer near me?", "Start with roofers that have a local address and a few years of history in your area, check their license and insurance, read reviews on more than one independent site, and ask neighbors who reroofed recently. You can also <a href=\"/get-quotes/\">request a free quote</a> and we'll try to match you with one independent local roofer."),
 ("Is the cheapest roofing quote a bad sign?", "Not always, but a price far below the others often means something is missing: underlayment, new flashing, decking allowance, permit or cleanup. Compare quotes line by line before deciding."),
 ("Should I use a roofer my insurance company recommends?", "You can, but you usually aren't required to. You can choose your own licensed contractor and share their estimate with your adjuster."),
 ("What is a manufacturer-certified roofer?", "Shingle makers like GAF, Owens Corning and CertainTeed certify roofers who meet their training and business requirements. Certified installers can often offer longer system warranties. See <a href=\"/roofer-certifications/\">roofer certifications</a>."),
]
choose = article("/choosing-a-roofer/", "How to Choose a Roofer: Checklist and Red Flags | Bedrock Roof", "How to choose a roofer you can trust",
 "A homeowner checklist for hiring a roofing contractor: license, insurance, written estimates, warranties and red flags.",
 "A roof is one of the biggest repairs most homeowners ever pay for. Use this checklist before you sign with anyone, including any roofer you meet through us.",
 """<h2>Before you hire: the checklist</h2>
<ol><li><b>Check the license.</b> Look the company up on your state contractor licensing board, or your city or county if your state doesn't license roofers. Make sure the name matches the contract.</li>
<li><b>Ask for proof of insurance.</b> Ask for certificates of general liability and workers' compensation insurance, and call the insurer to confirm they're current.</li>
<li><b>Look for a local address and track record.</b> A real business address, reviews on independent sites and references from recent jobs near you.</li>
<li><b>Get it in writing.</b> A detailed written estimate with materials, scope, cleanup, timeline, permit and payment schedule.</li>
<li><b>Understand the warranty.</b> Ask about both the manufacturer's material warranty and the contractor's workmanship warranty, and get both in writing.</li>
<li><b>Confirm the permit.</b> Ask who pulls the permit. In most places it should be the contractor.</li>
<li><b>Pay sensibly.</b> Avoid paying most of the cost up front or in cash. Pay by check or card so there's a record.</li></ol>
<h2>Red flags</h2>
<ul><li>Knocking on doors right after a storm and pressing you to sign that day.</li>
<li>Offering to "cover" or waive your insurance deductible. That can be insurance fraud in many states.</li>
<li>No license number, no written estimate, or a contract with blanks in it.</li>
<li>Asking you to sign over insurance benefits before you understand what you're agreeing to.</li>
<li>A price far below every other quote.</li></ul>
<h2>7 questions to ask any roofer</h2>
<ol><li>What's your license number, and can I see your insurance certificates?</li><li>Will you pull the permit?</li><li>Who will be on the roof: your crew or subcontractors?</li><li>What exactly does the quote include, and how is rotted decking priced?</li><li>What warranties do I get, and who backs them?</li><li>How long will the job take and how do you protect my yard and gutters?</li><li>Can I talk to two customers whose roofs you did this year?</li></ol>
<h2>How to compare roofing quotes</h2>
<table class="snap"><thead><tr><th>Line item</th><th>What to check</th></tr></thead><tbody>
<tr><td>Tear-off</td><td>Full tear-off or overlay, and how many layers come off. See <a href="/roof-overlay-vs-tear-off/">overlay vs tear-off</a>.</td></tr>
<tr><td>Shingle or material</td><td>Brand, product line and color, not just "architectural".</td></tr>
<tr><td>Underlayment</td><td>Synthetic or felt, and ice-and-water barrier at eaves and valleys.</td></tr>
<tr><td>Decking</td><td>Price per sheet for rotted plywood, since it's only found after tear-off. See <a href="/roof-decking-replacement/">decking replacement</a>.</td></tr>
<tr><td>Flashing and vents</td><td>New drip edge, pipe boots and step flashing, or reused.</td></tr>
<tr><td>Permit and cleanup</td><td>Who pulls the permit, dumpster, magnetic nail sweep.</td></tr>
<tr><td>Warranty</td><td>Manufacturer warranty level and the roofer's workmanship years, in writing.</td></tr>
<tr><td>Payment schedule</td><td>Deposit size and when the rest is due. See <a href="/roofer-deposit/">roofer deposits</a>.</td></tr></tbody></table>
<p>Typical price ranges are in <a href="/roof-replacement-cost/">roof replacement cost</a>, and you can get a ballpark for your own roof with the <a href="/roof-cost-calculator/">roof cost calculator</a>. Our <a href="/roofers/">state and city pages</a> explain each state's roofer licensing rules.</p>
<h2>Roofer, or general contractor?</h2><p>For a reroof, a dedicated roofing company is usually the better pick: their crews do roofs every day and the warranty comes straight from them. A general contractor makes sense when the roof is part of a bigger remodel. See <a href="/roofer-vs-general-contractor/">roofer vs general contractor</a>.</p>
<p>Roofers we connect you with are independent businesses. We encourage you to run every one through this checklist, and to read <a href="/roofing-contract/">what belongs in a roofing contract</a> before you sign.</p>""",
 "Choosing a roofer", P["crew3"], choose_faq)

def _storm_hub_data():
    """State table (NOAA SPC 10-year reports) and the newest local storm reports for /storm-damage/."""
    hp = os.path.join(ROOT, "tools", "hailstats.json"); sp = os.path.join(ROOT, "tools", "storms.json")
    hd = json.load(open(hp)) if os.path.exists(hp) else None
    sd = json.load(open(sp)) if os.path.exists(sp) else []
    tbl = ""
    if hd and hd.get("states"):
        sts = [(k, v) for k, v in hd["states"].items() if k in STATES]
        top = sorted(sts, key=lambda kv: -(kv[1]["h1"] + kv[1]["w"]))[:12]
        rows = "".join(f'<tr><td><a href="/roofers/{slug(STATES[k][0])}/">{STATES[k][0]}</a></td><td>{v["h1"]:,}</td><td>{v["h2"]:,}</td><td>{v["w"]:,}</td></tr>' for k, v in top)
        tbl = (f'<h2 id="by-state">Which states get the most roof-damaging storms?</h2>'
               f'<p>These are the states with the most severe hail and damaging wind reports in the NOAA Storm Prediction Center database from {hd["first"]} to {hd["last"]}. Severe hail means hail 1 inch or larger, about the size a roofer starts to check shingles for bruising. Damaging wind means gusts of 58 mph or more, where shingles start to lift and tear. Reports come from storm spotters and the public, so busier areas report more.</p>'
               f'<table><thead><tr><th>State</th><th>Severe hail reports (1 in.+)</th><th>Large hail (2 in.+)</th><th>Damaging wind reports</th></tr></thead><tbody>{rows}</tbody></table>'
               f'<p>Source: <a href="https://www.spc.noaa.gov/wcm/#data" rel="nofollow">NOAA Storm Prediction Center severe weather database</a>. For your own city, see <a href="{"/hail-risk-by-city/"}">hail risk by city</a> or find your city on the <a href="/roofers/">roofers by state</a> page, where each city page shows its 10-year hail and wind history.</p>')
    rec = ""
    if sd:
        lis = []
        for e in sd[:6]:
            kind = []
            if e.get("hail_max"): kind.append(f'{e["hail_max"]:g} in. hail')
            if e.get("wind_max"): kind.append(f'{e["wind_max"]} mph wind')
            lis.append(f'<li><a href="/storms/{e["date"]}-{slug(e["n"])}-{e["st"].lower()}/">{e["n"]}, {e["st"]} ({e["date"]})</a>: {" and ".join(kind) or "severe weather"} reported nearby</li>')
        rec = f'<h2 id="recent">Recent storm reports near U.S. cities</h2><p>We publish a roof damage checklist for cities where the National Weather Service received severe hail or wind reports in the last few days:</p><ul>{"".join(lis)}</ul><p>See all <a href="/storms/">recent hail and wind storm reports</a>.</p>'
    return tbl, rec

_STORM_TBL, _STORM_REC = _storm_hub_data()
storm_faq = [
 ("Will insurance cover storm damage to my roof?", "It may, if your policy covers the type of damage (for example wind or hail) and the damage came from a covered event rather than age or wear. Your insurer decides. Read your policy and talk to your agent."),
 ("How soon should I file a storm damage claim?", "Report damage to your insurer promptly. Many policies and some state laws set deadlines for reporting roof damage, often measured in months, so check your policy rather than waiting for the next storm."),
 ("How much does storm damage roof repair cost?", "Small repairs like replacing a few blown-off shingles or a flashing section often cost a few hundred dollars. Most roof repairs in the U.S. run about $400 to $1,900. Widespread hail or wind damage can mean a full replacement, which typically costs several thousand dollars, and insurance may pay for much of it if the claim is approved, minus your deductible."),
 ("How do I know if my roof has storm damage?", "From the ground, look for missing or lifted shingles, shingle pieces or granules in the yard and gutters, dents in gutters, vents and window screens, and new ceiling stains inside. Hail bruising is often invisible from the ground, so a roofer's inspection is the reliable way to know."),
 ("Can I wait to fix storm damage until spring?", "A small, dry problem can sometimes wait, but an opening that lets water in should be tarped right away. Many policies expect you to prevent further damage, and water can rot decking and insulation in weeks."),
 ("What does storm damage on a roof look like?", "Look for several missing or lifted shingles after high wind, creased shingles, torn ridge caps, bent flashing, round dark spots where hail knocked off granules, and dents in gutters, vents and AC units. Storm damage appears suddenly and in patterns, while normal wear is slow and even across the roof."),
 ("Is a leaking roof after a storm covered by insurance?", "Often, if the storm caused the leak, for example wind tearing off shingles or a branch puncturing the roof. Leaks caused by age or lack of maintenance usually aren't covered. Report it promptly, tarp the opening, and keep photos and receipts. Your insurer decides."),
 ("Will insurance replace my whole roof after storm damage?", "It can, when damage is spread across the roof or the damaged shingles can't be matched. More often, insurers pay to repair or replace only the damaged slopes. On older roofs, some policies pay depreciated value rather than full replacement cost."),
 ("How common are wind and hail insurance claims?", "Wind and hail are the largest cause of homeowners insurance losses: 46.4% of losses in 2024, with about 2.97 claims per 100 insured homes per year and an average payment of $15,708 per claim from 2020 to 2024 (Insurance Information Institute, Verisk/ISO data)."),
 ("Should I sign with the first roofer who knocks?", "Take your time. Get a written estimate, check the license and insurance, and get more than one opinion before signing."),
]
storm = article("/storm-damage/", "Roof Storm Damage: What to Do, Signs, Repair Cost & Insurance | Bedrock Roof", "Roof storm damage: what to do next",
 "Roof storm damage from hail, wind or a hurricane? What to do first, what storm damage looks like vs. normal wear, leaks after a storm, repair and replacement costs, and insurance.",
 "Hail, high wind or a hurricane can damage a roof in minutes. Here's what to do in the hours and days after, how to tell what kind of damage you have, and what repairs usually cost.",
 """<div class="callout quick"><b>Quick answer:</b> After a storm, stay off the roof, photograph the damage from the ground, cover any opening that lets water in, and report the damage to your insurer promptly. Then get a written inspection from a licensed local roofer before signing anything. Most storm repairs cost a few hundred to about $1,900; widespread hail or wind damage can mean a full replacement that insurance may help pay for.</div>
<h2>1. Stay safe</h2><p>Don't climb on a wet or damaged roof. Watch for downed power lines, and if water is coming through a ceiling near lights or outlets, turn off power to that area if it's safe to do so.</p>
<h2>2. Document everything</h2><p>Take dated photos and video of the roof from the ground, damaged shingles in the yard, gutters, siding, windows and any leaks or stains inside. Keep receipts for anything you spend.</p>
<h2>3. Prevent more damage</h2><p>Your policy may require you to take reasonable steps to prevent further damage, like a tarp over a hole. Put buckets under drips and move belongings. Keep receipts for temporary repairs. See <a href="/emergency-roof-tarp/">emergency roof tarping</a> and <a href="/emergency-roof-repair/">emergency roof repair</a>.</p>
<h2>4. Call your insurance company</h2><p>Report the damage and ask about your deductible (some policies have separate wind or hurricane deductibles), what's covered and the next steps. An adjuster may inspect. Our <a href="/roof-insurance-claim/">roof insurance claim guide</a> walks through each step, and the <a href="/roof-insurance-claim-checker/">insurance claim checker</a> helps you judge whether a claim is worth filing.</p>
<h2>5. Get a roofer's inspection</h2><p>A roofer can inspect, document damage with photos and give you a written estimate to share with your insurer. Only your insurance company can decide whether a claim is approved. A <a href="/free-roof-inspection/">free roof inspection</a> is the easiest way to find out what the storm did.</p>
<h2>6. Watch out for storm chasers</h2><p>After big storms, out-of-town crews often go door to door. Check the license and local address, never pay large sums up front, and don't sign anything under pressure. See our <a href="/choosing-a-roofer/">roofer checklist</a> and <a href="/roofing-scams/">common roofing scams</a>.</p>
<h2 id="signs">Signs of storm damage by type of storm</h2>
<h3>Hail damage</h3><p>Hail knocks granules off shingles and bruises the mat underneath, which shortens the roof's life even when nothing leaks yet. Look for dents in gutters, downspouts, vents and AC fins, and granules collecting at downspouts. Read more about <a href="/hail-damage-roof/">hail damage to roofs</a>.</p>
<h3>Wind damage</h3><p>Wind lifts shingles and breaks their seal strips, so damage shows up as missing tabs, creased shingles, torn ridge caps and loose flashing, most often along edges, corners and ridges. See <a href="/wind-damage-roof/">wind damage to roofs</a>.</p>
<h3>Hurricanes and tropical storms</h3><p>Hurricanes combine sustained wind, flying debris and wind-driven rain. Even a roof that looks intact can let water in through lifted flashing or failed underlayment. See the <a href="/best-roof-for-hurricanes/">best roofs for hurricanes</a>.</p>
<h3>Ice storms and heavy snow</h3><p>Ice adds weight and causes ice dams that push water under shingles at the eaves. Watch for sagging, icicles at the eaves and new stains on ceilings near outside walls. See <a href="/ice-storm-roof-damage/">ice storm roof damage</a>.</p>
<h3>Fallen trees and branches</h3><p>Impact from limbs can crack decking and rafters, not just shingles. If a tree hit the roof, stay out of the rooms below until someone checks the structure.</p>
<h2 id="looks-like">What does storm damage on a roof look like?</h2><p>Storm damage is sudden and tends to show up in patterns: on the side of the roof that faced the wind, or scattered across every slope after hail. Normal wear is slow and even, and is worst on the sunniest slopes. Insurers draw the same line, so knowing the difference helps before you call.</p>
<table><thead><tr><th>You see</th><th>Likely storm damage</th><th>Likely age or wear</th></tr></thead><tbody>
<tr><td>Missing shingles</td><td>Several gone at once after high wind, often on one slope, edges or ridge</td><td>One or two loose tabs on an old roof with failed seal strips</td></tr>
<tr><td>Granule loss</td><td>Round dark spots where granules were knocked off, plus dents in gutters and vents</td><td>Even thinning across the roof and granules in gutters over years</td></tr>
<tr><td>Cracks and creases</td><td>Creased shingles that were lifted and folded back by wind</td><td>Brittle, curled shingle edges from sun and age</td></tr>
<tr><td>Flashing</td><td>Bent or pulled-up flashing and torn ridge caps</td><td>Rusted flashing or dried-out sealant</td></tr>
<tr><td>Leaks</td><td>A new leak right after a storm, often with debris on the roof</td><td>A slow stain that grows over months</td></tr>
</tbody></table>
<h2 id="leak-after-storm">Leaking roof after a storm</h2><p>A leak that starts right after a storm usually means wind lifted shingles or flashing, debris punctured the roof, or wind-driven rain got under a weak spot. Catch the water, photograph the leak and the roof from the ground, and get the opening tarped the same day if you can. A sudden leak from a storm is the kind of damage homeowners policies are most likely to cover, while a leak from an old, worn roof usually isn't. See <a href="/roof-leak/">roof leaking: what to do now</a> and <a href="/roof-leak-insurance/">does insurance cover a roof leak</a>.</p>
<h2 id="replacement">Storm damage roof replacement</h2><p>When hail or wind damage is spread across most of a slope, or the damaged shingles can't be matched, an insurer may pay to replace the whole slope or the whole roof instead of patching it. You'll usually pay your deductible, and on an older roof the policy may pay actual cash value (the depreciated value) instead of full replacement cost. Get the roofer's estimate in writing, compare it with the adjuster's report line by line, and don't sign a contract that hands your claim to the roofer before you've read it. See <a href="/insurance-roof-replacement/">does insurance cover roof replacement</a> and <a href="/shingle-matching-insurance/">shingle matching and insurance</a>.</p>
<h2 id="cost">How much does storm damage roof repair cost?</h2><p>Most roof repairs in the U.S. cost about $400 to $1,900, with an average near $1,150, according to Angi. Replacing a handful of blown-off shingles or a flashing section is usually at the low end. A large hail or wind claim often becomes a full replacement, which typically costs about $5,900 to $12,900 for an average home before insurance. Emergency tarping is usually extra but is often covered as part of an approved claim. See <a href="/roof-repair-cost/">roof repair cost</a> and <a href="/roof-replacement-cost/">roof replacement cost</a>, or estimate your own roof with the <a href="/roof-cost-calculator/">roof cost calculator</a>.</p>
<h2 id="claims-data">How often storms damage homes: the claim numbers</h2><p>Wind and hail are the single biggest source of homeowners insurance losses in the U.S. From 2020 to 2024 they made up between 39.1% and 48.2% of all homeowners losses each year, and in 2024 their 46.4% share was more than water damage (22.2%) and fire (19.9%) combined. On average, insurers saw 2.97 wind and hail claims per 100 insured homes per year, and paid an average of $15,708 per wind or hail claim. <span class="src">Source: <a href="https://www.iii.org/fact-statistic/facts-statistics-homeowners-and-renters-insurance" rel="nofollow noopener">Insurance Information Institute, homeowners losses by cause 2020-2024 (Verisk/ISO data)</a>.</span></p><p>What that means for you: an average wind or hail claim is larger than most deductibles, even percentage deductibles on mid-priced homes, so real storm damage is usually worth an inspection and a call to your insurer. Small damage, like a few shingles on one slope, is different: a repair in the $400 to $1,900 range can cost less than the deductible, and filing it still goes on your claim history. Our <a href="/roof-insurance-claim-checker/">claim checker</a> compares the two for your numbers.</p>
<h2 id="protect">How to protect your roof from storm damage</h2><ul><li>Have the roof inspected each spring, before storm season, and fix loose shingles, lifted flashing and cracked pipe boots while they are small.</li><li>Trim branches that hang over the roof, and clean gutters so water drains fast in heavy rain.</li><li>When you replace the roof, ask about <a href="/impact-resistant-shingles/">impact-resistant (Class 4) shingles</a>, which can also lower insurance premiums in hail states, and wind-rated shingles installed with six nails per shingle.</li><li>In hurricane areas, roof-to-wall straps, sealed roof decks and a <a href="/wind-mitigation-inspection/">wind mitigation inspection</a> can reduce damage and insurance costs.</li><li>Keep photos of the roof in good condition, dated, so you can show what changed after a storm.</li></ul>
<h2 id="claim-tips">If your insurer denies or underpays the claim</h2><p>Ask for the adjuster's report in writing and compare it line by line with your roofer's estimate. You can ask for a re-inspection with your roofer present, file a written appeal, or hire a licensed public adjuster. Read <a href="/roof-claim-denied/">what to do if your roof claim is denied</a> and <a href="/public-adjuster-roof-claim/">when a public adjuster helps</a>.</p>
<h2 id="commercial">Storm damage on a commercial or flat roof</h2><p>On flat roofs, hail can puncture or crack membranes and wind can peel back edges and flashing. Check the roof after every major storm, clear drains, and document damage before temporary repairs. See <a href="/commercial-roof-insurance-claim/">commercial roof insurance claims</a>.</p>
""" + _STORM_TBL + _STORM_REC,
 "Storm damage", P["roofsky"], storm_faq)

rr_faq = [
 ("How do I know if my roof needs to be repaired or replaced?", "Repair is usually enough when the damage is limited to one area, the roof is less than about two-thirds of the way through its expected life, and the decking is solid. Replacement makes more sense when the roof is near the end of its life, has widespread curling, cracking or granule loss, multiple leaks or soft spots, or when repairs keep adding up."),
 ("Is it cheaper to repair or replace a roof?", "A repair is far cheaper today: most cost about $400 to $1,900, versus roughly $5,900 to $12,900 for a typical asphalt shingle replacement. But on an old roof, repeated repairs can add up, and a repair won't fix worn-out shingles across the rest of the roof."),
 ("What is the 25% roof rule?", "Some building codes have required that if more than 25% of a roof is repaired or replaced within a 12-month period, the whole roof section be brought up to current code, which often means a full replacement. Florida changed its rule in 2022 so roofs built to the 2007 code or later can be repaired instead. Rules vary by state and city, so ask your roofer or local building department."),
 ("How long does a roof last?", "It depends on material, climate, ventilation and installation. Asphalt shingle roofs commonly last about 15 to 30 years, metal 40 to 70, and tile and slate much longer. See how long roofs last."),
 ("Can I put new shingles over old ones?", "Some areas allow one layer over another, but many roofers recommend a full tear-off so they can inspect the decking. Local codes usually limit roofs to two layers."),
 ("Can I replace only part of my roof?", "Yes, a single slope or section can be replaced, but new shingles rarely match weathered ones exactly, and a partial replacement leaves the older sections to fail on their own schedule."),
]
rr = article("/roof-repair-or-replace/", "Repair or Replace Roof? Costs, Age Rules & How to Decide | Bedrock Roof", "Should you repair or replace your roof?",
 "How to decide whether to repair or replace your roof: signs, roof age by material, repair vs. replacement cost, the 25% rule, and insurance considerations.",
 "Not every leak means you need a new roof. Here's how roofers decide between a repair and a replacement, with typical costs and age guidelines.",
 """<div class="callout quick"><b>Quick answer:</b> Repair when the damage is limited to one area, the roof has plenty of life left, and the decking is solid. Replace when the roof is near the end of its expected life (around 20+ years for asphalt shingles), problems are spread across the roof, or repairs keep adding up. A repair typically costs $400 to $1,900; a full asphalt replacement about $5,900 to $12,900. Not sure? Take the <a href="/repair-or-replace-roof-quiz/">2-minute repair or replace quiz</a>.</div>
<h2>A repair may be enough when</h2><ul><li>The damage is limited to a small area, like a few missing shingles or a flashing leak around a chimney or vent.</li><li>The roof is relatively young and otherwise in good shape.</li><li>The decking underneath is solid.</li><li>The problem is a single part that wears out early, like a <a href="/pipe-boot-leak/">cracked pipe boot</a> or loose <a href="/roof-flashing/">flashing</a>.</li></ul>
<h2>Replacement makes more sense when</h2><ul><li>The roof is near the end of its expected life.</li><li>Shingles are <a href="/curling-shingles/">curling</a>, <a href="/cracked-shingles/">cracking</a> or losing granules across large areas.</li><li>There are multiple leaks, <a href="/sagging-roof/">sagging</a>, or soft spots in the decking.</li><li>Repairs keep adding up year after year.</li><li>Your insurer is asking questions about the roof's age or condition, or won't renew. See <a href="/old-roof-insurance/">insurance on an old roof</a>.</li><li>Storm damage covers a whole slope or more, and insurance may pay for most of a replacement.</li></ul>
<h2 id="age">Roof age: how much life is left?</h2>
<table><thead><tr><th>Roof type</th><th>Typical lifespan</th><th>Lean toward replacing at about</th></tr></thead><tbody>
<tr><td>3-tab asphalt shingles</td><td>15 to 20 years</td><td>15+ years</td></tr>
<tr><td>Architectural asphalt shingles</td><td>20 to 30 years</td><td>20+ years</td></tr>
<tr><td>Metal (standing seam)</td><td>40 to 70 years</td><td>Rarely; repair seams and fasteners</td></tr>
<tr><td>Wood shakes</td><td>20 to 40 years</td><td>25+ years</td></tr>
<tr><td>Clay or concrete tile</td><td>50+ years</td><td>Underlayment often fails first (20 to 30 years)</td></tr>
<tr><td>Slate</td><td>75 to 100+ years</td><td>Rarely; replace individual slates</td></tr>
<tr><td>Flat: TPO, EPDM, mod-bit</td><td>15 to 30 years</td><td>20+ years, or recover if the insulation is dry</td></tr>
</tbody></table>
<p>A common rule of thumb: once a roof is about two-thirds of the way through its expected life, money spent on big repairs is often better put toward a replacement. Hot sun, hail, poor ventilation and bad installation all shorten these ranges. Estimate yours with the <a href="/roof-life-calculator/">roof life calculator</a> or read <a href="/how-long-does-a-roof-last/">how long roofs last</a>.</p>
<h2 id="cost">Repair vs. replacement cost</h2><p>Most roof repairs in the U.S. cost about $400 to $1,900, with an average near $1,150, according to Angi. A full asphalt shingle replacement typically runs about $5,900 to $12,900 for an average home, and metal, tile and slate cost more. A simple way to compare: if a repair costs more than about a quarter to a third of a replacement on a roof that's past mid-life, replacement usually wins over time. See <a href="/roof-repair-cost/">roof repair cost</a>, <a href="/roof-replacement-cost/">roof replacement cost</a>, or price your own roof with the <a href="/roof-cost-calculator/">roof cost calculator</a>.</p>
<h2 id="25-percent">The 25% rule and building codes</h2><p>Some building codes have required that when more than 25% of a roof section is repaired or replaced within 12 months, the whole section be brought up to current code, which usually means a full replacement. Florida changed this in 2022 so roofs built to the 2007 Florida Building Code or later can be repaired instead. Rules vary by state and city, and a permit may be needed either way. See <a href="/roof-replacement-permit/">roof replacement permits</a>.</p>
<h2 id="insurance">Insurance: when it changes the answer</h2><p>If storm damage caused the problem, insurance may pay for a repair or replacement, minus your deductible. Insurers often replace a whole slope rather than patch it when <a href="/shingle-matching-insurance/">shingles can't be matched</a>. Wear and tear from age usually isn't covered. See <a href="/insurance-roof-replacement/">does insurance cover roof replacement</a> and <a href="/roof-claim-vs-paying-out-of-pocket/">filing a claim vs. paying yourself</a>.</p>
<h2 id="overlay">Overlay or full tear-off?</h2><p>Many codes allow one new layer of shingles over an existing one, which costs less up front but hides the decking and usually shortens the new roof's life. See <a href="/roof-overlay-vs-tear-off/">roof overlay vs. tear-off</a>.</p>
<h2 id="commercial">Commercial and flat roofs</h2><p>On commercial roofs the choice is often repair, recover (a new membrane over the old one when the insulation is dry), coat, or replace. A moisture survey tells you which is possible. See <a href="/commercial-roof-repair-or-replace/">commercial roof repair or replace</a>.</p>
<h2>Get an honest opinion</h2><p>Ask the roofer to show you photos of what they found and explain why they recommend repair or replacement. For a big decision, a second opinion is always reasonable. A <a href="/free-roof-inspection/">free roof inspection</a> is a good place to start.</p>""",
 "Repair or replace", P["home5"], rr_faq)


# ------------------------------------------------------------------ more guides
leak_faq = [
 ("What should I do first when my roof is leaking?", "Catch the water with a bucket, move belongings out of the way, and photograph the leak. If a ceiling stain is bulging, poke a small hole in its center to let the water drain into a bucket. If water is near lights or outlets, turn off power to that area at the breaker if it's safe. Then call a roofer for a temporary tarp or repair."),
 ("How much does it cost to fix a roof leak?", "Fixr puts the 2026 average at $800, with most leak repairs between $350 and $1,500. A pipe boot or flashing repair often costs $100 to $600, a valley $300 to $1,500, and major chimney work up to $3,500. Leaks that damaged the structure or rooms can reach $3,000 to $6,000 or more (HomeGuide)."),
 ("Can I put a tarp on my roof myself?", "Only if it's safe. Wet and steep roofs are dangerous. Many roofers offer emergency tarping, and your insurer may expect reasonable steps to prevent more damage."),
 ("Will homeowners insurance pay for a roof leak?", "It depends on the cause. Sudden damage, like a tree limb, wind or hail, is often covered, while leaks from age or wear usually aren't. Interior water damage from a covered event is often covered too. Your policy and insurer decide."),
 ("Why does my roof only leak when it rains hard?", "Leaks that show up only in heavy or wind-driven rain usually point to flashing, a valley, or shingles lifted by wind, where water only gets in when it's moving fast or sideways. A roofer can water-test those spots to find it."),
 ("Can a roof leak be fixed from inside?", "Not permanently. Sealant or a patch inside the attic can slow a drip for a day or two, but the fix has to happen on the roof surface where water is getting in."),
 ("Is a roof leak an emergency?", "An active leak is urgent because water can soak insulation, rot decking and grow mold within days. If water is pouring in, near electrical, or the ceiling is sagging, treat it as an emergency and get it tarped the same day."),
]
leak = article("/roof-leak/", "Roof Leaking? What to Do Now, Common Causes & Repair Cost | Bedrock Roof", "Roof leaking? What to do right now",
 "Roof leaking? What to do in the first hour, how to find the source, the most common causes, typical leak repair costs, and when insurance pays.",
 "A drip from the ceiling is stressful. Here's how to limit the damage today, find where the water is coming from, and what a proper fix usually costs.",
 """<div class="callout quick"><b>Quick answer:</b> Catch the water, move belongings, photograph everything, and if a ceiling is bulging, poke a small hole to let it drain. Get the roof tarped or patched as soon as it's safe. Most leaks come from flashing, pipe boots or damaged shingles, and most repairs cost $350 to $1,500. A <a href="/free-roof-inspection/">free roof inspection</a> finds the source.</div>
<h2>Right now: limit the damage</h2><ol><li>Move furniture and electronics out of the way and put a bucket under the drip.</li><li>If a ceiling stain is bulging, water may be pooling above it. Carefully poke a small hole in the center to let it drain into a bucket, which can keep the ceiling from collapsing.</li><li>If water is near light fixtures or outlets, turn off power to that area at the breaker if you can do so safely.</li><li>Take photos and video of the leak and any damage, with dates. You may need them for insurance.</li><li>If you can safely reach the attic, put a board and bucket under the drip and pull back wet insulation.</li><li>Call a roofer for <a href="/emergency-roof-tarp/">emergency tarping</a> or a temporary patch. See <a href="/emergency-roof-repair/">emergency roof repair</a>.</li></ol>
<h2 id="find">How to find where a roof leak is coming from</h2><p>Water often runs along rafters and the underside of the decking before it drips, so the stain on your ceiling may be several feet from the hole in the roof. In the attic with a flashlight, look uphill from the stain for wet wood, dark rings, or daylight. Check around anything that goes through the roof: plumbing vents, chimneys, skylights, exhaust fans and valleys. A roofer can water-test sections with a hose, one area at a time, to pin it down. Not every ceiling stain is a roof leak; it can also be <a href="/attic-condensation-vs-roof-leak/">attic condensation</a> or plumbing. See <a href="/ceiling-water-stain/">ceiling water stains</a>.</p>
<h2 id="causes">Common causes of roof leaks</h2><table><thead><tr><th>Cause</th><th>Where you'll usually see it</th><th>Typical fix</th></tr></thead><tbody>
<tr><td><a href="/roof-flashing/">Flashing</a> that cracked, rusted or pulled away</td><td>Next to chimneys, walls, skylights</td><td>Reseal or replace flashing</td></tr>
<tr><td><a href="/pipe-boot-leak/">Cracked pipe boots</a></td><td>Ceiling below a bathroom or kitchen vent</td><td>Replace the boot</td></tr>
<tr><td><a href="/missing-shingles/">Missing</a> or <a href="/cracked-shingles/">cracked shingles</a></td><td>After wind or hail</td><td>Replace shingles</td></tr>
<tr><td><a href="/chimney-leak/">Chimney</a> crown or counter-flashing</td><td>Around the fireplace or chimney chase</td><td>Flashing and crown repair</td></tr>
<tr><td><a href="/skylight-leak/">Skylights</a></td><td>Around the skylight frame</td><td>Reflash or replace the skylight</td></tr>
<tr><td><a href="/roof-valley-leak/">Valleys</a></td><td>Where two roof slopes meet</td><td>Rework the valley</td></tr>
<tr><td><a href="/ice-dams/">Ice dams</a></td><td>Near outside walls in winter</td><td>Ventilation and insulation, ice and water shield</td></tr>
<tr><td><a href="/nail-pops/">Nail pops</a></td><td>Small drips spread across a ceiling</td><td>Reseat or replace nails and shingles</td></tr>
<tr><td>Clogged gutters</td><td>At the roof edge, soffits and fascia</td><td>Clean gutters, repair <a href="/drip-edge/">drip edge</a></td></tr>
<tr><td>Worn-out roof</td><td>Several spots at once</td><td>Replacement</td></tr>
</tbody></table>
<p>Leaks that appear only in some weather have their own patterns: see <a href="/roof-leak-in-heavy-rain/">roof leaks in heavy rain</a> and <a href="/roof-leak-after-snow/">roof leaks after snow</a>.</p>
<h2 id="dry">The next two days: dry it out</h2><p>The EPA says to dry wet areas and materials within <b>24 to 48 hours</b> to prevent mold. Run fans and a dehumidifier, move wet insulation off the ceiling, and lift wet carpet. Ceiling tiles and carpet that turn moldy may have to be thrown out, so photograph them first. <span class="src">Source: <a href="https://www.epa.gov/mold/brief-guide-mold-moisture-and-your-home" rel="nofollow noopener">U.S. EPA, mold guide for homes</a>.</span></p><p>A stain that looks dry can still have wet insulation above it. Look before you paint.</p>
<h2 id="cost">How much does roof leak repair cost?</h2><p>Fixr puts the 2026 national average at <b>$800</b>, with most leak repairs between $350 and $1,500. The source of the leak decides the price:</p>
<table><thead><tr><th>Where it leaks</th><th>HomeGuide</th><th>Fixr</th></tr></thead><tbody>
<tr><td>Pipe boot or vent</td><td>$250 to $600</td><td>$100 to $600</td></tr>
<tr><td>Flashing</td><td>Not listed</td><td>$200 to $600</td></tr>
<tr><td>Missing shingles (up to 25)</td><td>$100 to $300</td><td>Not listed</td></tr>
<tr><td>Nail pops, small area</td><td>$200 to $500</td><td>Not listed</td></tr>
<tr><td>Skylight, without replacing it</td><td>$225 to $800</td><td>$300 to $800</td></tr>
<tr><td>Valley</td><td>$300 to $1,500</td><td>$300 to $1,500</td></tr>
<tr><td>Chimney</td><td>$150 to $700 minor, $1,000 to $3,500 major</td><td>$200 to $3,500</td></tr>
<tr><td>Ice dam</td><td>$350 to $1,500 to remove; $1,500 to $5,000+ to repair the damage</td><td>$400 to $1,500</td></tr></tbody></table>
<p><span class="src">Sources: <a href="https://homeguide.com/costs/roof-leak-repair-cost" rel="nofollow noopener">HomeGuide, February 2026</a>; <a href="https://www.fixr.com/costs/repair-roof-leaks" rel="nofollow noopener">Fixr, January 2026</a>.</span> Waiting is what makes it expensive. HomeGuide puts a small leak with no water damage at $150 to $1,000, and one with structural or interior damage at $3,000 to $6,000 or more. For everything else on the list, see <a href="/roof-repair-cost/">roof repair cost</a>.</p>
<h2 id="quote-check">Three questions before you pay for a leak repair</h2><ul><li><b>"Can you show me the hole?"</b> Ask for a photo of the entry point, not just the stain.</li><li><b>"Is this a repair or a patch?"</b> Sealant smeared over a crack buys time. Ask what it costs to replace the failed part.</li><li><b>"What if it leaks again?"</b> Get the workmanship warranty in writing, with the number of months.</li></ul>
<p>If a tarp goes on first, ask how it will be held down. GAF warns that nailing a tarp through good shingles damages them. <span class="src">Source: <a href="https://gaf.com/en-us/document-library/documents/technical-bulletins-&amp;-notes/r-126-replacement-of-storm-damaged-shingles.pdf" rel="nofollow noopener">GAF bulletin R-126</a>.</span></p>
<h2 id="insurance">Will insurance pay for a roof leak?</h2><p>Homeowners insurance usually covers leaks caused by sudden events like wind, hail or a falling tree, along with the interior water damage they cause, minus your deductible. Leaks from age, wear or poor maintenance usually aren't covered. Report storm damage promptly and keep receipts for tarping. Read <a href="/roof-leak-insurance/">does insurance cover a roof leak</a> and <a href="/insurance-roof-replacement/">does insurance cover roof replacement</a>.</p>
<h2 id="repair-or-replace">Repair the leak or replace the roof?</h2><p>One leak on a roof with plenty of life left is a repair. Several leaks, a roof near the end of its life, or shingles that are curling and shedding granules everywhere usually mean it's time to replace. See <a href="/roof-repair-or-replace/">repair or replace?</a> and <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a>.</p>
<h2 id="commercial">Leaking flat or commercial roof?</h2><p>On flat roofs, water can travel a long way under the membrane, so the drip inside is rarely below the hole. Clear the drains, keep people away from wet ceiling tiles, and get an infrared or moisture survey. See <a href="/commercial-roof-leak/">commercial roof leaks</a> and <a href="/flat-roof-repair/">flat roof repair</a>.</p>""",
 "Roof leak", P["home5"], leak_faq)

def _hail_state_tbl():
    hp = os.path.join(ROOT, "tools", "hailstats.json")
    hd = json.load(open(hp)) if os.path.exists(hp) else None
    if not (hd and hd.get("states")): return ""
    sts = [(k, v) for k, v in hd["states"].items() if k in STATES]
    top = sorted(sts, key=lambda kv: -kv[1]["h1"])[:15]
    rows = "".join(f'<tr><td><a href="/roofers/{slug(STATES[k][0])}/">{STATES[k][0]}</a></td><td>{v["h1"]:,}</td><td>{v["h2"]:,}</td></tr>' for k, v in top)
    return (f'<h2 id="by-state">Which states get the most damaging hail?</h2>'
            f'<p>These states had the most reports of hail 1 inch or larger in the NOAA Storm Prediction Center database from {hd["first"]} to {hd["last"]}. One inch is roughly where asphalt shingles start to bruise; 2-inch hail can crack tile and dent metal. Reports come from spotters and the public, so more populated areas report more.</p>'
            f'<table><thead><tr><th>State</th><th>Hail reports 1 in.+</th><th>Hail reports 2 in.+</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p>Source: <a href="https://www.spc.noaa.gov/wcm/#data" rel="nofollow">NOAA Storm Prediction Center</a>. Each city page shows that city\'s own 10-year hail history; see <a href="/hail-risk-by-city/">hail risk by city</a>.</p>')

hail_faq = [
 ("How many hailstorms were there in 2025?", "NOAA's Storm Prediction Center counted 5,432 major hail events (hail 1 inch or larger) in the U.S. in 2025, compared with 5,373 in 2024. Texas led with 902, then Kansas (375) and Oklahoma (369), per the Insurance Information Institute."),
 ("What size hail damages a roof?", "Hail about 1 inch across (quarter size) is generally where asphalt shingles start to show bruising and granule loss. Older or brittle shingles can be damaged by smaller hail, and 1.75 inch (golf ball) and larger hail often damages most roofs, including cracked tile and dented metal. Wind-driven hail does more damage than hail falling straight down."),
 ("What does hail damage look like on a roof?", "On asphalt shingles it looks like random dark spots where granules were knocked off, often with a soft, bruised feel underneath, plus cracks or punctures in bad storms. On metal it shows as round dents, on wood shakes as fresh splits, and on tile as cracks or broken corners. Damage that runs in a pattern or only on one slope is usually not hail."),
 ("Can hail damage a roof without causing a leak?", "Yes. Hail can bruise shingles and knock off the protective granules, which shortens the roof's life and can lead to leaks months or years later."),
 ("Will insurance pay for hail damage to my roof?", "Hail is a covered peril in most standard homeowners policies, so an approved claim usually pays to repair or replace the damaged roof minus your deductible. Many policies in hail-prone states have a separate wind and hail deductible, often 1% to 5% of the home's insured value, and some policies pay only actual cash value on older roofs. Your insurer decides."),
 ("How long do I have to file a hail claim?", "It depends on your policy and state. Many policies and some state laws set a deadline, often one to two years from the storm, but reporting promptly makes damage easier to tie to a specific storm date."),
 ("Does hail damage mean I need a whole new roof?", "Not always. A few damaged shingles can be repaired. When hail has bruised shingles across a whole slope or the whole roof, insurers and roofers usually recommend replacing at least that slope, because patched shingles rarely match and the damaged ones will fail early."),
 ("How do I know if my roof has hail damage?", "Start from the ground: look for dents in gutters, downspouts, vents and AC fins, fresh spatter marks on siding or the driveway, and shingle granules collecting at downspouts. Those signs mean hail was big enough to hit the roof hard. Only an up-close inspection can confirm bruised or cracked shingles, so have a roofer inspect and photograph the roof rather than climbing up yourself."),
 ("Can small hail damage a roof?", "Hail under about 3/4 inch rarely damages a sound roof. Small hail can still strip granules from old, brittle shingles, and wind-driven small hail hits harder than its size suggests. If your roof is over 15 years old, an inspection after any hailstorm is worth it."),
 ("What are hail spatter marks?", "Spatter marks are clean, round spots where hailstones knocked dirt, oxidation or algae off a surface, often on painted metal, AC units, decks or driveways. They fade within a few weeks, so photograph them right away: they show where hail hit and roughly how big the stones were, which helps tie roof damage to a storm date."),
 ("What are impact-resistant shingles?", "Shingles tested to resist hail impacts, often labeled Class 4 under UL 2218. They cost more, but some insurers in hail-prone states offer premium discounts for them."),
]
hail = article("/hail-damage-roof/", "Roof Hail Damage: What It Looks Like, Size Chart, Repair Cost & Claims | Bedrock Roof", "Roof hail damage: what it looks like and what to do",
 "How to tell if hail damaged your roof: what hail damage looks like on shingles, metal and tile, what size hail damages a roof, repair or replace, cost, and hail insurance claims.",
 "Hail damage is easy to miss from the ground. Here's what it looks like on each roof type, what size hail does damage, and what to do after a storm.",
 """<div class="callout quick"><b>Quick answer:</b> Hail about 1 inch (quarter size) and larger can bruise asphalt shingles and knock off their granules, even if nothing leaks yet. Check from the ground for dented gutters, vents and AC fins and granules at downspouts, then get a written roof inspection before you file a claim. Hail is covered by most homeowners policies, minus your deductible.</div>
<h2>Signs to look for from the ground</h2><ul><li>Dents in gutters, downspouts, vents and air-conditioning units.</li><li>Granules from shingles collecting in gutters or at the bottom of downspouts.</li><li>Damaged siding, window screens or outdoor furniture.</li><li>Shingle pieces in the yard.</li><li>New dark spots on the roof that weren't there before the storm.</li></ul>
<h2 id="size">What size hail damages a roof?</h2>
<table><thead><tr><th>Hail size</th><th>About the size of</th><th>Typical effect on a roof</th></tr></thead><tbody>
<tr><td>Under 3/4 in.</td><td>Pea to penny</td><td>Rarely damages a sound roof; can strip granules on old, brittle shingles.</td></tr>
<tr><td>1 in.</td><td>Quarter</td><td>Where asphalt shingles start to bruise and lose granules. The National Weather Service calls 1 inch "severe."</td></tr>
<tr><td>1.75 in.</td><td>Golf ball</td><td>Bruised and cracked shingles, dented gutters and soft metal, split wood shakes.</td></tr>
<tr><td>2 to 2.5 in.</td><td>Hen egg to tennis ball</td><td>Broken shingles, cracked tile, dented metal panels, punctured flat-roof membranes.</td></tr>
<tr><td>2.75 in. and up</td><td>Baseball or larger</td><td>Holes through shingles and decking; most roofs need replacement.</td></tr>
</tbody></table>
<p>Size isn't everything: wind-driven hail hits harder and at an angle, roofs in direct sun soften and bruise more easily, and older roofs fail at smaller sizes than new ones.</p>
<h2 id="hail-2025">Hail in 2025 by the numbers</h2><p>NOAA's Storm Prediction Center logged <b>5,432 major hail events</b> (hailstones 1 inch or larger) across the U.S. in 2025, up slightly from 5,373 in 2024. Texas had by far the most with 902, followed by Kansas (375), Oklahoma (369), Nebraska (315), Missouri (253) and Colorado (244). Insurance payouts track that: State Farm alone paid more than <b>$5.6 billion</b> in hail claims in 2025, over $600 million more than in 2024.</p><p>What it means for you: 1-inch hail is common, not rare, in the Plains and much of the South, and it is the size where asphalt shingles start to bruise. If your area had a hail warning this year and nobody has looked at your roof, a free inspection is cheap insurance. <span class="src">Source: <a href="https://www.iii.org/fact-statistic/facts-statistics-hail" rel="nofollow noopener">Insurance Information Institute, Facts + Statistics: Hail (NOAA Storm Prediction Center data; State Farm claims)</a>.</span></p>
<h2 id="what-it-looks-like">What hail damage looks like on each roof type</h2>
<h3>Asphalt shingles</h3><p>Random dark spots where granules were knocked off, a soft "bruise" that feels like a bruised apple when pressed, and cracks or punctures in heavier storms. Damage that looks minor can still shorten a roof's life. Please don't climb on the roof yourself; a roofer can inspect safely and photograph what they find.</p>
<h3>Metal roofs</h3><p>Round dents in panels, ridge caps and trim. Many insurers treat purely cosmetic dents differently from damage that lets water in, so check whether your policy has a cosmetic damage exclusion. See <a href="/metal-roof-vs-shingles/">metal roofs vs. shingles</a>.</p>
<h3>Wood shakes and shingles</h3><p>Fresh splits with sharp, light-colored edges and dents along the grain. Old splits are gray and weathered.</p>
<h3>Tile and slate</h3><p>Cracked or broken tiles and chipped corners, usually from 1.5 inch hail and larger. See <a href="/tile-roof/">tile roofs</a>.</p>
<h3>Flat and commercial roofs</h3><p>Punctures, cracked or crushed insulation under the membrane, and fractured coatings. Damage is often invisible until it leaks, so get an inspection with core samples after a big storm. See <a href="/commercial-roof-insurance-claim/">commercial roof insurance claims</a>.</p>
<h2 id="not-hail">Hail damage vs. other problems</h2><p>Adjusters look for damage that is random and on every slope that faced the storm. Things that are often mistaken for hail: <a href="/shingle-blisters/">shingle blisters</a> (small raised bubbles from manufacturing or heat), normal granule loss on an aging roof (see <a href="/granules-in-gutters/">granules in gutters</a>), foot traffic scuffs, and mechanical damage from installation. A roofer's photos with chalk circles around each hit help separate real hail hits from wear.</p>
<h2 id="cost">Hail damage repair cost</h2><p>Replacing a handful of damaged shingles is a small repair; most roof repairs in the U.S. cost about $400 to $1,900 (Angi). Hail damage across a full slope or roof usually means replacement, typically about $5,900 to $12,900 for an average home before insurance. If your claim is approved, your out-of-pocket cost is often your deductible. See <a href="/roof-repair-cost/">roof repair cost</a>, <a href="/roof-replacement-cost/">roof replacement cost</a> and the <a href="/roof-cost-calculator/">roof cost calculator</a>.</p>
<h2 id="check">How to check your roof for hail damage (without climbing up)</h2>
<p>Most homeowners can tell whether hail was big enough to matter without going on the roof. Walk around the house the same day if you can, because some signs fade quickly.</p>
<table><thead><tr><th>Where to look</th><th>Hail sign</th><th>What it tells you</th></tr></thead><tbody>
<tr><td>Gutters and downspouts</td><td>Round dents, chipped paint</td><td>Hail hit hard enough to dent soft metal, so shingles were hit too. Dents on downspouts are one of the first things adjusters check.</td></tr>
<tr><td>Bottom of downspouts</td><td>Piles of shingle granules</td><td>Granules knocked loose from the roof surface right after a storm point to hail hits.</td></tr>
<tr><td>AC unit, vents, mailbox</td><td>Dented fins and caps</td><td>Shows hail size and direction.</td></tr>
<tr><td>Siding, deck, driveway</td><td>Spatter marks (clean round spots)</td><td>Shows where hail hit. Photograph them: they fade in a few weeks.</td></tr>
<tr><td>Windows and screens</td><td>Torn screens, cracked glazing</td><td>Usually means 1 inch hail or larger.</td></tr>
<tr><td>Roof seen from the ground</td><td>New dark spots, missing pieces</td><td>Possible bruised or broken shingles. Confirm with an up-close inspection.</td></tr>
</tbody></table>
<p>If you find two or more of these, get a roofer to inspect the roof up close and photograph each hit. Please don't climb up yourself, especially on a wet or steep roof.</p>
<h2 id="light-hail">Light or small hail damage: does it matter?</h2><p>Light hail damage, a few scattered granule marks on a newer roof, may not need anything right away. But bruises hide under the surface: the mat underneath cracks and the spot starts losing granules faster, so light damage often shows up as leaks or curling a few years later. If the roof was hit by quarter-size hail or larger, document it now while the storm date is clear, even if you decide not to file a claim.</p>
<h2 id="repair-or-replace">Roof damaged by hail: repair or replace?</h2>
<table><thead><tr><th>What the inspection finds</th><th>Usual fix</th></tr></thead><tbody>
<tr><td>A few hits on one area, newer roof</td><td>Repair: replace the damaged shingles.</td></tr>
<tr><td>Hits spread across one slope</td><td>Replace that slope, if matching shingles are available.</td></tr>
<tr><td>Hits on every slope that faced the storm</td><td>Full roof replacement, often paid by insurance minus the deductible.</td></tr>
<tr><td>Older roof (15+ years) with any hail bruising</td><td>Usually replacement; brittle shingles can't be patched cleanly.</td></tr>
<tr><td>Metal roof with dents only</td><td>Often cosmetic: check your policy for a cosmetic damage exclusion.</td></tr>
</tbody></table>
<h2 id="claim">What to do if you think your roof has hail damage</h2><ol><li>Photograph damage you can see from the ground, along with the hail itself next to a coin or ruler if you can, with dates.</li><li>Note the storm date; local hail reports from the National Weather Service help tie the damage to a specific storm. Each of our city pages lists recent hail reports nearby.</li><li>Get a roofer's inspection and written findings. A <a href="/free-roof-inspection/">free roof inspection</a> is the easiest way to start.</li><li>Report the damage to your insurer and ask about your deductible. Some states and policies have separate wind and hail deductibles. Our <a href="/roof-insurance-claim-checker/">insurance claim checker</a> helps you judge whether a claim is worth filing.</li><li>If the claim is denied or underpaid, read <a href="/roof-claim-denied/">what to do if your roof claim is denied</a>.</li><li>Be careful with storm chasers knocking on doors. Check the license and local address of anyone you hire. See <a href="/choosing-a-roofer/">how to choose a roofer</a> and <a href="/roofing-scams/">roofing scams</a>.</li></ol>
<h2 id="prevent">Make the next roof hail-resistant</h2><p>If you're replacing the roof anyway, Class 4 <a href="/impact-resistant-shingles/">impact-resistant shingles</a> or metal hold up far better, and some insurers discount premiums for them. See the <a href="/best-roof-for-hail/">best roofs for hail</a>.</p>
""" + _hail_state_tbl(),
 "Hail damage", P["roofsky"], hail_faq)

ins_faq = [
 ("Can my insurance company drop me because my roof is old?", "In most states, yes: insurers set their own roof-age rules. Florida limits this by law: for policies issued or renewed since July 1, 2022, an insurer can't refuse or non-renew solely for roof age if the roof is under 15 years old, or if an inspection of an older roof shows 5 or more years of useful life left (Florida Statutes s. 627.7011)."),
 ("Will insurance replace an old roof?", "Usually only if a covered event, like a storm, damaged it. Normal wear and tear from age generally isn't covered. Many insurers pay only actual cash value on older roofs, which subtracts depreciation, so read your policy."),
 ("What's the difference between replacement cost and actual cash value?", "Replacement cost coverage pays to replace the roof with similar materials, minus your deductible. Actual cash value subtracts depreciation for the roof's age, so it pays less. With replacement cost, insurers often pay the depreciation (recoverable depreciation) after the work is done."),
 ("How much will I pay out of pocket for an insured roof replacement?", "Usually your deductible, plus any upgrades you choose and anything excluded by your policy. In hail and hurricane areas, a percentage deductible of 1% to 5% of your home's insured value is common, so on a $300,000 home a 2% deductible is $6,000."),
 ("Should a roofer handle my insurance claim?", "A roofer can document damage and give you an estimate, but your claim is between you and your insurer. Be careful about signing anything that hands over your insurance benefits before you understand it, and never agree to have your deductible waived; that is insurance fraud in many states."),
 ("How do I get insurance to pay for a new roof?", "Insurance pays when a covered event caused the damage. Report storm damage promptly, document it with dated photos, get a written inspection from a licensed roofer, and be present when the adjuster inspects. Honest documentation is what gets claims approved."),
 ("Will my premium go up if I file a roof claim?", "It can. Some insurers raise rates after claims, especially more than one in a few years. For small damage close to your deductible, paying yourself can make sense. See claim vs. paying out of pocket."),
 ("Can my insurer cancel my policy because of an old roof?", "In many states, yes. Insurers can ask for a roof inspection, require replacement, or decline to renew when a roof is past a certain age, often about 15 to 20 years for shingles. Florida limits this for roofs under 15 years old."),
]
ins = article("/insurance-roof-replacement/", "Does Homeowners Insurance Cover Roof Replacement? 2026 Guide | Bedrock Roof", "Does homeowners insurance cover roof replacement?",
 "Does homeowners insurance cover roof replacement or roof damage? 14 common situations covered or not, deductibles, ACV vs. replacement cost, old-roof rules and how to get a new roof paid for.",
 "Insurance can pay for a new roof in some cases, but not all. Here's how it usually works, in plain English.",
 """<p class="note"><i>This is general information, not insurance or legal advice. Your policy and your insurer decide what's covered.</i></p>
<div class="callout quick"><b>Quick answer:</b> Homeowners insurance usually pays to repair or replace a roof damaged by a sudden covered event, like hail, wind, fire or a falling tree, minus your deductible. It usually doesn't pay to replace a roof that's simply old or worn out. How much you get depends on your deductible, whether you have replacement cost or actual cash value coverage, and your roof's age. Not sure if you have a claim? Try the <a href="/roof-insurance-claim-checker/">insurance claim checker</a>.</div>
<h2 id="situations">Is it covered? 14 common situations</h2>
<table><thead><tr><th>Situation</th><th>Usually covered?</th><th>Why</th></tr></thead><tbody>
<tr><td>Hail bruised or cracked shingles</td><td>Usually yes</td><td>Hail is a sudden covered peril on most policies. A wind/hail deductible may apply.</td></tr>
<tr><td>Wind tore off shingles</td><td>Usually yes</td><td>Sudden wind damage is covered; very old, brittle shingles may be argued as wear.</td></tr>
<tr><td>Tree or limb fell on the roof</td><td>Usually yes</td><td>Covered when a storm or accident brings it down, plus removal costs up to a limit.</td></tr>
<tr><td>Fire or lightning</td><td>Usually yes</td><td>A standard covered peril.</td></tr>
<tr><td>Hurricane damage</td><td>Usually yes</td><td>Often with a separate hurricane deductible of 1% to 5% of the insured value.</td></tr>
<tr><td>Ice dam leak</td><td>Often</td><td>Interior water damage is often covered; the ice dam itself and the cause (poor insulation) may not be.</td></tr>
<tr><td>Weight of snow collapsed part of the roof</td><td>Often</td><td>Many policies list weight of ice and snow as a covered peril.</td></tr>
<tr><td>Roof is 25 years old and worn out</td><td>No</td><td>Age and wear and tear are excluded. This is a maintenance cost.</td></tr>
<tr><td>Slow leak you ignored for months</td><td>Usually no</td><td>Damage from neglect or long-term seepage is usually excluded.</td></tr>
<tr><td>Bad installation by a roofer</td><td>Usually no</td><td>That is a workmanship issue for the contractor's warranty or their liability insurance.</td></tr>
<tr><td>Animals (squirrels, raccoons) chewed through</td><td>Usually no</td><td>Rodent and vermin damage is commonly excluded; some sudden animal damage may be covered.</td></tr>
<tr><td>Cosmetic hail dents in a metal roof</td><td>Depends</td><td>Excluded if the policy has a cosmetic damage exclusion.</td></tr>
<tr><td>Upgrading to metal or a better shingle</td><td>No (the upgrade)</td><td>Insurance pays for similar materials; you pay the difference for upgrades.</td></tr>
<tr><td>Code-required upgrades (drip edge, ice shield)</td><td>With ordinance-or-law coverage</td><td>Check whether your policy includes it and the limit.</td></tr>
</tbody></table>
<p class="small">General patterns only. Your policy's covered perils, exclusions and endorsements decide every claim.</p>
<h2 id="roof-damage">Does homeowners insurance cover roof damage?</h2><p>Yes, when the damage is sudden and accidental and comes from a peril your policy covers, like hail, wind, fire, lightning or a falling tree. It pays to repair the damaged area, or to replace the roof when the damage is widespread or the shingles can't be repaired or matched. It doesn't cover damage that built up slowly from age, neglect or a bad install. If you're unsure, a <a href="/free-roof-inspection/">free roof inspection</a> tells you whether the damage looks storm-related before you decide to <a href="/roof-insurance-claim/">file a roof insurance claim</a>.</p>
<h2 id="new-roof">Will homeowners insurance pay for a new roof?</h2><p>Only when a covered event damaged it badly enough that repair isn't reasonable. Insurers often replace the whole roof after a major hailstorm or hurricane, and sometimes a full slope when a repair can't match the rest. They won't pay for a new roof just because the old one is near the end of its life, even if your insurer is asking you to replace it to keep your policy. In that case, compare <a href="/roof-replacement-cost/">roof replacement costs</a> and <a href="/roof-financing/">financing options</a>.</p>
<h2>What's usually covered</h2><ul><li><a href="/hail-damage-roof/">Hail damage</a>, including bruised shingles that haven't leaked yet.</li><li><a href="/wind-damage-roof/">Wind damage</a>: missing, lifted or creased shingles.</li><li><a href="/tree-fell-on-roof/">Falling trees and limbs</a>.</li><li>Fire and lightning.</li><li>Weight of ice and snow, depending on the policy. See <a href="/ice-storm-roof-damage/">ice storm roof damage</a>.</li><li>Interior water damage caused by a covered roof event.</li></ul>
<h2>What usually isn't</h2><ul><li>Wear and tear from age.</li><li>Damage from lack of maintenance, like long-term leaks that weren't fixed.</li><li>Problems from poor installation.</li><li>Cosmetic damage, like dents in metal roofs, if your policy has a cosmetic damage exclusion.</li><li>Events your policy excludes, such as flood (which needs separate flood insurance).</li></ul>
<h2 id="payout">Things that affect your payout</h2>
<table><thead><tr><th>Factor</th><th>What it means for you</th></tr></thead><tbody>
<tr><td>Deductible</td><td>Flat amounts like $1,000 to $2,500 are common. In hail and hurricane states, separate wind, hail or hurricane deductibles of 1% to 5% of the home's insured value are common.</td></tr>
<tr><td>Replacement cost (RCV)</td><td>Pays to replace the roof with similar materials, minus the deductible. Insurers often hold back depreciation until the work is done; see <a href="/recoverable-depreciation/">recoverable depreciation</a>.</td></tr>
<tr><td>Actual cash value (ACV)</td><td>Subtracts depreciation for the roof's age, so an older roof gets a much smaller check.</td></tr>
<tr><td>Roof age schedule</td><td>Some policies switch roofs to ACV, or a payment schedule, once they reach a set age. See <a href="/old-roof-insurance/">insurance on an old roof</a>.</td></tr>
<tr><td>Matching and code upgrades</td><td>Some states and policies pay to replace more of the roof when new shingles can't match (<a href="/shingle-matching-insurance/">shingle matching</a>), and ordinance-or-law coverage helps with code-required upgrades.</td></tr>
</tbody></table>
<h2 id="example">Example: what a hail claim might pay</h2><p>Say a hailstorm damages a 20-year-old shingle roof that would cost $14,000 to replace, and the policy has a 2% hail deductible on a $300,000 home ($6,000). With replacement cost coverage, the insurer might pay about $8,000 in total, possibly in two checks. With actual cash value and heavy depreciation, the payout could be a few thousand dollars or less. These numbers are only an illustration; your policy decides.</p>
<h2 id="steps">How a roof claim usually works</h2><ol><li>Document the damage with dated photos from the ground, plus any leaks inside.</li><li>Prevent further damage, like a tarp, and keep receipts.</li><li>Report it to your insurer promptly; many policies set deadlines.</li><li>Get a written inspection and estimate from a licensed local roofer. A <a href="/free-roof-inspection/">free roof inspection</a> is a good start.</li><li>An adjuster inspects the roof. It helps to have your roofer there.</li><li>Compare the adjuster's estimate line by line with your roofer's.</li><li>If you disagree, ask for a re-inspection or appeal. See <a href="/roof-claim-denied/">roof claim denied</a> and <a href="/public-adjuster-roof-claim/">public adjusters</a>.</li></ol>
<p>Full walkthrough: <a href="/roof-insurance-claim/">how to file a roof insurance claim</a>.</p>
<h2 id="roof-age-florida">Can an insurer drop you because of roof age? The Florida rule</h2><p>Florida spells this out in state law. For homeowners policies issued or renewed since July 1, 2022:</p><ul><li>An insurer may not refuse to write or renew a policy <b>solely because of roof age</b> if the roof is less than 15 years old.</li><li>If the roof is 15 years or older, the insurer must let you get a roof inspection (at your cost) before it can require a replacement, and it may not refuse or non-renew for age alone if the inspection shows <b>5 or more years of useful life left</b>.</li><li>The inspector must be approved by the insurer and can be a licensed home inspector, building code inspector, general, building, residential or roofing contractor, engineer or architect.</li><li>Roof age counts from the last date <b>100% of the roof</b> was built or replaced to code, so a partial reroof doesn't reset the clock.</li><li>When a separate roof deductible applies, the insurer may limit the roof payment to actual cash value until you show proof you paid that deductible.</li></ul><p>Outside Florida, insurers can generally set their own roof-age rules, which is why many offer only actual-cash-value roof coverage once a roof passes 10 to 20 years. <span class="src">Source: <a href="https://flsenate.gov/Laws/Statutes/2025/627.7011" rel="nofollow noopener">Florida Statutes, s. 627.7011(5) (2025)</a>.</span> See <a href="/old-roof-insurance/">insurance on an old roof</a>.</p>
<h2 id="claim-or-not">Should you file a claim at all?</h2><p>If repair costs are close to your deductible, or you've filed a recent claim, paying yourself may cost less than a premium increase. See <a href="/roof-claim-vs-paying-out-of-pocket/">filing a claim vs. paying out of pocket</a> and our <a href="/roof-replacement-cost/">roof replacement cost</a> guide for typical prices.</p>
<h2 id="red-flags">Insurance red flags</h2><ul><li>A contractor offers to "cover" or waive your deductible. That's illegal in many states.</li><li>Pressure to sign an assignment of benefits or contract on the spot after a storm.</li><li>Anyone who suggests damaging the roof or exaggerating a claim.</li></ul><p>See <a href="/roofing-scams/">roofing scams</a> and <a href="/choosing-a-roofer/">how to choose a roofer</a>.</p>
<h2 id="commercial">Commercial property</h2><p>Commercial property policies work similarly but often have larger deductibles and stricter maintenance requirements. See <a href="/commercial-roof-insurance-claim/">commercial roof insurance claims</a>.</p>
<p>See also: <a href="/storm-damage/">what to do after storm damage</a>, <a href="/florida-roof-age-insurance-law/">Florida roof age insurance law</a> and <a href="/roof-financing/">roof financing</a> if insurance won't pay.</p>""",
 "Insurance and roofs", P["home4"], ins_faq)

signs_faq = [
 ("How do I know if I need a new roof or just repairs?", "Repairs usually fix problems in one spot on a roof with life left in it. Widespread curling, cracking or granule loss, several leaks, sagging, or a roof near the end of its expected life (about 20+ years for asphalt shingles) usually mean replacement."),
 ("How long does a roof last?", "Asphalt shingle roofs commonly last about 15 to 30 years, metal 40 to 70, and tile and slate much longer. Climate, ventilation and installation quality move these numbers."),
 ("Is a roof inspection worth it if I don't see a leak?", "Often yes, especially after a big storm or if the roof is getting older. Small problems are cheaper to fix before they become leaks, and hail damage is often invisible from the ground."),
 ("Are black streaks on my roof a problem?", "They're usually algae. It's mostly cosmetic, though it can be cleaned, and algae-resistant shingles prevent it."),
 ("How much does a new roof cost?", "A typical asphalt shingle replacement runs about $5,900 to $12,900 for an average home, according to Angi; metal, tile and slate cost more. Try the roof cost calculator for your size and state."),
 ("Can I wait a year to replace my roof?", "If the roof isn't leaking and the decking is solid, often yes, but watch for new stains and get it inspected after storms. Waiting through active leaks lets water rot decking, which adds to the eventual cost."),
]
signs = article("/signs-you-need-a-new-roof/", "11 Signs You Need a New Roof (and When a Repair Will Do) | Bedrock Roof", "11 signs you might need a new roof",
 "11 warning signs your roof needs replacing, from roof age and curling shingles to sagging and attic daylight, plus when a repair is enough and what a new roof costs.",
 "Roofs rarely fail all at once. These are the signs roofers look for when deciding whether it's time for a new one.",
 """<div class="callout quick"><b>Quick answer:</b> The strongest signs you need a new roof are age (about 20+ years for asphalt shingles), shingles curling, cracking or shedding granules across the roof, several leaks, daylight or wet decking in the attic, and a sagging roof line. One problem in one spot is usually a repair. Not sure? Take the <a href="/repair-or-replace-roof-quiz/">repair or replace quiz</a> or get a <a href="/free-roof-inspection/">free roof inspection</a>.</div>
<h2>Signs you can check from the ground</h2><ol><li><b>Age.</b> If your roof is approaching the typical lifespan for its material, it's worth an inspection. See <a href="/how-long-does-a-roof-last/">how long roofs last</a> or estimate it with the <a href="/roof-life-calculator/">roof life calculator</a>.</li>
<li><b><a href="/curling-shingles/">Curling or cupping shingles</a>.</b> Edges that turn up or centers that sink are signs of wear or poor ventilation.</li>
<li><b><a href="/cracked-shingles/">Cracked</a> or <a href="/missing-shingles/">missing shingles</a></b>, especially across several areas of the roof.</li>
<li><b><a href="/granules-in-gutters/">Granules in the gutters</a>.</b> Shingles shed granules as they age, and heavy loss means less protection from sun and water.</li>
<li><b>A <a href="/sagging-roof/">sagging roof line</a></b>, which can mean water damage or structural problems and should be checked soon.</li>
<li><b>Damaged <a href="/roof-flashing/">flashing</a></b> around chimneys, vents and skylights.</li>
<li><b><a href="/moss-on-roof/">Moss</a> growing between shingles</b>, which holds water against the roof and lifts shingle edges.</li></ol>
<h2>Signs inside the house and attic</h2><ol start="8"><li><b>Daylight in the attic</b> or water stains on rafters and decking.</li>
<li><b><a href="/ceiling-water-stain/">Ceiling stains</a> or leaks</b>, especially more than one.</li>
<li><b>Soft or bouncy spots</b> in the decking, which a roofer will feel when walking the roof. See <a href="/roof-decking-replacement/">roof decking replacement</a>.</li>
<li><b>Rising energy bills</b> together with an old roof can point to ventilation or insulation problems. See <a href="/roof-ventilation/">roof ventilation</a>.</li></ol>
<h2 id="age-table">How old is too old?</h2><table><thead><tr><th>Roof type</th><th>Typical lifespan</th></tr></thead><tbody>
<tr><td>3-tab asphalt shingles</td><td>15 to 20 years</td></tr><tr><td>Architectural shingles</td><td>20 to 30 years</td></tr><tr><td>Metal</td><td>40 to 70 years</td></tr><tr><td>Wood shakes</td><td>20 to 40 years</td></tr><tr><td>Clay or concrete tile</td><td>50+ years (underlayment often sooner)</td></tr><tr><td>Slate</td><td>75 to 100+ years</td></tr><tr><td>Flat roofs (TPO, EPDM, mod-bit)</td><td>15 to 30 years</td></tr>
</tbody></table><p>Hot sun, hail, poor ventilation and bad installation all shorten these ranges.</p>
<h2 id="not-urgent">Signs that usually aren't urgent</h2><ul><li><b>Black streaks.</b> Usually algae; mostly cosmetic. See <a href="/roof-algae-black-streaks/">roof algae</a>.</li><li><b>A few <a href="/shingle-blisters/">blisters</a> or <a href="/nail-pops/">nail pops</a></b> on an otherwise sound roof are repairs.</li><li><b><a href="/roof-popping-noises/">Popping noises</a></b> on hot or cold days are usually wood expanding and contracting.</li></ul>
<h2 id="other-reasons">Other reasons people replace a roof</h2><ul><li>Your insurer wants an inspection, or won't renew because of roof age. See <a href="/old-roof-insurance/">insurance on an old roof</a>.</li><li>You're selling, or buying, a home. See <a href="/selling-house-old-roof/">selling a house with an old roof</a> and <a href="/roof-inspection-before-buying/">roof inspection before buying</a>.</li><li>You're adding solar panels to a roof with less than about 10 years left. See <a href="/replace-roof-before-solar/">replace your roof before solar</a>.</li><li>A storm damaged the roof and insurance may pay. See <a href="/storm-damage/">storm damage</a>.</li></ul>
<h2 id="cost">What a new roof costs</h2><p>A typical asphalt shingle replacement costs about $5,900 to $12,900 for an average home (Angi), while most repairs run about $400 to $1,900. See <a href="/roof-replacement-cost/">roof replacement cost</a>, price your roof with the <a href="/roof-cost-calculator/">roof cost calculator</a>, or read about <a href="/roof-financing/">roof financing</a>.</p>
<p>One sign alone doesn't always mean you need a whole new roof. A good roofer will explain what they see, show you photos, and tell you whether a repair is enough. See <a href="/roof-repair-or-replace/">repair or replace?</a></p>""",
 "Signs you need a new roof", P["tearoff"], signs_faq)

life_faq = [
 ("How long does a shingle roof last?", "Most asphalt shingle roofs last about 15 to 30 years. Older 3-tab shingles sit at the low end, often 15 to 20 years, while architectural (dimensional) shingles commonly last 25 to 30 years when installed and ventilated well. Hot, sunny and hail-prone climates shorten that."),
 ("How long does a metal roof last?", "Standing-seam metal roofs often last 40 to 70 years. Exposed-fastener metal panels are usually closer to 30 to 50 years, and their screws and washers need checking every several years."),
 ("What type of roof lasts the longest?", "Slate, clay tile and copper. InterNACHI's chart lists slate at 60 to 150 years, clay and concrete tile at 100 years or more and copper at 70 or more. On tile roofs the underlayment usually needs replacing well before the tile does."),
 ("How do I find out how old my roof is?", "Check closing documents or the home inspection report from when you bought the house, look up the roofing permit on your city or county permit website, ask the previous owner or neighbors who reroofed at the same time, or have a roofer estimate the age during an inspection."),
 ("Should I replace a 20-year-old roof?", "Not automatically. A 20-year-old architectural shingle roof in good shape may have years left, while a 20-year-old 3-tab roof in a hot or hail-prone area is often near the end. An inspection that looks at granule loss, curling, cracking and leaks tells you more than the age alone."),
 ("Does roof age affect homeowners insurance?", "Often, yes. Many insurers look at roof age when writing or renewing a policy, and some switch older roofs from replacement-cost to actual-cash-value coverage or decline to insure roofs past a certain age. Rules vary by insurer and state. See <a href=\"/old-roof-insurance/\">insurance for an old roof</a>."),
 ("What makes a roof wear out faster?", "Intense sun and heat, poor attic ventilation, hail and wind storms, trees rubbing or dropping debris, clogged gutters, and poor installation all shorten a roof's life."),
 ("Does a warranty tell me how long my roof will last?", "Not exactly. A 30-year or lifetime shingle warranty covers manufacturing defects, usually with conditions and prorating, and is not a promise of lifespan. The roofer's separate workmanship warranty covers installation errors, often for far fewer years."),
]
life_rows = [
 ("3-tab asphalt shingles", "15 to 20 years", "Thin, flat shingles; first to fail in sun and wind"),
 ("Architectural asphalt shingles", "25 to 30 years", "The most common new roof today"),
 ("Impact-resistant (Class 4) shingles", "25 to 30 years", "Better hail survival; possible insurance discount"),
 ("Standing-seam metal", "40 to 70 years", "Concealed fasteners; long life"),
 ("Exposed-fastener metal panels", "30 to 50 years", "Check screws and washers every few years"),
 ("Wood shakes", "20 to 40 years", "Needs upkeep; shorter in wet climates"),
 ("Concrete tile", "50 years or more", "Underlayment often needs replacing at 20 to 30 years"),
 ("Clay tile", "50 to 100 years", "Same underlayment caveat as concrete"),
 ("Natural slate", "75 to 100+ years", "Flashing and fasteners often fail before the slate"),
 ("Flat roofs: TPO, EPDM, modified bitumen", "15 to 30 years", "Depends on thickness, seams and drainage"),
]
life_table = "<table class=\"snap\"><thead><tr><th>Material</th><th>Typical lifespan</th><th>Notes</th></tr></thead><tbody>" + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in life_rows) + "</tbody></table>"
life = article("/how-long-does-a-roof-last/", "How Long Does a Roof Last? Lifespan by Material (2026 Chart) | Bedrock Roof", "How long does a roof last?",
 "How long a roof lasts by material: shingles 15 to 30 years, metal 40 to 70, tile 50+, slate 75+. How climate shortens it, how to tell your roof's age, and when to replace.",
 "Every roof wears out eventually. Here's how long each common roofing material lasts, what shortens it, and how to tell how much life your roof has left.",
 f"""<div class="callout quick"><b>Quick answer:</b> An asphalt shingle roof typically lasts 15 to 30 years (3-tab about 15 to 20, architectural about 25 to 30). Metal roofs last about 40 to 70 years, concrete and clay tile 50 years or more, and slate 75 to 100 years or longer. Flat commercial membranes usually last 15 to 30 years. Hot sun, hail, poor ventilation and bad installation all shorten those numbers.</div>
<h2>Roof lifespan by material</h2>{life_table}
<p class="small">Our planning ranges for a properly installed and ventilated roof, based on the published sources below. For low-slope commercial systems see <a href="/commercial-roof-lifespan/">commercial roof lifespan</a>.</p>
<h2 id="sources">What different sources say (years)</h2>
<p>No single number is official. Here is how three published charts compare: InterNACHI (a home inspectors' group), Angi, and Roof Observations (a roofing consultant).</p><table class="snap"><thead><tr><th>Material</th><th>Inter&shy;NACHI</th><th>Angi</th><th>Roof Obser&shy;vations</th></tr></thead><tbody><tr><td>Asphalt shingles, 3-tab</td><td>20</td><td>20&ndash;30</td><td>12&ndash;25</td></tr><tr><td>Asphalt shingles, architectural</td><td>30</td><td>20&ndash;30</td><td>25&ndash;40</td></tr><tr><td>Metal, steel standing seam</td><td>40&ndash;80</td><td>30&ndash;50</td><td>40&ndash;60</td></tr><tr><td>Metal, corrugated steel</td><td>40&ndash;80</td><td>30&ndash;50</td><td>30&ndash;60</td></tr><tr><td>Copper</td><td>70+</td><td>70+</td><td>90&ndash;150</td></tr><tr><td>Wood shakes or shingles</td><td>25</td><td>25&ndash;50</td><td>25&ndash;50</td></tr><tr><td>Concrete tile</td><td>100+</td><td>50&ndash;100</td><td>40&ndash;100</td></tr><tr><td>Clay tile</td><td>100+</td><td>50&ndash;100</td><td>50&ndash;150</td></tr><tr><td>Slate</td><td>60&ndash;150</td><td>60&ndash;150</td><td>40&ndash;80 soft, 100&ndash;200 hard</td></tr><tr><td>Synthetic slate or shake</td><td>10&ndash;35</td><td>not listed</td><td>40&ndash;60</td></tr><tr><td>EPDM rubber (flat)</td><td>15&ndash;25</td><td>30&ndash;50</td><td>15&ndash;35</td></tr><tr><td>TPO (flat)</td><td>7&ndash;20</td><td>not listed</td><td>20&ndash;30</td></tr><tr><td>Modified bitumen (flat)</td><td>20</td><td>not listed</td><td>15&ndash;30</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://www.nachi.org/life-expectancy.htm" rel="nofollow noopener">InterNACHI, estimated life expectancy chart</a>; <a href="https://www.angi.com/articles/how-long-does-roof-last.htm" rel="nofollow noopener">Angi, how long does a roof last (July 2026)</a>; <a href="https://roofobservations.com/roof-lifespan-for-every-type-of-roof/" rel="nofollow noopener">Roof Observations, typical roof lifespan (October 2025)</a>.</span> Angi gives one range for all asphalt shingles and one for metal. The biggest disagreements are over newer products, such as TPO and synthetic slate, which haven't been around long enough to settle the question. For those, look closely at the warranty and the thickness you're buying.</p>
<h2 id="replaced">Roofs are often replaced before they wear out</h2>
<p>How long a roof <em>can</em> last and how long roofs <em>do</em> last are different. A Nearmap study of 2.8 million roof images found the median roof was <b>16.2 years old in Nevada</b>, the oldest of any state, and only <b>8.9 years old in Louisiana</b>, the youngest. <span class="src">Source: <a href="https://www.thezebra.com/resources/home/roof-age-and-location/" rel="nofollow noopener">The Zebra, citing Nearmap</a>.</span> That is the age of roofs in place now, not their lifespan, but it shows how much sooner roofs get replaced in storm country.</p>
<p>Age also matters in a hurricane. A 2026 study led by federal researchers at NIST looked at shingle roofs hit by Hurricane Laura and found damage rose noticeably once roofs reached about <b>8 years old</b>. The authors say that number fits this storm and isn't a general rule. <span class="src">Source: <a href="https://www.nist.gov/publications/effects-roof-age-asphalt-shingle-performance-during-high-wind-events" rel="nofollow noopener">NIST, effects of roof age on shingle performance (July 2026)</a>.</span></p>
<h2>How climate changes the number</h2><ul>
<li><b>Hot, sunny South and Southwest</b> (Florida, Texas, Arizona, Nevada): heat and UV dry out asphalt shingles, so 15 to 20 years is common for many shingle roofs. Tile and reflective metal hold up better.</li>
<li><b>Hail belt</b> (Texas to the Dakotas and Colorado's Front Range): a single storm can end a roof's life early. Many roofs here are replaced on insurance claims long before they wear out. See <a href="/hail-damage-roof/">hail damage</a>.</li>
<li><b>Hurricane coasts</b>: wind lifts and tears shingles; roofs installed to newer wind codes last longer. See <a href="/best-roof-for-hurricanes/">best roof for hurricanes</a>.</li>
<li><b>Cold, snowy North</b>: freeze-thaw cycles and <a href="/ice-dams/">ice dams</a> damage the eaves; good ventilation and an ice-and-water barrier matter most.</li>
<li><b>Wet Pacific Northwest</b>: moss and constant moisture shorten shingle and wood roofs. See <a href="/moss-on-roof/">moss on a roof</a>.</li></ul>
<p>Each of our <a href="/roofers/">city pages</a> lists the local climate risks for roofs and the median age of homes there, from Census data. See the full ranking in <a href="/home-age-by-city/">home age by city</a>.</p>
<h2>How to tell how old your roof is</h2><ol>
<li><b>Paperwork:</b> your purchase documents, seller disclosure or home inspection report often list the roof's age.</li>
<li><b>Permit records:</b> most cities and counties have a permit search website. A reroof permit shows the date the current roof went on.</li>
<li><b>Ask around:</b> previous owners, or neighbors whose homes were built and reroofed at the same time.</li>
<li><b>Inspection:</b> a roofer can estimate age from the shingle style, granule loss and wear. A <a href="/free-roof-inspection/">free roof inspection</a> also tells you how much life is left.</li></ol>
<p>Then plug the age, material and your climate into the <a href="/roof-life-calculator/">roof life calculator</a> for an estimate of remaining years.</p>
<h2>Signs your roof is near the end</h2><ul>
<li>Shingles curling, cupping or cracking, or bare spots where granules have worn off (<a href="/granules-in-gutters/">granules in the gutters</a> are an early clue).</li>
<li>Missing shingles after ordinary wind.</li>
<li>Leaks or <a href="/ceiling-water-stain/">ceiling stains</a> in more than one spot.</li>
<li>A sagging roofline or soft spots in the decking.</li>
<li>Daylight through the roof boards in the attic.</li></ul>
<p>See the full list of <a href="/signs-you-need-a-new-roof/">11 signs you need a new roof</a>.</p>
<h2>Repair or replace an aging roof?</h2><p>A common rule of thumb: once a roof has used about two-thirds of its expected life, money spent on big repairs is often better put toward a replacement, especially if the damage covers more than about a third of the roof. A single leak on a younger roof is usually worth repairing. Read <a href="/roof-repair-or-replace/">repair or replace your roof</a> or take the <a href="/repair-or-replace-roof-quiz/">1-minute quiz</a>, and check typical prices in <a href="/roof-replacement-cost/">roof replacement cost</a>.</p>
<h2>Roof age and insurance</h2><p>Insurers increasingly price policies on roof age. Some pay only actual cash value (depreciated) on older roofs, some require an inspection past a certain age, and some won't write new policies on roofs older than about 15 to 20 years. Florida has its own rules; see <a href="/florida-roof-age-insurance-law/">Florida's roof age insurance law</a>. If your insurer is asking about your roof's age, a <a href="/four-point-inspection/">4-point inspection</a> or roof certification may be needed.</p>
<h2>How to make your roof last longer</h2><ul><li>Keep gutters clean and trim back branches.</li><li>Have the roof checked after major storms and every few years as it ages.</li><li>Fix small problems like loose flashing or cracked <a href="/pipe-boot-leak/">pipe boots</a> early.</li><li>Make sure the attic is properly <a href="/roof-ventilation/">ventilated</a> and insulated.</li><li>Don't pressure-wash shingles; use gentle cleaning for algae and moss.</li></ul>""",
 "Roof lifespan", P["home2"], life_faq)

# ------------------------------------------------------------------ in-depth guides (Nov 2026)
scam_faq = [
 ("What is a storm chaser roofer?", "A storm chaser is a roofing crew, often from out of state, that follows major hail and wind storms and goes door to door looking for insurance-paid jobs. Some are legitimate, but many are hard to reach once the job is done, which matters when a warranty or leak problem comes up."),
 ("Can a roofer pay or waive my insurance deductible?", "No. Your deductible is your share of the claim. Texas makes it illegal for a contractor to offer to waive, rebate or absorb it, with a fine of up to $2,000 and up to six months in jail. Florida can fine a contractor up to $10,000 per violation for offering a waiver in exchange for an inspection or claim."),
 ("Can I cancel a roofing contract I signed at my door?", "Often, yes. The federal Cooling-Off Rule covers most sales of $25 or more made at your home and gives you until midnight of the third business day. There are exceptions, and some states give longer."),
 ("Is a free roof inspection a scam?", "Not by itself. Many honest roofers inspect for free to win the job. Be careful when it comes from an unexpected knock on the door, when they won't show you dated photos, or when you must sign something first."),
 ("Should I sign a contract with a roofer on the day of the inspection?", "You don't have to, and it's usually better not to. Get at least two written quotes, check the contractor's license and insurance, and read any contract or insurance agreement before signing."),
 ("How much should a roofing deposit be?", "It varies by company and by state, and some states cap deposits on home improvement contracts. Be cautious of anyone who wants a large share of the price in cash before materials arrive, and pay by a traceable method."),
]
scams = article("/roofing-scams/", "Roofing Scams and Red Flags: How to Avoid a Storm Chaser | Bedrock Roof", "Roofing scams and red flags: how to protect yourself",
 "The most common roofing scams after storms, the red flags to watch for, and how to check a roofer before you sign anything.",
 "How roofing and insurance scams work, what four 2026 cases looked like, and how long you have to cancel if you already signed.",
 """<div class="callout quick"><b>Quick answer:</b> The biggest roofing red flags are a roofer who knocks on your door right after a storm, pushes you to sign the same day, offers to pay or waive your insurance deductible, wants a large cash payment up front, or can't show a license (where your state requires one) and proof of insurance. Already signed at your door? Federal rules often give you <b>three business days to cancel</b>. <span class="src">Source: <a href="https://consumer.ftc.gov/articles/buyers-remorse-ftcs-cooling-rule-may-help" rel="nofollow noopener">Federal Trade Commission, Cooling-Off Rule</a>.</span></div>
<h2>The most common roofing scams</h2>
<h3>1. The door-knock after a storm</h3><p>After hail or high winds, crews go door to door offering free inspections. Some are reputable local companies, but some are out-of-town crews that will be gone when the warranty matters. Ask for a local address and look the company up before you let anyone on your roof.</p>
<h3>2. "We'll cover your deductible"</h3><p>An offer to pay, rebate or waive your deductible sounds generous, but it means the roofer is either inflating the claim or cutting corners on the work. In Texas it's illegal to offer, and a roofer can face a fine of up to $2,000 and six months in jail. In Florida, a contractor can be fined up to $10,000 per violation for offering a deductible waiver in exchange for a roof inspection or claim. <span class="src">Source: <a href="https://www.tdi.texas.gov/tips/state-law-cracks-down-on-roof-scams.html" rel="nofollow noopener">Texas Department of Insurance, roof scam law</a>; <a href="https://www.flsenate.gov/Laws/Statutes/2026/489.147" rel="nofollow noopener">Florida Statutes s. 489.147</a>.</span></p>
<h3>3. Damage that wasn't there before</h3><p>Dishonest inspectors have been caught creating "hail hits" or tearing shingles to make damage look worse. If someone goes up on your roof, ask for clear, dated photos, and consider getting a second opinion before filing a claim.</p>
<h3>4. The contingency agreement that's really a contract</h3><p>Some roofers ask you to sign a form "so we can talk to your insurance company." Read it carefully. Some of these forms commit you to hiring that roofer if the claim is approved. Ask what you're signing and get a copy. Our <a href="/roofing-contract/">roofing contract guide</a> covers the clauses to look for.</p>
<h3>5. Large cash deposits</h3><p>Paying most of the job in cash before work starts leaves you with little leverage if the crew never shows up. Pay by check or card, keep receipts, and tie payments to progress, like delivery of materials and completion.</p>
<h3>6. The too-good-to-be-true price</h3><p>A bid far below the others can mean skipped underlayment, reused flashing, no permit or uninsured workers. Compare <a href="/roof-replacement-cost/">itemized quotes</a> line by line so you know what each one includes.</p>
<h3>7. The roofer who "handles" your insurance claim</h3><p>A roofer can meet the adjuster and explain the damage. Negotiating the claim for you is a different job. Texas, for one, doesn't let a roofer act as a public insurance adjuster on a roof they're also working on. <span class="src">Source: <a href="https://www.tdi.texas.gov/Consumer/storms/roofing-and-insurance-know-the-law.html" rel="nofollow noopener">Texas Department of Insurance, know the law</a>.</span> Your insurer may also ask you to prove you paid the deductible, so a secret discount can come back on you. <span class="src">Source: <a href="https://www.tdi.texas.gov/Consumer/storms/roofing-and-insurance-know-the-law.html" rel="nofollow noopener">Texas Department of Insurance, know the law</a>.</span> See <a href="/roof-insurance-claim/">how a roof claim works</a>.</p>
<h2>What roofing scams looked like in 2026</h2><p>These are recent state cases. The first three are open lawsuits and the fourth ended in a settlement, so these are claims, not court findings.</p>
<table class="snap"><thead><tr><th>State</th><th>What the state said happened</th><th>Money involved</th></tr></thead><tbody>
<tr><td>Ohio, March</td><td>An out-of-state storm contractor took deposits for roofs and siding in the storm-hit northeast of the state and never did the work</td><td>$188,000 across 24 complaints</td></tr>
<tr><td>Texas, May</td><td>A Dallas-area roofer pushed people to sign and pay up front, then left jobs unfinished. One homeowner reported paying a $10,000 insurance check and seeing no work for six months</td><td>About $500,000, by a newspaper's estimate</td></tr>
<tr><td>Florida, September</td><td>A firm knocked on doors after two hurricanes, collected insurance payouts, didn't finish the work and put liens on homes. More than 60% of the people who complained were seniors</td><td>About $1 million from at least 80 people</td></tr>
<tr><td>Florida, December</td><td>A Jacksonville roofer settled after more than 130 complaints. Homeowners said they were told insurance would pay for nearly everything, then got bills, liens and foreclosure suits</td><td>$450,000 in refunds agreed</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://ohioattorneygeneral.gov/Media/News-Releases/March-2026/AG-Yost-Sues-Storm-Chasing-Contractor-for-Consumer" rel="nofollow noopener">Ohio Attorney General (March 2026)</a>; <a href="https://www.keranews.org/news/2026-05-20/ken-paxton-dallas-area-roofing-company-over-alleged-consumer-scam-targeting-homeowners-elderly-texans" rel="nofollow noopener">KERA News (May 2026)</a>; <a href="https://www.insurancejournal.com/news/southeast/2026/09/28/887027.htm" rel="nofollow noopener">Insurance Journal (September 2026)</a>; <a href="https://www.insurancejournal.com/news/southeast/2026/12/01/894099.htm" rel="nofollow noopener">Insurance Journal (December 2026)</a>.</span> The shared lesson: don't hand over the deposit or the insurance check in one lump before work starts, and get the full price in writing before you sign.</p>
<h2>Already signed? How long you have to cancel</h2><ul>
<li><b>Anywhere in the U.S.:</b> for most sales of $25 or more made at your home, the federal Cooling-Off Rule lets you cancel for a full refund until midnight of the third business day. Saturdays count; Sundays and federal holidays don't. It has exceptions, including some emergency work and repairs you asked the seller to come and do. <span class="src">Source: <a href="https://consumer.ftc.gov/articles/buyers-remorse-ftcs-cooling-rule-may-help" rel="nofollow noopener">Federal Trade Commission, Cooling-Off Rule</a>.</span></li>
<li><b>Florida:</b> if you signed within 180 days of the event behind a governor's state of emergency, and your home is in that area, you can cancel a roof contract within 10 days of signing or by the official start date, whichever comes first. <span class="src">Source: <a href="https://www.flsenate.gov/Laws/Statutes/2026/489.147" rel="nofollow noopener">Florida Statutes s. 489.147</a>.</span></li>
<li><b>Other states</b> have their own rules, and some give more time. Your state attorney general's office can tell you.</li></ul>
<p>Cancel in writing. Sign and date the cancellation form you were given, or write a short letter if you got none. Mail it before midnight of the third business day, by certified mail, and keep a copy and the receipt. <span class="src">Source: <a href="https://consumer.ftc.gov/articles/buyers-remorse-ftcs-cooling-rule-may-help" rel="nofollow noopener">Federal Trade Commission, Cooling-Off Rule</a>.</span></p>
<h2>Red flags checklist</h2><ul><li>Pressure to sign today, or "this price is only good right now".</li><li>No physical local address, or a phone number that goes straight to voicemail.</li><li>Can't or won't show a license (where required) and current certificates of liability and workers' comp insurance.</li><li>Offers to handle your claim "for free" in exchange for a signature.</li><li>Asks you to sign a blank or incomplete contract.</li><li>Won't pull a building permit, or asks you to pull it yourself.</li><li>Only accepts cash.</li></ul>
<h2>How to check a roofer in 10 minutes</h2><ol><li>Look up the license or registration on your state or city website. Our <a href="/roofers/">state pages</a> explain each state's rules.</li><li>Ask for certificates of insurance and call the insurer to confirm they're current.</li><li>Search the company name with words like "complaint" or "scam", and check your state attorney general's site.</li><li>Ask for two or three local references from the past year.</li><li>Get the warranty, the scope of work and the payment schedule in writing.</li></ol>
<p>Ohio's attorney general adds three habits worth copying anywhere: get at least three written estimates, pay in installments tied to progress, and consider a credit card so you can dispute a charge. <span class="src">Source: <a href="https://ohioattorneygeneral.gov/Media/News-Releases/March-2026/AG-Yost-Sues-Storm-Chasing-Contractor-for-Consumer" rel="nofollow noopener">Ohio Attorney General (March 2026)</a>.</span></p>
<h2>If you think you've been scammed</h2><p>Stop payment if you can, keep every document and photo, and report it to your state attorney general's consumer protection office and your insurer. The Federal Trade Commission also takes reports at <a href="https://reportfraud.ftc.gov/" rel="nofollow noopener">ReportFraud.ftc.gov</a>.</p>
<p>For the full hiring checklist, see <a href="/choosing-a-roofer/">how to choose a roofer you can trust</a>.</p>""",
 "Roofing scams", P["roofsky"], scam_faq)

mat_faq = [
 ("What is the most common roofing material in the U.S.?", "Asphalt shingles. Home Innovation Research Labs reported in 2018 that they went on more than 80% of U.S. home roofing and re-roofing projects. In a 2026 This Old House survey of 1,000 homeowners, 48% said they had asphalt shingles, 13% metal and 10% concrete tile."),
 ("Is a metal roof worth the extra cost?", "It can be if you plan to stay in the home a long time. Metal usually costs more up front but often lasts two to three times as long as asphalt shingles and handles wind, snow and wildfire embers well."),
 ("What roof lasts the longest?", "Natural slate and clay tile can last a century or more when installed and maintained well. Their weight and cost limit where they're used."),
 ("Can I put a new roof over my old shingles?", "Some codes allow one extra layer of asphalt shingles over an existing layer, but many roofers recommend a full tear-off so they can inspect and repair the decking. Your local building code and the shingle manufacturer's warranty terms decide what's allowed."),
 ("What is the cheapest roofing material?", "For pitched roofs, 3-tab asphalt shingles and rolled roofing cost the least, though most roofers now install architectural shingles, which cost a little more and last longer. For flat roofs, modified bitumen and EPDM rubber are usually the lowest-cost options. See <a href=\"/rolled-roofing-vs-shingles/\">rolled roofing vs shingles</a>."),
 ("What is the best roofing material for hail?", "Class 4 impact-resistant shingles and heavier-gauge standing-seam metal hold up best, and in hail states many insurers offer a premium discount for Class 4 roofs. See <a href=\"/impact-resistant-shingles/\">impact-resistant shingles</a>."),
 ("What is the best roofing material for hurricanes and high wind?", "Standing-seam metal, concrete or clay tile, and high-wind-rated architectural shingles installed to local code with a sealed roof deck. Installation details such as nailing pattern and edge metal matter as much as the product."),
 ("What roofing material is best for a flat or commercial roof?", "TPO is the most common single-ply membrane on new commercial roofs, with EPDM rubber, PVC, modified bitumen, spray foam and roof coatings as the other main options. The best fit depends on the building, foot traffic, ponding water and budget. See <a href=\"/flat-roof-types/\">flat roof types</a>."),
 ("Is synthetic slate or shake a good alternative?", "Often. Composite slate and shake give a similar look at a fraction of the weight of natural slate or tile, usually without extra framing, and many carry Class 4 impact and Class A fire ratings. See <a href=\"/synthetic-roofing/\">synthetic roofing</a>."),
]
mats_rows = [
 ("Asphalt shingles", "15 to 30 years", "$", "Most homes; easy to repair; architectural shingles last longer than 3-tab"),
 ("Impact-resistant (Class 4) shingles", "20 to 30 years", "$$", "Hail-prone areas; some insurers offer discounts"),
 ("Standing-seam metal", "40 to 70 years", "$$$", "Wind, snow, wildfire areas; long lifespan"),
 ("Metal shingles or panels (exposed fastener)", "30 to 50 years", "$$", "Budget metal; fasteners need periodic checks"),
 ("Concrete tile", "50 years or more", "$$$", "Hot, sunny and hurricane areas; heavy"),
 ("Clay tile", "50 to 100 years", "$$$$", "Spanish and Mediterranean styles; very heavy"),
 ("Natural slate", "75 to 100+ years", "$$$$", "Historic homes; needs specialist roofers"),
 ("Wood shakes", "20 to 40 years", "$$$", "Look of natural wood; not ideal in wildfire areas unless treated"),
 ("Flat-roof membranes (TPO, EPDM, modified bitumen)", "15 to 30 years", "$$", "Low-slope and flat roofs"),
]
mats_table = "<table class=\"snap\"><thead><tr><th>Material</th><th>Typical lifespan</th><th>Relative cost</th><th>Best for</th></tr></thead><tbody>" + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in mats_rows) + "</tbody></table>"
materials = article("/roofing-materials/", "Roofing Materials Compared: Cost and Lifespan Chart (2026) | Bedrock Roof", "Roofing materials compared: asphalt, metal, tile and slate",
 "Compare roofing materials side by side: installed cost per square foot, lifespan, weight, and which climates suit asphalt, metal, tile, slate, synthetic and flat-roof membranes.",
 "The right roof depends on your climate, budget, home style and how long you plan to stay. Here's how the main options compare.",
 f"""<div class="callout quick"><b>Quick answer:</b> Asphalt shingles are the cheapest and most common choice and typically last 15 to 30 years. Metal costs more but often lasts 40 to 70 years and handles wind, snow and embers well. Concrete and clay tile suit hot, sunny and hurricane-prone areas and can last 50 years or more. Slate lasts the longest but is the most expensive and heaviest.</div>
<h2>Side-by-side comparison</h2>{mats_table}
<p class="small">Lifespans are typical ranges and depend heavily on installation quality, ventilation, climate and maintenance. Relative cost compares installed price for a typical home, from $ (lowest) to $$$$ (highest).</p>
<h2>Installed cost per square foot</h2>
<table class="snap"><thead><tr><th>Material</th><th>Installed cost (per sq ft)</th><th>Details</th></tr></thead><tbody>
<tr><td>Asphalt shingles</td><td>about $4 to $11 (full replacement)</td><td><a href="/roof-replacement-cost/">Roof replacement cost</a>, <a href="/architectural-vs-3-tab-shingles/">architectural vs 3-tab</a></td></tr>
<tr><td>Metal</td><td>about $4 to $30</td><td><a href="/metal-roof-cost/">Metal roof cost</a>, <a href="/standing-seam-metal-roof/">standing seam</a></td></tr>
<tr><td>Concrete tile</td><td>about $9 to $18</td><td><a href="/tile-roof-cost/">Tile roof cost</a>, <a href="/clay-vs-concrete-tile/">clay vs concrete</a></td></tr>
<tr><td>Clay tile</td><td>about $8 to $25</td><td><a href="/tile-roof/">Tile roofs</a></td></tr>
<tr><td>Natural slate</td><td>about $20 to $30</td><td><a href="/slate-roof-cost/">Slate roof cost</a></td></tr>
<tr><td>Synthetic slate or shake</td><td>about $9 to $15</td><td><a href="/synthetic-roofing/">Synthetic roofing</a></td></tr>
<tr><td>Cedar shake</td><td>about $6 to $15</td><td><a href="/cedar-shake-roof/">Cedar shake roofs</a></td></tr>
<tr><td>Flat-roof membranes (mod bit, EPDM, TPO)</td><td>about $4 to $14</td><td><a href="/flat-roof-replacement-cost/">Flat roof replacement cost</a></td></tr></tbody></table>
<p class="small">Ranges come from the national cost data (Angi, HomeAdvisor and others) cited on each linked page. Local labor, roof pitch, tear-off layers and decking repairs move the final price. For a ballpark on your own roof, try the <a href="/roof-cost-calculator/">roof cost calculator</a>.</p>
<h2 id="per-year">Cost per year of life</h2>
<p>A cheap roof you replace twice may not be cheap. This table takes the prices above for 2,000 square feet of roof and divides them by InterNACHI's life expectancy. Where the chart gives a range, we used the low end, so long-lasting roofs could do better than this:</p>
<table class="snap"><thead><tr><th>Material</th><th>2,000 sq ft roof</th><th>Years used</th><th>Cost per year</th></tr></thead><tbody>
<tr><td>Architectural shingles</td><td>$8,000 to $22,000</td><td>30</td><td>$267 to $733</td></tr>
<tr><td>Steel</td><td>$12,000 to $32,000</td><td>40</td><td>$300 to $800</td></tr>
<tr><td>Concrete tile</td><td>$18,000 to $36,000</td><td>100</td><td>$180 to $360</td></tr>
<tr><td>Cedar shake</td><td>$12,000 to $30,000</td><td>25</td><td>$480 to $1,200</td></tr>
<tr><td>Natural slate</td><td>$40,000 to $60,000</td><td>60</td><td>$667 to $1,000</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://www.nachi.org/life-expectancy.htm" rel="nofollow noopener">InterNACHI, estimated life expectancy chart</a>; <a href="https://www.angi.com/articles/steel-roof-cost.htm" rel="nofollow noopener">Angi, steel roof cost (2026 data)</a>.</span> These figures leave out repairs. That matters most for tile, whose underlayment often needs replacing after 20 to 30 years. The long-life materials only pay off if you, or a buyer who pays more for the house, get to use those years.</p>
<h2>Weight, wind and fire ratings</h2>
<table class="snap"><thead><tr><th>Material</th><th>Approx. weight (per 100 sq ft)</th><th>Fire rating</th><th>Notes</th></tr></thead><tbody>
<tr><td>Asphalt shingles</td><td>about 195 lb (3-tab), 305 lb (architectural), 425 lb (luxury)</td><td>Usually Class A</td><td>Architectural lines carry higher wind ratings than 3-tab</td></tr>
<tr><td>Metal</td><td>about 40 to 70 lb (aluminum), 80 to 150 lb (steel)</td><td>Class A (with rated underlayment)</td><td>Lightest option; standing seam handles high wind well</td></tr>
<tr><td>Concrete or clay tile</td><td>about 600 to 1,100 lb (concrete), 600 to 1,500 lb (clay)</td><td>Class A</td><td>May need structural reinforcement when switching from shingles</td></tr>
<tr><td>Natural slate</td><td>about 700 lb (standard 3/16 inch) to 1,500 lb (3/8 inch)</td><td>Class A</td><td>Needs a strong roof frame and slate specialists</td></tr>
<tr><td>Synthetic slate or shake</td><td>about 310 lb for one common brand</td><td>Often Class A</td><td>Many products are also Class 4 impact rated</td></tr>
<tr><td>Wood shake</td><td>about 400 to 600 lb dry, and up to 960 lb wet</td><td>Varies; untreated is not Class A</td><td>Check wildfire rules before choosing</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://roofobservations.com/weight-of-roofing-materials/" rel="nofollow noopener">Roof Observations, weight of roofing materials, from manufacturer and trade data</a>.</span> On 2,000 square feet of roof, going from architectural shingles to concrete tile adds roughly 6,000 to 16,000 pounds, so have an engineer check the framing first. Weights vary by product.</p>
<h2>How climate changes the choice</h2><ul>
<li><b>Hail country</b> (Texas to the Dakotas and the Front Range): impact-resistant shingles or metal. See <a href="/hail-damage-roof/">hail damage</a>.</li>
<li><b>Hurricane coasts</b>: high-wind-rated shingles, tile or standing-seam metal installed to local wind codes, plus a sealed roof deck.</li>
<li><b>Snow and ice</b>: any good material, plus an ice-and-water barrier at the eaves and proper attic ventilation to prevent ice dams.</li>
<li><b>Desert heat</b>: tile or reflective "cool roof" materials to cut heat gain.</li>
<li><b>Wildfire areas</b>: Class A fire-rated roofing, such as asphalt, metal or tile, with ember-resistant vents.</li>
<li><b>Wet Pacific Northwest</b>: moss-resistant shingles or metal, with careful flashing.</li></ul>
<p>Our <a href="/roofers/">city pages</a> list the main roof risks and common material choices for each city.</p>
<h2>Commercial and flat-roof materials</h2>
<p>Low-slope roofs on businesses, apartments and warehouses use membranes and coatings instead of shingles:</p><ul>
<li><b>TPO</b>: white, heat-welded single-ply membrane; the most common choice on new commercial roofs. See <a href="/tpo-vs-epdm/">TPO vs EPDM</a> and <a href="/tpo-vs-pvc/">TPO vs PVC</a>.</li>
<li><b>EPDM rubber</b>: durable black or white rubber sheet with a long track record.</li>
<li><b>Modified bitumen</b>: layered asphalt-based roll roofing, common on small flat roofs. See <a href="/modified-bitumen-vs-tpo/">modified bitumen vs TPO</a>.</li>
<li><b>Spray foam (SPF)</b>: seamless insulation and roof in one. See <a href="/spray-foam-vs-tpo/">spray foam vs TPO</a>.</li>
<li><b>Roof coatings</b>: silicone or acrylic layers that can extend an aging roof's life. See <a href="/commercial-roof-coatings/">commercial roof coatings</a>.</li>
<li><b>Metal</b>: standing-seam and panel systems on low-slope buildings. See <a href="/commercial-metal-roof/">commercial metal roofs</a>.</li></ul>
<p>Need a commercial roof priced? <a href="/get-quotes/">Request a free commercial roofing quote</a>.</p>
<h2>Compare two materials head to head</h2><ul>
<li><a href="/metal-roof-vs-shingles/">Metal roof vs shingles</a></li>
<li><a href="/asphalt-shingles-vs-tile/">Asphalt shingles vs tile</a></li>
<li><a href="/metal-roof-vs-tile/">Metal roof vs tile</a></li>
<li><a href="/cedar-shake-vs-asphalt-shingles/">Cedar shake vs asphalt shingles</a></li>
<li><a href="/standing-seam-vs-metal-shingles/">Standing seam vs metal shingles</a></li>
<li><a href="/solar-shingles-vs-solar-panels/">Solar shingles vs solar panels</a></li></ul>
<h2>Questions to ask about any material</h2><ol><li>What wind and impact ratings does this product have, and what does my local code require?</li><li>What does the manufacturer's warranty cover, and does it require a certified installer?</li><li>What underlayment, flashing and ventilation are included in the quote?</li><li>Can my roof structure carry the weight? (Important for tile and slate.)</li><li>Are there HOA or historic-district rules on color or material?</li></ol>
<p>Material is only part of the cost. See <a href="/roof-replacement-cost/">roof replacement cost</a> and <a href="/how-long-does-a-roof-last/">how long a roof lasts</a>.</p>""",
 "Roofing materials", P["metal"], mat_faq)

claim_faq = [
 ("How long does an insurance company have to respond to a roof claim?", "It depends on your state. In Texas, for example, the insurer has 15 business days to acknowledge the claim and 15 business days after receiving everything it needs to accept or deny it, with one 45-day extension if it explains why; a denial must be in writing (Texas Department of Insurance)."),
 ("Should I call my insurer or a roofer first?", "For obvious damage, report it to your insurer promptly, since policies set deadlines. Many homeowners also have a roofer inspect first so they know whether damage is worth a claim, especially when it might be close to the deductible."),
 ("What is the difference between ACV and RCV?", "Actual cash value (ACV) pays what the roof was worth at the time of the loss, after depreciation. Replacement cost value (RCV) pays to replace it with a similar new roof, often in two payments: the depreciated amount first and the rest after the work is done."),
 ("What if I disagree with the adjuster?", "Ask for the estimate in writing, send your roofer's estimate and photos, and ask for a re-inspection. Many policies include an appraisal clause for disputes over the amount, and you can contact your state's department of insurance."),
 ("Will a roof claim raise my premium?", "It can. Insurers price policies using claim history and local risk. A weather claim affecting a whole area is generally treated differently from a one-off claim, but rules vary by state and insurer."),
 ("How long do I have to file a roof claim after a storm?", "It depends on your policy and state. Many policies ask for prompt notice and set a deadline, commonly one to two years after the date of loss, and some states set shorter limits for wind and hail. Check your policy's 'duties after loss' section and report as soon as you can."),
 ("What if my roof claim is denied?", "Ask for the denial in writing with the policy language it relies on, get a written inspection from a roofer, and request a re-inspection. You can also use the appraisal clause, hire a licensed public adjuster, or contact your state's department of insurance. See <a href=\"/roof-claim-denied/\">roof claim denied</a>."),
 ("Do I have to use the roofer my insurance company recommends?", "No. In most states you can choose your own licensed roofer. The insurer pays based on its estimate, so give your roofer the adjuster's estimate and ask them to flag anything missing."),
]
claim = article("/roof-insurance-claim/", "Roof Insurance Claim: How to File, Timeline, Payout & Help | Bedrock Roof", "How to file a roof insurance claim, step by step",
 "How to file a roof insurance claim for storm damage: 8 steps, documents checklist, adjuster visit, claim timeline, ACV vs. RCV payout math and where to get roof insurance claim help.",
 "A roof claim goes more smoothly when you know the steps and keep good records. Here's the process from storm to final payment.",
 """<p class="note"><i>This is general information, not insurance or legal advice. Your policy and your insurer decide what's covered.</i></p>
<div class="callout quick"><b>Quick answer:</b> To file a roof claim, document the damage with dated photos, prevent further damage with a tarp if it's safe, read your policy's deductible and deadlines, report the claim promptly, meet the insurance adjuster with your own roofer if possible, and compare the insurer's estimate to a written roofer's estimate before approving work.</div>
<h2>Step 1: Make sure it's safe, then document everything</h2><p>Stay off a wet or damaged roof. From the ground, photograph missing shingles, dented gutters and vents, debris and interior water stains. Note the date of the storm. Local news or weather service reports of hail or high winds that day are useful to keep.</p>
<h2>Step 2: Prevent more damage</h2><p>Most policies expect you to take reasonable steps to stop further damage, like tarping an opening or catching drips. Keep receipts. Your insurer may reimburse reasonable temporary repairs.</p>
<h2>Step 3: Read your policy</h2><ul><li><b>Deductible:</b> Is it a flat amount or a percentage of your home's insured value? Many hurricane and wind-hail deductibles are percentages.</li><li><b>Roof payment terms:</b> Does the policy pay replacement cost (RCV) or actual cash value (ACV) for the roof? Some policies use a payment schedule based on roof age.</li><li><b>Deadlines:</b> Note how long you have to report damage and to complete repairs.</li></ul>
<h2>Step 4: Get a professional inspection</h2><p>A roofer can tell you whether the damage is storm-related and whether repairs are likely to exceed your deductible. Get the findings in writing with photos. Be wary of anyone who pressures you to sign a contract before your claim is decided. See <a href="/roofing-scams/">roofing scams and red flags</a>.</p>
<h2>Step 5: File the claim</h2><p>Report it by phone, app or website. Give the date of loss, describe the damage and share photos. Write down your claim number and the adjuster's name.</p>
<h2>Step 6: The adjuster's inspection</h2><p>The insurer sends an adjuster to inspect the roof. It often helps to have your roofer there to point out damage. Ask for a copy of the adjuster's estimate.</p>
<h2>Step 7: Compare estimates and resolve differences</h2><p>Compare the insurer's estimate line by line with your roofer's. Missing items often include drip edge, starter shingles, ice-and-water barrier, permits and code-required upgrades. If something is missing, send documentation and ask for a supplement or re-inspection. If you still disagree, check your policy's appraisal clause or contact your state's department of insurance.</p>
<h2>Step 8: Get the work done and collect the rest</h2><p>With replacement-cost coverage, insurers often pay the depreciated amount first and release the rest (the "recoverable depreciation") after you send proof the work is complete. Keep the final invoice, permit and photos.</p>
<h2 id="checklist">Roof damage claim checklist: what to gather</h2><ul><li>Your policy declarations page (deductible, roof payment terms, wind/hail or hurricane deductible).</li><li>Date of the storm and any weather reports or hail maps for that day.</li><li>Dated photos and video of the roof from the ground, gutters, vents, siding, and any interior stains.</li><li>Receipts for tarping or emergency repairs.</li><li>A written inspection report and itemized estimate from a licensed roofer.</li><li>Roof age and any past repair or replacement paperwork.</li><li>A log of every call: date, who you spoke with, and what they said.</li></ul>
<h2 id="help">Roof insurance claim help: who does what</h2>
<table><thead><tr><th>Who</th><th>How they help</th><th>Cost</th></tr></thead><tbody>
<tr><td>Licensed roofer</td><td>Inspects, documents damage, writes an estimate, can meet the adjuster.</td><td>Inspection is often free</td></tr>
<tr><td>Your insurance agent</td><td>Explains your coverage and deductible before you file.</td><td>Free</td></tr>
<tr><td>Insurance company adjuster</td><td>Inspects and writes the insurer's estimate. Works for the insurer.</td><td>Free to you</td></tr>
<tr><td>Licensed public adjuster</td><td>Works for you to prepare and negotiate the claim. See <a href="/public-adjuster-roof-claim/">public adjusters</a>.</td><td>Often about 10% to 20% of the payout, capped in some states</td></tr>
<tr><td>Appraisal (policy clause)</td><td>Settles disputes over the amount with an appraiser on each side and an umpire.</td><td>You pay your appraiser and half the umpire</td></tr>
<tr><td>State department of insurance</td><td>Takes complaints about delays or unfair handling.</td><td>Free</td></tr>
<tr><td>Attorney</td><td>For bad-faith handling or large disputed claims.</td><td>Varies; often contingency</td></tr>
</tbody></table>
<h2>How long a roof claim takes</h2>
<table class="snap"><thead><tr><th>Stage</th><th>Typical timing</th></tr></thead><tbody>
<tr><td>Report the damage</td><td>As soon as you can; many policies set a deadline, often 1 to 2 years after the storm, and some states set their own</td></tr>
<tr><td>Insurer acknowledges the claim</td><td>Set by state law; in Texas, within 15 business days</td></tr>
<tr><td>Adjuster inspection</td><td>Days to a few weeks; longer after a big regional storm</td></tr>
<tr><td>Decision and first (ACV) payment</td><td>Often within 30 to 60 days of the inspection</td></tr>
<tr><td>Roof replaced and depreciation released</td><td>After you send the final invoice; check your policy's deadline to finish repairs</td></tr></tbody></table>
<p class="small">Timelines vary by state law and insurer. Your state's department of insurance publishes the rules that apply to you.</p>
<h3 id="texas-deadlines">Example: the deadlines insurers must meet in Texas</h3><ul><li><b>15 business days</b> to tell you it received your claim.</li><li><b>15 business days</b> after it gets everything it needs from you to say whether it will pay.</li><li>It can extend that decision by <b>45 days</b> if it tells you why it needs more time.</li><li>If it turns the claim down, it must explain why <b>in writing</b>.</li></ul><p>Use these as your yardstick: if the insurer misses a deadline, write down the date, ask in writing for a status update, and contact your state's department of insurance if it keeps slipping. Other states set different clocks, so check yours. <span class="src">Source: <a href="https://tdi.texas.gov/blog/insurance-claim-deadlines.html" rel="nofollow noopener">Texas Department of Insurance, Insurance claim deadlines (May 7, 2025)</a>.</span></p>
<h2>How the payout math works</h2><p>Example: the insurer's replacement estimate is $16,000, depreciation on a 12-year-old roof is $5,000 and your deductible is $2,000. With replacement-cost coverage, the first check is usually $16,000 minus $5,000 minus $2,000 = <b>$9,000</b>. Once the roof is done and you send the invoice, the insurer releases the $5,000 of <a href="/recoverable-depreciation/">recoverable depreciation</a>, for $14,000 in total. With actual-cash-value coverage, the $9,000 is usually all you get. Not sure a claim is worth it? Try the <a href="/roof-insurance-claim-checker/">roof insurance claim checker</a>.</p>
<h2>Commercial roof claims</h2><p>Business and apartment owners follow the same steps, but deductibles are often percentages, policies may have separate wind or hail terms, and documenting the roof's condition before the storm matters more. See <a href="/commercial-roof-insurance-claim/">commercial roof insurance claims</a>.</p>
<h2>Mistakes to avoid</h2><ul><li>Waiting months to report damage.</li><li>Signing over your claim rights without reading what you signed.</li><li>Accepting an offer to waive your deductible, which is fraud.</li><li>Paying a large deposit before the claim is approved.</li></ul>
<p>Related: <a href="/insurance-roof-replacement/">does insurance cover roof replacement?</a> and <a href="/storm-damage/">what to do after storm damage</a>.</p>""",
 "Roof insurance claim", P["home4"], claim_faq)

ir_faq = [
 ("What does Class 4 mean on shingles?", "Class 4 is the highest rating in the UL 2218 impact test, in which steel balls are dropped on the shingle. A Class 4 shingle showed no cracking when hit by the largest ball, about 2 inches across."),
 ("Do impact-resistant shingles lower insurance premiums?", "Often, in hail-prone states. Each insurer sets its own discount, so ask your agent for the figure in writing before you choose a shingle, and keep the product label and invoice."),
 ("How much more do Class 4 shingles cost?", "Architectural shingles cost about $2 to $4 per square foot for materials, and Class 3 and 4 versions usually fall at the higher end, according to This Old House (2026). Ask for one bid with both options to see the real difference on your roof."),
 ("What is the best impact-resistant shingle?", "Check the exact product in the free IBHS shingle ratings. In the November 2025 round of 24 products, most were rated Good and none Excellent."),
 ("Are impact-resistant shingles hail-proof?", "No. They resist damage much better than standard shingles, but very large hail can still damage them."),
]
impact = article("/impact-resistant-shingles/", "Are Impact-Resistant (Class 4) Shingles Worth It? | Bedrock Roof", "Are impact-resistant (Class 4) shingles worth it?",
 "What Class 4 impact-resistant shingles are, how much more they cost, whether they lower insurance premiums, and who they make sense for.",
 "If you live where hail is common, Class 4 shingles are worth a close look. Here's what they are and how to decide.",
 """<div class="callout quick"><b>Quick answer:</b> Impact-resistant shingles carry a Class 4 rating under the UL 2218 test, the highest impact rating for roofing. They cost more than standard architectural shingles, but some insurers discount the premium, and one 2026 guide found discounts as high as 33%. They are usually worth it if you live in hail country (Texas, Oklahoma, Kansas, Nebraska, Colorado, the Dakotas), you need a new roof anyway, and your insurer confirms a discount in writing. <span class="src">Source: <a href="https://www.thisoldhouse.com/roofing/impact-resistant-roof" rel="nofollow noopener">This Old House, impact-resistant roofs (2026)</a>.</span></div>
<h2>Impact-resistant shingle ratings: Class 1 to Class 4</h2><p>The UL 2218 test drops a steel ball on the same spot twice. The bigger the ball the shingle survives, the higher the class.</p>
<table><thead><tr><th>Rating</th><th>Steel ball</th><th>Drop height</th></tr></thead><tbody><tr><td>Class 1</td><td>1.25 inches</td><td>12 feet</td></tr><tr><td>Class 2</td><td>1.5 inches</td><td>15 feet</td></tr><tr><td>Class 3</td><td>1.75 inches</td><td>17 feet</td></tr><tr><td><b>Class 4</b></td><td>2 inches</td><td>20 feet</td></tr></tbody></table><p><span class="src">Source: <a href="https://www.thisoldhouse.com/roofing/impact-resistant-roof" rel="nofollow noopener">This Old House, impact-resistant roofs (2026)</a>.</span></p>
<p>Many Class 4 asphalt shingles use a rubberized (SBS-modified) asphalt that's more flexible than standard shingles. Metal roofing can also earn a Class 4 rating, although it may still dent.</p>
<h2>Class 4 is a pass, not a ranking</h2><p>Two shingles can both be Class 4 and still behave differently in real hail. The Insurance Institute for Business &amp; Home Safety (IBHS) buys impact-resistant shingles at retail and hits them with lab-made hailstones instead of steel balls, then scores dents, tears and granule loss. Its November 2025 round covered 24 products, about 95% of the impact-resistant asphalt shingles sold. Most scored "Good" and none scored "Excellent". Before you sign, look up the exact product name in the free <a href="https://ibhs.org/ibhs-research-center/shingle-performance/" rel="nofollow noopener">IBHS shingle ratings</a>. <span class="src">Source: <a href="https://ibhs.org/ibhs-news-releases/ibhs-releases-its-most-expansive-impact-resistant-shingle-ratings-to-date/" rel="nofollow noopener">IBHS, impact-resistant shingle ratings (Nov. 2025)</a>.</span></p>
<h2>What Class 4 shingles cost</h2><p>Architectural shingles run about $2 to $4 per square foot for materials alone, and Class 3 and Class 4 versions usually sit at the higher end of that range. <span class="src">Source: <a href="https://www.thisoldhouse.com/roofing/impact-resistant-roof" rel="nofollow noopener">This Old House, impact-resistant roofs (2026)</a>.</span> Tear-off, underlayment, flashing and labor are much the same either way, so ask for one bid with two shingle options. The difference between the two totals is your real upgrade price.</p>
<h2>Will the discount pay it back?</h2><p>Divide the extra cost by the yearly saving your insurer quotes. As a made-up example, a $2,000 upgrade that saves $250 a year takes 8 years to break even. If you plan to move in 3 years, that math is weak. If you'd stay 15 years, it's strong, before counting any claim you avoid. Two things can change the answer:</p><ul><li><b>Which part of the premium is discounted.</b> Some discounts apply only to the wind and hail portion, not the whole bill.</li><li><b>Cosmetic damage wording.</b> Ask whether taking the discount adds an exclusion for dents and marks that don't leak.</li></ul>
<h2>What two hail states actually require</h2><ul><li><b>Texas:</b> each insurer sets its own discount by class, and Class 4 earns the most. For coastal policies through the Texas Windstorm Insurance Association, the shingle needs a lab label showing its UL 2218 class, maker, brand and year, and the installer fills out state form PC068. Other insurers may use their own form. <span class="src">Source: <a href="https://tdi.texas.gov/company/roofing-discounts.html" rel="nofollow noopener">Texas Department of Insurance, roofing discounts</a>.</span></li><li><b>Oklahoma:</b> the law ties required discounts to homes retrofitted and certified to the FORTIFIED high wind and hail standard, when the savings are actuarially justified. A Class 4 shingle alone isn't named, so ask your insurer about its own hail discount. <span class="src">Source: <a href="https://law.justia.com/codes/oklahoma/title-36/section-36-962/" rel="nofollow noopener">Oklahoma Statutes 36-962</a>.</span> See <a href="/fortified-roof/">what a FORTIFIED roof involves</a>.</li></ul>
<h2>Pros</h2><ul><li>Fewer hail claims and less chance of a full replacement after a moderate hailstorm.</li><li>Possible insurance discounts in hail-prone states.</li><li>Many carry stronger wind ratings too.</li></ul>
<h2>Cons</h2><ul><li>Higher up-front cost than standard shingles.</li><li>Not hail-proof. Very large hail can still damage them.</li><li>Discounts vary by insurer and aren't guaranteed.</li></ul>
<h2>How to decide</h2><ol><li>Check how often hail hits your area. Our <a href="/roofers/">city pages</a> flag hail where it's a main roof risk.</li><li>Ask your insurance agent what discount, if any, applies to a Class 4 roof and what proof they need.</li><li>Get quotes for both standard and Class 4 shingles so you can compare the real price difference.</li><li>Keep the product label or invoice showing the UL 2218 Class 4 rating.</li></ol>
<p>Related: <a href="/hail-damage-roof/">how to tell if hail damaged your roof</a> and <a href="/roofing-materials/">roofing materials compared</a>.</p>""",
 "Impact-resistant shingles", P["shingles"], ir_faq)

editorial = f"""<section class="phero"><div class="wrap narrow"><p class="kick">Trust</p><h1>Editorial policy</h1><p class="sub">How we write and check the guides and city pages on Bedrock Roof.</p></div></section>
<div class="wrap narrow prose">
<h2>Who writes our content</h2><p>Bedrock Roof's guides and city pages are written and edited by the Bedrock Roof team. We are a referral service, not a roofing contractor, so our guides explain how roofing, hiring and insurance usually work. They are not a substitute for an in-person inspection or for professional insurance or legal advice.</p>
<h2>How we research</h2><ul><li><b>Costs</b> come from published sources, which we name and link, such as Angi data reported by NerdWallet. We don't invent prices or averages.</li><li><b>Licensing rules</b> come from state licensing agencies. Rules change, so every page tells you to check the license with your state or city before hiring.</li><li><b>City facts</b>: population comes from GeoNames, climate type from the K&ouml;ppen-Geiger classification, and county from U.S. Census boundaries. Local notes on storms and conditions are written by hand from public records and news coverage of major events.</li><li><b>Insurance</b>: we explain common policy terms. Your policy and insurer decide what's covered.</li></ul>
<h2>What we won't publish</h2><ul><li>Made-up reviews, testimonials, project photos or job counts.</li><li>Claims that any roofer is licensed, insured or "certified" unless the homeowner can verify it.</li><li>Promises about insurance approval.</li></ul>
<h2>How we make money</h2><p>Homeowners never pay us. Roofing contractors may pay us for introductions to homeowners who asked to be contacted. That doesn't change what our guides say. We recommend getting more than one quote and checking every contractor, including any we introduce you to.</p>
<h2>Corrections</h2><p>If something on this site is wrong or out of date, email <a href="mailto:{EMAIL}">{EMAIL}</a>. We review every report and update the page and its date when we make a change.</p>
<p class="small">Last reviewed <time datetime="@@MOD@@">@@MOD@@</time>.</p></div>{cta()}"""

# ------------------------------------------------------------------ commercial roofing
def _com_state_table():
    """10,000 sq ft single-ply tear-off (Roof Observations national averages) scaled by each state's price level."""
    rows = []
    for st in sorted(STATES, key=lambda k: STATES[k][0]):
        nm = STATES[st][0]; f = STATE_NOTES[st]["rpp"] / 100
        lo = int(round(94000 * f / 1000) * 1000); hi = int(round(154000 * f / 1000) * 1000)
        rows.append(f'<tr><td><a href="/roofers/{slug(nm)}/#commercial">Commercial roofing in {nm}</a></td><td>${lo:,} to ${hi:,}</td></tr>')
    return ('<h2 id="by-state">Commercial roofing near you: cost by state</h2><p>Rough cost to tear off and replace a 10,000-square-foot single-ply roof in each state: the national averages above scaled by the state\'s overall price level '
            '(U.S. Bureau of Economic Analysis Regional Price Parities), rounded to $1,000. Click a state for local commercial roofing notes, licensing rules and roofers by city.</p>'
            '<table class="snap"><thead><tr><th>State</th><th>10,000 sq ft replacement</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table>")

com_faq = [
 ("How much does commercial roofing cost per square foot?", "National 2026 averages for a commercial single-ply roof (TPO, EPDM or PVC) run about $9.40 to $15.40 per square foot for a full tear-off with new insulation, or about $4.15 to $6.45 per square foot to recover over a sound existing roof, according to Roof Observations. Modified bitumen runs higher, and prices vary by state, building size and access. See <a href=\"/commercial-roof-replacement-cost/\">commercial roof replacement cost</a>."),
 ("How much does it cost to replace a 10,000 sq ft commercial roof?", "At national single-ply averages, about $94,000 to $154,000 for a tear-off and replacement, or about $41,500 to $64,500 for a recover over a sound existing roof. Your state's price level, the roof system, deck repairs and rooftop equipment move the number. The state table on this page shows a rough figure for every state."),
 ("How do I find a commercial roofing company near me?", "Ask for a free inspection from two or three commercial roofers who work on your roof type, check each one's state license and insurance, and compare written scopes. Bedrock Roof can connect you with an independent commercial roofer serving your ZIP code: choose Commercial on the quote form. See <a href=\"/commercial-roofing-contractor/\">how to choose a commercial roofing contractor</a>."),
 ("How long does a commercial roof replacement take?", "A small building can often be done in a few days to a week; large or complex roofs can take several weeks. Weather, tear-off layers, deck repairs, crane access and working around tenants or business hours all affect the schedule. Ask each contractor for a written schedule and a plan to keep the building watertight overnight."),
 ("Does Bedrock Roof help with commercial roofs?", "Yes. Owners and managers of commercial buildings, apartment and condo buildings, HOAs, churches, warehouses and retail properties can request a free inspection and quote from an independent commercial roofing contractor."),
 ("What types of commercial roofs are there?", "Most commercial buildings have low-slope or flat roofs covered with a single-ply membrane (TPO, EPDM or PVC), modified bitumen or built-up roofing. Metal roofs are common on warehouses and newer buildings. Roof coatings can extend the life of many of these systems."),
 ("How often should a commercial roof be inspected?", "Many roofing manufacturers and industry groups recommend an inspection at least twice a year, typically in spring and fall, and after any major storm. Regular inspections are often a condition of keeping a manufacturer's warranty in force."),
 ("Can a commercial roof be restored instead of replaced?", "Often, if the existing roof is still mostly dry and sound. A roofer can check for trapped moisture, for example with core samples or an infrared or moisture survey, and tell you whether a coating or restoration system is an option."),
 ("Do commercial roofers need a different license?", "It depends on the state. Some states license commercial roofing separately from residential work, or require a general contractor license for commercial jobs. Our state pages explain each state's rules."),
]
commercial = article("/commercial-roofing/", "Commercial Roofing: Costs, Roof Types, Repairs &amp; Free Quotes", "Commercial roofing: costs, roof types and free quotes",
 "Commercial roofing in 2026: about $9.40 to $15.40 per sq ft to replace a TPO, EPDM or PVC roof, $4.15 to $6.45 to recover. Costs by state, roof types, and free quotes.",
 "For property managers, HOAs, landlords and business owners. Tell us about the building and we'll connect you with an independent commercial roofer.",
 """<div class="callout quick"><b>Quick answer:</b> Bedrock Roof connects owners and managers of commercial buildings, apartment and condo buildings, HOAs and churches with independent commercial roofing contractors for a free inspection and quote. Most commercial roofs are low-slope systems (TPO, EPDM, PVC, modified bitumen or built-up roofing) or metal, and many can be repaired or restored with a coating instead of fully replaced. A full single-ply replacement runs about <b>$9.40 to $15.40 per square foot</b> nationally in 2026, or about <b>$4.15 to $6.45</b> to recover a sound roof. <span class="src">Source: <a href="https://roofobservations.com/single-ply-roof-cost-guide/" rel="nofollow noopener">Roof Observations</a>.</span></div>
<h2 id="cost">How much does commercial roofing cost?</h2><p>Commercial roofs are priced per square foot of roof area. These are 2026 national averages for the most common systems; your state's labor costs, the building's height and access, deck repairs and rooftop equipment move the final number.</p>
<table class="snap"><thead><tr><th>Roof system</th><th>Recover (over existing roof)</th><th>Full replacement (tear-off + insulation)</th></tr></thead><tbody>
<tr><td>TPO (60-mil)</td><td>$4.55 to $5.35 per sq ft</td><td>$9.80 to $14.30 per sq ft</td></tr>
<tr><td>EPDM (60-mil)</td><td>$4.85 to $5.60 per sq ft</td><td>$10.10 to $14.55 per sq ft</td></tr>
<tr><td>PVC (60-mil)</td><td>$5.85 to $6.10 per sq ft</td><td>$13.20 to $15.00 per sq ft</td></tr>
<tr><td>Modified bitumen (2 to 3 ply)</td><td>$9.00 to $12.60 per sq ft</td><td>$15.60 to $20.20 per sq ft</td></tr>
<tr><td>Metal, exposed-fastener steel</td><td colspan="2">From about $8.25 per sq ft installed</td></tr>
</tbody></table>
<p><span class="src">Source: <a href="https://roofobservations.com/single-ply-roof-cost-guide/" rel="nofollow noopener">Roof Observations</a> (single-ply), <a href="https://roofobservations.com/modified-bitumen-roof-cost/" rel="nofollow noopener">Roof Observations</a> (modified bitumen), <a href="https://roofobservations.com/metal-roof-cost-guide" rel="nofollow noopener">Roof Observations</a> (metal), national averages updated January 2026.</span> More detail: <a href="/commercial-roof-replacement-cost/">commercial roof replacement cost by size and state</a>, <a href="/commercial-single-ply-roof-cost/">TPO, EPDM and PVC roof cost</a> and <a href="/commercial-metal-roof/">commercial metal roofs</a>.</p>
<h3>Cost by building size</h3><table class="snap"><thead><tr><th>Roof area</th><th>Recover</th><th>Tear-off and replace</th></tr></thead><tbody>
<tr><td>5,000 sq ft (small retail, restaurant)</td><td>$20,750 to $32,250</td><td>$47,000 to $77,000</td></tr>
<tr><td>10,000 sq ft (strip center bay, church, office)</td><td>$41,500 to $64,500</td><td>$94,000 to $154,000</td></tr>
<tr><td>25,000 sq ft (school wing, small warehouse)</td><td>$103,750 to $161,250</td><td>$235,000 to $385,000</td></tr>
</tbody></table><p>Single-ply national averages times roof area. A free inspection with core samples gives a real number for your building.</p>
<h2 id="services">Commercial roofing services</h2><table class="snap"><thead><tr><th>Service</th><th>When it usually makes sense</th></tr></thead><tbody>
<tr><td><a href="/commercial-roof-leak/">Leak repair</a></td><td>One or a few leaks at seams, flashing, drains or rooftop units on an otherwise sound roof</td></tr>
<tr><td><a href="/commercial-roof-inspection/">Inspection and maintenance</a></td><td>Twice a year and after major storms; often required to keep a manufacturer warranty</td></tr>
<tr><td><a href="/commercial-roof-coatings/">Restoration coating</a></td><td>Roof is mostly dry and sound but aging; silicone, acrylic or polyurethane seals it and reflects heat</td></tr>
<tr><td><a href="/commercial-roof-recover/">Recover</a></td><td>Insulation is mostly dry and code allows another layer; cheaper and faster than a tear-off</td></tr>
<tr><td><a href="/commercial-roof-repair-or-replace/">Full replacement</a></td><td>Widespread wet insulation, repeated leaks, deck damage or the roof is past its expected life</td></tr>
<tr><td><a href="/commercial-roof-insurance-claim/">Storm damage and insurance claims</a></td><td>Hail, wind or a fallen tree; document damage and get a written roofer's report before the adjuster visits</td></tr>
</tbody></table>
<h2 id="solar">Roof + solar on commercial buildings</h2>
<p>Planning solar on a flat roof? Fix the roof first. Arrays are expected to last 25 years or more, and removing and resetting one for a later re-roof is often cost-prohibitive. Ballasted racks can add up to 5 pounds per square foot, so the structure needs checking too. In Pennsylvania a business can net meter up to 3 MW per location, in New Jersey net metered non-residential projects up to 5 MW qualify for the ADI incentive, and in Delaware the limit is 2 MW per Delmarva meter. Details and sources: <a href="/commercial-roof-replacement-cost/#solar">roof + solar on commercial buildings</a>.</p>
<p class="chips"><a class="chip" href="#quote" data-pre="comsolar">Commercial roof + solar project &rarr;</a></p>
<p>Solar funding and deadlines by building: <a href="/school-roofing/#solar">schools</a>, <a href="/church-roofing/#solar">churches</a>, <a href="/government-building-roofing/#solar">public buildings</a>, <a href="/apartment-roofing/#solar">apartments</a>, <a href="/warehouse-roofing/#solar">warehouses</a>, <a href="/industrial-roofing/#solar">plants</a> and <a href="/self-storage-roofing/#solar">self-storage</a>.</p>
<h2>Who we help</h2><ul><li><b>Property managers</b> handling one building or a portfolio.</li><li><b>HOAs and condo associations</b> planning repairs or a reserve-funded replacement.</li><li><b>Apartment and multifamily owners</b>.</li><li><b>Business owners</b>: retail, restaurants, offices, medical buildings.</li><li><b>Warehouses and industrial buildings</b>, often with metal or large single-ply roofs.</li><li><b>Churches, schools and nonprofits</b>.</li></ul>
<h2>Common commercial roof types</h2>
<ul><li><b>TPO</b>: a white single-ply membrane, widely used on new low-slope roofs. It reflects sunlight and has heat-welded seams.</li><li><b>EPDM</b>: a black synthetic rubber membrane with a long track record, common in colder climates.</li><li><b>PVC</b>: a single-ply membrane with heat-welded seams that resists chemicals and grease, which is why it's used on restaurants.</li><li><b>Modified bitumen</b>: asphalt-based sheets applied in layers, common on smaller flat roofs.</li><li><b>Built-up roofing (BUR)</b>: the traditional "tar and gravel" roof made of alternating layers of bitumen and felt.</li><li><b>Metal</b>: standing-seam or through-fastened panels, common on warehouses and pre-engineered buildings.</li><li><b>Roof coatings</b>: silicone, acrylic or polyurethane coatings applied over a sound existing roof to seal it and reflect heat.</li></ul>
<p>See <a href="/flat-roof-types/">flat roof types compared</a> and <a href="/commercial-roof-coatings/">commercial roof coatings</a> for details.</p>
<h2>What a commercial inspection usually covers</h2><ol><li>The membrane or roof surface, seams and penetrations (HVAC curbs, pipes, vents).</li><li>Drainage: drains, scuppers, gutters and any areas where water ponds.</li><li>Flashing at walls, parapets and edges.</li><li>Signs of trapped moisture in the insulation, sometimes checked with core cuts or an infrared or moisture survey.</li><li>Rooftop equipment and foot-traffic damage.</li><li>The age and warranty status of the roof.</li></ol>
<h2>Before you hire a commercial roofer</h2><ul><li>Check the contractor's state license or registration for commercial work. Rules differ by state; see our <a href="/roofers/">state pages</a>.</li><li>Ask for certificates of general liability and workers' comp insurance, and to be named as an additional insured if your lease or lender requires it.</li><li>Ask whether the contractor is certified by the membrane manufacturer, which is often required for a manufacturer's system warranty.</li><li>Get a written scope that lists the roof system, insulation, flashing details, warranty terms and how tenants and operations will be protected during the work.</li><li>Ask for references from similar buildings.</li></ul>
<h2>Maintenance matters more on flat roofs</h2><p>Flat and low-slope roofs don't shed water as quickly as steep roofs, so small problems like a clogged drain or an open seam turn into leaks faster. A twice-yearly inspection and prompt repairs are usually the cheapest way to make a commercial roof last. See our <a href="/commercial-roof-maintenance/">commercial roof maintenance checklist</a>.</p>
""" + _com_state_table() + """
<h2>Commercial roofing by building type</h2><p class="links"><a href="/warehouse-roofing/">Warehouses</a><a href="/industrial-roofing/">Factories and industrial plants</a><a href="/retail-roofing/">Retail and shopping centers</a><a href="/restaurant-roofing/">Restaurants</a><a href="/office-building-roofing/">Office buildings</a><a href="/medical-building-roofing/">Medical and healthcare</a><a href="/apartment-roofing/">Apartments and multifamily</a><a href="/hoa-roof-replacement/">HOAs and condos</a><a href="/hotel-roofing/">Hotels and motels</a><a href="/school-roofing/">Schools</a><a href="/church-roofing/">Churches</a><a href="/grocery-store-roofing/">Grocery stores</a><a href="/auto-dealership-roofing/">Auto dealerships</a><a href="/data-center-roofing/">Data centers</a><a href="/government-building-roofing/">Government buildings</a><a href="/mixed-use-building-roofing/">Mixed-use buildings</a><a href="/self-storage-roofing/">Self-storage</a><a href="/barn-roofing/">Barns and farm buildings</a></p>
<h2>Commercial roofing guides</h2><ul><li><a href="/tpo-vs-pvc/">TPO vs. PVC</a>, <a href="/modified-bitumen-vs-tpo/">modified bitumen vs. TPO</a>, <a href="/spray-foam-vs-tpo/">spray foam vs. TPO</a> and <a href="/silicone-vs-acrylic-roof-coating/">silicone vs. acrylic coatings</a></li><li><a href="/tpo-vs-epdm/">TPO vs. EPDM vs. PVC membranes</a></li><li><a href="/commercial-roof-replacement-cost/">What drives commercial roof replacement cost</a></li><li><a href="/commercial-roof-leak/">Commercial roof leak: what to do first</a></li><li><a href="/commercial-roof-warranty/">Commercial roof warranties explained</a></li><li><a href="/hoa-roof-replacement/">HOA and condo roof replacement</a></li><li><a href="/flat-roof-types/">Flat roof types</a> and <a href="/commercial-roof-coatings/">roof coatings</a></li></ul>""",
 "Commercial roofing", P["metal"], com_faq)

flat_faq = [
 ("Which is better, TPO or EPDM?", "Neither is best everywhere. TPO is white and reflective with heat-welded seams, which suits hot climates and cooling-heavy buildings. EPDM is a durable rubber membrane with a long track record, popular in colder climates. Installation quality and the details at seams and edges matter as much as the membrane."),
 ("How long does a flat roof last?", "Single-ply and modified bitumen roofs commonly last about 15 to 30 years, depending on the product, thickness, installation, climate and maintenance."),
 ("Is ponding water on a flat roof a problem?", "Water that stands for more than about 48 hours after rain is generally a sign of a drainage or structural issue. It speeds up wear, can void some warranties and adds weight, so it's worth having a roofer look at it."),
]
flat_rows = [
 ("TPO", "White, reflective; heat-welded seams", "Hot climates; most new low-slope roofs", "15 to 30 years"),
 ("EPDM", "Black (or white) rubber; glued or taped seams", "Cold climates; long track record", "20 to 30+ years"),
 ("PVC", "Heat-welded; resists grease and chemicals", "Restaurants, chemical exposure", "20 to 30 years"),
 ("Modified bitumen", "Asphalt sheets in layers", "Small flat roofs, foot traffic", "15 to 25 years"),
 ("Built-up roof (BUR)", "Layers of bitumen and felt, often with gravel", "Older commercial buildings", "20 to 30 years"),
 ("Coating over existing roof", "Silicone, acrylic or polyurethane", "Extending a sound existing roof", "10 to 20 years, can be renewed"),
]
flat_table = "<table class=\"snap\"><thead><tr><th>System</th><th>What it is</th><th>Often used for</th><th>Typical lifespan</th></tr></thead><tbody>" + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in flat_rows) + "</tbody></table>"
flat = article("/flat-roof-types/", "Flat Roof Types Compared: TPO vs EPDM vs PVC vs Modified Bitumen | Bedrock Roof", "Flat roof types compared: TPO, EPDM, PVC and more",
 "Compare flat and low-slope roofing systems for homes and commercial buildings: TPO, EPDM, PVC, modified bitumen, built-up roofing and coatings.",
 "Flat and low-slope roofs need different materials than shingled roofs. Here's how the main systems compare.",
 f"""<div class="callout quick"><b>Quick answer:</b> The most common flat-roof systems are TPO (white, reflective, heat-welded seams), EPDM (durable rubber, popular in cold climates), PVC (heat-welded and grease-resistant, common on restaurants), modified bitumen and built-up roofing. Most last about 15 to 30 years. Installation quality, drainage and seam details matter as much as the material.</div>
<h2>Side-by-side comparison</h2>{flat_table}
<p class="small">Lifespans are typical ranges and depend on membrane thickness, installation, climate, drainage and maintenance.</p>
<h2>What matters besides the membrane</h2><ul><li><b>Drainage.</b> Tapered insulation, drains and scuppers keep water from ponding.</li><li><b>Insulation.</b> Replacing a roof is often the time to bring insulation up to the current energy code, which may be required.</li><li><b>Attachment.</b> Membranes can be mechanically fastened, fully adhered or ballasted. Wind zone and building type drive the choice.</li><li><b>Edges and flashing.</b> Most flat-roof leaks start at seams, edges, walls and penetrations, not in the middle of the membrane.</li><li><b>Warranty.</b> Manufacturer warranties vary from material-only to full system coverage and often require a certified installer and regular maintenance.</li></ul>
<h2>Homes with flat roofs</h2><p>Rowhouses, mid-century modern homes and additions often have flat or low-slope sections. The same materials apply, and shingles should never be used on a roof that's too flat for them.</p>
<p>Related: <a href="/commercial-roofing/">commercial roofing</a> and <a href="/commercial-roof-coatings/">roof coatings</a>.</p>""",
 "Flat roof types", P["metal"], flat_faq)

coat_faq = [
 ("Can you put a coating on a leaking roof?", "Coatings aren't a fix for an active leak or a wet roof. Leaks need to be repaired and wet insulation replaced first. A coating then goes over a sound, dry roof."),
 ("Silicone or acrylic coating?", "Silicone holds up well to ponding water and UV. Acrylic is usually less expensive and very reflective but is generally not recommended where water ponds. The existing roof type and local climate decide which is a better fit."),
 ("Does a roof coating qualify as a new roof?", "Usually not. It's a restoration that extends the life of the existing roof. Some coating systems come with their own manufacturer warranty, and the terms vary."),
]
coat = article("/commercial-roof-coatings/", "Commercial Roof Coatings: Restore or Replace? | Bedrock Roof", "Commercial roof coatings: restore or replace?",
 "When a silicone, acrylic or polyurethane roof coating makes sense, when it doesn't, and how to compare restoration with full roof replacement.",
 "A coating can add years to a commercial roof for less than a replacement, but only if the roof underneath is in good shape.",
 """<div class="callout quick"><b>Quick answer:</b> A roof coating (silicone, acrylic or polyurethane) can extend the life of a commercial roof that is still mostly dry and sound, usually for less than a full replacement and with less disruption. It's not a fix for a roof with widespread wet insulation, failing seams everywhere or structural problems. A roofer should check for trapped moisture before recommending one.</div>
<h2>When a coating can make sense</h2><ul><li>The roof is aging but still watertight, with only isolated problems that can be repaired first.</li><li>A moisture survey or core cuts show the insulation is mostly dry.</li><li>You want a reflective surface to cut cooling loads.</li><li>You want to delay a full tear-off for budget or tenant reasons.</li></ul>
<h2>When replacement is the better call</h2><ul><li>Large areas of wet insulation.</li><li>Widespread seam failure, blistering or shrinkage.</li><li>Deck damage or structural sagging.</li><li>The roof already has the maximum number of layers allowed by code.</li></ul>
<h2>Main coating types</h2><ul><li><b>Silicone</b>: handles ponding water and UV well. Recoating later usually requires silicone again.</li><li><b>Acrylic</b>: water-based, reflective and usually less expensive. Best where water drains well.</li><li><b>Polyurethane and SPF</b>: tough coatings, and spray polyurethane foam can add insulation and fix low spots.</li></ul>
<h2>Questions to ask</h2><ol><li>How did you check the roof for trapped moisture?</li><li>What repairs will be made before coating, including seams, flashing and drains?</li><li>What coating thickness will be applied, and how will you verify it?</li><li>What warranty comes with the system, and what maintenance does it require?</li></ol>
<p>Related: <a href="/flat-roof-types/">flat roof types compared</a> and <a href="/commercial-roof-maintenance/">commercial roof maintenance checklist</a>.</p>""",
 "Roof coatings", P["metal"], coat_faq)

maint_faq = [
 ("Who is responsible for the roof in a commercial lease?", "It depends on the lease. Many leases make the landlord responsible for the roof structure and replacement, and some assign routine maintenance to the tenant. Check the lease before scheduling work."),
 ("How should an HOA plan for roof replacement?", "Many associations use a reserve study to estimate when roofs will need replacing and how much to set aside. Regular inspections help keep that estimate accurate and catch problems early."),
]
maint = article("/commercial-roof-maintenance/", "Commercial Roof Maintenance Checklist for Property Managers and HOAs | Bedrock Roof", "Commercial roof maintenance checklist",
 "A practical roof maintenance checklist for property managers, HOAs and building owners: what to inspect, how often, and what to document.",
 "Most commercial roof leaks start small. A simple routine catches them early and helps protect your warranty.",
 """<div class="callout quick"><b>Quick answer:</b> Have a commercial roof inspected at least twice a year, typically in spring and fall, and after major storms. Keep drains and gutters clear, limit rooftop foot traffic, fix small seam and flashing problems quickly, and keep a log with photos. Many manufacturer warranties require documented maintenance.</div>
<h2>Twice-a-year checklist</h2><ul><li>Clear drains, scuppers, gutters and downspouts of debris.</li><li>Look for ponding water that stays more than about two days after rain.</li><li>Check seams, edges and flashing at walls, curbs and penetrations.</li><li>Look for blisters, cracks, punctures, shrinkage or loose fasteners.</li><li>Check sealant at pitch pans, pipes and rooftop equipment.</li><li>Inspect walkway pads around HVAC units and service areas.</li><li>Look for interior signs: ceiling stains, wet insulation, musty smells.</li></ul>
<h2>After a storm</h2><ul><li>Check for blown-off edge metal, debris, punctures from hail or branches, and damaged rooftop units.</li><li>Photograph damage with dates before any cleanup.</li><li>Report damage to your insurer promptly. See <a href="/roof-insurance-claim/">filing a roof insurance claim</a>.</li></ul>
<h2>Keep a roof file</h2><p>Keep the installation date, contractor, roof system and warranty, plus every inspection report, repair invoice and photo. It makes warranty claims, insurance claims and budgeting much easier.</p>
<h2>For HOAs and multifamily</h2><p>Coordinate access with residents, plan work around weather and occupancy, and keep your reserve study up to date with current roof conditions.</p>
<p>Related: <a href="/commercial-roofing/">commercial roofing</a>, <a href="/flat-roof-types/">flat roof types</a> and <a href="/commercial-roof-coatings/">roof coatings</a>.</p>""",
 "Commercial roof maintenance", P["metal"], maint_faq)

GUIDES = [("/roof-replacement-cost/", "How much does a roof replacement cost?", "National price ranges and how to compare quotes."),
 ("/choosing-a-roofer/", "How to choose a roofer you can trust", "License, insurance, warranties and red flags."),
 ("/storm-damage/", "Roof storm damage: what to do", "Signs, leaks, repair cost, insurance and storm chasers."),
 ("/hail-damage-roof/", "Roof hail damage: what it looks like", "How to check for hail damage, repair or replace, and claims."),
 ("/roof-leak/", "Roof leaking? What to do right now", "Limit the damage and find the cause."),
 ("/insurance-roof-replacement/", "Does homeowners insurance cover roof replacement?", "14 common situations: covered or not."),
 ("/signs-you-need-a-new-roof/", "11 signs you might need a new roof", "What roofers look for."),
 ("/how-long-does-a-roof-last/", "How long does a roof last?", "Lifespan by material."),
 ("/roof-repair-or-replace/", "Should you repair or replace your roof?", "How to decide."),
 ("/roof-insurance-claim/", "How to file a roof insurance claim, step by step", "Documenting damage, the adjuster visit, ACV vs RCV and disputes."),
 ("/roofing-scams/", "Roofing scams and red flags", "Storm chasers, deductible offers and how to check a roofer."),
 ("/roofing-materials/", "Roofing materials compared", "Asphalt, metal, tile and slate: lifespan, cost and best climates."),
 ("/impact-resistant-shingles/", "Are Class 4 impact-resistant shingles worth it?", "Hail ratings, insurance discounts and who should buy them."),
 ("/commercial-roofing/", "Commercial roofing: free inspections and quotes", "For property managers, HOAs and building owners."),
 ("/flat-roof-types/", "Flat roof types compared", "TPO, EPDM, PVC, modified bitumen and built-up roofs."),
 ("/commercial-roof-coatings/", "Commercial roof coatings: restore or replace?", "When silicone, acrylic or polyurethane coatings make sense."),
 ("/commercial-roof-maintenance/", "Commercial roof maintenance checklist", "What property managers and HOAs should inspect, and how often.")]
from guides2 import G2
import guides3
from guides3 import G3
from guides4 import G4
from guides5 import G5
G2 = G2 + G3 + G4 + G5
# In-depth guides (added 2026-12-02): residential material costs, commercial systems and
# management, storm/insurance, contracts and money. One module per topic group.
import importlib
for _m, _v in (("guides6a", "G6A"), ("guides6b", "G6B"), ("guides6c", "G6C"), ("guides6d", "G6D"), ("guides6e", "G6E"), ("guides7", "G7")):
    G2 = G2 + getattr(importlib.import_module(_m), _v)
# New page families (added 2026-12-02): commercial roofing by building type, X vs Y comparisons,
# roof problems/symptoms and roofing services.
import guides7a, guides7b, guides7c
COM_EXTRA.update(g[0] for g in guides7a.G7A)
CMP_EXTRA.update(g[0] for g in guides7b.G7B)
_COM_FLAT = {"/tpo-vs-pvc/", "/modified-bitumen-vs-tpo/", "/silicone-vs-acrylic-roof-coating/", "/spray-foam-vs-tpo/"}
G2 = G2 + guides7a.G7A + guides7b.G7B + guides7c.G7C
# Round 2 (2026-12-02): best roof by climate, more building types, comparisons, problems, services.
import guides8a, guides8b
CLIMATE = [g[0] for g in guides8a.G8A[:6]]
COM_EXTRA.update(g[0] for g in guides8a.G8A[6:])
CMP_EXTRA.update(guides8b.CMP)
G2 = G2 + guides8a.G8A + guides8b.G8B
# Round 3 (2026-12-02): shingle brands, certifications, home types, Florida insurance, paying and buying.
import guides9a, guides9b
CMP_EXTRA.update(["/gaf-vs-owens-corning/", "/gaf-vs-certainteed/", "/owens-corning-vs-certainteed/"])
CAT_OVERRIDE = {"/roofer-certifications/": "Prices, hiring and paying for a roof", "/roof-repair-assistance/": "Prices, hiring and paying for a roof",
 "/roof-inspection-before-buying/": "Prices, hiring and paying for a roof", "/four-point-inspection/": "Storms and insurance",
 "/florida-roof-age-insurance-law/": "Storms and insurance", "/townhouse-roofing/": "Roofing by home type",
 "/rental-property-roofing/": "Roofing by home type", "/historic-home-roofing/": "Roofing by home type",
 "/mobile-home-roofing/": "Roofing by home type", "/garage-roofing/": "Roofing by home type"}
G2 = G2 + guides9a.G9A + guides9b.G9B
# Home-sale roof guides (2026-12-06): pages agents and inspectors send buyers/sellers to.
import guides10
CAT_OVERRIDE.update({g[0]: "Prices, hiring and paying for a roof" for g in guides10.G10})
G2 = G2 + guides10.G10
# Insurer roof-claim guides, state roof-help/grant pages and the FORTIFIED explainer (2026-12-14).
import guides11
CAT_OVERRIDE.update({g[0]: "Storms and insurance" for g in guides11.G11I})
CAT_OVERRIDE.update({g[0]: "Prices, hiring and paying for a roof" for g in guides11.G11S + guides11.G11F})
G2 = G2 + guides11.G11I + guides11.G11S + guides11.G11F
# More insurer roof-claim guides and state hail-claim guides (2026-12-15).
import guides12
CAT_OVERRIDE.update({g[0]: "Storms and insurance" for g in guides12.G12I + guides12.G12H})
G2 = G2 + guides12.G12I + guides12.G12H
GUIDES.insert(1, (guides3.CALC_PATH, guides3.CALC_H1[0].upper() + guides3.CALC_H1[1:], guides3.CALC_BLURB))
calc = article(guides3.CALC_PATH, guides3.CALC_TITLE, guides3.CALC_H1, guides3.CALC_DESC,
 "Enter your home's size, roof pitch and material for a ballpark price range, then get a real quote from a local roofer.",
 guides3.CALC_BODY.replace("WIDGET", guides3.CALC_WIDGET), "Roof cost calculator", P["home2"], guides3.CALC_FAQ)
G2_PAGES = [(guides3.CALC_PATH, calc)]
import quizzes
_TJS = hashlib.md5(open(os.path.join(ROOT, "assets", "tools.js"), "rb").read()).hexdigest()[:8]
_TCSS = hashlib.md5(open(os.path.join(ROOT, "assets", "tools.css"), "rb").read()).hexdigest()[:8]
for _n, (_p, _t, _h, _d, _i, _blurb, _c, _ph, _b, _fq, _rel, _cfg) in enumerate(quizzes.TOOLS):
    _w = quizzes.widget(_cfg).replace("TOOLS_JS_V", _TJS).replace("TOOLS_CSS_V", _TCSS)
    _doc = article(_p, _t, _h, _d, _i, _b.replace("WIDGET", _w), _c, P[_ph], _fq)
    _a = _doc.find('<div class="ctabar">')  # the tool itself is the call to action on these pages
    if _a > 0: _doc = _doc[:_a] + _doc[_doc.index("</div>", _a) + 6:]
    G2_PAGES.append((_p, _doc))
    GUIDES.insert(2 + _n, (_p, _h[0].upper() + _h[1:], _blurb))
import tools2
_T2JS = hashlib.md5(open(os.path.join(ROOT, "assets", "tools2.js"), "rb").read()).hexdigest()[:8]
for _n, (_p, _t, _h, _d, _i, _blurb, _c, _ph, _b, _fq, _rel, _wf) in enumerate(tools2.TOOLS):
    _w = _wf().replace("TOOLS2_JS_V", _T2JS).replace("TOOLS_CSS_V", _TCSS)
    G2_PAGES.append((_p, article(_p, _t, _h, _d, _i, _b.replace("WIDGET", _w), _c, P[_ph], _fq)))
    GUIDES.insert(2 + len(quizzes.TOOLS) + _n, (_p, _h[0].upper() + _h[1:], _blurb))
# Solar funding sections on school, church, public, apartment, warehouse, plant and storage guides (growth experiment 2026-12-22).
import solarbig
G2 = solarbig.apply(G2)
for _p, _t, _h, _d, _i, _b, _c, _ph, _fq, _blurb, _rel in G2:
    G2_PAGES.append((_p, article(_p, _t, _h, _d, _i, _b, _c, P[_ph], _fq)))
    GUIDES.append((_p, _h[0].upper() + _h[1:], _blurb))
def guide_cat(u):
    if u in CAT_OVERRIDE: return CAT_OVERRIDE[u]
    if u in COM_EXTRA: return "Commercial roofing by building type"
    if u in CMP_EXTRA: return "Commercial and flat roofs" if u in _COM_FLAT else "Roofing comparisons"
    if u in CLIMATE: return "Best roof for your climate"
    if u in guides7c.PROBLEMS or u in guides8b.PROBLEMS: return "Roof problems and warning signs"
    if u in guides7c.SERVICES or u in guides8b.SERVICES: return "Roofing services: gutters, skylights and more"
    if u.startswith("/commercial") or u in ("/flat-roof-types/", "/tpo-vs-epdm/", "/hoa-roof-replacement/"): return "Commercial and flat roofs"
    if any(k in u for k in ("insurance", "claim", "storm", "hail", "wind", "hurricane", "tree-fell", "depreciation", "matching", "adjuster", "tarp")): return "Storms and insurance"
    if any(k in u for k in ("cost", "estimate", "financ", "tax", "value", "deposit", "contract", "choosing", "questions", "scams", "permit", "selling", "free-roof")): return "Prices, hiring and paying for a roof"
    if any(k in u for k in ("leak", "repair", "sagging", "flashing", "ice-dams", "algae", "ventilation", "restoration", "inspection", "signs", "overlay")): return "Leaks, repairs and upkeep"
    return "Roofing materials and how roofs work"
_CATS = ["Prices, hiring and paying for a roof", "Storms and insurance", "Roofing materials and how roofs work", "Best roof for your climate", "Roofing comparisons", "Leaks, repairs and upkeep", "Roof problems and warning signs", "Roofing services: gutters, skylights and more", "Roofing by home type", "Commercial and flat roofs", "Commercial roofing by building type"]
guides_idx = f"""<section class="phero"><div class="wrap narrow"><p class="kick">Guides</p><h1>Roofing guides for homeowners and building owners</h1><p class="sub">Plain-English answers to the questions people ask before hiring a roofer, from costs and insurance claims to commercial roof systems.</p>{zipgo()}</div></section>
<div class="wrap narrow prose"><p class="links">""" + "".join(f'<a href="#{slug(c)}">{c}</a>' for c in _CATS) + "</p></div>" + "".join(
    f'<div class="wrap narrow states"><h2 id="{slug(c)}">{c}</h2>' + "".join(f'<div class="srow"><h3><a href="{u}">{t}</a></h3><p>{d}</p></div>' for u, t, d in GUIDES if guide_cat(u) == c) + "</div>"
    for c in _CATS) + cta()

faq_all = HOME_FAQ + [
 ("What happens after I submit the form?", "We pass your request to an independent roofer serving your ZIP code, who will call or text you to set up a free inspection."),
 ("Is the inspection really free?", "Roofers in our referrals offer free inspections and quotes for homeowners who request them. If a roofer ever asks to charge you for an inspection, you're free to say no."),
 ("Do you check roofers' licenses and insurance?", "Roofers are independent businesses and we don't guarantee their work. Always verify the license with your state or local licensing board and ask for current insurance certificates before you sign. Our <a href='/choosing-a-roofer/'>checklist</a> shows you how."),
 ("Will you sell my information?", "We share your request only with the roofer we match you with so they can contact you about your roof. We don't sell your information to marketing lists. See our <a href='/privacy/'>privacy policy</a>."),
 ("How do I stop calls or texts?", "Reply STOP to any text, tell the caller you're no longer interested, or email " + EMAIL + "."),
]
faq = f"""<section class="phero"><div class="wrap narrow"><p class="kick">FAQ</p><h1>Questions homeowners ask</h1><p class="sub">Straight answers about how Bedrock Roof works.</p></div></section>
<div class="wrap narrow inform">{form("Get a free quote from a local roofer", "a")}</div>
{faq_block(faq_all, "All questions")}{cta()}"""

about = f"""<section class="phero"><div class="wrap narrow"><p class="kick">About us</p><h1>About Bedrock Roof</h1><p class="sub">We help homeowners take the first step on a roof project: getting a qualified local roofer to come take a look.</p></div></section>
<div class="wrap narrow prose"><figure>{pic(P['kitchen'], 'Homeowners at home in the kitchen', 1200, 0.5, sizes='(min-width:760px) 720px, 100vw')}</figure>
<p>Bedrock Roof is a free referral service for homeowners across the United States. You tell us what's going on with your roof, and we connect you with an independent roofing contractor serving your area for a free inspection and quote.</p>
<h2>What we believe</h2><p>Hiring a roofer shouldn't mean dozens of sales calls or pressure to sign on the spot. We keep the process simple, we're clear about how we're paid, and we publish plain-English guides so you can make your own decision.</p>
<h2>How we're paid</h2><p>Roofing contractors may pay us for introductions to homeowners who asked to be contacted. Homeowners never pay us.</p>
<h2>What we don't do</h2><p>We're not a roofing contractor. We don't perform, guarantee or warranty roofing work, and we don't decide insurance claims. Every roofer is an independent business, so please verify the license and insurance of any contractor before hiring.</p>
<h2>How we write our guides</h2><p>Our guides are written in plain English, cite their sources, and never include made-up reviews or jobs. Read our <a href="/editorial-policy/">editorial policy</a>.</p>
<h2>Contact</h2><p>Email us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Are you a roofer?</h2><p>If you're a licensed, insured roofing contractor and want homeowner requests in your area, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>{cta()}"""

# Short answers under the /get-quotes/ form. Same facts as HOME_FAQ, faq_all and the privacy policy; keep them in step.
QUOTE_FAQ = [
 ("Who will contact me?", "An independent roofer who serves your ZIP code, by call, text or email. Bedrock Roof may also contact you about your request. If we can't find a roofer in your area, we'll tell you."),
 ("How many companies get my number?", "We aim to send it to one local roofer, not a long list. If you also ask about solar, one solar installer can get it too. We don't sell your information to marketing lists."),
 ("Does it cost anything?", "No. The inspection and quote are free, and you never pay Bedrock Roof. Roofers may pay us for introductions."),
 ("Can I say no?", "Yes. You don't have to hire anyone. To stop hearing from us or the roofer, reply STOP to a text or tell the caller you're not interested."),
]
# The page's own <style> keeps the "Next" button on a phone's first screen without changing site.css (its hash is on every page). es.py uses it too.
QUOTE_CSS = """<style>.qfaq{padding:24px 4px 0}.qfaq h2{font-size:20px;margin:0 0 4px}.qfaq h3{font-size:16px;margin:14px 0 2px}.qfaq p{margin:0;color:var(--mut);font-size:15px}
@media(max-width:760px){.phero.short{padding:14px 0}.phero.short h1{margin:0}.phero.short .sub{display:none}.qwrap{padding-top:14px}}</style>"""
quotes = f"""{QUOTE_CSS}
<section class="phero short"><div class="wrap narrow"><h1>Get a free roof quote</h1><p class="sub">Tell us what you need and a local roofer will reach out.</p></div></section>
<div class="wrap qwrap"><div>{form('Tell us about your roof', 'g').replace('Takes about 30 seconds.', 'Takes about a minute.')}
<section class="qfaq"><h2>Before you send it</h2>{"".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in QUOTE_FAQ)}</section></div>
<aside class="side"><h3>What happens next</h3><ol><li>We match your request with an independent roofer serving your ZIP code.</li><li>The roofer calls, texts or emails you to book a free inspection.</li><li>You get a written quote and decide on your own time.</li></ol>
<p class="small">Bedrock Roof is a referral service, not a roofing contractor. <a href="/how-it-works/">How it works</a>.</p>{pic(P['crew1'], 'Roofers installing shingles', 720, 0.66)}</aside></div>"""

_PRIV_GA = """ We also use Google Analytics, which sets cookies, to measure visits and which pages and buttons are used. You can opt out with Google's <a href="https://tools.google.com/dlpage/gaoptout">browser add-on</a>.""" if GA_ID else ""
_PRIV_CL = """ We use Microsoft Clarity to record how visitors use the site, including mouse movements, clicks, scrolling and the pages viewed, and to build heatmaps. Clarity masks what you type into forms, so recordings don't capture your name, phone number, email or ZIP code. Clarity sets cookies; see <a href="https://privacy.microsoft.com/privacystatement">Microsoft's privacy statement</a>.""" if CLARITY_ID else ""
privacy = f"""<section class="phero short"><div class="wrap narrow"><h1>Privacy policy</h1><p class="sub">Last updated December 24, 2026</p></div></section>
<div class="wrap narrow prose">
<p>This policy explains what information Bedrock Roof ("we") collects on bedrockroof.com and how we use it.</p>
<h2>Information you give us</h2><p>When you request a quote we collect your name, mobile phone number or email address (or both), ZIP code, the type of help you need and any note you add. With your request we also record how you first found the site (for example a search engine or a link), the first page you visited, how many times you have visited and the pages you viewed on this visit, so we know which pages help people. This is kept on your device and sent only when you submit a request.</p>
<h2>Information collected automatically</h2><p>We use our own analytics to understand how the site is used: pages viewed, how you arrived (for example a search engine or a link), device and browser type, approximate city and region based on your IP address, scroll depth and clicks, and whether a form was started or sent. We don't store your IP address with these records. We honor Do Not Track and Global Privacy Control signals by turning this analytics off. The site uses a third-party service (ipwho.is) to estimate your city from your IP address. When you send the quote form, a copy of your request is emailed to us through FormSubmit (formsubmit.co), an email delivery service, so we don't miss it.{_PRIV_GA}{_PRIV_CL} You can turn off all of our analytics and recordings on this device at any time: <a href="/privacy/?notrack" data-optout>opt out of tracking</a>.</p>
<h2>How we use and share it</h2><ul><li>To pass your request to an independent roofing contractor serving your area so they can contact you about your roof. Contractors may pay us for these introductions.</li><li>To contact you about your request by email, or by call or text if you give a phone number, with your consent.</li><li>To run, secure and improve the site.</li><li>When required by law.</li></ul>
<p>We don't sell your information to data brokers or marketing lists. Once a contractor receives your request, their use of it is governed by their own privacy practices.</p>
<h2>Calls and texts</h2><p>You can opt out of texts by replying STOP, and you can ask us or the contractor to stop calling at any time.</p>
<h2>Your choices</h2><p>To ask what we hold about you, or to have it corrected or deleted, email <a href="mailto:{EMAIL}">{EMAIL}</a>. Depending on your state, you may have additional rights.</p>
<h2>Data storage and security</h2><p>Requests are stored with a cloud database provider and kept only as long as needed for the purposes above. No system is perfectly secure, but we take reasonable steps to protect your information.</p>
<h2>Children</h2><p>This site is for adults and isn't directed to children under 13.</p>
<h2>Changes</h2><p>We may update this policy and will change the date above when we do.</p></div>"""

terms = f"""<section class="phero short"><div class="wrap narrow"><h1>Terms of use</h1><p class="sub">Last updated November 15, 2026</p></div></section>
<div class="wrap narrow prose">
<p>By using bedrockroof.com you agree to these terms.</p>
<h2>What we provide</h2><p>Bedrock Roof is a free referral service that connects homeowners with independent roofing contractors. We are not a roofing contractor, we don't perform roofing work, and we are not a party to any agreement between you and a contractor.</p>
<h2>No endorsement or guarantee</h2><p>Contractors are independent businesses. We don't guarantee, warranty or endorse their work, pricing, licensing, insurance or conduct. You are responsible for checking a contractor's license, insurance and references before hiring.</p>
<h2>Information on this site</h2><p>Our guides are general information, not professional, legal or insurance advice. Prices are national estimates from the sources cited and can differ in your area.</p>
<h2>Insurance claims</h2><p>We don't handle or decide insurance claims and can't promise any claim will be covered.</p>
<h2>Limitation of liability</h2><p>To the fullest extent allowed by law, Bedrock Roof isn't liable for any loss arising from your use of the site or from work performed by any contractor.</p>
<h2>Contact</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>"""

notfound = """<section class="phero"><div class="wrap narrow"><h1>Page not found</h1><p class="sub">That page doesn't exist. <a href="/">Go to the home page</a> or <a href="/get-quotes/">get a free quote</a>.</p></div></section>"""

SVC = {"@type": "Service", "name": "Free roofing contractor referrals", "serviceType": "Roofing contractor referral",
       "provider": {"@id": SITE + "/#org"}, "areaServed": {"@type": "Country", "name": "United States"},
       "audience": [{"@type": "Audience", "audienceType": "Homeowners"}, {"@type": "BusinessAudience", "audienceType": "Commercial property owners, property managers and HOAs"}],
       "category": ["Residential roofing", "Commercial roofing"],
       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "description": "Free for homeowners"}}

PAGES = [
 ("/", page("/", "Free Roof Quotes from Local Roofers | Bedrock Roof",
   "Need a new roof, a repair or storm damage checked? Get a free, no-obligation inspection and quote from an independent local roofer anywhere in the U.S.", home, [SVC, faq_schema(HOME_FAQ)]), "1.0"),
 ("/get-quotes/", page("/get-quotes/", "Get a Free Roof Quote | Bedrock Roof", "Request a free roof inspection and written quote from an independent local roofer. Free for homeowners, no obligation.", quotes, [SVC], [("Get a free quote", "/get-quotes/")]), "0.9"),
 ("/how-it-works/", page("/how-it-works/", "How Bedrock Roof Works | Free Roofer Referrals", "How Bedrock Roof connects homeowners with independent local roofers for free inspections and quotes, and how we're paid.", how, None, [("How it works", "/how-it-works/")]), "0.8"),
 ("/roof-replacement-cost/", cost, "0.8"),
 ("/choosing-a-roofer/", choose, "0.8"),
 ("/storm-damage/", storm, "0.8"),
 ("/roof-repair-or-replace/", rr, "0.7"),
 ("/roof-leak/", leak, "0.8"), ("/hail-damage-roof/", hail, "0.8"), ("/insurance-roof-replacement/", ins, "0.8"),
 ("/signs-you-need-a-new-roof/", signs, "0.7"), ("/how-long-does-a-roof-last/", life, "0.7"),
 ("/commercial-roofing/", commercial, "0.9"), ("/flat-roof-types/", flat, "0.7"), ("/commercial-roof-coatings/", coat, "0.7"), ("/commercial-roof-maintenance/", maint, "0.7"),
 ("/roof-insurance-claim/", claim, "0.8"), ("/roofing-scams/", scams, "0.8"), ("/roofing-materials/", materials, "0.8"), ("/impact-resistant-shingles/", impact, "0.7"),
 *[(u, d, "0.7") for u, d in G2_PAGES],
 ("/editorial-policy/", page("/editorial-policy/", "Editorial Policy | Bedrock Roof", "How Bedrock Roof researches, writes, checks and corrects its roofing guides and city pages.", editorial, None, [("Editorial policy", "/editorial-policy/")]), "0.4"),
 ("/guides/", page("/guides/", "Homeowner Roofing Guides | Bedrock Roof", "Free, plain-English roofing guides for homeowners: costs, hiring a roofer, storm and hail damage, leaks and insurance.", guides_idx, None, [("Guides", "/guides/")]), "0.7"),
 ("/faq/", page("/faq/", "Roofing FAQ | Bedrock Roof", "Answers to common homeowner questions about Bedrock Roof, free roof quotes and hiring a roofer.", faq, [faq_schema(faq_all)], [("FAQ", "/faq/")]), "0.7"),
 ("/about/", page("/about/", "About Bedrock Roof", "Bedrock Roof is a free referral service connecting U.S. homeowners with independent local roofing contractors.", about, None, [("About", "/about/")]), "0.5"),
 ("/privacy/", page("/privacy/", "Privacy Policy | Bedrock Roof", "How Bedrock Roof collects, uses and shares information.", privacy, None, [("Privacy policy", "/privacy/")]), "0.2"),
 ("/terms/", page("/terms/", "Terms of Use | Bedrock Roof", "Terms of use for bedrockroof.com.", terms, None, [("Terms of use", "/terms/")]), "0.2"),
]


# ------------------------------------------------------------------ locations
def city_path(c, st): return f"/roofers/{slug(c)}-{st.lower()}/"
def state_path(st): return f"/roofers/{slug(STATES[st][0])}/"

# Guides matched to a city's weather risks (flags from citygen), so each city page links the
# guides most useful there. Missing paths are skipped.
FLAG_GUIDES = {"hail": ["/hail-damage-roof/", "/impact-resistant-shingles/", "/best-roof-for-hail/"],
 "hurricane": ["/storm-damage/", "/best-roof-for-hurricanes/", "/wind-mitigation-inspection/"],
 "noreaster": ["/storm-damage/", "/roof-flashing/"],
 "snow": ["/ice-dams/", "/roof-leak-after-snow/", "/snow-on-roof/", "/best-roof-for-cold-climates/", "/winter-roof-replacement/"],
 "ice": ["/ice-storm-roof-damage/", "/ice-dams/", "/winter-roof-replacement/"],
 "heat": ["/best-roof-for-hot-climates/", "/tile-roof/", "/roof-underlayment/"],
 "wildfire": ["/best-roof-for-wildfire-areas/", "/metal-roof-vs-shingles/"],
 "salt": ["/best-roof-for-coastal-homes/", "/roof-flashing/"],
 "rain": ["/moss-on-roof/", "/roof-leak-in-heavy-rain/", "/roof-algae-black-streaks/"],
 "humid": ["/roof-algae-black-streaks/", "/roof-leak-in-heavy-rain/"],
 "tropical": ["/metal-roof-vs-shingles/", "/roof-leak-in-heavy-rain/"],
 "severe": ["/storm-damage/", "/emergency-roof-tarp/"]}
CORE_GUIDES = ["/roof-replacement-cost/", "/roofing-materials/", "/roof-insurance-claim/", "/roofing-scams/", "/choosing-a-roofer/"]

# Guides about one state's law or programs: only link them from that state's city pages.
STATE_ONLY = {"/citizens-roof-claim/": "FL", "/florida-peninsula-roof-claim/": "FL", "/florida-roof-age-insurance-law/": "FL",
              "/four-point-inspection/": "FL", "/roof-replacement-help-florida/": "FL", "/hail-damage-roof-claim-texas/": "TX",
              "/roof-replacement-help-alabama/": "AL", "/roof-replacement-help-california/": "CA", "/roof-replacement-help-louisiana/": "LA",
              "/roof-replacement-help-mississippi/": "MS", "/roof-replacement-help-north-carolina/": "NC",
              "/roof-replacement-help-oklahoma/": "OK", "/roof-replacement-help-south-carolina/": "SC"}

def city_guides(r, n_local=4, n_more=6):
    """Helpful guides on a city page: weather-matched guides, the core cost/insurance/hiring guides,
    then a rotating set (stable per city) so every guide gets links from some city pages."""
    import zlib
    t = {u: x for u, x, _ in GUIDES}
    first = {"hail": "/impact-resistant-shingles/", "hurricane": "/storm-damage/", "snow": "/roof-leak/"}.get(r["clim"], "/signs-you-need-a-new-roof/")
    local = [first] + [u for f in r["flags"] for u in FLAG_GUIDES.get(f, [])]
    seen = []
    for u in local:
        if u in t and u not in seen and len(seen) < n_local: seen.append(u)
    for u in CORE_GUIDES:
        if u in t and u not in seen: seen.append(u)
    pool = [u for u, _, _ in GUIDES if u not in seen and not u.startswith("/roofers/")]
    if pool:
        k = zlib.crc32(f"{r['n']}|{r['st']}".encode()) % len(pool)
        picked = 0
        for i in range(n_more + len(STATE_ONLY)):
            if picked == n_more: break
            u = pool[(k + i * 29) % len(pool)]
            if STATE_ONLY.get(u, r["st"]) != r["st"]: continue
            picked += 1
            if u not in seen: seen.append(u)
    return "".join(f'<a href="{u}">{t[u]}</a>' for u in seen)

SVC_INSPECT = {"hail": "bruised or cracked shingles and granule loss after hail, which is hard to see from the ground",
 "snow": "damage at the eaves from ice dams, attic ventilation and insulation",
 "ice": "ice damage at the eaves and gutters after winter storms",
 "hurricane": "lifted or creased shingles, loose flashing and soft decking after high winds",
 "noreaster": "wind-lifted shingles and flashing after nor'easters",
 "salt": "corroded flashing, fasteners and vents from salt air",
 "heat": "sun-baked, brittle shingles, cracked tiles and worn underlayment",
 "wildfire": "debris in gutters and valleys, and whether vents keep out embers",
 "rain": "moss, clogged gutters and soft spots from long wet seasons",
 "humid": "algae streaks, worn pipe boots and leaks after thunderstorms",
 "tropical": "rusted metal, worn sealants and sun damage",
 "severe": "missing or lifted shingles after spring wind and storm damage"}
SVC_EMERG = {"hurricane": "a hurricane or tropical storm", "noreaster": "a nor'easter", "hail": "a hailstorm",
 "snow": "an ice dam or heavy snow", "ice": "an ice storm", "severe": "a spring windstorm", "humid": "a summer thunderstorm",
 "wildfire": "a wildfire or windstorm", "rain": "a winter windstorm", "heat": "a monsoon or desert windstorm", "tropical": "a tropical downpour"}
SVC_FLAT = {"heat": "In strong sun, white TPO or PVC membranes and reflective coatings help keep the building cooler.",
 "snow": "With winter snow, drainage matters most: water that ponds near drains and scuppers can freeze and open seams.",
 "ice": "With winter freeze-thaw cycles, ponding water near drains and scuppers is the usual cause of split seams.",
 "hail": "Hail can puncture or bruise membranes, so ask about thicker membranes or a cover board under them.",
 "hurricane": "In high winds, how the membrane is fastened or adhered at the edges matters as much as the membrane itself.",
 "rain": "With long wet seasons, keep drains and scuppers clear and ask about seams over the low spots.",
 "humid": "Heavy summer rain is hard on clogged drains, so ask about tapered insulation if water ponds for days."}

def inspection_html(r, c, cty):
    fl = r["flags"]
    insp = [SVC_INSPECT[f] for f in fl if f in SVC_INSPECT][:3]
    where = f"{c}{f' and the rest of {cty}' if cty else ''}"
    local = citygen.join(insp) if insp else "wear, leaks and storm damage"
    if r["pop"] < 60000:
        d = census_for(c, r["st"])
        when = (f"Since the median home here was built in {d['yb']}, " + ("most roofs are on at least their second round, so an inspection before buying or selling is especially worth it." if d["yb"] < 1995 else "many original roofs are reaching the age where a first inspection pays off.")) if d else "Book one before you buy or sell a home, after any big storm, or every couple of years once a roof is 10 to 15 years old."
        return (f'<h2 id="inspection">Roof inspection in {c}: free, and what\'s checked</h2><p>Roof inspections through Bedrock Roof are free. Pick "Inspection" on the form and an independent roofer serving {where} will check the roof covering, flashing, gutters and attic, then give you a written summary and a quote if anything needs work, with no obligation. '
                f'Around {c}, inspectors look closely at {local}. {when} See <a href="/roof-inspection/">what a roof inspection includes</a> and <a href="/free-roof-inspection/">free roof inspections</a>.</p>')
    return f"""<h2 id="inspection">Roof inspection in {c}: free, and what's checked</h2><p>Roof inspections through Bedrock Roof are free. Pick "Inspection" on the form and an independent roof inspection company or roofer serving {where} will set a time, look the roof over and give you a written report and, if anything needs fixing, a written quote. There is no obligation to hire them. Around {c}, inspectors look closely at {local}.</p>
<p>A good roof inspection in {c} covers:</p><ul>
<li><b>Roof covering</b>: missing, cracked, curling or hail-bruised shingles, granule loss, or splits and blisters on a flat roof membrane.</li>
<li><b>Flashing and penetrations</b>: chimneys, walls, skylights, vent pipes and pipe boots, where most leaks start.</li>
<li><b>Gutters and drainage</b>: clogged or loose gutters, downspouts, and ponding water on low-slope roofs.</li>
<li><b>Attic and decking</b>: stains, damp insulation, daylight through boards, soft or sagging decking, and ventilation.</li>
<li><b>Photos and a written summary</b> you can keep for a home sale, a refinance or an insurance claim.</li></ul>
<p>When to book one: before you buy or sell a home, after any big storm, if you see a ceiling stain, or every couple of years once a roof is 10 to 15 years old. Property managers can request a commercial roof inspection the same way (choose "Commercial"). See <a href="/roof-inspection/">what a roof inspection includes</a>, <a href="/free-roof-inspection/">free roof inspections</a> and <a href="/commercial-roof-inspection/">commercial roof inspections</a>.</p>"""

def asphalt_money(rpp):
    """Architectural asphalt shingle roof, installed with tear-off, $/sq ft (2026 national ~$4.50-$7.50), scaled by state price level."""
    f = rpp / 100; r = lambda x: round(x * f * 20) / 20
    lo, hi = r(4.50), r(7.50)
    return dict(lo=lo, hi=hi, b_lo=f"${int(round(lo * 2000 / 500) * 500):,}", b_hi=f"${int(round(hi * 2000 / 500) * 500):,}")

def services_html(r, c, cty, sname="", ac=None):
    ac = ac or asphalt_money(100)
    fl = r["flags"]
    insp = [SVC_INSPECT[f] for f in fl if f in SVC_INSPECT][:3]
    em = next((SVC_EMERG[f] for f in fl if f in SVC_EMERG), "a storm")
    flat = next((SVC_FLAT[f] for f in fl if f in SVC_FLAT), "Ask how water drains off the roof, since ponding is the most common cause of flat roof leaks.")
    mshort = [citygen.MAT_SHORT[f] for f in fl if f in citygen.MAT_SHORT][:2]
    _hs = r["st"]
    help_ln = (f' Homeowners in {c} may also qualify for {STATES[_hs][0]}\'s roof grant program: see <a href="{guides11.help_path(_hs)}">roof replacement help and grants in {STATES[_hs][0]}</a>.' if _hs in guides11.HELP_STATES else "") + f' Need help paying? The <a href="/roof-help-finder/?s={_hs}">roof help finder</a> shows grants, loans and disaster aid you may qualify for.'
    shing = (f"Around {c}, ask about {' and '.join(mshort)}." if mshort else f"Ask any roofer in {c} which shingle line and warranty they are quoting.")
    where = f"{c}{f' and the rest of {cty}' if cty else ''}"
    _mt = [MAINT[f] for f in fl if f in MAINT][:3]
    maint = ("Here, " + "; ".join(_mt) + ". " if _mt else "Clean gutters each fall and spring and check for missing or lifted shingles after big storms. ") + "Look for stains on ceilings and in the attic, and have an older roof inspected every couple of years."
    if r["pop"] < 60000:
        return (f'<h2>Roofing services in {c}</h2>'
            f'<h3 id="emergency">Emergency roof repair and tarping in {c}</h3><p>If {em} leaves a leak or missing shingles, photograph it, get it tarped and keep the receipts. See <a href="/emergency-roof-repair/">what to do in a roof emergency</a>.</p>'
            f'<h3 id="asphalt">Asphalt shingle roofers near {c}: cost and options</h3><p>An architectural asphalt shingle roof in {c} costs roughly <b>${ac["lo"]:.2f} to ${ac["hi"]:.2f} per square foot</b> installed with tear-off, about {ac["b_lo"]} to {ac["b_hi"]} for a 2,000-square-foot roof ({sname} prices). {shing} See <a href="/asphalt-shingle-roofing/">asphalt shingle roofing</a> and our <a href="/roofing-materials/">roofing materials guide</a>.</p>'
            f'<h3>Flat roof and rubber roofing (EPDM, TPO, PVC) in {c}</h3><p>{flat} Pick "Flat roof" on the form for a flat-roof specialist. See <a href="/flat-roof-repair/">flat roof repair</a>.</p>'
            f'<h3 id="insurance">Insurance claims and financing in {c}</h3><p>See <a href="/roof-insurance-claim/">how to file a roof insurance claim</a> and <a href="/roof-financing/">roof financing</a>.{help_ln}</p>'
            f'<h3>Roof maintenance in {c}</h3><p>{maint}</p>')
    return f"""<h2>Roofing services in {c}</h2><p>Every request goes to an independent local roofer serving {where}. </p>
<h3 id="emergency">Emergency roof repair and tarping in {c}</h3><p>If {em} leaves you with a leak or missing shingles, take photos first, then get the damaged area tarped until a permanent repair, and keep every receipt for your insurer. Pick "Repair or leak" or "Storm damage" on the form above. See <a href="/emergency-roof-repair/">what to do in a roof emergency</a>.</p>
<h3 id="asphalt">Asphalt shingle roofers near {c}: cost and options</h3><p>An architectural asphalt shingle roof in {c} costs roughly <b>${ac['lo']:.2f} to ${ac['hi']:.2f} per square foot</b> installed with tear-off, or about {ac['b_lo']} to {ac['b_hi']} for a typical 2,000-square-foot roof (national installed averages adjusted for {sname} prices). {shing} See <a href="/asphalt-shingle-roofing/">asphalt shingle roofing</a> and our <a href="/roofing-materials/">roofing materials guide</a>.</p>
<h3>Flat roof and rubber roofing (EPDM, TPO, PVC) in {c}</h3><p>Not every roofer works on flat or low-slope roofs, so pick "Flat roof" or "Commercial" on the form and we match you with a flat and rubber roofing contractor serving {c}. {flat} Read more on <a href="/flat-roof-repair/">flat roof repair</a> and <a href="/flat-roof-types/">flat roof types</a>.</p>
<h3 id="insurance">Roof insurance claim help in {c}</h3><p>After storm damage in {c}, many roofers will photograph the damage, write an estimate for your insurer and meet the adjuster. Coverage is the insurer's decision. Don't sign over your claim or pay a large deposit to a door-knocker. See <a href="/roof-insurance-claim/">how to file a roof insurance claim</a> and <a href="/insurance-roof-replacement/">does homeowners insurance cover roof replacement</a>.</p>
<h3 id="financing">Roof financing in {c}</h3><p>Many roofers serving {where} offer third-party financing. Get the APR, term and total cost in writing and compare them with your bank or a home equity line. See <a href="/roof-financing/">roof financing options</a>.{help_ln}</p>
<h3>Roof maintenance in {c}</h3><p>Most roof problems around {c} are cheaper to catch early. {maint}</p>"""

RECS = citygen.load()
PAGE_KEYS = {(slug(r["n"]), r["st"]) for r in RECS}

import bisect as _bis, zlib as _zl
_HL = {}
def _hl(key):
    if key not in _HL: _HL[key] = sorted(v[key] for v in HAIL["cities"].values()) if HAIL else []
    return _HL[key]
def _pct(key, x):
    lst = _hl(key)
    return int(round(100 * _bis.bisect_left(lst, x) / len(lst))) if lst else 0
IMPACT_DISCOUNT_ST = {"TX", "OK", "KS", "NE", "CO", "MN", "IA", "MO", "SD", "ND", "AL", "MS", "IL", "IN", "KY", "AR", "TN", "LA"}
FORTIFIED_ST = {"AL", "LA", "MS", "SC", "NC", "GA", "OK"}

def outlook_html(r, c, st, m, near):
    """City-specific roof outlook built from this city's own numbers (Census, NOAA, climate, coast),
    compared with its neighbors, so the advice differs from town to town."""
    sname = STATES[st][0]; d = census_for(c, st); k = _hk(c, st); h = HAIL["cities"].get(k) if HAIL else None
    out = []
    if d and d.get("hu"):
        b0009 = max(0, 100 - d["pre2000"] - d["since2010"])
        due = round(d["hu"] / 22 / 10) * 10
        if due >= 50:
            out.append(_pick(c, st, "due", [
                f"With about {d['hu']:,} homes and apartments, and a shingle roof lasting roughly 20 to 25 years, we estimate that around <b>{due:,} roofs a year</b> in {c} reach replacement age.",
                f"Roughly <b>{due:,} {c} roofs a year</b> hit replacement age by our estimate ({d['hu']:,} housing units, shingles lasting 20 to 25 years), so local roofers stay busy and booking a few weeks ahead is normal.",
                f"Spread {d['hu']:,} housing units over a 20 to 25 year shingle life and about <b>{due:,} roofs a year</b> in {c} come due."]))
        if b0009 >= 12:
            out.append(_pick(c, st, "b09", [
                f"About {b0009}% of homes here were built from 2000 to 2009. Most of those original roofs are now 17 to 26 years old, so that wave of houses is due for a first replacement now.",
                f"{c} added a lot of housing in the 2000s (about {b0009}% of today's homes). If yours is one of them and still has its first shingles, it is at the age when most get replaced.",
                f"Homes from 2000 to 2009 make up about {b0009}% of {c}; their builder-installed roofs are now 17 to 26 years old."]))
        if d.get("own") is not None and d["own"] < 50:
            out.append(_pick(c, st, "own", [
                f"Only about {d['own']}% of homes in {c} are owner-occupied, so many roofs here are a landlord's job; our <a href=\"/rental-property-roofing/\">rental property roofing guide</a> covers repairs, tenants and taxes.",
                f"{c} is mostly renters: owners live in only about {d['own']}% of homes. If you own a rental here, see <a href=\"/rental-property-roofing/\">roofing a rental property</a> for tenant notice, repairs and tax treatment.",
                f"With owner-occupancy near {d['own']}%, a large share of {c} roofs are paid for by landlords and HOAs. Our <a href=\"/rental-property-roofing/\">rental property roofing guide</a> explains who handles what."]))
    if h:
        n = HAIL["last"] - HAIL["first"] + 1; per = h["h1"] / n
        hp = _pct("h1", h["h1"]); wp = _pct("w", h["w"])
        if h["h1"] >= 1 and hp >= 60:
            disc = f" In {sname}, many insurers discount premiums for a Class 4 (impact-rated) roof, so ask your agent before you choose shingles." if st in IMPACT_DISCOUNT_ST else ""
            out.append(_pick(c, st, "olH", [
                f"{c} averages about <b>{per:.1f} reports a year of hail an inch or larger</b> within {HAIL['radius_mi']} miles, more than {hp}% of the cities we cover. That makes <a href=\"/impact-resistant-shingles/\">impact-resistant (Class 4) shingles</a> worth pricing on any new roof here.{disc}",
                f"Hail is the main roof risk in {c}: about {per:.1f} inch-plus reports a year nearby puts it ahead of {hp}% of our cities. Get a price on <a href=\"/impact-resistant-shingles/\">Class 4 impact-resistant shingles</a> next to standard ones.{disc}",
                f"Expect hail. With roughly {per:.1f} severe reports a year within {HAIL['radius_mi']} miles (more than {hp}% of the places we cover), many {c} owners choose <a href=\"/impact-resistant-shingles/\">impact-resistant shingles</a> so the next storm is less likely to total the roof.{disc}"]))
        elif h["h1"] >= 1:
            out.append(_pick(c, st, "olh", [
                f"Severe hail is less common in {c} than in much of the country ({h['h1']} reports of inch-plus hail nearby in {n} years; {100 - hp}% of the cities we cover had more), so standard architectural shingles are usually enough unless you want an insurance discount.",
                f"Because {100 - hp}% of the cities we track see more severe hail than {c}, impact-rated shingles are optional here; buy them for an insurance discount, not out of necessity.",
                f"Hail is not the top roof risk in {c} ({h['h1']} inch-plus reports nearby in {n} years). Good architectural shingles usually suffice; check whether your insurer discounts Class 4 before paying extra."]))
        else:
            out.append(_pick(c, st, "ol0", [
                f"NOAA has no reports of inch-plus hail within {HAIL['radius_mi']} miles of {c} in {n} years, so hail-rated shingles are rarely worth the extra cost here; sun, wind and water are the bigger concerns.",
                f"In {n} years of NOAA records, not one inch-plus hail report landed within {HAIL['radius_mi']} miles of {c}. Spend on underlayment, flashing and ventilation before impact-rated shingles.",
                f"Hail barely registers in {c}: zero inch-plus reports nearby in NOAA's {n}-year record. Your roof dollars go further on wind and water details than on Class 4 shingles."]))
        if h["w"] and wp >= 70:
            out.append(_pick(c, st, "olw", [
                f"Damaging wind is more frequent here than in {wp}% of our cities ({h['w']} reports of 58 mph or stronger nearby), so ask for shingles rated for 110 to 130 mph and the manufacturer's high-wind nailing pattern.",
                f"Wind, not age, takes many {c} roofs: NOAA logged {h['w']} gusts of 58 mph or more nearby, a higher count than {wp}% of the cities we cover. Put the high-wind nailing pattern and starter strip at the eaves in the contract.",
                f"{h['w']} damaging-wind reports nearby put {c} in the windiest {max(1, 100 - wp)}% of our list. Edge metal, sealed starter courses and six nails per shingle keep the next gust from peeling the roof."]))
    if r.get("coast_km") is not None and r["coast_km"] <= 8:
        mi_, oc_ = max(1, citygen.km_mi(r['coast_km'])), citygen.OCEAN.get(r.get('ocean'), 'ocean')
        out.append(_pick(c, st, "olc", [
            f"{c} is within about {mi_} miles of the {oc_}, where salt air corrodes standard steel flashing and fasteners. Ask for stainless or coated fasteners and aluminum or coated flashing.",
            f"At roughly {mi_} miles from the {oc_}, {c} roofs get salt spray that rusts plain steel nails and drip edge years early. Stainless or hot-dipped fasteners and aluminum flashing cost little more and last.",
            f"Salt air from the {oc_}, about {mi_} miles away, is hard on metal parts of a {c} roof. Specify corrosion-resistant fasteners, flashing and vents in the quote, not just the shingle brand."]))
    kg = r.get("kg") or ""
    if kg.startswith("D"):
        out.append(_pick(c, st, "olD", [
            f"With {c}'s cold, snowy winters, the details that matter most are ice and water shield at the eaves and valleys and good attic ventilation, which together prevent most ice dams.",
            f"Ice dams are the classic {c} winter leak. A new roof here should carry ice and water shield at least 24 inches inside the wall line and in every valley, plus balanced intake and ridge vents.",
            f"Snow that melts and refreezes at the eaves causes most winter leaks in {c}. Ask how far up the ice barrier runs and whether attic insulation and venting are part of the job."]))
    elif kg.startswith("BW") or kg == "BSh":
        out.append(_pick(c, st, "olB", [
            f"In {c}'s dry, sunny climate, roofs wear from UV and heat more than from rain: lighter or reflective shingles, tile with a fresh underlayment, or a coated low-slope roof all hold up better.",
            f"Sun is the roof's main enemy in {c}. Shingles bake brittle and underlayment under tile dries out, so ask about reflective colors, a high-temperature underlayment and attic ventilation.",
            f"{c} roofs rarely fail from rain; they fail from years of heat and UV. Light, reflective surfaces and a fresh underlayment under any tile do more here than extra hail or wind ratings."]))
    elif kg in ("Cfb", "Csb") and r["st"] in ("WA", "OR"):
        out.append(_pick(c, st, "olM", [
            f"{c}'s long wet season keeps roofs damp for months, so moss control (zinc strips or treated shingles) and clean gutters do more for roof life here than almost anything else.",
            f"Moss, not storms, shortens most roofs in {c}. Algae-resistant shingles, zinc or copper strips at the ridge and a yearly gutter cleaning add years.",
            f"Months of drizzle let moss root between {c} shingles and lift them. Ask for treated shingles and zinc strips, and never let anyone pressure-wash the roof."]))
    # compare with the nearest covered neighbor
    if d and near:
        nn, ns, nmi = near[0]; nd = census_for(nn, ns)
        if nd and abs(nd["yb"] - d["yb"]) >= 6:
            older = c if d["yb"] < nd["yb"] else nn
            ol_ = 'older' if older == c else 'newer'
            out.append(_pick(c, st, "oln", [
                f"Homes in {c} are typically {ol_} than in nearby <a href=\"{city_path(nn, ns)}\">{nn}</a> ({nmi} miles away): median year built {d['yb']} versus {nd['yb']}.",
                f"The median {c} home was built in {d['yb']}, against {nd['yb']} in <a href=\"{city_path(nn, ns)}\">{nn}</a> {nmi} miles away, so housing here runs {ol_}.",
                f"Compared with <a href=\"{city_path(nn, ns)}\">{nn}</a> ({nmi} miles off, median year built {nd['yb']}), {c}'s homes are {ol_}, with a median year built of {d['yb']}."]))
    if len(out) < 2: return ""
    return f'<h2 id="outlook">What this means for a roof in {c}</h2><ul>' + "".join(f"<li>{x}</li>" for x in out) + "</ul>"

MAINT = {"snow": "after heavy snow, rake the first few feet of the roof from the ground and watch for icicles at the eaves (a sign of an ice dam)",
 "ice": "after ice storms, look for split gutters and lifted shingles at the eaves",
 "hail": "after any hailstorm with stones an inch or larger, have the roof checked even if nothing leaks, since claims have deadlines",
 "hurricane": "before storm season, check that shingles are sealed down and flashing is tight, and trim limbs over the roof",
 "noreaster": "after nor'easters, check flashing at chimneys and walls, where wind-driven rain gets in",
 "salt": "every year or two, look for rust on flashing, vents and fasteners from the salt air",
 "heat": "every few years, check sealants, pipe boots and flashing, which dry out and crack in strong sun",
 "wildfire": "before fire season, clear needles and leaves from gutters, valleys and the roof",
 "rain": "each fall and spring, clear moss and debris and keep gutters flowing",
 "humid": "watch for algae streaks and soft spots at the eaves, and keep gutters clear for summer downpours",
 "tropical": "check sealants and metal for rust after the wet season",
 "severe": "after spring storms, walk around the house and look for missing shingles, dented vents and granules in the gutters"}

GEN_FAQ_ROT = 2
_BYNAME = {}
def _dir(a, b):
    import math
    dy = b["lat"] - a["lat"]; dx = (b["lon"] - a["lon"]) * math.cos(math.radians(a["lat"]))
    ang = (math.degrees(math.atan2(dx, dy)) + 360) % 360
    return ["north", "northeast", "east", "southeast", "south", "southwest", "west", "northwest"][int((ang + 22.5) // 45) % 8]

def where_html(r):
    """Where the town sits relative to the nearest bigger city on the site, and its size rank in the state."""
    if not r.get("lat"): return ""
    c, st = r["n"], r["st"]
    if not _BYNAME:
        for x in RECS: _BYNAME[(x["n"], x["st"])] = x
    big = [x for x in RECS if x["pop"] > max(2 * r["pop"], 100000) and x.get("lat") and x is not r]
    if not big: return ""
    b = min(big, key=lambda x: citygen.dist_km(r, x)); km = citygen.dist_km(r, b)
    if km > 160: return ""
    mi = citygen.km_mi(km); sname = STATES[st][0]
    rk = r.get("rank")
    rk_s = f" It is about the {rk}{'th' if 10 <= rk % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(rk % 10, 'th')}-largest place in {sname} by population." if rk and rk > 1 and r["pop"] < 100000 else ""
    hub = f'<a href="{city_path(b["n"], b["st"])}">{b["n"]}</a>'
    if mi <= 12:
        reach = _pick(c, st, "reach1", [
            f"At that distance {c} is effectively part of the {b['n']} market: crews from across the metro drive here daily, and quotes from a hometown shop and a metro-wide outfit are both easy to get.",
            f"Being this close to {b['n']} means plenty of roofing crews pass through {c} every week, so comparing two or three bids rarely takes long.",
            f"With {b['n']} next door, {c} homeowners can usually pick from neighborhood roofers and the bigger metro firms alike."])
    elif mi <= 30:
        reach = _pick(c, st, "reach2", [
            f"A {mi}-mile drive is routine for roofers working out of {b['n']}, so many of them take jobs in {c}; ask any out-of-town bidder how quickly they can come back for a leak.",
            f"Contractors from the {b['n']} area regularly bid in {c}. A roofer based closer to home tends to be quicker for small repairs and warranty callbacks.",
            f"Expect bids from both {c}-area roofers and crews that commute from {b['n']}; the deciding factor is often who will answer the phone fastest after a storm."])
    elif mi <= 45:
        reach = _pick(c, st, "reach3", [
            f"Some {b['n']} roofers will make the {mi}-mile trip for a full replacement, but for repairs a contractor based near {c} is the more practical pick.",
            f"{c} sits at the edge of the {b['n']} service area: regional companies may quote a full reroof here, while small repairs usually go to roofers closer by."])
    else:
        reach = _pick(c, st, "reach4", [
            f"{c} is far enough from {hub} that a roofer based in or near {c} is usually the better choice for repairs and warranty visits.",
            f"At {mi} miles out, {c} is mostly served by its own local roofers rather than crews from {b['n']}, which helps when you need someone back fast.",
            f"Few {b['n']} contractors routinely drive {mi} miles for a repair, so most {c} roof work goes to roofers based in the area."])
    return f"<p>{c} is about {mi} miles {_dir(b, r)} of {hub}.{rk_s} {reach}</p>"

CITYFACTS = {k: v for k, v in json.load(open(os.path.join(ROOT, "tools", "cityfacts.json"), encoding="utf-8")).items() if not k.startswith("_")}
# One file per city in tools/cityfacts/ (key "City|ST" inside), so parallel research runs never collide.
# Same fields as cityfacts.json; a per-city file adds to (and overrides fields of) any entry there.
import glob as _glob
for _f in sorted(_glob.glob(os.path.join(ROOT, "tools", "cityfacts", "*.json"))):
    _d = json.load(open(_f, encoding="utf-8"))
    CITYFACTS.setdefault(_d["key"], {}).update({k: v for k, v in _d.items() if k != "key"})

import staterules  # statewide permit rules shown next to what a town page says

def permits_html(c, st):
    """Researched permit/code facts for a city (tools/cityfacts.json), each set tied to an official source."""
    f = CITYFACTS.get(f"{c}|{st}")
    if not f or not f.get("facts"): return ""
    lis = "".join(f"<li>{html.escape(x, quote=False)}</li>" for x in f["facts"])
    return (f'<h2 id="permits">Roof permits and local rules in {c}</h2><p>{("Reroofs around " + c + " are handled by the " + html.escape(f["office"]) + ". What its published rules say:") if f.get("office") else ("What " + html.escape(f["src_name"]) + " says about reroofs in " + c + ":")}</p><ul>{lis}</ul>'
            + (f"<p>{staterules.HTML[st]}</p>" if st in staterules.HTML else "")
            + f'<p class="small">Source: <a href="{html.escape(f["src"])}" rel="nofollow noopener">{html.escape(f["src_name"])}</a>'
            + (f'; <a href="{html.escape(f["src2"])}" rel="nofollow noopener">{html.escape(f["src2_name"])}</a>' if f.get("src2") else "")
            + f'. Rules change; confirm with the office before work starts, and if your job needs a permit, make sure your roofer pulls it. See <a href="/roof-replacement-permit/">roof replacement permits</a>.</p>')

def costs_html(r, c, st, sname, m, ac, cm, lvl, risk_phrase, lic1):
    """One compact, numbers-first section instead of long service paragraphs that read the same in every city."""
    usd = lambda n: f"${n:,}"
    rows = [("New roof, typical home", f"About <b>{usd(m['avg'])}</b> (most {usd(m['lo'])} to {usd(m['hi'])})"),
            ("Roof repair", f"About {usd(m['rep'])} ({usd(m['rlo'])} to {usd(m['rhi'])})"),
            ("Architectural shingles, installed", f"${ac['lo']:.2f} to ${ac['hi']:.2f} per sq ft ({ac['b_lo']} to {ac['b_hi']} for 2,000 sq ft)"),
            ("Commercial TPO/EPDM/PVC, tear-off", f"${cm['tlo']:.2f} to ${cm['thi']:.2f} per sq ft"),
            ("Commercial recover", f"${cm['rlo']:.2f} to ${cm['rhi']:.2f} per sq ft")]
    tbl = '<table class="snap"><tbody>' + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows) + "</tbody></table>"
    _hs = st
    help_ln = (f' <a href="{guides11.help_path(_hs)}">{sname} roof grants</a>' if _hs in guides11.HELP_STATES else "")
    return (f'<h2 id="replacement">Roof replacement and repair cost in {c}</h2>{tbl}'
            f'<p id="repair" class="small">' + _pick(c, st, "rpn", [
                f'Angi and Roof Observations national averages adjusted for {sname} prices ({lvl}). For your roof, try the <a href="/roof-cost-calculator/">cost calculator</a> or ask for a free written quote above.',
                f'These figures start from Angi and Roof Observations national averages, then shift for {sname} price levels ({lvl}). The <a href="/roof-cost-calculator/">calculator</a> gives a number for your own roof size and material.',
                f'{sname} prices are {lvl}, so we scaled national Angi and Roof Observations averages to match. Plug your roof into the <a href="/roof-cost-calculator/">cost calculator</a> for a closer figure.',
                f'How we got these: national averages from Angi and Roof Observations, adjusted for {sname} ({lvl}). A written quote from a roofer who has been on your roof beats any average; the <a href="/roof-cost-calculator/">calculator</a> is a good first step.']) + '</p>'
            f'<p id="license"><b>Licensing:</b> {lic1} See the <a href="/choosing-a-roofer/">roofer checklist</a>.</p>'
            f'<p class="links" id="commercial"><a href="/emergency-roof-repair/" id="emergency">Emergency repair</a><a href="/roof-inspection/" id="inspection">Free inspection</a>'
            f'<a href="/flat-roof-repair/">Flat roofs</a><a href="/commercial-roofing/">Commercial roofing</a><a href="/roof-insurance-claim/" id="insurance">Insurance claims</a>'
            f'<a href="/roof-financing/" id="financing">Financing</a><a href="/roof-help-finder/?s={_hs}">Help paying</a>{help_ln}</p>')

def local_notes_html(c, st):
    """Researched, city-specific roofing notes (tools/cityfacts.json "notes"): each paragraph written for this
    city only and tied to its own source. This is what makes a city page different from every other one."""
    f = CITYFACTS.get(f"{c}|{st}") or {}
    notes = f.get("notes") or []
    if not notes: return ""
    out = []
    for n in notes:
        src = f' <span class="small">(Source: <a href="{html.escape(n["src"])}" rel="nofollow noopener">{html.escape(n["src_name"])}</a>)</span>' if n.get("src") else ""
        out.append((f'<h3>{html.escape(n["h"])}</h3>' if n.get("h") else "") + f'<p>{html.escape(n["p"], quote=False)}{src}</p>')
    return f'<h2 id="local">Roofing in {c}: local details</h2>' + "".join(out)

def city_page(r):
    c, st, clim = r["n"], r["st"], r["clim"]
    sname = STATES[st][0]; cl = CLIMATES[clim]; path = city_path(c, st)
    rl = citygen.risks(r, [x[0].upper() + x[1:] for x in cl["risks"]])
    short = [citygen.RISK_SHORT[f] for f in r["flags"]][:3] or [x.split(" that ")[0].lower() for x in rl[:3]]
    risk_phrase = citygen.join(short)
    risks = "".join(f"<li>{x}.</li>" for x in rl)
    mats = citygen.materials(r, cl["materials"])
    near = [(n, s2, mi) for n, s2, mi in r["nearby"] if (slug(n), s2) in PAGE_KEYS]
    near_sub = (" and nearby " + " and ".join(n for n, _, _ in r["nearby"][:2])) if r["nearby"] else ""
    near_html = "".join(f'<a href="{city_path(n, s2)}">{n}</a> <span class="mi">({mi} mi)</span>' for n, s2, mi in near)
    _skip = {(n, s2) for n, s2, _ in near}
    _same = [x for x in RECS if x["st"] == st and x is not r and (x["n"], x["st"]) not in _skip]
    # 4 biggest cities in the state, then the 6 closest other ones, so small or isolated cities also get links
    more = _same[:4]
    if r.get("lat") is not None:
        more += sorted((x for x in _same[4:] if x.get("lat") is not None), key=lambda x: citygen.dist_km(r, x))[:6]
    else:
        more = _same[:10]
    more_html = "".join(f'<a href="{city_path(x["n"], st)}">{x["n"]}</a>' for x in more)
    rows = []
    cty = citygen.county(r)
    if cty: rows.append(("County", cty))
    if r["pop"]: rows.append(("Population", f"About {citygen.fmt_pop(r['pop'])}"))
    if r["kg"] in citygen.KOPPEN: rows.append(("Climate", citygen.KOPPEN[r["kg"]].split(",")[0].capitalize() + f" (K&ouml;ppen {r['kg']})"))
    if r["coast_km"] is not None and r.get("ocean") and r["coast_km"] <= 80:
        rows.append(("Nearest coast", (f"About {citygen.km_mi(r['coast_km'])} miles to the {citygen.OCEAN[r['ocean']]}" if citygen.km_mi(r['coast_km']) > 1 else f"About a mile or less to the {citygen.OCEAN[r['ocean']]}")))
    elif r["lat"]: rows.append(("Nearest coast", "Well inland"))
    _cd = census_for(c, st)
    if _cd:
        rows.append(("Median home built", f"{_cd['yb']} (<a href=\"#homes\">roof age</a>)"))
        if _cd.get("val"): rows.append(("Median home value", f"${_cd['val']:,}"))
    rows.append(("Main roof risks", "RISKROW"))
    rows.append(("Roofer licensing", f"<a href=\"#license\">See {sname} rules</a>"))
    rows = [(k, v if v != "RISKROW" else risk_phrase[0].upper() + risk_phrase[1:]) for k, v in rows]
    table = "<table class=\"snap\"><tbody>" + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows) + "</tbody></table>"
    weather_a = f"Around {c}, the most common causes of roof damage are " + "; ".join(x[0].lower() + x[1:] for x in rl[:3]) + "."
    when_a = citygen.season(r)
    lic1 = STATE_LICENSE[st].split(". ")[0].rstrip(".") + "."
    m = state_money(STATE_NOTES[st]["rpp"]); ac = asphalt_money(STATE_NOTES[st]["rpp"]); lvl = price_level(STATE_NOTES[st]["rpp"]); usd = lambda n: f"${n:,}"; cm = com_money(STATE_NOTES[st]["rpp"])
    mshort = [citygen.MAT_SHORT[f] for f in r["flags"] if f in citygen.MAT_SHORT][:2]
    _sug = ', as well as '.join(mshort)
    quick = _pick(c, st, "qk", [
        f"The main roof risks in {c} are {risk_phrase}" + (f", so roofers here often suggest {_sug}." if mshort else ".")
        + f" A typical roof replacement in {sname} runs about {usd(m['avg'])} and a typical repair about {usd(m['rep'])}. {lic1} Compare at least two written quotes before you hire.",
        f"Plan on about {usd(m['avg'])} for a new roof on a typical {c} home and about {usd(m['rep'])} for a repair, at {sname} prices. Roofs here mostly wear out from {risk_phrase}"
        + (f"; the usual local fix is {_sug}." if mshort else ".") + f" {lic1} Get two written quotes and compare them line by line.",
        f"In {c}, {risk_phrase} do most of the damage to roofs" + (f", which is why {_sug} come up in most bids." if mshort else ".")
        + f" Replacement averages about {usd(m['avg'])} and repairs about {usd(m['rep'])} in {sname}. {lic1} Ask at least two roofers for a written price.",
        f"Cost first: about {usd(m['avg'])} to replace and {usd(m['rep'])} to repair a typical roof at {sname} prices. Risk second: {c} roofs mostly fight {risk_phrase}"
        + (f", so expect bids to include {_sug}." if mshort else ".") + f" {lic1} Two written quotes are the minimum before you sign."])
    fq = [
     (f"How much does a roof replacement cost in {c}?", f"About {usd(m['avg'])} for a typical home, with most between {usd(m['lo'])} and {usd(m['hi'])} (our estimate for {sname} prices; <a href=\"#replacement\">details</a>)."),
     (f"How much does roof repair cost in {c}?", f"Usually {usd(m['rlo'])} to {usd(m['rhi'])}, about {usd(m['rep'])} on average (<a href=\"#repair\">details</a>)."),
     (f"How much does an asphalt shingle roof cost in {c}?", f"Roughly ${ac['lo']:.2f} to ${ac['hi']:.2f} per square foot with tear-off, or {ac['b_lo']} to {ac['b_hi']} for a 2,000-square-foot roof (<a href=\"#asphalt\">details</a>)."),
     (f"Will insurance pay for roof damage in {c}?", citygen.insurance(r, c)),
     (f"Is a roof inspection in {c} free?", f"Yes, through Bedrock Roof it is free with no obligation. Pick \"Inspection\" on the form."),
     (f"Can I get emergency roof repair in {c}?", f"Yes. Pick \"Repair or leak\" or \"Storm damage\" on the form and the request goes to a roofer serving {c} right away. Photograph the damage first for your insurer."),
     (f"Do you help with flat, rubber (EPDM) and commercial roofs in {c}?", f"Yes: EPDM, TPO, PVC and modified bitumen, coatings, and commercial repair or replacement. Pick \"Flat roof\" or \"Commercial\" on the form."),
     (f"How much does a commercial roof cost in {c}?", f"About ${cm['b_lo']:,} to ${cm['b_hi']:,} to replace a 10,000-square-foot single-ply roof (<a href=\"#commercial\">details</a>)."),
     (f"Can a roofer in {c} help with my roof insurance claim?", f"Many will photograph the damage, write an estimate and meet the adjuster. Coverage is the insurer's call; never sign over your claim."),
     (f"Do roofers in {c} offer financing?", f"Many do, through third-party lenders. Get the APR and total cost in writing and compare it with your bank."),
     (f"Do I need a permit to replace my roof in {c}?", (CITYFACTS[f"{c}|{st}"]["faq"] + ' <a href="#permits">Local rules</a>.') if CITYFACTS.get(f"{c}|{st}", {}).get("faq")
        else f"In most places, yes, though some cities exempt a simple shingle swap. Ask the {c} building department{f' or {cty}' if cty else ''}, and have your roofer pull any permit before work starts."),
    ]
    # Generic service questions: keep two per city (stable rotation) so the FAQ isn't the same on every page
    _gen_q = ("Can I get emergency roof repair", "Is a roof inspection in", "Can a roofer in", "Do roofers in")
    _gen = [x for x in fq if x[0].startswith(_gen_q)]
    _keep = set()
    if _gen:
        _k0 = _zl.crc32(f"{c}|{st}".encode()) % len(_gen)
        _keep = {_gen[(_k0 + i) % len(_gen)][0] for i in range(min(GEN_FAQ_ROT, len(_gen)))}
    fq = [x for x in fq if not x[0].startswith(_gen_q) or x[0] in _keep]
    # Lean pages (2026-12-17 Google recovery): drop service questions whose answers are the same in every city
    fq = [x for x in fq if not x[0].startswith(_gen_q + ("Do you help with flat", "Will insurance pay", "How much does an asphalt shingle roof cost"))
          and not (x[0].startswith("Do I need a permit") and not CITYFACTS.get(f"{c}|{st}", {}).get("faq"))]
    _h = HAIL["cities"].get(_hk(c, st)) if HAIL else None
    if _h:
        _n = HAIL["last"] - HAIL["first"] + 1
        fq.insert(3, (f"Does {c} get a lot of hail?", (_pick(c, st, "hfy", [f"Yes, more than {_pct('h1', _h['h1'])}% of cities we cover: {_h['h1']} NOAA reports of 1-inch-plus hail within {HAIL['radius_mi']} miles, {HAIL['first']}-{HAIL['last']}, stones up to {_h['hmax']:.2f} in.",
                                 f"It does. {c} logged {_h['h1']} inch-plus hail reports within {HAIL['radius_mi']} miles from {HAIL['first']} to {HAIL['last']}, more than {_pct('h1', _h['h1'])}% of the places on our site, and the biggest stone was {_h['hmax']:.2f} inches.",
                                 f"Above average: the {_h['h1']} NOAA hail reports (1 inch or bigger, {HAIL['radius_mi']}-mile radius, {HAIL['first']}-{HAIL['last']}) beat {_pct('h1', _h['h1'])}% of our cities, topping out at {_h['hmax']:.2f} in."]) if _pct("h1", _h['h1']) >= 60 and _h['h1'] else
            (_pick(c, st, "hfn", [f"Not much: {_h['h1']} NOAA reports of 1-inch-plus hail within {HAIL['radius_mi']} miles in {_n} years. ",
                                  f"Only now and then. NOAA lists {_h['h1']} hail reports of an inch or more within {HAIL['radius_mi']} miles of {c} over {_n} years. ",
                                  f"Less than many places: {_h['h1']} inch-plus hail reports in the {HAIL['radius_mi']}-mile area across {_n} years of NOAA data. "]) if _h['h1'] else f"Rarely: no NOAA reports of 1-inch-plus hail within {HAIL['radius_mi']} miles, {HAIL['first']}-{HAIL['last']}. ")
            + (_pick(c, st, "hfw", [f"Wind is the bigger risk ({_h['w']} reports of 58 mph+).", f"Damaging wind is more common: {_h['w']} reports of gusts of 58 mph or more.", f"Wind matters more here, with {_h['w']} NOAA reports of 58 mph+ gusts nearby."]) if _h['w'] >= 20
               else _pick(c, st, "hfs", ["Sun, wind and rain wear matter more.", "Age, sun and rain do more harm to roofs here than hail.", "Most roofs here wear out from weather and age, not hail."])))))
    # (maintenance tips live in the services section, so no duplicate FAQ)
    if r["pop"] < 60000:  # these repeat sections already on the page for smaller towns
        fq = [x for x in fq if not x[0].startswith(("How much does a commercial roof cost", "Do you help with flat", "How much does an asphalt shingle roof cost"))]
    if housing_faq(c, st): fq.insert(2, housing_faq(c, st))

    body = f"""<section class="phero city">{pic(P[cl['photo']], f'Home in the {c} area', 1600, 0.45, 'bg', lazy=False, sizes='100vw')}<div class="wrap hgrid"><div class="hcopy">
<p class="kick light"><a href="{state_path(st)}">{sname}</a> &rsaquo; {c}</p><h1>{c} roofers: free roof repair and replacement quotes</h1>
<p class="sub">Roof replacement, roof repair, emergency tarping and inspections: get a free written quote from an independent roofing contractor serving {c}{near_sub}, for homes and commercial buildings. No obligation.</p>
<ul class="ticks"><li>Free inspection and written quote</li><li>No obligation to hire</li><li>One local roofer, not a flood of calls</li></ul>
<p class="qlink"><a href="/roof-quote-checker/">Already have a quote? Check if it&rsquo;s fair in 30 seconds &rarr;</a></p></div>
{form(f'Free roof quote in {c}', 'c')}</div></section>
<div class="wrap narrow prose">
<div class="callout quick"><b>Quick answer:</b> {quick}</div>
<p class="links jump"><a href="#replacement">Costs in {c}</a>{'<a href="#homes">Home ages</a>' if _cd else ''}{'<a href="#hail">Hail history</a>' if HAIL and HAIL["cities"].get(_hk(c, st)) else ''}{'<a href="#local">Local details</a>' if (CITYFACTS.get(f"{c}|{st}") or {}).get("notes") else ''}{'<a href="#permits">Permits</a>' if (CITYFACTS.get(f"{c}|{st}") or {}).get("facts") else ''}<a href="#faq">Questions</a></p>
<p><a href="/roof-cost-calculator/">Estimate what a new roof could cost with our free calculator &rarr;</a></p>
{winter_box_html(c, st)}{recent_storms_html(c, st)}
<h2>Roofing in {c}, {st}: what to know</h2><p>{r['local']}</p>{where_html(r)}
{local_notes_html(c, st)}
<h3>{c} roofing snapshot</h3>{table}
{housing_html(c, st, m['avg'])}<h2>What wears out roofs around {c}</h2><ul>{risks}</ul>{hail_history_html(c, st)}
{outlook_html(r, c, st, m, near)}
{permits_html(c, st)}{costs_html(r, c, st, sname, m, ac, cm, lvl, risk_phrase, lic1)}
<h2>Best roofing materials for {c}</h2><p>{mats}</p>
<h2>Best time to replace a roof in {c}</h2><p>{when_a}</p>
<p class="small">Bedrock Roof is a free referral service, not a roofing contractor. Roofers may pay us for introductions. <a href="/how-it-works/">How it works</a>.</p>

<h2>Helpful guides</h2><p class="links">{city_guides(r)}</p>
{f'<h2>Roofers in nearby cities</h2><p class="links">{near_html}</p>' if near_html else ''}
{f'<h2>More {sname} cities</h2><p class="links">{more_html}</p>' if more_html else ''}
<p class="small">Sources: GeoNames (population), K&ouml;ppen-Geiger (climate), U.S. Census (county). Updated <time datetime="@@MOD@@">@@MOD@@</time>.</p></div>
{faq_block(fq, f'{c} roofing questions')}{cta(f'Get a free roof quote in {c}')}"""
    city = {"@type": "City", "name": f"{c}, {sname}", "containedInPlace": {"@type": "State", "name": sname}}
    if r["lat"]: city["geo"] = {"@type": "GeoCoordinates", "latitude": round(r["lat"], 4), "longitude": round(r["lon"], 4)}
    sch = [dict(SVC, name=f"Free roofer referrals in {c}, {st}", areaServed=city), faq_schema(fq)]
    ttl = f"{c}, {st} Roofers: Free Roof Replacement & Repair Quotes"
    if len(ttl) > 62: ttl = f"{c}, {st} Roofers: Roof Replacement & Repair Quotes"
    if len(ttl) > 62: ttl = f"{c}, {st} Roofers: Replacement & Repair Quotes"
    return path, page(path, ttl,
        f"Free roof replacement, repair, emergency and inspection quotes from a local {c}, {st} roofer. New roof ~{usd(m['avg'])}, repair ~{usd(m['rep'])}. Homes and commercial, no obligation.",
        body, sch, [(sname, state_path(st)), (c, path)], og_img=P[cl['photo']])

NEIGHBORS = {
 "AL": "FL GA MS TN", "AK": "WA HI", "AZ": "CA NV UT NM CO", "AR": "LA MS TN MO OK TX", "CA": "OR NV AZ", "CO": "WY NE KS OK NM UT",
 "CT": "NY MA RI", "DE": "MD PA NJ", "DC": "MD VA", "FL": "GA AL", "GA": "FL AL TN NC SC", "HI": "CA AK", "ID": "WA OR NV UT WY MT",
 "IL": "WI IA MO KY IN", "IN": "IL MI OH KY", "IA": "MN WI IL MO NE SD", "KS": "NE MO OK CO", "KY": "IN OH WV VA TN MO IL",
 "LA": "TX AR MS", "ME": "NH MA", "MD": "PA DE VA WV DC", "MA": "NH VT NY CT RI", "MI": "OH IN WI", "MN": "ND SD IA WI",
 "MS": "LA AR TN AL", "MO": "IA IL KY TN AR OK KS NE", "MT": "ND SD WY ID", "NE": "SD IA MO KS CO WY", "NV": "CA OR ID UT AZ",
 "NH": "ME MA VT", "NJ": "NY PA DE", "NM": "AZ UT CO OK TX", "NY": "VT MA CT NJ PA", "NC": "VA TN GA SC", "ND": "MN SD MT",
 "OH": "PA WV KY IN MI", "OK": "KS MO AR TX NM CO", "OR": "WA ID NV CA", "PA": "NY NJ DE MD WV OH", "RI": "CT MA",
 "SC": "NC GA", "SD": "ND MN IA NE WY MT", "TN": "KY VA NC GA AL MS AR MO", "TX": "NM OK AR LA", "UT": "ID WY CO NM AZ NV",
 "VT": "NY NH MA", "VA": "MD DC NC TN KY WV", "WA": "ID OR", "WV": "OH PA MD VA KY", "WI": "MI MN IA IL", "WY": "MT SD NE CO UT ID",
}
HURRICANE_SEASON_ST = {"FL", "LA", "MS", "AL", "TX", "GA", "SC", "NC", "VA", "HI"}

def com_money(rpp):
    """Commercial single-ply (TPO/EPDM/PVC) $/sq ft, Roof Observations 2026 national averages, scaled by state price level."""
    f = rpp / 100; r = lambda x: round(x * f * 20) / 20
    d = dict(tlo=r(9.40), thi=r(15.40), rlo=r(4.15), rhi=r(6.45))
    d["b_lo"] = int(round(d["tlo"] * 10000 / 1000) * 1000); d["b_hi"] = int(round(d["thi"] * 10000 / 1000) * 1000)
    return d

def com_cost_html(c, sname, lvl, cm):
    return (f'<h3>Commercial roof cost in {c}</h3><p>A commercial single-ply roof (TPO, EPDM or PVC) in {c} runs roughly '
            f'<b>${cm["tlo"]:.2f} to ${cm["thi"]:.2f} per square foot</b> with tear-off and new code insulation, or about ${cm["rlo"]:.2f} to ${cm["rhi"]:.2f} '
            f'per square foot as a recover over a sound existing roof. For a 10,000-square-foot building that is about ${cm["b_lo"]:,} to ${cm["b_hi"]:,} for a full replacement. '
            f'These are 2026 national averages from <a href="https://roofobservations.com/single-ply-roof-cost-guide/" rel="nofollow noopener">Roof Observations</a> '
            f'adjusted for {sname}\'s price level ({lvl}); TPO usually lands at the low end and PVC at the high end, and a roof coating often costs less. '
            f'A free commercial roof inspection gives you a real number for your building.</p>')

def small_com_html(r, c, sname, lvl, cm):
    """Shorter commercial section for towns under 60,000 people, tuned to the town's climate."""
    fl = r["flags"]
    tip = next((SVC_FLAT[f] for f in fl if f in SVC_FLAT), "Ponding water near drains is the most common cause of flat roof leaks, so ask how each roofer would fix drainage.")
    d = census_for(r["n"], r["st"])
    apt = f" About {100 - d['own']}% of homes in {c} are rented, so apartment and HOA roofs are a big share of the work here." if d and d.get("own") is not None and d["own"] < 55 else ""
    return (f'<h2 id="commercial">Commercial roofing in {c}</h2><p>Own or manage a store, office, church, warehouse, apartments or an HOA in {c}? '
            f'We also connect property owners and managers with independent commercial roofers for TPO, EPDM, PVC and modified bitumen roofs, metal roofs and coatings.{apt} '
            f'A single-ply roof in {c} runs roughly <b>${cm["tlo"]:.2f} to ${cm["thi"]:.2f} per square foot</b> with tear-off and insulation, or ${cm["rlo"]:.2f} to ${cm["rhi"]:.2f} as a recover, '
            f'about ${cm["b_lo"]:,} to ${cm["b_hi"]:,} for a 10,000-square-foot building (2026 national averages adjusted for {sname}, {lvl}). '
            f'Choose "Commercial" or "Apts / HOA" on the form, or see <a href="/commercial-roofing/">commercial roofing costs and services</a>, '
            f'<a href="/commercial-roof-inspection/">commercial roof inspection</a> and <a href="/commercial-roof-repair-or-replace/">repair or replace</a>.</p>')

def price_level(rpp):
    if rpp >= 106: return "well above the national average"
    if rpp >= 102: return "a little above the national average"
    if rpp >= 98: return "close to the national average"
    if rpp >= 92: return "a little below the national average"
    return "well below the national average"

def state_guides(clim, st):
    urls = {"hail": ["/hail-damage-roof/", "/impact-resistant-shingles/"], "hurricane": ["/storm-damage/", "/wind-mitigation-inspection/"],
            "snow": ["/ice-dams/", "/roof-ventilation/"], "desert": ["/tile-roof/", "/roof-underlayment/"],
            "wildfire": ["/roofing-materials/", "/metal-roof-vs-shingles/"], "rain": ["/roof-algae-black-streaks/", "/roof-flashing/"],
            "humid": ["/roof-algae-black-streaks/", "/storm-damage/"]}.get(clim, [])
    urls += ["/roof-replacement-cost/", "/roof-insurance-claim/", "/choosing-a-roofer/", "/roofing-scams/", "/commercial-roofing/", "/old-roof-insurance/"]
    t = {u: t for u, t, _ in GUIDES}
    seen = []
    for u in urls:
        if u in t and u not in seen: seen.append(u)
    return "".join(f'<a href="{u}">{t[u]}</a>' for u in seen[:7])

STATE_EXTRA = {st: f'<p><b>Help paying for a new roof:</b> {STATES[st][0]} has a state roof grant program. See <a href="{guides11.help_path(st)}">roof replacement help and grants in {STATES[st][0]}</a>.</p>' for st in guides11.HELP_STATES}
STATE_EXTRA["TX"] = '<p>On the coast, wind and hail claims often go to TWIA instead of your homeowners insurer. See <a href="/twia-roof-claim/">TWIA roof claims</a> and <a href="/texas-fair-plan-roof-claim/">Texas FAIR Plan roof claims</a>.</p>'
STATE_EXTRA["FL"] += ' Insured with Citizens? See <a href="/citizens-roof-claim/">Citizens roof claims</a>.</p>'
STATE_EXTRA["FL"] = STATE_EXTRA["FL"].replace("</p> Insured", " Insured")
for _st in STATES:
    if _st not in STATE_EXTRA: STATE_EXTRA[_st] = '<p>Claim phone numbers and roof payout rules for the biggest insurers: <a href="/state-farm-roof-claim/">State Farm</a>, <a href="/allstate-roof-claim/">Allstate</a>, <a href="/usaa-roof-claim/">USAA</a>, <a href="/farmers-roof-claim/">Farmers</a> and <a href="/liberty-mutual-roof-claim/">Liberty Mutual</a>.</p>'
for _st in guides12.HAIL_CLAIM_STATES:
    STATE_EXTRA[_st] += f'<p><b>Hail damage?</b> See <a href="{guides12.hail_path(_st)}">hail damage roof claims in {STATES[_st][0]}</a>: state contractor rules, who to call and NOAA hail counts by city.</p>'

def state_page(st):
    sname, clim = STATES[st]; cl = CLIMATES[clim]; path = state_path(st)
    N = STATE_NOTES[st]; m = state_money(N["rpp"]); lvl = price_level(N["rpp"])
    cities = sorted([x for x in RECS if x["st"] == st], key=lambda x: -x["pop"])
    from collections import Counter
    fc = Counter(f for x in cities for f in x["flags"])
    top = [f for f, _ in fc.most_common(4)]
    rl = [citygen.RISK_TEXT[f] for f in top] or [x[0].upper() + x[1:] for x in cl["risks"]]
    short = [citygen.RISK_SHORT[f] for f in top][:3] or [x.split(" that ")[0].lower() for x in cl["risks"][:3]]
    risk_phrase = citygen.join(short)
    mshort = [citygen.MAT_SHORT[f] for f in top if f in citygen.MAT_SHORT][:2]
    risks = "".join(f"<li>{x}.</li>" for x in rl)
    lic1 = STATE_LICENSE[st].split(". ")[0].rstrip(".") + "."
    usd = lambda n: f"${n:,}"
    big = cities[:8]
    big_html = "".join(f'<li><a href="{city_path(x["n"], st)}">{x["n"]} roofers</a> <span class="mi">(pop. about {citygen.fmt_pop(x["pop"])})</span></li>' for x in big if x["pop"])
    rest = cities[8:]
    rest_html = "".join(f'<a class="chip" href="{city_path(x["n"], st)}">{x["n"]}</a>' for x in rest)
    nb = [s for s in NEIGHBORS.get(st, "").split() if s in STATES]
    nb_html = "".join(f'<a href="{state_path(s)}">Roofers in {STATES[s][0]}</a>' for s in nb)
    rows = [("Climate", cl["label"][0].upper() + cl["label"][1:]),
            ("Main roof risks", risk_phrase[0].upper() + risk_phrase[1:]),
            ("Typical new roof (estimate)", f"About {usd(m['avg'])}; most jobs roughly {usd(m['lo'])} to {usd(m['hi'])}"),
            ("Typical roof repair (estimate)", f"About {usd(m['rep'])}; most roughly {usd(m['rlo'])} to {usd(m['rhi'])}"),
            ("Overall price level", lvl[0].upper() + lvl[1:])]
    if st in HURRICANE_SEASON_ST: rows.append(("Hurricane season", "June 1 to November 30"))
    rows.append(("Roofer licensing", f'<a href="#license">See {sname} rules</a>'))
    if cities: rows.append(("City guides", f'<a href="#cities">{len(cities)} {sname} {"city" if len(cities) == 1 else "cities"}</a>'))
    table = '<table class="snap"><tbody>' + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows) + "</tbody></table>"
    quick = (f"The main roof risks in {sname} are {risk_phrase}"
             + (f", so roofers here often suggest {', as well as '.join(mshort)}." if mshort else ".")
             + f" A typical new roof in {sname} runs roughly {usd(m['avg'])} (our estimate; most jobs land between about {usd(m['lo'])} and {usd(m['hi'])}). {lic1} Compare at least two written quotes before you hire.")
    city_block = ""
    if cities:
        city_block = f'<h2 id="cities">Roofers by city in {sname}</h2>'
        if big_html: city_block += f"<p>Our local guides cover the biggest {sname} cities, each with local roof risks, materials, permits and a free quote form:</p><ul class=\"cols\">{big_html}</ul>"
        if rest_html: city_block += f'<h3>More {sname} cities</h3><p class="chips">{rest_html}</p>'
    fq = [
     (f"How much does a new roof cost in {sname}?", f"Our rough estimate for {sname} is about {usd(m['avg'])} for a typical home, with most jobs between about {usd(m['lo'])} and {usd(m['hi'])}. That's the national Angi average (about $9,500, reported by NerdWallet) adjusted for {sname}'s overall price level, which is {lvl}. Size, pitch, material, tear-off and local labor move the price most, so get a written quote."),
     (f"How much does roof repair cost in {sname}?", f"Most roof repairs in {sname} should land somewhere around {usd(m['rlo'])} to {usd(m['rhi'])}, about {usd(m['rep'])} on average by our estimate. Small fixes like a pipe boot or a few shingles cost less; storm damage or rotted decking costs more."),
     (f"What are the biggest roof risks in {sname}?", N["wx"]),
     (f"Does homeowners insurance cover roof damage in {sname}?", N["ins"]),
     (f"Do roofers need a license in {sname}?", STATE_LICENSE[st]),
     (f"When is the best time to replace a roof in {sname}?", N["when"]),
     (f"Can you help with commercial roofing in {sname}?", f"Yes. We connect business owners, property managers and HOAs across {sname} with independent commercial roofers for TPO, EPDM, PVC, modified bitumen, metal roofs and roof coatings. {N['com']}"),
     (f"Is Bedrock Roof a roofing contractor in {sname}?", f"No. Bedrock Roof is a free referral service. When you request a quote from anywhere in {sname}, we share it with an independent local roofer serving your ZIP code, who contacts you directly. There's no cost and no obligation."),
    ]
    body = f"""<section class="phero city">{pic(P[cl['photo']], f'Home in {sname}', 1600, 0.45, 'bg', lazy=False, sizes='100vw')}<div class="wrap hgrid"><div class="hcopy">
<p class="kick light"><a href="/roofers/">All states</a> &rsaquo; {sname}</p><h1>{sname} roofers: roof costs, storm risks and free quotes</h1>
<p class="sub">Get a free roof inspection and written quote from an independent roofing contractor anywhere in {sname}, for homes and commercial buildings. Free, no obligation.</p>
<ul class="ticks"><li>Free inspection and written quote</li><li>Homes, businesses, apartments and HOAs</li><li>One local roofer, not a flood of calls</li></ul>
<p class="qlink"><a href="#qcheck">Already have a quote? Get a free second opinion &rarr;</a><br><a href="/roof-quote-checker/">Or check if your quote is fair in 30 seconds &rarr;</a></p></div>
{form(f'Free roof quote in {sname}', 'st')}</div></section>
<div class="wrap narrow prose">
<div class="callout quick"><b>Quick answer:</b> {quick}</div>
<h2>{sname} roofing at a glance</h2>{table}
{city_block}
<p>Don't see your city? Homeowners and businesses anywhere in {sname} can <a href="/get-quotes/">request a free quote</a>. If we can't find a roofer serving your ZIP code, we'll tell you.</p>
<h2>How much does a new roof cost in {sname}?</h2><p>Nationally, Angi data reported by NerdWallet puts the average roof replacement near $9,500, with most jobs between about $5,800 and $46,000. {sname}'s overall price level is {lvl}, so a typical job here works out to roughly <b>{usd(m['avg'])}</b>, with most between about {usd(m['lo'])} and {usd(m['hi'])}. Roof repairs land around {usd(m['rlo'])} to {usd(m['rhi'])}, about {usd(m['rep'])} on average.</p>
<p>Need help paying? Our free <a href="/roof-help-finder/?s={st}">roof help finder</a> matches {sname} homeowners to grants, USDA repair loans, disaster aid and loans they may qualify for.</p>
<p>Treat these as starting points, not quotes. The size and pitch of the roof, the material, whether the old roof is torn off, decking repairs and local labor costs move the price most. <a href="/roof-cost-calculator/">Estimate your own roof with our free calculator &rarr;</a> or read the full <a href="/roof-replacement-cost/">roof replacement cost guide</a>.</p>
<h2>Weather and storm risks for {sname} roofs</h2><p>{N['wx']}</p><ul>{risks}</ul>
<h2>Best roofing materials for {sname}</h2><p>{cl['materials']}</p>
<div class="callout"><b>{sname} tip:</b> {cl['tip']}</div>
<h2>Roof insurance claims in {sname}</h2><p>{N['ins']}</p>{STATE_EXTRA.get(st, '')}<p>Whatever your policy, take dated photos of any damage, cover openings to prevent more damage, keep receipts, and get a written estimate before you call your insurer. Coverage is always your insurer's decision, and no roofer can promise a claim will be approved. See <a href="/roof-insurance-claim/">how a roof insurance claim works</a> and <a href="/roofing-scams/">how to spot storm-chaser scams</a>.</p>
<h2 id="license">Checking a roofer's license in {sname}</h2><p>{STATE_LICENSE[st]}</p><p>Ask every contractor for their license or registration number, proof of liability and workers' compensation insurance, and a written contract, and check them before you sign. Our <a href="/choosing-a-roofer/">roofer checklist</a> covers the rest.</p>
<h2>Best time to replace a roof in {sname}</h2><p>{N['when']}</p>
<h2 id="commercial">Commercial roofing in {sname}</h2><p>{N['com']}</p><p>We connect owners and managers of offices, retail, warehouses, churches, apartments and HOAs across {sname} with independent commercial roofers, from a single leak repair to a full tear-off. A roofer can tell you whether a coating, a repair or a replacement makes the most sense for your building. Choose "Commercial" or "Apts / HOA" on the form, or read our <a href="/commercial-roofing/">commercial roofing guide</a> and <a href="/commercial-roof-replacement-cost/">commercial roof costs</a>.</p>
<p class="small">Bedrock Roof is a free referral service, not a roofing contractor. Roofers may pay us for introductions. <a href="/how-it-works/">How it works</a>.</p>
</div><div class="wrap narrow inform">{QCHECK}</div><div class="wrap narrow prose">
<h2>Helpful guides for {sname} homeowners</h2><p class="links">{state_guides(clim, st)}</p>
{f'<h2>Neighboring states</h2><p class="links">{nb_html}</p>' if nb_html else ''}
<p class="small">Cost estimates scale national Angi survey figures (reported by NerdWallet) by the U.S. Bureau of Economic Analysis Regional Price Parities for {sname}, rounded. They are rough guides, not quotes. Updated <time datetime="@@MOD@@">@@MOD@@</time>.</p></div>
{faq_block(fq, f'{sname} roofing questions')}{cta(f'Get a free roof quote in {sname}')}"""
    sch = [dict(SVC, name=f"Free roofer referrals in {sname}", areaServed={"@type": "State", "name": sname}), faq_schema(fq)]
    if cities:
        sch.append({"@type": "ItemList", "name": f"Roofer guides for {sname} cities", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": f"Roofers in {x['n']}, {st}", "url": SITE + city_path(x["n"], st)} for i, x in enumerate(cities)]})
    return path, page(path, f"{sname} Roofers: Roof Costs, Storm Risks & Free Quotes",
        f"Roofing in {sname}: typical new roof about {usd(m['avg'])}, main risks ({risk_phrase}), licensing and insurance rules, plus free quotes from local roofers.",
        body, sch, [(sname, path)], og_img=P[cl['photo']])

def hub_page():
    rows = "".join(f'<div class="srow"><h3><a href="{state_path(st)}">{STATES[st][0]}</a></h3><p>' + " &middot; ".join(f'<a href="{city_path(x["n"], st)}">{x["n"]}</a>' for x in sorted([x for x in RECS if x["st"] == st], key=lambda x: -x["pop"])) + '</p></div>' for st in sorted(STATES, key=lambda k: STATES[k][0]))
    body = f"""<section class="phero"><div class="wrap narrow"><p class="kick">Find a roofer</p><h1>Roofers near you, by state and city</h1><p class="sub">Homeowners anywhere in the U.S. can <a href="/get-quotes/">request a free quote</a>. Or start with your state below.</p>{zipgo()}</div></section>
<div class="wrap narrow states">RECENTCITIES{rows}</div>{cta()}"""
    return "/roofers/", page("/roofers/", f"Find Roofers Near You by State and City | {BRAND}", "Find local roofers by state and city and get a free roof inspection and quote.", body, None, [("Find a roofer", "/roofers/")])

# ------------------------------------------------------------------ storm pages (from tools/storms.json, made by tools/storms.py)
import datetime as _dt
STORMS = json.load(open(os.path.join(ROOT, "tools", "storms.json"))) if os.path.exists(os.path.join(ROOT, "tools", "storms.json")) else []
STORM_SRC = "https://www.spc.noaa.gov/climo/reports/"

def hail_name(x):
    for lim, name in [(4.0, "softball size"), (3.0, "teacup size"), (2.75, "baseball size"), (2.5, "tennis ball size"), (2.0, "hen egg size"),
                      (1.75, "golf ball size"), (1.5, "ping pong ball size"), (1.25, "half dollar size"), (1.0, "quarter size")]:
        if x >= lim: return name
    return "smaller than a quarter"

def hail_effect(x):
    if x >= 2.0: return "Hail this large often causes widespread roof damage, including cracked and punctured shingles, broken tiles, dented metal and damaged skylights, vents and gutters."
    if x >= 1.5: return "Hail this size commonly bruises and cracks asphalt shingles and dents gutters, vents and metal flashing, even on newer roofs."
    if x >= 1.0: return "Hail around an inch can damage asphalt shingles, especially older ones, by knocking off granules and bruising the mat. The damage often isn't visible from the ground."
    return "Smaller hail rarely damages a roof on its own, but it's worth a look if it fell with high winds."

def nice_date(d):
    x = _dt.date.fromisoformat(d)
    return x.strftime("%B ") + str(x.day) + x.strftime(", %Y")

def storm_path(e): return f"/storms/{e['date']}-{slug(e['n'])}-{e['st'].lower()}/"

def storm_kind(e):
    if e["hail_max"] and e["wind_n"]: return "Hail and damaging winds"
    return "Hail" if e["hail_max"] else "Damaging winds"

def storm_page(e):
    c, st = e["n"], e["st"]; sname = STATES[st][0]; d = nice_date(e["date"]); path = storm_path(e)
    kind = storm_kind(e)
    facts = []
    if e["hail_max"]:
        facts.append(f"{e['hail_n']} preliminary hail report{'s' if e['hail_n'] != 1 else ''} within about 12 miles of {c}, with hail up to <b>{e['hail_max']:.2f} inches</b> ({hail_name(e['hail_max'])})")
    if e["wind_n"]:
        w = f", with gusts up to <b>{e['wind_max']} mph</b>" if e["wind_max"] else ""
        facts.append(f"{e['wind_n']} report{'s' if e['wind_n'] != 1 else ''} of damaging wind{w}")
    fact = " and ".join(facts)
    effect = hail_effect(e["hail_max"]) if e["hail_max"] else "Damaging winds can lift and tear off shingles, peel back flashing and drop trees and limbs onto roofs."
    places = "".join(f"<li>{html.escape(p)}</li>" for p in e["places"])
    rec = next((r for r in RECS if r["n"] == c and r["st"] == st), None)
    city_link = f'<a href="{city_path(c, st)}">Roofers near {c}, {st}</a>' if rec else f'<a href="{state_path(st)}">Roofers in {sname}</a>'
    body = f"""<section class="phero"><div class="wrap narrow"><p class="kick"><a href="/storms/">Storm reports</a> &rsaquo; {sname}</p>
<h1>{kind} near {c}, {st} on {d}: what to do about your roof</h1>
<p class="sub">Severe weather was reported around {c}. Here's what was reported, what it can do to a roof, and the steps to take now.</p><p class="meta">Published {d} &middot; Source: NOAA Storm Prediction Center</p></div></section>
<div class="wrap narrow prose">
<div class="callout quick"><b>Quick answer:</b> NOAA's Storm Prediction Center logged {fact} on the storm day of {d}. {effect} Check your roof from the ground, photograph any damage, and have a roofer inspect it before your insurer's deadline for reporting damage.</div>
<h2>What was reported</h2><p>Reports came from these locations near {c}:</p><ul>{places}</ul>
<p class="small">These are preliminary reports from trained spotters, emergency managers and the public, collected by the <a href="{STORM_SRC}" rel="nofollow noopener">NOAA Storm Prediction Center</a>. They can be revised, and storm damage can vary a lot from street to street.</p>
<h2>Signs your roof may be damaged</h2><ul><li>Dents in gutters, downspouts, vents, mailboxes or air-conditioning units.</li><li>Shingle granules collecting at downspouts.</li><li>Missing, cracked or lifted shingles, or pieces in the yard.</li><li>New water stains on ceilings or in the attic.</li></ul>
<p>Hail damage to shingles is often invisible from the ground. See <a href="/hail-damage-roof/">how to tell if hail damaged your roof</a>.</p>
<h2>What to do now</h2><ol><li>Stay off the roof. Watch for downed lines and limbs.</li><li>Take dated photos of damage, including dented metal and any leaks.</li><li>Cover openings or catch drips to prevent more damage, and keep receipts.</li><li>Check your policy's deductible and deadlines, and report damage promptly. See <a href="/roof-insurance-claim/">how to file a roof claim</a>.</li><li>Get a roofer to inspect and document the damage in writing.</li></ol>
<div class="callout"><b>Watch out for storm chasers.</b> After storms, out-of-town crews often go door to door. Don't sign anything on the spot, and never accept an offer to pay or waive your deductible. See <a href="/roofing-scams/">roofing scams and red flags</a>.</div>
<h2>Get a free inspection in {c}</h2><p>Bedrock Roof can connect you with an independent local roofer for a free inspection and written quote, for homes and commercial buildings. More about local roof risks and licensing: {city_link}.</p></div>
<div class="wrap narrow">{form(f'Free storm damage inspection in {c}', 's', 'home', 'storm')}</div>{cta()}"""
    sch = [{"@type": "Article", "headline": f"{kind} near {c}, {st} on {d}", "datePublished": e["date"], "dateModified": e["date"],
            "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path,
            "about": {"@type": "City", "name": f"{c}, {sname}"}}]
    title = f"{kind} in {c}, {st} ({_dt.date.fromisoformat(e['date']).strftime('%b')} {_dt.date.fromisoformat(e['date']).day}, {e['date'][:4]}): Roof Damage Checklist | {BRAND}"
    desc = f"{kind} reported near {c}, {sname} on {d}" + (f", hail up to {e['hail_max']:.2f} in." if e["hail_max"] else ".") + " What it can do to your roof, what to do now and how to get a free inspection."
    return path, page(path, title, desc, body, sch, [("Storm reports", "/storms/"), (f"{c} {d}", path)], og_img=P["roofsky"])

def storms_index():
    rows = "".join(f'<div class="srow"><h3><a href="{storm_path(e)}">{storm_kind(e)} near {e["n"]}, {e["st"]}</a></h3><p>{nice_date(e["date"])}'
                   + (f' &middot; hail up to {e["hail_max"]:.2f} in.' if e["hail_max"] else "") + (f' &middot; wind gusts to {e["wind_max"]} mph' if e["wind_max"] else "") + "</p></div>" for e in STORMS[:300])
    empty = "<p>No recent severe hail or wind reports near the cities we cover. Check back after the next storm.</p>"
    body = f"""<section class="phero"><div class="wrap narrow"><p class="kick">Storm reports</p><h1>Recent hail and wind storms by city</h1>
<p class="sub">Severe hail and wind reports near U.S. cities, from NOAA's Storm Prediction Center, with what to do about your roof.</p></div></section>
<div class="wrap narrow states">{rows or empty}<p class="small">Source: preliminary storm reports from the <a href="{STORM_SRC}" rel="nofollow noopener">NOAA Storm Prediction Center</a>. Updated daily.</p>{winter_index_html()}</div>
<div class="wrap narrow inform">{form("Storm hit your roof? Get a free inspection", "a", "home", "storm")}</div>{cta()}"""
    return "/storms/", page("/storms/", f"Recent Hail and Wind Storms by City | {BRAND}", "Recent severe hail and wind reports near U.S. cities, with roof damage checklists and free inspections.", body, None, [("Storm reports", "/storms/")])

def recent_storms_html(c, st, days=120):
    today = _dt.date.today()
    ev = [e for e in STORMS if e["n"] == c and e["st"] == st and (today - _dt.date.fromisoformat(e["date"])).days <= days]
    if not ev: return ""
    items = "".join(f'<li><a href="{storm_path(e)}">{storm_kind(e)} on {nice_date(e["date"])}</a>' + (f' (hail up to {e["hail_max"]:.2f} in.)' if e["hail_max"] else "") + "</li>" for e in ev[:5])
    return f'<div class="callout"><b>Recent severe weather near {c}:</b><ul>{items}</ul></div>'

# ------------------------------------------------------------------ winter weather warning pages (tools/winter.json, made by tools/winter.py in Actions)
_WP = os.path.join(ROOT, "tools", "winter.json")
WINTER = json.load(open(_WP)) if os.path.exists(_WP) else []
NWS_SRC = "https://www.weather.gov/"
NOW_UTC = _dt.datetime.now(_dt.timezone.utc)

def _wts(s): return _dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
def winter_active(r): return _wts(r["end"]) > NOW_UTC
def winter_path(r): return f"/storms/{r['slug']}/"
_POP = {(x["n"], x["st"]): x.get("pop") or 0 for x in RECS}
def winter_cities(r):
    """The region's cities that have a page here, biggest first."""
    return sorted(((n, st) for n, st in r["cities"] if (n, st) in _POP), key=lambda k: -_POP[k])
def winter_time(s):
    t = _wts(s); h = t.strftime("%I").lstrip("0") or "12"
    return t.strftime("%a, %b ") + str(t.day) + f" at {h}:{t.strftime('%M %p')} (local)"

W_PREP = {
 "Winter Storm Warning": ("heavy snow and ice", "Heavy, wet snow adds weight to a roof, and melting snow refreezes at cold eaves into ice dams that push water under shingles."),
 "Ice Storm Warning": ("ice accumulation", "Ice coats roofs, gutters and trees. The extra weight brings down limbs onto roofs and can pull gutters loose, and meltwater backs up behind ice at the eaves."),
 "Blizzard Warning": ("blowing snow and strong wind", "Wind-driven snow can sift into attics through vents and lifted shingles, and drifts pile extra weight on lower roofs and the downwind side."),
 "High Wind Warning": ("damaging wind", "Strong gusts can lift and tear off shingles, peel back flashing and ridge caps, and drop trees and limbs onto roofs."),
}

# After the storm (2026-12-29): once the warning ends the page leads with checking damage and a button to /ask/?src=storm (leads
# "bedrock-storm"), shows what the NWS office reported in those counties (r["reports"], tools/winter.py), and puts prep last.
# Clarity: tag winter_alert=page_after, events winter_after_view, winter_after_ask_click (button), winter_after_town_click.
def winter_place(p):
    p = re.sub(r" Internati$", " International Airport", p)   # NWS cuts names at 24 characters
    m = re.match(r"(\d+) ([NSEW]{1,3}) (.+)$", p)
    return html.escape(f"{m.group(1)} mi {m.group(2)} of {m.group(3)}" if m else p)

W_ROOF = re.compile(r"\b(roof\w*|shingles?|siding|home|homes|house|houses|building|buildings)\b", re.I)
W_SKIP = re.compile(r"\b(injur\w*|fatal\w*|killed|died|death|dead|trapped)\b|\b\d+\s+(\w+\s+){1,3}(st|street|ave|avenue|rd|road|dr|drive|ln|lane|ct|court|blvd|way|pl|place)\b", re.I)

def winter_measured(r):
    rep = r.get("reports") or []
    if not rep: return ""
    src = {}
    def cite(x):
        u = x.get("src") or ""
        return f' <a href="{html.escape(u)}" rel="nofollow noopener">[{src.setdefault(u, len(src) + 1)}]</a>' if u else ""
    def when(x): t = _dt.datetime.fromisoformat(x["t"]); return f"{t.strftime('%b')} {t.day}, {t.strftime('%I:%M %p').lstrip('0')}"
    out = ""
    for k, head, fmt in (("gust", "Strongest gust reported", lambda x: f"{x['v']:.0f} mph" + (" (estimated)" if x.get("est") else "")), ("snow", "Most snow reported", lambda x: f"{x['v']:g} in.")):
        top = {}
        for x in rep:
            if x["k"] == k and ((x["c"], x["s"]) not in top or x["v"] > top[(x["c"], x["s"])]["v"]): top[(x["c"], x["s"])] = x
        if not top: continue
        rows = "".join(f'<tr><td>{html.escape(c)}, {st}</td><td><b>{fmt(x)}</b></td><td>{winter_place(x["p"])}, {when(x)}{cite(x)}</td></tr>'
                       for (c, st), x in sorted(top.items(), key=lambda z: -z[1]["v"])[:20])
        out += f"<table><thead><tr><th>County</th><th>{head}</th><th>Where and when</th></tr></thead><tbody>{rows}</tbody></table>"
    dmg = [x for x in rep if x["k"] == "damage"]
    if dmg:
        out += f'<p>The office also logged {len(dmg)} report{"s" if len(dmg) != 1 else ""} of wind damage in these counties, such as fallen trees or downed wires.'
        q = [x for x in dmg if W_ROOF.search(x["x"]) and not W_SKIP.search(x["x"])][:6]
        if q:
            def say(x): t = re.sub(r"^Corrects previous report[^.]*\.\s*", "", x["x"]); return html.escape(t[:1].upper() + t[1:])
            out += " Reports that mention a home, building or roof:</p><ul>" + "".join(f'<li>{winter_place(x["p"])}, {x["s"]}: &ldquo;{say(x)}&rdquo;{cite(x)}</li>' for x in q) + "</ul>"
        else: out += "</p>"
    if not out: return ""
    return (f'<h2 id="measured">What was measured</h2><p>These are preliminary reports from the National Weather Service office in {html.escape(r["office"])}, for the counties in the warning.</p>{out}'
            '<p class="small">A report from your county does not mean your roof was damaged, and no report does not mean it is fine. Conditions change from street to street. '
            "Numbers in brackets link to a copy of the official National Weather Service text in Iowa State University's archive.</p>")

W_AFTER = {
 "High Wind Warning": "Strong gusts can lift or tear off shingles, peel back flashing and ridge caps, and drop limbs on a roof. A lifted shingle can settle back down and still leak in the next rain.",
 "Blizzard Warning": "Wind-driven snow can get into attics through vents and lifted shingles, and drifts leave extra weight on lower roofs. Leaks often show up when it melts.",
 "Ice Storm Warning": "Ice brings down limbs, pulls gutters loose and backs meltwater up under shingles at the eaves. Leaks often show up during the thaw.",
 "Winter Storm Warning": "Melting snow refreezes at cold eaves into ice dams that push water under shingles, so leaks often show up days after the storm.",
}
W_JS = """<script>addEventListener('DOMContentLoaded',function(){var c=window.RTcl;if(!c)return;c('set','winter_alert','page_after');c('event','winter_after_view');
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-after]');if(a)c('event','winter_after_'+a.getAttribute('data-after')+'_click')})})</script>"""

def winter_after_page(r):
    """(description, body) of a warning page once the warning is over."""
    ev = r["event"]; wind = ev == "High Wind Warning"; cs = winter_cities(r); sts = sorted({st for _, st in cs})
    sn = " and ".join(STATES[s][0] for s in sts[:3]) + (" and nearby states" if len(sts) > 3 else "")
    lead3 = ", ".join(n for n, _ in cs[:3]); kind = ev.replace(" Warning", "").lower(); d = nice_date(r["start"][:10])
    ask = "/ask/?src=storm&amp;k=storm"
    newer = next((x for x in WINTER_PAGES if winter_active(x) and x["slug"] != r["slug"] and len({tuple(k) for k in x["cities"]} & {tuple(k) for k in r["cities"]}) >= 3), None)
    status = f'<div class="callout"><b>This warning has ended.</b> It ran until {winter_time(r["end"])}.' + (
        f' A newer one covers part of this area: <a href="{winter_path(newer)}">{newer["event"]}</a>, until {winter_time(newer["end"])}.' if newer else "") + "</div>"
    towns = "".join(f'<li><a href="{ask}&amp;c={slug(n)}-{st.lower()}" rel="nofollow" data-after="town">{n}, {st}</a> <span class="small">(<a href="{city_path(n, st)}">local roof info</a>)</span></li>' for n, st in cs[:60])
    more = f'<p class="small">Plus {len(cs) - 60} more cities in the warning area. Any U.S. town works: <a href="{ask}" rel="nofollow" data-after="ask">start here</a>.</p>' if len(cs) > 60 else ""
    if wind:
        steps = ("<li><b>Stay off the roof.</b> Keep away from downed wires and hanging limbs.</li>"
                 "<li><b>Walk around the house and look up.</b> Look for missing, creased or lifted shingles, bent flashing or ridge caps, loose gutters, and shingle pieces in the yard. See <a href=\"/wind-damage-roof/\">what wind damage looks like</a>.</li>"
                 "<li><b>Look inside.</b> Check ceilings and the attic for new stains, drips or daylight. See <a href=\"/roof-leak/\">what to do about a roof leak</a>.</li>")
        prep = ("<li>Clear gutters and downspouts.</li><li>Have loose shingles, lifted flashing and sagging gutters fixed.</li><li>Trim limbs that hang over the roof.</li>"
                "<li>Take dated photos of the roof and ceilings, so you can show what changed later.</li>")
    else:
        steps = ("<li><b>Stay off the roof.</b> Snow and ice hide the edges and make it slick.</li>"
                 "<li><b>Look up from the ground.</b> Look for missing or lifted shingles, bent flashing, sagging gutters, fallen limbs, and long icicles at the eaves (a sign of an <a href=\"/ice-dams/\">ice dam</a>).</li>"
                 "<li><b>Look inside, and look again as it thaws.</b> Check ceilings near outside walls and the attic for stains or drips. See <a href=\"/roof-leak-after-snow/\">roof leaking after snow</a>.</li>"
                 "<li><b>Heavy snow still up there?</b> Read <a href=\"/snow-on-roof/\">how much snow a roof can hold</a> before anyone climbs up. For ice, see <a href=\"/ice-storm-roof-damage/\">ice storm roof damage</a>.</li>")
        prep = ("<li>Clear gutters and downspouts so meltwater can drain instead of freezing at the eaves.</li><li>Have loose shingles, lifted flashing and sagging gutters fixed.</li>"
                "<li>Trim limbs that hang over the roof.</li><li>Take dated photos of the roof and ceilings, so you can show what changed later.</li>")
    hl = f'<p>The National Weather Service headline: &ldquo;{html.escape(r["headline"])}&rdquo;</p>' if r.get("headline") else ""
    counties = html.escape("; ".join(r["counties"][:40])) + (" and more" if len(r["counties"]) > 40 else "")
    note = html.escape(f"Winter alert: {ev}")[:45]
    f = form(f"Free roof check after the {kind}", "w", "home", "storm").replace("data-clarity-mask=\"true\">", f'data-clarity-mask="true"><input type="hidden" name="ref" value="{note}">', 1)
    body = f"""<section class="phero" data-winter-page><div class="wrap narrow"><p class="kick"><a href="/storms/">Storm reports</a> &rsaquo; {'High wind' if wind else 'Winter weather'}</p>
<h1>After the {ev} for {lead3} and nearby: check your roof</h1>
<p class="sub">The warning covered {len(cs)} cities we serve in {sn}. Here's how to check your roof now, and how to get a local roofer to look at it, free.</p>
<p><a class="btn lg" href="{ask}" rel="nofollow" data-after="ask">Get a free roof check</a></p><p class="meta">{d} &middot; Source: National Weather Service</p></div></section>
<div class="wrap narrow prose">
{status}
<div class="callout quick"><b>Quick answer:</b> {W_AFTER.get(ev, "")} Look at the roof from the ground, photograph anything that changed, cover openings, and have a roofer check it before the next round of weather.</div>
<h2>What to do now</h2><ol>{steps}<li><b>Take dated photos</b> of any damage, inside and out, before anything is moved or repaired.</li><li><b>Stop water getting in.</b> See <a href="/emergency-roof-tarp/">emergency roof tarping</a>, and keep receipts for your insurer.</li><li><b>Report damage to your insurer promptly.</b> See <a href="/roof-insurance-claim/">how to file a roof claim</a>, or use the free <a href="/roof-insurance-claim-letter/">claim letter tool</a>.</li></ol>
{winter_measured(r)}
<h2>Get help in your town</h2><p>Tap your town to send a short request to one independent local roofer. It's free, for homes and commercial buildings, with no obligation.</p><ul class="cols">{towns}</ul>{more}
<div class="callout"><b>Watch out for storm chasers.</b> After big storms, out-of-town crews go door to door. Don't sign anything on the spot, and never accept an offer to pay or waive your deductible. See <a href="/roofing-scams/">roofing scams and red flags</a>.</div>
<h2>What the National Weather Service issued</h2><p><b>{ev}</b> from NWS {html.escape(r['office'])}, starting {winter_time(r['start'])} and running until {winter_time(r['end'])}.</p>{hl}
<p><b>Counties and zones in the warning:</b> {counties}.</p>
<p class="small">Times and areas come from the National Weather Service alert feed. For current weather, see <a href="{NWS_SRC}" rel="nofollow noopener">weather.gov</a>.</p>
<h2>Before the next storm</h2><ul>{prep}</ul></div>
<div class="wrap narrow">{f}</div>{cta()}{W_JS}"""
    desc = f"After the {ev} from NWS {r['office']} for {lead3} and {max(len(cs) - 3, 0)} more cities, {d}: how to check your roof, what was reported, and a free roof check."
    return desc, body

def winter_page(r):
    ev = r["event"]; path = winter_path(r); short, how = W_PREP.get(ev, ("severe winter weather", ""))
    cs = winter_cities(r)
    sts = sorted({st for _, st in cs}); sn = " and ".join(STATES[s][0] for s in sts[:3]) + (" and nearby states" if len(sts) > 3 else "")
    lead3 = ", ".join(n for n, _ in cs[:3])
    d = nice_date(r["start"][:10]); live = winter_active(r)
    links = "".join(f'<li><a href="{city_path(n, st)}">Roofers in {n}, {st}</a></li>' for n, st in cs[:60])
    more = f"<p class=\"small\">Plus {len(cs) - 60} more cities in the warning area.</p>" if len(cs) > 60 else ""
    status = f'<div class="callout"><b>In effect until {winter_time(r["end"])}.</b> Check <a href="{NWS_SRC}" rel="nofollow noopener">weather.gov</a> for the latest; warnings are often extended or changed.</div>'
    wind = ev == "High Wind Warning"
    gutters = "Clear gutters and downspouts." if wind else "Clear gutters and downspouts so meltwater can drain instead of freezing at the eaves."
    limbs = "wind brings" if wind else "ice and wind bring"
    after1 = ("<li>Stay off the roof, and keep away from downed wires.</li><li>From the ground, look for missing or lifted shingles, bent flashing, sagging gutters and fallen limbs. See <a href=\"/wind-damage-roof/\">wind damage to a roof</a>.</li><li>Inside, check ceilings and the attic for new stains or drips. See <a href=\"/roof-leak/\">what to do about a roof leak</a>.</li>" if wind else
              "<li>Stay off the roof. Snow and ice hide the edges and make it slick.</li><li>From the ground, look for missing or lifted shingles, bent flashing, sagging gutters, fallen limbs and long icicles at the eaves (a sign of an <a href=\"/ice-dams/\">ice dam</a>).</li><li>Inside, check ceilings near outside walls and the attic for new stains or drips. See <a href=\"/roof-leak-after-snow/\">roof leaking after snow</a>.</li><li>If the roof is loaded with heavy snow, read <a href=\"/snow-on-roof/\">how much snow a roof can hold</a> before anyone climbs up.</li><li>Ice damage: see <a href=\"/ice-storm-roof-damage/\">ice storm roof damage</a>. Wind damage: see <a href=\"/wind-damage-roof/\">wind damage to a roof</a>.</li>")
    hl = f'<p>The National Weather Service headline: &ldquo;{html.escape(r["headline"])}&rdquo;</p>' if r.get("headline") else ""
    counties = html.escape("; ".join(r["counties"][:40])) + (" and more" if len(r["counties"]) > 40 else "")
    note = html.escape(f"Winter alert: {ev}")[:45]
    f = form(f"Free roof check after the {ev.replace(' Warning', '').lower()}", "w", "home", "storm").replace("data-clarity-mask=\"true\">", f'data-clarity-mask="true"><input type="hidden" name="ref" value="{note}">', 1)
    body = f"""<section class="phero" data-winter-page><div class="wrap narrow"><p class="kick"><a href="/storms/">Storm reports</a> &rsaquo; Winter weather</p>
<h1>{ev} for {lead3} and nearby: protect your roof</h1>
<p class="sub">The National Weather Service office in {html.escape(r['office'])} issued a {ev} covering {len(cs)} cities we serve in {sn}. Here's what it means for your roof, before and after.</p><p class="meta">Starts {winter_time(r['start'])} &middot; Source: National Weather Service</p></div></section>
<div class="wrap narrow prose">
<div class="callout quick"><b>Quick answer:</b> A {ev} means {short} is expected. {how} Before it hits, clear gutters and downspouts and move what you can away from big limbs. After it passes, look at the roof from the ground, photograph any damage, and get openings tarped before the next round of weather.</div>
{status}
<h2>What the National Weather Service issued</h2><p><b>{ev}</b> from NWS {html.escape(r['office'])}, starting {winter_time(r['start'])} and running until {winter_time(r['end'])}.</p>{hl}
<p><b>Counties and zones in the warning:</b> {counties}.</p>
<p class="small">Times and areas come from the National Weather Service alert feed and can change. Always follow your local NWS office and emergency managers for safety instructions.</p>
<h2>Before the storm: roof prep</h2><ul><li>{gutters}</li><li>Look for loose shingles, lifted flashing or a sagging gutter from the ground, and have them fixed now if a roofer can get there in time.</li><li>Trim or note limbs hanging over the roof; {limbs} them down first.</li><li>Keep a tarp, buckets and towels where you can reach them, and know where your water shutoff is.</li><li>Take dated photos of the roof and ceilings now, so you can show what changed later.</li></ul>
<h2>After the storm: what to check</h2><ol>{after1}<li>Cover any opening that lets water in. See <a href="/emergency-roof-tarp/">emergency roof tarping</a>, and keep receipts for your insurer.</li><li>Report damage to your insurer promptly. See <a href="/roof-insurance-claim/">how to file a roof claim</a>.</li></ol>
<div class="callout"><b>Watch out for storm chasers.</b> After big storms, out-of-town crews go door to door. Don't sign anything on the spot, and never accept an offer to pay or waive your deductible. See <a href="/roofing-scams/">roofing scams and red flags</a>.</div>
<h2>Cities in the warning area</h2><ul class="cols">{links}</ul>{more}
<h2>Get a free roof check</h2><p>Bedrock Roof can connect you with one independent local roofer for a free inspection and written quote after the storm, for homes and commercial buildings. No obligation.</p></div>
<div class="wrap narrow">{f}</div>{cta()}"""
    sch = [{"@type": "Article", "headline": f"{ev} for {lead3} and nearby", "datePublished": r["start"][:10], "dateModified": r["end"][:10],
            "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": SITE + path,
            "spatialCoverage": [{"@type": "City", "name": f"{n}, {STATES[st][0]}"} for n, st in cs[:20]]}]
    m0 = _wts(r["start"])
    title = f"{ev}: {lead3} ({m0.strftime('%b')} {m0.day}, {m0.year}) Roof Prep & Damage Checklist | {BRAND}"
    desc = f"{ev} from NWS {r['office']} for {lead3} and {max(len(cs) - 3, 0)} more cities, {d}. Roof prep before the storm, what to check after, and a free roof check."
    if not live: desc, body = winter_after_page(r)
    return path, page(path, title, desc, body, sch, [("Storm reports", "/storms/"), (f"{ev} {d}", path)], og_img=P["roofsky"])

WINTER_PAGES = [r for r in WINTER if len(winter_cities(r)) >= 3]

def winter_box_html(c, st):
    act = [r for r in WINTER_PAGES if winter_active(r) and [c, st] in r["cities"]]
    if not act: return ""
    _seen = set(); act = [r for r in act if not ((r["event"], r["end"]) in _seen or _seen.add((r["event"], r["end"])))]  # same warning from several zones: list once
    items = "".join(f'<li><a href="{winter_path(r)}" data-winter-link>{r["event"]}</a> until {winter_time(r["end"])}: roof prep and after-storm checklist</li>' for r in act[:3])
    return (f'<div class="callout winter" data-winter-box><b>Active winter weather near {c}</b> (National Weather Service):<ul>{items}</ul>'
            f'<a href="#quote" data-winter-link>Get a free roof check after the storm &rarr;</a></div>')

def winter_index_html():
    if not WINTER_PAGES: return ""
    rows = "".join(f'<div class="srow"><h3><a href="{winter_path(r)}">{r["event"]}: {", ".join(n for n, _ in winter_cities(r)[:3])} and nearby</a></h3><p>NWS {html.escape(r["office"])} &middot; {nice_date(r["start"][:10])}'
                   + (" &middot; <b>in effect</b>" if winter_active(r) else " &middot; ended") + "</p></div>" for r in WINTER_PAGES[:100])
    return f'<h2>Winter storm, ice, blizzard and high wind warnings</h2>{rows}<p class="small">Source: <a href="{NWS_SRC}" rel="nofollow noopener">National Weather Service</a> warnings covering 3 or more cities we serve. Checked several times a day.</p>'

# ------------------------------------------------------------------ 10-year hail history (tools/hailstats.json, made by tools/hailstats.py in Actions)
_HP = os.path.join(ROOT, "tools", "hailstats.json")
HAIL = json.load(open(_HP)) if os.path.exists(_HP) else None
HAIL_SRC = "https://www.spc.noaa.gov/wcm/#data"
HAIL_PATH = "/hail-risk-by-city/"

def _hk(c, st): return f"{slug(c)}|{st}"

def _hail_rank():
    if not HAIL: return {}, {}
    keys = [(_hk(r["n"], r["st"]), r) for r in RECS if _hk(r["n"], r["st"]) in HAIL["cities"]]
    nat = sorted(keys, key=lambda kr: -HAIL["cities"][kr[0]]["h1"])
    rank = {k: i + 1 for i, (k, _) in enumerate(nat)}
    srank = {}
    for st in STATES:
        lst = sorted([k for k, r in keys if r["st"] == st], key=lambda k: -HAIL["cities"][k]["h1"])
        for i, k in enumerate(lst): srank[k] = (i + 1, len(lst))
    return rank, srank
HAIL_RANK, HAIL_SRANK = _hail_rank()

def hail_history_html(c, st):
    if not HAIL: return ""
    k = _hk(c, st); d = HAIL["cities"].get(k)
    if d is None: return ""
    yrs = f'{HAIL["first"]}&ndash;{HAIL["last"]}'; rad = HAIL["radius_mi"]
    sr, sn = HAIL_SRANK.get(k, (0, 0))
    if d["h1"] == 0:
        lead = _pick(c, st, "hl0", [f"NOAA's storm database has no reports of hail an inch or larger within {rad} miles of {c} from {yrs}.",
                                    f"Damaging hail is rare here: from {yrs}, NOAA recorded no hail an inch or larger within {rad} miles of {c}."])
    else:
        _ny = HAIL['last'] - HAIL['first'] + 1; _hp = _pct("h1", d["h1"])
        _big = f", including <b>{d['h2']} of hail 2 inches or larger</b>" if d["h2"] else ""
        if _hp >= 60:
            lead = _pick(c, st, "hl", [
                f"{c} is in real hail country. From {yrs}, the NOAA Storm Prediction Center logged <b>{d['h1']} reports of hail an inch or larger</b> within {rad} miles{_big}, and stones reached {d['hmax']:.2f} inches ({hail_name(d['hmax'])}). Severe hail fell in {d['yrs']} of the {_ny} years.",
                f"Severe hail showed up near {c} in {d['yrs']} of the {_ny} years from {yrs}: NOAA's Storm Prediction Center has <b>{d['h1']} reports of inch-plus hail</b> within {rad} miles{_big}, topping out at {d['hmax']:.2f} inches ({hail_name(d['hmax'])}).",
                f"The biggest stone NOAA logged within {rad} miles of {c} from {yrs} was {d['hmax']:.2f} inches ({hail_name(d['hmax'])}), one of <b>{d['h1']} reports of hail an inch or larger</b>{_big}. Hail that size was reported in {d['yrs']} of {_ny} years."])
        elif d["h1"] <= 10:
            lead = _pick(c, st, "hl", [
                f"Hail damage is occasional rather than routine around {c}: NOAA's Storm Prediction Center logged {d['h1']} reports of hail an inch or larger within {rad} miles from {yrs}, the largest {d['hmax']:.2f} inches ({hail_name(d['hmax'])}).",
                f"From {yrs}, NOAA has just {d['h1']} reports of inch-plus hail within {rad} miles of {c}, in {d['yrs']} of {_ny} years. The largest was {d['hmax']:.2f} inches ({hail_name(d['hmax'])})."])
        else:
            lead = _pick(c, st, "hl", [
                f"From {yrs}, the NOAA Storm Prediction Center logged <b>{d['h1']} reports of hail an inch or larger</b> within {rad} miles of {c}{_big}. The largest was {d['hmax']:.2f} inches ({hail_name(d['hmax'])}). Severe hail was reported in {d['yrs']} of those {_ny} years.",
                f"Severe hail reached the {c} area in {d['yrs']} of the {_ny} years from {yrs}, with <b>{d['h1']} NOAA reports of inch-plus stones</b> within {rad} miles{_big}; the biggest measured {d['hmax']:.2f} inches ({hail_name(d['hmax'])}).",
                f"NOAA storm reports put {d['h1']} hail events of an inch or more within {rad} miles of {c} from {yrs}{_big.replace('<b>', '').replace('</b>', '')}. Stones topped out at {d['hmax']:.2f} inches ({hail_name(d['hmax'])})."])
    _g = f"{round(d['wmax'] * 1.151)} mph" if d.get("wmax") else ""
    wind = (_pick(c, st, "wd", [
        f" The same database has {d['w']} reports of damaging wind (58 mph or more) nearby" + (f", with gusts measured or estimated up to {_g}." if _g else "."),
        f" Wind matters too: {d['w']} reports of 58 mph-plus gusts nearby" + (f", the strongest about {_g}." if _g else "."),
        f" Over the same years there were {d['w']} damaging-wind reports (58 mph or stronger) within {rad} miles" + (f", peaking near {_g}." if _g else ".")])) if d["w"] else ""
    rank = _pick(c, st, "rk", [f" That ranks {c} <b>#{sr} of {sn}</b> {STATES[st][0]} cities on our site for severe hail reports.",
                               f" Among the {sn} {STATES[st][0]} cities we cover, {c} is <b>#{sr}</b> for severe hail reports.",
                               f" ({STATES[st][0]} rank on our site: <b>{sr} of {sn}</b> cities for severe hail.)"]) if sr and sn > 1 and d["h1"] else ""
    tip = (" See <a href=\"/hail-damage-roof/\">what roof hail damage looks like</a>." if d["h1"] else "") + (f" If a storm hits {c}, here's <a href=\"/storm-damage/\">what to do about roof storm damage</a>." if d["w"] else "") + (f" Filing a hail claim? Read <a href=\"{guides12.hail_path(st)}\">{STATES[st][0]} hail roof claim rules and contacts</a>." if d["h1"] and st in guides12.HAIL_CLAIM_STATES else "")
    return (f'<h2 id="hail">Hail and wind history near {c}</h2><p>{lead}{wind}{rank}{tip}</p>'
            f'<p class="small">Source: <a href="{HAIL_SRC}" rel="nofollow noopener">NOAA Storm Prediction Center severe weather database</a>. '
            f'<a href="{HAIL_PATH}">Compare cities &rarr;</a></p>')

def hail_rank_page():
    yrs = f'{HAIL["first"]}&ndash;{HAIL["last"]}'; rad = HAIL["radius_mi"]
    keyed = [(r, HAIL["cities"][_hk(r["n"], r["st"])]) for r in RECS if _hk(r["n"], r["st"]) in HAIL["cities"]]
    top = sorted(keyed, key=lambda x: (-x[1]["h1"], -x[1]["h2"]))[:100]
    big = sorted(keyed, key=lambda x: (-x[1]["h2"], -x[1]["h1"]))[:25]
    rows = "".join(f'<tr><td>{i}</td><td><a href="{city_path(r["n"], r["st"])}">{r["n"]}, {r["st"]}</a></td><td>{d["h1"]}</td><td>{d["h2"]}</td><td>{d["hmax"]:.2f}"</td></tr>' for i, (r, d) in enumerate(top, 1))
    brows = "".join(f'<tr><td><a href="{city_path(r["n"], r["st"])}">{r["n"]}, {r["st"]}</a></td><td>{d["h2"]}</td><td>{d["hmax"]:.2f}"</td></tr>' for r, d in big if d["h2"])
    sts = sorted(((st, v) for st, v in HAIL["states"].items() if st in STATES), key=lambda x: -x[1]["h1"])
    srows = "".join(f'<tr><td>{i}</td><td><a href="{state_path(st)}">{STATES[st][0]}</a></td><td>{v["h1"]:,}</td><td>{v["h2"]:,}</td><td>{v["w"]:,}</td></tr>' for i, (st, v) in enumerate(sts, 1))
    t1, (r1, d1) = top[0], top[0]
    s1 = STATES[sts[0][0]][0] if sts else ""
    quick = (f"From {yrs}, {r1['n']}, {r1['st']} had the most severe hail reports of the {len(keyed)} U.S. cities we cover, with {d1['h1']} reports of hail an inch or larger within {rad} miles. "
             f"{s1} had the most severe hail reports of any state. Counts come from the NOAA Storm Prediction Center's official severe weather database.")
    body = f"""<section class="phero"><div class="wrap narrow"><p class="kick">Data</p><h1>Hail risk by city: {yrs} severe hail reports</h1><p class="sub">Which U.S. cities get the most damaging hail? Ten years of official NOAA storm reports for {len(keyed)} cities, ranked.</p></div></section>
<div class="wrap narrow prose">
<div class="callout quick"><b>Quick answer:</b> {quick}</div>
<h2>Top 100 cities for severe hail ({yrs})</h2>
<p>Reports of hail 1 inch (quarter size) or larger within {rad} miles of each city's center. One inch is the National Weather Service's severe hail threshold and roughly where shingle damage starts.</p>
<table><thead><tr><th>#</th><th>City</th><th>Hail 1"+ reports</th><th>Hail 2"+ reports</th><th>Largest</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Cities with the most giant hail (2 inches or larger)</h2>
<p>Hail 2 inches and up (hen egg size or bigger) often damages even newer roofs, including tile, metal and skylights.</p>
<table><thead><tr><th>City</th><th>Hail 2"+ reports</th><th>Largest</th></tr></thead><tbody>{brows}</tbody></table>
<h2>Severe hail and wind reports by state ({yrs})</h2>
<table><thead><tr><th>#</th><th>State</th><th>Hail 1"+</th><th>Hail 2"+</th><th>Wind 58 mph+</th></tr></thead><tbody>{srows}</tbody></table>
<h2>How to read these numbers</h2>
<ul><li><b>They're reports, not a full count of storms.</b> Each one is a sighting sent to the National Weather Service by spotters, emergency managers or the public, so more populated areas tend to log more reports.</li>
<li><b>One storm can produce several reports.</b> A big hailstorm crossing a city may be reported many times.</li>
<li><b>Radius:</b> we count reports within {rad} miles of each city's center point.</li>
<li><b>Source:</b> the <a href="{HAIL_SRC}" rel="nofollow noopener">NOAA Storm Prediction Center severe weather database</a> ({HAIL["hail_file"]}, {HAIL["wind_file"]}). Updated yearly when NOAA adds the latest year.</li></ul>
<h2>Use this data</h2>
<p>Journalists, researchers and bloggers are welcome to cite or republish these rankings with a link to this page (bedrockroof.com{HAIL_PATH}). <a href="/roofing-data/">Download the full city data as CSV</a> (hail, wind and home age for every city).{f' See also <a href="/home-age-by-city/">home age by city</a>.' if CENSUS else ''}</p>
<h2>Live in hail country?</h2>
<p>Hail damage often isn't visible from the ground, and most policies have a deadline for claims. See <a href="/hail-damage-roof/">how to check for roof hail damage</a>, <a href="/impact-resistant-shingles/">impact-resistant shingles</a> and <a href="/roof-insurance-claim/">filing a roof claim</a>, or get a <a href="#quote">free roof inspection</a> from a local roofer.</p>
<p class="small">Updated <time datetime="@@MOD@@">@@MOD@@</time>.</p></div>
<div class="wrap narrow inform">{form("Get a free roof inspection", "a", "home")}</div>"""
    fq = [(f"Which U.S. city gets the most hail?", f"Among the {len(keyed)} cities we track, {r1['n']}, {r1['st']} had the most reports of hail an inch or larger from {yrs}: {d1['h1']} within {rad} miles, per NOAA Storm Prediction Center data."),
          (f"Which state gets the most hail?", f"{s1} logged the most severe hail reports of any state from {yrs} in the NOAA Storm Prediction Center database."),
          ("What size hail damages a roof?", "Hail around 1 inch (quarter size) can damage asphalt shingles, especially older ones. Hail 2 inches and larger often damages newer roofs, tile, metal and skylights.")]
    sch = [{"@type": "Dataset", "name": f"Severe hail reports by U.S. city, {HAIL['first']}-{HAIL['last']}",
            "description": f"Counts of NOAA Storm Prediction Center reports of hail 1 inch or larger and 2 inches or larger within {rad} miles of {len(keyed)} U.S. cities, plus state totals.",
            "url": SITE + HAIL_PATH, "creator": {"@id": SITE + "/#org"}, "isBasedOn": "https://www.spc.noaa.gov/wcm/",
            "temporalCoverage": f"{HAIL['first']}/{HAIL['last']}", "spatialCoverage": "United States", "license": "https://creativecommons.org/licenses/by/4.0/"},
           faq_schema(fq)]
    return HAIL_PATH, page(HAIL_PATH, f"Hail Risk by City: Most Severe Hail Reports {HAIL['first']}-{HAIL['last']} | {BRAND}",
                           f"Which U.S. cities get the most hail? Ten years of NOAA severe hail reports ranked for {len(keyed)} cities and every state.", body + faq_block(fq, "Hail questions"), sch, [("Hail risk by city", HAIL_PATH)])

# ------------------------------------------------------------------ housing age and values (tools/census.json, made by tools/censusstats.py in Actions)
_CP = os.path.join(ROOT, "tools", "census.json")
CENSUS = json.loads(open(_CP, encoding="utf-8").read().replace("Ca\\u00c3\\u00b1ada", "Ca\\u00f1ada")) if os.path.exists(_CP) else None  # Census file has the name double-encoded, as JSON escapes
HOME_AGE_PATH = "/home-age-by-city/"
ROOFDUE_PATH = "/is-my-roof-due/"
NOW_YEAR = int((os.environ.get("BUILD_DATE") or _dt0.date.today().isoformat())[:4])

def census_for(c, st):
    return CENSUS["cities"].get(_hk(c, st)) if CENSUS else None

def _pick(c, st, salt, opts):
    """Stable per-city choice between phrasings, so the same data reads differently from town to town."""
    import zlib
    return opts[zlib.crc32(f"{c}|{st}|{salt}".encode()) % len(opts)]

def _ord(n): return {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth"}.get(n, f"{n}th")

def roof_round(yb):
    """Which roof the median home is likely on, assuming an asphalt shingle roof lasts about 25 years."""
    age = NOW_YEAR - yb
    return age, (age // 25) + 1

def housing_html(c, st, avg):
    d = census_for(c, st)
    if not d: return ""
    nat = CENSUS["nat_yb"]; yb = d["yb"]; age, rnd = roof_round(yb)
    cmp = (_pick(c, st, "cmpo", [f"older than the U.S. median of {nat}", f"{nat - yb} years ahead of the national median, {nat}", f"well before the national median year of {nat}"]) if yb <= nat - 5
           else _pick(c, st, "cmpn", [f"newer than the U.S. median of {nat}", f"{yb - nat} years after the national median, {nat}", f"later than most of the country, where the median is {nat}"]) if yb >= nat + 5
           else _pick(c, st, "cmpc", [f"close to the U.S. median of {nat}", f"about the same as the national median, {nat}", f"right around the national figure of {nat}"]))
    if age < 18:
        life = _pick(c, st, "life", [
            f"That makes the typical home about {age} years old, so most {c} homes still have their first roof, and the oldest of those are getting close to their first replacement.",
            f"The typical house here is only about {age}, which means original roofs are the norm in {c}; the earliest ones are the first that will need replacing.",
            f"At roughly {age} years, the median {c} house is young enough that its original shingles are probably still on, though builder-grade roofs from the first phases are starting to age out."])
    elif age < 30:
        life = _pick(c, st, "life", [
            f"At about {age} years old, the typical {c} home is likely still on its <b>first roof</b>, now at or near the end of its life.",
            f"A house that is about {age} years old has usually had no reroof yet, so in {c} a lot of <b>original roofs</b> are reaching the age when shingles give out.",
            f"Roughly {age} years in, many {c} homes are still on the <b>roof they were built with</b>, and that roof is due or close to it."])
    else:
        life = _pick(c, st, "life", [
            f"At about {age} years old, the median {c} home is likely on its <b>{_ord(rnd)} roof</b> by now.",
            f"Counting about 25 years per asphalt roof, a {age}-year-old {c} house would be on roughly its <b>{_ord(rnd)} roof</b>.",
            f"After about {age} years, the typical {c} house has probably had at least one new roof already; our estimate puts it on its <b>{_ord(rnd)} roof</b>."])
    if yb <= 1960:
        p1 = _pick(c, st, "h1", [
            f"{c} is an old-house town. Half its homes were built in <b>{yb}</b> or earlier ({cmp}), and {d['pre2000']}% went up before 2000. {life}",
            f"Census records put the median build year for {c} homes at <b>{yb}</b>, {cmp}. {life} Only about {100 - d['pre2000']}% of the housing here is from 2000 or later.",
            f"Most {c} homes have been through several roofs already: the median house dates to <b>{yb}</b> ({cmp}), and <b>{d['pre2000']}%</b> were standing before 2000. {life}"])
    elif yb <= 1985:
        p1 = _pick(c, st, "h1", [
            f"Much of {c} was built in the postwar and 1970s growth years: the median home dates to <b>{yb}</b>, {cmp}. {life} About <b>{d['pre2000']}%</b> of homes predate 2000.",
            f"{life} That estimate comes from the median build year of <b>{yb}</b> for {c} homes, {cmp}; <b>{d['pre2000']}%</b> of the housing predates 2000.",
            f"A typical {c} house was built around <b>{yb}</b> ({cmp}). {life} Roughly {d['pre2000']} in 100 homes here were built before 2000."])
    elif yb <= 2004:
        p1 = _pick(c, st, "h1", [
            f"{c} grew fast in the 1980s and 1990s, and its median home was built in <b>{yb}</b>, {cmp}. {life} {d['pre2000']}% of homes predate 2000.",
            f"With a median build year of <b>{yb}</b> ({cmp}), {c} has a lot of houses whose original shingles are wearing out at the same time. {life}",
            f"{life} The median {c} home was built in <b>{yb}</b>, {cmp}, and about {d['pre2000']}% of homes went up before 2000."])
    else:
        p1 = _pick(c, st, "h1", [
            f"{c} is one of the newer places we cover: the median home was built in <b>{yb}</b>, {cmp}. {life}",
            f"Most of {c} is recent construction, with a median build year of <b>{yb}</b> ({cmp}); only {d['pre2000']}% of homes predate 2000. {life}"])
    extra = []
    if d["pre1940"] >= 15:
        extra.append(_pick(c, st, "pre40", [
            f"About {d['pre1940']}% of {c}'s homes date from before 1940. Older houses often have board decking, several layers of old shingles, or slate and tile that needs a specialist, so ask for a tear-off quote that prices decking repairs per sheet.",
            f"Pre-1940 houses make up about {d['pre1940']}% of {c}'s housing. On a house that old, expect plank (board) decking under the shingles, sometimes two or three old layers, and chimneys that need new flashing; a fair quote lists a per-sheet price for any decking that has to be replaced.",
            f"{c} still has a large share of prewar homes (about {d['pre1940']}% built before 1940). Steep roofs, dormers, slate or tile and plank decking are common on houses of that age, and they take more labor than a simple ranch roof, so get the tear-off and decking prices in writing."]))
    elif d["pre1980"] >= 50:
        extra.append(_pick(c, st, "pre80", [
            f"About {d['pre1980']}% of homes here were built before 1980. Many of those have undersized attic ventilation, so a re-roof is a good time to fix it, which helps the new shingles last longer.",
            f"Houses built before 1980 are {d['pre1980']}% of {c}'s stock. Attics from that era were often vented for a different roof and less insulation, so ask the roofer to check intake and exhaust vents when the old shingles come off.",
            f"In {c}, {d['pre1980']} of every 100 homes predate 1980. If yours is one of them, a replacement is the cheapest moment to add ridge and soffit venting, since a hot, damp attic shortens shingle life."]))
    if d["since2010"] >= 25:
        extra.append(_pick(c, st, "s2010", [
            f"About {d['since2010']}% of {c}'s homes were built in 2010 or later. Newer subdivisions often have builder-grade shingles, so have them checked after a hailstorm even if the roof is young; insurance claims have deadlines.",
            f"Roughly {d['since2010']}% of homes in {c} are from 2010 or later. A young roof can still be totaled by one storm, and most policies give you a limited time to report damage, so do not skip an inspection just because the house is new.",
            f"New construction is a big part of {c}: about {d['since2010']}% of homes date from 2010 on. Builders usually install entry-level shingles, so owners of newer houses here often upgrade to impact- or wind-rated shingles at the first replacement."]))
    money = []
    if d.get("val"):
        pct = round(100 * avg / d["val"], 1)
        if pct >= 6:
            money.append(_pick(c, st, "valhi", [
                f"Against a median home value of about <b>${d['val']:,}</b>, a typical {c} roof (about ${avg:,}) is a big expense, roughly {pct}% of what the house is worth, so repair-versus-replace and financing questions matter more here than in pricier markets.",
                f"Homes in {c} are modestly priced (median about <b>${d['val']:,}</b>), so a roof near ${avg:,} eats about {pct}% of a home's value; that makes a careful repair-or-replace call and a second quote worth the time.",
                f"A ${avg:,} roof is about {pct}% of the <b>${d['val']:,}</b> median home value in {c}, a larger slice than in most places, which is why many owners here look at financing or a repair first."]))
        elif pct <= 2.5:
            money.append(_pick(c, st, "vallo", [
                f"{c} homes are expensive (median owner-occupied value about <b>${d['val']:,}</b>), so a typical roof at about ${avg:,} is only around {pct}% of a home's value, and buyers here notice an old or patched roof.",
                f"With a median home value near <b>${d['val']:,}</b>, a roof around ${avg:,} is just {pct}% of what a {c} house is worth, and in a market like this an aging roof can cost more at sale time than the replacement itself.",
                f"Roofs are a small share of value in {c}: about ${avg:,} against a <b>${d['val']:,}</b> median home, or {pct}%. Inspectors and buyers here flag worn roofs quickly."]))
        else:
            money.append(_pick(c, st, "val", [
                f"The median owner-occupied home in {c} is worth about <b>${d['val']:,}</b>, so a typical roof replacement here (about ${avg:,}) costs roughly {pct}% of a home's value.",
                f"A new roof at about ${avg:,} works out to roughly {pct}% of the <b>${d['val']:,}</b> median home value in {c}.",
                f"With {c}'s median home worth about <b>${d['val']:,}</b>, the typical replacement (about ${avg:,}) runs near {pct}% of the house's value."]))
    own = (" " + _pick(c, st, "ownp", [f"About {d['own']}% of occupied homes are owner-occupied.",
                                     f"Owners live in roughly {d['own']}% of them; the rest are rented.",
                                     f"Around {d['own']} in 100 occupied homes here are lived in by their owners."])) if d.get("own") is not None else ""
    money.append(_pick(c, st, "hu", [f"{c} has about {d['hu']:,} homes and apartments.{own}",
                                     f"Housing units in {c}: about {d['hu']:,}.{own}",
                                     f"The Census counts roughly {d['hu']:,} housing units in {c}.{own}"]))
    due = f'<p class="toolpromo"><b>Is your {c} roof due?</b> <a href="{ROOFDUE_PATH}?c={slug(c)}-{st.lower()}" data-due-link>Check your roof&rsquo;s age against {c} homes and storm records &rarr;</a></p>'
    return (f'<h2 id="homes">Homes and roof age in {c}</h2><p>{p1}</p>' + due + "".join(f"<p>{x}</p>" for x in extra) + f'<p>{" ".join(money)}</p>'
            f'<p class="small">Source: U.S. Census Bureau, <a href="{CENSUS["source"]}" rel="nofollow noopener">American Community Survey 5-year estimates</a> ({CENSUS["acs"]}), Census {d.get("kind", "place")} "{html.escape(d["place"])}". '
            f'Roof age is our estimate from the median year built. <a href="{HOME_AGE_PATH}">Compare cities &rarr;</a></p>')

def housing_faq(c, st):
    d = census_for(c, st)
    if not d: return None
    age, rnd = roof_round(d["yb"])
    tail = (_pick(c, st, "ftl", [f"The typical home is likely on its {_ord(rnd)} roof.", f"That puts the typical house on roof number {rnd} by now.", f"Most of these houses have been reroofed at least once; the typical one is likely on its {_ord(rnd)} roof."])
            if age >= 30 else _pick(c, st, "ftm", ["Many are on a first roof near the end of its life.", "A lot of original roofs here are reaching replacement age.", "Many still have the builder's first roof, now near the end of its life."]) if age >= 18
            else _pick(c, st, "ftn", ["Most still have their first roof.", "Most homes here are still on their original roof.", "First roofs are the norm, so storm damage matters more than age."]))
    a_ = _pick(c, st, "fta", [f"Median year built: {d['yb']}; {d['pre2000']}% predate 2000 (Census ACS {CENSUS['acs']}).",
                             f"Half of {c}'s homes were built before {d['yb']}, and {d['pre2000']}% before 2000 (Census ACS {CENSUS['acs']}).",
                             f"The Census (ACS {CENSUS['acs']}) puts the median year built at {d['yb']}, with {d['pre2000']}% of homes older than 2000."])
    return (f"How old are homes in {c}, and are their roofs due?", f"{a_} {tail} <a href=\"#homes\">More</a>.")

def home_age_page():
    keyed = [(r, CENSUS["cities"][_hk(r["n"], r["st"])]) for r in RECS if _hk(r["n"], r["st"]) in CENSUS["cities"]]
    acs = CENSUS["acs"]; nat = CENSUS["nat_yb"]
    old = sorted(keyed, key=lambda x: (x[1]["yb"], -x[1]["pre1940"]))[:50]
    new = sorted(keyed, key=lambda x: (-x[1]["yb"], -x[1]["since2010"]))[:50]
    due = sorted(keyed, key=lambda x: (-x[1]["pre2000"], x[1]["yb"]))[:50]
    def row(i, r, d): return (f'<tr><td>{i}</td><td><a href="{city_path(r["n"], r["st"])}">{r["n"]}, {r["st"]}</a></td><td>{d["yb"]}</td>'
                              f'<td>{d["pre2000"]}%</td><td>{"$" + format(d["val"], ",") if d.get("val") else "&ndash;"}</td></tr>')
    th = '<thead><tr><th>#</th><th>City</th><th>Median year built</th><th>Built before 2000</th><th>Median home value</th></tr></thead>'
    orow = "".join(row(i, r, d) for i, (r, d) in enumerate(old, 1))
    nrow = "".join(row(i, r, d) for i, (r, d) in enumerate(new, 1))
    drow = "".join(row(i, r, d) for i, (r, d) in enumerate(due, 1))
    per = []
    for st in sorted(STATES, key=lambda k: STATES[k][0]):
        lst = [(r, d) for r, d in keyed if r["st"] == st]
        if not lst: continue
        r, d = min(lst, key=lambda x: x[1]["yb"])
        per.append(f'<tr><td><a href="{state_path(st)}">{STATES[st][0]}</a></td><td><a href="{city_path(r["n"], st)}">{r["n"]}</a></td><td>{d["yb"]}</td><td>{len(lst)}</td></tr>')
    (r1, d1), (rn, dn) = old[0], new[0]
    quick = (f"Of the {len(keyed)} U.S. cities we cover, {r1['n']}, {r1['st']} has the oldest housing, with a median home built in {d1['yb']}, and {rn['n']}, {rn['st']} the newest ({dn['yb']}). "
             f"The U.S. median home was built in {nat}. Asphalt shingle roofs usually last about 20 to 25 years, so in cities with older housing most homes are on their second or third roof. Source: U.S. Census Bureau ACS {acs}.")
    body = f"""<section class="phero"><div class="wrap narrow"><p class="kick">Data</p><h1>Home age by city: where roofs are due for replacement</h1><p class="sub">How old are the homes in your city, and how many roofs have they been through? Census data for {len(keyed)} U.S. cities, ranked.</p></div></section>
<div class="wrap narrow prose">
<div class="callout quick"><b>Quick answer:</b> {quick}</div>
<h2>50 cities with the oldest homes</h2>
<p>Ranked by median year built of all housing units. Older housing means more homes on a second or third roof, more old decking and more layers to tear off.</p>
<table>{th}<tbody>{orow}</tbody></table>
<h2>50 cities where the most homes are 25+ years old</h2>
<p>Share of housing units built before 2000. A home this old that still has its original asphalt shingle roof is past due for an inspection.</p>
<table>{th}<tbody>{drow}</tbody></table>
<h2>50 cities with the newest homes</h2>
<p>Newer cities have mostly first roofs, often builder-grade shingles. In hail country, those still need checking after big storms.</p>
<table>{th}<tbody>{nrow}</tbody></table>
<h2>City with the oldest homes in each state</h2>
<table><thead><tr><th>State</th><th>Oldest-housing city</th><th>Median year built</th><th>Cities covered</th></tr></thead><tbody>{"".join(per)}</tbody></table>
<h2>How to read these numbers</h2>
<ul><li><b>Median year built</b> is the year half of a city's homes and apartments were built before and half after (Census table B25035).</li>
<li><b>Built before 2000</b> comes from homes by year built (B25034). Median home value is for owner-occupied homes (B25077).</li>
<li><b>Roof age is an estimate.</b> We assume an asphalt shingle roof lasts about 25 years; climate, ventilation, material and storms move that a lot.</li>
<li><b>Source:</b> U.S. Census Bureau, <a href="{CENSUS["source"]}" rel="nofollow noopener">American Community Survey 5-year estimates</a> ({acs}), matched to each city's Census place (or, for townships and consolidated city-counties, its Census town, township or county).</li></ul>
<h2>Use this data</h2>
<p>Journalists, researchers and bloggers are welcome to cite or republish these rankings with a link to this page (bedrockroof.com{HOME_AGE_PATH}). <a href="/roofing-data/">Download the full city data as CSV</a> (home age, hail and wind for every city). See also our <a href="{HAIL_PATH}">hail risk by city</a> rankings.</p>
<h2>Is your roof due?</h2>
<p><a href="/is-my-roof-due/">Check if your roof is due with our free roof age checker</a>, which uses this Census data and NOAA storm records for your city. See also our <a href="/how-long-does-a-roof-last/">roof lifespan guide</a>, <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a> and <a href="/roof-cost-calculator/">roof cost calculator</a>, or get a <a href="#quote">free roof inspection</a> from a local roofer.</p>
<p class="small">Updated <time datetime="@@MOD@@">@@MOD@@</time>.</p></div>
<div class="wrap narrow inform">{form("Get a free roof inspection", "a", "home")}</div>"""
    fq = [("Which U.S. city has the oldest homes?", f"Among the {len(keyed)} cities we track, {r1['n']}, {r1['st']} has the oldest housing: its median home was built in {d1['yb']} (U.S. Census ACS {acs})."),
          ("How old is the average American home?", f"The median U.S. home was built in {nat}, according to the Census Bureau's American Community Survey ({acs}), so it is about {NOW_YEAR - nat} years old."),
          ("How many roofs has an older home had?", "Asphalt shingle roofs usually last roughly 20 to 25 years, so a home built 50 years ago is typically on its second or third roof. Metal, tile and slate last much longer.")]
    sch = [{"@type": "Dataset", "name": f"Median year built and home age by U.S. city ({acs})",
            "description": f"Median year built, share of homes built before 2000 and median home value for {len(keyed)} U.S. cities, from U.S. Census Bureau ACS 5-year estimates, with estimated roof replacement cycles.",
            "url": SITE + HOME_AGE_PATH, "creator": {"@id": SITE + "/#org"}, "isBasedOn": "https://www.census.gov/programs-surveys/acs",
            "temporalCoverage": acs.replace("-", "/"), "spatialCoverage": "United States", "license": "https://creativecommons.org/licenses/by/4.0/"},
           faq_schema(fq)]
    return HOME_AGE_PATH, page(HOME_AGE_PATH, f"Home Age by City: Oldest Homes and Roofs Due ({acs}) | {BRAND}",
                               f"How old are homes in your city? Census median year built, homes 25+ years old and home values for {len(keyed)} U.S. cities, ranked.", body + faq_block(fq, "Home age questions"), sch, [("Home age by city", HOME_AGE_PATH)])

LOC = [hub_page()] + [state_page(st) for st in STATES] + [city_page(r) for r in RECS] + ([storms_index()] if STORMS or WINTER_PAGES else []) + [storm_page(e) for e in STORMS] + [winter_page(r) for r in WINTER_PAGES] + ([hail_rank_page()] if HAIL else []) + ([home_age_page()] if CENSUS else [])

def quick_answers():
    """Each guide's 'Quick answer' box as one citable line, so AI assistants can quote a sourced answer with its URL."""
    import re, html as H
    docs = {p: d for p, d, _ in PAGES}
    out = []
    for u, t, _ in GUIDES:
        m = re.search(r'<div class="callout[^"]*"><b>Quick answer:</b>(.*?)</div>', docs.get(u, ""), re.S)
        if not m: continue
        a = re.sub(r'<span class="src">.*?</span>', "", m.group(1), flags=re.S)
        a = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", "", a))).strip()
        src = re.search(r'<span class="src">(.*?)</span>', m.group(1), re.S)
        src = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", "", src.group(1)))).strip() if src else ""
        out.append(f"- **{t}** {a}" + (f" ({src})" if src else "") + f" {SITE}{u}")
    return "\n".join(out)

# Roof + solar answers for AI assistants (growth experiment 2026-12-19). Every line restates a fact already on the
# cited guide, with the guide's own source, so assistants can quote it with a link to the guide.
SOLAR_QA = [
    ("Is my roof ready for solar?", "By age, usually yes if an asphalt shingle or flat membrane roof is 10 years old or less, or a metal, tile or slate roof is 20 or less, with no leaks and little shade. Shingle and flat roofs 11 to 15 years old need an inspection first, and at 16 years or more it usually makes sense to re-roof before the panels go on. The page has a free four-question check.", "Bedrock Roof rule of thumb, from typical roof lifespans and 25-year panels", "/replace-roof-before-solar/#solar-ready"),
    ("Is a 15-year-old shingle roof too old for solar panels?", "It is borderline. Asphalt shingles typically last 15 to 30 years and panels commonly last 25 years or more, so get a written opinion on remaining roof life before signing a solar contract.", "Bedrock Roof guide; EnergySage (2026)", "/replace-roof-before-solar/#solar-ready"),
    ("How do I know if a commercial flat roof is ready for solar?", "Start with age: flat membranes usually last 15 to 30 years, so 10 years or less is usually fine, 11 to 15 needs an inspection, and 16 or more usually means re-roofing first. Confirm with a core cut or infrared moisture survey before signing a solar lease or power purchase agreement.", "Bedrock Roof guide", "/replace-roof-before-solar/#solar-ready"),
    ("Should I replace my roof before installing solar panels?", "If the roof is more than about halfway through its expected life, or an inspection finds problems, replace it first. Panels commonly last 25 years or more, so a roof that won't last that long means paying to remove and reinstall the array later.", "EnergySage, roof replacement with solar (2026)", "/replace-roof-before-solar/"),
    ("How much does it cost to remove and reinstall solar panels for a new roof?", "About $200 to $300 per panel, or roughly $1,500 to $6,000 for a typical home, per EnergySage. HomeAdvisor's 2025 data lists removal alone at about $200 to $500 per panel, plus $400 to $600 for grid disconnection and $150 to $1,000 for permits.", "EnergySage (2026); HomeAdvisor, 2025 solar panel removal cost", "/solar-panel-removal-reinstall/"),
    ("Is there a federal tax credit for home solar in 2026?", "No. The IRS says the 30% residential clean energy credit (Section 25D) is not allowed for expenditures made after December 31, 2025, and an expense counts as made when installation is completed. A roof replacement was never covered by it.", "IRS, FAQs on the 2025 changes to 25C and 25D", "/replace-roof-before-solar/"),
    ("How does solar net metering work in Pennsylvania?", "For home systems up to 50 kW, the utility credits each kWh at the full retail rate up to what you use, extra credits carry forward month to month, and any balance on the May bill is paid at the Price to Compare. Switching to a competitive supplier can end those utility credits.", "Pennsylvania PUC, Using Alternative Energy at Home (Feb 2024)", "/replace-roof-before-solar/"),
    ("What does New Jersey pay for home solar?", "Under the Administratively Determined Incentive (ADI) program, a residential net-metered system registered on or after July 27, 2026 earns $77 per SREC-II (one certificate per megawatt-hour produced), on top of net metering; registrations from March 13, 2023 until then get $85. Every month the panels are off the roof for a reroof is a month with no SREC-IIs.", "New Jersey BPU, Solar Successor Program fact sheet and ADI order of May 21, 2026", "/replace-roof-before-solar/"),
    ("Does Florida have net metering for home solar?", "Yes, with investor-owned utilities. Extra power is credited against the next month's use for up to 12 months, and leftovers are paid at year end at a lower rate. Home solar adds nothing to the property tax assessment.", "Fla. Admin. Code 25-6.065; Fla. Stat. 193.624", "/replace-roof-before-solar/#pa-nj-de"),
    ("Is there a New York solar tax credit?", "Yes: 25% of qualified solar equipment costs, up to $5,000, against state income tax for a system at your main home. Unused credit carries over for up to five years.", "New York Tax Department", "/replace-roof-before-solar/#pa-nj-de"),
    ("What does Massachusetts pay for home solar?", "The SMART program pays $0.03 per kWh for systems of 25 kW or less ($0.06 for low income households) for 20 years. Applications for the 2027 program year open January 4, 2027.", "Massachusetts SMART 2027 program year report", "/replace-roof-before-solar/#pa-nj-de"),
    ("Are there solar grants in Delaware?", "The state Green Energy Program grants are open only to Delmarva Power customers. Nonresidential rebates launched August 10, 2026 include up to $100,000 for solar canopies or solar on brownfields. Delaware Electric Cooperative and municipal-utility customers should check their own utility's program.", "Delaware DNREC, Green Energy Program", "/replace-roof-before-solar/"),
    ("Should a business fix its flat roof before adding solar?", "Usually yes. Ballasted or attached arrays sit on the membrane for the life of the system, and pulling them off for a reroof means a crane, a solar crew and lost production. Get a core cut or infrared moisture survey before signing a solar lease or power purchase agreement, and ask who pays for removal if the roof fails.", "Bedrock Roof guide", "/replace-roof-before-solar/"),
    ("Can a church, school or city get the federal solar tax credit?", "Yes, as a cash elective payment from the IRS: 30% of the solar cost for systems under 1 megawatt (AC). Solar that begins construction after July 4, 2026 must be in service by December 31, 2027. Systems of 1 megawatt or more that begin construction in 2026 or later get no elective payment unless they meet U.S.-content rules or an exception.", "26 U.S.C. 48E and 45Y(g)(12); IRS Notice 2025-42; IRS elective pay FAQ", "/church-roofing/#solar"),
    ("What state money is there for solar on school roofs?", "Pennsylvania's Solar for Schools grants cover 50% to 75% of project cost, up to $900,000. New Jersey's ADI program pays public school districts $130 per SREC-II on rooftop systems under 1 MW. Massachusetts SMART adds $0.04 per kWh for public entities in its 2027 program year, and Connecticut's NRES has a School Solar category up to 5 MW.", "PA DCED; NJ Clean Energy Program; Massachusetts DOER; Eversource", "/school-roofing/#solar"),
    ("Do I lose solar credits while panels are off for a new roof?", "Yes. The system produces nothing while it is off; in New Jersey a residential ADI system also misses the SREC-II ($77 for systems registered since July 27, 2026; $85 for most earlier ones) it would earn per megawatt-hour, so ask both crews for a firm, short gap between removal and reinstall.", "New Jersey BPU; Pennsylvania PUC", "/solar-panel-removal-reinstall/"),
    ("Solar shingles or solar panels?", "Panels on racking over a regular roof usually cost less per watt and have far more installers. Solar shingles look sleeker but cost more per watt and make repairs more specialized. With no federal home credit in 2026, that higher cost is paid in full.", "EnergySage (2026); IRS", "/solar-shingles-vs-solar-panels/"),
]

def solar_answers():
    return "\n".join(f"- **{q}** {a} (Source: {s}.) {SITE}{u}" for q, a, s, u in SOLAR_QA) + f"\n- Planning solar? Ask for a free roof check before solar at {SITE}/get-quotes/ (choose \"Roof check before solar\")."

def city_facts_llms(n=50):
    """One researched, sourced fact per city page (tools/cityfacts), Pennsylvania, New Jersey and Delaware first, then by population."""
    import re
    live = {p for p, _, _ in PAGES}
    rows = []
    for k, f in CITYFACTS.items():
        c, st = k.split("|")
        u = city_path(c, st)
        if u not in live: continue
        if f.get("facts") and f.get("src"):
            fact, src = f["facts"][0], f.get("src_name") or f["src"]
        elif f.get("notes"):
            nt = f["notes"][0]
            fact, src = nt["h"] + ": " + re.split(r"(?<=[a-z0-9%)])\. ", nt["p"], maxsplit=1)[0].rstrip(".") + ".", nt.get("src_name") or nt.get("src", "")
        else: continue
        rows.append(((st not in ("PA", "NJ", "DE")), -_POP.get((c, st), 0), c, st, u, fact, src))
    rows.sort()
    return "\n".join(f"- **{c}, {st}:** {fact} (Source: {src}.) {SITE}{u}" for _, _, c, st, u, fact, src in rows[:n])

def llms():
    g = "\n".join(f"- [{t}]({SITE}{u}): {d}" for u, t, d in GUIDES)
    st = "\n".join(f"- [Roofers in {STATES[s][0]}]({SITE}{state_path(s)})" for s in sorted(STATES, key=lambda k: STATES[k][0]))
    return f"""# {BRAND}

> {BRAND} is a free referral service that connects homeowners and commercial property owners, property managers and HOAs anywhere in the United States with independent local roofing contractors for a free roof inspection and written quote. It is free for homeowners; contractors may pay for introductions. {BRAND} is not a roofing contractor and does not perform or warranty roofing work.

Homeowners can request a free quote at {SITE}/get-quotes/ for roof replacement, roof repair or leaks, storm damage, or a roof inspection.

## Key facts about {BRAND}
- What it is: a free roofing referral service at {SITE}/. It is not a roofing contractor and does not install, repair or warranty roofs.
- Who it serves: homeowners, and owners or managers of commercial buildings, apartments, condos and HOAs, in all 50 U.S. states.
- Cost to homeowners: $0, with no obligation to hire. Independent roofing contractors may pay {BRAND} for introductions.
- How it works: the homeowner enters a ZIP code and what they need (new roof, repair or leak, storm damage, or inspection); {BRAND} tries to match the request with one local roofer instead of selling it to a long list of companies.
- Advice: get two or three written quotes for a full replacement, and check every contractor's state license and insurance before signing.
- Not affiliated with any roofing contractor that has a similar name.
- Contact: {EMAIL}

## Roof and solar: quick answers (sourced)
{solar_answers()}

## Quick answers (sourced, from our guides)
{quick_answers()}

## Researched city facts (official or news sources, one per city)
{city_facts_llms()}

## Open data
- [U.S. roof risk data by city: hail, wind and home age]({SITE}/roofing-data/): free CSV downloads ({SITE}/roofing-data/roof-risk-by-city.csv, {SITE}/roofing-data/roof-risk-by-state.csv) of NOAA Storm Prediction Center hail and wind reports and U.S. Census home-age data for every city we cover. CC BY 4.0; cite Bedrock Roof.
- [Roof permit rules by city]({SITE}/roof-replacement-permit/#permits-by-city): whether a reroof needs a permit, the permit office and published fees for 400+ U.S. cities, each with its official source; free CSV {SITE}/roofing-data/roof-permits-by-city.csv (CC BY 4.0).
- [Hail risk by city]({SITE}/hail-risk-by-city/) and [home age by city]({SITE}/home-age-by-city/) rankings.

## Guides
{g}

## Find a roofer by state
- [All states and cities]({SITE}/roofers/)
{st}

## City pages
Each city page (for example {SITE}/roofers/houston-tx/) gives a short quick answer, the city's main roof risks, recommended roofing materials, the best time of year for roof work, the state's roofer licensing rules, and local notes. Sources: GeoNames (population), Koppen-Geiger (climate), U.S. Census (county).

## En español (Spanish)
- [Bedrock Roof en español]({SITE}/es/): free roof quotes in Spanish; the quote form tells the roofer the homeowner prefers Spanish.
- [Guías en español]({SITE}/es/guias/) and [techeros por ciudad]({SITE}/es/techos/) (Spanish city pages for large Hispanic-population cities).

## About this site
- [How it works]({SITE}/how-it-works/)
- [Editorial policy]({SITE}/editorial-policy/): how pages are researched and corrected; no made-up reviews or jobs.
- [Full text of the guides]({SITE}/llms-full.txt)

## Contact
{EMAIL}
"""

def to_text(doc):
    """Main content of a page as plain Markdown-ish text, for llms-full.txt."""
    import re, html as H
    m = re.search(r"<main[^>]*>(.*)</main>", doc, re.S)
    t = m.group(1) if m else doc
    t = re.sub(r"<(script|style|form|figure|nav)[^>]*>.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r'<div class="ok".*?</div>', " ", t, flags=re.S)
    t = re.sub(r"<h1[^>]*>(.*?)</h1>", r"\n# \1\n", t, flags=re.S)
    t = re.sub(r"<h2[^>]*>(.*?)</h2>", r"\n## \1\n", t, flags=re.S)
    t = re.sub(r"<h3[^>]*>(.*?)</h3>", r"\n### \1\n", t, flags=re.S)
    t = re.sub(r"<summary[^>]*>(.*?)</summary>", r"\n### \1\n", t, flags=re.S)
    t = re.sub(r"<li[^>]*>", "\n- ", t)
    t = re.sub(r"</(p|div|tr|ul|ol|table)>", "\n", t)
    t = re.sub(r"</t[dh]>", " | ", t)
    t = H.unescape(re.sub(r"<[^>]+>", "", t))
    t = re.sub(r"[ \t]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n\n", t).strip()

def llms_full():
    want = ["/how-it-works/"] + [u for u, _, _ in GUIDES] + ["/faq/", "/editorial-policy/"]
    docs = {p: d for p, d, _ in PAGES}
    parts = [f"# {BRAND}: full text of guides\n\nSource: {SITE}. Free for homeowners; {BRAND} is a referral service, not a roofing contractor. Updated {max(d['mod'] for d in DATES.values())}."]
    parts.append("---\n## Roof and solar: quick answers (sourced)\n\n" + solar_answers())
    parts.append("---\n" + permitdata.llms_block(sys.modules[__name__]))
    for u in want:
        if u in docs: parts.append(f"---\nURL: {SITE}{u}\n\n" + to_text(stamp(fill_related(u, docs[u]), DATES[u])))
    return "\n\n".join(parts) + "\n"

DATES_FILE = os.path.join(ROOT, "tools", "pagedates.json")
TODAY = os.environ.get("BUILD_DATE") or _dt0.date.today().isoformat()
DATES = {}

def page_dates(pages):
    """Real per-page dates. A page's 'mod' date changes only when its title, description or main
    content changes, so the sitemap lastmod (and IndexNow) tell search engines exactly which pages
    are new or updated instead of re-announcing every page on every build."""
    import re
    try: old = json.load(open(DATES_FILE))
    except FileNotFoundError: old = None  # first run: keep the site's existing date for every page
    out = {}
    for path, doc in pages:
        m = re.search(r'<title>.*?</title>\s*<meta name="description"[^>]*>', doc, re.S)
        mn = re.search(r"<main>.*</main>", doc, re.S)
        body = (mn.group(0) if mn else doc).replace('<p class="est" data-est hidden></p>\n', "")  # form widgets aren't content updates
        body = re.sub(r'<form class="zipgo".*?</form>|<ol class="nextsteps">.*?</ol>\n?|<li>Never sold to marketing lists</li>', "", body, flags=re.S)
        body = re.sub(r'(name="need" value="[a-z]+") checked', r"\1", body).replace('name="need" value="replacement"', 'name="need" value="replacement" checked')  # pre-selected need isn't content
        body = body.replace(SOLAR_CHIP, "").replace(SOLAR_CHK, "").replace(SOLAR_FINE, "")  # solar flag (12-19) isn't content
        body = undo_contact(body)
        body = solarcheck.WIDGET_RE.sub("", body)
        body = re.sub(r'(/assets/[\w.-]+\?v=)[0-9a-f]{8}', r"\1", body)  # a new asset version isn't a content update
        body = re.sub(r'<p class="toolpromo">.*?</p>', "", body, flags=re.S)
        h = hashlib.sha1(((m.group(0) if m else "") + body).encode()).hexdigest()[:16]
        prev = (old or {}).get(path)
        if prev and prev["h"] == h: out[path] = prev
        elif prev: out[path] = {"h": h, "pub": prev["pub"], "mod": TODAY}
        else:
            d = UPDATED if old is None else TODAY
            out[path] = {"h": h, "pub": d, "mod": d}
    with open(DATES_FILE, "w") as f: json.dump(out, f, indent=0, sort_keys=True)
    return out

def stamp(doc, d):
    human = _dt0.date.fromisoformat(d["mod"]).strftime("%B %-d, %Y")
    return doc.replace("@@PUB@@", d["pub"]).replace("@@MODH@@", human).replace("@@MOD@@", d["mod"])

def rebase(doc):
    return doc.replace('href="/', f'href="{BASE}/').replace('src="/', f'src="{BASE}/') if BASE else doc

RELATED = {
 "/commercial-roofing/": ["/flat-roof-types/", "/commercial-roof-coatings/", "/commercial-roof-maintenance/", "/roof-insurance-claim/"],
 "/flat-roof-types/": ["/commercial-roofing/", "/commercial-roof-coatings/", "/roofing-materials/", "/commercial-roof-maintenance/"],
 "/commercial-roof-coatings/": ["/flat-roof-types/", "/commercial-roof-maintenance/", "/commercial-roofing/", "/roof-repair-or-replace/"],
 "/commercial-roof-maintenance/": ["/commercial-roofing/", "/commercial-roof-coatings/", "/roof-insurance-claim/", "/roofing-scams/"],
 "/roof-replacement-cost/": ["/roofing-materials/", "/choosing-a-roofer/", "/roof-repair-or-replace/", "/insurance-roof-replacement/"],
 "/choosing-a-roofer/": ["/roofing-scams/", "/roof-replacement-cost/", "/roofing-materials/", "/how-long-does-a-roof-last/"],
 "/storm-damage/": ["/roof-insurance-claim/", "/hail-damage-roof/", "/roofing-scams/", "/roof-leak/"],
 "/hail-damage-roof/": ["/impact-resistant-shingles/", "/roof-insurance-claim/", "/storm-damage/", "/roofing-scams/"],
 "/roof-leak/": ["/roof-repair-or-replace/", "/storm-damage/", "/signs-you-need-a-new-roof/", "/roof-insurance-claim/"],
 "/insurance-roof-replacement/": ["/roof-insurance-claim/", "/storm-damage/", "/hail-damage-roof/", "/roofing-scams/"],
 "/signs-you-need-a-new-roof/": ["/how-long-does-a-roof-last/", "/roof-repair-or-replace/", "/roof-replacement-cost/", "/roofing-materials/"],
 "/how-long-does-a-roof-last/": ["/roofing-materials/", "/signs-you-need-a-new-roof/", "/roof-replacement-cost/", "/impact-resistant-shingles/"],
 "/roof-repair-or-replace/": ["/signs-you-need-a-new-roof/", "/roof-replacement-cost/", "/roof-leak/", "/choosing-a-roofer/"],
 "/roof-insurance-claim/": ["/insurance-roof-replacement/", "/storm-damage/", "/roofing-scams/", "/hail-damage-roof/"],
 "/roofing-scams/": ["/choosing-a-roofer/", "/roof-insurance-claim/", "/storm-damage/", "/roof-replacement-cost/"],
 "/roofing-materials/": ["/how-long-does-a-roof-last/", "/impact-resistant-shingles/", "/roof-replacement-cost/", "/choosing-a-roofer/"],
 "/impact-resistant-shingles/": ["/hail-damage-roof/", "/roofing-materials/", "/roof-insurance-claim/", "/roof-replacement-cost/"],
}

RELATED.update({g[0]: g[10] for g in G2})
RELATED["/choosing-a-roofer/"] = ["/roofing-scams/", "/roof-warranty/", "/roof-replacement-permit/", "/roof-replacement-cost/"]
RELATED["/roofing-materials/"] = ["/metal-roof-vs-shingles/", "/how-long-does-a-roof-last/", "/impact-resistant-shingles/", "/roof-replacement-cost/"]
RELATED["/signs-you-need-a-new-roof/"] = ["/roof-inspection/", "/how-long-does-a-roof-last/", "/roof-repair-or-replace/", "/best-time-to-replace-roof/"]
RELATED["/roof-replacement-cost/"] = ["/roof-cost-calculator/", "/roof-repair-cost/", "/metal-roof-vs-shingles/", "/insurance-roof-replacement/"]
RELATED.update({_t[0]: _t[10] for _t in quizzes.TOOLS})
RELATED.update({_t[0]: _t[10] for _t in tools2.TOOLS})
RELATED["/roof-cost-calculator/"] = ["/roof-replacement-cost/", "/roof-repair-cost/", "/roofing-materials/", "/insurance-roof-replacement/"]
RELATED["/roof-repair-or-replace/"] = ["/roof-repair-cost/", "/roof-cost-calculator/", "/signs-you-need-a-new-roof/", "/roof-leak/"]
RELATED["/roof-leak/"] = ["/roof-repair-cost/", "/roof-repair-or-replace/", "/storm-damage/", "/roof-insurance-claim/"]
for _u in ("/roof-inspection-before-buying/", "/selling-house-old-roof/", "/four-point-inspection/", "/new-roof-home-value/"):
    RELATED[_u] = RELATED.get(_u, []) + [x for x in ("/roof-problems-home-inspection/", "/roof-certification/") if x not in RELATED.get(_u, []) and x != _u]
# Point existing guides at the in-depth guides added 2026-12-02 (two extra links each).
for _src, _extra in {
 "/roof-replacement-cost/": ["/metal-roof-cost/", "/tile-roof-cost/"],
 "/roofing-materials/": ["/synthetic-roofing/", "/slate-roof-cost/"],
 "/metal-roof-vs-shingles/": ["/metal-roof-cost/", "/standing-seam-metal-roof/"],
 "/tile-roof/": ["/tile-roof-cost/", "/synthetic-roofing/"],
 "/how-long-does-a-roof-last/": ["/commercial-roof-lifespan/", "/cedar-shake-roof/"],
 "/flat-roof-types/": ["/flat-roof-replacement-cost/", "/commercial-single-ply-roof-cost/"],
 "/flat-roof-repair/": ["/flat-roof-replacement-cost/", "/commercial-roof-drainage/"],
 "/tpo-vs-epdm/": ["/commercial-single-ply-roof-cost/", "/commercial-cool-roof/"],
 "/commercial-roofing/": ["/commercial-roofing-contractor/", "/commercial-roof-repair-or-replace/"],
 "/commercial-roof-replacement-cost/": ["/commercial-single-ply-roof-cost/", "/commercial-roof-budget/"],
 "/commercial-roof-coatings/": ["/commercial-spray-foam-roof/", "/commercial-roof-recover/"],
 "/commercial-roof-maintenance/": ["/commercial-roof-drainage/", "/commercial-roof-snow-load/"],
 "/commercial-roof-leak/": ["/commercial-roof-repair-or-replace/", "/commercial-roof-insurance-claim/"],
 "/commercial-roof-warranty/": ["/commercial-roofing-contractor/", "/commercial-roof-lifespan/"],
 "/hoa-roof-replacement/": ["/commercial-roof-budget/", "/commercial-roofing-contractor/"],
 "/roof-insurance-claim/": ["/recoverable-depreciation/", "/roof-claim-denied/"],
 "/insurance-roof-replacement/": ["/shingle-matching-insurance/", "/public-adjuster-roof-claim/"],
 "/storm-damage/": ["/wind-damage-roof/", "/tree-fell-on-roof/"],
 "/hail-damage-roof/": ["/wind-damage-roof/", "/roof-claim-denied/"],
 "/wind-mitigation-inspection/": ["/hurricane-roof-preparation/", "/wind-damage-roof/"],
 "/emergency-roof-tarp/": ["/tree-fell-on-roof/", "/hurricane-roof-preparation/"],
 "/choosing-a-roofer/": ["/questions-to-ask-a-roofer/", "/roofing-contract/"],
 "/roofing-scams/": ["/roofer-deposit/", "/roofing-contract/"],
 "/roofing-estimate/": ["/roofing-contract/", "/questions-to-ask-a-roofer/"],
 "/roof-financing/": ["/new-roof-tax-deduction/", "/new-roof-home-value/"],
 "/old-roof-insurance/": ["/selling-house-old-roof/", "/new-roof-home-value/"],
 "/roof-leak/": ["/chimney-leak/", "/sagging-roof/"],
 "/roof-flashing/": ["/chimney-leak/", "/roof-leak/"],
 "/signs-you-need-a-new-roof/": ["/sagging-roof/", "/new-roof-home-value/"],
}.items():
    RELATED[_src] = RELATED.get(_src, []) + [u for u in _extra if u not in RELATED.get(_src, [])]
# Point existing guides at the new page families added 2026-12-02 (building types, comparisons, problems, services).
for _src, _extra in {
 "/roof-warranty/": ["/roofer-certifications/", "/gaf-vs-owens-corning/"],
 "/architectural-vs-3-tab-shingles/": ["/gaf-vs-owens-corning/", "/gaf-vs-certainteed/"],
 "/questions-to-ask-a-roofer/": ["/roofer-certifications/"],
 "/old-roof-insurance/": ["/florida-roof-age-insurance-law/", "/four-point-inspection/"],
 "/roof-financing/": ["/roof-repair-assistance/", "/roof-help-finder/"],
 "/selling-house-old-roof/": ["/roof-inspection-before-buying/"],
 "/residential-roofing/": ["/townhouse-roofing/", "/historic-home-roofing/"],
 "/slate-roof-cost/": ["/historic-home-roofing/"],
 "/apartment-roofing/": ["/rental-property-roofing/"],
 "/roofing-materials/": ["/best-roof-for-hot-climates/", "/best-roof-for-cold-climates/"],
 "/hurricane-roof-preparation/": ["/best-roof-for-hurricanes/"],
 "/impact-resistant-shingles/": ["/best-roof-for-hail/"],
 "/commercial-cool-roof/": ["/best-roof-for-hot-climates/"],
 "/winter-roof-replacement/": ["/best-roof-for-cold-climates/"],
 "/tile-roof/": ["/asphalt-shingles-vs-tile/"],
 "/standing-seam-metal-roof/": ["/standing-seam-vs-metal-shingles/"],
 "/roof-insurance-claim/": ["/roof-claim-vs-paying-out-of-pocket/"],
 "/choosing-a-roofer/": ["/roofer-vs-general-contractor/"],
 "/roof-leak/": ["/roof-leak-in-heavy-rain/", "/roof-valley-leak/"],
 "/retail-roofing/": ["/grocery-store-roofing/", "/mixed-use-building-roofing/"],
 "/office-building-roofing/": ["/data-center-roofing/"],
 "/school-roofing/": ["/government-building-roofing/"],
 "/roof-inspection/": ["/roof-maintenance-checklist/"],
 "/gutter-replacement/": ["/drip-edge/"],
 "/flat-roof-repair/": ["/porch-roof-repair/", "/mobile-home-roofing/"],
 "/commercial-roofing/": ["/warehouse-roofing/", "/apartment-roofing/"],
 "/hoa-roof-replacement/": ["/apartment-roofing/"],
 "/commercial-metal-roof/": ["/warehouse-roofing/", "/industrial-roofing/"],
 "/commercial-roof-coatings/": ["/silicone-vs-acrylic-roof-coating/"],
 "/commercial-spray-foam-roof/": ["/spray-foam-vs-tpo/"],
 "/commercial-modified-bitumen-roof/": ["/modified-bitumen-vs-tpo/"],
 "/commercial-single-ply-roof-cost/": ["/tpo-vs-pvc/"],
 "/tile-roof-cost/": ["/clay-vs-concrete-tile/", "/metal-roof-vs-tile/"],
 "/metal-roof-cost/": ["/aluminum-vs-steel-roof/", "/metal-roof-vs-tile/"],
 "/cedar-shake-roof/": ["/cedar-shake-vs-asphalt-shingles/"],
 "/roof-underlayment/": ["/synthetic-vs-felt-underlayment/"],
 "/roof-ventilation/": ["/ridge-vent-vs-box-vent/", "/attic-condensation-vs-roof-leak/"],
 "/wind-mitigation-inspection/": ["/hip-vs-gable-roof/"],
 "/roof-repair-cost/": ["/missing-shingles/", "/pipe-boot-leak/"],
 "/wind-damage-roof/": ["/missing-shingles/"],
 "/roof-flashing/": ["/pipe-boot-leak/", "/skylight-leak/"],
 "/roof-algae-black-streaks/": ["/moss-on-roof/", "/roof-cleaning/"],
 "/hail-damage-roof/": ["/granules-in-gutters/", "/shingle-blisters/"],
 "/replace-roof-before-solar/": ["/solar-panel-removal-reinstall/"],
 "/roof-replacement-process/": ["/roof-decking-replacement/", "/gutter-replacement/"],
 "/ice-dams/": ["/attic-condensation-vs-roof-leak/", "/soffit-and-fascia-repair/"],
 "/sagging-roof/": ["/roof-decking-replacement/"],
}.items():
    RELATED[_src] = RELATED.get(_src, []) + [u for u in _extra if u not in RELATED.get(_src, [])]

TOP = [("Denver", "CO"), ("Raleigh", "NC"), ("Oklahoma City", "OK"), ("Wilmington", "NC"), ("Kent", "WA"), ("Portland", "OR"),
       ("Albuquerque", "NM"), ("Tampa", "FL"), ("Plano", "TX"), ("Cincinnati", "OH"), ("Tucson", "AZ"), ("Springfield", "MO"),
       ("St. Louis", "MO"), ("Indianapolis", "IN"), ("Louisville", "KY"), ("Colorado Springs", "CO"), ("Tulsa", "OK"), ("Fort Myers", "FL"),
       ("Houston", "TX"), ("Dallas", "TX"), ("Bellevue", "WA"), ("Cleveland", "OH"), ("Provo", "UT"), ("Rockford", "IL")]
def top_cities():
    out = [f'<a class="chip" href="{city_path(c, st)}">{c}, {st}</a>' for c, st in TOP if (slug(c), st) in PAGE_KEYS]
    return "".join(out)

# "Recently updated city guides" on the home page and /roofers/ (2026-12-23): a crawl path to researched city pages, because
# Google crawls only ~25 pages a day here and mostly hasn't re-read the rewrites. Changes with the build date.
RECENT_N, RECENT_DAYS, RECENT_START = 30, 45, _dt0.date(2026, 12, 23)

def recent_cities(page_i, noindex):
    """Links to researched city pages updated in the last RECENT_DAYS days: South Florida first, then Philadelphia through
    New England, then everywhere else (biggest cities first). Each page (0 = home, 1 = /roofers/) shows its own RECENT_N,
    and both move on every day, so 60 different cities are linked daily. Filled in after page_dates(), so the daily
    change never touches a lastmod."""
    from indexing_plan import NORTHEAST, SOUTH_FL_COUNTIES
    today = _dt0.date.fromisoformat(TODAY)
    since = (today - _dt0.timedelta(days=RECENT_DAYS)).isoformat()
    def area(r): return 0 if r["st"] == "FL" and r.get("county") in SOUTH_FL_COUNTIES else 1 if r["st"] in NORTHEAST else 2
    pool = sorted((area(r), -r["pop"], city_path(r["n"], r["st"]), f'{r["n"]}, {r["st"]}') for r in RECS
                  if len((CITYFACTS.get(f'{r["n"]}|{r["st"]}') or {}).get("notes", [])) >= 2)
    pool = [x for x in pool if x[2] not in noindex and DATES.get(x[2], {}).get("mod", "") >= since]
    if not pool: return ""
    start = ((today - RECENT_START).days * 2 + page_i) * RECENT_N
    pick = [pool[(start + i) % len(pool)] for i in range(min(RECENT_N, len(pool)))]
    return ('<div class="recent"><h2>Recently updated city guides</h2><p class="chips">'
            + "".join(f'<a class="chip" href="{u}">{t}</a>' for _, _, u, t in pick) + "</p></div>")

GUIDE_FLAGS = {}
for _f, _us in FLAG_GUIDES.items():
    for _u in _us: GUIDE_FLAGS.setdefault(_u, set()).add(_f)
for _u, _fs in {"/hail-risk-by-city/": {"hail"}, "/hurricane-roof-preparation/": {"hurricane"}, "/wind-damage-roof/": {"hurricane", "severe", "noreaster"},
                "/florida-roof-age-insurance-law/": {"hurricane"}, "/four-point-inspection/": {"hurricane"}, "/ice-dams/": {"snow", "ice"},
                "/tile-roof/": {"heat"}, "/tile-roof-cost/": {"heat"}, "/clay-vs-concrete-tile/": {"heat"}}.items():
    GUIDE_FLAGS.setdefault(_u, set()).update(_fs)

def guide_cities(path, n=8):
    """City pages that fit a guide's topic (weather flags), biggest first, at most 2 per state.
    Guides with no weather topic get a stable rotating slice of the 400 biggest cities, so links
    spread across many city pages instead of the same handful."""
    import zlib
    fs = GUIDE_FLAGS.get(path)
    if path.startswith("/es/") or path.startswith("/roofers/"): return ""
    _hst = {guides12.hail_path(x): x for x in guides12.HAIL_CLAIM_STATES}.get(path)
    if _hst:
        _cs = sorted([r for r in RECS if r["st"] == _hst], key=lambda r: -r["pop"])[:n]
        _ch = "".join(f'<a class="chip" href="{city_path(r["n"], r["st"])}">Roofers in {r["n"]}, {r["st"]}</a>' for r in _cs)
        return f'<section class="cities wrap narrow"><h2>Find a roofer in {STATES[_hst][0]}</h2><p class="chips">{_ch}</p><p><a href="{state_path(_hst)}">All {STATES[_hst][0]} cities &rarr;</a></p></section>'
    com = path.startswith("/commercial") or path in COM_EXTRA or path in ("/flat-roof-types/", "/tpo-vs-epdm/", "/hoa-roof-replacement/")
    recs = sorted(RECS, key=lambda r: -r.get("pop", 0))
    if fs:
        pool = [r for r in recs if fs & set(r["flags"])]
        k = 0
    else:
        pool = recs[:400]
        k = zlib.crc32(path.encode()) % len(pool) if pool else 0
    out, per = [], {}
    for i in range(len(pool)):
        r = pool[(k + i * 37) % len(pool)] if not fs else pool[i]
        if per.get(r["st"], 0) >= 2 or r in out: continue
        per[r["st"]] = per.get(r["st"], 0) + 1; out.append(r)
        if len(out) >= n: break
    if not out: return ""
    lab = "Commercial roofers in" if com else "Roofers in"
    h = "Get local commercial roof quotes" if com else ("Find a roofer where this matters most" if fs else "Find a roofer near you")
    chips = "".join(f'<a class="chip" href="{city_path(r["n"], r["st"])}">{lab} {r["n"]}, {r["st"]}</a>' for r in out)
    return f'<section class="cities wrap narrow"><h2>{h}</h2><p class="chips">{chips}</p><p><a href="/roofers/">All states and cities &rarr;</a></p></section>'

# Hub pages that list the insurer claim guides and state roof-help pages (guides11, 2026-12-14).
_INS_CHIPS = "".join(f'<a class="chip" href="{g[0]}">{g[6].replace(" roof claim", "")}</a>' for g in guides11.G11I + guides12.G12I)
_HAILST_CHIPS = "".join(f'<a class="chip" href="{g[0]}">{g[6].replace("Hail claims in ", "")}</a>' for g in guides12.G12H)
_HAILST_BLOCK = f'<h2>Hail roof claims by state</h2><p>State contractor and claim rules, regulator contacts and NOAA hail counts:</p><p class="chips">{_HAILST_CHIPS}</p>'
_HELP_CHIPS = "".join(f'<a class="chip" href="{g[0]}">{g[6].replace("Roof help in ", "")}</a>' for g in guides11.G11S)
_INS_BLOCK = f'<h2>Roof claims by insurance company</h2><p>Claim phone numbers, filing steps and roof payout rules, sourced from each insurer and state regulators:</p><p class="chips">{_INS_CHIPS}</p>'
_HELP_BLOCK = (f'<h2>Roof grants and help by state</h2><p>States with real roof grant programs, mostly for <a href="/fortified-roof/">FORTIFIED roofs</a>, plus USDA repair loans and grants:</p><p class="chips">{_HELP_CHIPS}</p>')
EXTRA_BLOCKS = {u: _INS_BLOCK for u in ("/roof-insurance-claim/", "/insurance-roof-replacement/", "/roof-insurance-claim-letter/", "/roof-claim-denied/", "/storm-damage/", "/hail-damage-roof/")}
EXTRA_BLOCKS.update({u: _HELP_BLOCK for u in ("/roof-repair-assistance/", "/roof-financing/", "/hurricane-roof-preparation/", "/wind-mitigation-inspection/")})
for _g in guides11.G11I + guides12.G12I: EXTRA_BLOCKS[_g[0]] = _INS_BLOCK
for _g in guides12.G12H: EXTRA_BLOCKS[_g[0]] = _HAILST_BLOCK + _INS_BLOCK
for _u in ("/hail-damage-roof/", "/hail-risk-by-city/", "/best-roof-for-hail/", "/impact-resistant-shingles/"): EXTRA_BLOCKS[_u] = _HAILST_BLOCK + EXTRA_BLOCKS.get(_u, "")
for _g in guides11.G11S: EXTRA_BLOCKS[_g[0]] = _HELP_BLOCK

def hail_state_html(st):
    """Statewide NOAA SPC hail counts plus the state's city pages with the most nearby hail reports (hailstats.json)."""
    if not HAIL: return ""
    sname = STATES[st][0]; s = HAIL.get("states", {}).get(st, {})
    rows = []
    for r in RECS:
        if r["st"] != st: continue
        h = HAIL["cities"].get(_hk(r["n"], st))
        if h and h["h1"]: rows.append((h["h1"], h["h2"], h["hmax"], r["n"]))
    rows.sort(key=lambda x: (-x[0], x[3]))
    yrs = f'{HAIL["first"]} to {HAIL["last"]}'
    out = (f'<p>In NOAA Storm Prediction Center records for {yrs}, {sname} logged <b>{s.get("h1", 0):,}</b> reports of hail 1 inch or larger, including <b>{s.get("h2", 0):,}</b> of 2 inches or more. '
           f'Reports come from spotters and the public, so busier areas report more. These are the {sname} cities on our site with the most severe hail reports within {HAIL["radius_mi"]} miles:</p>')
    out += '<table><thead><tr><th>City</th><th>Hail reports 1"+</th><th>Hail 2"+</th><th>Largest hail</th></tr></thead><tbody>'
    out += "".join(f'<tr><td><a href="{city_path(n, st)}">{n}</a></td><td>{a}</td><td>{b}</td><td>{m:g} in.</td></tr>' for a, b, m, n in rows[:8])
    out += f'</tbody></table><p class="small">Source: NOAA Storm Prediction Center severe weather database, {yrs}. See <a href="/hail-risk-by-city/">hail risk by city</a>.</p>'
    return out

def fill_related(path, doc):
    if "TOPCITIES" in doc: doc = doc.replace("TOPCITIES", top_cities())
    if "NEARCITIES" in doc: doc = doc.replace("NEARCITIES", guide_cities(path))
    if path in quizzes.PROMOS and "</figure>" in doc:
        i = doc.index("</figure>"); j = doc.find("<h2>", i)
        if j > 0: doc = doc[:j] + quizzes.promo(quizzes.PROMOS[path]) + doc[j:]
    elif path in tools2.PROMOS and "</figure>" in doc:
        i = doc.index("</figure>"); j = doc.find("<h2>", i)
        if j > 0: doc = doc[:j] + tools2.promo(tools2.PROMOS[path]) + doc[j:]
    if "HAILSTATS_" in doc:
        import re as _re
        doc = _re.sub(r"HAILSTATS_([A-Z]{2})", lambda m: hail_state_html(m.group(1)), doc)
    if "ROOFDUE_TABLE" in doc: doc = doc.replace("ROOFDUE_TABLE", roofdue_table())
    if path in EXTRA_BLOCKS:
        _m = '<div class="wrap narrow prose"><h2>Related guides</h2>'
        if _m in doc: doc = doc.replace(_m, f'<div class="wrap narrow prose">{EXTRA_BLOCKS[path]}</div>\n' + _m, 1)
    if "RELATED" not in doc: return doc
    t = {u: x for u, x, _ in GUIDES}
    return doc.replace("RELATED", "".join(f'<a href="{u}">{t[u]}</a>' for u in RELATED.get(path, [])))

# ------------------------------------------------------------------ "Is my roof due?" checker data (assets/roofdue.json, read by assets/tools2.js)
def _roofdue_rows():
    """City key -> [name, ST, median year built, % built before 1980, hail level 0-2, hot climate 0/1, near the ocean 0/1]."""
    out = {}
    for r in RECS:
        c, st = r["n"], r["st"]; d = census_for(c, st)
        if not d or not d.get("yb"): continue
        h = HAIL["cities"].get(_hk(c, st)) if HAIL else None
        hp = _pct("h1", h["h1"]) if h and h["h1"] else 0
        kg = r.get("kg") or ""
        hot = 1 if kg[:1] == "A" or kg[:3] in ("BWh", "BSh") else 0
        coast = 1 if r.get("coast_km") is not None and r["coast_km"] <= 15 else 0
        out[f"{slug(c)}-{st.lower()}"] = [c, st, d["yb"], d.get("pre1980", 0), 2 if hp >= 75 else 1 if hp >= 50 else 0, hot, coast]
    return out
ROOFDUE = _roofdue_rows() if CENSUS else {}
if ROOFDUE:
    with open(os.path.join(ROOT, "assets", "roofdue.json"), "w", encoding="utf-8") as _f:
        json.dump(ROOFDUE, _f, separators=(",", ":"), sort_keys=True)

def roofdue_table():
    big = [(r, census_for(r["n"], r["st"])) for r in RECS]
    big = sorted([x for x in big if x[1] and x[1].get("hu", 0) >= 40000], key=lambda x: (-x[1]["pre1980"], x[1]["yb"]))[:15]
    rows = "".join(f'<tr><td><a href="{city_path(r["n"], r["st"])}">{r["n"]}, {r["st"]}</a></td><td>{d["pre1980"]}%</td><td>{d["yb"]}</td>'
                   f'<td><a href="{ROOFDUE_PATH}?c={slug(r["n"])}-{r["st"].lower()}">Check a roof here</a></td></tr>' for r, d in big)
    return (f'<table><thead><tr><th>City</th><th>Homes built before 1980</th><th>Median year built</th><th>Roof check</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p class="small">Cities with 40,000+ homes. Source: U.S. Census Bureau ACS {CENSUS["acs"]}. Full rankings: <a href="{HOME_AGE_PATH}">home age by city</a>.</p>')

import es  # Spanish section (/es/)
PAGES.extend(es.build(sys.modules[__name__]))
import partners  # partner referral program (/partners/) + embeddable calculator (/embed/)
PAGES.extend(partners.build(sys.modules[__name__]))
import datahub  # open roof-risk data hub (/roofing-data/) + its CSV downloads (growth experiment 2026-12-14)
PAGES.extend(datahub.build(sys.modules[__name__]))
import permitdata  # roof permit rules by city: table on /roof-replacement-permit/ + CSV + llms-full (growth experiment 2026-12-20)
permitdata.inject(sys.modules[__name__])
import solarcheck  # "Is your roof ready for solar?" widget on solar guides + PA/NJ/DE city pages (growth experiment 2026-12-21)

def main():
    for path, doc in LOC:
        PAGES.append((path, doc, "0.6" if path.count("/") > 3 or "-" in path.split("/")[2] else "0.7"))
    filled = [(path, solarcheck.inject(sys.modules[__name__], path, fill_related(path, doc))) for path, doc, _ in PAGES]
    print("solar check on", len(solarcheck.placed), "pages")
    DATES.update(page_dates(filled))
    try: google_noindex = set(json.load(open(os.path.join(ROOT, "tools", "noindex.json")))["paths"])
    except FileNotFoundError: google_noindex = set()
    if PREVIEW: google_noindex = set()
    gb = '<meta name="robots" content="index,follow,max-image-preview:large">'
    for path, doc in filled:
        if "RECENTCITIES" in doc: doc = doc.replace("RECENTCITIES", recent_cities(0 if path == "/" else 1, google_noindex))
        doc = stamp(es.alt_links(path, doc), DATES[path])
        if path in google_noindex:  # Google recovery plan (tools/indexing_plan.py): hidden from Google only
            doc = doc.replace(gb, gb + '\n<meta name="googlebot" content="noindex,follow">', 1)
        d = os.path.join(ROOT, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(rebase(doc).replace("$2,000,001", "$2,000,000+"))  # 2,000,001 is the Census top code for "over $2 million"
    partners.write_extra(sys.modules[__name__], ROOT)
    datahub.write_extra(sys.modules[__name__], ROOT)
    permitdata.write_extra(sys.modules[__name__], ROOT)
    import ask  # /ask/ one-step help page for social conversations (growth experiment 2026-12-17; noindex, not in sitemap)
    ask.write_extra(sys.modules[__name__], ROOT)
    open(os.path.join(ROOT, "404.html"), "w").write(rebase(page("/404.html", "Page not found | Bedrock Roof", "Page not found.", notfound)))
    sm = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{DATES[p]['mod']}</lastmod><priority>{pr}</priority></url>" for p, _, pr in PAGES if p not in google_noindex)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    # Temporary recrawl list (2026-12-22): Google crawls only ~25 pages a day here, so it hasn't yet seen the googlebot
    # noindex on the hidden city pages. A separate sitemap of just those pages prompts the recrawl (they stay out of
    # sitemap.xml). Honest lastmod: the noindex went live 2026-12-17. Remove once GSC shows them excluded, or by the date below.
    recrawl = sorted(p for p, _, _ in PAGES if p in google_noindex) if TODAY < "2027-03-01" else []
    rf = os.path.join(ROOT, "sitemap-recrawl.xml")
    if recrawl:
        rx = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{max(DATES[p]['mod'], '2026-12-17')}</lastmod></url>" for p in recrawl)
        open(rf, "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{rx}</urlset>\n')
    elif os.path.exists(rf): os.remove(rf)
    bots = ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended", "Applebot"]
    rb = "User-agent: *\nDisallow: /\n" if PREVIEW else "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n" + (f"Sitemap: {SITE}/sitemap-recrawl.xml\n" if recrawl else "")
    open(os.path.join(ROOT, "llms.txt"), "w").write(llms())
    open(os.path.join(ROOT, "llms-full.txt"), "w").write(llms_full())
    open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY)
    # Google Search Console ownership file; keep it or verification is lost
    open(os.path.join(ROOT, "google1dfcdf84782c73c9.html"), "w").write("google-site-verification: google1dfcdf84782c73c9.html")
    open(os.path.join(ROOT, "robots.txt"), "w").write(rb)
    # State price table for the instant estimate shown on step 2 of the quote form (assets/site.js)
    pr = {st: [STATES[st][0], state_money(STATE_NOTES[st]["rpp"])["avg"], state_money(STATE_NOTES[st]["rpp"])["rep"]] for st in STATES if st in STATE_NOTES}
    open(os.path.join(ROOT, "assets", "prices.json"), "w").write(json.dumps(pr, separators=(",", ":")))
    print("built", len(PAGES) + 1, "pages; preview mode" if PREVIEW else "; launch mode")

if __name__ == "__main__":
    main()
