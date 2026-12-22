"""Roof cost calculator + roof repair cost guide (added 2026-11-23).
Every dollar figure here is quoted from a named source (NerdWallet citing Angi; Angi's own repair survey).
The calculator only does arithmetic on those published ranges; the method is shown on the page."""

NW = '<a href="https://www.nerdwallet.com/home-ownership/home-improvement/learn/roof-replacement-cost" rel="nofollow noopener">NerdWallet</a>'
ANGI = '<a href="https://www.angi.com/articles/how-much-do-roof-repairs-cost.htm" rel="nofollow noopener">Angi</a>'

JLC = '<a href="https://www.jlconline.com/cost-vs-value/2025/" rel="nofollow noopener">JLC, 2025 Cost vs. Value report</a>'
TOH = '<a href="https://www.thisoldhouse.com/roofing/new-roof-cost" rel="nofollow noopener">This Old House, new roof cost (December 2026)</a>'

# ------------------------------------------------------------------ calculator
CALC_PATH = "/roof-cost-calculator/"
CALC_TITLE = "Roof Replacement Cost Calculator 2026: Free New Roof Estimate & Quote | Bedrock Roof"
CALC_H1 = "Roof replacement cost calculator"
CALC_DESC = "Free new roof cost calculator: estimate by home size, pitch and material ($4 to $11 per sq ft for asphalt), see 2,000 sq ft house prices, then get a free written roof quote."
CALC_BLURB = "Ballpark a new roof by size, pitch and material."

CALC_WIDGET = """<div class="card calc" id="calc" data-calc>
<h2>Estimate your new roof</h2><p class="lead">Takes 20 seconds. Nothing is sent until you ask for a quote.</p>
<div class="row"><div><label for="ksz">Home size (sq ft of living space)</label><input id="ksz" name="ksz" inputmode="numeric" maxlength="6" placeholder="2000" value="2000"></div>
<div><label for="kst">Stories</label><select id="kst"><option value="1" selected>1</option><option value="2">2</option><option value="3">3</option></select></div></div>
<label for="kpi">Roof pitch</label><select id="kpi">
<option value="1.054">Low (walkable, about 4/12)</option><option value="1.118" selected>Medium (typical, about 6/12)</option>
<option value="1.25" data-steep="1">Steep (hard to walk, about 9/12)</option><option value="1.414" data-steep="1">Very steep (12/12 or more)</option></select>
<label for="kmt">Roofing material</label><select id="kmt">
<option value="0,0" selected>Asphalt shingles</option><option value="4,10.8">Synthetic (composite) shingles</option>
<option value="5,13.8">Wood shingles or shakes</option><option value="5,14.8">Metal shingles or panels</option>
<option value="9,18.8">Clay or concrete tile</option><option value="9,28.8">Slate</option></select>
<label for="kar">Know your roof area? <span class="opt">(optional, in sq ft; overrides the size above)</span></label><input id="kar" inputmode="numeric" maxlength="6" placeholder="e.g. 2400">
<button class="btn full" type="button" data-calc-go>Show my estimate</button>
<div class="calc-out" aria-live="polite" hidden>
<p class="calc-range"><span data-lo></span> to <span data-hi></span></p>
<p class="calc-sub">Estimated roof area: <b data-area></b> sq ft (about <b data-sq></b> roofing squares)<span data-steepnote hidden>, including $1,000 to $3,000 for a steep roof</span>.</p>
<p class="calc-sub">This is a national ballpark, not a quote. Local labor, tear-off, decking repairs and permits can move it a lot.</p>
<a class="btn full" href="#quote" data-calc-cta>Get a real price from a local roofer (free)</a></div></div>"""


def _mat_rows():
    r = lambda x: int(round(x / 100) * 100)
    out = []
    for nm, lo, hi in (("Asphalt shingles", 4, 11), ("Synthetic (composite) shingles", 5, 12), ("Wood shingles or shakes", 6, 15),
                       ("Metal", 6, 16), ("Clay or concrete tile", 10, 20), ("Slate", 10, 30)):
        out.append(f"<tr><td>{nm}</td><td>${lo} to ${hi}</td><td>${r(2460*lo):,} to ${r(2460*hi):,}</td><td>${r(1230*lo):,} to ${r(1230*hi):,}</td></tr>")
    return "".join(out)
MATROWS = _mat_rows()

CALC_BODY = f"""<div class="callout quick"><b>Quick answer:</b> A new roof in the U.S. costs about <b>$9,500</b> on average, and most jobs fall between about <b>$5,800 and $46,000</b>, or roughly <b>$4 to $11 per square foot</b> of roof with typical materials. Use the calculator below to scale that to your home. <span class="src">Source: Angi data, as reported by {NW}.</span></div>
WIDGET
<h2>How the calculator works</h2>
<ol><li><b>Roof area.</b> We divide your living space by the number of stories to get the footprint, add 10% for overhangs, then multiply by a standard pitch factor (1.05 for a low 4/12 roof up to 1.41 for a 12/12 roof). If you enter your roof area, we use that instead.</li>
<li><b>Base price.</b> Roof area times <b>$4 to $11 per square foot</b>, the national installed range for a typical asphalt roof reported by NerdWallet from Angi data.</li>
<li><b>Material.</b> For other materials we add the difference between that material's cost per square foot and asphalt's ($1 to $1.20), using the same source: synthetic $5&ndash;$12, wood $6&ndash;$15, metal $6&ndash;$16, clay or concrete tile $10&ndash;$20, slate $10&ndash;$30 per square foot.</li>
<li><b>Steep roofs.</b> A steeply sloped roof can add about <b>$1,000 to $3,000</b>, per the same source.</li></ol>
<p>Results are rounded to the nearest $100. They don't include extended warranties (about $500 to $5,000), permit fees (often up to $500) or rotted decking, which a roofer can only price after an inspection.</p>
<h2>Typical cost by house size</h2>
<table><thead><tr><th>Roof area</th><th>Typical installed price</th></tr></thead><tbody>
<tr><td>1,000 sq ft</td><td>$4,000 to $11,000</td></tr><tr><td>1,500 sq ft</td><td>$6,000 to $16,500</td></tr>
<tr><td>2,000 sq ft</td><td>$8,000 to $22,000</td></tr><tr><td>2,500 sq ft</td><td>$10,000 to $27,500</td></tr>
<tr><td>3,000 sq ft</td><td>$12,000 to $33,000</td></tr></tbody></table>
<p class="src">Source: {NW}, typical materials.</p>
<h2>New roof cost for a 2,000 sq ft house, by material</h2>
<p>A 2,000 sq ft home usually has about 2,460 sq ft of roof if it's one story, or about 1,230 sq ft if it's two stories (footprint plus 10% for overhangs, at a typical 6/12 pitch).</p>
<table><thead><tr><th>Material</th><th>Per sq ft installed</th><th>1-story 2,000 sq ft home</th><th>2-story 2,000 sq ft home</th></tr></thead><tbody>
{MATROWS}</tbody></table>
<p class="src">Per-square-foot ranges: Angi data via {NW}. Totals are those ranges times the roof area, rounded to $100; steep roofs, tear-off of extra layers and decking repairs are extra.</p>
<h2>Roof pitch and cost</h2>
<table><thead><tr><th>Pitch</th><th>Roof area vs footprint</th><th>Effect on price</th></tr></thead><tbody>
<tr><td>Low (about 4/12)</td><td>&times;1.05</td><td>Cheapest to install; walkable</td></tr>
<tr><td>Medium (about 6/12)</td><td>&times;1.12</td><td>Typical house</td></tr>
<tr><td>Steep (about 9/12)</td><td>&times;1.25</td><td>More material, plus about $1,000 to $3,000 for safety and slower work</td></tr>
<tr><td>Very steep (12/12+)</td><td>&times;1.41</td><td>Most material and labor</td></tr></tbody></table>
<p>Prices per roofing square (100 sq ft): asphalt shingles run about <b>$400 to $1,100 per square</b> installed, metal about $600 to $1,600 and tile about $1,000 to $2,000, using the same per-square-foot data.</p>
<h2 id="averages">Why "average" roof prices online don't match</h2>
<p>Three well-known sources give very different numbers for an asphalt shingle roof. None of them is a quote for your house.</p>
<table><thead><tr><th>Source</th><th>Asphalt shingles</th><th>Metal</th></tr></thead><tbody>
<tr><td>{NW}, from Angi customer data</td><td>$4 to $11 per sq ft</td><td>$6 to $16 per sq ft</td></tr>
<tr><td>{TOH}, from Homewyse estimates</td><td>$10,320 for 2,000 sq ft</td><td>$38,600 for 2,000 sq ft</td></tr>
<tr><td>{JLC}, national average for a set project</td><td>$31,871</td><td>$51,865</td></tr></tbody></table>
<p>The gap comes from what is being measured: past customers' bills, a cost database, or one fixed project. Our calculator uses the first. If a quote lands near the top of our range, that alone doesn't make it a bad price. Compare what is included before you compare totals.</p>
<h2 id="resale">Will you get the money back when you sell?</h2>
<p>Part of it. JLC's 2025 report puts the resale value of a new asphalt roof at about <b>68%</b> of its cost, and a new metal roof at about <b>50%</b>. A roof that is leaking or too old to insure can also hold up a sale, which those averages don't show. <span class="src">Source: {JLC}.</span></p>
<h2 id="permits">What a roof permit adds</h2>
<p>Permit fees are set locally, and we have read many of the official pages. A few examples show the spread:</p>
<ul><li><b>Weymouth, MA:</b> $10 per $1,000 of work on a single-family home, so $150 on a $15,000 roof. <span class="src">Source: <a href="https://www.weymouth.ma.us/node/3141" rel="nofollow noopener">Town of Weymouth</a>.</span></li>
<li><b>Framingham, MA:</b> building permits run $15 per $1,000 of actual cost, or $225 on $15,000. <span class="src">Source: <a href="https://framinghamma.gov/324/Building-Permit-Fees" rel="nofollow noopener">City of Framingham</a>.</span></li>
<li><b>Glen Burnie, MD:</b> no permit if only the shingles are replaced; one is required if sheathing is replaced too. <span class="src">Source: <a href="https://www.aacounty.org/node/6751" rel="nofollow noopener">Anne Arundel County</a>.</span></li></ul>
<p>Look up your area in our <a href="/roof-replacement-permit/">roof permit guide</a>.</p>
<h2 id="solar">Adding solar later? Price the roof first</h2>
<p>If panels are in your plans, run this estimate before you sign a solar contract. Taking an array off and putting it back for a reroof costs about $200 to $300 per panel, so a 20-panel system adds roughly $4,000 to $6,000 to the roof job. <span class="src">Source: <a href="https://www.energysage.com/solar/solar-panel-roof-replacement/" rel="nofollow noopener">EnergySage</a>.</span> See <a href="/replace-roof-before-solar/">roof before solar</a>.</p>
<h2>How to get a free new roof quote</h2>
<p>A calculator gets you in the ballpark; a written estimate after someone has been on (or measured) your roof is the real number. A good roof quote lists:</p>
<ul><li>Roof area in squares and the exact shingle or panel product</li><li>Tear-off of existing layers and disposal</li><li>Underlayment, ice and water shield, drip edge and flashing</li><li>Price per sheet for any rotted decking found</li><li>Permit, cleanup, and both the manufacturer and workmanship warranties</li></ul>
<p>Enter your ZIP code below and we'll pass your request to one independent local roofer for a free inspection and written quote, with no obligation. Already have a quote? Use the <a href="/roof-quote-checker/">roof quote checker</a> to see if it's fair.</p>
<h2>Why your real quote may differ</h2>
<ul><li><b>Local labor.</b> Labor makes up about 65% of a roofing bill in This Old House's 2026 homeowner survey, so local wages move the price more than the shingles do. <span class="src">Source: {TOH}.</span></li>
<li><b>Tear-off.</b> Removing one or more old layers adds labor and disposal.</li>
<li><b>Decking.</b> Soft or rotted boards are replaced per sheet once the old roof is off. Ask for that price in writing.</li>
<li><b>Roof shape.</b> Valleys, dormers, chimneys and skylights add flashing work.</li>
<li><b>Insurance.</b> If hail or wind damaged the roof, your policy may cover part of it. See <a href="/insurance-roof-replacement/">does insurance cover roof replacement?</a></li></ul>
<h2>Commercial or flat roof?</h2><p>Commercial roofs are priced differently (membrane type, insulation, drains and rooftop units). See <a href="/commercial-roof-replacement-cost/">what drives commercial roof replacement cost</a> or ask for a free commercial inspection below.</p>"""

CALC_FAQ = [
 ("Does a new roof add value to a house?", "Some of its cost. JLC's 2025 Cost vs. Value report estimates that sellers recoup about 68% of the cost of a new asphalt shingle roof and about 50% of a metal one."),
 ("How much of a roof quote is labor?", "About 65%, according to This Old House's 2026 survey of 1,000 homeowners who replaced a roof in the past five years."),
 ("How accurate is a roof cost calculator?", "It gives a ballpark range based on national data. Your actual price depends on local labor, your roof's shape, how many layers need to come off and whether the decking needs repair. Only a written quote after an inspection is exact."),
 ("How do I measure my roof area?", "Roofers measure it for you during an inspection, often from satellite imagery. As a rough guide, roof area is your home's footprint plus overhangs, multiplied by a factor for the pitch: about 1.05 for a low roof and up to about 1.41 for a very steep one."),
 ("What is a roofing square?", "A square is 100 square feet of roof. A 2,000 sq ft roof is 20 squares. Quotes and material orders are usually priced by the square."),
 ("How much does a new roof cost for a 2,000 sq ft house?", "About $9,800 to $27,100 for asphalt shingles on a one-story 2,000 sq ft home (about 2,460 sq ft of roof), or about $4,900 to $13,500 if it's two stories. Metal runs about $14,800 to $39,400 on the one-story home. A steep roof, extra layers or rotted decking add to that."),
 ("How do I get a free roof estimate?", "Ask a local roofer for a free inspection and a written, itemized quote. Enter your ZIP code on this page and we'll pass your request to one independent roofer serving your area, with no obligation."),
 ("How much does a flat roof cost?", "Flat and low-slope roofs are priced by membrane type, insulation and drainage rather than shingle squares. See our flat roof replacement cost guide for per-square-foot prices by system and state."),
 ("Why is my quote higher than the calculator?", "Common reasons are higher local labor rates, a steep or complex roof, extra layers to tear off, decking repairs, upgraded underlayment or an extended warranty. Ask the roofer to itemize the quote, or get a free second opinion."),
 ("Does homeowners insurance pay for a new roof?", "It may, if the roof was damaged by a covered event like hail or wind. Wear and tear from age usually isn't covered, and the final decision is your insurer's."),
]

import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from places import STATES as _STATES, slug as _slug
from states2 import STATE_NOTES as _SN

def _repair_by_state_table():
    rows = []
    for st in sorted(_STATES, key=lambda k: _STATES[k][0]):
        nm = _STATES[st][0]; f = _SN[st]["rpp"] / 100
        rep = int(round(1155 * f / 50) * 50); lo = int(round(393 * f / 10) * 10); hi = int(round(1934 * f / 10) * 10)
        rows.append(f'<tr><td><a href="/roofers/{_slug(nm)}/">Roof repair cost in {nm}</a></td><td>${rep:,}</td><td>${lo:,} to ${hi:,}</td></tr>')
    return ('<table class="snap"><thead><tr><th>State</th><th>Typical repair</th><th>Most repairs</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table>")

# ------------------------------------------------------------------ repair cost guide (G2-style tuple)
G3 = [
("/roof-repair-cost/", "Roof Repair Cost 2026: Prices by Repair Type, Material & State", "How much does roof repair cost?",
 "Roof repair cost in 2026: about $1,155 on average, most jobs $393 to $1,934. Prices by repair type, roof material, damage size and all 50 states.",
 "Typical national prices for common roof repairs, and how to tell a fair repair quote from a push to replace.",
 f"""<div class="callout quick"><b>Quick answer:</b> Most roof repairs in the U.S. cost between about <b>$393 and $1,934</b>, with an average of about <b>$1,155</b>. Small fixes like a vent boot or a patched hole can be a few hundred dollars, while hail damage or sagging can run into the thousands. A full replacement typically costs about $5,900 to $12,900 by comparison. <span class="src">Source: {ANGI} survey of more than 30,000 customers (2025 data).</span></div>
<h2>Cost by repair type</h2>
<table><thead><tr><th>Repair</th><th>Typical cost</th></tr></thead><tbody>
<tr><td><a href="/roof-ventilation/">Vent repair</a></td><td>$75 to $250</td></tr><tr><td>Hole patching</td><td>$100 to $1,000</td></tr>
<tr><td><a href="/roof-flashing/">Flashing repair</a></td><td>$200 to $500</td></tr><tr><td><a href="/ridge-cap-damage/">Ridge cap repair</a></td><td>$200 to $750</td></tr>
<tr><td><a href="/skylight-leak/">Skylight leak</a></td><td>$300 to $800</td></tr><tr><td><a href="/roof-leak/">Roof leak</a></td><td>$360 to $1,550</td></tr>
<tr><td><a href="/ice-dams/">Ice dam removal</a></td><td>$500 to $700</td></tr><tr><td>Roof truss</td><td>$500 to $5,000</td></tr>
<tr><td><a href="/soffit-and-fascia-repair/">Soffit and fascia</a></td><td>$600 to $6,000</td></tr><tr><td><a href="/hail-damage-roof/">Hail damage</a></td><td>$700 to $4,000</td></tr>
<tr><td><a href="/sagging-roof/">Sagging roof</a></td><td>$1,500 to $1,700</td></tr><tr><td>Eave repair</td><td>$1,500 to $1,700</td></tr></tbody></table>
<p class="src">Source: {ANGI}.</p>
<h2>Cost by size of the damaged area</h2>
<table><thead><tr><th>Area repaired</th><th>Typical cost</th></tr></thead><tbody>
<tr><td>100 sq ft</td><td>$350 to $1,200</td></tr><tr><td>200 sq ft</td><td>$700 to $2,400</td></tr>
<tr><td>500 sq ft</td><td>$1,750 to $6,000</td></tr><tr><td>1,000 sq ft</td><td>$3,500 to $12,000</td></tr></tbody></table>
<p class="small">That works out to roughly $3.50 to $12 per square foot of damaged roof. Small jobs cost more per square foot because most roofers charge a minimum trip or service fee.</p>
<h2>Average repair cost by roof material</h2>
<table><thead><tr><th>Roof type</th><th>Average repair</th></tr></thead><tbody>
<tr><td>Flat, foam or single-ply</td><td>$400</td></tr><tr><td>Composite</td><td>$450</td></tr><tr><td>Wood shake</td><td>$750</td></tr>
<tr><td>Asphalt shingles</td><td>$975</td></tr><tr><td>Tile</td><td>$1,000</td></tr><tr><td>Metal</td><td>$1,700</td></tr><tr><td>Slate</td><td>$1,800</td></tr></tbody></table>
<p class="src">Source: {ANGI}.</p>
<h2 id="state">Roof repair cost by state</h2>
<p>Labor and materials cost more in some states than others. This table scales the national Angi figures by each state's overall price level (U.S. Bureau of Economic Analysis Regional Price Parities), rounded. Click a state for local roofers, storm risks and licensing rules.</p>
""" + _repair_by_state_table() + f"""
<h2 id="vs-deductible">Roof repair cost vs. your insurance deductible</h2><p>Most repairs on the chart above cost less than a typical insurance claim pays. From 2020 to 2024 the average homeowners claim for wind and hail damage was <b>$15,708</b>, and for water damage and freezing <b>$17,240</b>. Wind and hail were 46.4% of all homeowners losses in 2024. <span class="src">Source: <a href="https://www.iii.org/fact-statistic/facts-statistics-homeowners-and-renters-insurance" rel="nofollow noopener">Insurance Information Institute, homeowners losses by cause 2020-2024 (Verisk/ISO data)</a>.</span></p><ul><li><b>Repair under your deductible</b> (a vent boot, a few shingles, flashing): pay it yourself. A claim pays nothing and still goes on your record.</li><li><b>Storm damage across a slope or the whole roof</b>: that is the size of loss insurance exists for. Get a written inspection with photos, then compare the estimate with your deductible (often 1% to 5% of the home's insured value for wind and hail in storm states).</li><li><b>Wear, age or a slow leak</b>: usually not covered, so price the repair against a <a href="/roof-replacement-cost/">replacement</a>.</li></ul><p>Our <a href="/roof-insurance-claim-checker/">claim checker</a> runs those numbers for you.</p>
<h2 id="common">Common repairs and what drives the price</h2>
<ul><li><b><a href="/missing-shingles/">Missing or blown-off shingles</a>:</b> usually a small job, unless the shingles are discontinued and can't be matched. See <a href="/shingle-matching-insurance/">shingle matching</a>.</li>
<li><b><a href="/pipe-boot-leak/">Pipe boot leak</a>:</b> one of the cheapest leak fixes, often near the low end of the vent repair range.</li>
<li><b><a href="/chimney-leak/">Chimney leak</a>:</b> new step and counter flashing costs more than resealing; masonry work is extra.</li>
<li><b><a href="/roof-valley-leak/">Valley leak</a>:</b> valleys carry the most water, so a proper fix often means re-laying the valley, not caulk.</li>
<li><b><a href="/roof-decking-replacement/">Rotted decking</a>:</b> priced per sheet of plywood or OSB once the shingles are off. Ask for the per-sheet price in writing.</li>
<li><b><a href="/wind-damage-roof/">Wind damage</a> and <a href="/tree-fell-on-roof/">fallen trees</a>:</b> often covered by insurance, minus your deductible.</li></ul>
<h2 id="emergency">Emergency roof repair cost</h2><p>A same-day or after-hours call usually adds $100 to $300 or more on top of the repair, and an <a href="/emergency-roof-tarp/">emergency roof tarp</a> to stop water until the real repair is often billed separately. If the damage came from a storm, keep the receipts: temporary repairs are often reimbursed as part of an approved claim. See <a href="/emergency-roof-repair/">emergency roof repair</a>.</p>
<h2 id="commercial">Commercial and flat roof repair cost</h2><p>Flat and low-slope roofs (TPO, EPDM, modified bitumen, built-up) are usually repaired by patching the membrane and resealing seams and penetrations, and the average flat-roof repair is among the cheapest by material in the table above. On a business roof the bigger cost is often the leak you don't see: wet insulation under the membrane. Ask for a moisture survey before you approve repeated patches. See <a href="/flat-roof-repair/">flat roof repair</a>, <a href="/commercial-roof-leak/">commercial roof leaks</a> and <a href="/commercial-roof-repair-or-replace/">commercial repair or replace</a>.</p>
<h2>Other costs to expect</h2><ul><li><b>Inspection:</b> about $75 to $600 when it isn't free.</li><li><b>Emergency or after-hours call:</b> often an extra $100 to $300 or more.</li><li><b>Labor:</b> roughly $45 to $75 per hour.</li></ul>
<h2>Repair or replace?</h2><p>Repair usually makes sense when the damage is limited to one area and the roof has years of life left. Replacement starts to make sense when repairs are adding up, damage is spread across the roof, or the roof is near the end of its life. If one repair would cost a large share of a new roof, get a replacement quote too. See <a href="/roof-repair-or-replace/">repair or replace</a> and use our <a href="/roof-cost-calculator/">roof cost calculator</a> to compare.</p>
<h2>How to get a fair repair price</h2><ol><li>Ask for photos of the damage and a written scope before work starts.</li><li>Ask whether the price includes matching shingles and flashing, not just sealant.</li><li>If the damage came from a storm, ask the roofer to document it before you call your insurer. See <a href="/roof-insurance-claim/">filing a roof claim</a>.</li><li>Be careful with anyone who finds damage you can't see in the photos. See <a href="/roofing-scams/">roofing scams</a>.</li></ol>""",
 "Roof repair cost", "crew3",
 [("Should I file an insurance claim for a roof repair?", "Only if the damage came from a sudden covered event and the repair costs clearly more than your deductible. Most repairs run about $393 to $1,934 (Angi), while the average wind and hail claim from 2020 to 2024 was $15,708 (Insurance Information Institute), so small repairs are usually cheaper to pay yourself."),
  ("How much does it cost to fix a roof leak?", "Angi reports most roof leak repairs cost about $360 to $1,550, depending on the cause, how easy it is to reach and how much water damage there is underneath."),
  ("Is it worth repairing an old roof?", "If the damage is small and the rest of the roof is sound, a repair can buy years. If the roof is near the end of its expected life or problems keep coming back, putting the money toward a replacement is often better value."),
  ("Does insurance pay for roof repairs?", "It may if the damage came from a sudden covered event like hail, wind or a fallen tree, minus your deductible. Wear and tear and slow leaks from age usually aren't covered."),
  ("How much does roof repair cost per square foot?", "Using Angi's ranges by damaged area, roof repair works out to roughly $3.50 to $12 per square foot. Small repairs cost more per square foot because of minimum service charges."),
  ("How much does it cost to replace a few shingles?", "Replacing a few missing or damaged shingles is usually a small repair at the low end of the typical $393 to $1,934 range, often a few hundred dollars. The price rises if the decking underneath is wet or the shingles can't be matched."),
  ("How much does emergency roof repair cost?", "Expect the normal repair price plus an emergency or after-hours charge, often $100 to $300 or more, and a separate charge if the roofer tarps the roof. Storm-related emergency repairs are often reimbursed in an approved insurance claim."),
  ("Which state has the cheapest roof repair?", "By our estimate, states with the lowest overall price levels, such as Mississippi, Arkansas, Alabama, Kentucky and Oklahoma, average about $1,000 for a typical repair, while California, Hawaii and Washington, D.C. run about $1,300. See the state table above."),
  ("Can I get a free roof repair estimate?", "Many roofers inspect and quote repairs for free. You can request a free inspection from a local roofer on this page.")],
 "Prices by repair type, roof material and damage size.",
 ["/roof-cost-calculator/", "/roof-repair-or-replace/", "/roof-leak/", "/roof-replacement-cost/"]),
]
