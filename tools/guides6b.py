"""Commercial roofing system guides, part 6b (added 2026-12-02).
Audience: building owners, property managers, facility managers and HOA boards.
Every dollar figure, code requirement and statistic is quoted from a named source checked on 2026-12-02.
Same tuple shape as guides2.G2:
(path, title tag, h1, meta description, intro, body html, crumb, photo key, faq list, guide-list blurb, related paths)"""


def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'


RO_SP = _a("https://roofobservations.com/single-ply-roof-cost-guide/", "Roof Observations")
RO_MB = _a("https://roofobservations.com/modified-bitumen-roof-cost/", "Roof Observations")
RO_SPF = _a("https://roofobservations.com/spray-polyurethane-foam-roof-cost-guide/", "Roof Observations")
RO_MET = _a("https://roofobservations.com/metal-roof-cost-guide", "Roof Observations")
HA_TPO = _a("https://www.homeadvisor.com/cost/roofing/tpo-roof", "HomeAdvisor")
HA_SPF = _a("https://www.homeadvisor.com/cost/roofing/foam-spray", "HomeAdvisor")
ANGI_SPF = _a("https://match.angi.com/cost/roofing/foam-spray", "Angi")
ANGI_PVC = _a("https://angi.com/articles/pvc-roofing-cost.htm", "Angi")
ANGI_EPDM = _a("https://angi.com/articles/epdm-roofing-cost.htm", "Angi")
ANGI_TG = _a("https://www.angi.com/articles/tar-and-gravel-roof-cost.htm", "Angi")
HG_MB = _a("https://homeguide.com/costs/modified-bitumen-roof-cost", "HomeGuide")
FIXR = _a("https://origin-2.fixr.com/costs/flat-roof-installation", "Fixr")
GSA = _a("https://gsa.gov/real-estate/historic-preservation/historic-preservation-policy-tools/preservation-tools-resources/technical-procedures/removing-and-replacing-a-builtup-asphalt-roof", "U.S. General Services Administration")
CEC = _a("https://www.energy.ca.gov/2025-nonresidential-cool-roofs", "California Energy Commission")
DOE = _a("https://www.energy.gov/energysaver/cool-roofs", "U.S. Department of Energy")
CRRC = _a("https://coolroofs.org/news/energy-star-roofing-program-sunsets", "Cool Roof Rating Council")
ES = _a("https://www.energystar.gov/products/cool-roofs", "ENERGY STAR")
BEO = _a("https://www.buildingenclosureonline.com/articles/84345-roofing-code-recovering-versus-replacement", "Building Enclosure")
FRSA = _a("https://floridaroof.com/When-Reroofing--the-Choice-to-Recover-or-Replace-May-Not-Be-Yours---February-2022-1-12639.html", "Florida Roofing and Sheet Metal Contractors Association")
HOFF = _a("https://www.hoffarch.com/journal/should-you-replace-your-low-slope-roof/", "Hoffmann Architects")
MCA = _a("https://www.metalconstruction.org/retrofit", "Metal Construction Association")
MCA60 = _a("https://www.roofingcontractor.com/articles/90677-mca-and-zac-association-research-concludes-metal-roofs-can-last-60-years-or-more", "Roofing Contractor (MCA study)")
BEO_MET = _a("https://www.buildingenclosureonline.com/articles/85059-new-metal-retrofit-systems-price-competitive-with-single-ply", "Building Enclosure")


def src(*links):
    return '<span class="src">Source: ' + ", ".join(links) + ".</span>"


G6B = [
# ---------------------------------------------------------------- 1. single-ply cost
("/commercial-single-ply-roof-cost/", "TPO, EPDM &amp; PVC Commercial Roof Cost (2026) | Bedrock Roof",
 "How much does a TPO, EPDM or PVC commercial roof cost per square foot?",
 "2026 commercial single-ply roof cost: TPO, EPDM and PVC run about $4.15 to $6.45 per sq ft as a recover and $9.40 to $15.40 with tear-off and insulation.",
 "A line-by-line look at what you pay for a single-ply membrane roof, and why two bids for the same building can be thousands apart.",
 f"""<div class="callout quick"><b>Quick answer:</b> National averages for a commercial single-ply roof run about <b>$4.15 to $6.45 per square foot</b> for the membrane alone (a recover or unheated building), and about <b>$9.40 to $15.40 per square foot</b> once you add tear-off and enough insulation to meet energy code (R-25 to R-30). TPO is usually the least expensive, EPDM sits close to it, and PVC costs the most. Ballasted systems are cheapest, fully adhered systems cost the most, and thicker membranes add up to about $0.85 per square foot. {src(RO_SP + " national averages, updated January 2026")}</div>
<h2>Price table: TPO, EPDM and PVC per square foot</h2>
<p>The biggest swing in a single-ply bid isn't the membrane. It's the insulation and tear-off underneath it. The figures below are national installed averages for 60-mil membranes (the most common commercial thickness), with and without new insulation.</p>
<table><thead><tr><th>System (60-mil)</th><th>Membrane only (recover)</th><th>With tear-off + R-25</th><th>With tear-off + R-30</th></tr></thead><tbody>
<tr><td>TPO, ballasted</td><td>$4.55</td><td>$9.80</td><td>$10.85</td></tr>
<tr><td>TPO, mechanically attached</td><td>$5.10</td><td>$12.45</td><td>$14.00</td></tr>
<tr><td>TPO, fully adhered</td><td>$5.35</td><td>$12.70</td><td>$14.30</td></tr>
<tr><td>EPDM, ballasted</td><td>$4.85</td><td>$10.10</td><td>$11.15</td></tr>
<tr><td>EPDM, mechanically attached</td><td>$5.35</td><td>$12.70</td><td>$14.30</td></tr>
<tr><td>EPDM, fully adhered</td><td>$5.60</td><td>$12.95</td><td>$14.55</td></tr>
<tr><td>PVC, mechanically attached</td><td>$5.85</td><td>$13.20</td><td>$14.75</td></tr>
<tr><td>PVC, fully adhered</td><td>$6.10</td><td>$13.45</td><td>$15.00</td></tr>
</tbody></table>
<p>{src(RO_SP + ", 2026 national averages. The insulated columns include a $1.50 per sq ft tear-off and disposal allowance")} Prices vary a lot by region, union vs. open-shop labor, building height and access, so treat these as a starting point for budgeting, not a quote. For homeowner-scale flat roofs, consumer sites report wider ranges: TPO at about $4.50 to $16 per square foot installed. {src(HA_TPO)}</p>
<h2>Membrane thickness: 45, 60, 80 or 90 mil</h2>
<p>Thicker membranes cost a little more and give you more material to weather away before the reinforcing scrim is exposed. On the national averages above, going from 45-mil to 80-mil TPO adds about $0.75 per square foot on a mechanically attached roof ($4.65 to $5.40). {src(RO_SP)}</p>
<ul><li><b>TPO:</b> usually sold in 45, 60 and 80 mil.</li><li><b>EPDM:</b> 45, 60 and 90 mil are common, with 75 mil in some systems.</li><li><b>PVC:</b> roughly 40 to 80 mil, and thicker membranes cost more. {src(ANGI_PVC)}</li></ul>
<p>Thickness matters most on roofs with heavy foot traffic (HVAC service), hail exposure, or where you want a longer manufacturer warranty, since longer warranties often require thicker sheets.</p>
<h2>Attachment method: ballasted vs mechanically attached vs fully adhered</h2>
<p>How the membrane is held down changes cost, wind performance and which warranties you can get.</p>
<ul><li><b>Ballasted:</b> the membrane is loose-laid and held down with river stone or pavers. It's the cheapest to install, but the structure must carry the extra weight, and it's mostly used with EPDM. Ballasted systems tend to get shorter warranties, and ballasted PVC is generally not warranted. {src(RO_SP)}</li>
<li><b>Mechanically attached:</b> screws and plates fasten the membrane through the insulation into the deck, with seams welded or taped over the fasteners. It's the workhorse for TPO and PVC on steel decks.</li>
<li><b>Fully adhered:</b> the membrane is glued to a cover board or insulation. It costs the most but gives a smooth, quiet roof with no flutter in wind, and it suits decks that don't hold screws well. Attachment labor alone runs roughly $1.50 to $2.50 per sq ft ballasted, $2 to $3 fastened and $2.75 to $3.50 adhered on HomeAdvisor's figures. {src(HA_TPO)}</li></ul>
<h2>Insulation, cover board and tear-off</h2>
<p>Insulation is often the single largest line item on a replacement. Energy codes usually require a reroof that removes the old roof down to the deck to meet current insulation levels, which is why the R-25 and R-30 columns above roughly double the price. Polyiso (ISO) board is the usual choice under mechanically attached and adhered systems; on HomeAdvisor's figures polyiso runs about $1.60 to $2.40 per sq ft. {src(HA_TPO)}</p>
<ul><li><b>Tear-off and disposal:</b> about $1.00 to $2.00 per square foot is typical. {src(RO_SP)}</li>
<li><b>Tapered insulation:</b> adds cost but builds slope toward drains to stop ponding. See <a href="/commercial-roof-drainage/">commercial roof drainage</a>.</li>
<li><b>Cover board:</b> a thin gypsum or high-density board over the insulation that adds hail and foot-traffic resistance.</li>
<li><b>Wet insulation:</b> if a moisture survey shows wet areas, they must be cut out and replaced. Ask for a per-square-foot unit price in the bid.</li></ul>
<h2>Warranty tiers and what they add</h2>
<p>Manufacturers typically offer system warranties in 10, 15, 20 and sometimes 25 or 30-year terms. Longer terms usually require a thicker membrane, specific insulation and fasteners from the same maker, a certified installer and a manufacturer inspection at completion, all of which raise cost. Published cost data rarely breaks out the price of each tier, so ask every bidder to price the same term. A "no dollar limit" (NDL) warranty covers repairs regardless of cost, while a "penal sum" warranty caps payout, often at the original installed cost. See <a href="/commercial-roof-warranty/">commercial roof warranties</a> for what voids them.</p>
<h2>Which membrane fits your building</h2>
<table><thead><tr><th>If your building...</th><th>Usually consider</th></tr></thead><tbody>
<tr><td>Is in a hot or mixed climate and pays a big cooling bill</td><td>White TPO or PVC</td></tr>
<tr><td>Has kitchen exhaust, grease or chemical discharge</td><td>PVC (or protection pads near fans)</td></tr>
<tr><td>Is in snow country, or cooling cost matters less</td><td>EPDM</td></tr>
<tr><td>Has a strong structure and a tight budget</td><td>Ballasted EPDM or TPO</td></tr>
<tr><td>Is in a high-wind or hurricane zone</td><td>Fully adhered or mechanically attached to a tested wind rating</td></tr>
</tbody></table>
<p>For the plain-English comparison of the three membranes, see <a href="/tpo-vs-epdm/">TPO vs EPDM vs PVC</a>.</p>
<h2>What a fair single-ply bid includes</h2>
<ol><li>Membrane type, brand, thickness (mils) and color.</li><li>Attachment method and the wind uplift rating it's designed to.</li><li>Insulation type, total R-value, tapered layout and cover board.</li><li>Tear-off or recover, with the moisture survey or core results that justify it.</li><li>Unit prices for wet insulation and deck replacement.</li><li>Flashing at curbs, walls and drains, plus new edge metal.</li><li>Warranty term, NDL or penal sum, and who registers it.</li><li>Permit, crane, dumpster and HVAC disconnects.</li></ol>
<h2>Get comparable bids</h2>
<p>The best way to know what your roof should cost is to put two or three local commercial roofers on the same written scope. Bedrock Roof can connect you with independent commercial contractors in your area for a <a href="#quote">free quote and roof assessment</a>. For a budget plan across several buildings, see <a href="/commercial-roof-budget/">commercial roof budgeting</a>.</p>""",
 "Single-ply roof cost", "roofsky",
 [("How much does a TPO roof cost per square foot for a commercial building?", "National averages run about $4.65 to $5.70 per square foot for a mechanically attached or adhered TPO membrane over an existing roof, and about $12 to $14.65 per square foot with tear-off and R-25 to R-30 insulation (Roof Observations, 2026). Local prices vary."),
  ("Is EPDM cheaper than TPO?", "They're close. On 2026 national averages, a 60-mil mechanically attached EPDM roof runs about $5.35 per square foot versus about $5.10 for TPO, while ballasted systems are the cheapest of all for both."),
  ("Why does PVC roofing cost more than TPO?", "PVC membranes cost more to make and are chosen for grease and chemical resistance, so they carry a premium of about $0.75 per square foot over comparable TPO on 2026 national averages."),
  ("What is the cheapest way to install a single-ply roof?", "A ballasted system, where the membrane is loose-laid and held down with stone, is usually cheapest, but the structure must handle the weight and warranties tend to be shorter."),
  ("How much does insulation add to a flat roof replacement?", "A lot. Adding R-25 to R-30 of above-deck insulation plus tear-off roughly doubles the price per square foot compared with a membrane-only recover, according to 2026 national averages."),
  ("Does a thicker TPO membrane last longer?", "A thicker membrane has more material above the reinforcing scrim, so it generally tolerates weathering and foot traffic longer. It also often qualifies for longer manufacturer warranties.")],
 "TPO, EPDM and PVC prices by thickness, attachment and insulation.",
 ["/tpo-vs-epdm/", "/commercial-roof-replacement-cost/", "/commercial-roof-warranty/", "/commercial-roof-recover/"]),

# ---------------------------------------------------------------- 2. mod bit
("/commercial-modified-bitumen-roof/", "Modified Bitumen Roofing: SBS vs APP, Cost &amp; Lifespan | Bedrock Roof",
 "Modified bitumen roofing: SBS vs APP, cost and lifespan",
 "Modified bitumen roofing explained: SBS vs APP, torch-down vs cold-applied vs self-adhered, cost per sq ft, lifespan, and which commercial roofs it suits best.",
 "A tough, multi-ply asphalt roof that many commercial buildings still use. Here's how it works and what it costs.",
 f"""<div class="callout quick"><b>Quick answer:</b> Modified bitumen ("mod bit") is an asphalt roofing sheet reinforced with polyester or fiberglass and blended with polymers, installed in two or three plies. <b>SBS</b> is rubbery and flexible, good in cold climates; <b>APP</b> is plastic-like and suits hot, sunny climates. Commercial national averages run about <b>$9 to $12.60 per square foot</b> over an existing roof and <b>$15.60 to $20.20</b> with tear-off and code insulation, and a 3-ply system typically lasts about 25% longer than a 2-ply. {src(RO_MB + ", updated January 2026")}</div>
<h2>What modified bitumen is</h2>
<p>Modified bitumen is the modern descendant of the built-up "tar and gravel" roof. Instead of mopping many layers of felt and hot asphalt on site, the factory makes rolls of asphalt already mixed with polymer modifiers and a reinforcing mat. The roofer installs a base sheet and one or two cap sheets, lapping and sealing the seams. The top sheet usually has mineral granules (like a shingle) to protect it from UV, or a reflective coating.</p>
<p>Because it's multi-ply, mod bit has redundancy: a puncture in the cap sheet doesn't necessarily mean a leak. That's a big reason it's still common on schools, retail, multifamily and roofs that get foot traffic.</p>
<h2>SBS vs APP</h2>
<table><thead><tr><th></th><th>SBS (styrene-butadiene-styrene)</th><th>APP (atactic polypropylene)</th></tr></thead><tbody>
<tr><td>Feel</td><td>Rubbery, flexible</td><td>Stiffer, plastic-like</td></tr>
<tr><td>Best climate</td><td>Cold and freeze-thaw regions</td><td>Hot, sunny regions</td></tr>
<tr><td>Install methods</td><td>Torch, hot-mopped asphalt, cold adhesive or self-adhered</td><td>Mostly torch-applied; should not be hot-mopped</td></tr>
<tr><td>Cost, 2-ply (membrane only)</td><td>About $9.63 per sq ft</td><td>About $9.13 per sq ft</td></tr>
<tr><td>Cost, 3-ply (membrane only)</td><td>About $12.63 per sq ft</td><td>About $11.88 per sq ft</td></tr>
</tbody></table>
<p>{src(RO_MB + " national averages; APP hot-mopping note from the same source")} Consumer-focused sites quote lower totals for small residential flat roofs, about $4 to $7.50 per square foot installed, and say both types cost about the same. {src(HG_MB)}</p>
<h2>Installation methods: torch-down, hot-mopped, cold-applied, self-adhered</h2>
<ul><li><b>Torch-applied (torch-down):</b> the roofer melts the back of the sheet with a propane torch and rolls it into place. Fast and proven, but it's open flame on a roof. Many building owners, insurers and some cities restrict torching on occupied buildings or over combustible decks. Ask about the contractor's fire-watch plan and insurance.</li>
<li><b>Hot-mopped:</b> SBS sheets set in hot asphalt from a kettle, the traditional built-up method. Odor and fumes are a concern near air intakes.</li>
<li><b>Cold-applied:</b> sheets set in a solvent or water-based adhesive. No flame, less odor than hot asphalt, but cure time depends on temperature.</li>
<li><b>Self-adhered:</b> peel-and-stick sheets. Many brands now make self-adhesive rolls, which avoids flame and kettles entirely. {src(HG_MB)} They work best within the manufacturer's temperature range and over clean, primed surfaces.</li></ul>
<h2>Cost with tear-off and insulation</h2>
<p>Like every low-slope roof, the full-replacement price depends mostly on what's under the membrane. National averages with tear-off ($1 to $2 per sq ft included) and new insulation: {src(RO_MB)}</p>
<table><thead><tr><th>System</th><th>Recover (no insulation)</th><th>Tear-off + R-25</th><th>Tear-off + R-30</th></tr></thead><tbody>
<tr><td>APP, 2-ply</td><td>$9.13</td><td>$15.63</td><td>$16.73</td></tr>
<tr><td>APP, 3-ply</td><td>$11.88</td><td>$18.38</td><td>$19.48</td></tr>
<tr><td>SBS, 2-ply</td><td>$9.63</td><td>$16.13</td><td>$17.23</td></tr>
<tr><td>SBS, 3-ply</td><td>$12.63</td><td>$19.13</td><td>$20.23</td></tr>
</tbody></table>
<p>Mod bit generally costs more than a single-ply membrane on these same national averages; compare with <a href="/commercial-single-ply-roof-cost/">TPO, EPDM and PVC costs</a>. Owners pay the premium for redundancy and puncture resistance.</p>
<h2>How long modified bitumen lasts</h2>
<p>Published lifespans range from about 10 to 20 years on residential cost guides to 20 to 25 years on others, and a 3-ply system typically lasts about 25% longer than a 2-ply one, all else equal. {src(HG_MB, FIXR, RO_MB)} Real life depends on drainage, UV exposure, foot traffic and maintenance. Ponding water and neglected seams are what usually end a mod bit roof early. See <a href="/commercial-roof-lifespan/">commercial roof lifespan</a>.</p>
<h2>Where modified bitumen fits (and where it doesn't)</h2>
<ul><li><b>Good fit:</b> roofs with regular foot traffic, small or cut-up roofs with lots of penetrations, buildings where you want multi-ply redundancy, and cold climates (SBS).</li>
<li><b>Good fit:</b> recovering an old built-up roof, since the materials are compatible asphalt.</li>
<li><b>Less ideal:</b> very large, simple warehouse roofs where single-ply is usually cheaper per square foot.</li>
<li><b>Less ideal:</b> roofs with grease or oil exhaust, which attacks asphalt products.</li>
<li><b>Energy codes:</b> a dark granulated cap sheet may not meet cool-roof rules in some places. Reflective granules or coatings can help. See <a href="/commercial-cool-roof/">commercial cool roofs</a>.</li></ul>
<h2>Repair and maintenance tips</h2>
<p>Mod bit is easy to patch with compatible material, which is one of its strengths. Watch for open laps at seams, blistering, alligatoring (surface cracking), granule loss and cracked flashing at walls and curbs. A reflective coating applied while the roof is still sound can extend its life; see <a href="/commercial-roof-coatings/">commercial roof coatings</a>. Inspect at least twice a year and after major storms.</p>
<h2>Regional notes</h2>
<ul><li><b>Snow country:</b> SBS stays flexible through freeze-thaw cycles; pay attention to ice at drains and parapet scuppers.</li><li><b>Hot, sunny regions:</b> APP or a reflective cap sheet helps the surface resist UV and may be needed for energy codes.</li><li><b>Hail belt:</b> multi-ply systems tolerate impacts well, but check granule loss and cap sheet fractures after storms. See <a href="/hail-damage-roof/">hail damage</a>.</li><li><b>Wildfire West:</b> ask for a Class A fire-rated assembly.</li></ul>
<h2>Questions to ask a mod bit bidder</h2>
<ol><li>SBS or APP, and how many plies?</li><li>Torch, hot-mopped, cold-applied or self-adhered, and why that method for this building?</li><li>If torching, what's your fire-safety plan and who carries the hot-work insurance?</li><li>What's the cap sheet surface, and does it meet our local cool-roof requirements?</li><li>What manufacturer warranty term will the system qualify for?</li></ol>
<p>Want a second opinion on a mod bit bid, or prices for mod bit vs single-ply on the same roof? Request a <a href="#quote">free quote</a> and we'll connect you with independent local commercial roofers.</p>""",
 "Modified bitumen", "crew1",
 [("What is the difference between SBS and APP modified bitumen?", "SBS is rubber-modified and stays flexible in the cold, so it suits northern climates and can be torched, hot-mopped, cold-applied or self-adhered. APP is plastic-modified, handles heat and UV well, and is mostly torch-applied."),
  ("How much does a modified bitumen roof cost per square foot?", "For commercial roofs, 2026 national averages run about $9 to $12.60 per square foot for the membrane alone and about $15.60 to $20.20 with tear-off and code insulation, according to Roof Observations. Small residential flat roofs are often quoted lower."),
  ("How long does a modified bitumen roof last?", "Commonly 10 to 25 years depending on the source, climate and maintenance. A 3-ply system typically lasts about 25% longer than a 2-ply system."),
  ("Is torch-down roofing safe?", "It's a proven method when done by trained crews with fire watch, but it uses open flame. Many owners and insurers prefer cold-applied or self-adhered modified bitumen on occupied buildings or combustible decks."),
  ("Is modified bitumen better than TPO?", "Neither is better everywhere. Modified bitumen offers multi-ply redundancy and puncture resistance; TPO is usually cheaper per square foot and reflective. Many owners get both priced.")],
 "SBS vs APP, install methods, cost and lifespan.",
 ["/flat-roof-types/", "/commercial-single-ply-roof-cost/", "/commercial-built-up-roof/", "/commercial-roof-lifespan/"]),

# ---------------------------------------------------------------- 3. BUR
("/commercial-built-up-roof/", "Built-Up Roof (Tar and Gravel): Cost, Lifespan, Repair | Bedrock Roof",
 "Built-up roofing (tar and gravel): how it works, cost and lifespan",
 "How a built-up (tar and gravel) roof works, what BUR costs per square foot, how long it lasts, and when to repair, coat, recover or replace it.",
 "The original flat roof, still on thousands of commercial buildings. Here's how to manage one.",
 f"""<div class="callout quick"><b>Quick answer:</b> A built-up roof (BUR) is made of several plies of asphalt-soaked felt with hot asphalt between them, topped with gravel. It's heavy, durable and redundant. Tar and gravel roofs average about <b>$6 per square foot</b>, typically <b>$4 to $10</b>, and last an average of about 30 years (up to 40 with good drain maintenance and annual inspections). Repairs average about $1,200. {src(ANGI_TG + ", 2026")}</div>
<h2>How a built-up roof works</h2>
<p>A built-up roof is assembled on site, layer by layer. A typical federal specification calls for four plies of asphalt-impregnated glass-fiber felts with roofing asphalt mopped between each ply, finished with a flood coat of asphalt and gravel embedded in it. {src(GSA)} The gravel shields the asphalt from UV and foot traffic, and the multiple plies mean a single cut rarely becomes a leak.</p>
<p>People call it "tar and gravel" because older roofs used coal-tar pitch. Most BUR today uses asphalt. Some systems use a smooth or mineral-surfaced cap sheet instead of gravel, and many newer "hybrid" roofs pair BUR plies with a <a href="/commercial-modified-bitumen-roof/">modified bitumen</a> cap sheet.</p>
<h2>What a built-up roof costs</h2>
<table><thead><tr><th>Item</th><th>Typical cost</th><th>Source</th></tr></thead><tbody>
<tr><td>Tar and gravel roof, installed</td><td>About $4&ndash;$10 per sq ft (average about $6)</td><td>{ANGI_TG}</td></tr>
<tr><td>BUR on a flat roof (low-end consumer data)</td><td>About $1.37&ndash;$3.91 per sq ft</td><td>{FIXR}</td></tr>
<tr><td>Tar and gravel repair</td><td>About $150&ndash;$8,000 (average about $1,200)</td><td>{ANGI_TG}</td></tr>
<tr><td>Removal and disposal (home-size roof)</td><td>About $1,000&ndash;$1,500</td><td>{ANGI_TG}</td></tr>
</tbody></table>
<p>These are national figures largely drawn from residential and small commercial work, and they vary a lot by region. Large commercial BUR replacements also carry the cost of insulation, tapered slope, edge metal and the gravel removal itself, which is heavy and slow. On a commercial building, compare per-square-foot prices only for the same scope.</p>
<h2>How long BUR lasts</h2>
<p>Tar and gravel roofs last an average of about 30 years, and up to 40 with regular drain maintenance and annual inspections. {src(ANGI_TG)} Other cost guides list 20 to 30 years for BUR. {src(FIXR)} Many owners find the roof outlasts its manufacturer warranty by years if drains are kept clear and the flashings are maintained. Compare all systems on <a href="/commercial-roof-lifespan/">commercial roof lifespan</a>.</p>
<h2>Common BUR problems</h2>
<ul><li><b>Blisters:</b> pockets of trapped air or moisture between plies. Small, stable blisters are often left alone; split ones get cut and patched.</li><li><b>Alligatoring:</b> cracked, scaly asphalt where gravel has washed or blown away and UV has dried the surface.</li><li><b>Bare spots:</b> gravel scoured by wind, foot traffic or water flow.</li><li><b>Flashing failures:</b> at walls, curbs and pitch pans, where most leaks start.</li><li><b>Ponding:</b> standing water speeds deterioration. See <a href="/commercial-roof-drainage/">commercial roof drainage</a>.</li><li><b>Wet insulation:</b> a hidden leak can soak the insulation for a long way before you see a stain inside.</li></ul>
<h2>Repair, coat, recover or replace?</h2>
<p>The right answer depends on how much of the roof is wet and how many layers you already have.</p>
<table><thead><tr><th>Condition</th><th>Usually</th></tr></thead><tbody>
<tr><td>Isolated leaks, flashing problems, a few blisters, insulation dry</td><td>Repair</td></tr>
<tr><td>Aging surface but watertight, insulation mostly dry</td><td>Repair plus a restoration coating (gravel usually removed first)</td></tr>
<tr><td>Sound, dry roof but you want a new membrane, and only one existing roof layer</td><td>Recover may be allowed</td></tr>
<tr><td>Widespread wet insulation, deck damage, or already two roof layers</td><td>Full tear-off and replacement</td></tr>
</tbody></table>
<p>Model building codes do not allow a new roof over an existing one that is water-soaked or deteriorated, or where there are already two or more roof coverings. {src(BEO)} A moisture survey (infrared, nuclear or capacitance) and a few core cuts tell you which row you're in. See <a href="/commercial-roof-recover/">roof recover vs tear-off</a>.</p>
<h2>Replacing a BUR: what to replace it with</h2>
<ul><li><b>New BUR or hybrid BUR/mod bit:</b> keeps multi-ply redundancy; heavier and involves hot kettles on site.</li><li><b>Single-ply (TPO, EPDM, PVC):</b> usually lighter and less expensive per square foot. See <a href="/commercial-single-ply-roof-cost/">single-ply costs</a>.</li><li><b>Spray foam:</b> can sometimes go over a dry, well-adhered existing roof and adds insulation.</li></ul>
<p>Removing gravel and multiple plies is messy and loud. Plan around tenants, protect rooftop air intakes from asphalt fumes, and ask whether the old roofing materials should be tested for asbestos before tear-off.</p>
<h2>A simple BUR maintenance routine</h2>
<p>Most of a built-up roof's life is decided by drainage and flashing care, not the plies themselves. A basic plan for owners and facility managers:</p>
<ul><li>Inspect in spring and fall, and after hail or high-wind events.</li><li>Clear drains, scuppers and gutters of gravel, leaves and debris every visit.</li><li>Redistribute gravel over bare spots so the asphalt isn't exposed to sun.</li><li>Check base flashings, counterflashings and pitch pans, and reseal open laps.</li><li>Keep HVAC contractors on walkway pads and note any new penetrations they add.</li><li>Log every leak with date, weather and interior location so a roofer can trace patterns.</li></ul>
<p>Our <a href="/commercial-roof-maintenance/">commercial roof maintenance checklist</a> has a printable version.</p>
<h2>Questions to ask before you approve BUR work</h2>
<ol><li>How many roof layers are on the building now?</li><li>Did you scan for wet insulation, and where did you core?</li><li>Will the gravel be reused, replaced or swapped for a cap sheet?</li><li>How will you control asphalt fumes near air intakes and occupied spaces?</li><li>What warranty comes with the work, and what maintenance does it require?</li></ol>
<p>Have an older tar and gravel roof with leaks? Bedrock Roof can connect you with independent commercial roofers for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Built-up roof", "roofsky",
 [("How much does a tar and gravel roof cost?", "Angi reports an average of about $6 per square foot in 2026, with most projects between $4 and $10 per square foot. Large commercial jobs vary with insulation, access and tear-off."),
  ("How long does a built-up roof last?", "Tar and gravel roofs last about 30 years on average and up to 40 with regular drain maintenance and annual inspections, according to Angi. Other guides list 20 to 30 years."),
  ("Can you put a new roof over tar and gravel?", "Sometimes. Codes don't allow a recover over a water-soaked or deteriorated roof or where two roof layers already exist, and the gravel usually has to be removed first."),
  ("How much does it cost to repair a tar and gravel roof?", "Angi puts the average at about $1,200, with a range of about $150 to $8,000 depending on the size of the damage."),
  ("Is a built-up roof the same as modified bitumen?", "No. A built-up roof is made on site from several plies of felt and hot asphalt, usually with gravel on top. Modified bitumen comes as factory-made polymer-modified rolls installed in two or three plies.")],
 "How BUR works, cost, lifespan, and repair vs replace.",
 ["/flat-roof-types/", "/commercial-modified-bitumen-roof/", "/commercial-roof-recover/", "/flat-roof-repair/"]),

# ---------------------------------------------------------------- 4. SPF
("/commercial-spray-foam-roof/", "Spray Foam (SPF) Roofing: Cost, R-Value, Recoating | Bedrock Roof",
 "Spray foam roofing: cost, R-value, recoating, pros and cons",
 "Spray polyurethane foam (SPF) roofing explained: cost per sq ft, R-value per inch, silicone vs acrylic topcoats, recoat schedule, lifespan, pros and cons.",
 "A seamless foam roof that's also insulation. Here's what it costs and what it takes to keep it working.",
 f"""<div class="callout quick"><b>Quick answer:</b> A spray polyurethane foam (SPF) roof is liquid foam sprayed on site that expands into a seamless, insulating layer, then protected with an elastomeric topcoat. Commercial national averages run about <b>$7 to $13.25 per square foot</b> for 2 to 5 inches of foam with a silicone coating, and roofing foam provides roughly <b>R-5 to R-7.5 per inch</b>. The topcoat must be renewed periodically (often every 10 to 20 years); a silicone recoat alone runs about $2.25 per square foot. {src(RO_SPF + ", updated January 2026")}</div>
<h2>How a spray foam roof works</h2>
<p>Two liquid components are mixed at the spray gun and expand into closed-cell foam that bonds to the existing roof or deck. The crew builds it up in passes to the specified thickness, and can add extra foam in low spots to create slope and stop ponding. Because foam breaks down in sunlight, it must be covered with a UV-resistant coating, usually silicone, acrylic or polyurethane. The result has no seams, conforms to odd shapes and penetrations, and adds insulation in the same step.</p>
<h2>What SPF roofing costs</h2>
<table><thead><tr><th>Foam thickness (with silicone coating)</th><th>Light prep</th><th>Heavy prep</th></tr></thead><tbody>
<tr><td>2 inches</td><td>$7.00 / sq ft</td><td>$8.75 / sq ft</td></tr>
<tr><td>3 inches</td><td>$8.50 / sq ft</td><td>$10.25 / sq ft</td></tr>
<tr><td>4 inches</td><td>$10.00 / sq ft</td><td>$11.75 / sq ft</td></tr>
<tr><td>5 inches</td><td>$11.50 / sq ft</td><td>$13.25 / sq ft</td></tr>
</tbody></table>
<p>{src(RO_SPF + ", 2026 national averages for commercial low-slope roofs; foam alone about $1.50 per inch")} Consumer sites quote lower "all-in" figures for small roofs, about $4 to $7 per square foot, excluding old roof removal. {src(ANGI_SPF)} Removing the old roof, if needed, adds about $1 to $3 per square foot. {src(HA_SPF)}</p>
<h2>R-value and energy</h2>
<p>Roofing-grade SPF is a medium- to high-density closed-cell foam. Published values are about R-5 to R-7.5 per inch depending on formulation, {src(RO_SPF)} and HomeAdvisor lists medium-density foam at about R-5.5 to R-6.6 per inch. {src(HA_SPF)} So 3 inches gives you roughly R-15 to R-22, and you can spray thicker to reach the R-value your energy code requires on a reroof. Because it's continuous, SPF also seals gaps and fastener holes that let heat bypass board insulation. A white topcoat adds the cool-roof benefit in hot climates; see <a href="/commercial-cool-roof/">commercial cool roofs</a>.</p>
<h2>Topcoats and the recoat schedule</h2>
<p>The coating is the part that wears. Keep it intact and the foam can last decades.</p>
<table><thead><tr><th>Coating</th><th>Installed cost per sq ft</th><th>Notes</th></tr></thead><tbody>
<tr><td>Acrylic</td><td>$1.25&ndash;$2.25</td><td>Water-based, reflective, budget option; best where water drains well</td></tr>
<tr><td>Silicone</td><td>$2.00&ndash;$3.50</td><td>Handles ponding and UV well; future recoats generally need silicone</td></tr>
<tr><td>Polyurethane (two-coat system)</td><td>$2.50&ndash;$4.00</td><td>Tough, good for foot traffic</td></tr>
</tbody></table>
<p>{src(RO_SPF)} Recommended recoat intervals vary by source and coating: about every 10 to 20 years on one, and every 10 to 15 years on another. {src(RO_SPF, HA_SPF)} Building codes generally allow a new protective coating over an existing SPF roof without tearing it off, which is part of what makes SPF attractive long term. {src(FRSA)} More on coatings: <a href="/commercial-roof-coatings/">commercial roof coatings</a>.</p>
<h2>How long a foam roof lasts</h2>
<p>With proper application and recoating on schedule, sources put SPF roofs at about 20 to 50 years, and often over 20 years with proper maintenance. {src(HA_SPF, RO_SPF)} The big variable is maintenance. Bird pecking, foot traffic, hail and neglected coating wear let UV and water into the foam.</p>
<h2>Pros and cons</h2>
<table><thead><tr><th>Pros</th><th>Cons</th></tr></thead><tbody>
<tr><td>Seamless; no laps or seams to fail</td><td>Weather-sensitive install: needs dry surfaces and suitable temperature and wind</td></tr>
<tr><td>Adds continuous insulation in the same step</td><td>Overspray risk to cars and neighboring buildings on windy days</td></tr>
<tr><td>Can build slope to fix ponding</td><td>Quality depends heavily on applicator skill</td></tr>
<tr><td>Lightweight; often applied over a dry existing roof</td><td>Coating must be maintained and renewed</td></tr>
<tr><td>Recoat can renew it without tear-off</td><td>Damage from birds, traffic or hail needs prompt sealing</td></tr>
</tbody></table>
<h2>When SPF is a good fit</h2>
<ul><li>Hot, sunny regions (the Southwest uses a lot of SPF) where insulation and reflectivity both pay.</li><li>Roofs with lots of penetrations, odd shapes or ponding problems.</li><li>A dry, well-adhered existing roof that's eligible for recover (confirm with a moisture survey; see <a href="/commercial-roof-recover/">recover vs tear-off</a>).</li><li>Owners willing to inspect yearly and recoat on schedule.</li></ul>
<h2>Inspection and care for a foam roof</h2>
<p>An SPF roof rewards attention. Walk it (or have it walked) at least once a year and after hail.</p>
<ul><li><b>Coating wear:</b> look for thin, chalky or eroded areas, especially near drains and on high-traffic paths.</li><li><b>Mechanical damage:</b> bird pecks, dropped tools and hail can open small holes. Seal them promptly with compatible sealant so water and UV don't reach the foam.</li><li><b>Blisters or soft spots:</b> can signal moisture or poor adhesion; have them cut and tested.</li><li><b>Edges and penetrations:</b> check terminations, curbs and pipes where foam meets other materials.</li></ul>
<p>Keep the warranty paperwork, coating product data and recoat history in your building file. Future buyers, lenders and insurers often ask for them.</p>
<h2>Questions to ask a foam contractor</h2>
<ol><li>What foam density and final thickness, and how will you verify thickness?</li><li>Which coating, at what dry mil thickness, and is it a manufacturer-warranted system?</li><li>How do you handle overspray and wind limits?</li><li>What prep does the existing roof need, and did you check it for moisture?</li><li>What's the recoat schedule and expected recoat cost?</li></ol>
<p>Thinking about foam for your building? Request a <a href="#quote">free quote</a> and Bedrock Roof will connect you with independent local commercial roofers who can price SPF alongside a membrane option.</p>""",
 "Spray foam roof", "crew3",
 [("How much does a spray foam roof cost per square foot?", "For commercial low-slope roofs, 2026 national averages run about $7 to $13.25 per square foot for 2 to 5 inches of foam with a silicone coating, depending on thickness and prep, according to Roof Observations."),
  ("What is the R-value of spray foam roofing?", "Roofing SPF provides roughly R-5 to R-7.5 per inch depending on density and formulation, so 3 inches gives about R-15 to R-22."),
  ("How often does a spray foam roof need to be recoated?", "Typically every 10 to 20 years depending on the coating type, thickness and exposure. Inspect it yearly and reseal any damage promptly."),
  ("How long does a spray foam roof last?", "Sources put a properly applied and recoated SPF roof at about 20 to 50 years. Skipping recoats is the main reason foam roofs fail early."),
  ("Can spray foam go over an existing roof?", "Often, if the existing roof is dry, well attached and the building has not reached the code limit on roof layers. A moisture survey should confirm the old roof is dry first.")],
 "SPF cost, R-value, coatings and recoat schedule.",
 ["/commercial-roof-coatings/", "/flat-roof-types/", "/commercial-roof-recover/", "/commercial-cool-roof/"]),

# ---------------------------------------------------------------- 5. metal
("/commercial-metal-roof/", "Commercial Metal Roofing: Standing Seam, R-Panel &amp; Retrofit | Bedrock Roof",
 "Commercial metal roofing: standing seam, R-panel and retrofit options",
 "Commercial metal roofs explained: standing seam vs R-panel, retrofit over existing metal or flat roofs, coatings, typical cost per sq ft and 60-year lifespans.",
 "Metal can be the longest-lasting roof a commercial owner buys. Here's how to choose the right system.",
 f"""<div class="callout quick"><b>Quick answer:</b> Commercial metal roofs come in two main families: <b>exposed-fastener panels</b> (R-panel, PBR) screwed through the face, and <b>standing seam</b> panels joined by raised seams with hidden clips. Installed national averages start around $8.25 per square foot for basic exposed-fastener steel and reach $42 for premium metals like copper; standing seam on low-slope roofs runs about $14.75 to $42. Research for the Metal Construction Association found unpainted Galvalume steel roofs built with best practices can last more than 60 years. {src(RO_MET, FIXR, MCA60)}</div>
<h2>Standing seam vs R-panel</h2>
<table><thead><tr><th></th><th>Exposed fastener (R-panel, PBR)</th><th>Standing seam</th></tr></thead><tbody>
<tr><td>How it attaches</td><td>Screws with rubber washers through the panel face</td><td>Concealed clips; seams mechanically seamed or snapped</td></tr>
<tr><td>Minimum slope</td><td>Needs more slope; check the manufacturer</td><td>Structural systems are made for low slopes</td></tr>
<tr><td>Thermal movement</td><td>Fixed; screws can loosen over time</td><td>Floating clips let panels expand and contract</td></tr>
<tr><td>Maintenance</td><td>Re-tighten or replace screws and washers periodically</td><td>Little routine fastener maintenance</td></tr>
<tr><td>Typical buildings</td><td>Warehouses, agricultural, pre-engineered metal buildings</td><td>Offices, schools, retail, warehouses wanting long life</td></tr>
<tr><td>Relative cost</td><td>Lower</td><td>Higher</td></tr>
</tbody></table>
<p>Standing seam comes in "architectural" profiles meant for steeper roofs over solid decking and "structural" profiles that can span between purlins and handle low slopes. For residential metal pricing see <a href="/metal-roof-cost/">metal roof cost</a> and <a href="/standing-seam-metal-roof/">standing seam metal roofs</a>.</p>
<h2>What commercial metal roofing costs</h2>
<table><thead><tr><th>System</th><th>Installed cost (national)</th><th>Source</th></tr></thead><tbody>
<tr><td>Basic exposed-fastener steel panels</td><td>From about $8.25 per sq ft</td><td>{RO_MET}</td></tr>
<tr><td>Standing seam on a flat or low-slope roof</td><td>About $14.75&ndash;$42 per sq ft</td><td>{FIXR}</td></tr>
<tr><td>High-end metals (e.g., copper)</td><td>Up to about $42 per sq ft</td><td>{RO_MET}</td></tr>
<tr><td>Tear-off of existing roof</td><td>About $1&ndash;$3 per sq ft</td><td>{RO_MET}</td></tr>
<tr><td>Heavier gauge or premium finish</td><td>Adds about 10%&ndash;25% to total</td><td>{RO_MET}</td></tr>
</tbody></table>
<p>These figures lean on homes and small buildings. Panel profile, gauge, insulation, wind rating and access move the price on large jobs, so local bids can land well outside these ranges.</p>
<h2>Retrofit: new metal over an existing roof</h2>
<p>One of metal's biggest advantages on commercial buildings is that it can often go over the old roof. The Metal Construction Association describes three common retrofit approaches: light-gauge steel framing over existing flat roofs on the building's existing structure, sub-framing over existing low-slope roofs, and sub-framing over existing metal roofs. Insulation can be added in the space between, and sloped systems are designed to current wind and gravity loads. {src(MCA)}</p>
<ul><li><b>Metal over metal:</b> new panels ride on clips or sub-purlins attached through the old panels into the original purlins. No tear-off, no exposure of the interior.</li><li><b>Slope-build-up over flat roofs:</b> light-gauge framing creates a pitched roof over a leaky low-slope membrane, which solves chronic ponding.</li><li><b>Code note:</b> codes that normally limit recovering treat complete, separate systems such as standing seam over an existing roof differently. Florida's existing-building code, which follows the model code, lists them as an exception to tear-off. {src(FRSA)}</li></ul>
<p>An engineer should confirm that the existing purlins and frame can carry the new loads. In one trade report, installers said a high-end standing seam retrofit can cost "about the same price or as little as 25 percent more" than a single-ply recover. {src(BEO_MET + ", 2015")} Treat that as one data point and get your own bids.</p>
<h2>Coatings and finishes</h2>
<ul><li><b>Galvalume (aluminum-zinc coated steel):</b> the standard bare finish for commercial panels; the MCA study above was on unpainted Galvalume.</li><li><b>Painted finishes (PVDF/Kynar, SMP):</b> PVDF holds color and gloss longer; SMP costs less. Light, reflective colors can help meet cool-roof requirements.</li><li><b>Field-applied coatings:</b> on old exposed-fastener roofs, a restoration coating plus fastener and seam treatment can extend life when rust is still surface-level. See <a href="/commercial-roof-coatings/">commercial roof coatings</a>.</li></ul>
<h2>How long commercial metal lasts</h2>
<p>Research by the Metal Construction Association and a zinc-coated steel association concluded that an unpainted Galvalume roof built today with best practices has an expected service life in excess of 60 years. {src(MCA60)} Real-world life depends on coastal salt exposure, chemical fumes, fastener maintenance on exposed-fastener roofs, and whether dissimilar metals (like copper flashing on steel) were mixed. See <a href="/commercial-roof-lifespan/">commercial roof lifespan</a>.</p>
<h2 id="solar">Is a metal roof good for solar?</h2>
<p>A sound standing seam roof is one of the easiest commercial roofs to put panels on. The clamps grip the raised seams, so nothing has to go through the roof. It is also one of the few roofs likely to outlast the panels.</p>
<table><thead><tr><th></th><th>Expected life</th></tr></thead><tbody>
<tr><td>Coated steel standing seam roof</td><td>About 70 years</td></tr>
<tr><td>Solar panels</td><td>About 28 to 37 years</td></tr>
<tr><td>Non-metal commercial roofs</td><td>Generally 15 to 20 years</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://iibec.org/publication-post/roof-mounted-solar-roi-and-best-practices/" rel="nofollow noopener">IIBEC Interface, January 2025</a>.</span> The authors work for a company that sells solar clamps, so read the figures as a best case for metal. Many membrane roofs do better than 20 years with care.</p>
<h3>How the panels attach</h3>
<ul><li><b>Standing seam:</b> clamps lock onto the seams and the metal can still expand and contract. Round-point set screws are the ones to ask for, because cup-point screws cut the coating and start rust. Clamps should be load-tested for your exact panel. <span class="src">Source: <a href="https://blog.s-5.com/blog/mount-to-standing-seam-metal-roof-without-voiding-warranty" rel="nofollow noopener">S-5!, a clamp maker</a>.</span></li>
<li><b>R-panel and other screw-down roofs:</b> brackets fasten through the ribs, with a gasket or sealant at each one. That adds holes to a roof that already leaks at its screws, so check the age of the washers first.</li>
<li><b>Copper:</b> keep copper lines and fittings off steel panels. The runoff corrodes them.</li></ul>
<h3>What to check before the solar bid</h3>
<ol><li><b>Can the frame take it?</b> Modules add about 2.5 pounds per square foot, and more than 3 with rails. <span class="src">Source: <a href="https://iibec.org/publication-post/roof-mounted-solar-roi-and-best-practices/" rel="nofollow noopener">IIBEC Interface, January 2025</a>.</span> Many metal buildings were engineered with little spare capacity, so find the original drawings and have an engineer check.</li>
<li><b>How old are the screws and finish?</b> If the roof needs new fasteners, a coating or a retrofit panel within 10 years or so, do that first.</li>
<li><b>What does the warranty say?</b> Get the panel maker's approval for the clamps in writing.</li>
<li><b>Are you replacing it anyway?</b> Ask for standing seam as a second price next to R-panel. The higher price buys a roof you shouldn't have to take the panels off to replace.</li></ol>
<p><b>Mind the date.</b> Business solar under 1 megawatt (AC) can still earn a 30% federal credit, but a project that starts construction now has to be running by December 31, 2027. <span class="src">Source: <a href="https://www.law.cornell.edu/uscode/text/26/48E" rel="nofollow noopener">26 U.S.C. &sect; 48E</a>; <a href="https://www.irs.gov/pub/irs-drop/n-25-42.pdf" rel="nofollow noopener">IRS Notice 2025-42</a>.</span> Ask your tax adviser what applies to you. State rules from Florida to Massachusetts are in our <a href="/commercial-roof-replacement-cost/#solar">commercial roof and solar guide</a>.</p>
<p class="chips"><a class="chip" href="#quote" data-pre="comsolar">Price a metal roof with solar &rarr;</a></p>
<h2>Regional considerations</h2>
<ul><li><b>Hurricane coast:</b> ask for a system tested to your design wind pressures and local product approvals.</li><li><b>Hail belt:</b> metal resists punctures but can dent. Check how your property policy handles cosmetic hail damage.</li><li><b>Snow country:</b> metal sheds snow, so add snow guards over entrances and design for drifting at roof steps. See <a href="/commercial-roof-snow-load/">commercial roof snow load</a>.</li><li><b>Coastal and industrial air:</b> choose finishes and fasteners rated for corrosive exposure.</li></ul>
<h2>Maintenance for commercial metal roofs</h2>
<ul><li><b>Exposed-fastener roofs:</b> check screws and washers for backing out or cracked gaskets, and replace with oversized fasteners where holes have wallowed out.</li><li><b>Seams and end laps:</b> look for open laps, failed sealant and rust starting at cut edges.</li><li><b>Flashings and curbs:</b> rooftop units and skylights are the usual leak points.</li><li><b>Debris and dissimilar metals:</b> keep copper pipe scraps, wet leaves and HVAC filters off the panels, since they speed corrosion.</li><li><b>Gutters and valleys:</b> keep them clear so water and ice don't back up under trim.</li></ul>
<h2>Questions to ask a metal bidder</h2>
<ol><li>Exposed fastener or standing seam, which profile, and what gauge?</li><li>What's the minimum slope for this panel, and does our roof meet it?</li><li>Is this a retrofit? Who verified that the structure can carry it?</li><li>What wind uplift rating and approvals does the assembly have?</li><li>What finish and warranty (paint film and weathertightness) come with it?</li></ol>
<p>Want metal priced against a membrane or a coating on your building? Request a <a href="#quote">free quote</a> and we'll connect you with independent local commercial roofers.</p>""",
 "Commercial metal roof", "metal",
 [("How much does a commercial metal roof cost per square foot?", "National cost guides put basic exposed-fastener steel at about $8.25 per square foot and up, and standing seam on low-slope roofs at about $14.75 to $42 per square foot. Large commercial jobs vary widely with profile, gauge and access."),
  ("What is the difference between R-panel and standing seam?", "R-panel is an exposed-fastener panel screwed through its face, which is cheaper but needs periodic screw maintenance. Standing seam uses hidden clips and raised seams that let panels move with temperature and suit low slopes."),
  ("Can you put a metal roof over an existing commercial roof?", "Often, yes. Retrofit systems use clips, sub-purlins or light-gauge framing over existing metal or flat roofs, and codes generally treat a complete separate system like standing seam differently from a regular recover. An engineer should verify the structure."),
  ("How long does a commercial metal roof last?", "Research for the Metal Construction Association found an unpainted Galvalume steel roof built with best practices can last more than 60 years. Exposure and maintenance affect real life."),
  ("Can you put solar panels on a commercial metal roof?", "Yes. On standing seam, clamps grip the seams without making holes. On screw-down R-panel roofs, brackets fasten through the ribs and must be sealed. Have an engineer confirm the building frame can carry the extra weight, about 2.5 to 3 or more pounds per square foot."),
  ("Are metal roofs good in hail?", "Metal resists punctures well but can dent. Dents may be cosmetic only, so check how your property insurance handles cosmetic damage to metal.")],
 "Standing seam, R-panel, retrofits, coatings and cost.",
 ["/metal-roof-cost/", "/standing-seam-metal-roof/", "/commercial-roof-lifespan/", "/commercial-roof-recover/"]),

# ---------------------------------------------------------------- 6. cool roof
("/commercial-cool-roof/", "Cool Roofs for Commercial Buildings: SRI, CRRC &amp; Codes | Bedrock Roof",
 "Cool roofs for commercial buildings: ratings, codes and real savings",
 "What makes a commercial roof cool: reflectance, emittance and SRI, CRRC ratings, Title 24 and IECC rules, ENERGY STAR status, and climate-based savings.",
 "Reflective roofs can cut cooling loads, but the payoff depends on your climate and the code you're under.",
 f"""<div class="callout quick"><b>Quick answer:</b> A cool roof reflects more sunlight and sheds more heat than a conventional roof, and on a sunny summer afternoon it can stay more than 50&deg;F cooler. Savings are biggest in hot climates and can turn into higher heating costs in cold ones. Products are rated by the Cool Roof Rating Council (CRRC) for solar reflectance, thermal emittance and SRI. ENERGY STAR stopped certifying roof products on June 1, 2022, so don't rely on that label. {src(DOE, CRRC)}</div>
<h2>What makes a roof "cool"</h2>
<p>Three numbers describe a cool roof, and you'll see them on product data sheets and in energy codes:</p>
<ul><li><b>Solar reflectance (SR):</b> the share of sunlight the surface reflects, from 0 to 1. A fresh white membrane is high; black EPDM is low.</li><li><b>Thermal emittance (TE):</b> how well the surface radiates absorbed heat away, also 0 to 1. Most non-metallic roofs are high; bare metal is low.</li><li><b>Solar Reflectance Index (SRI):</b> one number combining both, where higher is cooler.</li></ul>
<p>Codes usually use <b>aged</b> values (measured after outdoor weathering), because roofs get dirty and lose some reflectance. Always compare aged numbers, not initial ones.</p>
<h2>Where to find ratings: the CRRC directory</h2>
<p>The Cool Roof Rating Council maintains a public Rated Products Directory listing solar reflectance, thermal emittance and SRI for roofing products. {src(CRRC)} ENERGY STAR's own cool roof page now points owners to the CRRC database for product ratings. {src(ES)} If a bid or a lease, grant, or local program still mentions "ENERGY STAR roofing," ask what it actually requires, because no roofing products have been certified to ENERGY STAR since June 1, 2022. {src(CRRC)}</p>
<h2>Energy codes that require cool roofs</h2>
<p>Many commercial reroofs trigger energy-code requirements, and some codes require a reflective surface on low-slope roofs.</p>
<table><thead><tr><th>California Title 24 (2025 Energy Code), nonresidential</th><th>Requirement</th></tr></thead><tbody>
<tr><td>Low-slope roofs (under 2:12), new construction, all climate zones</td><td>Aged SR &ge; 0.63 and TE &ge; 0.75, or SRI &ge; 75</td></tr>
<tr><td>Steep-slope roofs (2:12 or more), climate zones 2 and 4&ndash;16</td><td>Aged SR &ge; 0.25 and TE &ge; 0.80, or SRI &ge; 23</td></tr>
<tr><td>Reroofs and alterations</td><td>Apply when more than 50% of the roof or 2,000 sq ft (whichever is smaller) is replaced, recovered or recoated</td></tr>
</tbody></table>
<p>{src(CEC)} Low-slope alterations in California can use a lower reflectance if added insulation meets the code's U-factor table instead. </p>
<h3>Florida, New York City and Philadelphia</h3>
<p>Cool-roof rules aren't only a western issue. Values below are for low-slope roofs.</p>
<table><thead><tr><th>Place</th><th>Reflectance</th><th>Emittance</th><th>Or SRI of</th></tr></thead><tbody>
<tr><td>Florida, over cooled space</td><td>0.55 aged</td><td>0.75</td><td>64</td></tr>
<tr><td>Florida climate zone 1A (includes Miami-Dade)</td><td>0.63 aged</td><td>0.75</td><td>75</td></tr>
<tr><td>New York City</td><td>0.70 initial</td><td>0.75</td><td>82</td></tr>
<tr><td>Philadelphia, over conditioned space</td><td>0.62 aged</td><td>0.75</td><td>75</td></tr>
</tbody></table>
<p>{src("<a href='https://coolroofs.org/resources/codes-programs-standards-2' rel='nofollow noopener'>CRRC codes and programs list</a>")} Notice that New York City uses the <b>initial</b> number and the others use the <b>three-year aged</b> number, so one product can pass in one city and need a second look in another. Philadelphia's 2026 code changes swap references to the discontinued ENERGY STAR label for CRRC ratings, so check any older spec that says "ENERGY STAR roof." {src("<a href='https://www.phila.gov/media/20260528125425/2021-Local-Changes-5.2026.pdf' rel='nofollow noopener'>Philadelphia code changes, May 2026</a>")} Each code has exceptions, and some rules are written for new buildings and additions. Ask the building department whether your reroof is covered.</p>
<p>Elsewhere, the 2024 International Energy Conservation Code sets cool-roof rules for low-slope roofs in climate zones 0 to 3, roughly the southern part of the country. Whether they apply depends on the edition your state adopted.</p>
<h2>Savings depend on climate</h2>
<p>The Department of Energy notes that cool roofs achieve the greatest cooling savings in hot climates but can increase energy costs in colder climates, because the roof absorbs less winter sun. {src(DOE)} In practice:</p>
<ul><li><b>Hot and sunny (Sun Belt, Southwest, Gulf Coast):</b> a white or reflective roof usually makes clear sense for air-conditioned buildings.</li><li><b>Mixed climates:</b> savings are real but smaller. Insulation level often matters more.</li><li><b>Cold climates and snow country:</b> heating penalty can offset cooling savings, and snow cover reduces both. Insulation and air sealing are the bigger wins.</li><li><b>Building type:</b> single-story buildings with large roofs and big cooling loads (retail, warehouses with conditioning) gain most. Unconditioned buildings gain comfort, not energy savings.</li></ul>
<h2>Ways to get a cool roof</h2>
<table><thead><tr><th>Option</th><th>Notes</th></tr></thead><tbody>
<tr><td>White TPO or PVC membrane</td><td>Most common on new low-slope roofs; see <a href="/commercial-single-ply-roof-cost/">single-ply costs</a></td></tr>
<tr><td>Reflective coating over an existing roof</td><td>Silicone or acrylic; must go over a sound, dry roof. See <a href="/commercial-roof-coatings/">roof coatings</a></td></tr>
<tr><td>Reflective cap sheet on modified bitumen</td><td>White granules or factory coatings</td></tr>
<tr><td>Spray foam with white topcoat</td><td>Adds insulation too; see <a href="/commercial-spray-foam-roof/">spray foam roofing</a></td></tr>
<tr><td>Cool-color painted metal</td><td>Light colors or special pigments raise reflectance</td></tr>
</tbody></table>
<h2 id="solar">A cool roof under solar panels</h2>
<p>A white roof helps the panels as well as the building. It keeps the air and the panels cooler, and it bounces light onto the back of two-sided (bifacial) panels. A review of 70 case studies, summarized by the Cool Roof Rating Council, put numbers on it:</p>
<table><thead><tr><th>Roof reflectance goes from</th><th>Standard panels</th><th>Bifacial panels</th></tr></thead><tbody>
<tr><td>Each step of 0.10</td><td>about 0.7% more energy a year</td><td>about 4.5% more</td></tr>
<tr><td>0.15 (dark) to 0.60 (white, weathered)</td><td>about 3% more</td><td>about 20% more</td></tr>
<tr><td>0.15 (dark) to 0.80 (white, new)</td><td>about 5% more</td><td>about 29% more</td></tr>
</tbody></table>
<p>{src("<a href='https://coolroofs.org/documents/Cool_Roofs_and_Rooftop_PV_AUG_2025.pdf' rel='nofollow noopener'>CRRC, Cool Roofs and Rooftop PV, August 2025</a>")} The 3% figure is our arithmetic from the first row. Treat these as averages, not a promise: tilt, row spacing, latitude and dirt all change the result, so have the installer model your roof at its <b>aged</b> reflectance.</p>
<h3>What "solar-ready" should mean in your roofing spec</h3>
<p>Even if panels are a few years off, these choices are far easier to make during a reroof than after it:</p>
<ul><li><b>Thicker white membrane.</b> Carlisle recommends 80- or 90-mil or fleece-backed sheets on new roofs that will carry solar, and white TPO or PVC under bifacial panels.</li>
<li><b>A rigid cover board</b> over the insulation, so racking and foot traffic don't crush it.</li>
<li><b>Denser insulation</b> under ballasted racks. GAF suggests Grade 3 polyiso in at least two staggered layers.</li>
<li><b>Spare structural capacity.</b> Ballasted systems can add up to 5 pounds per square foot.</li>
<li><b>Open space.</b> Group new vents and curbs, and keep about 4 feet clear at the edges for access.</li>
<li><b>Manufacturer approval in writing,</b> including how racking will be separated from the membrane.</li></ul>
<p>{src("<a href='https://www.carlislesyntec.com/en/Resources/Media/Blog-Landing-Page/TecTopics/2024/09/24/Recommendations-for-Roof-Mounted-Solar-Panel-Installations' rel='nofollow noopener'>Carlisle SynTec</a>", "<a href='https://www.gaf.com/en-us/blog/building-science/roof-design-considerations-when-incorporating-solar-49b20371-7654-49fd-9cf6-244ef3df979d' rel='nofollow noopener'>GAF</a>")}</p>
<h3>Where a roof project can require solar</h3>
<ul><li><b>New York City:</b> replacing an entire roof deck or roof assembly brings in the sustainable roof law. The usable part of the roof then has to carry solar, a green roof or both, with exceptions for equipment, fire access paths and some terraces. {src("<a href='https://www.nyc.gov/site/buildings/codes/ll92-solar-green-roofs.page' rel='nofollow noopener'>NYC Department of Buildings</a>")}</li>
<li><b>New Jersey:</b> new warehouses of 100,000 square feet or more must set aside at least 40% of the roof as a solar-ready zone if the permit application was completed on or after July 1, 2022. The law covers new construction, not a reroof. {src("<a href='https://pub.njleg.gov/bills/2020/PL21/290_.HTM' rel='nofollow noopener'>N.J. P.L. 2021, c. 290</a>")}</li></ul>
<p>For incentives and net metering limits, see <a href="/commercial-roof-replacement-cost/#solar">roof + solar on commercial buildings</a>.</p>
<p class="chips"><a class="chip" href="#quote" data-pre="comsolar">Price a solar-ready white roof &rarr;</a></p>
<h2>Keeping it cool</h2>
<p>Reflectance drops as roofs collect dirt, biological growth and foot-traffic grime. Cleaning per the manufacturer's directions can restore some of it. Keep walkway pads on service routes, and don't let contractors leave debris. Note that aged ratings already assume some soiling.</p>
<h2>Cool roof trade-offs to plan for</h2>
<ul><li><b>Glare:</b> bright roofs can reflect glare into neighboring windows on taller buildings. Ask about it if your roof is visible from upper floors next door.</li><li><b>Condensation:</b> in cold, humid climates, a cooler roof surface plus a poorly designed assembly can raise condensation risk inside the roof. A roofer or consultant should check the vapor retarder and insulation design.</li></ul>
<h2>Questions to ask before you choose</h2>
<ol><li>What are the CRRC aged solar reflectance, thermal emittance and SRI for this product?</li><li>Which energy code applies to this reroof, and does this product and insulation level comply?</li><li>Does our climate justify a reflective surface, or should we put the money into insulation?</li><li>Are there utility rebates for cool roofs here?</li><li>How should we clean and maintain it to keep the warranty and the reflectance?</li></ol>
<p>Want a reflective roof priced, or a coating vs replacement comparison? Request a <a href="#quote">free quote</a> and Bedrock Roof will connect you with independent local commercial roofers.</p>""",
 "Commercial cool roofs", "roofsky",
 [("Is ENERGY STAR still certifying roofing products?", "No. The ENERGY STAR roof products program ended on June 1, 2022, and no roofing products have been certified since then. The Cool Roof Rating Council directory is the usual place to look up ratings now."),
  ("What is a good SRI for a commercial cool roof?", "It depends on the code. California's 2025 Title 24 requires low-slope nonresidential roofs to have an aged SRI of at least 75, or aged solar reflectance of 0.63 and thermal emittance of 0.75. Florida asks for an SRI of 64, or 75 in its hottest zone, and Philadelphia asks for 75."),
  ("Is a white roof better for solar panels?", "Usually. A review of 70 case studies found about 5% more yearly energy from standard panels and about 29% more from two-sided panels when roof reflectance rises from 0.15 to 0.80. Actual gains depend on tilt, spacing, location and how clean the roof stays."),
  ("Do cool roofs save money in cold climates?", "Often not much. The Department of Energy notes cool roofs save the most in hot climates and can raise heating costs in colder climates, where insulation usually matters more."),
  ("What is the Cool Roof Rating Council?", "The CRRC is an independent organization that rates and lists roofing products' solar reflectance, thermal emittance and SRI in a public directory used by codes and programs."),
  ("Does a roof replacement trigger cool roof requirements?", "In many places, yes. In California, Title 24 cool-roof rules apply when more than 50% of the roof or 2,000 square feet, whichever is smaller, is replaced, recovered or recoated.")],
 "SRI, CRRC ratings, energy codes and climate-based savings.",
 ["/commercial-roof-coatings/", "/commercial-single-ply-roof-cost/", "/tpo-vs-epdm/", "/commercial-roofing/"]),

# ---------------------------------------------------------------- 7. recover vs tear-off
("/commercial-roof-recover/", "Commercial Roof Recover vs Tear-Off: Code Rules &amp; Cost | Bedrock Roof",
 "Commercial roof recover vs tear-off: when is a recover allowed?",
 "When a commercial roof can be recovered instead of torn off: code limits on roof layers, wet insulation, moisture surveys, core cuts and the cost difference.",
 "A recover can save money and disruption, but only if the code and the roof underneath allow it.",
 f"""<div class="callout quick"><b>Quick answer:</b> A roof recover installs a new roof over the existing one instead of tearing it off. Model building codes allow it only when the existing roof is not water-soaked or deteriorated, is not slate, clay, cement or asbestos-cement tile or wood shake, and has fewer than two existing roof coverings. Skipping tear-off typically saves about <b>$1 to $2 per square foot</b> in removal and disposal, plus some insulation cost, but only a moisture survey and core cuts can show whether a recover is safe. {src(BEO, FRSA, RO_SP)}</div>
<h2>Recover vs tear-off at a glance</h2>
<table><thead><tr><th></th><th>Recover</th><th>Tear-off (replacement)</th></tr></thead><tbody>
<tr><td>What happens</td><td>New roof (often with a cover board) over the prepared existing roof</td><td>Old roof removed to the deck; new insulation and membrane installed</td></tr>
<tr><td>Typical savings</td><td>Avoids about $1&ndash;$2 per sq ft in tear-off and disposal</td><td>Higher cost, but resets the whole assembly</td></tr>
<tr><td>Disruption</td><td>Less noise, debris and interior exposure</td><td>More noise, dust and risk of leaks during work</td></tr>
<tr><td>Hidden problems</td><td>Can be missed if surveys are skipped</td><td>Deck and insulation fully exposed and fixed</td></tr>
<tr><td>Code limits</td><td>Not allowed over wet/deteriorated roofs or 2+ layers</td><td>Always allowed</td></tr>
<tr><td>Warranty</td><td>Covers the new system, not the old roof below</td><td>Covers the full new assembly</td></tr>
</tbody></table>
<p>{src(RO_SP + " (tear-off cost)", HOFF + " (warranty scope)")}</p>
<h2>What the building code says</h2>
<p>The International Building Code's reroofing section (Section 1510.3 in the 2012 edition) and existing-building codes based on later model codes (for example Section 706.3 of Florida's existing-building code) say a new roof covering can't go over an existing one in three cases: {src(BEO, FRSA)}</p>
<ol><li>The existing roof or roof covering is <b>water-soaked</b> or has deteriorated to the point that it isn't an adequate base.</li><li>The existing covering is <b>wood shake, slate, clay, cement or asbestos-cement tile</b>.</li><li>The existing roof already has <b>two or more applications</b> of any type of roof covering.</li></ol>
<p>In practice, that means most commercial buildings get <b>one</b> recover over an original roof, and the next reroof is a full tear-off. Some state and local amendments are stricter. For example, some jurisdictions require replacing the whole roof if more than 25% of the area has moisture present. {src(BEO)} Codes generally do allow complete separate systems (such as standing seam metal over an existing roof) and a fresh coating over an existing spray foam roof without counting them the same way. {src(FRSA)} Your local building department has the final word, and most require a permit either way.</p>
<h2>Moisture surveys and core cuts</h2>
<p>You can't judge a recover from the surface. Wet insulation is often invisible from above and below until it's widespread. Before agreeing to a recover, ask for:</p>
<ul><li><b>Infrared (IR) scan:</b> done at night after a sunny day. Wet insulation holds heat and shows up warm on a thermal camera. Fast for large roofs; needs good conditions.</li><li><b>Nuclear moisture meter:</b> measures hydrogen (water) in a grid of readings; works in more conditions but needs a licensed operator.</li><li><b>Capacitance or impedance meter:</b> a handheld scanner that reads moisture near the surface, often on a grid.</li><li><b>Core cuts:</b> small samples cut through the roof to confirm what a scan shows, count existing layers, and identify the insulation and deck.</li></ul>
<p>IR, nuclear and capacitance methods are all used to check roofs for moisture before a recover. {src(BEO)} A good survey report includes a roof map with wet areas marked, square footage of wet insulation, and core photos. Patch the cored holes the same day.</p>
<h2>When a recover makes sense</h2>
<ul><li>Only one existing roof covering, confirmed by cores.</li><li>Insulation is mostly dry, and wet areas are small enough to cut out and replace.</li><li>The deck is sound, with no widespread rust or rot.</li><li>The existing roof can provide adequate attachment for the new system's wind design, or the new system is attached through to the deck.</li><li>Parapet, curb and door threshold heights leave room for the added thickness.</li></ul>
<h2>When to tear off instead</h2>
<ul><li>Two roof layers already exist.</li><li>Moisture surveys show widespread wet insulation.</li><li>Deck damage, sagging or ponding needs fixing at the structure. See <a href="/commercial-roof-drainage/">commercial roof drainage</a>.</li><li>The current energy code requires more insulation than a recover can add without raising curbs, flashing and edges. An R-30 requirement can mean more than five inches of rigid insulation. {src(HOFF)}</li><li>You want the longest possible manufacturer warranty on a full new assembly.</li></ul>
<h2>Cost difference</h2>
<p>On 2026 national averages for single-ply roofs, a membrane-only recover runs about $4.15 to $6.45 per square foot, while tear-off plus R-25 to R-30 insulation runs about $9.40 to $15.40. Part of that gap is the $1 to $2 per square foot for removal and disposal; most of the rest is new insulation, which a recover may not need if the existing insulation stays. {src(RO_SP)} See the full breakdown in <a href="/commercial-single-ply-roof-cost/">single-ply roof cost</a>. Over the life of the building, remember that a recover uses up your one allowed extra layer: the next reroof will carry the full tear-off cost of two roofs.</p>
<h2>Other alternatives</h2>
<p>If the roof is mostly dry and sound, a <a href="/commercial-roof-coatings/">restoration coating</a> may extend its life without adding a roof layer. Spray foam can also go over a dry, well-adhered existing roof; see <a href="/commercial-spray-foam-roof/">spray foam roofing</a>. For the full decision process, see <a href="/commercial-roof-repair-or-replace/">commercial roof repair or replace</a>.</p>
<h2>Questions to ask a bidder proposing a recover</h2>
<ol><li>How many roof layers are there now, and how did you confirm it?</li><li>What moisture survey did you do, and can I see the map and core photos?</li><li>How much wet insulation will you remove, and at what unit price?</li><li>How will the new roof be attached, and does it meet current wind design?</li><li>Does this reroof trigger energy-code insulation or cool-roof requirements?</li><li>What warranty applies, and what does it exclude about the old roof below?</li></ol>
<p>Not sure whether your building qualifies for a recover? Request a <a href="#quote">free quote</a> and Bedrock Roof will connect you with independent local commercial roofers who can survey the roof and price both options.</p>""",
 "Recover vs tear-off", "crew1",
 [("How many roof layers are allowed on a commercial building?", "Model codes don't allow a new roof covering over a roof that already has two or more applications of roof covering, so most buildings can have one recover before a full tear-off is required. Local amendments can be stricter."),
  ("When is a roof recover not allowed?", "When the existing roof is water-soaked or deteriorated, when it is slate, clay, cement, asbestos-cement tile or wood shake, or when there are already two or more roof coverings."),
  ("How do roofers check for wet insulation before a recover?", "They use infrared scans, nuclear moisture meters or capacitance meters to map moisture, then confirm with core cuts that also show the number of existing layers."),
  ("How much does a roof recover save compared with tear-off?", "Skipping tear-off typically saves about $1 to $2 per square foot in removal and disposal, and more if existing insulation can stay, based on 2026 national averages."),
  ("Does a roof recover void the warranty?", "A recover can carry a manufacturer warranty for the new system, but that warranty does not cover the performance of the old roof underneath.")],
 "Code layer limits, moisture surveys and cost difference.",
 ["/commercial-roof-replacement-cost/", "/roof-overlay-vs-tear-off/", "/commercial-roof-inspection/", "/commercial-single-ply-roof-cost/"]),
]
