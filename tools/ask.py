"""/ask/ one-step help page (growth experiment 2026-12-17).

Why: our only real lead conversations come from Facebook, and the full quote form is too heavy for someone mid-chat.
Social replies link bedrockroof.com/ask/?src=<channel> (e.g. fb-page, pinterest, quora). One screen, one submit:
ZIP, phone or email, and what's going on. Saves as a normal lead (same Supabase signups row + FormSubmit email as the
quote form, see assets/ask.js) with source "bedrock-<src>|<visitor>|/ask/" (src defaults to "ask").

Landing page only: noindex, not in the sitemap, no nav links above the form. Clarity events: ask_view, ask_started,
ask_invalid, ask_submit_attempt, ask_submitted, ask_failed (plus quote_submitted on success), tag ask_src.
Solar flag (2026-12-19): "solar" chip + "also interested in solar" checkbox -> email subject/Supabase name SOLAR,
source ends "|solar=1", Clarity ask_solar_selected / ask_solar_lead_submitted.
Prefilled links (2026-12-25): /ask/?src=fb-dm&zip=08002&k=leak (k = a NEEDS key below; never put a name, phone or notes in a
link). Clarity ask_prefill.
Town links (2026-12-27): /ask/?src=fb-dm&c=cherry-hill-nj&k=leak (c = the /roofers/ slug). The page then says "Roof help in
Cherry Hill, NJ", needs no ZIP, and lists that town's sourced permit answer and local notes under the form, so a stranger who
got the link in a chat sees it is about their town. Data: /ask/towns/<state>.json, written by write_extra from tools/cityfacts.
Clarity: ask_town_shown, ask_town_link, ask_town_submitted, tag ask_town.
Every town (2026-12-28): c= also works for the ~35,000 places we have no page for (/ask/places/<state>.json from
tools/placenames.json, Census names). They get the headline and any statewide rule (staterules.py), no local facts; a name
shared by places far apart still asks for the ZIP. Clarity: ask_town_fallback (also fires ask_town_shown), ask_town_unknown.
 The thank-you box offers a neighbor link, /ask/?src=neighbor (RTshare in site.js, share_neighbor).
"""
import hashlib, json, os, re, unicodedata

import permitfindings as pf
import staterules

PATH = "/ask/"

NEEDS = [("leak", "repair", "A leak"), ("storm", "storm", "Storm or hail damage"), ("shingles", "repair", "Missing or loose shingles"),
         ("old", "replacement", "Old roof, may need a new one"), ("commercial", "COMMERCIAL", "A business or commercial roof"),
         ("solar", "solar", "Roof check before solar panels"),
         ("other", "inspection", "Something else")]

CSS = """body{background:#f3f5f8}.ask{max-width:520px;margin:0 auto;padding:18px 14px 40px}
.ask .top1{display:flex;align-items:center;gap:8px;margin:0 0 14px}.ask .top1 span{font-weight:800;font-size:18px;color:#12294a}.ask .top1 b{color:#c98a12}
.ask h1{font-size:26px;line-height:1.2;margin:0 0 6px}.ask .sub{margin:0 0 16px;color:#4a5566;font-size:16px}
.ask form{background:#fff;border:1px solid #e3e8ef;border-radius:14px;padding:18px 16px}
.ask label{display:block;font-weight:700;font-size:15px;margin:14px 0 6px}.ask label:first-child{margin-top:0}.ask .opt{font-weight:400;color:#5f6a7a}
.ask input[type=text],.ask input[type=tel],.ask input[type=email],.ask textarea{width:100%;box-sizing:border-box;padding:13px 14px;font:inherit;font-size:16px;border:1px solid #cfd6e0;border-radius:9px;background:#fff;color:#0c1c33}
.ask textarea{min-height:96px;resize:vertical}.ask input:focus,.ask textarea:focus{outline:0;border-color:#1c3a66;box-shadow:0 0 0 3px rgba(28,58,102,.15)}
.ask .chips{display:flex;flex-wrap:wrap;gap:8px}.ask .chips label{margin:0;font-weight:600;font-size:14px}
.ask .chips input{position:absolute;opacity:0;pointer-events:none}.ask .chips span{display:inline-block;padding:9px 12px;border:1px solid #cfd6e0;border-radius:99px;background:#fff;cursor:pointer}
.ask .chips input:checked+span{border-color:#1c3a66;background:#eef3fa;color:#12294a;box-shadow:inset 0 0 0 1px #1c3a66}.ask .chips input:focus-visible+span{outline:2px solid #1c3a66;outline-offset:2px}
.ask .two{display:grid;grid-template-columns:1fr 1fr;gap:10px}.ask .or{font-size:13px;color:#5f6a7a;margin:6px 0 0}
.ask .btn{width:100%;margin-top:18px;padding:16px;font-size:17px}.ask .okbox{background:#fff;border:1px solid #e3e8ef;border-radius:14px;padding:26px 18px;text-align:center}
.ask .trust{list-style:none;padding:0;margin:16px 0 0;font-size:14px;color:#4a5566}.ask .trust li{margin:6px 0}.ask .trust li:before{content:"\\2713  ";color:#1f7a4d;font-weight:800}
.ask .pf{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#eef3fa;border-radius:9px;padding:6px 6px 6px 12px;font-weight:700;font-size:15px;color:#12294a}.ask .pf[hidden],.ask .short .pfh{display:none}
.ask .pf button{border:0;background:none;font:inherit;font-weight:600;color:#1c3a66;text-decoration:underline;padding:8px;cursor:pointer}
.ask .town{margin:18px 0 0;background:#fff;border:1px solid #e3e8ef;border-radius:14px;padding:16px}.ask .town h2{font-size:18px;margin:0 0 8px}.ask .town ul{margin:0;padding-left:18px;font-size:15px}.ask .town li{margin:8px 0}.ask .town[hidden]{display:none}
.ask .solchk{display:flex;margin-top:14px}.ask .foot2{margin-top:22px;font-size:12.5px;color:#5f6a7a;text-align:center}.ask .foot2 a{color:#5f6a7a}"""


def body(b):
    chips = "".join(f'<label><input type="radio" name="k" value="{k}" data-need="{n}"><span>{t}</span></label>' for k, n, t in NEEDS)
    return f"""<div class="ask"><div class="top1">{b.LOGO}<span>Bedrock<b>Roof</b></span></div>
<h1>Tell us what's wrong with your roof</h1>
<p class="sub">One short form. We'll pass it to one independent local roofer who can look at it, free. No account, no flood of calls.</p>
<form id="askf" novalidate data-tool="ask" data-clarity-mask="true">
<div class="pf" hidden><span></span><button type="button">Change</button></div>
<div class="pfh"><label>What's going on? <span class="opt">(tap one)</span></label><div class="chips" role="radiogroup">{chips}</div></div>
<label class="solchk"><input type="checkbox" name="sol" value="1"><span>Also interested in solar panels? <span class="opt">(we can pass it to one solar installer too)</span></span></label>
<div class="pfh"><label for="ak_m">Tell us a little more <span class="opt">(optional)</span></label>
<textarea id="ak_m" name="m" maxlength="600" placeholder="e.g. Water stain on the bedroom ceiling after last week's storm"></textarea>
<label for="ak_z">ZIP code <span class="opt" id="ak_zo"></span></label><input type="text" id="ak_z" name="z" inputmode="numeric" maxlength="5" autocomplete="postal-code" placeholder="e.g. 75201"></div>
<label for="ak_p">Mobile number <span class="opt">or email below</span></label><input type="tel" id="ak_p" name="p" autocomplete="tel" placeholder="(555) 555-0123">
<label for="ak_e">Email <span class="opt">(if you'd rather not give a number)</span></label><input type="email" id="ak_e" name="e" autocomplete="email" placeholder="you@example.com">
<label for="ak_n">First name <span class="opt">(optional)</span></label><input type="text" id="ak_n" name="n" autocomplete="given-name" maxlength="40">
<p class="err" role="alert" hidden></p>
<button class="btn" type="submit">Send to a local roofer</button>
<p class="fine">Free, no obligation. By sending, you agree that one local roofer (and, if you ask about solar, one solar installer) may call, text or email you about this request. See our <a href="/privacy/">privacy policy</a>.</p>
</form>
<div class="okbox" hidden><h2>Got it, thank you!</h2><p>We're passing your request to a local roofer now. Expect a call or text from them soon (usually within one business day). If water is coming in, put a bucket under the drip and move valuables away from it.</p><p><a href="/emergency-roof-tarp/">How to tarp a roof until the roofer arrives</a></p></div>
<section class="town" id="askt" hidden><h2></h2><ul></ul></section>
<ul class="trust"><li>Free for homeowners and businesses</li><li>One local roofer, not a lead auction</li><li>Anywhere in the U.S.</li></ul>
<p class="foot2"><a href="/">bedrockroof.com</a> &middot; <a href="/how-it-works/">How it works</a> &middot; <a href="/privacy/">Privacy</a></p></div>"""


def ask_page(b):
    js_v = hashlib.md5(open(os.path.join(b.ROOT, "assets", "ask.js"), "rb").read()).hexdigest()[:8]
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tell us what's wrong with your roof | Bedrock Roof</title>
<meta name="description" content="Describe your roof problem and get a call from one independent local roofer. Free, no obligation.">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{b.SITE}/get-quotes/">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css?v={b.CSS_V}"><style>{CSS}</style><script>document.documentElement.className+=" js"</script>{b.GA_TAG}
</head><body><main>{body(b)}</main>
<script src="/assets/site.js?v={b.JS_V}" defer></script><script src="/assets/ask.js?v={js_v}" defer></script></body></html>
"""


def towns(b):
    """{state: {slug: [name, permit answer or 0, source name, source url, [local note headings]]}} for every live city page.
    The permit answer is shown only where the official page plainly says yes or no (tools/permitfindings.py); a statewide rule wins."""
    live = {p for p, _, _ in b.PAGES} | {p for p, _ in b.LOC}
    out = {}
    for u in live:
        parts = u.strip("/").split("/")
        if len(parts) != 2 or parts[0] != "roofers": continue
        out[parts[1]] = None
    res = {}
    for (c, st) in b._POP:
        slug = b.city_path(c, st).strip("/").split("/")[-1]
        if slug not in out: continue
        f = b.CITYFACTS.get(f"{c}|{st}") or {}
        facts = [x.strip() for x in f.get("facts") or [] if x.strip()]
        permit, name, src = 0, "", ""
        if st in staterules.NOTE:
            permit, name, src = staterules.NOTE[st], "N.J.A.C. 5:23-2.7", staterules.NJ_REG
        elif facts and f.get("src") and f.get("faq") and pf.classify(facts, f"{c}|{st}") in ("yes", "no"):
            permit, name, src = f["faq"].strip(), f.get("src_name") or f["src"], f["src"]
        res.setdefault(st.lower(), {})[slug] = [f"{c}, {st}", permit, name, src, [n["h"] for n in f.get("notes") or [] if n.get("h")][:3]]
    return res


def name_key(s):
    """Same as key() in assets/ask.js: 'St. Marys', 'saint-marys' and 'st-marys' all match."""
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    for a, z in (("saint", "st"), ("mount", "mt"), ("fort", "ft")): s = re.sub(rf"\b{a}\b", z, s)
    return s.replace(" ", "")


def places(b, paged):
    """{state: {"n": names, "dup": shared names, "rule": [text, source name, source url]}} for the towns that have no page."""
    res = {}
    for st, v in json.load(open(os.path.join(b.ROOT, "tools", "placenames.json"), encoding="utf-8")).items():
        have = {name_key(s[:-3]) for s in paged.get(st.lower(), {})}
        dup = [n for n in v["dup"] if name_key(n) not in have]
        shared = {name_key(n) for n in v["dup"]}
        res[st.lower()] = {"n": [n for n in v["n"] if name_key(n) not in have | shared], "dup": dup}
        if st in staterules.NOTE: res[st.lower()]["rule"] = [staterules.NOTE[st], "N.J.A.C. 5:23-2.7", staterules.NJ_REG]
    return res


def write_extra(b, root):
    d = os.path.join(root, PATH.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(b.rebase(ask_page(b)))
    paged = towns(b)
    for name, data in (("towns", {st: dict(sorted(t.items())) for st, t in paged.items()}), ("places", places(b, paged))):
        os.makedirs(os.path.join(d, name), exist_ok=True)
        for st, t in data.items():
            with open(os.path.join(d, name, st + ".json"), "w", encoding="utf-8") as f:
                json.dump(t, f, ensure_ascii=False, separators=(",", ":"))
