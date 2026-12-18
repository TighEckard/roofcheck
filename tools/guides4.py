"""High-intent service hub pages (added 2026-11-30).
Built for searches Google already shows us for in Search Console (e.g. "asphalt roof near me",
"rubber roofing contractors near me", "pvc roofing contractors", "emergency roof tarping",
"roof renewal", "residential roofing"). No invented prices or stats: the asphalt cost section (12-11) uses the cited NerdWallet/Angi range used sitewide."""

FIND = '<p>Looking for a roofer in a specific place? <a href="/roofers/">Find your city or state</a>, or just enter your ZIP code on the form below.</p>'

NACHI = '<a href="https://www.nachi.org/life-expectancy.html" rel="nofollow noopener">InterNACHI, estimated life expectancy chart</a>'
RO = '<a href="https://roofobservations.com/asphalt-shingle-rejuvenation-treatments/" rel="nofollow noopener">Roof Observations</a>'
RC = '<a href="https://www.roofingcontractor.com/articles/101554-eco-roof-sprays-promise-longer-life-less-waste" rel="nofollow noopener">Roofing Contractor</a>'
NW = '<a href="https://www.nerdwallet.com/home-ownership/home-improvement/learn/roof-replacement-cost" rel="nofollow noopener">NerdWallet</a>'

def _resto_rows():
    out = []
    for a in (1500, 2000, 2500, 3000):
        r = lambda x: int(round(x / 100) * 100)
        out.append(f"<tr><td>{a:,} sq ft</td><td>${r(a*0.8):,} to ${r(a*1.25):,}</td><td>${r(a*4):,} to ${r(a*11):,}</td></tr>")
    return "".join(out)


import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from places import STATES as _STATES, slug as _slug
from states2 import STATE_NOTES as _SN

def _asphalt_size_rows():
    """Installed asphalt cost by roof area at $4 to $11 per sq ft (NerdWallet, from Angi data)."""
    r = lambda x: int(round(x / 100) * 100)
    out = []
    for a, home in ((1000, "about 800 sq ft, one story"), (1500, "about 1,200 sq ft, one story"), (2000, "about 1,600 sq ft, one story"),
                    (2500, "about 2,000 sq ft, one story"), (3000, "about 2,400 sq ft, one story"), (4000, "about 3,200 sq ft, one story")):
        out.append(f"<tr><td>{a:,} sq ft ({a // 100} squares)</td><td>{home}</td><td>${r(a*4):,} to ${r(a*11):,}</td></tr>")
    return "".join(out)

def _asphalt_state_rows():
    """$4 to $11 per sq ft scaled by each state's BEA Regional Price Parity; 2,000 sq ft of roof."""
    out = []
    for st in sorted(_STATES, key=lambda k: _STATES[k][0]):
        nm = _STATES[st][0]; f = _SN[st]["rpp"] / 100
        lo, hi = 4 * f, 11 * f
        out.append(f'<tr><td><a href="/roofers/{_slug(nm)}/">Asphalt shingle roofers in {nm}</a></td><td>${lo:.2f} to ${hi:.2f}</td>'
                   f'<td>${int(round(2000*lo/100)*100):,} to ${int(round(2000*hi/100)*100):,}</td></tr>')
    return "".join(out)


def _resi_state_rows():
    """Typical new home roof and repair by state (same BEA RPP-scaled numbers as /roof-replacement-cost/) + license check."""
    from local import STATE_LICENSE as _SL
    out = []
    for st in sorted(_STATES, key=lambda k: _STATES[k][0]):
        nm = _STATES[st][0]; f = _SN[st]["rpp"] / 100
        avg = int(round(9500 * f / 500) * 500); rep = int(round(1155 * f / 50) * 50)
        lic = _SL.get(st, "").split(". ")[0].rstrip(".") + "."
        out.append(f'<tr><td><a href="/roofers/{_slug(nm)}/">Residential roofers in {nm}</a></td><td>${avg:,}</td><td>${rep:,}</td><td>{lic}</td></tr>')
    return "".join(out)

# Same tuple shape as guides2.G2:
# (path, title tag, h1, meta description, intro, body html, crumb, photo key, faq list, guide-list blurb, related paths)
G4 = [
("/asphalt-shingle-roofing/", "Asphalt Shingle Roofing Near Me: 2026 Cost per Sq Ft & Free Local Quotes",
 "Asphalt shingle roofing near you: cost and free local quotes",
 "Asphalt shingle roof cost: about $4 to $11 per sq ft installed, $400 to $1,100 per square. Prices by roof size and state, plus a free quote from a local shingle roofer.",
 "Most U.S. homes have asphalt shingles. Here's how to get a fair price on a new shingle roof or a repair from a local roofer.",
 f"""<div class="callout quick"><b>Quick answer:</b> Asphalt shingles are the most common roof on U.S. homes because they cost the least up front and almost any roofer can install and repair them. Most new installs today use architectural (dimensional) shingles, which usually last longer and carry higher wind ratings than basic 3-tab. Enter your ZIP code below and an independent local roofer will contact you for a free inspection and quote.</div>
<h2>What a shingle roofer can do for you</h2><ul>
<li><b>Full roof replacement</b>: tear-off, decking repair, underlayment, flashing, ventilation and new shingles.</li>
<li><b>Shingle repair</b>: replacing blown-off, cracked or hail-bruised shingles and resealing flashing.</li>
<li><b>Leak repair</b>: finding where water gets in (often flashing, vent boots or valleys, not the shingles themselves).</li>
<li><b>Storm and insurance help</b>: photos and a written estimate you can give your insurer.</li></ul>
<h2>3-tab vs. architectural shingles</h2><p>3-tab shingles are flat, single-layer and the cheapest option. Architectural shingles are thicker and layered, look more like wood shake, and generally come with longer warranties and higher wind ratings. In hail country, ask about Class 4 impact-resistant shingles, which some insurers discount. See <a href="/architectural-vs-3-tab-shingles/">3-tab vs architectural</a> and <a href="/impact-resistant-shingles/">Class 4 shingles</a>.</p>
<h2>What a fair shingle roof quote includes</h2><ol>
<li>The exact shingle brand and line, and the color.</li>
<li>Tear-off of how many layers, and disposal.</li>
<li>A per-sheet price for replacing rotten decking, in writing.</li>
<li>Underlayment type, ice and water shield where needed, drip edge and new flashing.</li>
<li>Ventilation (ridge vent, intake) and pipe boots.</li>
<li>The manufacturer warranty and the roofer's own workmanship warranty.</li>
<li>Permit and cleanup.</li></ol>
<h2 id="cost">How much does an asphalt shingle roof cost?</h2><p>A new asphalt shingle roof costs about <b>$4 to $11 per square foot</b> of roof installed, or <b>$400 to $1,100 per roofing square</b> (100 sq ft), including tear-off, underlayment and labor. The national average for a full roof replacement is about <b>$9,500</b>. 3-tab shingles sit at the low end of that range, architectural shingles in the middle, and Class 4 impact-resistant shingles at the top. <span class="src">Source: <a href="https://www.nerdwallet.com/home-ownership/home-improvement/learn/roof-replacement-cost" rel="nofollow noopener">NerdWallet</a>, from Angi data.</span></p>
<table><thead><tr><th>Roof area</th><th>Typical home (footprint)</th><th>Asphalt shingle roof cost</th></tr></thead><tbody>{_asphalt_size_rows()}</tbody></table>
<p>Roof area is larger than floor area: a 1,600 sq ft one-story house has about 2,000 sq ft of roof once overhangs and pitch are counted, while a two-story home with the same floor area has about half as much roof. Steep pitch, extra layers to tear off, rotted decking and lots of valleys or skylights push the price up. Get a number for your own house with the <a href="/roof-cost-calculator/">roof cost calculator</a>, or see <a href="/roof-replacement-cost/">roof replacement cost</a> for every material.</p>
<h2 id="by-state">Asphalt shingle roof cost by state</h2><p>Labor and materials cost more in some states than others. This table scales the national $4 to $11 per square foot range by each state's overall price level (U.S. Bureau of Economic Analysis Regional Price Parities), so treat it as a rough guide, not a quote. Click a state to find asphalt shingle roofers near you, local storm risks and licensing rules.</p>
<table class="snap"><thead><tr><th>State</th><th>Per sq ft</th><th>2,000 sq ft roof</th></tr></thead><tbody>{_asphalt_state_rows()}</tbody></table>
<p>Already have a quote? Check it with the <a href="/roof-quote-checker/">roof quote checker</a>, or send it to us and we'll tell you what to ask about it, free.</p>
<h2>Repair or replace your shingle roof?</h2><p>A repair makes sense when damage is limited to one area and the roof has years left. Replacement makes sense when shingles are curling, cracking or shedding granules across the roof, or when leaks keep coming back. See <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a> and <a href="/roof-repair-or-replace/">repair or replace</a>.</p>
{FIND}""",
 "Asphalt shingle roofing", "shingles",
 [("How do I find an asphalt shingle roofer near me?", "Enter your ZIP code on the form on this page. We pass your request to an independent roofer serving your area, who will contact you to set up a free inspection and quote. It's free and there's no obligation."),
  ("How long does an asphalt shingle roof last?", "Roughly 15 to 30 years, depending on the shingle, the installation, attic ventilation and your climate. Heat, hail and high winds shorten it."),
  ("Can new shingles go over old ones?", "Some local codes allow one overlay layer, but many roofers recommend a full tear-off so they can inspect and repair the decking underneath. See our overlay vs tear-off guide."),
  ("Are architectural shingles worth it?", "For most homes, yes. They cost a bit more than 3-tab but usually last longer, look better and resist wind better, and many manufacturers have moved most of their lines to them."),
  ("How much does an asphalt shingle roof cost?", "About $4 to $11 per square foot of roof installed, or $400 to $1,100 per square (100 sq ft), according to NerdWallet from Angi data. On 2,000 sq ft of roof, about the size of a 1,600 sq ft one-story house, that's roughly $8,000 to $22,000. Prices run higher in high-cost states and on steep or complex roofs."),
  ("How much do asphalt shingles cost per square?", "About $400 to $1,100 per roofing square installed. A square is 100 square feet of roof surface, and most homes need 15 to 30 squares.")],
 "Cost per sq ft, prices by state, 3-tab vs architectural and free local quotes.",
 ["/architectural-vs-3-tab-shingles/", "/roof-replacement-cost/", "/roof-overlay-vs-tear-off/", "/impact-resistant-shingles/"]),

("/flat-roof-repair/", "Flat Roof Repair & Rubber Roofing Contractors: EPDM, TPO, PVC | Bedrock Roof",
 "Flat roof repair and replacement: rubber (EPDM), TPO and PVC roofers",
 "Free quotes from local flat roof contractors for EPDM rubber, TPO, PVC and modified bitumen roofs on homes and commercial buildings. Leak causes, repair vs replace, coatings.",
 "For homes with flat or low-slope sections and for commercial buildings: how to get a flat roof leak fixed or the whole roof replaced.",
 f"""<div class="callout quick"><b>Quick answer:</b> Most flat and low-slope roofs are EPDM (rubber), TPO, PVC or modified bitumen. Leaks usually start at seams, flashing around edges and rooftop equipment, or where water ponds. A flat roof contractor can often repair one area, restore the roof with a coating if it's sound, or replace it if it's worn out. Enter your ZIP code below for a free inspection and quote from an independent local roofer.</div>
<h2>Which flat roof do you have?</h2><ul>
<li><b>EPDM (rubber)</b>: usually black, with glued or taped seams. Common in colder climates and on home additions and garages.</li>
<li><b>TPO</b>: usually white, with heat-welded seams. Very common on newer commercial roofs.</li>
<li><b>PVC</b>: heat-welded and resistant to grease and chemicals, so it's common on restaurants.</li>
<li><b>Modified bitumen</b>: asphalt-based rolls, often on smaller flat roofs and porches.</li>
<li><b>Built-up (tar and gravel)</b>: layers of bitumen and felt, found on older buildings.</li></ul>
<p>Not sure? A roofer can tell from photos or a short visit. Compare them in <a href="/flat-roof-types/">flat roof types</a> and <a href="/tpo-vs-epdm/">TPO vs EPDM vs PVC</a>.</p>
<h2>Common causes of flat roof leaks</h2><ol>
<li><b>Ponding water</b> that sits for days after rain and finds weak spots.</li>
<li><b>Open or failed seams</b> in the membrane.</li>
<li><b>Flashing</b> at walls, edges, skylights, drains and HVAC curbs.</li>
<li><b>Punctures</b> from foot traffic, tools or storm debris.</li>
<li><b>Clogged drains and scuppers.</b></li></ol>
<h2>Repair, coat or replace?</h2><p>A local repair fits when the problem is one seam, one penetration or one damaged area. A <a href="/commercial-roof-coatings/">roof coating</a> can extend the life of a membrane that is still mostly dry and sound. Replacement makes sense when the insulation underneath is wet across large areas or the membrane is failing everywhere. A good contractor will explain which of the three applies and why, and many use moisture scans on larger roofs.</p>
<h2>Homes and commercial buildings</h2><p>We connect homeowners (porches, additions, garages, flat-roof houses) and owners and managers of commercial buildings, apartments and HOAs with independent roofers. For a building, choose "Commercial" or "Apts / HOA" on the form. See also <a href="/commercial-roof-leak/">commercial roof leak: what to do first</a>.</p>
{FIND}""",
 "Flat roof repair", "roofsky",
 [("Who repairs rubber (EPDM) roofs near me?", "Many roofers who do commercial or low-slope work repair EPDM. Enter your ZIP code on this page and we'll pass your request to an independent roofer serving your area for a free inspection and quote."),
  ("Can a flat roof be repaired instead of replaced?", "Often, yes. Seams, flashing and punctures can usually be repaired. If the roof is sound but aging, a coating may add years. Replacement is usually needed when the insulation underneath is wet over large areas."),
  ("How long does a flat roof last?", "Roughly 15 to 30 years depending on the system, installation quality and drainage. Roofs where water ponds for days tend to wear out sooner."),
  ("Is TPO or EPDM better?", "Neither is best everywhere. TPO is white and reflective, which suits hot climates. EPDM is a durable rubber with a long track record, popular in cold climates. Installation quality matters as much as the membrane.")],
 "EPDM, TPO and PVC leaks, repair vs coating vs replacement.",
 ["/flat-roof-types/", "/tpo-vs-epdm/", "/commercial-roof-coatings/", "/commercial-roof-leak/"]),

("/emergency-roof-repair/", "Emergency Roof Repair & Tarping: What to Do Right Now | Bedrock Roof",
 "Emergency roof repair and tarping: what to do right now",
 "Roof leaking or damaged after a storm? Step-by-step what to do in the first hours, how emergency tarping works, insurance tips, and how to reach a local roofer fast.",
 "A leak, missing shingles or a tree on the roof? Here's what to do in the first hours, and how to get a roofer out to tarp it.",
 f"""<div class="callout quick"><b>Quick answer:</b> First make sure everyone is safe and stay off a wet or damaged roof. Catch the water inside, take photos and video of the damage, then get the damaged area covered with a tarp to stop more water getting in. Most home insurance policies expect you to take reasonable steps to prevent further damage, so keep every receipt. Enter your ZIP code below and choose "Storm damage" or "Repair or leak" and a local roofer will contact you.</div>
<h2>The first hour: step by step</h2><ol>
<li><b>Safety first.</b> If water is near light fixtures or outlets, switch off power to that area at the breaker. If a tree hit the house or the ceiling is sagging, keep people out of that room. Call 911 for downed power lines or structural danger.</li>
<li><b>Catch the water.</b> Buckets, towels and a tarp on the floor. If a ceiling is bulging with water, a small hole in the lowest point (with a bucket under it) can stop a bigger collapse.</li>
<li><b>Document it.</b> Photos and video of the roof from the ground, the ceiling, the attic and any damaged belongings, before cleanup.</li>
<li><b>Get it tarped.</b> A roofer can tarp the damaged area so it stays dry until a permanent repair. Don't climb a wet or steep roof yourself.</li>
<li><b>Call your insurer</b> if you plan to make a claim, and keep receipts for tarping and cleanup.</li></ol>
<h2>How emergency tarping works</h2><p>The roofer stretches a heavy tarp over the damaged area and past the ridge, then fastens it with boards so wind can't get under it. It's a temporary fix meant to keep water out until a proper repair or replacement. More detail in our <a href="/emergency-roof-tarp/">emergency roof tarp guide</a>.</p>
<h2>After the emergency</h2><ul>
<li>Get a written estimate for the permanent repair, with photos.</li>
<li>If you file a claim, a roofer can meet the adjuster to point out damage. See <a href="/roof-insurance-claim/">roof insurance claims</a>.</li>
<li>Watch out for door-knockers who show up right after a storm asking for a deposit or for you to sign over your claim. See <a href="/roofing-scams/">roofing scams</a>.</li></ul>
<h2>Commercial buildings</h2><p>For a leaking commercial roof, protect inventory and equipment, check drains for clogs, and note when and where water appears. Choose "Commercial" on the form. See <a href="/commercial-roof-leak/">commercial roof leak</a>.</p>
{FIND}""",
 "Emergency roof repair", "roofsky",
 [("Who can tarp my roof right now?", "Many local roofers offer emergency tarping. Enter your ZIP code on this page and choose \"Storm damage\" or \"Repair or leak\" and we'll pass your request to an independent roofer serving your area. For danger to life, call 911 first."),
  ("Does insurance pay for emergency roof tarping?", "Often, when the damage came from a covered event like wind, hail or a fallen tree, because policies usually expect you to prevent further damage. Keep the receipt and photos. Coverage is always your insurer's decision."),
  ("Should I tarp the roof myself?", "Only if it's dry, low-pitched and safe. Falls from roofs cause serious injuries, and wet or steep roofs are dangerous. A roofer has the gear to do it safely."),
  ("How long can a roof tarp stay on?", "A well-fastened tarp is a short-term fix, typically meant to last weeks, not months. Book the permanent repair as soon as you can, since sun and wind wear tarps out.")],
 "The first hour after a leak or storm, tarping and insurance.",
 ["/emergency-roof-tarp/", "/storm-damage/", "/roof-insurance-claim/", "/roof-leak/"]),

("/roof-restoration/", "Does Roof Restoration Work? Rejuvenation Cost vs a New Roof (2026) | Bedrock Roof",
 "Does roof restoration work? Rejuvenation, renewal and coatings explained",
 "Does roof restoration really work? What shingle rejuvenation costs per sq ft vs a new roof, what testing shows, how many years it adds, and when to replace instead.",
 "Restoration can add years to some roofs and is a waste of money on others. Here's what it costs, what the evidence says, and how to tell which kind of roof you have.",
 f"""<div class="callout quick"><b>Quick answer:</b> Roof restoration can work, but only on a roof that is still sound. Spray-on shingle rejuvenators (sold as "roof renewal", "roof preservation" or "shingle reconditioning") typically cost about <b>$0.80 to $1.25 per square foot</b>, roughly 15% to 25% of a new roof, and are marketed as adding about <b>5 years per treatment</b>. They can't fix leaks, rotten decking, failed flashing, hail damage or shingles that are already cracking and bald. The lab tests behind them were tied to the product makers, and no long-term independent study shows how long the effect lasts. Get an independent inspection before you pay. <span class="src">Sources: {RO}, {RC}.</span></div>
<h2>Does roof restoration really work?</h2>
<p>It depends on which kind of restoration and which roof:</p><ul>
<li><b>Coatings on flat, low-slope and metal roofs:</b> the most established kind. A silicone or acrylic coating over a dry, sound membrane is a normal commercial maintenance step that can delay a tear-off. See <a href="/commercial-roof-coatings/">coating vs replacement</a>.</li>
<li><b>Tile restoration:</b> cleaning, replacing cracked tiles and redoing the underlayment and flashing works well, because the tile often outlasts what is under it. See <a href="/tile-roof/">tile roofs</a>.</li>
<li><b>Asphalt shingle rejuvenators:</b> the most debated. Soy or oil-based sprays aim to make aging shingles flexible again and slow granule loss. They may help a sound 10 to 18-year-old roof; they do nothing for a roof that is already failing.</li></ul>
<h2>Roof rejuvenation cost vs a new roof</h2>
<table><thead><tr><th>Roof area</th><th>Rejuvenation treatment</th><th>New asphalt roof</th></tr></thead><tbody>
{_resto_rows()}</tbody></table>
<p class="src">Treatment at $0.80 to $1.25 per sq ft (typical dealer pricing reported by {RO}; one roofing magazine quoted $3,000 to $6,000 for a 2,500 sq ft roof). New roof at $4 to $11 per sq ft installed (Angi data via {NW}). Your price depends on local labor and what repairs are needed first. Price your own roof with the <a href="/roof-cost-calculator/">roof cost calculator</a>.</p>
<p>The math only works if the treatment really buys you years. A treatment at about a fifth of the price of a roof has to add more than a fifth of a roof's life (about 4 to 6 years on a typical asphalt roof) to pay off. See <a href="/how-long-does-a-roof-last/">how long roofs last</a>.</p>
<h2>What the testing shows</h2><ul>
<li>A lab report on 17-year-old shingles treated with one brand found granule loss dropped about 46% and the treated shingles passed a bend test the untreated ones failed.</li>
<li>A report on another product found granule loss fell from 1.12 g to 0.15 g, but impact resistance improved only about 6.6%.</li>
<li>Both studies were tied to the product developers, and no published long-term study shows how long the effect lasts on a real roof.</li>
<li>No major shingle manufacturer sells or endorses a rejuvenator, and many shingle warranties exclude unapproved topical treatments.</li></ul>
<p class="src">Source: {RO} summary of the published reports.</p>
<h2 id="life-left">How much life does your roof have left?</h2>
<p>Restoration only pays when there is enough life left to stretch. Home inspectors' life-expectancy chart gives these typical spans with normal maintenance:</p>
<table><thead><tr><th>Roof</th><th>Typical life</th><th>What restoration means here</th></tr></thead><tbody>
<tr><td>3-tab asphalt shingles</td><td>about 20 years</td><td>A rejuvenator only makes sense in the middle years; past about 15, most money is better saved for the new roof</td></tr>
<tr><td>Architectural asphalt shingles</td><td>about 30 years</td><td>The roof rejuvenators are mostly sold for, while shingles are still flat and granule-covered</td></tr>
<tr><td>EPDM rubber</td><td>15 to 25 years</td><td>Seam repair and a compatible coating while the membrane is dry</td></tr>
<tr><td>TPO</td><td>7 to 20 years</td><td>Seam and flashing repair; coatings over sound TPO</td></tr>
<tr><td>Modified bitumen</td><td>about 20 years</td><td>Coating or a recover when the insulation is dry</td></tr>
<tr><td>Built-up (BUR)</td><td>about 30 years</td><td>Resurfacing and coatings are a normal maintenance step</td></tr>
<tr><td>Metal</td><td>40 to 80 years</td><td>Fastener and seam work, then a coating to stop rust</td></tr>
<tr><td>Clay or concrete tile</td><td>100+ years</td><td>Replace broken tiles and the underlayment beneath them</td></tr>
<tr><td>Aluminum roof coating</td><td>3 to 7 years</td><td>The coating itself is a short-life layer that gets reapplied</td></tr></tbody></table>
<p class="src">Lifespans: {NACHI}. The chart treats these as guidelines, not guarantees; hail, hot sun and poor ventilation shorten them.</p>
<p>The quick test: divide the roof's age by its typical life. Under about two-thirds, restoration is worth pricing. Past that, put the money toward a replacement, or use our <a href="/roof-life-calculator/">roof life calculator</a> to check.</p>
<h2>Roof renewal, preservation, reconditioning: same thing?</h2>
<p>Mostly, yes. "Roof renewal", "roof rejuvenation", "roof preservation treatment", "shingle reconditioning", "roof revitalization" and "roof refresh" are brand and marketing names for the same idea: a liquid sprayed on asphalt shingles to restore oils lost to sun and heat. "Roof restoration" is the broader term and also covers coatings, tile work and cleaning.</p>
<h2>Types of roof restoration</h2><ul>
<li><b>Shingle rejuvenation sprays</b>: oil or soy-based treatments for asphalt shingles. Usually sold as a 5-year treatment that can be repeated, often up to three times. Ask what the treatment's warranty actually covers (often only flexibility) and who backs it.</li>
<li><b>Roof coatings</b>: silicone, acrylic or polyurethane over flat, low-slope and metal roofs to seal and reflect heat. Common on commercial buildings.</li>
<li><b>Tile restoration</b>: cleaning, replacing cracked tiles and repairing underlayment and flashing.</li>
<li><b>Cleaning</b>: removing algae and moss with a soft wash, not a pressure washer. See <a href="/roof-algae-black-streaks/">black streaks</a>.</li></ul>
<h2>When restoration can make sense</h2><ul><li>The roof is dry inside, with no active leaks.</li><li>The decking is solid and the flashing is intact.</li><li>The shingles are aging but not cracked, curled or bald (a common rule of thumb is at least 60% of the granules still in place).</li><li>The roof is no longer under a shingle manufacturer's warranty you want to keep.</li><li>For coatings: the membrane and insulation underneath are mostly dry.</li></ul>
<h2>When you need a new roof instead</h2><ul><li>Leaks in more than one place, or leaks that keep coming back.</li><li>Soft spots, sagging or rotten decking.</li><li>Shingles curling, cracking or missing across the roof, or heavy granule loss.</li><li>The roof is at or past its expected life.</li><li>Storm damage, which may be an insurance matter rather than a maintenance one. See <a href="/insurance-roof-replacement/">does insurance cover roof replacement?</a></li></ul>
<p>See <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a> and <a href="/roof-repair-or-replace/">repair or replace</a>.</p>
<h2>Questions to ask before you pay</h2><ol><li>What exactly is the product, and is there independent data on it?</li><li>What does the warranty cover, for how long, and who backs it?</li><li>Will it void the shingle or membrane manufacturer's warranty?</li><li>What repairs are needed first, and are they in the price?</li><li>What would a new roof cost, so I can compare?</li></ol>
<p>Not sure whether to restore or replace? Request a free inspection below and ask the roofer to price both options in writing.</p>
{FIND}""",
 "Roof restoration", "home3",
 [("Does roof restoration really work?", "On the right roof, yes. Coatings on sound flat and metal roofs and tile restoration are well established. Spray-on shingle rejuvenators may help an aging but sound asphalt roof, but the testing behind them was tied to the makers and no long-term independent study shows how long they last. None of them fix leaks, rotten decking or storm damage."),
  ("How much does roof rejuvenation cost?", "Typically about $0.80 to $1.25 per square foot, or roughly $1,600 to $2,500 for a 2,000 sq ft roof, which is about 15% to 25% of the cost of a new asphalt roof. Repairs needed first are extra."),
  ("Is roof restoration worth it?", "It's worth it when the roof is sound and the treatment adds enough years to beat its price: at about a fifth of the cost of a new roof, it needs to add roughly 4 to 6 years. On a roof near the end of its life, the money is usually better put toward a replacement."),
  ("Can an old roof be restored?", "A sound, dry roof that is aging but not failing often can. A roof with leaks, soft decking, bald or cracked shingles, or one past its expected life usually can't, and needs to be replaced."),
  ("Can roof rejuvenation fix leaks?", "No. A leak means a hole, failed flashing or damaged shingles, which need a repair. Rejuvenators only treat the surface of shingles that are still intact."),
  ("Is my roof too old to restore?", "Compare its age to its typical life: about 20 years for 3-tab shingles, 30 for architectural shingles, 15 to 25 for EPDM and 40 to 80 for metal (InterNACHI). Past about two-thirds of that life, or with leaks, soft decking or bald shingles, a replacement is usually the better use of the money."),
  ("How long does roof rejuvenation last?", "Brands usually sell it as a 5-year treatment that can be repeated, often up to three times. There is no published long-term independent study confirming how long the effect lasts."),
  ("Will a roof treatment affect my warranty?", "It can. No major shingle maker endorses rejuvenators, and many warranties exclude unapproved topical treatments. Check your warranty terms before applying anything."),
  ("Can a commercial roof be restored with a coating?", "Often, if the membrane and insulation are mostly dry and sound. A contractor can check with a moisture survey. Wet insulation usually has to be replaced first.")],
 "Does it work, what it costs vs a new roof, and when to replace.",
 ["/commercial-roof-coatings/", "/signs-you-need-a-new-roof/", "/roof-repair-or-replace/", "/roof-cost-calculator/", "/how-long-does-a-roof-last/"]),

("/residential-roofing/", "Residential Roofing Contractors Near You: 2026 Costs & Free Quotes",
 "Residential roofing contractors near you: 2026 costs and free quotes",
 "Residential roofing costs in 2026: new home roof about $9,500 ($4 to $11 per sq ft), repairs about $400 to $1,900. Costs by state, how to check a roofer's license, and a free local quote.",
 "What residential roof replacement and repair cost in 2026, how to pick a licensed home roofing contractor, and how to get a free quote from one near you.",
 f"""<div class="callout quick"><b>Quick answer:</b> A new asphalt shingle roof on a typical U.S. home costs about $9,500 on average, or roughly $4 to $11 per square foot installed (most jobs $5,800 to $46,000 depending on size, material and state), per {NW} using Angi data. Most residential roof repairs run about $400 to $1,900. Always hire a licensed, insured residential roofing contractor and get a written quote. Enter your ZIP code below and an independent local roofer will contact you for a free inspection and quote.</div>
<h2 id="services">Residential roofing services and typical costs</h2>
<table class="snap"><thead><tr><th>Service</th><th>Typical cost</th><th>Learn more</th></tr></thead><tbody>
<tr><td>Asphalt shingle roof replacement (2,000 sq ft of roof)</td><td>$8,000 to $22,000</td><td><a href="/asphalt-shingle-roofing/">Asphalt shingle roofing</a></td></tr>
<tr><td>Metal roof replacement (2,000 sq ft)</td><td>$18,000 to $52,000</td><td><a href="/metal-roof-cost/">Metal roof cost</a></td></tr>
<tr><td>Clay or concrete tile roof (2,000 sq ft)</td><td>$26,000 to $60,000</td><td><a href="/tile-roof-cost/">Tile roof cost</a></td></tr>
<tr><td>Roof repair (most jobs)</td><td>$400 to $1,900</td><td><a href="/roof-repair-cost/">Roof repair cost</a></td></tr>
<tr><td>Roof leak repair</td><td>$360 to $1,550</td><td><a href="/roof-leak/">Roof leak</a></td></tr>
<tr><td>Flashing repair</td><td>$200 to $500</td><td><a href="/roof-flashing/">Roof flashing</a></td></tr>
<tr><td>Hail damage repair</td><td>$700 to $4,000</td><td><a href="/hail-damage-roof/">Hail damage</a></td></tr>
<tr><td>Soffit and fascia repair</td><td>$600 to $6,000</td><td><a href="/soffit-and-fascia-repair/">Soffit and fascia</a></td></tr>
<tr><td>Emergency tarp after a storm</td><td>often a few hundred dollars</td><td><a href="/emergency-roof-tarp/">Emergency roof tarp</a></td></tr>
<tr><td>Roof inspection through Bedrock Roof</td><td>Free</td><td><a href="/free-roof-inspection/">Free roof inspection</a></td></tr>
</tbody></table>
<p>Prices are national ranges from {NW} and Angi survey data; your local roofer's written quote is what counts. Get a ballpark for your own home with the <a href="/roof-cost-calculator/">roof cost calculator</a>.</p>
<h2 id="replacement">Residential roof replacement: what's included</h2><p>A full residential roof replacement normally includes tearing off the old shingles, replacing any rotten decking, new underlayment, drip edge, flashing at walls, chimneys and vents, ridge ventilation, the new roof covering, and cleanup with a magnet sweep for nails. On most single-family homes the work itself takes one to three days. Ask whether the quote prices decking replacement per sheet, and whether permits and disposal are included. See <a href="/roof-replacement-process/">the roof replacement process</a> and <a href="/roof-replacement-cost/">roof replacement cost by state</a>.</p>
<h2 id="repair">Residential roof repair</h2><p>Many problems don't need a new roof: a few missing shingles, a cracked vent boot, loose flashing or a small leak can usually be fixed in a few hours. A good roofer will tell you when a repair will hold and when the roof is near the end of its life. Not sure? Try the <a href="/repair-or-replace-roof-quiz/">repair or replace quiz</a> or read <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a>.</p>
<h2 id="materials">Which roof is right for your home?</h2><ul>
<li><b>Asphalt shingles</b>: lowest up-front cost and the most common roof on U.S. homes.</li>
<li><b>Metal</b>: costs more but usually lasts much longer and sheds snow well. See <a href="/metal-roof-vs-shingles/">metal vs shingles</a>.</li>
<li><b>Tile</b>: common in hot, dry climates and very long-lived, but heavy.</li>
<li><b>Flat or low-slope</b> (porches, additions, some modern homes): TPO, EPDM rubber or modified bitumen. See <a href="/flat-roof-repair/">flat roof repair</a>.</li>
<li><b>Impact-resistant (Class 4) shingles</b>: worth asking about in hail country. See <a href="/impact-resistant-shingles/">Class 4 shingles</a>.</li></ul>
<h2 id="licensed">How to choose a licensed residential roofing contractor</h2><ol>
<li><b>Check the license or registration</b> with your state or city board (rules differ a lot by state; see the table below).</li>
<li><b>Ask for proof of insurance</b>: general liability and workers' compensation.</li>
<li><b>Get two or three written quotes</b> that name the shingle brand and line, tear-off layers, decking price and warranty. Our <a href="/roof-quote-checker/">quote checker</a> flags common gaps.</li>
<li><b>Keep the deposit small</b> and never sign over your insurance claim. See <a href="/roofer-deposit/">roofer deposits</a> and <a href="/roofing-scams/">roofing scams</a>.</li>
<li><b>Ask about the warranty</b>: the manufacturer's material warranty and the roofer's own workmanship warranty. See <a href="/roof-warranty/">roof warranties</a>.</li></ol>
<h2 id="vs-commercial">Residential vs. commercial roofing</h2><p>Residential roofers mostly work on steep-slope roofs (shingles, metal, tile) on houses, townhomes and small rentals. Commercial roofers handle low-slope membranes, coatings and large buildings. Many companies do both. Own apartments, a store or a warehouse? See <a href="/commercial-roofing/">commercial roofing</a>.</p>
<h2 id="states">Residential roofing costs and license checks by state</h2><p>Typical new roof and repair costs are the national averages above adjusted for each state's prices (BEA Regional Price Parities). Click a state to find residential roofers in your city.</p>
<table class="snap"><thead><tr><th>State</th><th>Typical new roof</th><th>Typical repair</th><th>Licensing</th></tr></thead><tbody>{_resi_state_rows()}</tbody></table>
<h2>How Bedrock Roof works</h2><ol><li>Tell us your ZIP code and what you need (two quick steps).</li><li>An independent local roofer contacts you, usually by phone or text.</li><li>They inspect the roof and give you a written quote. You decide whether to hire them.</li></ol>
<p>Bedrock Roof is a free referral service, not a roofing contractor, and we try to match you with one roofer instead of selling your number to a list.</p>
{FIND}""",
 "Residential roofing", "home1",
 [("How much does a residential roof cost in 2026?", "A new asphalt shingle roof on a typical home averages about $9,500, or roughly $4 to $11 per square foot installed. Metal and tile cost more. Prices vary by state; see the table above or the roof cost calculator."),
  ("How much does residential roof repair cost?", "Most residential roof repairs cost about $400 to $1,900. Small fixes like a vent boot or flashing can be a few hundred dollars; hail or structural repairs can cost more."),
  ("How do I find a licensed residential roofing contractor near me?", "Check the contractor's license or registration with your state or city board, ask for proof of liability and workers' compensation insurance, and get written quotes. You can also enter your ZIP code on this page and we'll connect you with an independent local roofer."),
  ("How long does a residential roof replacement take?", "On most single-family homes the work takes one to three days once materials arrive. Large, steep or complex roofs and bad weather can add time."),
  ("Is Bedrock Roof a roofing contractor?", "No. We're a free referral service. We connect you with an independent local roofing contractor, and any work is between you and that contractor."),
  ("Which areas do you cover?", "Homeowners anywhere in the United States can send a request. If we can't find a roofer serving your ZIP code, we'll tell you."),
  ("Will lots of companies call me?", "We try to match each request with one local roofer instead of sending your number to a long list.")],
 "2026 costs, licensed contractors and free quotes for homes.",
 ["/roof-replacement-cost/", "/roof-repair-cost/", "/free-roof-inspection/", "/choosing-a-roofer/", "/roof-cost-calculator/", "/asphalt-shingle-roofing/"]),
]
