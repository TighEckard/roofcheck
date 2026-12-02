"""Roofing "X vs Y" comparison pages (added 2026-12-02). Figures are cited inline to sources already used on the site."""

def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

def _src(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"

RO_SP = _a("https://roofobservations.com/single-ply-roof-cost-guide/", "Roof Observations, 2026 single-ply national averages")
RO_MB = _a("https://roofobservations.com/modified-bitumen-roof-cost/", "Roof Observations")
RO_SPF = _a("https://roofobservations.com/spray-polyurethane-foam-roof-cost-guide/", "Roof Observations")
HA_TPO = _a("https://www.homeadvisor.com/cost/roofing/tpo-roof", "HomeAdvisor")
HA_SPF = _a("https://www.homeadvisor.com/cost/roofing/foam-spray", "HomeAdvisor")
HG_MB = _a("https://homeguide.com/costs/modified-bitumen-roof-cost", "HomeGuide")
ANGI_PVC = _a("https://angi.com/articles/pvc-roofing-cost.htm", "Angi")
HA_METAL = _a("https://www.homeadvisor.com/cost/roofing/metal-roof-installation", "HomeAdvisor, 2025 metal roof cost guide")
ANGI_TILE = _a("https://www.angi.com/articles/how-much-does-tile-roof-cost.htm", "Angi, tile roof cost")
TOH_TILE = _a("https://www.thisoldhouse.com/roofing/tile-roof-cost", "This Old House, tile roof cost (2026)")
JLC_TILE = _a("https://www.jlconline.com/how-to/roofing/roofing-with-concrete-tile-1_o", "JLC, Roofing With Concrete Tile")
ANGI_CEDAR = _a("https://www.angi.com/articles/how-much-does-cedar-shake-roof-cost.htm", "Angi, cedar shake roof cost")
NW_ROOF = _a("https://www.nerdwallet.com/home-ownership/home-improvement/learn/roof-replacement-cost", "NerdWallet, citing Angi data")
CDI = _a("https://www.insurance.ca.gov/01-consumers/200-wrr/safer-from-wildfires.cfm", "California Department of Insurance, Safer from Wildfires")
FSM = _a("https://firesafemarin.org/home-hardening/roof/", "FIRESafe MARIN")
DOE = _a("https://www.energy.gov/energysaver/cool-roofs", "U.S. Department of Energy")
TDI = _a("https://tdi.texas.gov/blog/metal-roofs-and-home-insurance-4-key-facts-for-homeowners.html", "Texas Department of Insurance")
MCA60 = _a("https://www.roofingcontractor.com/articles/90677-mca-and-zac-association-research-concludes-metal-roofs-can-last-60-years-or-more", "Roofing Contractor (MCA study)")

G7B = [
# ---------------------------------------------------------------- TPO vs PVC
("/tpo-vs-pvc/", "TPO vs PVC Roofing: Cost, Lifespan, Which Is Better | Bedrock Roof", "TPO vs. PVC roofing: which membrane should you choose?",
 "TPO vs PVC roof membranes compared: cost per square foot, seams, grease and chemical resistance, flexibility, lifespan and where each one fits best.",
 "Both are white, heat-welded single-ply membranes. Here's where they differ, and when paying more for PVC is worth it.",
 f"""<div class="callout quick"><b>Quick answer:</b> TPO is usually the less expensive choice and works well on most offices, warehouses and retail roofs. PVC costs more but resists grease, oils and many chemicals and has a longer track record, so it's the usual pick for restaurants, food processing and industrial exhaust. Both have heat-welded seams and come in white, reflective versions. {_src(RO_SP, ANGI_PVC)}</div>
<h2>Side-by-side</h2>
<table><thead><tr><th></th><th>TPO</th><th>PVC</th></tr></thead><tbody>
<tr><td>What it is</td><td>Thermoplastic polyolefin sheet with a reinforcing scrim</td><td>Polyvinyl chloride sheet with plasticizers and a scrim</td></tr>
<tr><td>Relative cost</td><td>Usually the lowest-cost single-ply</td><td>Usually the highest-cost single-ply</td></tr>
<tr><td>Seams</td><td>Hot-air welded</td><td>Hot-air welded</td></tr>
<tr><td>Grease and chemicals</td><td>Limited; check the product's resistance chart</td><td>Strong resistance to grease, oils and many chemicals</td></tr>
<tr><td>Flexibility for details</td><td>Stiffer, especially in cold weather</td><td>More flexible, easier around complex details</td></tr>
<tr><td>Track record</td><td>On the market since the 1990s; formulations have improved</td><td>Used on roofs for decades longer</td></tr>
<tr><td>Typical thickness</td><td>45, 60 or 80 mil</td><td>About 40 to 80 mil</td></tr></tbody></table>
<p>{_src(RO_SP, ANGI_PVC)} On national 2026 averages, single-ply roofs run about $4.15 to $6.45 per square foot as a recover and about $9.40 to $15.40 with tear-off and code insulation, with TPO at the low end and PVC at the high end. {_src(RO_SP)} Consumer guides for small flat roofs put TPO at about $4.50 to $16 per square foot installed. {_src(HA_TPO)} See <a href="/commercial-single-ply-roof-cost/">single-ply roof costs</a>.</p>
<h2>When TPO is the better value</h2>
<ul><li>Office, retail, warehouse and school roofs with no grease or chemical exhaust.</li>
<li>Hot climates where a reflective surface helps cooling costs. {_src(DOE)}</li>
<li>Budget-driven projects where the savings over PVC are meaningful across a large roof.</li></ul>
<h2>When PVC is worth the extra cost</h2>
<ul><li>Restaurants and anywhere kitchen exhaust grease reaches the roof. See <a href="/restaurant-roofing/">restaurant roofing</a>.</li>
<li>Industrial roofs with oil, solvent or chemical exhaust. See <a href="/industrial-roofing/">industrial roofing</a>.</li>
<li>Roofs with many complex details where flexibility helps workmanship.</li></ul>
<p>A common middle path is TPO on the main roof with PVC around kitchen exhaust fans, if the manufacturer allows the two to be detailed together under its warranty.</p>
<h2>What matters more than the membrane</h2>
<p>Installation quality, seam probing, flashing at curbs and walls, drainage and the warranty terms usually decide how long a roof lasts. Compare bids on the same thickness, attachment and insulation, and ask for a manufacturer system warranty. See <a href="/commercial-roof-warranty/">commercial roof warranties</a> and <a href="/tpo-vs-epdm/">TPO vs. EPDM vs. PVC</a>.</p>
<h2>Get TPO and PVC quotes side by side</h2>
<p>Ask a commercial roofer to price both on the same scope. Bedrock Roof can connect you with an independent local roofer for a <a href="#quote">free inspection and quote</a>.</p>""",
 "TPO vs PVC", "metal",
 [("Is PVC better than TPO?", "PVC is better where grease, oils or chemicals reach the roof and has a longer track record. TPO usually costs less and performs well on most roofs without that exposure."),
  ("Which costs more, TPO or PVC?", "PVC usually costs more. On national averages, TPO is typically the lowest-cost single-ply membrane and PVC the highest."),
  ("Can TPO be used on a restaurant roof?", "Some TPO products are rated for limited grease exposure, but PVC is the usual choice around kitchen exhaust. Check the manufacturer's resistance chart and warranty."),
  ("Do TPO and PVC both have welded seams?", "Yes. Both are thermoplastic membranes whose seams are welded with hot air, which creates a strong, continuous bond.")],
 "Cost, grease resistance and where each membrane fits.",
 ["/tpo-vs-epdm/", "/commercial-single-ply-roof-cost/", "/restaurant-roofing/", "/flat-roof-types/"]),

# ---------------------------------------------------------------- MOD BIT vs TPO
("/modified-bitumen-vs-tpo/", "Modified Bitumen vs TPO: Flat Roof Comparison | Bedrock Roof", "Modified bitumen vs. TPO: which flat roof is better?",
 "Modified bitumen vs TPO flat roofs compared: cost, durability under foot traffic, installation methods, energy efficiency, repairs and lifespan.",
 "An asphalt-based multi-layer roof against a single-ply plastic membrane. How they compare on cost, toughness and energy use.",
 f"""<div class="callout quick"><b>Quick answer:</b> TPO is a single, reflective membrane that's quick to install and usually costs less on large roofs. Modified bitumen is a multi-layer asphalt roof that's tougher under foot traffic and easy to patch, and is common on smaller flat roofs, row homes and older buildings. Choose TPO for big, hot, cooling-heavy roofs; consider mod bit where the roof sees a lot of traffic or the building already has an asphalt-based roof. {_src(RO_SP, RO_MB)}</div>
<h2>Comparison table</h2>
<table><thead><tr><th></th><th>Modified bitumen</th><th>TPO</th></tr></thead><tbody>
<tr><td>Layers</td><td>Usually 2 or 3 plies (base plus cap sheet)</td><td>One membrane over insulation or cover board</td></tr>
<tr><td>Install methods</td><td>Torch-applied, hot-mopped, cold adhesive or self-adhered</td><td>Mechanically fastened, adhered or ballasted; welded seams</td></tr>
<tr><td>Surface</td><td>Granulated cap sheet (white granules available) or coated</td><td>White and reflective as standard</td></tr>
<tr><td>Foot traffic and punctures</td><td>Very good, thanks to multiple plies</td><td>Good, with walkway pads at equipment</td></tr>
<tr><td>Repairs</td><td>Easy to patch with compatible materials</td><td>Needs clean, prepared membrane for hot-air welding; older TPO can be harder to weld</td></tr>
<tr><td>Typical lifespan</td><td>About 10 to 25 years depending on plies and upkeep</td><td>About 15 to 30 years</td></tr></tbody></table>
<p>{_src(HG_MB, RO_MB, RO_SP)} A 3-ply mod bit system typically lasts about 25% longer than a 2-ply one, all else equal. {_src(RO_MB)} For small residential flat roofs, consumer guides quote mod bit at about $4 to $7.50 per square foot installed and TPO at about $4.50 to $16. {_src(HG_MB, HA_TPO)}</p>
<h2>Choose TPO when</h2>
<ul><li>The roof is large and labor efficiency matters.</li>
<li>Cooling costs are high; a reflective roof can stay much cooler in the sun. {_src(DOE)}</li>
<li>Torch work is a fire risk or not allowed on the building.</li></ul>
<h2>Choose modified bitumen when</h2>
<ul><li>The roof gets heavy foot traffic or doubles as an access route.</li>
<li>It's a small flat roof on a home, garage or row house where self-adhered or torch-down mod bit is standard locally.</li>
<li>You want a roof that any local roofer can patch easily.</li></ul>
<h2>Safety note on torch-down</h2>
<p>Torch-applied mod bit uses open flame. Many owners and insurers now prefer self-adhered or cold-applied mod bit, or a non-flame system, especially on wood-framed buildings. Ask how the crew handles fire watch. See <a href="/commercial-modified-bitumen-roof/">modified bitumen roofs</a>.</p>
<h2>Get quotes for both</h2>
<p>Bedrock Roof can connect you with an independent roofer to compare both systems on your roof. <a href="#quote">Request a free inspection</a>.</p>""",
 "Modified bitumen vs TPO", "metal",
 [("Is modified bitumen or TPO cheaper?", "On large commercial roofs TPO is often cheaper to install. On small residential flat roofs the prices can be similar, so get both quoted on your roof."),
  ("Which lasts longer, TPO or modified bitumen?", "Both commonly last 15 to 25 years or more. Multi-ply mod bit and thicker TPO last longer, and drainage and maintenance matter most."),
  ("Is modified bitumen good for foot traffic?", "Yes. Its multiple plies make it tough under foot traffic, which is why it's used where people walk on the roof."),
  ("Can TPO go over modified bitumen?", "Often, as a recover with a cover board, if the existing roof is dry and code allows. A moisture survey should come first.")],
 "Toughness, energy use, installation and cost compared.",
 ["/commercial-modified-bitumen-roof/", "/flat-roof-types/", "/flat-roof-replacement-cost/", "/tpo-vs-pvc/"]),

# ---------------------------------------------------------------- SILICONE vs ACRYLIC
("/silicone-vs-acrylic-roof-coating/", "Silicone vs Acrylic Roof Coating: Which Is Better? | Bedrock Roof", "Silicone vs. acrylic roof coatings",
 "Silicone vs acrylic roof coatings compared: ponding water, UV, dirt pickup, recoating, cost, which roofs each works on, and when not to coat at all.",
 "The two most common restoration coatings for flat and metal roofs, and how to choose between them.",
 f"""<div class="callout quick"><b>Quick answer:</b> <b>Silicone</b> handles ponding water and UV very well and is the usual choice for flat roofs that hold water. It usually costs more per gallon, collects dirt over time, and generally can only be recoated with more silicone. <b>Acrylic</b> is water-based, usually less expensive and very reflective, but it's generally not recommended where water ponds. Either one works only on a roof that is still mostly dry and sound.</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Silicone</th><th>Acrylic</th></tr></thead><tbody>
<tr><td>Ponding water</td><td>Resists it well</td><td>Not recommended where water ponds</td></tr>
<tr><td>UV and weathering</td><td>Excellent; doesn't chalk much</td><td>Good; chalks and erodes slowly over time</td></tr>
<tr><td>Reflectivity over time</td><td>High at first; dirt pickup can lower it</td><td>High and stays cleaner on many roofs</td></tr>
<tr><td>Application conditions</td><td>Can go on in cooler, more humid weather</td><td>Needs dry weather and temperatures above freezing to cure</td></tr>
<tr><td>Recoating</td><td>Generally only silicone sticks to silicone</td><td>Can be recoated with acrylic and some other coatings</td></tr>
<tr><td>Typical roofs</td><td>Flat single-ply, mod bit, SPF, metal</td><td>Metal roofs and well-drained low-slope roofs in dry climates</td></tr></tbody></table>
<p>Silicone is also the common topcoat on spray foam roofs; one 2026 guide lists commercial SPF with a silicone coating at about $7 to $13.25 per square foot. {_src(RO_SPF)} See <a href="/commercial-spray-foam-roof/">spray foam roofs</a>.</p>
<h2>When not to coat</h2>
<ul><li>Insulation under the membrane is wet over a large area (check with a moisture survey).</li>
<li>The deck is damaged, or the roof sags and holds deep ponds.</li>
<li>Seams and flashings are failing everywhere; coatings aren't glue.</li></ul>
<p>A coating also needs prep: cleaning, seam and fastener repairs, and primer where required. Skipping prep is the main reason coatings peel. See <a href="/commercial-roof-coatings/">commercial roof coatings</a> and <a href="/commercial-roof-repair-or-replace/">repair or replace</a>.</p>
<h2>Warranties</h2>
<p>Coating manufacturers offer warranties tied to the thickness applied (measured in dry mils). Ask for the specified thickness in writing, how it will be verified, and whether the warranty covers material only or material and labor.</p>
<h2>Get a coating assessment</h2>
<p>A roofer can tell you whether your roof is a coating candidate. <a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Silicone vs acrylic coating", "metal",
 [("Is silicone or acrylic roof coating better?", "Silicone is better on flat roofs that hold water and in very sunny climates. Acrylic usually costs less and works well on metal and well-drained roofs, but isn't recommended where water ponds."),
  ("Can you put acrylic over silicone?", "Generally no. Very little sticks to cured silicone except more silicone, which limits future recoat options."),
  ("How long does a roof coating last?", "Commonly about 10 to 20 years depending on thickness, product and climate, and it can often be renewed with another coat."),
  ("Can any roof be coated?", "No. Roofs with widespread wet insulation, damaged decks or failing seams need repair or replacement first.")],
 "Ponding water, UV, recoating and which roofs suit each.",
 ["/commercial-roof-coatings/", "/commercial-spray-foam-roof/", "/commercial-roof-recover/", "/commercial-roof-repair-or-replace/"]),

# ---------------------------------------------------------------- METAL vs TILE
("/metal-roof-vs-tile/", "Metal Roof vs Tile Roof: Cost, Lifespan, Climate | Bedrock Roof", "Metal roof vs. tile roof",
 "Metal vs tile roofs compared for homes: cost per square foot, weight, lifespan, hurricanes and hail, heat, fire ratings, noise and resale.",
 "Two long-lasting premium roofs, popular in the South and West. How they compare on price, weight, storms and heat.",
 f"""<div class="callout quick"><b>Quick answer:</b> Both last far longer than asphalt shingles. <b>Metal</b> is much lighter, sheds snow, handles high wind well and usually costs about $4 to $30 per square foot. <b>Tile</b> (clay or concrete) costs about $7 to $25 per square foot, is very heavy, handles heat beautifully, and suits Spanish and Mediterranean styles, but tiles can crack under foot traffic or hail. {_src(HA_METAL, ANGI_TILE)}</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Metal</th><th>Tile</th></tr></thead><tbody>
<tr><td>Installed cost per sq ft</td><td>About $4&ndash;$30 (style and metal drive the range)</td><td>About $7&ndash;$25 (concrete lower, clay higher)</td></tr>
<tr><td>Weight</td><td>Light</td><td>Concrete about 9&frac12;&ndash;12 lb per sq ft; may need reinforcement</td></tr>
<tr><td>Lifespan</td><td>About 40&ndash;70 years</td><td>Concrete up to about 50 years; clay about 100 when properly installed</td></tr>
<tr><td>Weak point</td><td>Fasteners on exposed-fastener panels; dents from hail</td><td>Underlayment wears out before the tile; tiles crack when walked on</td></tr>
<tr><td>Fire</td><td>Class A systems available</td><td>Class A</td></tr>
<tr><td>Cold climates</td><td>Excellent; sheds snow</td><td>Freeze-thaw can crack tile unless rated for it</td></tr></tbody></table>
<p>{_src(HA_METAL, ANGI_TILE, TOH_TILE, JLC_TILE)}</p>
<h2>Storms</h2>
<ul><li><b>Hurricanes:</b> both can be built to high wind ratings in Florida and the Gulf; attachment method matters more than material. See <a href="/hurricane-roof-preparation/">hurricane roof preparation</a>.</li>
<li><b>Hail:</b> tile can crack; metal can dent. Some insurers discount metal but exclude cosmetic hail dents. {_src(TDI)} See <a href="/hail-damage-roof/">hail damage</a>.</li>
<li><b>Wildfire:</b> both are Class A materials that count toward California's Safer from Wildfires discounts. {_src(CDI)}</li></ul>
<h2>Heat and energy</h2>
<p>Tile's mass and the air gap beneath it slow heat into the attic. Light-colored, factory-coated "cool" metal reflects sunlight well; bare metal reflects but sheds heat poorly. {_src(DOE)}</p>
<h2>Switching from tile to metal (or the reverse)</h2>
<p>Going from tile to metal removes a lot of weight. Going from shingles or metal to tile may need a structural review and reinforcement, typically $1,000 to $10,000. {_src(ANGI_TILE)} Also check HOA rules; some communities require tile. See <a href="/tile-roof-cost/">tile roof cost</a> and <a href="/metal-roof-cost/">metal roof cost</a>.</p>
<h2>Get quotes on both</h2>
<p>Not every roofer installs both. Bedrock Roof can connect you with an independent local roofer for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Metal vs tile roof", "home5",
 [("Is a metal roof cheaper than tile?", "It depends on the style. Basic metal panels cost less than tile, while standing seam and copper can cost more. National ranges are about $4 to $30 per square foot for metal and $7 to $25 for tile."),
  ("Which lasts longer, metal or tile?", "Clay tile can last about 100 years when properly installed; metal roofs commonly last 40 to 70. The underlayment under tile usually needs replacing well before the tile wears out."),
  ("Is metal or tile better in Florida?", "Both are used widely and can meet high wind requirements. Tile suits Mediterranean styles; metal is lighter and sheds water fast. Attachment method and installer quality matter most."),
  ("Can I replace a tile roof with metal?", "Yes, and it removes a lot of weight. Check HOA rules and local permits first.")],
 "Price, weight, storms, heat and lifespan compared.",
 ["/metal-roof-cost/", "/tile-roof-cost/", "/metal-roof-vs-shingles/", "/clay-vs-concrete-tile/"]),

# ---------------------------------------------------------------- CLAY vs CONCRETE
("/clay-vs-concrete-tile/", "Clay vs Concrete Roof Tile: Cost, Weight, Life | Bedrock Roof", "Clay vs. concrete roof tile",
 "Clay vs concrete roof tiles compared: cost, weight, lifespan, color fade, water absorption, freeze-thaw, and when each makes sense for your home.",
 "They look alike from the street, but they age differently. How to choose between clay and concrete tile.",
 f"""<div class="callout quick"><b>Quick answer:</b> <b>Concrete tile</b> is the budget tile: about $9 to $18 per square foot installed per Angi, heavier, and expected to last up to about 50 years, with color that can fade. <b>Clay tile</b> usually costs more, about $8 to $25 per square foot, keeps its color because it's fired into the clay, and can last about 100 years when properly installed. {_src(ANGI_TILE, TOH_TILE)}</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Concrete tile</th><th>Clay tile</th></tr></thead><tbody>
<tr><td>Material only, per sq ft</td><td>$2&ndash;$4</td><td>$3&ndash;$7</td></tr>
<tr><td>Installed, per sq ft</td><td>About $9&ndash;$18</td><td>About $8&ndash;$25</td></tr>
<tr><td>Weight</td><td>About 9&frac12;&ndash;12 lb per sq ft (lightweight versions 5&frac12;&ndash;7)</td><td>Varies by profile; check the product spec</td></tr>
<tr><td>Expected life</td><td>Up to about 50 years</td><td>About 100 years when properly installed</td></tr>
<tr><td>Color</td><td>Surface color can fade; can be recoated</td><td>Color fired through the tile; holds up well</td></tr>
<tr><td>Water absorption</td><td>Absorbs more water; can grow moss and stain</td><td>Generally absorbs less; varies by product</td></tr></tbody></table>
<p>{_src(ANGI_TILE, TOH_TILE, JLC_TILE)}</p>
<h2>Climate</h2>
<ul><li><b>Hot, dry climates:</b> both do well; clay is especially suited to heat. {_src(TOH_TILE)}</li>
<li><b>Freeze-thaw regions:</b> tile can crack with repeated freezing; choose products rated for it. {_src(TOH_TILE)}</li>
<li><b>Hurricane areas:</b> both are used in Florida; attachment and underlayment approvals matter most. See <a href="/tile-roof-cost/">tile roof cost</a>.</li></ul>
<h2>Underlayment is the real lifespan limit</h2>
<p>With either tile, the underlayment underneath usually wears out first. Many tile roofs get a lift-and-relay (new underlayment, same tiles) long before the tiles fail. See <a href="/roof-underlayment/">roof underlayment</a> and <a href="/tile-roof/">tile roofs</a>.</p>
<h2>Matching and repairs</h2>
<p>Older clay and concrete profiles can be discontinued. Keep spare tiles from your installation, and ask roofers how they source matches for repairs.</p>
<h2>Get a tile roof quote</h2>
<p>Bedrock Roof connects homeowners with independent tile roofers for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Clay vs concrete tile", "home5",
 [("Is clay or concrete tile better?", "Clay usually lasts longer and keeps its color; concrete costs less. Both work well in hot climates, and the underlayment is usually what needs replacing first."),
  ("Is concrete tile heavier than clay?", "Standard concrete tile weighs about 9.5 to 12 pounds per square foot, often more than clay, though lightweight concrete tiles weigh about 5.5 to 7."),
  ("Does concrete tile fade?", "Its surface color can fade over the years. Clay's color is fired through the tile, so it holds up better."),
  ("How long do concrete tile roofs last?", "Concrete tile is expected to last up to about 50 years, though the underlayment often needs replacing sooner.")],
 "Cost, weight, color and lifespan of the two tile types.",
 ["/tile-roof-cost/", "/tile-roof/", "/roof-underlayment/", "/metal-roof-vs-tile/"]),

# ---------------------------------------------------------------- CEDAR vs ASPHALT
("/cedar-shake-vs-asphalt-shingles/", "Cedar Shake vs Asphalt Shingles: Cost and Upkeep | Bedrock Roof", "Cedar shake vs. asphalt shingles",
 "Cedar shake vs asphalt shingle roofs: cost, lifespan, maintenance, fire ratings, insurance, curb appeal and synthetic shake alternatives.",
 "The natural look of wood against the low cost of asphalt. How the two compare once you count upkeep and insurance.",
 f"""<div class="callout quick"><b>Quick answer:</b> Asphalt shingles cost about $4 to $11 per square foot replaced and need little upkeep. Cedar shakes cost about $6 to $15 per square foot, can last up to about 60 years with proper installation and maintenance, and have a look asphalt can't match, but they need regular care and untreated shakes aren't Class A fire-rated. {_src(NW_ROOF, ANGI_CEDAR)}</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Asphalt shingles</th><th>Cedar shakes</th></tr></thead><tbody>
<tr><td>Installed cost per sq ft</td><td>About $4&ndash;$11</td><td>About $6&ndash;$15</td></tr>
<tr><td>Expected life</td><td>Commonly 15&ndash;30 years</td><td>Up to about 60 years with good care</td></tr>
<tr><td>Maintenance</td><td>Low: keep gutters clear, replace damaged shingles</td><td>Higher: clear debris, treat moss, periodic preservative</td></tr>
<tr><td>Fire</td><td>Most are Class A</td><td>Untreated shakes aren't Class A; pressure-treated systems can be rated</td></tr>
<tr><td>Looks</td><td>Wide range; architectural shingles add texture</td><td>Natural wood texture that weathers to gray</td></tr></tbody></table>
<p>{_src(NW_ROOF, ANGI_CEDAR, FSM)}</p>
<h2>Insurance and wildfire</h2>
<p>In wildfire-prone areas, wood roofs can raise premiums or limit coverage, and fire-safety groups recommend Class A roofs. {_src(FSM)} California's Safer from Wildfires program rewards Class A roofs. {_src(CDI)} Ask your agent before choosing wood.</p>
<h2>The middle ground</h2>
<ul><li><b>Architectural asphalt shingles</b> with a shake-style profile. See <a href="/architectural-vs-3-tab-shingles/">architectural vs. 3-tab</a>.</li>
<li><b>Synthetic shakes</b>, made of composite materials, give a wood look with low upkeep and often Class A and Class 4 ratings. See <a href="/synthetic-roofing/">synthetic roofing</a>.</li></ul>
<h2>Who should choose cedar</h2>
<p>Owners of historic or high-end homes where the look matters, in climates with good drying conditions, who are willing to maintain it and aren't in a high wildfire risk area. See <a href="/cedar-shake-roof/">cedar shake roofs</a>.</p>
<h2>Get quotes on both</h2>
<p>Bedrock Roof can connect you with an independent roofer for a <a href="#quote">free inspection and quote</a> on either.</p>""",
 "Cedar vs asphalt", "shingles",
 [("Is cedar shake more expensive than asphalt?", "Yes. Cedar shakes run about $6 to $15 per square foot installed versus about $4 to $11 for asphalt shingle replacement, and cedar needs more maintenance."),
  ("Do cedar shakes last longer than shingles?", "They can. With proper installation and maintenance, cedar shakes can last up to about 60 years, while asphalt shingles commonly last 15 to 30."),
  ("Are cedar roofs a fire risk?", "Untreated wood shakes aren't Class A fire-rated. Pressure-treated fire-retardant shakes are available, and many wildfire areas encourage Class A roofs."),
  ("What looks like cedar but costs less to maintain?", "Synthetic shakes and shake-style architectural asphalt shingles give a wood look with lower maintenance.")],
 "Cost, upkeep, fire ratings and synthetic alternatives.",
 ["/cedar-shake-roof/", "/synthetic-roofing/", "/architectural-vs-3-tab-shingles/", "/roofing-materials/"]),

# ---------------------------------------------------------------- SYNTHETIC vs FELT
("/synthetic-vs-felt-underlayment/", "Synthetic vs Felt Roof Underlayment Compared | Bedrock Roof", "Synthetic vs. felt roof underlayment",
 "Synthetic vs felt (tar paper) roof underlayment: strength, weight, walkability, UV exposure, cost, warranties and what to ask your roofer.",
 "The layer under your shingles matters more than most homeowners think. Here's how the two main types compare.",
 """<div class="callout quick"><b>Quick answer:</b> Most roofers now use <b>synthetic underlayment</b> under shingles and metal. It's lighter, stronger, less slippery, resists tearing and wrinkling, and can be left exposed longer before shingles go on. <b>Felt</b> (asphalt-saturated "tar paper") costs less per roll and is still used, especially under some tile and slate systems. Either way, add self-adhered ice and water membrane at eaves, valleys and penetrations where code or climate calls for it.</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Synthetic</th><th>Felt (#15 or #30)</th></tr></thead><tbody>
<tr><td>Material</td><td>Woven or spun polypropylene/polyethylene</td><td>Paper or fiberglass mat soaked in asphalt</td></tr>
<tr><td>Weight per roll coverage</td><td>Much lighter; bigger rolls</td><td>Heavier; smaller rolls</td></tr>
<tr><td>Tear resistance</td><td>High</td><td>Can tear in wind or under foot</td></tr>
<tr><td>Wrinkling</td><td>Lies flat</td><td>Can wrinkle when wet, telegraphing through shingles</td></tr>
<tr><td>UV exposure before roofing</td><td>Often rated for weeks to months (check product)</td><td>Should be covered quickly</td></tr>
<tr><td>Cost</td><td>Higher per roll, often similar per job after labor</td><td>Lower material cost</td></tr></tbody></table>
<h2>Ice and water shield is a separate product</h2>
<p>Self-adhered membrane seals around nails and is used at eaves in cold climates (to resist ice dams), in valleys, around chimneys and skylights, and sometimes over the whole roof in hurricane areas. See <a href="/ice-dams/">ice dams</a> and <a href="/roof-underlayment/">roof underlayment</a>.</p>
<h2>Warranty considerations</h2>
<p>Shingle manufacturers' enhanced warranties often require their own brand of underlayment, starter, ridge and ventilation products as a "system." Ask the roofer which warranty you'll get and which products it requires.</p>
<h2>Under tile and metal</h2>
<ul><li><b>Tile:</b> underlayment does most of the waterproofing and wears out before the tile. Local codes, especially in Florida, specify approved underlayments. See <a href="/tile-roof-cost/">tile roof cost</a>.</li>
<li><b>Metal:</b> high-temperature synthetic underlayment is common because metal roofs get hot.</li></ul>
<h2>What to ask your roofer</h2>
<ol><li>Which underlayment brand and type, and is it part of the shingle warranty system?</li>
<li>Where will ice and water membrane go?</li>
<li>How long can it stay exposed if weather delays the job?</li></ol>
<p>Get a written answer in your estimate. See <a href="/roofing-estimate/">how to read a roofing estimate</a>, or <a href="#quote">request a free quote</a>.</p>""",
 "Synthetic vs felt underlayment", "tearoff",
 [("Is synthetic underlayment better than felt?", "For most shingle and metal roofs, yes. It's lighter, stronger, less slippery and doesn't wrinkle when wet. Felt is cheaper and still used under some tile and slate systems."),
  ("Is synthetic underlayment waterproof?", "It's water-resistant, not a sealed membrane. Self-adhered ice and water shield is used where full waterproofing is needed, like eaves and valleys."),
  ("How long can underlayment be exposed?", "It depends on the product. Many synthetics are rated for weeks to months of UV exposure, while felt should be covered quickly."),
  ("Does underlayment type affect my shingle warranty?", "It can. Enhanced manufacturer warranties often require the manufacturer's own underlayment and accessories.")],
 "Strength, cost, warranties and ice and water shield.",
 ["/roof-underlayment/", "/ice-dams/", "/roofing-estimate/", "/roof-replacement-process/"]),

# ---------------------------------------------------------------- RIDGE vs BOX VENT
("/ridge-vent-vs-box-vent/", "Ridge Vent vs Box Vent: Which Attic Vent Is Better? | Bedrock Roof", "Ridge vent vs. box vents",
 "Ridge vents vs box (static) vents compared: airflow, looks, leaks, cost, mixing vent types, soffit intake and when each works best.",
 "Two common ways to let hot, moist air out of the attic. How they compare, and the one mistake that cancels both out.",
 """<div class="callout quick"><b>Quick answer:</b> A <b>ridge vent</b> runs along the peak and exhausts air evenly across the whole attic; it's nearly invisible and is the most common choice on new roofs with a long ridge. <b>Box vents</b> (static or "turtle" vents) are individual openings near the ridge; they work well on hip roofs with little ridge. Either one needs matching <b>intake</b> at the soffits, and you shouldn't mix exhaust types on the same attic.</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Ridge vent</th><th>Box vents</th></tr></thead><tbody>
<tr><td>Where</td><td>Continuous along the ridge</td><td>Individual vents near the ridge</td></tr>
<tr><td>Airflow pattern</td><td>Even along the length of the attic</td><td>Concentrated around each vent</td></tr>
<tr><td>Looks</td><td>Low profile, covered with ridge cap shingles</td><td>Visible boxes on the roof</td></tr>
<tr><td>Best for</td><td>Gable roofs and roofs with long ridges</td><td>Hip roofs, short ridges, complex roofs</td></tr>
<tr><td>Leak risk</td><td>Low if baffled and installed correctly</td><td>Low; more penetrations to flash</td></tr></tbody></table>
<h2>Intake matters as much as exhaust</h2>
<p>Air must come in low (soffit or eave vents) and leave high. Many attics have painted-over or insulation-blocked soffit vents, so the exhaust vents pull air from the house instead, or barely work. Baffles keep insulation away from the soffit openings. See <a href="/roof-ventilation/">roof ventilation</a> and <a href="/soffit-and-fascia-repair/">soffit and fascia repair</a>.</p>
<h2>Don't mix exhaust types</h2>
<p>Combining a ridge vent with box vents, gable vents or powered fans on the same attic can short-circuit airflow: one exhaust vent pulls air in through another instead of from the soffits. When replacing a roof, roofers usually close old box vents if they add a ridge vent.</p>
<h2>Why ventilation matters</h2>
<ul><li>Hot attics bake shingles from below and raise cooling costs.</li>
<li>Moist attics in winter cause condensation, frost and mold. See <a href="/attic-condensation-vs-roof-leak/">attic condensation</a>.</li>
<li>Poor ventilation contributes to ice dams. See <a href="/ice-dams/">ice dams</a>.</li>
<li>Shingle manufacturers may require proper ventilation for warranty coverage.</li></ul>
<h2>Get your attic ventilation checked</h2>
<p>A roofer can check intake and exhaust during a <a href="#quote">free roof inspection</a>, especially before a replacement.</p>""",
 "Ridge vent vs box vent", "shingles",
 [("Is a ridge vent better than box vents?", "On roofs with a long ridge, ridge vents usually give more even airflow and look cleaner. On hip roofs with little ridge, box vents can work better."),
  ("Can you have a ridge vent and box vents together?", "It's generally not recommended. Mixing exhaust types can short-circuit airflow so the attic isn't ventilated from the soffits."),
  ("Do I need soffit vents with a ridge vent?", "Yes. Exhaust vents need intake low on the roof, usually soffit vents, to pull fresh air through the attic."),
  ("How do I know if my attic is poorly ventilated?", "Signs include a very hot attic in summer, frost or condensation on the roof deck in winter, ice dams, and musty smells.")],
 "Airflow, looks, intake and why not to mix vent types.",
 ["/roof-ventilation/", "/attic-condensation-vs-roof-leak/", "/ice-dams/", "/soffit-and-fascia-repair/"]),

# ---------------------------------------------------------------- HIP vs GABLE
("/hip-vs-gable-roof/", "Hip vs Gable Roof: Wind, Cost and Insurance | Bedrock Roof", "Hip roof vs. gable roof",
 "Hip vs gable roofs compared: wind and hurricane performance, cost to build and reroof, attic space, ventilation, and insurance discounts.",
 "The shape of your roof affects storm performance, insurance and the cost of a new roof. Here's how the two most common shapes compare.",
 """<div class="callout quick"><b>Quick answer:</b> A <b>gable roof</b> has two sloped sides meeting at a ridge with triangular walls at the ends. It's simpler and cheaper to build and reroof and gives more attic space. A <b>hip roof</b> slopes down on all four sides. It generally performs better in high wind and hurricanes, and in Florida a hip roof can earn a wind mitigation credit on insurance, but it costs more because of extra hips, framing and cutting.</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Gable</th><th>Hip</th></tr></thead><tbody>
<tr><td>Shape</td><td>Two slopes, triangular gable end walls</td><td>Slopes on all sides, no gable walls</td></tr>
<tr><td>Wind performance</td><td>Gable ends can catch wind and fail if not braced</td><td>Generally better in high winds</td></tr>
<tr><td>Cost to reroof</td><td>Lower: fewer cuts, longer runs</td><td>Higher: hips need cutting and more cap shingles</td></tr>
<tr><td>Attic space and ventilation</td><td>More space; long ridge for ridge vents</td><td>Less space; shorter ridge for exhaust</td></tr>
<tr><td>Rain and snow</td><td>Sheds well, especially when steep</td><td>Sheds well; eaves on all sides protect walls</td></tr></tbody></table>
<h2>Insurance and wind mitigation</h2>
<p>In Florida, roof geometry is one of the features on the uniform wind mitigation form. A roof that qualifies as a hip roof can earn a premium discount. See <a href="/wind-mitigation-inspection/">wind mitigation inspection</a>.</p>
<h2>Making a gable roof stronger</h2>
<ul><li>Brace gable end walls to the ceiling and roof framing.</li>
<li>Use hurricane straps or clips to tie rafters or trusses to walls.</li>
<li>Seal the roof deck seams under the underlayment in hurricane areas.</li>
<li>Use enhanced nailing and high-wind shingles at edges and rakes.</li></ul>
<p>Much of this can be done during a roof replacement. See <a href="/hurricane-roof-preparation/">hurricane roof preparation</a>.</p>
<h2>Cost of a new roof on each</h2>
<p>Roofers price by roof area plus complexity. A hip roof of the same footprint often has a bit more area and much more cutting, so expect a higher quote. Our <a href="/roof-cost-calculator/">roof cost calculator</a> gives a ballpark, and a roofer can measure exactly.</p>
<h2>Get a free roof quote</h2>
<p>Bedrock Roof connects homeowners with independent local roofers. <a href="#quote">Request a free inspection and quote</a>.</p>""",
 "Hip vs gable roof", "home4",
 [("Is a hip roof better than a gable roof?", "In high winds, generally yes. Gable roofs cost less, give more attic space and suit ridge vents. The best choice depends on climate, budget and style."),
  ("Does a hip roof lower insurance in Florida?", "It can. Roof shape is part of Florida's wind mitigation inspection, and a qualifying hip roof can earn a premium discount."),
  ("Why do hip roofs cost more to reroof?", "Hip roofs have more hips and cuts and often slightly more area, which adds labor and materials."),
  ("Can a gable roof be made hurricane resistant?", "Yes. Bracing gable ends, adding hurricane straps, sealing deck seams and using high-wind nailing all improve wind resistance.")],
 "Wind performance, cost, attic space and insurance credits.",
 ["/wind-mitigation-inspection/", "/hurricane-roof-preparation/", "/roof-ventilation/", "/roof-cost-calculator/"]),

# ---------------------------------------------------------------- SPF vs TPO
("/spray-foam-vs-tpo/", "Spray Foam vs TPO Roofing for Flat Roofs | Bedrock Roof", "Spray foam vs. TPO roofing",
 "Spray polyurethane foam (SPF) vs TPO flat roofs: cost, insulation value, seams, tear-off, maintenance and recoating, hail and foot traffic.",
 "A seamless sprayed-in roof against a sheet membrane. How they compare for commercial and flat residential roofs.",
 f"""<div class="callout quick"><b>Quick answer:</b> <b>SPF</b> is sprayed on as liquid foam that expands into a seamless, insulating roof, then coated. It can often go over an existing roof, adds roughly R-5 to R-7.5 per inch, and needs recoating every 10 to 20 years. <b>TPO</b> is a white sheet membrane over separate insulation, with welded seams, usually lower in upfront cost and needing less specialized maintenance. {_src(RO_SPF, RO_SP)}</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Spray foam (SPF)</th><th>TPO</th></tr></thead><tbody>
<tr><td>Typical commercial cost</td><td>About $7&ndash;$13.25 per sq ft for 2&ndash;5 in. of foam with silicone coating</td><td>About $4.15&ndash;$6.45 per sq ft as a recover; $9.40&ndash;$15.40 with tear-off and insulation</td></tr>
<tr><td>Seams</td><td>None</td><td>Heat-welded</td></tr>
<tr><td>Insulation</td><td>Built in, about R-5 to R-7.5 per inch</td><td>Separate board insulation underneath</td></tr>
<tr><td>Tear-off</td><td>Often not needed over a sound, dry roof</td><td>Recover possible where code allows</td></tr>
<tr><td>Maintenance</td><td>Recoat periodically; repair punctures promptly</td><td>Inspect seams and flashings; fewer specialized tasks</td></tr>
<tr><td>Installer pool</td><td>Specialized; overspray and weather limits</td><td>Widely installed</td></tr></tbody></table>
<p>{_src(RO_SPF, RO_SP, HA_SPF)}</p>
<h2>Where SPF shines</h2>
<ul><li>Irregular roofs with many penetrations, where seamless foam avoids dozens of flashing details.</li>
<li>Roofs that need more insulation and better slope to drains (foam can be sprayed thicker in low spots).</li>
<li>Avoiding tear-off over a dry existing roof.</li></ul>
<h2>Where TPO is simpler</h2>
<ul><li>Large, simple roofs where membrane installs fast.</li>
<li>Owners who don't want to commit to a recoating schedule.</li>
<li>Sites where overspray onto cars and neighbors would be a problem.</li></ul>
<h2>Durability</h2>
<p>With proper application and recoating on schedule, sources put SPF roofs at about 20 to 50 years. {_src(HA_SPF, RO_SPF)} Birds, hail and foot traffic can damage the coating, and exposed foam degrades in UV, so inspections matter. See <a href="/commercial-spray-foam-roof/">spray foam roofs</a> and <a href="/tpo-vs-epdm/">TPO vs. EPDM vs. PVC</a>.</p>
<h2>Compare both on your roof</h2>
<p><a href="#quote">Request a free inspection</a> and ask for SPF and single-ply options priced on the same insulation target.</p>""",
 "Spray foam vs TPO", "metal",
 [("Is spray foam roofing better than TPO?", "It depends. SPF is seamless, insulating and can often go over an old roof, but needs recoating. TPO usually costs less upfront and is simpler to maintain."),
  ("How much does a spray foam roof cost?", "One 2026 guide lists commercial SPF with a silicone coating at about $7 to $13.25 per square foot for 2 to 5 inches of foam."),
  ("How often does a spray foam roof need recoating?", "Commonly every 10 to 20 years depending on the coating and climate."),
  ("Can spray foam go over an existing roof?", "Often, if the existing roof is dry and sound. A moisture survey should confirm that first.")],
 "Cost, insulation, seams, tear-off and maintenance compared.",
 ["/commercial-spray-foam-roof/", "/commercial-single-ply-roof-cost/", "/silicone-vs-acrylic-roof-coating/", "/tpo-vs-pvc/"]),

# ---------------------------------------------------------------- ALUMINUM vs STEEL
("/aluminum-vs-steel-roof/", "Aluminum vs Steel Metal Roofing: Cost and Rust | Bedrock Roof", "Aluminum vs. steel metal roofing",
 "Aluminum vs steel roofing compared: cost, rust and coastal salt, weight, denting in hail, coatings, expansion and which to choose for your home.",
 "The two most common roofing metals. Why coastal homes often choose aluminum, and why steel dominates everywhere else.",
 f"""<div class="callout quick"><b>Quick answer:</b> <b>Steel</b> (galvanized or Galvalume, usually painted) is the most common residential metal: strong, dent-resistant and usually about $6 to $16 per square foot installed. <b>Aluminum</b> costs about $4 to $11 per square foot, is lighter and doesn't rust, which makes it the usual pick within a few miles of salt water, but it dents more easily. {_src(HA_METAL)}</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Steel</th><th>Aluminum</th></tr></thead><tbody>
<tr><td>Installed cost per sq ft (HomeAdvisor)</td><td>$6&ndash;$16</td><td>$4&ndash;$11</td></tr>
<tr><td>Corrosion</td><td>Protected by zinc or aluminum-zinc coating and paint; cut edges and scratches can rust</td><td>Doesn't rust; good near salt water</td></tr>
<tr><td>Strength and dents</td><td>Stronger; resists hail dents better at the same thickness</td><td>Softer; dents more easily</td></tr>
<tr><td>Weight</td><td>Light compared with shingles and tile</td><td>Lighter still</td></tr>
<tr><td>Typical life</td><td>40&ndash;70 years for metal roofs in general</td><td>Nearly 50 years without major repairs</td></tr></tbody></table>
<p>{_src(HA_METAL)} Research for the Metal Construction Association concluded unpainted Galvalume steel roofs built with best practices can last more than 60 years. {_src(MCA60)}</p>
<h2>Coastal homes</h2>
<p>Salt spray attacks steel at cut edges, scratches and fasteners. Many manufacturers limit steel warranties close to the ocean. If you're near salt water, ask about aluminum panels, stainless or compatible fasteners, and the warranty's distance-from-coast rules.</p>
<h2>Hail country</h2>
<p>Steel resists denting better. Some insurers discount metal roofs but exclude cosmetic hail dents. {_src(TDI)} See <a href="/hail-damage-roof/">hail damage</a>.</p>
<h2>Mixing metals</h2>
<p>Don't let copper or bare steel touch aluminum, or runoff from copper drip onto steel or aluminum; dissimilar metals corrode each other. Use compatible flashing and fasteners.</p>
<h2>Get a metal roof quote</h2>
<p>See <a href="/metal-roof-cost/">metal roof cost</a> and <a href="/standing-seam-metal-roof/">standing seam vs. exposed fastener</a>, then <a href="#quote">request a free quote</a>.</p>""",
 "Aluminum vs steel roof", "metal",
 [("Is aluminum or steel roofing better?", "Steel is stronger and more common; aluminum doesn't rust and is the usual choice near salt water. Pick based on location and hail risk."),
  ("Is aluminum roofing more expensive than steel?", "Not necessarily. HomeAdvisor lists aluminum at about $4 to $11 per square foot installed and steel at about $6 to $16, though prices vary by panel style and finish."),
  ("Does steel roofing rust?", "Coated steel resists rust, but cut edges, scratches and fasteners can rust, especially near salt water."),
  ("Does aluminum roofing dent in hail?", "It dents more easily than steel at the same thickness.")],
 "Cost, rust near the coast, dents and lifespan.",
 ["/metal-roof-cost/", "/standing-seam-metal-roof/", "/metal-roof-vs-shingles/", "/barn-roofing/"]),
]
