"""Lead tools added 2026-12-10: roof quote fairness checker and roof damage insurance claim letter generator.
Both run in the browser (assets/tools2.js); nothing typed is sent anywhere unless the visitor asks for a roofer.
Each page: (path, title, h1, desc, intro, blurb, crumb, photo, body with WIDGET, faq, related, widget_html)."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _zr():
    s = open(os.path.join(ROOT, "assets", "site.js"), encoding="utf-8").read()
    m = re.search(r"var ZR='([^']+)'", s)
    return m.group(1) if m else ""

MATS = [("Asphalt shingles", "0,0", "asphalt"), ("Synthetic (composite) shingles", "4,10.8", "synthetic"),
        ("Wood shingles or shakes", "5,13.8", "wood"), ("Metal shingles or panels", "5,14.8", "metal"),
        ("Clay or concrete tile", "9,18.8", "tile"), ("Slate", "9,28.8", "slate")]

def _mat_opts():
    return "".join(f'<option value="{v}" data-k="{k}"{" selected" if i == 0 else ""}>{t}</option>' for i, (t, v, k) in enumerate(MATS))

def qcheck_widget():
    cfg = json.dumps({"zr": _zr()}, separators=(",", ":"))
    return f"""<div class="card calc tool2" id="tool" data-tool="qcheck">
<link rel="stylesheet" href="/assets/tools.css?v=TOOLS_CSS_V">
<h2>Check your roof quote</h2><p class="lead">Takes 30 seconds. Nothing you type is sent anywhere unless you ask for a roofer.</p>
<label for="qp">Price on the quote ($)</label><input id="qp" inputmode="decimal" maxlength="9" placeholder="e.g. 14500">
<div class="row"><div><label for="qs">Roof size</label><input id="qs" inputmode="numeric" maxlength="6" placeholder="e.g. 2400"></div>
<div><label for="qu">Size is in</label><select id="qu"><option value="sqft" selected>sq ft (roof)</option><option value="sq">squares</option><option value="house">sq ft (house)</option></select></div></div>
<p class="fine qs-help">Most quotes list the size in &ldquo;squares&rdquo; (1 square = 100 sq ft). Don't know it? Pick &ldquo;sq ft (house)&rdquo; and enter your home's living space.</p>
<div class="row qst" hidden><div><label for="qt">Stories</label><select id="qt"><option value="1" selected>1</option><option value="2">2</option><option value="3">3</option></select></div><div></div></div>
<label for="qm">Roofing material on the quote</label><select id="qm">{_mat_opts()}</select>
<div class="row"><div><label for="qj">Type of job</label><select id="qj"><option value="tear" selected>Tear off old roof + new roof</option><option value="over">New layer over the old roof</option></select></div>
<div><label for="qz">ZIP code <span class="opt">(for local prices)</span></label><input id="qz" inputmode="numeric" maxlength="5" placeholder="e.g. 75201"></div></div>
<label class="chk"><input type="checkbox" id="qx"> Steep roof (too steep to walk on)</label>
<button class="btn full" type="button" data-q-go>Check my quote</button>
<div class="q-out" aria-live="polite"></div>
<script type="application/json" class="t2-data">{cfg}</script>
<script src="/assets/tools2.js?v=TOOLS2_JS_V" defer></script></div>"""

CAUSES = [("hail", "Hail"), ("wind", "High wind"), ("hurricane", "A hurricane or tropical storm"), ("tree", "A fallen tree or limb"),
          ("ice", "Ice, snow or an ice dam"), ("other", "Another sudden event")]
SEEN = ["Missing, torn or creased shingles", "Dents on gutters, vents or flashing", "Granules washed into the gutters",
        "A leak or water stain inside", "Damaged siding, screens or windows", "Debris or a tree on the roof"]

def letter_widget():
    c = "".join(f'<option value="{k}">{t}</option>' for k, t in CAUSES)
    s = "".join(f'<label class="chk"><input type="checkbox" name="ls" value="{t}"> {t}</label>' for t in SEEN)
    return f"""<div class="card calc tool2" id="tool" data-tool="letter">
<link rel="stylesheet" href="/assets/tools.css?v=TOOLS_CSS_V">
<h2>Write your claim letter</h2><p class="lead">Fill in what you know and leave the rest blank. Everything stays on your device.</p>
<div class="row"><div><label for="ln">Your name</label><input id="ln" maxlength="80" autocomplete="name"></div>
<div><label for="li">Insurance company</label><input id="li" maxlength="80" placeholder="e.g. State Farm"></div></div>
<label for="la">Property address</label><input id="la" maxlength="140" autocomplete="street-address">
<div class="row"><div><label for="lp">Policy number</label><input id="lp" maxlength="40"></div>
<div><label for="ld">Date of the storm or damage</label><input id="ld" type="date"></div></div>
<label for="lc">What caused the damage?</label><select id="lc">{c}</select>
<fieldset class="lseen"><legend>What have you noticed? <span class="opt">(tick any)</span></legend>{s}</fieldset>
<label for="lt">Temporary repairs you made <span class="opt">(optional, e.g. &ldquo;tarped the back slope on 12/3&rdquo;)</span></label><input id="lt" maxlength="160">
<div class="row"><div><label for="lph">Your phone</label><input id="lph" maxlength="20" autocomplete="tel" inputmode="tel"></div>
<div><label for="le">Your email</label><input id="le" maxlength="80" autocomplete="email" inputmode="email"></div></div>
<button class="btn full" type="button" data-l-go>Write my letter</button>
<div class="l-out" aria-live="polite"></div>
<script src="/assets/tools2.js?v=TOOLS2_JS_V" defer></script></div>"""

QCHECK_BODY = """<div class="callout quick"><b>Quick answer:</b> A fair price for a typical asphalt shingle roof replacement is about <b>$4 to $11 per square foot</b> of roof (<b>$400 to $1,100 per square</b>), or around <b>$9,500</b> for an average home, adjusted for local labor costs. Metal, tile and slate cost more. Enter your quote below to see where it falls for your state. <span class="src">Price ranges: Angi data, as reported by NerdWallet.</span></div>
WIDGET
<h2>How to tell if a roof quote is fair</h2>
<p>Price alone doesn't tell you much. Two quotes for the same house can be thousands of dollars apart because they don't cover the same work. Before you compare prices, make sure each quote spells out:</p>
<ul><li><b>Roof size in squares</b> and how much extra they're ordering for waste (usually 10% to 15%).</li>
<li><b>Tear-off:</b> how many old layers come off and whether disposal is included.</li>
<li><b>Decking:</b> the price per sheet if rotten plywood has to be replaced. This is the most common surprise charge.</li>
<li><b>Underlayment, ice and water shield, drip edge and flashing:</b> new or reused, and which brand.</li>
<li><b>Ventilation:</b> ridge vent or box vents, and whether attic ventilation is being fixed.</li>
<li><b>Shingle line and warranty:</b> the exact product, the manufacturer warranty level and the roofer's own workmanship warranty in years.</li>
<li><b>Permit, cleanup and payment schedule.</b> Be wary of large deposits; see <a href="/roofer-deposit/">how much a roofer deposit should be</a>.</li></ul>
<h2>Red flags in a roofing quote</h2>
<ul><li>A single lump-sum number with no line items.</li><li>Pressure to sign today, or a &ldquo;discount&rdquo; that expires tonight.</li>
<li>Asking for full payment up front.</li><li>No license number, no proof of insurance, or no local address.</li>
<li>An offer to &ldquo;cover your deductible&rdquo; on an insurance job, which is illegal in many states.</li></ul>
<p>More: <a href="/roofing-estimate/">how to read a roofing estimate</a>, <a href="/questions-to-ask-a-roofer/">questions to ask a roofer</a> and <a href="/roofing-scams/">roofing scams to avoid</a>.</p>
<h2>How the checker works</h2>
<p>We work out the roof area (from squares, square feet, or your home's living space divided by stories plus 10% for overhangs and a typical pitch), multiply it by the national installed range for your material, and adjust that range for typical costs in your state. Steep roofs add about $1,000 to $3,000. A new layer over an old roof usually costs 15% to 20% less than a full tear-off. The result is a rule of thumb, not an appraisal: local demand after a big storm, access, decking repairs and premium products can all push a fair quote higher.</p>
<h2>Get a second quote to compare</h2>
<p>The surest way to know if a quote is fair is a second written quote for the same scope. <a href="#quote">Request one free</a> and we'll pass your request to one independent roofer serving your ZIP code. No obligation, and your number isn't sent to a list of contractors.</p>"""

QCHECK_FAQ = [
 ("How much should a new roof cost per square?", "For a typical asphalt shingle roof, about $400 to $1,100 per square (100 square feet) installed, including tear-off and labor. Metal often runs $600 to $1,600 per square and tile or slate more."),
 ("How many quotes should I get for a new roof?", "Two or three written quotes for the same scope is usually enough to see what a fair price looks like in your area."),
 ("Why is my roof quote so high?", "Common reasons are a steep or complicated roof, multiple old layers to tear off, decking replacement, premium shingles or extended warranties, and high demand after a storm. Ask the roofer to itemize the quote."),
 ("Is the cheapest roof quote the best one?", "Not always. A very low quote can leave out tear-off, underlayment, flashing, ventilation or permits, or come from an uninsured crew. Compare what each quote includes, not just the total."),
 ("Can I negotiate a roofing quote?", "Often, yes. You can ask about a different shingle line, scheduling in a slower season, or matching a competing written quote for the same scope."),
]

LETTER_BODY = """<p class="note"><i>General information, not legal or insurance advice. Your policy decides what's covered and how to report a claim.</i></p>
<div class="callout quick"><b>Quick answer:</b> A roof damage claim letter tells your insurer what happened, when, and where, asks them to open a claim and send an adjuster, and gives you a dated written record. Most insurers also let you start a claim by phone or in their app; sending a letter or email as well keeps a paper trail. Use the generator below, then send it by email or certified mail and keep a copy.</div>
WIDGET
<h2>Before you send it</h2>
<ol><li><b>Get the roof inspected first if you can.</b> A roofer's written findings and dated photos are the evidence adjusters look for, and they tell you whether the damage is bigger than your deductible. A <a href="#quote">free roof inspection</a> is the easiest way to get them.</li>
<li><b>Photograph everything from the ground:</b> shingles in the yard, dents on gutters, downspouts, vents and the AC unit, and any stains inside. Don't climb on the roof.</li>
<li><b>Prevent more damage</b> with a tarp and keep the receipts. Most policies expect you to, and many reimburse it. See <a href="/emergency-roof-tarp/">emergency roof tarps</a>.</li>
<li><b>Check your deductible.</b> Wind, hail and hurricane deductibles are often a percentage of your home's insured value. Our <a href="/roof-insurance-claim-checker/">claim checker</a> helps you judge whether filing makes sense.</li>
<li><b>Mind the deadline.</b> Many policies and some states limit how long after a storm you can file, often one to two years. Report promptly.</li></ol>
<h2>After you send it</h2>
<p>Write down the claim number and the adjuster's name. Ask to be home for the inspection and, ideally, have your roofer there too. Compare the adjuster's estimate line by line with your roofer's. If the claim is underpaid or denied, read <a href="/roof-claim-denied/">what to do if your roof claim is denied</a>, <a href="/recoverable-depreciation/">recoverable depreciation</a> and <a href="/public-adjuster-roof-claim/">when a public adjuster helps</a>.</p>"""

LETTER_FAQ = [
 ("Do I need to send a letter to file a roof claim?", "Usually not. Most insurers let you start a claim by phone, online or in an app. A letter or email adds a dated written record of when you reported the damage and what you asked for."),
 ("What should a roof damage claim letter include?", "Your name, policy number, property address, the date and cause of the damage, what you've noticed, any temporary repairs, a request to open a claim and schedule an adjuster, and how to reach you."),
 ("Should I get a roofer before or after I call insurance?", "Many homeowners get a free inspection first, so they know whether the damage is real and bigger than the deductible before filing. Either way, a roofer's photos and estimate help the claim."),
 ("How long do I have to file a roof damage claim?", "It depends on your policy and state. Many set limits of one to two years after the storm, and policies require prompt notice. Check your policy and report damage soon."),
]

DUE_MATS = [("Asphalt shingles, not sure which", "asphalt", 22), ("Architectural shingles (thick, layered look)", "arch", 25),
            ("3-tab shingles (flat, thin)", "3tab", 20), ("Metal", "metal", 50), ("Wood shakes", "wood", 30),
            ("Clay or concrete tile", "tile", 35), ("Slate", "slate", 80), ("Flat roof (TPO, EPDM, modified bitumen)", "flat", 20)]

def due_widget():
    m = "".join(f'<option value="{k}" data-life="{y}"{" selected" if i == 0 else ""}>{t}</option>' for i, (t, k, y) in enumerate(DUE_MATS))
    return f"""<div class="card calc tool2" id="tool" data-tool="due">
<link rel="stylesheet" href="/assets/tools.css?v=TOOLS_CSS_V">
<h2>Is your roof due?</h2><p class="lead">Takes 20 seconds. Uses Census home-age data and NOAA storm records for your city. Nothing you type is sent anywhere unless you ask for a roofer.</p>
<label for="dc">Your city</label><input id="dc" list="dcl" maxlength="60" autocomplete="address-level2" placeholder="Start typing, e.g. Dallas, TX"><datalist id="dcl"></datalist>
<p class="fine dc-help" hidden></p>
<div class="row"><div><label for="dy">Year your home was built <span class="opt">(optional)</span></label><input id="dy" inputmode="numeric" maxlength="4" placeholder="Leave blank to use the city median"></div>
<div><label for="dr">Has the roof been replaced?</label><select id="dr"><option value="orig" selected>No, it's the original roof</option><option value="yes">Yes</option><option value="ns">Not sure</option></select></div></div>
<div class="dry" hidden><label for="dry">Year the roof was replaced</label><input id="dry" inputmode="numeric" maxlength="4" placeholder="e.g. 2008"></div>
<label for="dm">Roof material</label><select id="dm">{m}</select>
<button class="btn full" type="button" data-d-go>Check my roof</button>
<div class="d-out" aria-live="polite"></div>
<script src="/assets/tools2.js?v=TOOLS2_JS_V" defer></script></div>"""

DUE_BODY = """<div class="callout quick"><b>Quick answer:</b> An asphalt shingle roof usually lasts about <b>20 to 25 years</b>, less in hot sun, hail country or salt air, and metal, tile and slate last much longer. If your home is over 20 years old and still has its original shingle roof, it's probably due for replacement or at least an inspection. Pick your city below to compare your roof with the homes around you.</div>
WIDGET
<h2>How the roof age check works</h2>
<p>We estimate your roof's age from the year it was replaced, or, for an original roof, the year your home was built. If you leave the year blank, we use the median year homes in your city were built, from the U.S. Census Bureau's American Community Survey (2020&ndash;2024). We compare that age with the typical life of your roof material, shortened for local conditions: frequent large hail in NOAA's storm records, a hot climate, or a home close to the ocean. The result is a rule of thumb. Ventilation, installation quality and past storm damage can make a real roof age faster or slower, which is why a free inspection is the surest answer.</p>
<h2>How long roofs last</h2>
<table><thead><tr><th>Roof material</th><th>Typical life</th><th>Shorter where</th></tr></thead><tbody>
<tr><td>3-tab asphalt shingles</td><td>15 to 20 years</td><td>Hot sun, hail, high wind</td></tr>
<tr><td>Architectural asphalt shingles</td><td>22 to 30 years</td><td>Hot sun, hail, poor attic ventilation</td></tr>
<tr><td>Metal</td><td>40 to 70 years</td><td>Salt air (fasteners and coatings)</td></tr>
<tr><td>Wood shakes</td><td>20 to 40 years</td><td>Damp, shaded roofs; wildfire areas</td></tr>
<tr><td>Clay or concrete tile</td><td>50+ years (underlayment 20 to 35)</td><td>Hail, foot traffic, Florida heat on the underlayment</td></tr>
<tr><td>Slate</td><td>75 to 100+ years</td><td>Failing flashing and fasteners</td></tr>
<tr><td>Flat roofs (TPO, EPDM, mod bit)</td><td>15 to 30 years</td><td>Ponding water, roof traffic</td></tr></tbody></table>
<p class="small">Typical ranges consistent with industry references such as InterNACHI's life expectancy chart. See <a href="/how-long-does-a-roof-last/">how long a roof lasts</a> for details.</p>
<h2>Cities where the most roofs are due</h2>
<p>These cities have the oldest housing among the larger places we cover: the highest share of homes built before 1980, according to the Census Bureau. Almost every one of those homes is on its second or third roof, and many of those roofs are due again.</p>
ROOFDUE_TABLE
<h2>Signs your roof is due, whatever its age</h2>
<ul><li>Curling, cracked or missing shingles, or bald patches where the granules are gone.</li><li>Lots of granules in the gutters.</li><li>Stains on ceilings, or daylight or damp spots in the attic.</li><li>A sagging ridge or soft spots.</li><li>Repeated leaks in different places, or repairs every year.</li></ul>
<p>More: <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a>, <a href="/roof-repair-or-replace/">repair or replace?</a> and <a href="/best-time-to-replace-roof/">the best time to replace a roof</a>.</p>
<h2>Get a free inspection to be sure</h2>
<p>A roofer can date your roof from the shingle type, permits and wear, and tell you how many years it has left. <a href="#quote">Request a free inspection</a> and we'll pass it to one independent roofer serving your ZIP code. No obligation, and your number isn't sent to a list of contractors.</p>"""

DUE_FAQ = [
 ("How do I know if my roof needs replacing?", "Start with its age: most asphalt shingle roofs need replacing after about 20 to 25 years, sooner in hot, hail-prone or coastal areas. Then look for curling or missing shingles, granules in the gutters, stains inside and repeated leaks. A free inspection confirms it."),
 ("How can I find out how old my roof is?", "Check your home purchase paperwork or inspection report, ask the previous owner, or search your city or county's building permit records for a re-roof permit. A roofer can also estimate the age from the shingle type and wear."),
 ("Is a 20 year old roof due for replacement?", "For a 3-tab asphalt shingle roof, usually yes. An architectural shingle roof may have a few more years, and metal, tile or slate roofs can last decades longer. Insurers in some states also start limiting coverage on roofs around 15 to 20 years old."),
 ("Does homeowners insurance cover an old roof?", "Many insurers pay only the depreciated value on older roofs, or decline to renew homes with roofs over about 15 to 20 years old. Storm damage may still be covered. See our guide to <a href=\"/old-roof-insurance/\">old roofs and insurance</a>."),
]

TOOLS = [
 ("/roof-quote-checker/", "Is My Roof Quote Fair? Free Roof Quote Checker | Bedrock Roof", "Is your roof quote fair? Free roof quote checker",
  "Enter the price, size and material on your roofing quote to see if it's fair, high or low for your state, plus what a good quote should include.",
  "Enter the price, roof size and material from your quote to see whether it's fair for your state, and what a good roofing quote should include.",
  "Check whether a roofing quote is fair for your area.", "Roof quote checker", "home5", QCHECK_BODY, QCHECK_FAQ,
  ["/roofing-estimate/", "/roof-replacement-cost/", "/roof-cost-calculator/", "/questions-to-ask-a-roofer/"], qcheck_widget),
 ("/roof-insurance-claim-letter/", "Roof Damage Insurance Claim Letter: Free Template Generator | Bedrock Roof", "Roof damage insurance claim letter: free template generator",
  "Free roof damage claim letter generator: fill in your policy, storm date and damage to get a ready-to-send notice of claim letter for your insurer.",
  "Fill in your policy details, the storm date and what you've noticed to get a ready-to-send roof damage claim letter for your insurance company.",
  "Write a ready-to-send roof damage claim letter.", "Roof claim letter generator", "roofsky", LETTER_BODY, LETTER_FAQ,
  ["/roof-insurance-claim/", "/roof-insurance-claim-checker/", "/roof-claim-denied/", "/hail-damage-roof/"], letter_widget),
 ("/is-my-roof-due/", "Is My Roof Due for Replacement? Free Roof Age Check by City | Bedrock Roof", "Is your roof due for replacement? Free roof age check by city",
  "Check if your roof is due for replacement: compare its age with Census home-age data and NOAA hail records for your city, and see how many years it has left.",
  "Pick your city and roof type to see how old your roof likely is, how long roofs last there, and whether it's due for replacement.",
  "See if your roof is due, using your city's home age and storm data.", "Is my roof due?", "home5", DUE_BODY, DUE_FAQ,
  ["/how-long-does-a-roof-last/", "/signs-you-need-a-new-roof/", "/roof-life-calculator/", "/best-time-to-replace-roof/"], due_widget),
]

PROMOS = {
 "/roof-replacement-cost/": "/roof-quote-checker/", "/roofing-estimate/": "/roof-quote-checker/", "/questions-to-ask-a-roofer/": "/roof-quote-checker/",
 "/choosing-a-roofer/": "/roof-quote-checker/", "/roofing-contract/": "/roof-quote-checker/", "/metal-roof-cost/": "/roof-quote-checker/",
 "/roofing-scams/": "/roof-quote-checker/", "/roofer-deposit/": "/roof-quote-checker/", "/tile-roof-cost/": "/roof-quote-checker/",
 "/slate-roof-cost/": "/roof-quote-checker/", "/roof-financing/": "/roof-quote-checker/",
 "/roof-claim-denied/": "/roof-insurance-claim-letter/", "/public-adjuster-roof-claim/": "/roof-insurance-claim-letter/",
 "/roof-leak-insurance/": "/roof-insurance-claim-letter/", "/wind-damage-roof/": "/roof-insurance-claim-letter/",
 "/recoverable-depreciation/": "/roof-insurance-claim-letter/", "/tree-fell-on-roof/": "/roof-insurance-claim-letter/",
 "/shingle-matching-insurance/": "/roof-insurance-claim-letter/", "/roof-claim-vs-paying-out-of-pocket/": "/roof-insurance-claim-letter/",
 "/ice-storm-roof-damage/": "/roof-insurance-claim-letter/", "/commercial-roof-insurance-claim/": "/roof-insurance-claim-letter/",
 "/how-long-does-a-roof-last/": "/is-my-roof-due/", "/signs-you-need-a-new-roof/": "/is-my-roof-due/", "/best-time-to-replace-roof/": "/is-my-roof-due/",
 "/old-roof-insurance/": "/is-my-roof-due/", "/selling-house-old-roof/": "/is-my-roof-due/", "/roof-inspection/": "/is-my-roof-due/",
}
PROMO_TEXT = {
 "/roof-quote-checker/": ("Already have a quote?", "Check if it's fair in 30 seconds"),
 "/roof-insurance-claim-letter/": ("Filing a claim?", "Write your roof damage claim letter free"),
 "/is-my-roof-due/": ("How old is your roof?", "Check if it's due, using your city's home-age data"),
}

def promo(target):
    a, b = PROMO_TEXT[target]
    return f'<p class="toolpromo"><b>{a}</b> <a href="{target}">{b} &rarr;</a></p>'
