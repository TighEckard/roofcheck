"""More comparisons, roof problems and roofing services (added 2026-12-02, round 2)."""

def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

def _src(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"

HA_METAL = _a("https://www.homeadvisor.com/cost/roofing/metal-roof-installation", "HomeAdvisor, 2025 metal roof cost guide")
NW_METAL = _a("https://www.nerdwallet.com/article/mortgages/metal-roof-cost", "NerdWallet, 2026 metal roof cost")
ANGI_TILE = _a("https://www.angi.com/articles/how-much-does-tile-roof-cost.htm", "Angi, tile roof cost")
NW_ROOF = _a("https://www.nerdwallet.com/home-ownership/home-improvement/learn/roof-replacement-cost", "NerdWallet, citing Angi data")
JLC_TILE = _a("https://www.jlconline.com/how-to/roofing/roofing-with-concrete-tile-1_o", "JLC, Roofing With Concrete Tile")
ES_SOL = _a("https://www.energysage.com/solar/solar-panel-roof-replacement/", "EnergySage, roof replacement with solar (2026)")
HA_SOL = _a("https://www.homeadvisor.com/cost/energy-efficiency/solar-panel-removal-cost", "HomeAdvisor, 2025 solar panel removal cost")
HA_GUT = _a("https://www.homeadvisor.com/cost/gutters/install-gutters-and-downspouts", "HomeAdvisor, 2025 gutter replacement cost")
HG_DRIP = _a("https://homeguide.com/costs/drip-edge-cost", "HomeGuide, drip edge cost (2026)")
ANGI_DRIP = _a("https://www.angi.com/articles/whats-cost-drip-edge-install-roof.htm", "Angi, drip edge cost")
IRC_DRIP = _a("https://www.jaspector.com/codes/irc-2021/ch09-roof-assemblies/roof-drip-edge-code/", "2021 IRC R905.2.8.5 summary")
DOE_DRIP = _a("https://bsesc.energy.gov/energy-basics/drip-edge-roof-eaves-and-rakes", "U.S. Department of Energy, drip edge at eaves and rakes")
DOE = _a("https://www.energy.gov/energysaver/cool-roofs", "U.S. Department of Energy")

REPAIR = 'See <a href="/roof-repair-cost/">roof repair cost</a> for typical prices.'

G8B = [
# ================================================================ COMPARISONS
("/rolled-roofing-vs-shingles/", "Rolled Roofing vs Shingles: Cost, Life, Where to Use | Bedrock Roof", "Rolled roofing vs. shingles",
 "Rolled roofing vs asphalt shingles: cost, lifespan, minimum slope, looks, and when roll roofing makes sense for sheds, garages and low-slope porches.",
 "Roll roofing is cheap and fast, but it isn't a substitute for shingles on most homes. Here's where each belongs.",
 """<div class="callout quick"><b>Quick answer:</b> <b>Rolled roofing</b> (mineral-surfaced roll roofing) is inexpensive and quick to install, which makes it popular on sheds, barns, garages and low-slope porch roofs. It typically lasts far less than shingles and looks utilitarian. <b>Asphalt shingles</b> cost more but last longer, look better, and are the standard for homes. For low-slope areas on a house, modified bitumen or a single-ply membrane usually beats rolled roofing.</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Rolled roofing</th><th>Asphalt shingles</th></tr></thead><tbody>
<tr><td>Cost</td><td>Very low material and labor cost</td><td>Higher; about $4&ndash;$11 per sq ft for a replacement</td></tr>
<tr><td>Typical life</td><td>Short, often under 10 years exposed</td><td>Commonly 15&ndash;30 years</td></tr>
<tr><td>Slope</td><td>Works on lower slopes than shingles (check product)</td><td>Needs a minimum slope; low slopes need extra underlayment</td></tr>
<tr><td>Looks</td><td>Flat, utilitarian</td><td>Wide range of styles and colors</td></tr>
<tr><td>Resale and HOAs</td><td>Can hurt appeal on a main house</td><td>Expected on most homes</td></tr></tbody></table>
<p>{src}</p>
<h2>When rolled roofing makes sense</h2>
<ul><li>Sheds, workshops and outbuildings where looks don't matter.</li>
<li>Temporary roofs or tight budgets on a structure you'll replace soon.</li>
<li>Very low-slope areas where shingles aren't allowed, if a better membrane isn't affordable.</li></ul>
<h2>Better options for low slopes on a house</h2>
<p>Self-adhered modified bitumen, EPDM or TPO handle low slopes far better and last much longer. See <a href="/modified-bitumen-vs-tpo/">modified bitumen vs. TPO</a> and <a href="/flat-roof-repair/">flat roof repair</a>.</p>
<h2>Get a quote</h2>
<p><a href="#quote">Request a free inspection and quote</a> through Bedrock Roof. See also <a href="/garage-roofing/">garage roofing</a>.</p>""".replace("{src}", _src(NW_ROOF)),
 "Rolled roofing vs shingles", "shingles",
 [("Is rolled roofing cheaper than shingles?", "Yes, much cheaper in material and labor, but it lasts far less time and looks utilitarian."),
  ("How long does rolled roofing last?", "Typically much less than shingles, often under 10 years when fully exposed, depending on product and climate."),
  ("Can rolled roofing be used on a house?", "It's allowed in some places, but it can hurt curb appeal and resale. Shingles or a proper low-slope membrane are usually better."),
  ("What is better than rolled roofing for a low-slope roof?", "Self-adhered modified bitumen, EPDM or TPO last much longer on low slopes.")],
 "Cost, lifespan, slope and where roll roofing fits.",
 ["/garage-roofing/", "/modified-bitumen-vs-tpo/", "/flat-roof-repair/", "/architectural-vs-3-tab-shingles/"]),

("/asphalt-shingles-vs-tile/", "Asphalt Shingles vs Tile Roof: Cost and Lifespan | Bedrock Roof", "Asphalt shingles vs. tile roofs",
 "Asphalt shingles vs clay or concrete tile: cost per square foot, lifespan, weight, storms, heat, HOA rules and resale in the South and West.",
 "The budget standard against the long-lived premium choice. How shingles and tile compare for homeowners.",
 f"""<div class="callout quick"><b>Quick answer:</b> Asphalt shingles cost about $4 to $11 per square foot for a replacement and commonly last 15 to 30 years. Tile costs about $7 to $25 per square foot and can last 50 years (concrete) to around 100 (clay), though the underlayment beneath usually needs replacing sooner. Tile is heavy and may need structural work when switching from shingles. {_src(NW_ROOF, ANGI_TILE)}</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Asphalt shingles</th><th>Tile (clay or concrete)</th></tr></thead><tbody>
<tr><td>Installed cost per sq ft</td><td>About $4&ndash;$11</td><td>About $7&ndash;$25</td></tr>
<tr><td>Lifespan</td><td>Commonly 15&ndash;30 years</td><td>Concrete up to about 50; clay about 100</td></tr>
<tr><td>Weight</td><td>About 2&frac12;&ndash;4 lb per sq ft</td><td>Concrete about 9&frac12;&ndash;12 lb per sq ft</td></tr>
<tr><td>Heat</td><td>Wear faster in intense sun</td><td>Excellent in heat</td></tr>
<tr><td>Hail</td><td>Class 4 options available</td><td>Can crack from large hail</td></tr>
<tr><td>Repairs</td><td>Easy and cheap</td><td>Specialist work; tiles break if walked on</td></tr></tbody></table>
<p>{_src(NW_ROOF, ANGI_TILE, JLC_TILE)}</p>
<h2>Switching from shingles to tile</h2>
<p>Because tile is several times heavier, have an engineer check the framing; reinforcement typically costs $1,000 to $10,000. {_src(ANGI_TILE)}</p>
<h2>Switching from tile to shingles</h2>
<p>Common when an old tile roof needs a costly re-lay. Check HOA rules first, since some communities require tile, and expect a different look.</p>
<h2>Which to choose</h2>
<ul><li>Shingles: lower upfront cost, shorter stay in the home, hail country.</li>
<li>Tile: hot climates, Mediterranean or Spanish style homes, long-term owners, HOA requirements.</li></ul>
<p>See <a href="/tile-roof-cost/">tile roof cost</a>, <a href="/clay-vs-concrete-tile/">clay vs. concrete</a> and <a href="/roof-replacement-cost/">roof replacement cost</a>.</p>
<h2>Get quotes on both</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Shingles vs tile", "home5",
 [("Is tile more expensive than shingles?", "Yes. Tile runs about $7 to $25 per square foot versus about $4 to $11 for asphalt shingle replacement."),
  ("Does tile last longer than shingles?", "Yes. Concrete tile can last up to about 50 years and clay about 100, while shingles commonly last 15 to 30. Underlayment under tile needs replacing sooner."),
  ("Can I replace my tile roof with shingles?", "Usually, if your HOA allows it. It's lighter and cheaper, but it changes the look."),
  ("Do I need to reinforce my roof for tile?", "Often, when switching from shingles. An engineer should check; reinforcement typically costs $1,000 to $10,000.")],
 "Cost, lifespan, weight and climate compared.",
 ["/tile-roof-cost/", "/clay-vs-concrete-tile/", "/metal-roof-vs-tile/", "/roof-replacement-cost/"]),

("/standing-seam-vs-metal-shingles/", "Standing Seam vs Metal Shingles: Which Metal Roof? | Bedrock Roof", "Standing seam vs. metal shingles",
 "Standing seam metal panels vs metal shingles (including stone-coated steel): cost, looks, hail and wind, walkability, noise and which suits your home.",
 "Two ways to get a metal roof on a house. One looks modern, the other looks like a traditional roof.",
 f"""<div class="callout quick"><b>Quick answer:</b> <b>Standing seam</b> uses long vertical panels with raised seams and hidden fasteners; it has a clean modern look, sheds snow and water fast and usually costs the most, about $7 to $30 per square foot. <b>Metal shingles</b> (including stone-coated steel) are stamped to look like shingles, shakes, tile or slate, cost about $7 to $22 per square foot, and suit traditional homes and HOAs. {_src(HA_METAL)}</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Standing seam</th><th>Metal shingles / stone-coated steel</th></tr></thead><tbody>
<tr><td>Installed cost per sq ft (HomeAdvisor)</td><td>$7&ndash;$30</td><td>$7&ndash;$22</td></tr>
<tr><td>Look</td><td>Modern, vertical lines</td><td>Mimics shingles, shake, tile or slate</td></tr>
<tr><td>Fasteners</td><td>Hidden clips</td><td>Interlocking, mostly hidden</td></tr>
<tr><td>Snow</td><td>Sheds quickly; needs snow guards</td><td>Textured surfaces hold snow longer</td></tr>
<tr><td>Hail dents</td><td>Flat panels show dents</td><td>Texture and granules hide dents better</td></tr>
<tr><td>Walkability</td><td>Slippery; panels can be damaged</td><td>Easier to walk with care</td></tr>
<tr><td>Repairs</td><td>Panel replacement can be involved</td><td>Individual pieces can be replaced</td></tr></tbody></table>
<p>{_src(HA_METAL)} NerdWallet's 2026 guide puts stone-coated steel at about $5 to $12 per square foot and standing seam at $8 to $14. {_src(NW_METAL)}</p>
<h2>Which suits you</h2>
<ul><li><b>Standing seam:</b> modern farmhouse and contemporary styles, snow country, low-slope sections, long-term owners.</li>
<li><b>Metal shingles:</b> traditional homes, HOAs that want a shingle look, hail areas where textured finishes hide dents.</li></ul>
<p>See <a href="/standing-seam-metal-roof/">standing seam vs. exposed fastener</a>, <a href="/metal-roof-cost/">metal roof cost</a> and <a href="/metal-roof-vs-shingles/">metal vs. asphalt shingles</a>.</p>
<h2>Get a metal roof quote</h2>
<p><a href="#quote">Request a free quote</a> through Bedrock Roof.</p>""",
 "Standing seam vs metal shingles", "metal",
 [("Is standing seam better than metal shingles?", "Neither is better everywhere. Standing seam sheds snow and water fast with a modern look; metal shingles look traditional and hide hail dents better."),
  ("Which costs more, standing seam or metal shingles?", "Standing seam usually costs more. HomeAdvisor lists standing seam at $7 to $30 per square foot and metal shingles at $7 to $22."),
  ("Are stone-coated steel roofs good?", "They combine steel's durability with a textured, shingle-like look and often hide hail dents well."),
  ("Are metal shingles noisy in the rain?", "Installed over solid decking and underlayment, metal roofs are typically not much louder than other roofs.")],
 "Cost, looks, snow, hail and repairs compared.",
 ["/standing-seam-metal-roof/", "/metal-roof-cost/", "/metal-roof-vs-shingles/", "/aluminum-vs-steel-roof/"]),

("/solar-shingles-vs-solar-panels/", "Solar Shingles vs Solar Panels on a New Roof | Bedrock Roof", "Solar shingles vs. solar panels",
 "Solar shingles vs rooftop solar panels: cost, efficiency, looks, roof replacement timing, repairs, warranties and what roofers and solar installers each do.",
 "Getting a new roof and thinking about solar? Here's how integrated solar shingles compare with panels mounted on a regular roof.",
 f"""<div class="callout quick"><b>Quick answer:</b> <b>Solar panels</b> mounted on racking over a regular roof are the most common and usually the cheapest way to go solar, with the widest choice of installers. <b>Solar shingles</b> (building-integrated solar) replace part of the roof covering and look sleeker, but generally cost more per watt, are offered by fewer installers, and make repairs more specialized. If your roof is near the end of its life, replace it before installing either. {_src(ES_SOL)}</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Solar panels</th><th>Solar shingles</th></tr></thead><tbody>
<tr><td>What it is</td><td>Panels on racking attached through the roof</td><td>Solar cells built into roofing units</td></tr>
<tr><td>Cost</td><td>Usually lower per watt</td><td>Usually higher per watt</td></tr>
<tr><td>Looks</td><td>Visible array</td><td>Low-profile, blends with roof</td></tr>
<tr><td>Installer choice</td><td>Wide</td><td>Limited</td></tr>
<tr><td>Roof replacement later</td><td>Panels removed and reinstalled</td><td>The solar is the roof; replaced together</td></tr></tbody></table>
<h2>Replacing the roof under panels later</h2>
<p>If you put panels on an aging roof, you'll pay to remove and reinstall them when the roof wears out. EnergySage estimates about $200 to $300 per panel for removal and reinstall, and HomeAdvisor lists removal alone at about $200 to $500 per panel. {_src(ES_SOL, HA_SOL)} See <a href="/solar-panel-removal-reinstall/">solar panel removal and reinstall</a> and <a href="/replace-roof-before-solar/">replace your roof before solar</a>.</p>
<h2 id="tax-credit">No federal credit for either on a home in 2026</h2>
<p>Whether you pick shingles or panels, the 30% federal residential clean energy credit does not apply to home systems installed after December 31, 2025. That hits solar shingles harder: because the solar is the roof, sellers used to argue part of the roof cost was credit-eligible. With no credit, the higher cost per watt of integrated shingles is paid in full. <span class="src">Source: <a href="https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-act-obbb" rel="nofollow noopener">IRS, FAQs on the 2025 changes to 25C and 25D</a>.</span></p>
<h2 id="pa-nj-de">In Pennsylvania, New Jersey and Delaware</h2>
<p>State rules pay on production, so a cheaper-per-watt panel array usually earns back faster. Pennsylvania net metering credits home systems up to 50 kW at the full retail rate up to what you use, with any balance on the May bill paid at the Price to Compare. New Jersey's ADI program pays a residential net-metered system <b>$77 per SREC-II</b> per megawatt-hour if it registered on or after July 27, 2026 ($85 for registrations from March 13, 2023 until then, per the BPU's May 21, 2026 order). Delaware's Green Energy Program grants are open only to Delmarva Power customers. Ask any solar shingle seller whether their product qualifies for these programs, and get it in writing. <span class="src">Source: <a href="https://www.puc.pa.gov/media/2783/using_alternative_energy_at_home_in_pa_factsheet-feb2024.pdf" rel="nofollow noopener">Pennsylvania PUC, Using Alternative Energy at Home (Feb 2024)</a>; <a href="https://www.nj.gov/bpu/pdf/New%20Jersey%20Solar%20Factsheet_FINAL.pdf" rel="nofollow noopener">New Jersey BPU, Solar Successor Program fact sheet</a>; <a href="https://dnrec.delaware.gov/climate-coastal-energy/energy-office/programs/gep/" rel="nofollow noopener">Delaware DNREC, Green Energy Program</a>.</span></p>
<h2>Questions to ask</h2>
<ul><li>Who warrants leaks at mounts or integrated units: the roofer or the solar company?</li>
<li>Does the roof shingle warranty allow solar attachments?</li>
<li>How are repairs handled if one shingle or panel fails?</li>
<li>Is there a combined roof-and-solar package, and who coordinates permits?</li></ul>
<h2>Start with the roof</h2>
<p>A roofer can tell you how much life is left before you commit to solar. <a href="#quote">Request a free roof inspection</a>.</p>""",
 "Solar shingles vs panels", "home2",
 [("Do solar shingles get a tax credit in 2026?", "Not on a home. The IRS says the 30% residential clean energy credit is not allowed for expenditures made after December 31, 2025, which covers solar shingles and panels alike."),
 ("Are solar shingles better than solar panels?", "They look sleeker, but panels usually cost less per watt and have far more installers. Most homeowners choose panels."),
  ("Should I replace my roof before installing solar?", "If the roof is near the end of its life, yes. Otherwise you'll pay to remove and reinstall the panels when it's replaced."),
  ("How much does it cost to remove solar panels for a new roof?", "EnergySage estimates about $200 to $300 per panel for removal and reinstall."),
  ("Who handles leaks around solar mounts?", "It depends on the contracts. Get the roofer and solar company to agree in writing who is responsible.")],
 "Cost, looks, installers and roof timing.",
 ["/replace-roof-before-solar/", "/solar-panel-removal-reinstall/", "/roof-warranty/", "/roof-replacement-process/"]),

("/roofer-vs-general-contractor/", "Roofer vs General Contractor: Who to Hire for a Roof | Bedrock Roof", "Roofer vs. general contractor: who should do your roof?",
 "Should you hire a roofing contractor or a general contractor for a roof? Licensing, subcontracting, warranties, insurance claims and when a GC makes sense.",
 "Roof only, or roof plus a remodel? How to decide who to hire, and what to check either way.",
 """<div class="callout quick"><b>Quick answer:</b> For a roof repair or replacement on its own, hire a <b>roofing contractor</b> directly: you avoid a markup, deal with the people doing the work, and get manufacturer warranties that often require a certified installer. A <b>general contractor</b> makes sense when the roof is part of a larger project, like an addition, major storm restoration with interior repairs, or structural work, where one party coordinates every trade.</div>
<h2>Comparison</h2>
<table><thead><tr><th></th><th>Roofing contractor</th><th>General contractor</th></tr></thead><tbody>
<tr><td>Best for</td><td>Roof repair, replacement, storm roof damage</td><td>Additions, remodels, whole-house storm repairs</td></tr>
<tr><td>Who does the work</td><td>Usually its own crews</td><td>Often subcontracts the roof</td></tr>
<tr><td>Cost</td><td>No GC markup</td><td>GC markup on subcontracted work</td></tr>
<tr><td>Manufacturer warranty</td><td>Certified roofers can offer enhanced warranties</td><td>Depends on the roofing sub</td></tr>
<tr><td>Coordination</td><td>Roof only</td><td>Handles schedules, permits and multiple trades</td></tr></tbody></table>
<h2>Licensing</h2>
<p>States differ: some license roofers specifically, some cover roofing under a general contractor license, and some leave it to cities. Check the license for the work you're hiring. See our <a href="/roofers/">state pages</a> and <a href="/choosing-a-roofer/">how to choose a roofer</a>.</p>
<h2>If you hire a GC</h2>
<ul><li>Ask who the roofing subcontractor is and check their license and insurance too.</li>
<li>Ask for lien waivers from subcontractors when you pay, so an unpaid sub can't file a lien.</li>
<li>Confirm which warranty you'll get and who honors it.</li></ul>
<h2>Insurance claims</h2>
<p>For storm damage to the roof only, a roofer can document damage and work with your adjuster's scope. If the storm damaged ceilings, walls and floors too, a GC or restoration company may coordinate. See <a href="/roof-insurance-claim/">roof insurance claims</a>.</p>
<h2>Get a roofer</h2>
<p>Bedrock Roof connects homeowners with independent local roofing contractors. <a href="#quote">Request a free quote</a>.</p>""",
 "Roofer vs general contractor", "crew1",
 [("Should I hire a roofer or a general contractor?", "For a roof alone, hire a roofer directly. Use a general contractor when the roof is part of a bigger project with multiple trades."),
  ("Do general contractors do roofing?", "Some do, but many subcontract roofing to a roofer and add a markup."),
  ("Who offers better roof warranties?", "Manufacturer-certified roofing contractors can often offer enhanced manufacturer warranties. A GC's warranty depends on its roofing sub."),
  ("What is a lien waiver?", "A document showing a subcontractor or supplier has been paid, protecting you from a lien on your property.")],
 "Who to hire, markups, warranties and licensing.",
 ["/choosing-a-roofer/", "/questions-to-ask-a-roofer/", "/roofing-contract/", "/roofing-scams/"]),

("/roof-claim-vs-paying-out-of-pocket/", "Should I File a Roof Claim or Pay Out of Pocket? | Bedrock Roof", "Roof insurance claim or pay out of pocket?",
 "How to decide whether to file a homeowners insurance claim for roof damage or pay yourself: deductibles, wind and hail deductibles, premiums and claim history.",
 "Filing a claim isn't always worth it. Here's how to run the numbers before you call your insurer.",
 """<div class="callout quick"><b>Quick answer:</b> File a claim when sudden storm damage clearly costs well more than your deductible, especially a full roof replacement. Consider paying yourself when the repair is close to or below your deductible, the damage is from wear and age (which policies usually exclude), or you've had a recent claim. Get a roofer's written estimate first so you're deciding with real numbers.</div>
<h2>Step 1: Know your deductible</h2>
<p>Check your declarations page. Many policies in storm-prone states have a separate <b>wind/hail or hurricane deductible</b> set as a percentage of your dwelling coverage (for example 1% or 2%), which can be far higher than the regular dollar deductible. On a $300,000 dwelling limit, a 2% deductible is $6,000.</p>
<h2>Step 2: Get a written estimate</h2>
<p>Have a roofer inspect and estimate the repair or replacement, with photos. See <a href="/roofing-estimate/">reading a roofing estimate</a> and <a href="/roof-repair-cost/">roof repair cost</a>.</p>
<h2>Step 3: Compare</h2>
<table><thead><tr><th>Situation</th><th>Usually</th></tr></thead><tbody>
<tr><td>Storm damage far above deductible (e.g., full replacement)</td><td>File the claim</td></tr>
<tr><td>Repair cost near or below deductible</td><td>Pay yourself; document it anyway</td></tr>
<tr><td>Old roof, wear and tear, no storm</td><td>Not covered; pay yourself or plan replacement</td></tr>
<tr><td>Recent prior claims</td><td>Weigh premium and renewal impact</td></tr>
<tr><td>Policy pays only actual cash value on an old roof</td><td>Run the numbers on depreciated payout</td></tr></tbody></table>
<h2>Watch the timing</h2>
<p>Policies have deadlines for reporting storm damage. Even if you pay for a small repair yourself, keep photos and dates; hidden damage can appear later. See <a href="/roof-insurance-claim/">how to file a roof claim</a>, <a href="/recoverable-depreciation/">ACV vs. replacement cost</a> and <a href="/roof-claim-denied/">roof claim denied</a>.</p>
<h2>Red flags</h2>
<p>Be wary of anyone offering to "cover your deductible" or inflate a claim; that can be insurance fraud. See <a href="/roofing-scams/">roofing scams</a>.</p>
<h2>Get an estimate first</h2>
<p><a href="#quote">Request a free inspection and written estimate</a> through Bedrock Roof, then decide.</p>""",
 "Claim or pay yourself", "home4",
 [("Is it worth filing a roof claim?", "Usually when sudden storm damage costs well more than your deductible, such as a full replacement. Small repairs near the deductible are often better paid yourself."),
  ("What is a wind or hail deductible?", "A separate deductible for wind or hail damage, often a percentage of your dwelling coverage, which can be much higher than the regular deductible."),
  ("Will a roof claim raise my premium?", "It can, depending on your insurer, state and claim history. Ask your agent how claims affect renewal."),
  ("Does insurance pay for an old roof?", "Not for wear and age. For storm damage, some policies pay only depreciated value on older roofs.")],
 "Deductibles, wind/hail percentages and when to file.",
 ["/roof-insurance-claim/", "/recoverable-depreciation/", "/roof-leak-insurance/", "/roof-insurance-claim-checker/"]),

# ================================================================ PROBLEMS
("/roof-leak-in-heavy-rain/", "Roof Leaks Only in Heavy Rain? Causes and Fixes | Bedrock Roof", "Roof leaks only in heavy rain: why it happens",
 "Roof only leaks in heavy or wind-driven rain? Common causes: valleys, flashing, gutters backing up, low-slope sections, vents. How to find and fix it.",
 "A roof that's dry in light rain but drips in a downpour is telling you where to look.",
 f"""<div class="callout quick"><b>Quick answer:</b> Leaks that only show up in heavy or wind-driven rain usually come from places that handle a lot of water or face the wind: <b>valleys</b>, <b>wall and chimney flashing</b>, <b>overflowing gutters</b> backing water under the roof edge, <b>low-slope sections</b>, and <b>vents</b> where rain blows sideways. Note the wind direction and where the drip appears; that narrows it down fast.</div>
<h2>Most common causes</h2>
<ul><li><b>Valleys:</b> heavy runoff overwhelms worn or poorly cut valleys. See <a href="/roof-valley-leak/">roof valley leaks</a>.</li>
<li><b>Step and counter flashing:</b> where roofs meet walls, dormers and chimneys. See <a href="/roof-flashing/">roof flashing</a> and <a href="/chimney-leak/">chimney leaks</a>.</li>
<li><b>Gutters:</b> clogged or undersized gutters overflow behind the fascia; missing drip edge lets water reach the deck edge. See <a href="/drip-edge/">drip edge</a>.</li>
<li><b>Low-slope sections:</b> porch roofs or additions with shingles below their minimum slope. See <a href="/porch-roof-repair/">porch roof repair</a>.</li>
<li><b>Vents:</b> box vents, ridge vents and turbines can let wind-driven rain in.</li>
<li><b>Windows and siding:</b> sometimes it isn't the roof at all.</li></ul>
<h2>How to narrow it down</h2>
<ol><li>Write down the date, wind direction and how long it rained before the drip started.</li>
<li>Check the attic during the rain with a flashlight if it's safe.</li>
<li>Look at gutters during a downpour for overflow.</li>
<li>Share notes and photos with the roofer; some do a controlled water test with a hose.</li></ol>
<h2>Fix</h2>
<p>Most of these are targeted repairs: re-flashing, rebuilding a valley, adding drip edge, or upgrading gutters. Repeated leaks in different places on an older roof point toward replacement. {REPAIR}</p>
<h2>Get it found</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof. See <a href="/roof-leak/">roof leaking? what to do now</a>.</p>""",
 "Leak in heavy rain", "home5",
 [("Why does my roof only leak in heavy rain?", "Areas that handle a lot of water or face the wind, like valleys, flashing, overflowing gutters, low-slope sections and vents, often only leak in heavy or wind-driven rain."),
  ("Can gutters cause a roof leak?", "Yes. Clogged or undersized gutters can overflow behind the fascia and back water under the roof edge."),
  ("How do roofers find a leak that only happens in storms?", "They use your notes on wind and timing, inspect the attic and flashing, and sometimes run a controlled hose test."),
  ("Is a heavy-rain-only leak serious?", "It's usually a targeted repair, but fix it before hidden water damages decking and insulation.")],
 "Valleys, flashing, gutters and wind-driven rain.",
 ["/roof-leak/", "/roof-valley-leak/", "/roof-flashing/", "/gutter-replacement/"]),

("/animals-in-roof/", "Squirrels, Raccoons and Birds Damaging Your Roof | Bedrock Roof", "Animals in your roof: squirrels, raccoons and birds",
 "Signs of squirrels, raccoons, bats or birds in your roof or attic, the roof damage they cause, how entry points are repaired, and who to call.",
 "Scratching in the attic at dawn? Animals chew and tear their way in through the roof edge. Here's what to do.",
 f"""<div class="callout quick"><b>Quick answer:</b> Squirrels, raccoons, rats, bats and birds get into attics through gaps at the roof edge, damaged soffits, vents and chimneys, and raccoons can tear open shingles. Have a licensed wildlife professional remove the animals first (and follow local rules, especially for protected bats and birds), then have a roofer repair and seal the entry points. Sealing an opening with animals still inside causes more damage.</div>
<h2>Signs</h2>
<ul><li>Scratching or thumping in the attic, often at dawn and dusk.</li>
<li>Chewed fascia, soffit, vent covers or plumbing boots.</li>
<li>Torn shingles or holes near the roof edge or ridge.</li>
<li>Droppings, nesting material or flattened insulation in the attic.</li></ul>
<h2>Common entry points</h2>
<ul><li>Gaps where the roof meets the fascia or a lower roof meets a wall.</li>
<li>Damaged or loose soffit panels. See <a href="/soffit-and-fascia-repair/">soffit and fascia repair</a>.</li>
<li>Roof vents, gable vents and ridge vents without sturdy screens.</li>
<li>Uncapped chimneys.</li>
<li>Rotted decking at the eaves.</li></ul>
<h2>Order of operations</h2>
<ol><li>Call a licensed wildlife removal company; one-way doors are common for squirrels and bats.</li>
<li>Have attic insulation checked for contamination.</li>
<li>Have a roofer repair damaged shingles, decking, soffits and vents, using metal screens and chew-resistant materials.</li>
<li>Trim branches that give animals a bridge to the roof.</li></ol>
<h2>Insurance</h2>
<p>Coverage for animal damage varies: some policies exclude damage from rodents and some cover sudden damage by larger animals. Ask your agent and document the damage. {REPAIR}</p>
<h2>Get the roof repaired</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Animals in roof", "home3",
 [("How do squirrels get into the roof?", "Through gaps at the roof edge, damaged soffits, vents and chewed fascia. They can enlarge small openings."),
  ("Can raccoons damage a roof?", "Yes. Raccoons can tear open shingles, vents and soffits to reach the attic."),
  ("Should I seal the hole right away?", "Not until the animals are out. Have a wildlife professional remove them first, then repair and seal the entry."),
  ("Does homeowners insurance cover animal damage to the roof?", "It varies. Many policies exclude rodent damage; some cover sudden damage from larger animals.")],
 "Signs, entry points and the right repair order.",
 ["/soffit-and-fascia-repair/", "/roof-repair-cost/", "/roof-ventilation/", "/roof-inspection/"]),

("/roof-popping-noises/", "Roof Popping or Creaking Noises at Night: Causes | Bedrock Roof", "Why is my roof popping or creaking?",
 "Popping, cracking or creaking roof noises at night or on hot days: thermal expansion, ventilation, wind, snow load, and when a noise means a problem.",
 "Most roof noises are harmless wood and metal moving with temperature. A few are worth a closer look.",
 """<div class="callout quick"><b>Quick answer:</b> Popping or creaking, especially in the evening as temperatures drop or in the morning as the sun warms the roof, is usually <b>thermal expansion and contraction</b> of wood, nails and metal. It's often louder in poorly ventilated attics where temperature swings are bigger. Noises that come with sagging, new cracks in ceilings, heavy snow, or sounds like scratching are worth checking.</div>
<h2>Common harmless causes</h2>
<ul><li><b>Temperature swings:</b> decking, rafters and nails expand and shrink.</li>
<li><b>Metal roofs and ducts:</b> panels and flashing tick as they move.</li>
<li><b>Wind:</b> pressure changes flex the roof and attic.</li></ul>
<h2>When to worry</h2>
<ul><li>Loud cracks under heavy snow or ice. See <a href="/snow-on-roof/">how much snow a roof can hold</a>.</li>
<li>Noises with a visible sag or new ceiling cracks. See <a href="/sagging-roof/">sagging roof</a>.</li>
<li>Scratching or scurrying. See <a href="/animals-in-roof/">animals in the roof</a>.</li>
<li>Rattling or flapping in wind: loose flashing, vents or shingles. See <a href="/missing-shingles/">missing shingles</a>.</li></ul>
<h2>Reducing the noise</h2>
<p>Better attic ventilation reduces temperature swings and moisture changes. On metal roofs, properly designed clips and fasteners allow panels to move. See <a href="/roof-ventilation/">roof ventilation</a>.</p>
<h2>Get a peace-of-mind inspection</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Roof popping noises", "home3",
 [("Why does my roof pop at night?", "Usually thermal contraction: wood, nails and metal shrink as temperatures drop in the evening."),
  ("Is a creaking roof dangerous?", "Usually not. It's worth checking if it comes with sagging, ceiling cracks, heavy snow or animal sounds."),
  ("Do metal roofs make noise when temperatures change?", "They can tick or pop as panels expand and contract. Proper clips allow movement and reduce noise."),
  ("Can ventilation reduce roof noises?", "Yes. Better ventilation reduces attic temperature swings that cause expansion noises.")],
 "Thermal expansion, wind, snow and when to worry.",
 ["/sagging-roof/", "/roof-ventilation/", "/animals-in-roof/", "/snow-on-roof/"]),

("/cracked-shingles/", "Cracked Shingles: Causes, Repair and Insurance | Bedrock Roof", "Cracked shingles: causes and what to do",
 "Cracked asphalt shingles from age, thermal splitting, wind or hail: how to tell the cause, repair vs replace, and whether insurance covers it.",
 "A cracked shingle lets water reach the underlayment. Here's what causes it and how roofers fix it.",
 f"""<div class="callout quick"><b>Quick answer:</b> Shingles crack from <b>age</b> (asphalt dries and becomes brittle), <b>thermal splitting</b> (expansion and contraction, often straight cracks), <b>wind</b> (creases where tabs bent back), and <b>hail</b> (fractures with bruising). A few cracked shingles can be replaced or sealed; widespread cracking on an older roof means replacement is near. Storm-caused cracks may be covered by insurance; age-related ones usually aren't.</div>
<h2>Telling the causes apart</h2>
<table><thead><tr><th>Look</th><th>Likely cause</th></tr></thead><tbody>
<tr><td>Random cracks, brittle, granule loss across roof</td><td>Age</td></tr>
<tr><td>Straight vertical splits through shingles</td><td>Thermal splitting</td></tr>
<tr><td>Horizontal creases near the nail line on tabs</td><td>Wind lifting tabs</td></tr>
<tr><td>Fractures with dark bruised spots, storm-facing slopes</td><td>Hail</td></tr></tbody></table>
<p>See <a href="/wind-damage-roof/">wind damage</a> and <a href="/hail-damage-roof/">hail damage</a>.</p>
<h2>Repair or replace</h2>
<ul><li>A handful of cracked shingles: replace them, or seal hairline cracks as a short-term fix.</li>
<li>Cracking across many slopes on a 15+ year old roof: plan replacement. See <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a>.</li></ul>
<p>{REPAIR}</p>
<h2>Insurance</h2>
<p>Wind creases and hail fractures are storm damage and may be covered; age cracking isn't. Document soon after storms. See <a href="/roof-claim-vs-paying-out-of-pocket/">claim or pay out of pocket</a>.</p>
<h2>Get an inspection</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Cracked shingles", "shingles",
 [("What causes shingles to crack?", "Age, thermal expansion and contraction, wind lifting tabs, and hail impacts are the main causes."),
  ("Can cracked shingles be repaired?", "A few can be replaced or sealed. Widespread cracking usually means the roof is near the end of its life."),
  ("Does insurance cover cracked shingles?", "Cracks from wind or hail may be covered; cracking from age usually is not."),
  ("How can I tell wind cracks from hail cracks?", "Wind usually creases tabs near the nail line; hail leaves fractures with bruising on storm-facing slopes.")],
 "Age, thermal, wind and hail cracks, and insurance.",
 ["/wind-damage-roof/", "/hail-damage-roof/", "/roof-repair-cost/", "/curling-shingles/"]),

("/ridge-cap-damage/", "Damaged Ridge Cap Shingles: Signs and Repair | Bedrock Roof", "Damaged ridge cap shingles",
 "Ridge cap shingles cracked, lifted or blown off? Why the ridge fails first in wind, leaks at ridge vents, repair options and matching.",
 "The ridge takes the brunt of wind and sun. Here's what happens when ridge caps fail and how they're fixed.",
 """<div class="callout quick"><b>Quick answer:</b> Ridge cap shingles cover the peak of the roof and often the ridge vent. They face the highest wind uplift and the most sun, so they crack, lift and blow off before field shingles. Damaged ridge caps can let water into the ridge vent and attic. Replacing ridge caps is a common, fairly quick repair, best done with proper ridge cap shingles rather than cut-up 3-tab pieces.</div>
<h2>Signs of ridge cap damage</h2>
<ul><li>Missing or displaced cap pieces visible from the ground.</li>
<li>Cracks along the fold line of cap shingles.</li>
<li>Exposed nails or ridge vent material.</li>
<li>Water stains near the top of the attic along the ridge.</li></ul>
<h2>Why ridges fail first</h2>
<ul><li>Highest wind uplift at the peak.</li>
<li>Cap shingles are bent over the ridge, so they crack as they age.</li>
<li>Cut 3-tab shingles used as caps crack more easily than purpose-made caps.</li>
<li>Exposed nails at the last cap piece rust and leak if not sealed.</li></ul>
<h2>Repair</h2>
<ol><li>Remove damaged caps and inspect the ridge vent or underlying shingles.</li>
<li>Replace the ridge vent if it's crushed or brittle. See <a href="/ridge-vent-vs-box-vent/">ridge vents</a>.</li>
<li>Install matching ridge cap shingles with the right nails and sealant.</li></ol>
<p>Older shingle colors may be hard to match. See <a href="/shingle-matching-insurance/">shingle matching</a> and <a href="/roof-repair-cost/">roof repair cost</a>.</p>
<h2>After a windstorm</h2>
<p>Ridge cap loss is a classic wind damage sign. Photograph it and check for other damage. See <a href="/wind-damage-roof/">wind damage</a>.</p>
<h2>Get it fixed</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Ridge cap damage", "shingles",
 [("Why do ridge caps blow off first?", "The ridge faces the highest wind uplift and most sun, and cap shingles are bent over the peak, so they wear and crack sooner."),
  ("Can a damaged ridge cap cause leaks?", "Yes. Water can get into the ridge vent and attic through missing or cracked caps."),
  ("Is ridge cap repair expensive?", "It's usually a fairly quick repair compared with other roof work, though price depends on length, access and materials."),
  ("Should ridge caps be cut from 3-tab shingles?", "Purpose-made ridge cap shingles are more durable and often required for manufacturer warranties.")],
 "Why the ridge fails first and how it's repaired.",
 ["/wind-damage-roof/", "/ridge-vent-vs-box-vent/", "/missing-shingles/", "/roof-repair-cost/"]),

("/roof-valley-leak/", "Roof Valley Leak: Causes and How It's Fixed | Bedrock Roof", "Roof valley leaks: causes and fixes",
 "Why roof valleys leak: worn or poorly cut valleys, debris, ice dams, missing ice and water membrane. Open vs closed valleys and repair options.",
 "Valleys carry more water than any other part of a pitched roof, so they're a top leak spot.",
 """<div class="callout quick"><b>Quick answer:</b> A valley is where two roof slopes meet and channel water. Valleys leak when shingles there wear out faster, were cut or nailed wrong, debris dams the flow, ice builds up, or there's no ice and water membrane underneath. Fixing a valley usually means removing shingles along it and rebuilding with membrane and either metal (open valley) or properly woven or cut shingles (closed valley).</div>
<h2>Open vs. closed valleys</h2>
<table><thead><tr><th></th><th>Open (metal) valley</th><th>Closed (woven or cut) valley</th></tr></thead><tbody>
<tr><td>Look</td><td>Visible metal channel</td><td>Shingles cover the valley</td></tr>
<tr><td>Water handling</td><td>Excellent; debris washes off</td><td>Good when installed correctly</td></tr>
<tr><td>Common mistakes</td><td>Nails through the metal; wrong metal</td><td>Nails too close to the center; poor cuts</td></tr></tbody></table>
<h2>Causes of valley leaks</h2>
<ul><li>Nails placed too close to the valley center.</li>
<li>Worn shingles from heavy water flow.</li>
<li>Leaves and pine needles damming water.</li>
<li>Ice dams in cold climates. See <a href="/ice-dams/">ice dams</a>.</li>
<li>Missing ice and water membrane. See <a href="/synthetic-vs-felt-underlayment/">underlayment</a>.</li>
<li>A large roof dumping onto a smaller one, overwhelming the valley.</li></ul>
<h2>Repair</h2>
<p>Patching sealant on a valley rarely lasts. A proper repair removes shingles along the valley, installs ice and water membrane, then metal or shingles to manufacturer specs. {REPAIR}</p>
<h2>Prevention</h2>
<ul><li>Keep valleys clear of debris.</li>
<li>Trim overhanging trees.</li>
<li>Upgrade gutters where valleys concentrate water. See <a href="/gutter-replacement/">gutter replacement</a>.</li></ul>
<h2>Get it fixed</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof. See also <a href="/roof-leak-in-heavy-rain/">leaks only in heavy rain</a>.</p>""".replace("{REPAIR}", REPAIR),
 "Roof valley leak", "home4",
 [("Why do roof valleys leak?", "Valleys carry the most water. Bad nailing, worn shingles, debris, ice dams and missing ice and water membrane cause most valley leaks."),
  ("Is an open or closed valley better?", "Both work when installed correctly. Open metal valleys shed water and debris very well; closed valleys have a cleaner shingle look."),
  ("Can a valley leak be patched with sealant?", "Only briefly. A lasting fix rebuilds the valley with membrane and metal or shingles."),
  ("How do I prevent valley leaks?", "Keep valleys clear, trim trees, and make sure gutters can handle the water the valley delivers.")],
 "Open vs closed valleys, causes and lasting repairs.",
 ["/roof-leak-in-heavy-rain/", "/ice-dams/", "/roof-flashing/", "/roof-leak/"]),

# ================================================================ SERVICES
("/mobile-home-roofing/", "Mobile Home Roof Repair, Coating and Replacement | Bedrock Roof", "Mobile and manufactured home roofing",
 "Mobile home roof options: coatings for metal and TPO roofs, roof-overs with metal or shingles, leaks at seams and vents, insulation and wind straps.",
 "Manufactured home roofs have their own problems and fixes. Here's what owners should know.",
 f"""<div class="callout quick"><b>Quick answer:</b> Many older mobile homes have low-slope metal or membrane roofs that leak at seams, vents and edges. Options range from <b>resealing and an elastomeric coating</b>, to a <b>membrane roof-over</b> (TPO or EPDM over insulation board), to a <b>pitched roof-over</b> with new framing and metal or shingles that adds slope, insulation and shade. Newer manufactured homes often have shingled pitched roofs repaired like site-built homes.</div>
<h2>Common problems</h2>
<ul><li>Leaks at seams, screws and rooftop vents on metal roofs.</li>
<li>Rust on older steel roofs.</li>
<li>Rumbling or flexing from wind on loose panels.</li>
<li>Ponding on flat sections; condensation under uninsulated metal.</li></ul>
<h2>Options</h2>
<table><thead><tr><th>Option</th><th>What it involves</th><th>Best for</th></tr></thead><tbody>
<tr><td>Seal and coat</td><td>Clean, seal seams and fasteners, apply elastomeric coating</td><td>Sound metal roofs with minor leaks</td></tr>
<tr><td>Membrane roof-over</td><td>Insulation board plus TPO or EPDM over the old roof</td><td>Low-slope roofs needing insulation and a durable surface</td></tr>
<tr><td>Pitched roof-over</td><td>New trusses or framing with metal or shingles</td><td>Long-term owners wanting slope, insulation and a house-like look</td></tr></tbody></table>
<p>A white coating or membrane reflects sun and can cut cooling costs. {_src(DOE)} See <a href="/silicone-vs-acrylic-roof-coating/">silicone vs. acrylic coatings</a>.</p>
<h2>Things to check</h2>
<ul><li>Weight: the home's structure must carry added loads; roof-over systems designed for manufactured homes are lighter.</li>
<li>Park rules or local permits.</li>
<li>Wind: tie-downs and roof attachments matter in storm areas.</li></ul>
<h2>Get a quote</h2>
<p>Not every roofer works on manufactured homes, so ask. <a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Mobile home roofing", "home1",
 [("What is the best roof for a mobile home?", "It depends on the roof and budget: coatings for sound metal roofs, membrane roof-overs for low-slope roofs, or a pitched roof-over for long-term owners."),
  ("Can you put a new roof over a mobile home roof?", "Yes. Membrane roof-overs and pitched roof-overs are both common, if the structure can carry the weight."),
  ("Why does my mobile home roof leak?", "Seams, screws and vents on metal roofs are the usual culprits, along with ponding on flat sections."),
  ("Does a white roof coating help a mobile home?", "Yes. A reflective coating can lower roof temperatures and cooling costs.")],
 "Coatings, roof-overs and common leaks.",
 ["/silicone-vs-acrylic-roof-coating/", "/flat-roof-repair/", "/metal-roof-cost/", "/roof-repair-cost/"]),

("/garage-roofing/", "Garage Roof Repair and Replacement Guide | Bedrock Roof", "Garage roof repair and replacement",
 "Garage roof options: matching the house, flat garage roofs, detached vs attached garages, rolled roofing vs shingles vs membranes, and doing it with the house.",
 "Garages often have the oldest, flattest or most neglected roof on the property. Here's how to fix it right.",
 """<div class="callout quick"><b>Quick answer:</b> Attached garages are usually reroofed with the house so the shingles match. Detached garages can be done separately, often with the same shingles, metal, or, for flat and low-slope garages, a membrane like modified bitumen, EPDM or TPO. Rolled roofing is cheap but short-lived. Doing the garage at the same time as the house usually costs less than a separate trip.</div>
<h2>Attached garages</h2>
<p>The garage roof is usually part of the main roof or ties into a house wall. Reroof it with the house for matching shingles and continuous flashing where the two meet. Wall-to-roof transitions above garages are common leak spots. See <a href="/roof-flashing/">roof flashing</a>.</p>
<h2>Detached garages</h2>
<ul><li><b>Pitched:</b> shingles or metal; match the house for curb appeal.</li>
<li><b>Flat or low-slope:</b> self-adhered modified bitumen, EPDM or TPO. See <a href="/modified-bitumen-vs-tpo/">modified bitumen vs. TPO</a>.</li>
<li><b>Budget:</b> rolled roofing, with a much shorter life. See <a href="/rolled-roofing-vs-shingles/">rolled roofing vs. shingles</a>.</li></ul>
<h2>Common garage roof problems</h2>
<ul><li>Sagging from undersized framing or long spans. See <a href="/sagging-roof/">sagging roof</a>.</li>
<li>Ponding on flat roofs.</li>
<li>Rotted decking from years of small leaks. See <a href="/roof-decking-replacement/">roof decking replacement</a>.</li>
<li>Condensation in uninsulated garages with metal roofs.</li></ul>
<h2>Insurance</h2>
<p>Detached garages are typically covered under "other structures" on a homeowners policy, with a separate limit. See <a href="/roof-insurance-claim/">roof insurance claims</a>.</p>
<h2>Get a quote</h2>
<p><a href="#quote">Request a free quote</a> and mention the garage when you request one for the house.</p>""",
 "Garage roofing", "home2",
 [("Should I replace my garage roof with my house roof?", "For an attached garage, yes, for matching and continuous flashing. For a detached garage, doing both at once often saves money."),
  ("What is the best roof for a flat garage?", "Self-adhered modified bitumen, EPDM or TPO last much longer than rolled roofing on flat or low-slope garages."),
  ("Is a detached garage covered by homeowners insurance?", "Usually under other structures coverage, which has its own limit."),
  ("Why does my garage roof sag?", "Undersized framing, long spans, or rotted decking from long-term leaks are common causes.")],
 "Attached vs detached, flat garages and materials.",
 ["/rolled-roofing-vs-shingles/", "/modified-bitumen-vs-tpo/", "/sagging-roof/", "/roof-decking-replacement/"]),

("/porch-roof-repair/", "Porch Roof Repair and Leaks: Low-Slope Fixes | Bedrock Roof", "Porch roof repair and leaks",
 "Why porch roofs leak: low slope, wall flashing at the house, rotted beams and ceilings. Shingles vs membrane on porches, and repair options.",
 "Porch roofs are often lower in slope than the main roof, which makes them leak-prone. Here's why and how to fix them.",
 """<div class="callout quick"><b>Quick answer:</b> Porch roofs leak most often at the <b>wall where they meet the house</b> (missing or failed flashing) and because many are <b>too low in slope for shingles</b>. Fixes include proper step and counter flashing at the wall, replacing low-slope shingle porches with a membrane (modified bitumen, EPDM or TPO), and repairing rotted fascia, beams and ceilings.</div>
<h2>Common causes</h2>
<ul><li><b>Wall flashing:</b> the porch roof ties into the house wall; caulk-only joints fail. See <a href="/roof-flashing/">roof flashing</a>.</li>
<li><b>Low slope:</b> shingles need a minimum slope; below it, water backs up under them.</li>
<li><b>Water from the main roof:</b> upper roofs or valleys dumping onto the porch. See <a href="/roof-valley-leak/">roof valley leaks</a>.</li>
<li><b>Gutters:</b> overflowing porch gutters rot fascia and beams. See <a href="/gutter-replacement/">gutter replacement</a>.</li></ul>
<h2>Repair options</h2>
<ol><li>Re-flash the wall connection with step and counter flashing.</li>
<li>Replace shingles on low-slope porches with a membrane system. See <a href="/modified-bitumen-vs-tpo/">modified bitumen vs. TPO</a>.</li>
<li>Replace rotted decking, fascia and ceiling boards. See <a href="/soffit-and-fascia-repair/">soffit and fascia</a>.</li>
<li>Check posts and beams for rot where water has run.</li></ol>
<p>See <a href="/roof-repair-cost/">roof repair cost</a>.</p>
<h2>With a new main roof</h2>
<p>Include the porch in the main roof replacement so wall flashing is redone together. Ask the roofer to confirm the porch slope and the right material for it.</p>
<h2>Get it fixed</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Porch roof repair", "home1",
 [("Why does my porch roof leak where it meets the house?", "The flashing at the wall has likely failed or was never installed properly. Caulk-only joints don't last."),
  ("Can shingles be used on a low-slope porch roof?", "Only above the manufacturer's minimum slope. Below it, a membrane like modified bitumen, EPDM or TPO works better."),
  ("Should the porch be reroofed with the house?", "Yes, ideally, so wall flashing and materials are done together."),
  ("What damage does a leaking porch roof cause?", "Rotted decking, fascia, ceiling boards, beams and sometimes posts.")],
 "Wall flashing, low slopes and rot repairs.",
 ["/roof-flashing/", "/modified-bitumen-vs-tpo/", "/roof-repair-cost/", "/soffit-and-fascia-repair/"]),

("/drip-edge/", "Roof Drip Edge: What It Is and Do You Need It? | Bedrock Roof", "Roof drip edge: what it is and why it matters",
 "What roof drip edge does, whether code requires it, types (L, T, gutter apron), how it goes in with gutters and underlayment, and signs it's missing.",
 "A small strip of metal at the roof edge protects your fascia, decking and gutters. Here's why roofers insist on it.",
 f"""<div class="callout quick"><b>Quick answer:</b> Drip edge is bent metal flashing installed along the eaves and rakes. It directs water off the roof edge into the gutter instead of behind it, protects the deck edge and fascia from rot, and helps keep pests and wind-driven rain out. The model residential code requires it at the eaves and rakes of asphalt shingle roofs. During a reroof it costs about <b>$1.50 to $3 per linear foot</b> installed. Adding it to an existing roof costs about <b>$5 to $9 per foot</b>. {_src(HG_DRIP, IRC_DRIP)}</div>
<h2>What drip edge costs</h2>
<table><thead><tr><th>Job</th><th>Per linear foot</th><th>Typical total</th></tr></thead><tbody>
<tr><td>With a new roof</td><td>$1.50&ndash;$3</td><td>$150&ndash;$600</td></tr>
<tr><td>Added to an existing roof</td><td>$5&ndash;$9</td><td>$500&ndash;$1,800</td></tr></tbody></table>
<p>{_src(HG_DRIP)} Metal matters less than labor: Angi lists 10 feet of aluminum at $3 to $10, galvanized steel at $5 to $12 and copper at $35 to $75. {_src(ANGI_DRIP)}</p>
<p><b>How many feet do you need?</b> Add up every eave and every sloped rake. A simple 40 by 30 foot gable house with a 6-in-12 roof and no overhangs has 80 feet of eaves and about 67 feet of rakes, so roughly 147 feet. At the rates above that's about $220 to $440 with a new roof, or $735 to $1,325 on its own.</p>
<h2>What the code asks for</h2>
<p>These are the numbers in the 2021 International Residential Code (section R905.2.8.5). Your city may use another edition or its own changes, so check with the building department.</p>
<table><thead><tr><th>Detail</th><th>Model code</th><th>High-wind advice (DOE)</th></tr></thead><tbody>
<tr><td>Overlap between pieces</td><td>2 inches</td><td>3 inches</td></tr>
<tr><td>Reach below the sheathing</td><td>1/4 inch</td><td>1/2 inch</td></tr>
<tr><td>Reach onto the deck</td><td>2 inches</td><td>2 inches</td></tr>
<tr><td>Fastener spacing</td><td>12 inches or closer</td><td>4 inches or closer</td></tr></tbody></table>
<p>{_src(IRC_DRIP, DOE_DRIP)} If you live near the coast or in tornado country, ask for the right-hand column. The extra nails cost little and the roof edge is where wind gets its first grip.</p>
<h2>Types</h2>
<table><thead><tr><th>Type</th><th>Shape</th><th>Use</th></tr></thead><tbody>
<tr><td>Type C / L-style</td><td>Simple L bend</td><td>Basic edge protection</td></tr>
<tr><td>Type D / T-style</td><td>T profile with a drip lip</td><td>Throws water away from fascia; common</td></tr>
<tr><td>Gutter apron</td><td>Extends down into the gutter</td><td>Eaves with gutters</td></tr></tbody></table>
<h2>Installation order</h2>
<ul><li><b>At eaves:</b> drip edge goes under the underlayment or ice and water membrane, so water on the underlayment runs onto the metal.</li>
<li><b>At rakes:</b> drip edge goes over the underlayment.</li>
<li>Gutters hang so the drip edge directs water into them. See <a href="/gutter-replacement/">gutter replacement</a>.</li></ul>
<h2>Signs it's missing</h2>
<ul><li>Water stains or rot on fascia behind gutters.</li>
<li>Shingle edges sagging over the fascia.</li>
<li>Rotted deck edges found during repairs. See <a href="/soffit-and-fascia-repair/">soffit and fascia repair</a>.</li>
<li>Wasps or animals getting in at the roof edge.</li></ul>
<h2>Adding drip edge</h2>
<p>It can be retrofitted by lifting the first courses of shingles, but old shingles can crack when they're bent back, which is part of why the price per foot is higher. If your roof has only a few years left, it often makes sense to wait and have it done with the new roof. If fascia is already rotting, fix that now. On any roof replacement bid, look for a line that says drip edge at eaves <i>and</i> rakes; "eaves only" is a common gap. See <a href="/roofing-estimate/">reading a roofing estimate</a>.</p>
<h2>Get a quote</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Drip edge", "shingles",
 [("Is drip edge required on a roof?", "Under the model residential code, yes, at the eaves and rakes of asphalt shingle roofs. Cities adopt different editions and amendments, so confirm with your building department."),
  ("How much does drip edge cost?", "About $1.50 to $3 per linear foot installed with a new roof, or $5 to $9 per foot added to an existing roof, according to HomeGuide."),
  ("How far should drip edge overlap?", "At least 2 inches between pieces under the 2021 model code. High-wind guidance from the Department of Energy calls for 3 inches."),
  ("Does drip edge go over or under underlayment?", "Under the underlayment at the eaves and over it at the rakes."),
  ("Can drip edge be added without a new roof?", "Yes, by lifting the first courses of shingles, but it's easiest during a replacement."),
  ("What happens without drip edge?", "Water can run behind gutters and rot fascia and deck edges, and pests can get in.")],
 "Types, installation order and signs it's missing.",
 ["/gutter-replacement/", "/soffit-and-fascia-repair/", "/roofing-estimate/", "/roof-replacement-process/"]),

("/roof-maintenance-checklist/", "Home Roof Maintenance Checklist: Twice a Year | Bedrock Roof", "Home roof maintenance checklist",
 "A twice-a-year roof maintenance checklist for homeowners: what to check from the ground and attic, gutters, trees, after storms, and when to call a roofer.",
 "Fifteen minutes in spring and fall can add years to a roof. Here's what to check without climbing up.",
 """<div class="callout quick"><b>Quick answer:</b> Check your roof from the ground and the attic in <b>spring and fall</b>, and after major storms. Clean gutters, trim branches, look for missing or damaged shingles, flashing problems and stains, and have a roofer do a closer inspection every few years or when the roof passes about 15 years old. Don't walk on the roof yourself.</div>
<h2>From the ground (with binoculars)</h2>
<ul><li>Missing, cracked, curling or lifted shingles. See <a href="/missing-shingles/">missing shingles</a> and <a href="/curling-shingles/">curling shingles</a>.</li>
<li>Damaged ridge caps. See <a href="/ridge-cap-damage/">ridge cap damage</a>.</li>
<li>Bent or loose flashing at chimneys, walls and skylights.</li>
<li>Cracked pipe boots. See <a href="/pipe-boot-leak/">pipe boot leaks</a>.</li>
<li>Moss, algae or debris in valleys. See <a href="/moss-on-roof/">moss on roof</a>.</li>
<li>Sagging rooflines. See <a href="/sagging-roof/">sagging roof</a>.</li></ul>
<h2>Gutters and trees</h2>
<ul><li>Clean gutters and downspouts; check for granules. See <a href="/granules-in-gutters/">granules in gutters</a>.</li>
<li>Make sure downspouts drain away from the house and don't dump onto lower roofs.</li>
<li>Trim branches that touch or overhang the roof.</li></ul>
<h2>In the attic</h2>
<ul><li>Stains, damp insulation or daylight through the deck.</li>
<li>Frost or condensation in winter. See <a href="/attic-condensation-vs-roof-leak/">condensation vs. leak</a>.</li>
<li>Blocked soffit vents; bath fans venting outside.</li>
<li>Signs of animals. See <a href="/animals-in-roof/">animals in the roof</a>.</li></ul>
<h2>Inside the house</h2>
<p>Look for ceiling stains, especially on the top floor. See <a href="/ceiling-water-stain/">ceiling water stains</a>.</p>
<h2>After storms</h2>
<p>Check for shingles in the yard, dents on gutters and vents, and new stains. Document damage with dated photos. See <a href="/storm-damage/">storm damage</a>.</p>
<h2>Professional inspections</h2>
<p>Have a roofer inspect every few years, before buying or selling a home, and after significant storms. See <a href="/roof-inspection/">roof inspection</a> or <a href="#quote">request a free inspection</a>.</p>""",
 "Roof maintenance checklist", "home4",
 [("How often should I inspect my roof?", "Check it yourself from the ground and attic in spring and fall and after major storms, and have a roofer inspect every few years."),
  ("Can I inspect my roof without climbing on it?", "Yes. Binoculars from the ground, zoomed photos, and a look in the attic catch most problems safely."),
  ("How often should gutters be cleaned?", "At least twice a year, more often with overhanging trees."),
  ("When should I call a roofer?", "If you see missing or damaged shingles, flashing problems, stains, sagging, or after a significant storm.")],
 "Spring and fall checks from the ground and attic.",
 ["/roof-inspection/", "/signs-you-need-a-new-roof/", "/gutter-replacement/", "/storm-damage/"]),
]

PROBLEMS = [g[0] for g in G8B[6:12]]
SERVICES = [g[0] for g in G8B[12:]]
CMP = [g[0] for g in G8B[:6]]
