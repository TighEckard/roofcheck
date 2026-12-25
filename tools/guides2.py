"""More homeowner guides (added 2026-11-18). Plain, sourced or general statements only; no invented prices or stats."""

# Each: (path, title tag, h1, meta description, intro, body html, crumb, photo key, faq list, guide-list blurb, related paths)
from guides6a import _state_cost_table

def _wa(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

def _wsrc(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"

W_OIR = _wa("https://floir.gov/consumers/wind-mitigation-resources", "Florida Office of Insurance Regulation, wind mitigation resources")
W_CIT = _wa("https://www.citizensfla.com/-/20260319-uniform-mitigation-verification-inspection-form-changes", "Citizens Property Insurance, inspection form changes (March 2026)")
W_FORM = _wa("https://www.insurancejournal.com/app/uploads/2026/03/B1-1802-new-version.pdf", "Florida form OIR-B1-1802 (Rev. 04/26)")
W_MSFH = _wa("https://www.flsenate.gov/Laws/Statutes/2025/215.5586", "Florida Statutes s. 215.5586")

G2 = [
("/metal-roof-vs-shingles/", "Metal Roof vs Shingles: Which Is Better? | Bedrock Roof", "Metal roof vs. asphalt shingles: which is better?",
 "Metal roofing vs asphalt shingles compared: lifespan, up-front cost, hail and wind, noise, energy use and resale, plus who each one suits.",
 "The two most common choices for a new roof on a U.S. home, compared side by side.",
 """<div class="callout quick"><b>Quick answer:</b> Asphalt shingles cost less up front and are what most U.S. homes have. Metal roofing usually costs more to install but lasts much longer, often 40 years or more versus roughly 15 to 30 for shingles, and it handles wind and wildfire embers well. If you plan to stay in the home a long time, metal can cost less over the roof's life. If you're selling in a few years or working to a tight budget, architectural shingles are usually the better value.</div>
<h2>Side-by-side</h2>
<table><thead><tr><th></th><th>Asphalt shingles</th><th>Metal (standing seam or panels)</th></tr></thead><tbody>
<tr><td>Up-front cost</td><td>Lowest of the common options</td><td>Higher, often much higher for standing seam</td></tr>
<tr><td>Typical lifespan</td><td>About 15&ndash;30 years</td><td>About 40&ndash;70 years</td></tr>
<tr><td>Wind</td><td>Good with high-wind rated shingles and proper nailing</td><td>Very good when installed to the panel's rating</td></tr>
<tr><td>Hail</td><td>Standard shingles bruise; Class 4 versions resist better</td><td>Resists punctures but can dent; dents may be cosmetic only</td></tr>
<tr><td>Fire</td><td>Most carry a Class A fire rating</td><td>Noncombustible; Class A assemblies common</td></tr>
<tr><td>Noise in rain</td><td>Quiet</td><td>Usually quiet over solid decking and underlayment</td></tr>
<tr><td>Repairs</td><td>Easy and cheap to patch</td><td>Needs a crew familiar with metal</td></tr></tbody></table>
<h2>When shingles make more sense</h2><ul><li>You expect to sell within about 10 years.</li><li>Your budget is fixed and the roof needs replacing now.</li><li>Your HOA limits roof materials or colors.</li></ul>
<h2>When metal makes more sense</h2><ul><li>You plan to stay 20+ years and want one roof for the long haul.</li><li>You're in wildfire country or a high-wind coastal area.</li><li>You get heavy snow and want it to shed easily (add snow guards over doors and walkways).</li></ul>
<h2>Hail and insurance</h2><p>In hail country, ask your insurer how they treat cosmetic dents on metal. Some policies exclude cosmetic damage to metal roofs, which can matter after a big storm. Class 4 impact-resistant shingles are the other option many hail-belt homeowners compare. See <a href="/impact-resistant-shingles/">Class 4 shingles</a>.</p>
<h2>Get both priced</h2><p>Prices vary a lot by region and roof shape, so ask a roofer to quote both a shingle and a metal option on the same visit. Compare the full scope: tear-off, decking repair, underlayment, flashing, ventilation and warranty.</p>""",
 "Metal vs shingles", "metal",
 [("Is a metal roof louder than shingles?", "Usually not by much. Over solid roof decking with underlayment, most homeowners say rain on a metal roof isn't noticeably louder. Metal over open framing, like on a barn, is louder."),
  ("Does a metal roof attract lightning?", "No. Metal doesn't make a strike more likely. If lightning does hit, metal is noncombustible and spreads the energy."),
  ("Can metal go over existing shingles?", "Sometimes, if local code allows it and the deck is sound. Many roofers still recommend a full tear-off so they can inspect and repair the decking."),
  ("Which adds more resale value?", "A newer roof of either kind helps a sale. Metal can be a selling point in some markets, but buyers rarely pay back the full extra cost.")],
 "Cost, lifespan, hail, wind and who each suits.",
 ["/roofing-materials/", "/how-long-does-a-roof-last/", "/impact-resistant-shingles/", "/roof-replacement-cost/"]),

("/roof-inspection/", "What Happens During a Roof Inspection? | Bedrock Roof", "What happens during a roof inspection?",
 "What a roofer checks during a roof inspection, how long it takes, what to ask, and what you should get in writing afterward.",
 "Know what a good inspection covers so you can tell a thorough roofer from a rushed sales pitch.",
 """<div class="callout quick"><b>Quick answer:</b> A roof inspection usually takes 30 to 90 minutes for a typical house. A roofer checks the shingles or panels, flashing, vents, gutters, attic and signs of leaks, takes photos, and then tells you whether the roof needs a repair, a replacement or nothing yet. Ask for the photos and a written summary either way.</div>
<h2>What gets checked</h2><ul><li><b>Roof covering:</b> missing, cracked, curling or bruised shingles; granule loss; loose or dented metal panels.</li><li><b>Flashing:</b> around chimneys, skylights, walls and valleys, where most leaks start.</li><li><b>Penetrations:</b> pipe boots, vents and exhaust fans.</li><li><b>Gutters and drainage:</b> clogs, sagging and granules collecting in gutters.</li><li><b>Attic (if accessible):</b> daylight through boards, water stains, mold, ventilation and insulation.</li><li><b>Decking:</b> soft or spongy spots that suggest rot.</li></ul>
<h2>What you should get afterward</h2><ol><li>Photos of any damage, ideally with something for scale.</li><li>A plain explanation: repair, replace, or monitor.</li><li>A written quote that lists materials, scope, permit, cleanup and warranty if work is recommended.</li></ol>
<h2>Questions to ask</h2><ul><li>Can you show me the damage in the photos?</li><li>Is this storm damage, age, or an installation problem?</li><li>What happens if I wait a year?</li><li>Is a repair realistic, or would you replace?</li></ul>
<h2>Red flags</h2><p>Be careful if someone damages the roof during the inspection, won't show you photos, or pushes you to sign a contract or insurance paperwork before you've had time to think. See <a href="/roofing-scams/">roofing scams</a>.</p>
<h2>When to get one</h2><p>After a major hail or wind storm, before buying a home, when your roof is 15+ years old, or any time you see a leak or stain. Commercial roofs should be checked twice a year; see our <a href="/commercial-roof-maintenance/">commercial checklist</a>.</p>""",
 "Roof inspection", "crew2",
 [("Is a roof inspection free?", "Many roofers offer free inspections when you're considering a repair or replacement. A home-sale inspection or a certified report for insurance may cost a fee."),
  ("How long does a roof inspection take?", "Often 30 to 90 minutes for a typical house. Larger or steeper roofs and attic checks take longer."),
  ("Do I need to be home?", "It helps, so the roofer can check the attic and show you photos, but many will inspect the outside without you there."),
  ("Can a drone inspect my roof?", "Yes, some roofers use drones for steep or fragile roofs. A drone can't check the attic or feel for soft decking, so it's not always a full substitute.")],
 "What a roofer checks and what to get in writing.",
 ["/signs-you-need-a-new-roof/", "/hail-damage-roof/", "/choosing-a-roofer/", "/roofing-scams/"]),

("/roof-replacement-permit/", "Do You Need a Permit to Replace a Roof? Cost and Rules (2026) | Bedrock Roof", "Do you need a permit to replace your roof?",
 "Does a roof replacement or repair need a permit? Which jobs usually do, typical permit costs, who pulls it, inspections, commercial roof permits and what happens if you skip it.",
 "In most of the U.S., a full roof replacement needs a permit. Here's how it works and why it matters.",
 """<div class="callout quick"><b>Quick answer:</b> Most cities and counties require a building permit for a full roof replacement, and many also require one for larger repairs. Small repairs like replacing a few shingles often don't need one. Rules are set locally, so check with your city or county building department. A licensed roofer usually pulls the permit and schedules the inspection for you.</div>
<h2>Why the permit matters</h2><ul><li>An inspector checks the work against the building code, including underlayment, nailing, flashing and ventilation.</li><li>Unpermitted work can cause trouble when you sell or when you file an insurance claim.</li><li>Some insurers and lenders ask for proof of a permitted, inspected roof.</li><li>In hurricane-prone areas, a permitted roof may help you qualify for wind-mitigation discounts.</li></ul>
<h2>Who pulls it</h2><p>Usually the roofing contractor. In many places only a licensed contractor (or the owner of a home they live in) can pull one. Be wary if a roofer asks you to pull the permit in your own name; that can make you responsible for code issues. Put "contractor obtains all permits" in the contract.</p>
<h2>What it costs</h2><p>Permit fees vary widely by city and are often based on the job's value. Ask for the fee to be listed on your quote.</p>
<h2>Inspections</h2><p>Some places inspect only at the end. Others also inspect mid-job, for example after the decking or underlayment goes on, especially in high-wind zones. Don't make final payment until the roof passes.</p>
<h2>HOAs</h2><p>If you have an HOA, you may also need its approval for material and color, separate from the city permit.</p>
<h2>Which roof jobs usually need a permit</h2>
<table class="snap"><thead><tr><th>Job</th><th>Permit usually needed?</th><th>Notes</th></tr></thead><tbody>
<tr><td>Full tear-off and replacement</td><td>Yes, almost everywhere</td><td>Inspection of underlayment, flashing and nailing is common.</td></tr>
<tr><td>Roof-over (second layer)</td><td>Yes</td><td>Many codes allow at most two layers; some areas ban overlays.</td></tr>
<tr><td>Replacing decking or structural framing</td><td>Yes</td><td>Structural work often needs plans or an engineer letter.</td></tr>
<tr><td>Large repair (often over 25% of the roof or a set number of squares)</td><td>Often</td><td>Thresholds are local; some coastal codes also require the whole roof be brought up to code.</td></tr>
<tr><td>Small repair (a few shingles, a boot, a flashing patch)</td><td>Usually not</td><td>Still must meet code.</td></tr>
<tr><td>Skylights, solar panels, new vents</td><td>Often</td><td>Solar usually needs its own electrical permit.</td></tr>
<tr><td>Commercial membrane replacement or recover</td><td>Yes</td><td>Energy-code insulation and fire ratings are checked.</td></tr></tbody></table>
<h2>Typical permit costs</h2><p>Residential roof permits commonly run about <b>$100 to $500</b>, and some cities charge a percentage of the job value instead, which can push larger or high-end jobs to $1,000 or more. Commercial roof permits are almost always valuation based and can run into the thousands. The fee is usually a small share of the total <a href="/roof-replacement-cost/">roof replacement cost</a>, so a quote that is much cheaper because it "doesn't need a permit" is a red flag.</p>
<h2>Commercial and multifamily roof permits</h2><p>For businesses, warehouses, churches and apartment buildings, the permit set often includes the membrane system, insulation R-value to meet the energy code, fire classification, wind uplift design and, for tear-offs, a plan for rooftop units and drains. Many cities require a licensed commercial roofing contractor. Owners should keep the permit and final inspection record with the warranty; manufacturers and insurers may ask for both. See <a href="/commercial-roof-replacement-cost/">commercial roof replacement cost</a>.</p>
<h2>What happens if a roof was done without a permit</h2><ul><li>The city can require a retroactive permit, and an inspector may ask to open sections of the roof.</li><li>Fines or double permit fees are common.</li><li>Buyers' inspectors and appraisers often check permit history, which can slow a sale.</li><li>An insurer can question a claim on unpermitted work.</li></ul>
<p>Want a roofer who handles the permit for you? <a href="/get-quotes/">Get free quotes from local roofers</a>, and ask each one to list the permit on the estimate.</p>""",
 "Roof permits", "tearoff",
 [("Do I need a permit to repair my roof?", "Small repairs often don't need one, but larger repairs or replacing a big section might. Your local building department sets the threshold."),
  ("Can I get in trouble for an unpermitted roof?", "You may be asked to get a permit after the fact, open up the work for inspection, or fix code issues, and it can complicate a home sale or insurance claim."),
  ("How do I check if my roofer pulled a permit?", "Many cities have online permit search by address. You can also ask the roofer for the permit number and call the building department."),
  ("Does a roof-over (second layer) need a permit?", "Usually yes, and some places don't allow more than two layers or ban overlays entirely."),
  ("How much is a permit for a new roof?", "Often about $100 to $500 for a house. Some cities base the fee on the job's value, so larger jobs can cost more. The roofer usually includes it in the quote."),
  ("How long does it take to get a roof permit?", "Many cities issue residential roof permits the same day or within a few days, often online. Busy cities, historic districts and commercial jobs can take weeks."),
  ("Does a commercial roof replacement need a permit?", "Yes, in nearly every city. Commercial permits usually review the membrane, insulation for the energy code, fire rating and wind design, and they require a licensed contractor.")],
 "When you need one, what it costs, who pulls it, and why it matters.",
 ["/choosing-a-roofer/", "/roof-replacement-cost/", "/roofing-scams/", "/roof-replacement-process/"]),

("/roof-warranty/", "Roof Warranty Explained: What Is Covered and for How Long | Bedrock Roof", "Roof warranties explained",
 "How roof warranties work: manufacturer vs workmanship coverage, typical lengths, prorating, enhanced and commercial NDL warranties, what voids them, how to file a claim.",
 "Two different warranties cover a new roof. Here's what each one does and how to protect both.",
 """<div class="callout quick"><b>Quick answer:</b> A new roof usually has two warranties. The <b>manufacturer warranty</b> covers defects in the shingles or other materials. The <b>workmanship warranty</b> comes from your roofer and covers installation mistakes, which cause most early roof problems. Get the workmanship warranty in writing, ask how many years it lasts, and keep your invoice and product details.</div>
<h2>Manufacturer warranty</h2><p>Covers defective materials. Many shingle warranties are prorated after an initial period, so coverage shrinks over time. Some manufacturers offer enhanced warranties, which can include some labor coverage, when a roof is installed by a credentialed contractor using a full system of their components. Read what's actually covered; "lifetime" often has conditions.</p>
<h2>Workmanship warranty</h2><p>Covers installation errors such as poor flashing, wrong nailing or bad ventilation. Length varies a lot between roofers. It's only worth something if the company is still in business, so ask how long they've operated locally.</p>
<h2>What can void a warranty</h2><ul><li>Installing shingles in a way the manufacturer doesn't allow.</li><li>Poor attic ventilation.</li><li>Later work by another contractor on the same area.</li><li>Not registering the warranty when registration is required.</li></ul>
<h2>Questions to ask before signing</h2><ol><li>How long is your workmanship warranty, and is it in the contract?</li><li>Which manufacturer warranty will this roof get, and will you register it?</li><li>Is the warranty transferable if I sell?</li><li>What do I need to do to keep it valid?</li></ol>
<h2>Roof warranty types at a glance</h2>
<table class="snap"><thead><tr><th>Warranty</th><th>Who gives it</th><th>Typical length</th><th>Covers</th></tr></thead><tbody>
<tr><td>Standard shingle warranty</td><td>Manufacturer</td><td>25 years to "limited lifetime", prorated after about 10 years</td><td>Material defects; labor only in the early years, if at all</td></tr>
<tr><td>Enhanced system warranty</td><td>Manufacturer, through a certified roofer</td><td>Up to 50 years on materials, often 10 to 25 years on workmanship</td><td>Materials plus some installation errors, when the full system is used and registered</td></tr>
<tr><td>Workmanship warranty</td><td>Your roofer</td><td>1 to 10 years is common; some offer lifetime</td><td>Installation mistakes such as flashing and nailing</td></tr>
<tr><td>Commercial NDL warranty</td><td>Membrane manufacturer</td><td>10 to 30 years</td><td>Leak repairs from materials or workmanship with no dollar limit</td></tr>
<tr><td>Wind and algae warranties</td><td>Manufacturer</td><td>Wind ratings often 110 to 130+ mph; algae 10 to 25 years</td><td>Blow-offs within the rated speed; staining from algae</td></tr></tbody></table>
<p class="small">Exact terms vary by brand and product line. Always read the actual warranty document for the shingles or membrane on your quote.</p>
<h2>What prorated means, with an example</h2><p>A prorated warranty pays less as the roof ages. Say a shingle defect shows up in year 15 on a roof whose materials cost $8,000, and the warranty pays full value for the first 10 years, then drops by a set amount each year. By year 15 it might pay only a fraction of the material cost, and usually not the labor to tear off and reinstall. That's why the length of the full-coverage period matters more than the word "lifetime".</p>
<h2>Commercial roof warranties</h2><p>Business owners usually choose between a material-only warranty and a <b>no dollar limit (NDL)</b> warranty, where the manufacturer inspects the finished roof and covers leak repairs regardless of cost. NDL warranties require a certified installer, a final inspection and often a fee, and they come with maintenance rules: keep drains clear, limit foot traffic, and log inspections. See <a href="/commercial-roof-warranty/">commercial roof warranties</a>.</p>
<h2>How to file a warranty claim</h2><ol><li>Call the roofer first for any leak in the first years; most early problems are workmanship.</li><li>Take dated photos and note when the problem started.</li><li>Find the invoice, product name and warranty registration number.</li><li>For a material defect, contact the manufacturer; they may send an inspector or ask for a sample shingle.</li><li>Don't let another contractor repair the area before the claim is reviewed, as that can void coverage.</li></ol>
<p>Comparing quotes? <a href="/get-quotes/">Get free quotes from local roofers</a> and ask each one which warranty comes with the roof.</p>""",
 "Roof warranties", "shingles",
 [("What does a lifetime roof warranty mean?", "Usually that the manufacturer covers material defects for as long as you own the home, often prorated after the first years. It rarely covers labor or storm damage unless stated."),
  ("Does a roof warranty cover storm damage?", "Generally no. Storm damage is usually a homeowner's insurance matter. Some shingles have separate wind ratings or limited wind warranties."),
  ("Is a roof warranty transferable?", "Many manufacturer warranties can transfer once, sometimes with a notice or fee. Check the terms, as this can help when you sell."),
  ("Who do I call with a warranty problem?", "Start with your roofer for leaks or installation issues. For a suspected material defect, the manufacturer will usually want photos, the product details and proof of purchase."),
  ("How long should a roofer's workmanship warranty be?", "Many reputable roofers offer 2 to 10 years, and roofers certified by a manufacturer can often add longer workmanship coverage backed by that manufacturer. Less than a year is a warning sign."),
  ("Does a roof warranty cover leaks?", "A workmanship warranty covers leaks caused by installation errors. A manufacturer warranty covers leaks only when a material defect caused them. Leaks from storms, falling trees or lack of maintenance are not covered."),
  ("What is an NDL roof warranty?", "A commercial warranty where the manufacturer pays for leak repairs caused by materials or installation with no dollar limit for the warranty term, usually 10 to 30 years.")],
 "Coverage types, typical lengths, what voids them and how to claim.",
 ["/choosing-a-roofer/", "/roofing-materials/", "/how-long-does-a-roof-last/", "/roof-replacement-process/"]),

("/best-time-to-replace-roof/", "Best Time of Year to Replace a Roof | Bedrock Roof", "When is the best time of year to replace a roof?",
 "The best season to replace a roof by climate, how weather affects shingles and scheduling, and why waiting for spring can backfire.",
 "Weather, demand and your region all affect when a roof replacement goes smoothest.",
 """<div class="callout quick"><b>Quick answer:</b> Late spring through early fall is the most common roofing season in most of the U.S., with fall often the sweet spot: mild temperatures help shingles seal, and storms are less frequent in many areas. Roofers can install year-round in warm southern climates. If your roof is leaking or storm-damaged, don't wait for the "best" season; a temporary fix or replacement now usually costs less than water damage later.</div>
<h2>By season</h2><ul><li><b>Spring:</b> good weather in many places, but rain can cause delays and spring hail can create a backlog.</li><li><b>Summer:</b> long days and dry weather in much of the country; very high heat can make shingles easier to scuff and is hard on crews.</li><li><b>Fall:</b> often ideal. Moderate temperatures help self-sealing shingle strips bond before winter.</li><li><b>Winter:</b> possible in mild climates. In cold regions, crews may limit work, and shingles may need hand-sealing.</li></ul>
<h2>By region</h2><ul><li><b>Gulf and Atlantic coasts:</b> try to finish before peak hurricane season (August to October).</li><li><b>Hail belt (Texas to the Dakotas, Colorado):</b> demand spikes after spring and summer hail; booking early helps.</li><li><b>Northern states:</b> fall is popular because of winter; book early.</li><li><b>Desert Southwest:</b> spring and fall avoid the hottest months.</li></ul>
<h2>Scheduling tips</h2><ol><li>Get quotes a month or two before you want the work.</li><li>Ask about the roofer's backlog and weather-delay policy.</li><li>Don't sign with a door-knocker just because a storm just passed. See <a href="/roofing-scams/">roofing scams</a>.</li></ol>""",
 "Best time to replace", "crew3",
 [("Can a roof be replaced in winter?", "Yes in many places. Roofers watch the temperature and may hand-seal shingles in cold weather. In snowy regions, winter jobs are less common."),
  ("Is it cheaper to replace a roof in the off-season?", "Sometimes. Some roofers have more scheduling flexibility in slower months, but material prices don't drop much by season."),
  ("How far ahead should I book a roofer?", "Several weeks is common, and longer after a big regional storm. Getting quotes early gives you time to compare."),
  ("Should I wait to replace a leaking roof?", "No. Get the leak stopped now, even with a temporary repair, to prevent damage inside the house.")],
 "Season by season and region by region.",
 ["/signs-you-need-a-new-roof/", "/roof-replacement-process/", "/roof-replacement-cost/", "/storm-damage/"]),

("/roof-replacement-process/", "Roof Replacement Process Step by Step: Timeline and Checklist | Bedrock Roof", "Roof replacement process: what to expect, step by step",
 "The roof replacement process step by step: quotes, contract and permit, tear-off, decking, underlayment, new roof, cleanup and final inspection, with a timeline and prep checklist.",
 "From the dumpster arriving to the final walkthrough, here's how a typical roof replacement goes.",
 """<div class="callout quick"><b>Quick answer:</b> Most roof replacements on a typical single-family home take one to three days once work starts. The crew tears off the old roof, repairs damaged decking, installs underlayment, flashing and the new roof covering, then cleans up with magnets for nails. Larger, steeper or more complex roofs, and metal, tile or slate, can take longer.</div>
<h2>Before the job</h2><ul><li>Sign a written contract with the scope, materials, price, payment schedule, permit and warranty.</li><li>Confirm the permit and the start date.</li><li>Move cars, patio furniture and grills away from the house.</li><li>Take down wall hangings on top-floor walls; hammering can shake them.</li><li>Cover items in the attic to catch dust.</li><li>Plan for pets and kids; it's loud.</li></ul>
<h2>Day by day</h2><ol><li><b>Setup:</b> dumpster or trailer, tarps over plants and siding.</li><li><b>Tear-off:</b> old shingles and underlayment come off down to the decking.</li><li><b>Decking:</b> rotted or soft boards are replaced. Contracts often price this per sheet, so ask in advance.</li><li><b>Underlayment and ice/water shield</b> in valleys, eaves and around penetrations, as code requires.</li><li><b>Flashing, drip edge and vents.</b></li><li><b>New roof covering.</b></li><li><b>Ridge cap and final details.</b></li><li><b>Cleanup:</b> magnetic sweep for nails, debris hauled away.</li></ol>
<h2>The full timeline, from first call to final inspection</h2>
<table class="snap"><thead><tr><th>Stage</th><th>Typical time</th><th>What happens</th></tr></thead><tbody>
<tr><td>Inspection and quotes</td><td>1 to 2 weeks</td><td>Two or three roofers measure the roof and send written estimates. See <a href="/roofing-estimate/">how to compare estimates</a>.</td></tr>
<tr><td>Contract and financing</td><td>a few days</td><td>Scope, materials, price, payment schedule and warranty in writing. Insurance claims add the adjuster visit. See <a href="/roof-insurance-claim/">roof insurance claims</a>.</td></tr>
<tr><td>Permit and materials</td><td>1 to 4 weeks</td><td>The roofer pulls the permit and orders shingles or membrane. Busy storm seasons stretch this. See <a href="/roof-replacement-permit/">roof permits</a>.</td></tr>
<tr><td>Installation</td><td>1 to 3 days (homes)</td><td>Tear-off, decking repair, underlayment, flashing, new roof, cleanup.</td></tr>
<tr><td>Final inspection and paperwork</td><td>a few days to 2 weeks</td><td>City inspection where required, final walkthrough, warranty registration, final payment.</td></tr></tbody></table>
<p class="small">Most homeowners go from first quote to finished roof in about 3 to 8 weeks. Emergency jobs can move faster; tile, slate and metal roofs and big commercial jobs take longer.</p>
<h2>Prep checklist for the week before</h2><ul><li>Clear the driveway for the dumpster and the delivery truck.</li><li>Mark sprinkler heads, septic lids and anything fragile near the walls.</li><li>Ask whether the crew needs an outdoor outlet and access to the attic.</li><li>Tell close neighbors; nails and noise travel.</li><li>Unplug and protect anything stored directly under the roof deck in the attic.</li><li>Confirm who to call on the day if the crew finds a problem.</li></ul>
<h2>What usually adds time or cost</h2><ul><li><b>Rotten decking:</b> often priced per sheet in the contract; about $2 to $5 per square foot installed, or roughly $64 to $160 per 4x8 sheet. See <a href="/roof-decking-replacement/">roof decking replacement</a>.</li><li><b>Extra layers:</b> removing two or more old layers takes longer and costs more to dispose of.</li><li><b>Steep or complex roofs:</b> more safety setup, valleys and flashing work.</li><li><b>Weather:</b> crews won't tear off ahead of rain; a reputable roofer keeps tarps on site.</li><li><b>Code upgrades:</b> drip edge, ice and water shield or ventilation required by the current local code.</li></ul>
<p>See what these do to the price in our <a href="/roof-replacement-cost/">roof replacement cost guide</a> or get a ballpark with the <a href="/roof-cost-calculator/">roof cost calculator</a>.</p>
<h2>How a commercial or flat roof replacement differs</h2><p>Low-slope roofs on businesses and apartment buildings usually start with a core cut and moisture survey to see whether the old roof can be recovered or must be torn off. Work is scheduled around tenants and rooftop units, insulation is replaced to energy-code R-values, and the new TPO, EPDM, PVC or modified bitumen membrane is fastened or adhered in sections so the building stays watertight each night. Large jobs run weeks, not days. See <a href="/commercial-roof-replacement-cost/">commercial roof replacement cost</a> and <a href="/flat-roof-types/">flat roof types</a>.</p>
<h2>Final walkthrough</h2><p>Walk the property with the crew lead. Ask for photos of the decking and underlayment stages, check gutters and the yard for nails, confirm the permit passed inspection, and get warranty paperwork before final payment. See <a href="/roof-warranty/">roof warranties</a>.</p>
<p>Ready to start the process? <a href="/get-quotes/">Get a free roof replacement quote</a> from a local roofer.</p>""",
 "Replacement process", "crew1",
 [("How long does a roof replacement take?", "One to three days of work is typical for an average single-family home with asphalt shingles. Weather, roof size, steepness and material can extend that."),
  ("Do I need to be home during a roof replacement?", "Not usually, but be reachable in case the crew finds rotten decking or needs a decision."),
  ("What if they find rotten wood?", "The roofer replaces damaged decking, usually at a price per sheet agreed in the contract. Ask to see photos."),
  ("Will my gutters be removed?", "Usually not, though some may be loosened to install drip edge. Ask whether gutter work is included."),
  ("How long does the whole roof replacement process take from start to finish?", "About 3 to 8 weeks from first quote to finished roof is common for a home: a week or two for quotes, a few days for the contract, one to four weeks for the permit and materials, then one to three days of work and a final inspection."),
  ("Can a roof be replaced in the rain or in winter?", "Crews avoid tearing off in rain and will dry-in or tarp the roof if weather moves in. Winter replacements are common in milder climates; in cold areas, asphalt shingles need a minimum temperature to seal properly, so ask your roofer how they handle cold-weather installs."),
  ("Do I need a permit to replace my roof?", "Most cities and counties require a permit for a full roof replacement, and the roofer usually pulls it. Ask to see the permit before work starts and confirm it passes final inspection."),
  ("What should be in the roof replacement contract?", "The scope (tear-off or overlay), materials by brand and line, decking price per sheet, permit, cleanup, start date, payment schedule, and both the manufacturer and workmanship warranties.")],
 "Prep, timeline, day-by-day steps and the final walkthrough.",
 ["/roof-replacement-permit/", "/roof-warranty/", "/choosing-a-roofer/", "/roof-replacement-cost/"]),
("/roofing-estimate/", "How to Read and Compare Roofing Estimates | Bedrock Roof", "How to read and compare roofing estimates",
 "What a good roofing estimate should include, line by line, how to compare quotes fairly, and the red flags that mean you should keep looking.",
 "Two quotes for the same roof can look very different. Here's how to compare them fairly.",
 """<div class="callout quick"><b>Quick answer:</b> A good roofing estimate is written and itemized. It names the shingle or panel brand and product line, says whether the old roof is torn off, lists underlayment, ice and water shield, flashing, drip edge and ventilation, explains how rotten decking is priced, and includes the permit, cleanup, warranty and payment schedule. Compare quotes on the same scope, not just the bottom line.</div>
<h2>What should be on the estimate</h2><ul><li><b>Company details:</b> legal name, address, phone, and license number where your state licenses roofers.</li><li><b>Roof size</b> in squares (1 square = 100 sq ft) and the waste factor.</li><li><b>Tear-off:</b> how many layers are removed, and disposal.</li><li><b>Decking:</b> price per sheet for replacing rotten wood.</li><li><b>Underlayment</b> type, and <b>ice and water shield</b> locations.</li><li><b>Flashing:</b> new or reused at chimneys, walls and skylights.</li><li><b>Ventilation:</b> ridge vents, intake vents, any changes.</li><li><b>Roof covering:</b> brand, product line and color.</li><li><b>Permit, cleanup, warranty</b> and <b>payment schedule</b>.</li></ul>
<h2>How to compare quotes fairly</h2><ol><li>Put the quotes side by side and check each line above.</li><li>Ask the lower bidder what's missing, and the higher bidder what's extra.</li><li>Check that the same product line is quoted. "Architectural shingles" can mean very different products.</li><li>Compare workmanship warranty length, not just the manufacturer's.</li></ol>
<h2>Red flags</h2><ul><li>A one-line quote ("new roof: $X") with no detail.</li><li>A large cash deposit before materials arrive.</li><li>Pressure to sign today or "this price expires tonight."</li><li>An offer to cover or "waive" your insurance deductible, which is illegal in some states.</li></ul>
<p>More: <a href="/roof-replacement-cost/">roof replacement cost</a> and <a href="/roofing-scams/">roofing scams</a>.</p>""",
 "Roofing estimates", "tearoff",
 [("How many roofing quotes should I get?", "For a full replacement, two or three written quotes is a common rule of thumb. For a small repair, one trusted roofer may be enough."),
  ("Why are roofing quotes so different?", "Different products, scope (tear-off, decking, flashing, ventilation), labor costs, overhead and warranty length. Line up the scope first."),
  ("What is a roofing square?", "A square is 100 square feet of roof surface. A roof is measured in squares, plus extra for waste on cuts, hips and valleys."),
  ("How much deposit is normal for a roof?", "It varies, and some states cap deposits on home improvement work. Be cautious about paying a large share before materials are delivered.")],
 "What a good quote includes and how to compare.",
 ["/roof-replacement-cost/", "/choosing-a-roofer/", "/roofing-scams/", "/roof-warranty/"]),

("/ice-dams/", "Ice Dams on Your Roof: Causes, Damage and Prevention | Bedrock Roof", "Ice dams: what causes them and how to prevent them",
 "Why ice dams form on roofs, the damage they cause, safe ways to deal with one now, and the long-term fixes: insulation, ventilation and ice and water shield.",
 "If you see a thick ridge of ice and icicles at the edge of your roof, here's what's happening and what to do.",
 """<div class="callout quick"><b>Quick answer:</b> Ice dams form when heat escaping from the house melts snow on the upper roof, and the meltwater refreezes at the colder roof edge. Water then backs up under the shingles and can leak into ceilings and walls. The long-term fix is to keep the roof deck cold with better attic air sealing, insulation and ventilation, plus ice and water shield along the eaves when the roof is replaced.</div>
<h2>Signs of an ice dam</h2><ul><li>A thick ridge of ice along the eaves and heavy icicles.</li><li>Water stains or dripping on ceilings or exterior walls during a thaw.</li><li>Ice forming inside the soffits or gutters.</li></ul>
<h2>What to do now (safely)</h2>
<ol><li><b>Stay off the roof and off ladders.</b> Don't chip at the ice. It is dangerous and it breaks shingles.</li>
<li><b>Rake the snow off the lower roof from the ground.</b> No snow means no new meltwater. Leave 2 or 3 inches so the rake doesn't scrape the shingles, and keep a metal rake away from the power line. <span class="src">Source: <a href="https://www.maine.gov/mema/hazards/natural-hazards/severe-winter-storms/roof-snow-removal" rel="nofollow noopener">Maine Emergency Management Agency, citing IBHS</a>.</span></li>
<li><b>Catch the water inside.</b> Move furniture, put down buckets and photograph everything with the date.</li>
<li><b>Water coming in?</b> A steam crew can cut channels through the ice so the trapped water drains. This is a short-term fix, and the channels can freeze shut within days.</li>
<li><b>Dry wet areas right away</b> to prevent mold. Wait until the ceiling and walls are dry before you patch or paint. <span class="src">Source: <a href="https://extension.umn.edu/protecting-home-rain-and-ice/dealing-and-preventing-ice-dams" rel="nofollow noopener">University of Minnesota Extension</a>.</span></li></ol>
<h2>What does ice dam removal cost?</h2>
<p>Angi puts the national average at <b>$1,200</b> in 2026, with most jobs between $650 and $2,400. Crews usually charge by the hour with a two-hour minimum, so ask about the minimum before they drive out.</p>
<table><thead><tr><th>Method</th><th>Typical total</th><th>What to know</th></tr></thead><tbody>
<tr><td>Steam</td><td>$800 to $2,400</td><td>Gentlest on shingles; about $400 to $600 an hour</td></tr>
<tr><td>Chipping by hand</td><td>$800 to $1,800</td><td>Easy to break cold, brittle shingles</td></tr>
<tr><td>Pressure washer</td><td>$400 to $2,000</td><td>Can strip granules and push water under shingles</td></tr>
<tr><td>Salt or melt tablets</td><td>$200 to $400</td><td>Small dams only; runoff can harm plants and metal</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://angi.com/articles/ice-dam-removal-cost.htm" rel="nofollow noopener">Angi, October 2026</a>; <a href="https://homeguide.com/costs/ice-dam-removal-cost" rel="nofollow noopener">HomeGuide</a> (hourly rate).</span></p>
<p>If you pay for steam every winter, get a price for sealing the attic too. That works on the cause.</p>
<h2>How to stop ice dams for good</h2>
<p>An ice dam needs a roof that is above 32&deg;F up high and below 32&deg;F at the edge. The heat nearly always comes from inside the house. Work in this order:</p>
<ol><li><b>Seal the air leaks first.</b> Warm air leaking into the attic is the main heat source in many homes. Check around light fixtures, pipes, the chimney and the attic hatch. An energy contractor can find leaks with a blower door test and an infrared camera. <span class="src">Source: <a href="https://extension.umn.edu/protecting-home-rain-and-ice/dealing-and-preventing-ice-dams" rel="nofollow noopener">University of Minnesota Extension</a>.</span></li>
<li><b>Then add insulation.</b> See the levels below.</li>
<li><b>Keep the vents open.</b> Air should move from the soffits to the ridge, and insulation shouldn't block the soffits. See <a href="/roof-ventilation/">roof ventilation</a>.</li>
<li><b>Add ice and water shield</b> at the eaves when you replace the roof. It doesn't stop the ice, but it helps stop the leak.</li></ol>
<h3>How much attic insulation do you need?</h3>
<table><thead><tr><th>Where you live</th><th>Bare attic</th><th>Attic that already has 3 to 4 inches</th></tr></thead><tbody>
<tr><td>Zone 4 and colder (Delaware and Maryland north through New England, and the upper Midwest)</td><td>R-60</td><td>Add R-49</td></tr>
<tr><td>Zones 2 and 3 (most of the South)</td><td>R-49</td><td>Add R-38</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://www.energystar.gov/saveathome/seal_insulate/identify-problems-you-want-fix/diy-checks-inspections/insulation-r-values" rel="nofollow noopener">ENERGY STAR</a>.</span> Older guides mention a federal tax credit for insulation and air sealing. It ended with work done by December 31, 2025, so don't count on it now. <span class="src">Source: <a href="https://www.irs.gov/credits-deductions/energy-efficient-home-improvement-credit" rel="nofollow noopener">IRS</a>.</span> Ask your electric or gas company about rebates.</p>
<h2>Is ice and water shield required by code?</h2>
<p>In places with a history of ice at the eaves, the model home code calls for an ice barrier from the roof edge to at least <b>24 inches inside the exterior wall line</b>. On roofs of 8:12 or steeper it must also run at least 36 inches up the slope. The measurement starts at the wall, not the gutter, so a house with deep overhangs often needs two rows. Detached garages and sheds without heated space are exempt.</p>
<ul><li><b>Massachusetts:</b> uses that rule for one- and two-family homes and townhouses. <span class="src">Source: <a href="https://www.mass.gov/doc/frequently-asked-question-faq-on-ice-barrier-requirements/download" rel="nofollow noopener">Massachusetts ice barrier FAQ</a>.</span></li>
<li><b>New Jersey:</b> a state bulletin (last revised in 2015) names only <b>Sussex County</b> as cold enough for the requirement. In other counties, don't assume it is included. If you want it, make sure the quote lists it. <span class="src">Source: <a href="https://www.nj.gov/dca/codes/publications/pdf_bulletins/b_07_3.pdf" rel="nofollow noopener">NJ DCA Bulletin 07-3</a>.</span></li>
<li><b>Everywhere else:</b> your town's building office sets it. Ask when you pull the <a href="/roof-replacement-permit/">roof permit</a>.</li></ul>
<h2>Do heat cables work?</h2>
<p>They melt channels so water can drain, but they don't fix the heat loss. Expect about $5 to $15 a foot installed, or $500 to $2,000 for most homes. Running them costs money too: 100 feet at 9 watts a foot uses about 648 kWh in a month of round-the-clock use, or about $130 at 20 cents per kWh. <span class="src">Source: <a href="https://homeguide.com/costs/roof-heating-cable-cost" rel="nofollow noopener">HomeGuide, heating cable</a>; <a href="https://holycross.com/heat-tape-basics" rel="nofollow noopener">Holy Cross Energy</a>.</span></p>
<h2>Will insurance pay?</h2>
<p>Often for the damage, less often for the ice. Connecticut's Insurance Department says damage caused by an ice dam is generally covered, but many policies don't pay to remove the dam. <span class="src">Source: <a href="https://portal.ct.gov/cid/searchable-archive/natural-catastrophe-information/winter-damage-tips-for-making-insurance-claims" rel="nofollow noopener">Connecticut Insurance Department</a>.</span> Call your agent before you hire a steam crew, keep the receipts, and see <a href="/roof-leak-insurance/">does insurance cover a roof leak</a>. Leaking now? Start with <a href="/roof-leak/">what to do about a roof leak</a>.</p>""",
 "Ice dams", "roofsky",
 [("Does homeowners insurance cover ice dam damage?", "Generally the damage, yes. Connecticut's Insurance Department says interior or exterior damage from an ice dam is generally covered, but many policies won't pay to remove the ice. Check your policy and call your agent."),
  ("How much does it cost to remove an ice dam?", "About $1,200 on average in 2026, with most jobs from $650 to $2,400. Steam is the gentlest method and usually costs $800 to $2,400."),
  ("Do gutters cause ice dams?", "Not by themselves. Clogged gutters can make the ice buildup worse, but the main cause is heat from the house melting snow higher on the roof."),
  ("Is ice and water shield required in New Jersey?", "A state bulletin limits the requirement to Sussex County, the only county it names as cold enough. Elsewhere, check with your town and ask for it in writing if you want it."),
  ("Will a new roof stop ice dams?", "A new roof with ice and water shield at the eaves limits leaks, but ice dams can still form unless attic insulation and ventilation are fixed.")],
 "Causes, safe removal and long-term fixes.",
 ["/roof-leak/", "/roof-ventilation/", "/signs-you-need-a-new-roof/", "/roof-insurance-claim/"]),

("/roof-ventilation/", "Roof and Attic Ventilation Explained | Bedrock Roof", "Roof and attic ventilation explained",
 "Why attic ventilation matters, how intake and exhaust vents work together, signs of poor ventilation and what to ask your roofer during a replacement.",
 "Ventilation is easy to overlook, but it affects shingle life, ice dams, moisture and comfort.",
 """<div class="callout quick"><b>Quick answer:</b> Most roofs over an attic need balanced ventilation: cool air comes in low at the soffits (intake) and warm, moist air leaves high at the ridge (exhaust). Poor ventilation can trap heat and moisture, shorten shingle life, cause mold and contribute to ice dams. Shingle manufacturers commonly require proper ventilation for full warranty coverage, so ask your roofer to check it during any replacement.</div>
<h2>Intake and exhaust</h2><ul><li><b>Intake:</b> soffit vents or edge vents near the eaves.</li><li><b>Exhaust:</b> ridge vents, box (static) vents, or powered fans near the top.</li><li>Mixing different exhaust types on the same attic can short-circuit airflow; roofers usually pick one.</li></ul>
<h2>Signs of poor ventilation</h2><ul><li>Very hot attic in summer, high cooling bills.</li><li>Frost or condensation on the underside of the roof deck in winter.</li><li>Mold, musty smell or rusty nails in the attic.</li><li>Ice dams in winter.</li><li>Shingles aging faster on one section of roof.</li></ul>
<h2>What to ask during a replacement</h2><ol><li>Is my current ventilation adequate for the attic size?</li><li>Are the soffit vents blocked by insulation?</li><li>What exhaust will you install, and will it meet the shingle maker's requirements?</li></ol>
<p>Note: some homes use an unvented ("conditioned") attic with insulation under the roof deck. That's a different design, so don't add vents without professional advice.</p>""",
 "Roof ventilation", "home3",
 [("How much attic ventilation do I need?", "A common rule in building codes is 1 square foot of net free vent area per 150 square feet of attic floor, or 1 per 300 in some cases with balanced intake and exhaust. Your roofer or local code will confirm."),
  ("Are ridge vents better than box vents?", "Ridge vents spread exhaust evenly along the peak and are common on new roofs. Box vents work too. The key is balance with intake at the eaves."),
  ("Can too much ventilation be a problem?", "Mixing exhaust types or having too little intake can pull air the wrong way, including weather. Balance matters more than quantity."),
  ("Does ventilation affect my shingle warranty?", "Often yes. Many shingle manufacturers require adequate ventilation for full warranty coverage.")],
 "Intake, exhaust and signs of trouble.",
 ["/ice-dams/", "/how-long-does-a-roof-last/", "/roof-warranty/", "/roof-inspection/"]),

("/roof-financing/", "Roof Financing Options for Homeowners | Bedrock Roof", "How to pay for a new roof: financing options",
 "Ways homeowners pay for a roof replacement: savings, insurance, contractor financing, personal loans, home equity, and local assistance programs, with pros and cons.",
 "A new roof is a big expense. Here are the common ways homeowners pay for one, and what to watch out for.",
 """<div class="callout quick"><b>Quick answer:</b> Homeowners usually pay for a new roof with savings, an insurance claim (if the damage is from a covered event like hail or wind), contractor-arranged financing, a personal loan, or a home equity loan or line of credit. Compare the total cost of borrowing, not just the monthly payment, and be careful with "0% interest" offers that charge deferred interest if not paid off in time.</div>
<h2>Common options</h2>
<table><thead><tr><th>Option</th><th>Good for</th><th>Watch out for</th></tr></thead><tbody>
<tr><td>Insurance claim</td><td>Sudden storm or hail damage</td><td>Deductible; age or wear isn't covered</td></tr>
<tr><td>Contractor financing</td><td>Convenience; promo rates</td><td>Deferred interest; fees; high rates after promo</td></tr>
<tr><td>Personal loan</td><td>No home collateral</td><td>Higher rates for weaker credit</td></tr>
<tr><td>Home equity loan / HELOC</td><td>Lower rates for homeowners with equity</td><td>Your home secures the loan; closing costs</td></tr>
<tr><td>Credit card</td><td>Small repairs</td><td>High interest if not paid quickly</td></tr></tbody></table>
<h2>Assistance programs</h2><p>Some homeowners qualify for help. Low-income and older homeowners can ask their local housing agency, Area Agency on Aging, or USDA Rural Development (for rural homes) about repair grants or loans. Some states also offer grants to strengthen roofs against hurricanes.</p>
<h2>Tips</h2><ol><li>Get your quotes first, then compare financing separately.</li><li>Read the fine print on any promotional rate.</li><li>Never sign financing paperwork you don't understand on the spot.</li></ol>
<p>More: <a href="/insurance-roof-replacement/">does insurance cover roof replacement?</a></p>""",
 "Roof financing", "couple",
 [("Can I finance a new roof with bad credit?", "Possibly, through some contractor programs or lenders that work with lower credit scores, but expect higher rates. Compare total cost carefully."),
  ("Is a home equity loan a good way to pay for a roof?", "It often has lower rates than unsecured loans, but your home is collateral. It suits homeowners with equity and steady income."),
  ("Are there grants for roof replacement?", "Some local, state and federal programs help eligible homeowners, often based on income, age, disability or rural location. Availability varies by area."),
  ("Does insurance pay for an old roof?", "Insurance generally pays for sudden damage from covered events, not wear and age. Older roofs may be paid at actual cash value.")],
 "Insurance, loans, contractor financing and grants.",
 ["/roof-replacement-cost/", "/insurance-roof-replacement/", "/roofing-estimate/", "/roof-repair-or-replace/"]),
("/architectural-vs-3-tab-shingles/", "Architectural vs 3-Tab Shingles: Differences | Bedrock Roof", "Architectural vs. 3-tab shingles: what's the difference?",
 "Architectural (dimensional) shingles vs 3-tab shingles: look, thickness, wind rating, lifespan, cost and why most new roofs now use architectural.",
 "The two main types of asphalt shingles, and why most roofers now quote architectural.",
 """<div class="callout quick"><b>Quick answer:</b> 3-tab shingles are thin, flat, single-layer shingles with a uniform look. Architectural (also called dimensional or laminated) shingles are made of two or more bonded layers, so they're thicker, have a textured look, usually carry higher wind ratings and longer warranties, and cost somewhat more. Most new residential roofs in the U.S. now use architectural shingles, and some manufacturers have reduced or discontinued 3-tab lines.</div>
<h2>Side-by-side</h2><table><thead><tr><th></th><th>3-tab</th><th>Architectural</th></tr></thead><tbody>
<tr><td>Construction</td><td>Single layer</td><td>Two or more laminated layers</td></tr>
<tr><td>Look</td><td>Flat, uniform rows</td><td>Dimensional, shadowed, can mimic wood shake or slate</td></tr>
<tr><td>Weight</td><td>Lighter</td><td>Heavier</td></tr>
<tr><td>Wind rating</td><td>Often lower</td><td>Often higher</td></tr>
<tr><td>Typical life</td><td>Shorter</td><td>Longer</td></tr>
<tr><td>Price</td><td>Lowest</td><td>Somewhat higher</td></tr></tbody></table>
<h2>When 3-tab still makes sense</h2><ul><li>Repairing an existing 3-tab roof so patches match.</li><li>Sheds, garages or rentals where the lowest price matters most.</li></ul>
<h2>Beyond architectural</h2><p>"Designer" or luxury shingles are heavier still and mimic slate or shake. Class 4 impact-resistant versions are available in many architectural lines. See <a href="/impact-resistant-shingles/">Class 4 shingles</a> and <a href="/roofing-materials/">all roofing materials</a>.</p>""",
 "Shingle types", "shingles",
 [("Are architectural shingles worth the extra cost?", "For most homeowners, yes: better wind resistance, a longer warranty and better curb appeal for a modest price difference on a full roof."),
  ("Can you mix 3-tab and architectural shingles?", "On separate roof sections, sometimes, but they look different side by side. For repairs, roofers try to match the existing type."),
  ("How can I tell which shingles I have?", "3-tab shingles show evenly spaced cutouts and a flat look. Architectural shingles look layered and uneven, with no regular tabs."),
  ("Do architectural shingles need special installation?", "They follow the manufacturer's nailing pattern like any shingle; the key is a crew that installs to spec so the warranty applies.")],
 "Look, wind rating, lifespan and cost.",
 ["/roofing-materials/", "/metal-roof-vs-shingles/", "/impact-resistant-shingles/", "/how-long-does-a-roof-last/"]),

("/wind-mitigation-inspection/", "Wind Mitigation Inspection: Lower Your Insurance | Bedrock Roof", "Wind mitigation inspections: how they can lower your insurance",
 "What a wind mitigation inspection is, what the inspector checks (roof deck, roof-to-wall connections, shape, openings), and how it can reduce home insurance premiums.",
 "Florida replaced its inspection form on April 1, 2026. Here's what each question asks, what a new roof can change, and what to have ready.",
 f"""<div class="callout quick"><b>Quick answer:</b> A wind mitigation inspection records how your roof and openings are built to resist wind, so your insurer can apply its windstorm discounts. Florida uses one state form, <b>OIR-B1-1802</b>. Inspections done on or after <b>April 1, 2026</b> must use the new version (Rev. 04/26), and a report is good for up to <b>five years</b> if nothing important changes. {_wsrc(W_OIR, W_CIT)}</div>
<h2 id="new-form">What changed on April 1, 2026</h2>
<ul><li><b>FORTIFIED certificates count.</b> A FORTIFIED Home Roof, Silver or Gold certificate can now stand as proof for several questions.</li>
<li><b>Region is based on design wind speed:</b> the High-Velocity Hurricane Zone (Miami-Dade and Broward), then 140 mph and up, 130 to 139 mph, and under 130 mph.</li>
<li><b>Roof slope is recorded</b> as 6:12 and steeper, or lower than 6:12.</li>
<li><b>Tested strength can count for roof-to-wall connectors,</b> which helps retrofits that don't wrap over the truss.</li>
<li><b>Credits did not change.</b> Citizens told its agents the new form doesn't affect the credits available.</li></ul>
<p>Have an older report? Citizens still accepts the 2012 version if it was completed within the five years before April 1, 2026 and the house hasn't changed. Other insurers can tell you their own rule. {_wsrc(W_CIT, W_FORM)}</p>
<h2 id="checklist">What the inspector checks, and what a new roof can change</h2>
<table><thead><tr><th>Question on the form</th><th>What scores better</th><th>Can a reroof change it?</th></tr></thead><tbody>
<tr><td>Roof covering</td><td>A product with Florida or Miami-Dade approval, or a permit dated March 1, 2002 or later</td><td>Yes. Keep the permit and product approval number.</td></tr>
<tr><td>Roof deck attachment</td><td>8d nails every 6 inches, instead of staples or 6d nails spaced up to 12 inches</td><td>Yes. The deck can be re-nailed while the old roof is off.</td></tr>
<tr><td>Roof-to-wall connection</td><td>Clips, then single wraps, then double wraps; toenails score lowest</td><td>Sometimes, as a separate retrofit</td></tr>
<tr><td>Roof shape</td><td>A hip roof, with other shapes on no more than 10% of the roof perimeter</td><td>No, short of rebuilding the frame</td></tr>
<tr><td>Sealed roof deck</td><td>Taped deck seams, a peel-and-stick membrane, or a qualifying double underlayment</td><td>Yes. This is the cheapest time to do it.</td></tr>
<tr><td>Openings</td><td>Every window, door, garage door and skylight rated for impact and pressure</td><td>Only skylights</td></tr></tbody></table>
<p>The form scores the <b>weakest</b> deck and roof-to-wall attachment it finds. One porch or addition held by toenails can pull down the answer for the whole house. Ordinary felt underlayment does not count as a sealed deck. {_wsrc(W_FORM)}</p>
<h3>Roof-to-wall strength, in pounds</h3>
<table><thead><tr><th>Connection</th><th>Tested uplift needed for a purpose-made connector</th></tr></thead><tbody>
<tr><td>Clip</td><td>386 lb</td></tr><tr><td>Single wrap</td><td>535 lb</td></tr><tr><td>Double wrap</td><td>891 lb</td></tr></tbody></table>
<p>{_wsrc(W_FORM)}</p>
<h2 id="documents">What to have ready</h2>
<p>Each feature marked on the form needs at least one photo or document behind it. Before the visit, gather:</p>
<ul><li>The roof permit number and the date it was finaled.</li><li>The product approval number for the shingles, tile or metal.</li>
<li>Photos of the deck nailing and sealed seams, taken before the new roof covered them.</li><li>Labels or paperwork for impact windows, doors and shutters.</li><li>A clear path to the attic hatch. If the inspector can't get in, the attic questions are marked "no attic access."</li></ul>
<p>Those deck photos can't be taken later, so put them in the roofing contract.</p>
<h2>Who can sign the form in Florida</h2>
<p>Licensed home inspectors with hurricane mitigation training, building code inspectors, licensed contractors, professional engineers and architects can certify it, along with others the insurer accepts. Turning in a false form to get a discount is a first-degree misdemeanor, so be wary of anyone who promises a result before looking. {_wsrc(W_FORM)}</p>
<h2 id="south-florida">Miami-Dade and Broward homes</h2>
<p>These two counties make up the High-Velocity Hurricane Zone, which has its own answers on the form. For the roof covering, that answer accepts a Miami-Dade approval at the time of installation, a permit dated between September 1, 1994 and March 1, 2002, or an original roof on a home built in 1997 or later. Newer roofs can qualify under the statewide answer in the table above. If your roof went on in the 1990s, dig out the permit before the visit. {_wsrc(W_FORM)}</p>
<h2 id="grants">State grants for wind upgrades</h2>
<p>My Safe Florida Home pays $2 for every $1 the owner spends, up to $10,000, and low-income owners can get up to $10,000 without a match. The statute covers stronger deck attachment, roof-to-wall connections, secondary water resistance and opening protection. Money runs out and rules change, so check whether applications are open. See <a href="/roof-replacement-help-florida/">Florida roof help</a>. {_wsrc(W_MSFH)}</p>
<h2>The order that saves money</h2>
<ol><li>Get the current report, or read the one you have, and find the lowest answers.</li><li>Ask roofers to price deck re-nailing and a sealed deck as separate lines.</li><li>Finish the job and get the permit closed.</li><li>Order a new inspection on the 2026 form and send it to your insurer.</li></ol>
<p>Planning solar as well? Do the roof and the deck upgrades first, since the array will cover the work for decades. See <a href="/replace-roof-before-solar/">roof before solar</a>.</p>""",
 "Wind mitigation", "home2",
 [("How much can a wind mitigation inspection save?", "It depends on the insurer, the home and the features found. The credits apply to the windstorm part of the premium. Florida insurers must describe their hurricane mitigation discounts on their websites, so compare yours before paying for upgrades."),
  ("How long is a wind mitigation report valid?", "Up to five years in Florida, as long as the house has no material changes and the form has no errors. A new roof is a change worth reporting, so get a new inspection after it."),
  ("Is there a new Florida wind mitigation form?", "Yes. Form OIR-B1-1802 (Rev. 04/26) is required for inspections on or after April 1, 2026. Citizens still accepts the 2012 version if it was completed within the five years before that date and the home hasn't changed."),
  ("Does a hip roof get a better result?", "Yes. The form counts a roof as hip only if other shapes make up no more than 10% of the total roof perimeter, so a hip roof with a large gable may not qualify."),
  ("Do I need a wind mitigation inspection outside Florida?", "The OIR-B1-1802 form is Florida's. Some insurers in other coastal states offer discounts for roofs built to FORTIFIED standards, so ask your agent."),
  ("Does a new roof automatically lower my premium?", "No. Send your insurer the closed permit and an updated wind mitigation report so it can apply any credit.")],
 "What's checked, the 2026 form, and how it can cut premiums.",
 ["/storm-damage/", "/roof-insurance-claim/", "/roof-replacement-permit/", "/old-roof-insurance/"]),

("/replace-roof-before-solar/", "Should You Replace Your Roof Before Installing Solar? | Bedrock Roof", "Should you replace your roof before going solar?",
 "Why the age and condition of your roof matter before installing solar panels, the cost of removing and reinstalling panels later, and how to coordinate the two jobs.",
 "Solar panels can last 25 years or more. If your roof won't, plan ahead.",
 """<div class="callout quick"><b>Quick answer:</b> If your roof is more than about halfway through its expected life, or an inspection finds problems, replace it before installing solar. Panels commonly last 25 years or more, and taking them off and putting them back later costs about $200 to $300 per panel, or roughly $1,500 to $6,000 for a typical home, per EnergySage. In 2026 there is no federal tax credit on a new home system, so state rules (Pennsylvania net metering, New Jersey SREC-IIs, Delaware grants for Delmarva customers) decide most of the payback. <span class="src">Source: <a href="https://www.energysage.com/solar/solar-panel-roof-replacement/" rel="nofollow noopener">EnergySage, roof replacement with solar (2026)</a>; <a href="https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-act-obbb" rel="nofollow noopener">IRS, FAQs on the 2025 changes to 25C and 25D</a>.</span></div>
<h2>Why roof age matters before solar</h2><ul><li>Panels cover much of the roof, making later repairs harder and slower.</li><li>Detach-and-reset for a reroof is a separate bill: about $200 to $300 per panel (EnergySage), plus grid disconnection, permits and a few weeks without production. See <a href="/solar-panel-removal-reinstall/">solar panel removal and reinstall</a>.</li><li>Some solar warranties cover roof penetrations only if the roof was sound when the array went on.</li></ul>
<h2>How to decide</h2><ol><li>Find your roof's age and material. See <a href="/how-long-does-a-roof-last/">how long roofs last</a>.</li><li>Get a <a href="/roof-inspection/">roof inspection</a> with a written opinion on remaining life, before the solar contract is signed.</li><li>Use age as a first filter. EnergySage suggests probably replacing an asphalt shingle roof more than 10 years old before going solar, and an inspection at around 10. <span class="src">Source: <a href="https://www.energysage.com/solar/solar-panel-roof-replacement/" rel="nofollow noopener">EnergySage (2026)</a>.</span></li><li>Compare remaining roof life with the panel warranty (commonly 25 years). If the roof will need replacing within that window, do it first.</li><li>If you replace, choose a material that outlasts the array under it: architectural shingles at minimum, or standing seam metal, which takes clamp-on mounts without roof holes.</li></ol>
<h2 id="wrong-order">What it costs to do it in the wrong order</h2>
<p>Say you put 20 panels on a roof with eight years left. When the roof wears out, taking the panels off and putting them back at $200 to $300 each adds about <b>$4,000 to $6,000</b> to that roof bill. Replacing the roof first costs nothing extra in panel work; you only pay for the roof sooner. <span class="src">Source: <a href="https://www.energysage.com/solar/solar-panel-roof-replacement/" rel="nofollow noopener">EnergySage (2026)</a>.</span></p>
<p>The lost power counts too. In New Jersey, a system that makes 8 megawatt-hours a year earns about $616 a year in SREC-IIs at today's $77 rate, and that stops while the panels sit in the driveway.</p>
<h2 id="tax-credit">The federal home solar tax credit ended after 2025</h2>
<p>The 30% residential clean energy credit (Section 25D) is not allowed for any expenditure made after December 31, 2025, and the IRS counts the expense as made when the original installation is completed, not when you paid. So a home system finished in 2026 gets no federal credit, and a roof replacement was never covered by it anyway. If a salesperson promises a federal credit on a 2026 home install, ask for the current IRS guidance in writing. <span class="src">Source: <a href="https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-act-obbb" rel="nofollow noopener">IRS, FAQs on the 2025 changes to 25C and 25D</a>.</span></p>
<h2 id="pa-nj-de">State rules that change the math: Florida and Delaware to Massachusetts</h2>
<table><thead><tr><th style="overflow-wrap:normal;hyphens:manual">State</th><th>What a homeowner gets for solar power</th><th style="width:36%">Roof takeaway</th></tr></thead><tbody>
<tr><td style="overflow-wrap:normal;hyphens:manual">Pennsylvania</td><td>Net metering for home systems up to 50 kW. Your utility credits each kWh at the full retail rate up to what you use, extra credits carry forward month to month, and whatever is left on the May bill is paid at the Price to Compare. Switching to a competitive supplier can end those utility credits, so ask first.</td><td>Credits build over 20+ years, so a roof that needs replacing in 5 years eats into them.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">New Jersey</td><td>Under the Administratively Determined Incentive (ADI) program, a residential net-metered system earns <b>$77 per SREC-II</b> (one certificate per megawatt-hour produced) if it registered on or after July 27, 2026 ($85 for registrations from March 13, 2023 until then), on top of net metering.</td><td>Every month the array is off the roof for a reroof is a month with no SREC-IIs. Fix the roof first.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">Delaware</td><td>The state Green Energy Program grants are open only to Delmarva Power customers. New nonresidential rebates launched August 10, 2026, including up to $100,000 for solar canopies or solar on brownfields, and the state warns that high demand has delayed some grant payments.</td><td>Delaware Electric Cooperative and municipal-utility customers should check their own utility's program.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">Florida</td><td>With an investor-owned utility such as FPL, extra power is credited against the next month's use for up to 12 months, and what is left at year end is paid at a lower wholesale-type rate. Home systems add nothing to your property tax assessment, and solar equipment is exempt from sales tax. Systems of 10 kW or less don't need liability insurance under the state rule.</td><td>Insurance is the catch. Once a shingle roof passes 15 years, an insurer can ask for proof it has 5 years left. See <a href="/florida-roof-age-insurance-law/">Florida's roof age law</a>.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">New York</td><td>A state income tax credit of 25% of the solar cost, up to $5,000, for your main home. Unused credit carries over for up to five years. Leases and some power purchase agreements count.</td><td>The credit is for solar equipment. Keep the roof on a separate invoice and ask a tax preparer before claiming any of it.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">Massachusetts</td><td>The SMART program pays $0.03 per kWh for home-size systems (25 kW or less), or $0.06 for low income households, for 20 years. Applications for the 2027 program year open January 4, 2027.</td><td>The payments run 20 years, so the roof should too.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">Connecticut</td><td>The Residential Renewable Energy Solutions program, with a netting or a sell-everything option. A 2026 law extended it to December 31, 2028, or until its replacement opens.</td><td>Ask the utility for the current year's rates before you sign.</td></tr>
</tbody></table>
<p><span class="src">Source: <a href="https://www.puc.pa.gov/media/2783/using_alternative_energy_at_home_in_pa_factsheet-feb2024.pdf" rel="nofollow noopener">Pennsylvania PUC, Using Alternative Energy at Home (Feb 2024)</a>; <a href="https://www.nj.gov/bpu/pdf/New%20Jersey%20Solar%20Factsheet_FINAL.pdf" rel="nofollow noopener">New Jersey BPU, Solar Successor Program fact sheet</a>; <a href="https://www.nj.gov/bpu/pdf/boardorders/2026/20260521/8C%20ORDER%20ADI%203%20Year%20Review%20Cost%20Cap.pdf" rel="nofollow noopener">New Jersey BPU, ADI three-year review order (May 21, 2026)</a>; <a href="https://dnrec.delaware.gov/climate-coastal-energy/energy-office/programs/gep/" rel="nofollow noopener">Delaware DNREC, Green Energy Program</a>; <a href="https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-25-6-065" rel="nofollow noopener">Fla. Admin. Code 25-6.065</a>; <a href="https://florida.public.law/statutes/fla._stat._193.624" rel="nofollow noopener">Fla. Stat. 193.624</a>; <a href="https://floridarevenue.com/taxes/tips/documents/TIP_19A01-09.pdf" rel="nofollow noopener">Florida Department of Revenue</a>; <a href="https://tax.ny.gov/pit/credits/solar_energy_system_equipment_credit.htm" rel="nofollow noopener">New York Tax Department, solar energy system equipment credit</a>; <a href="https://www.mass.gov/doc/smart-30-py27-annual-report/download" rel="nofollow noopener">Massachusetts SMART 2027 program year report</a>; <a href="https://www.cga.ct.gov/2026/rpt/pdf/2026-R-0087.pdf" rel="nofollow noopener">Connecticut OLR report 2026-R-0087</a>.</span></p>
<h2 id="commercial">Commercial roofs and solar</h2><p>On a flat commercial roof the stakes are bigger: ballasted or attached arrays sit on the membrane for the life of the system, and pulling them off for a reroof means a crane, a solar crew and lost production. Before a building owner signs a solar lease or power purchase agreement, get a core cut or infrared moisture survey, and replace or restore the membrane first if it is near the end of its life. Ask who carries the roof warranty under the array, and whether the solar contract pays for removal if the roof fails. See <a href="/commercial-roof-replacement-cost/">commercial roof replacement cost</a> and <a href="/commercial-roof-coatings/">commercial roof coatings</a>.</p>
<h2>Coordinating the two jobs</h2><ul><li>Ask whether the solar installer or roofer will flash the mounts, and who warrants leaks there. Get it in writing.</li><li>Schedule the reroof first and the array right after, so permits and inspections line up.</li><li>Keep both warranties, the permit and photos of the flashing together.</li></ul>
<h2>Planning solar?</h2><p><a href="#quote">Request a free roof check before solar</a>, and say solar is planned so the inspector rates remaining life.</p>""",
 "Roof before solar", "roofsky",
 [("How old is too old for a roof before solar?", "There's no single cutoff. If the roof won't last as long as the panel warranty, commonly 25 years, plan to replace it first. An inspection that rates remaining life beats age alone."),
  ("Can I still get the 30% federal solar tax credit in 2026?", "Not for a home system. The IRS says the residential clean energy credit is not allowed for expenditures made after December 31, 2025, and an expense counts as made when installation is completed."),
  ("How does net metering work in Pennsylvania?", "For home systems up to 50 kW, the utility credits your solar at the full retail rate up to what you use, carries extra credits forward monthly, and pays any balance left on the May bill at the Price to Compare."),
  ("What is a New Jersey SREC-II worth?", "Under the ADI program, a residential net-metered system registered on or after July 27, 2026 earns $77 per SREC-II, one certificate per megawatt-hour the system produces. Systems registered from March 13, 2023 until then get $85, and earlier ones $90 (the BPU cut the value in March 2023 and again in its May 21, 2026 order)."),
  ("Does Florida have net metering for home solar in 2026?", "Yes, with investor-owned utilities. Extra power is credited against the next month's use, credits last up to 12 months, and leftovers are paid out at year end at a lower rate. City utilities and co-ops set their own terms."),
  ("Does New York have a solar tax credit?", "Yes. New York gives a state income tax credit of 25% of qualified solar equipment costs, up to $5,000, for a system at your main home. Unused credit can carry over for up to five years."),
  ("Does installing solar damage the roof?", "Properly installed mounts are flashed and sealed. Leaks usually trace back to poor installation, so choose an installer with a workmanship warranty and agree in writing who covers leaks at mounts."),
  ("Is metal roofing good for solar?", "Yes. Standing seam metal allows clamp-on mounts without penetrations and outlasts most panels.")],
 "Timing, costs and coordinating both jobs.",
 ["/how-long-does-a-roof-last/", "/roof-inspection/", "/metal-roof-vs-shingles/", "/roof-financing/"]),

("/old-roof-insurance/", "Old Roof and Home Insurance: What to Know | Bedrock Roof", "Old roof and home insurance: what to know",
 "How roof age affects homeowners insurance: higher premiums, actual cash value payouts, non-renewal notices, roof inspections, and what you can do.",
 "Insurers pay close attention to roof age. Here's how it can affect your policy, how much notice you get, and how to push back.",
 """<div class="callout quick"><b>Quick answer:</b> Many insurers start looking hard at an asphalt shingle roof at about <b>15 to 20 years</b>. They may charge more, pay only the depreciated value of the roof, ask for an inspection, or decline to renew. You are owed written notice first: 120 days in Florida, 75 in California, 60 in Connecticut and 45 in Massachusetts and New York. Ask for the exact reason, get an independent inspection, and send proof back before you agree to replace a roof that still has life in it. <span class="src">Source: <a href="https://portal.ct.gov/cid/knowledge-base/articles/roof-risk-faq" rel="nofollow noopener">Connecticut Insurance Department, roof risk FAQ</a>; <a href="https://m.flsenate.gov/statutes/627.4133" rel="nofollow noopener">Florida Statutes s. 627.4133 (2026)</a>; <a href="https://california.public.law/codes/insurance_code_section_678" rel="nofollow noopener">California Insurance Code s. 678</a>; <a href="https://www.mass.gov/news/consumer-advisory-roof-related-insurance-notices" rel="nofollow noopener">Massachusetts Division of Insurance, roof notices advisory (November 2025)</a>; <a href="https://www.dfs.ny.gov/consumers/help_for_homeowners/insurance/cancellations_and_nonrenewals" rel="nofollow noopener">New York Department of Financial Services</a>.</span></div>
<h2 id="age">How old is too old for home insurance?</h2>
<p>There is no national cutoff. Each company sets its own limits by material, and the Connecticut Insurance Department describes the usual pattern this way:</p>
<table><thead><tr><th>Roof type</th><th>Where age limits usually start</th></tr></thead><tbody>
<tr><td>Basic asphalt shingle, wood or rubber</td><td>About 15 to 20 years</td></tr>
<tr><td>Architectural shingles</td><td>May be accepted to 25 years or more</td></tr>
<tr><td>Tile and slate</td><td>Generally treated as lifetime materials</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://portal.ct.gov/cid/knowledge-base/articles/roof-risk-faq" rel="nofollow noopener">Connecticut Insurance Department, roof risk FAQ</a>.</span> Condition counts as much as age. The same page lists missing or damaged shingles, several layers of roofing, repairs never made, heavy moss or debris, and overhanging limbs as things that worry an underwriter. Insurers have a money reason: roofs in moderate to poor condition produce about 60% higher loss costs than roofs in good shape. <span class="src">Source: <a href="https://www.insurancejournal.com/magazines/mag-features/2026/06/22/874418.htm" rel="nofollow noopener">Verisk data reported by Insurance Journal (June 2026)</a>.</span></p>
<h2>What insurers do about an older roof</h2>
<ul><li><b>Pay actual cash value (ACV).</b> Texas regulators warn that some companies switch the roof from replacement cost to ACV as it ages, so read the roof section of every renewal. <span class="src">Source: <a href="https://www.tdi.texas.gov/tips/replacing-your-roof.html" rel="nofollow noopener">Texas Department of Insurance</a>.</span></li>
<li><b>Ask for an inspection</b> or a letter stating how many years the roof has left.</li>
<li><b>Raise the premium or the wind and hail deductible.</b></li>
<li><b>Non-renew,</b> which means the policy ends on its expiration date after written notice.</li></ul>
<h2 id="acv">What the ACV switch costs you</h2>
<p>The national regulators' group uses this example: a storm does $15,000 of roof damage and the deductible is $1,000. With replacement cost coverage the owner gets $14,000. With ACV, after $10,000 of depreciation, the owner gets <b>$4,000</b>. <span class="src">Source: <a href="https://content.naic.org/article/rebuilding-after-storm-know-difference-between-replacement-cost-and-actual-cash-value-when-it-comes" rel="nofollow noopener">NAIC, replacement cost vs. actual cash value</a>.</span></p>
<p>Here is the same idea by age. It assumes a $17,631 replacement (the 2025 U.S. average in Verisk's claims data), a 20-year expected life, a $1,000 deductible and simple straight-line depreciation. Your insurer may use a different schedule.</p>
<table><thead><tr><th style="overflow-wrap:normal;hyphens:manual">Roof age</th><th style="overflow-wrap:normal;hyphens:manual">Depreciation</th><th style="overflow-wrap:normal;hyphens:manual">ACV payment</th><th style="overflow-wrap:normal;hyphens:manual">You pay</th></tr></thead><tbody>
<tr><td style="overflow-wrap:normal;hyphens:manual">5 years</td><td style="overflow-wrap:normal;hyphens:manual">25%</td><td style="overflow-wrap:normal;hyphens:manual">$12,223</td><td style="overflow-wrap:normal;hyphens:manual">$5,408</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">10 years</td><td style="overflow-wrap:normal;hyphens:manual">50%</td><td style="overflow-wrap:normal;hyphens:manual">$7,816</td><td style="overflow-wrap:normal;hyphens:manual">$9,815</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">15 years</td><td style="overflow-wrap:normal;hyphens:manual">75%</td><td style="overflow-wrap:normal;hyphens:manual">$3,408</td><td style="overflow-wrap:normal;hyphens:manual">$14,223</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://www.insurancejournal.com/magazines/mag-features/2026/06/22/874418.htm" rel="nofollow noopener">Verisk data reported by Insurance Journal (June 2026)</a>.</span> The payments are our arithmetic, rounded to the dollar. See <a href="/recoverable-depreciation/">recoverable depreciation</a> for how the held-back part works on a replacement cost policy.</p>
<h2 id="notice">Non-renewal notice rules by state</h2>
<table><thead><tr><th style="overflow-wrap:normal;hyphens:manual">State</th><th>Notice before non-renewal</th><th>Worth knowing</th></tr></thead><tbody>
<tr><td style="overflow-wrap:normal;hyphens:manual">Florida</td><td>120 days</td><td>The notice must give the reason. Roof age alone can&rsquo;t be the reason under 15 years. See <a href="/florida-roof-age-insurance-law/">Florida&rsquo;s roof age law</a>.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">California</td><td>75 days</td><td>A late notice keeps the policy going for 75 days after it is sent. The notice must give the specific reason.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">Connecticut</td><td>60 days</td><td>Vague reasons such as &ldquo;underwriting judgment&rdquo; are not acceptable.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">New York</td><td>45 to 60 days</td><td>After the first 60 days, a homeowners policy generally can't be dropped for three years.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">Massachusetts</td><td>45 days</td><td>The insurer has to say why.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">New Jersey</td><td>30 to 120 days</td><td>The notice must give the reason and the facts behind it, in detail.</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">Pennsylvania</td><td>Check your notice</td><td>After 60 days in force, the insurer needs a legal ground such as a substantial increase in hazard, and must state it.</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://m.flsenate.gov/statutes/627.4133" rel="nofollow noopener">Florida Statutes s. 627.4133 (2026)</a>; <a href="https://california.public.law/codes/insurance_code_section_678" rel="nofollow noopener">California Insurance Code s. 678</a>; <a href="https://portal.ct.gov/cid/-/media/CID/1_ProtertyCasualty/Aerial-Imagery-Notice.pdf" rel="nofollow noopener">Connecticut Insurance Department, aerial imagery notice (March 19, 2024)</a>; <a href="https://www.dfs.ny.gov/consumers/help_for_homeowners/insurance/cancellations_and_nonrenewals" rel="nofollow noopener">New York Department of Financial Services</a>; <a href="https://www.mass.gov/news/consumer-advisory-roof-related-insurance-notices" rel="nofollow noopener">Massachusetts Division of Insurance, roof notices advisory (November 2025)</a>; <a href="https://regulations.justia.com/states/new-jersey/title-11/chapter-1/subchapter-20/section-11-1-20-2" rel="nofollow noopener">N.J.A.C. 11:1-20.2</a>; <a href="https://ncoil.org/wp-content/uploads/2024/09/PA-Bulletin.pdf" rel="nofollow noopener">Pennsylvania Insurance Department notice on aerial imagery (2024)</a>.</span> Rules change and have exceptions, so confirm with your state insurance department.</p>
<h2 id="aerial">Dropped over a drone or satellite photo?</h2>
<p>Insurers now review roofs from the air, and the pictures can mistake a stain for damage. Three states have put limits in writing:</p>
<ul><li><b>Connecticut:</b> photos showing only discoloration or streaking can't support a non-renewal. Unless the image clearly shows material damage, the insurer needs a physical inspection or a report from a licensed roofer that you send in. <span class="src">Source: <a href="https://portal.ct.gov/cid/-/media/CID/1_ProtertyCasualty/Aerial-Imagery-Notice.pdf" rel="nofollow noopener">Connecticut Insurance Department, aerial imagery notice (March 19, 2024)</a>.</span></li>
<li><b>Pennsylvania:</b> cosmetic marks in an aerial photo shouldn't be the only evidence. If a hazard isn't obvious, the owner should get notice and a chance to fix it. <span class="src">Source: <a href="https://ncoil.org/wp-content/uploads/2024/09/PA-Bulletin.pdf" rel="nofollow noopener">Pennsylvania Insurance Department notice on aerial imagery (2024)</a>.</span></li>
<li><b>Massachusetts:</b> if the image doesn't clearly show damage, the insurer should look further, and it should promptly review anything you send to dispute it. <span class="src">Source: <a href="https://www.mass.gov/doc/bulletin-2025-02-underwriting-actions-based-on-the-use-of-aerial-imaging-issued-april-30-2025/download" rel="nofollow noopener">Massachusetts Bulletin 2025-02</a>.</span></li></ul>
<p>Dark streaks are usually <a href="/roof-algae-black-streaks/">algae</a>, not wear. Ask for a copy of the photo and its date, then answer it with close-up pictures from a roofer. Also check who wrote to you: Massachusetts warned homeowners in November 2025 about official-looking roof mailers that did not come from any insurer. <span class="src">Source: <a href="https://www.mass.gov/news/consumer-advisory-roof-related-insurance-notices" rel="nofollow noopener">Massachusetts Division of Insurance, roof notices advisory (November 2025)</a>.</span></p>
<h2 id="respond">Got a letter about your roof? Do this</h2>
<ol><li><b>Mark the end date</b> and ask for the reason, the photos and what would change the decision, all in writing.</li>
<li><b>Find the roof's real age.</b> Look up the last roofing permit with your city or county. Insurers' records are sometimes wrong.</li>
<li><b>Get a <a href="/roof-inspection/">roof inspection</a></b> with dated photos and a written opinion on years of life left.</li>
<li><b>Fix the small things.</b> Replace missing shingles, clear moss and trim limbs, then send receipts. Ask for an extension if a repair is booked.</li>
<li><b>Have an independent agent shop it</b> while you still have coverage. Limits differ from company to company.</li>
<li><b>Complain if the notice breaks the rules.</b> Your state insurance department takes complaints for free.</li>
<li><b>Use the FAIR Plan last.</b> Many states have this insurer of last resort. Compare what it leaves out before you sign.</li></ol>
<h2 id="replace">If you do replace the roof</h2>
<p>Before you sign, ask your agent which roof would earn the best rate; <a href="/impact-resistant-shingles/">impact-resistant shingles</a> earn a discount with some insurers. Afterward send the closed permit, paid invoice and photos, and ask for the roof to go back to replacement cost coverage. If you want solar, do it after the new roof, not before: see <a href="/replace-roof-before-solar/">roof before solar</a>. Selling instead? See <a href="/selling-house-old-roof/">selling a house with an old roof</a>.</p>
<p><a href="#quote">Request a free roof inspection</a> and mention the insurance letter and its deadline. This page is general information, not insurance or legal advice.</p>""",
 "Old roof and insurance", "home5",
 [("Can my insurance company drop me because of my roof's age?", "Often yes, at renewal and with written notice. Florida is an exception: roof age alone can't be the reason when the roof is under 15 years old, or when an inspection shows at least 5 years of life left."),
  ("What age roof do insurers consider old?", "About 15 to 20 years for basic asphalt shingles, wood or rubber, and 25 years or more for architectural shingles, according to the Connecticut Insurance Department. Tile and slate are generally treated as lifetime materials."),
  ("How much notice does an insurer have to give before non-renewal?", "It depends on the state: 120 days in Florida, 75 in California, 60 in Connecticut, at least 45 in Massachusetts and New York, and at least 30 in New Jersey."),
  ("Can an insurer drop me because of a drone photo of my roof?", "Not over stains alone in Connecticut, where the regulator says the image must clearly show material damage or be backed by an inspection. Pennsylvania and Massachusetts have issued similar guidance. Ask for the photo and send your own evidence."),
  ("Will insurance pay for a new roof if mine is old?", "Only if a covered event, like hail or wind, caused damage. Wear and age aren't covered, and older roofs may be paid at actual cash value."),
  ("Does a roof certification help?", "It can. An inspection report with photos and a stated remaining life may satisfy an insurer or a buyer.")],
 "Age limits, ACV payouts, state notice rules and how to push back.",
 ["/insurance-roof-replacement/", "/roof-insurance-claim/", "/roof-inspection/", "/signs-you-need-a-new-roof/"]),

("/emergency-roof-tarp/", "Emergency Roof Tarping: Cost, Steps and Insurance (2026) | Bedrock Roof", "Emergency roof tarping: cost, steps and insurance",
 "Emergency roof tarping usually costs $175 to $700 (about $450 average, $0.70 to $2 per sq ft). How a tarp is installed, insurance, FEMA Blue Roof and how long it lasts.",
 "After a storm opens up your roof, a tarp buys time and limits water damage until repairs.",
 """<div class="callout quick"><b>Quick answer:</b> If storm damage lets water in, an emergency tarp can prevent much bigger interior damage. Most homeowner policies expect you to take reasonable steps to prevent further damage, and many cover the cost of emergency tarping as part of a covered claim. Climbing a damaged, wet roof is dangerous, so hire a roofer or emergency service when you can. Keep photos and receipts.</div>
<h2>Right after the storm</h2><ol><li>Stay safe. Stay off the roof in wind, rain or darkness, and watch for downed power lines.</li><li>Photograph damage outside and inside before anything is moved.</li><li>Catch water inside with buckets and move belongings.</li><li>Call a roofer or tarping service, and call your insurer to start a claim.</li></ol>
<h2>How a proper tarp is installed</h2><ul><li>A heavy-duty tarp extending well past the damaged area, ideally over the ridge so water runs off.</li><li>Fastened with wood battens screwed or nailed through the tarp's edges, not just weighed down with bricks.</li><li>Edges sealed so wind can't get under it.</li></ul>
<h2 id="cost">How much does emergency roof tarping cost?</h2><p>HomeGuide's national figures put professional roof tarping at <b>$175 to $700</b>, about <b>$450</b> on average, or <b>$0.70 to $2.00 per square foot</b> of covered roof on most one-story homes. Emergency and after-hours calls run higher, about $1.00 to $2.80 per square foot, and some companies add a $100 to $200 call-out fee. After a major storm, demand spikes and prices rise.</p>
<table><thead><tr><th>Area tarped</th><th>Typical installed cost</th></tr></thead><tbody>
<tr><td>100 sq ft (small hole or a few missing shingles)</td><td>$70&ndash;$200</td></tr>
<tr><td>250 sq ft</td><td>$175&ndash;$500</td></tr>
<tr><td>500 sq ft (one roof slope section)</td><td>$350&ndash;$1,000</td></tr>
<tr><td>1,000 sq ft</td><td>$700&ndash;$2,000</td></tr>
<tr><td>2,000 sq ft (most of a roof)</td><td>$1,400&ndash;$4,000</td></tr></tbody></table>
<p>A heavy-duty tarp alone costs about $15 to $45 for common 10x20 to 20x25 sizes; the rest is labor, battens and risk. <span class="src">Source: <a href="https://www.homeguide.com/costs/roof-tarp-cost" rel="nofollow noopener" target="_blank">HomeGuide, roof tarp cost</a>.</span></p>
<h2>Tarping a roof step by step (what a pro does)</h2><ol><li>Measure the damaged area and pick a tarp at least 4 feet larger on every side, long enough to run over the ridge.</li><li>Clear loose debris and broken branches from the area.</li><li>Roll the top edge of the tarp around a 2x4 batten, run it over the ridge to the other slope, and screw the batten down so water can't get under the high side.</li><li>Fasten battens along the sides and bottom edge through the tarp into the roof deck.</li><li>Check that water flows off the tarp and not under it, and photograph the finished tarp for your insurer.</li></ol>
<p>Ladder and roof falls are a leading cause of home injury. Don't climb a wet, steep or storm-damaged roof; hire it out.</p>
<h2>Free tarps after disasters: FEMA and Operation Blue Roof</h2><p>After some federally declared disasters, FEMA and the U.S. Army Corps of Engineers run <b>Operation Blue Roof</b>, which installs free blue tarps on qualifying primary homes while permanent repairs are arranged. It only runs in declared areas and for a limited sign-up window, so watch official FEMA and county announcements. Never pay someone who claims to be "with FEMA."</p>
<p><b>Who qualifies</b> (from the Corps of Engineers' sign-up handout):</p><ul><li>The home is your <b>primary residence</b>, and you own it or rent it with permission to keep living there, and you will shelter in it.</li><li>No more than <b>50% of the roof framing</b> is damaged, and it can still hold the sheeting.</li><li>The roof is shingle or a similar material a crew can nail into. Metal roofs and mobile homes are case by case; <b>slate, clay tile and asbestos</b> roofs are not eligible.</li><li>You sign a Right of Entry (ROE) form, clear debris off the roof and keep pets inside. The service is free; report anyone asking for money to the FEMA Disaster Fraud Hotline, 1-866-720-5721, and never give a Social Security or bank account number. <span class="src">Source: <a href="https://seminolecountyfl.gov/core/fileparse.php/5963/urlt/USACE-Blue-Roof-Mission-Info-Handout.pdf" rel="nofollow noopener">USACE Blue Roof mission info handout (Seminole County, FL)</a>.</span></li></ul>
<p><b>How fast it moves:</b> after Hurricane Milton, the Corps collected 11,502 Rights of Entry across 25 Florida counties and installed <b>8,296 blue roofs</b>, starting October 16, 2024 in Sarasota County and finishing November 19, 2024, about five weeks. Sign up as soon as the window opens, and hire a private tarp in the meantime if water is coming in. <span class="src">Source: <a href="https://www.army.mil/article/281531/usaces_operation_blue_roof_contractors_install_final_blue_roof_in_florida" rel="nofollow noopener">U.S. Army, USACE installs final blue roof in Florida (Nov. 21, 2024)</a>.</span></p>
<h2>Commercial roofs</h2><p>Flat and low-slope business roofs are usually protected with temporary membrane patches, sandbagged poly, or shrink wrap instead of a tarp nailed through the roof. A roofer should also clear drains so water doesn't pool on the temporary cover. See <a href="/commercial-roof-leak/">commercial roof leaks</a>.</p>
<h2>How long a tarp lasts</h2><p>A tarp is temporary. A good heavy-duty tarp installed with battens typically holds up for weeks to a few months; sun, wind and debris wear it down faster. Many insurers expect permanent repairs to move forward promptly, and a long-term tarp can let water and mold in around fasteners. Schedule permanent repairs as soon as possible.</p>
<p>More: <a href="/storm-damage/">storm damage guide</a> and <a href="/roof-insurance-claim/">filing a claim</a>.</p>""",
 "Emergency tarp", "crew3",
 [("Does insurance pay for an emergency roof tarp?", "Often, as part of a covered claim, because policies expect you to prevent further damage. Keep the invoice and photos and check your policy."),
  ("Can I tarp my roof myself?", "It's possible on a low, dry, safe roof, but falls are a real risk. A roofer or tarping service is safer, especially on steep or wet roofs."),
  ("How long can a roof tarp stay on?", "It's meant to be temporary. Tarps degrade in sun and wind, so plan permanent repairs promptly."),
  ("Who qualifies for a free blue roof from FEMA?", "Operation Blue Roof runs only after certain declared disasters. It covers primary homes where no more than 50% of the roof framing is damaged and the roof is shingle or similar; slate, clay tile and asbestos roofs aren't eligible. It's free, and you sign a Right of Entry form (U.S. Army Corps of Engineers)."),
  ("Should I sign with the company that tarps my roof?", "You can hire a company to tarp without signing a full repair contract. Read anything carefully before signing, especially assignment-of-benefits forms."),
  ("How much does it cost to tarp a roof?", "Usually $175 to $700, about $450 on average, or roughly $0.70 to $2 per square foot. Emergency and after-hours service costs more."),
  ("Is there free roof tarping after a hurricane?", "After some federally declared disasters, FEMA and the Army Corps of Engineers offer free tarps through Operation Blue Roof for qualifying primary homes. Check official announcements.")],
 "Stay safe, limit damage and what insurance covers.",
 ["/storm-damage/", "/roof-leak/", "/roof-insurance-claim/", "/roofing-scams/"]),
("/roof-overlay-vs-tear-off/", "Roof Overlay vs Tear-Off: Can You Shingle Over? | Bedrock Roof", "Roof overlay vs. tear-off: can you put new shingles over old?",
 "Should you put a new roof over the old one or tear off to the deck? Code limits, cost trade-offs, warranty and insurance effects, and when an overlay is a bad idea.",
 "An overlay (also called a layover or re-roof) saves tear-off work, but it isn't always allowed or wise.",
 """<div class="callout quick"><b>Quick answer:</b> An overlay puts new shingles over one existing layer, which skips tear-off labor and disposal. It's only an option when the old roof is flat, dry and sound, and when local code allows it. Most U.S. codes, based on the International Residential Code, don't allow a new layer over two existing layers. A full tear-off costs more but lets the roofer inspect and repair the decking, and it's what most manufacturers and roofers prefer.</div>
<h2>Overlay vs. tear-off</h2>
<table><thead><tr><th></th><th>Overlay</th><th>Tear-off</th></tr></thead><tbody>
<tr><td>Up-front cost</td><td>Lower (no removal or dump fees)</td><td>Higher</td></tr>
<tr><td>Deck inspection</td><td>Hidden problems stay hidden</td><td>Rot and soft spots found and fixed</td></tr>
<tr><td>Underlayment, flashing, ice barrier</td><td>Often left as-is</td><td>Replaced with new</td></tr>
<tr><td>Weight</td><td>Adds a second layer of weight</td><td>One layer</td></tr>
<tr><td>Lifespan</td><td>Often shorter; old bumps telegraph through</td><td>Full lifespan of the new material</td></tr>
<tr><td>Next replacement</td><td>Two layers must come off</td><td>One layer</td></tr></tbody></table>
<h2>When an overlay is a bad idea</h2><ul><li>The roof already has two layers.</li><li>The decking is soft, rotted or water-soaked, or the roof leaks in several places.</li><li>The old shingles are badly curled or buckled, so the new ones won't lie flat.</li><li>You live where ice dams form and need new ice-and-water barrier at the eaves.</li><li>You're filing an insurance claim. Many claims pay for removal of the damaged roof, so an overlay leaves money and inspection on the table.</li></ul>
<h2>Warranty and resale</h2><p>Some shingle manufacturers limit or exclude warranty coverage for overlays, or offer their best warranties only on tear-offs. Read the specific warranty before you agree. Home buyers and inspectors may also ask how many layers a roof has. See <a href="/roof-warranty/">roof warranties</a>.</p>
<h2>What to ask your roofer</h2><ul><li>How many layers are on the roof now?</li><li>Does our city or county allow an overlay here?</li><li>What does the shingle warranty say about overlays?</li><li>Can you quote both options so I can compare?</li></ul>""",
 "Overlay vs tear-off", "tearoff",
 [("How many layers of shingles are allowed?", "Most U.S. codes based on the International Residential Code allow at most two layers, so you can't add a new layer over two existing ones. Your local building department has the final say."),
  ("Is an overlay cheaper?", "Usually, because there's no tear-off labor or disposal. The savings can disappear if hidden deck damage causes problems later."),
  ("Can metal roofing go over shingles?", "Sometimes, with the right underlayment or furring strips and if code allows it. Many roofers still recommend a tear-off so the deck can be checked."),
  ("Does an overlay void my warranty?", "It depends on the manufacturer. Some reduce or exclude coverage for overlays. Read the warranty before you decide.")],
 "Code limits, cost trade-offs and warranty effects.",
 ["/roof-replacement-process/", "/roof-replacement-cost/", "/roof-warranty/", "/roof-repair-or-replace/"]),

("/roof-algae-black-streaks/", "Black Streaks on Your Roof: Algae, Moss and Lichen | Bedrock Roof", "Black streaks on your roof: algae, moss and lichen",
 "What causes black streaks and green moss on a roof, whether they cause damage, how to clean them safely without pressure washing, and how to prevent them.",
 "Dark stains are common on shingle roofs in humid areas. Here's what they are and what to do.",
 """<div class="callout quick"><b>Quick answer:</b> Dark streaks on asphalt shingles are usually a type of algae, often called Gloeocapsa magma. It's mostly cosmetic. Moss and lichen are different: they hold moisture and can lift shingles, so they're worth removing. Clean gently with a roof-safe cleaner and low pressure, never a pressure washer. Algae-resistant shingles and zinc or copper strips near the ridge help prevent regrowth.</div>
<h2>What you're looking at</h2><ul><li><b>Black or dark streaks</b> running down the roof: algae. It grows on the shady, damp sides of the roof first.</li><li><b>Green, fuzzy clumps:</b> moss. It traps water and can push shingle edges up.</li><li><b>Crusty, flat patches</b> that cling tightly: lichen. Removing it by force can tear granules off.</li></ul>
<h2>Does it damage the roof?</h2><p>Algae is mostly a looks problem, although dark streaks can make a roof absorb a bit more heat. Moss and heavy lichen are a real concern because they hold moisture against the shingles and under their edges, which can shorten the roof's life and lead to leaks.</p>
<h2>How to clean it safely</h2><ol><li>Hire a pro if the roof is steep, high or slippery. Wet, moss-covered roofs are dangerous.</li><li>Use a cleaner made for roofs and follow the label. Shingle makers and roofing groups often suggest a diluted bleach solution or a commercial roof cleaner applied at low pressure.</li><li>Rinse gently from the top down. Protect plants and keep runoff away from ponds and drains.</li><li>Don't pressure wash or scrape. It strips granules, which protect shingles from the sun and can void warranties.</li><li>Let dead moss loosen and fall off over time instead of prying it.</li></ol>
<h2>Prevention</h2><ul><li>Trim branches so the roof gets more sun and dries faster.</li><li>Keep gutters and valleys clear of leaves.</li><li>Zinc or copper strips near the ridge release metal ions in the rain that discourage growth.</li><li>When you replace the roof, choose algae-resistant (AR) shingles, which contain copper granules.</li></ul>""",
 "Roof algae and moss", "shingles",
 [("Are black streaks on my roof mold?", "They're usually algae, not mold. It's mostly cosmetic but can be cleaned and prevented."),
  ("Should I pressure wash my roof?", "No. Pressure washing strips the protective granules from shingles and can void the warranty. Use a roof-safe cleaner at low pressure."),
  ("Does homeowners insurance cover roof moss?", "Generally no. Moss and algae are treated as maintenance, not sudden damage."),
  ("Do I need a new roof because of moss?", "Usually not, if it's caught early. Heavy moss that has lifted or rotted shingles may need repairs.")],
 "What causes streaks and moss, safe cleaning and prevention.",
 ["/signs-you-need-a-new-roof/", "/how-long-does-a-roof-last/", "/roof-inspection/", "/roofing-materials/"]),

("/roof-flashing/", "Roof Flashing: What It Is and Why It Leaks | Bedrock Roof", "Roof flashing: what it is and why it leaks",
 "Roof flashing explained: step, counter, valley, drip edge and pipe boots, the signs of failing flashing, and whether to repair it or replace it with a new roof.",
 "Many roof leaks start not in the shingles but at the flashing where the roof meets something else.",
 """<div class="callout quick"><b>Quick answer:</b> Flashing is thin metal (or sometimes rubber) that seals the joints where a roof meets a wall, chimney, skylight, vent pipe or valley. Those joints are where water most often gets in. Rusted, loose or poorly sealed flashing is one of the most common causes of leaks, and it can often be repaired without replacing the whole roof.</div>
<h2>Types of flashing</h2><ul><li><b>Step flashing:</b> L-shaped pieces woven in with each course of shingles where a roof meets a side wall.</li><li><b>Counter flashing:</b> set into a chimney or wall and lapped over the step flashing.</li><li><b>Valley flashing:</b> lines the valley where two roof slopes meet.</li><li><b>Drip edge:</b> metal along the eaves and rakes that guides water into the gutter and protects the deck edge.</li><li><b>Pipe boots:</b> collars around plumbing vents. Rubber boots crack in the sun over time.</li><li><b>Skylight and chimney kits:</b> pre-formed flashing for those openings.</li></ul>
<h2>Signs of failing flashing</h2><ul><li>Stains on the ceiling or wall near a chimney, skylight or where a roof meets a wall.</li><li>Rust, gaps, or flashing that has pulled away.</li><li>Caulk or roofing cement smeared over flashing as a quick fix, which often fails again.</li><li>Cracked rubber around vent pipes.</li></ul>
<h2>Repair or replace?</h2><p>If the roof is in good shape, a roofer can usually replace the failing flashing or pipe boot on its own. If the roof is near the end of its life, it often makes sense to redo the flashing as part of a <a href="/roof-replacement-process/">full replacement</a>. Ask whether your quote includes new flashing rather than reusing old pieces. See <a href="/roof-repair-or-replace/">repair or replace</a>.</p>
<h2>Questions for your roofer</h2><ul><li>Will you install new step and counter flashing, or reuse the old?</li><li>Is drip edge included? Many codes now require it.</li><li>What material are the pipe boots, and how long do they last?</li></ul>""",
 "Roof flashing", "crew1",
 [("What is the most common cause of roof leaks?", "Failing flashing and cracked pipe boots are among the most common. Leaks tend to start where the roof meets something else."),
  ("Can flashing be repaired without a new roof?", "Often yes. A roofer can replace flashing or a pipe boot and weave in matching shingles if the rest of the roof is sound."),
  ("Should old flashing be reused on a new roof?", "Many roofers replace it, especially step flashing and drip edge, because old flashing can be bent or corroded. Ask what your quote includes."),
  ("Is caulk enough to fix flashing?", "Caulk or roofing cement is a short-term patch. A lasting fix is properly installed flashing.")],
 "Types of flashing, warning signs, and repair vs replace.",
 ["/roof-leak/", "/roof-repair-or-replace/", "/roof-inspection/", "/roofing-estimate/"]),

("/roof-underlayment/", "Roof Underlayment: Felt vs Synthetic | Bedrock Roof", "Roof underlayment: felt vs. synthetic, and why it matters",
 "What roof underlayment does, felt vs synthetic vs ice-and-water shield compared, where each is used, and what to look for in a roofing quote.",
 "Underlayment is the layer between the roof deck and the shingles or metal. It's your backup when water gets past the top layer.",
 """<div class="callout quick"><b>Quick answer:</b> Underlayment is a water-resistant layer installed over the roof deck before shingles, metal or tile go on. Most new residential roofs today use synthetic underlayment, which is lighter, stronger and less prone to tearing than traditional asphalt felt. Self-adhering ice-and-water membrane is added at eaves, valleys and around openings, especially where ice dams or wind-driven rain are a risk.</div>
<h2>The main types</h2>
<table><thead><tr><th>Type</th><th>What it is</th><th>Where it's used</th></tr></thead><tbody>
<tr><td>Asphalt felt (#15 or #30)</td><td>Paper or fiberglass mat soaked in asphalt</td><td>Traditional; lower cost; can wrinkle when wet</td></tr>
<tr><td>Synthetic</td><td>Woven or spun polymer sheets</td><td>Most common on new roofs; lighter and tear-resistant</td></tr>
<tr><td>Self-adhering membrane (ice and water shield)</td><td>Rubberized asphalt with a sticky back that seals around nails</td><td>Eaves, valleys, around chimneys and skylights; whole-roof in some high-wind and coastal areas</td></tr></tbody></table>
<h2>Why it matters</h2><ul><li>It keeps the deck dry during installation.</li><li>It's a second barrier if shingles blow off or water is driven under them.</li><li>Some shingle warranties require specific underlayment products.</li><li>Codes in cold climates often require ice barrier at the eaves, and some coastal areas encourage or require a sealed roof deck.</li></ul>
<h2>What to look for in a quote</h2><ul><li>The underlayment type and brand, not just "underlayment".</li><li>Where ice-and-water membrane will go (eaves, valleys, around openings, or the whole roof).</li><li>Whether it meets the shingle maker's requirements for the warranty you're being sold.</li></ul>
<p>Compare quotes line by line with our <a href="/roofing-estimate/">guide to reading a roofing estimate</a>.</p>""",
 "Underlayment", "tearoff",
 [("Is synthetic underlayment better than felt?", "For most new roofs, yes. It's lighter, stronger and resists tearing and wrinkling. Felt is cheaper and still meets code in many places."),
  ("What is ice and water shield?", "A self-adhering rubberized membrane that seals around nails. It goes at eaves, valleys and openings where water is most likely to back up."),
  ("Do I need ice and water shield on the whole roof?", "Not usually. It's commonly required at the eaves in cold climates. In some high-wind or coastal areas, a fully sealed deck is recommended."),
  ("Can underlayment be replaced without new shingles?", "No. It sits under the shingles, so replacing it means removing the roof covering.")],
 "Felt vs synthetic vs ice-and-water shield.",
 ["/roofing-estimate/", "/ice-dams/", "/roof-replacement-process/", "/roofing-materials/"]),

("/tile-roof/", "Tile Roofs: Clay vs Concrete, Lifespan and Repairs | Bedrock Roof", "Tile roofs: clay vs. concrete, lifespan and repairs",
 "Clay and concrete tile roofs explained: how long they last, weight, cost compared with shingles, why the underlayment matters, and common repairs.",
 "Tile roofs are common in Florida, the Southwest and California. Here's what owners and buyers should know.",
 """<div class="callout quick"><b>Quick answer:</b> Clay and concrete tiles can last 50 years or more, and they resist fire and heat well. They cost more than shingles and are much heavier, so the framing must be able to carry them. On many tile roofs, the underlayment beneath the tiles wears out long before the tiles do, so a "tile roof replacement" sometimes means lifting the tiles, replacing the underlayment and putting the tiles back.</div>
<h2>Clay vs. concrete</h2>
<table><thead><tr><th></th><th>Clay tile</th><th>Concrete tile</th></tr></thead><tbody>
<tr><td>Look</td><td>Classic terracotta; color goes through the tile</td><td>Many shapes and colors; some colors fade over time</td></tr>
<tr><td>Weight</td><td>Heavy</td><td>Usually heavier than clay</td></tr>
<tr><td>Cost</td><td>Generally higher</td><td>Generally lower than clay</td></tr>
<tr><td>Lifespan</td><td>Often 50+ years</td><td>Often 40&ndash;50+ years</td></tr></tbody></table>
<h2>Strengths and weak spots</h2><ul><li><b>Strengths:</b> long life, Class A fire ratings, good in heat, and a look many buyers want.</li><li><b>Weak spots:</b> tiles can crack if walked on or hit by large hail, and the underlayment underneath ages.</li></ul>
<h2>Common repairs</h2><ul><li>Replacing cracked or slipped tiles. Keep spare tiles from the original job if you can, since matching older tiles can be hard.</li><li>Re-setting ridge and hip tiles.</li><li>Fixing flashing at valleys and walls. See <a href="/roof-flashing/">roof flashing</a>.</li><li>Lift-and-relay: removing tiles, installing new underlayment and reinstalling the tiles.</li></ul>
<h2>Hiring for tile work</h2><p>Not every roofer does tile. Ask how many tile roofs the crew has done, how they walk on the roof without cracking tiles, and whether the quote includes new underlayment and flashing. In hurricane areas, ask how the tiles will be fastened to meet local wind rules.</p>""",
 "Tile roofs", "home5",
 [("How long does a tile roof last?", "The tiles often last 50 years or more. The underlayment beneath them usually needs replacing sooner, which can be done by lifting and relaying the tiles."),
  ("Can you walk on a tile roof?", "Carefully, and ideally only by an experienced roofer. Tiles can crack under weight if stepped on in the wrong place."),
  ("Is tile more expensive than shingles?", "Yes, tile generally costs more to buy and install, but it can last much longer."),
  ("Can my house support a tile roof?", "Tile is heavy. Switching from shingles to tile may need an engineer to confirm the framing can carry it.")],
 "Clay vs concrete, lifespan, underlayment and repairs.",
 ["/roofing-materials/", "/how-long-does-a-roof-last/", "/roof-underlayment/", "/roof-flashing/"]),
("/tpo-vs-epdm/", "TPO vs EPDM vs PVC: Flat Roof Membranes Compared | Bedrock Roof", "TPO vs. EPDM vs. PVC: which flat roof membrane is best?",
 "TPO, EPDM and PVC single-ply roofing compared for commercial and low-slope roofs: seams, reflectivity, chemical resistance, climate fit and repairs.",
 "The three most common single-ply membranes on U.S. commercial roofs, side by side.",
 """<div class="callout quick"><b>Quick answer:</b> TPO is the most common choice on new low-slope commercial roofs. It's usually white and reflective, with heat-welded seams. EPDM is a rubber membrane with the longest track record, often used in colder climates and on buildings where cooling cost matters less. PVC costs more but resists grease and chemicals, so it's a common pick for restaurants and some industrial roofs. Installation quality, especially at seams, edges and penetrations, matters as much as which membrane you choose.</div>
<h2>Side by side</h2>
<table><thead><tr><th></th><th>TPO</th><th>EPDM</th><th>PVC</th></tr></thead><tbody>
<tr><td>Material</td><td>Thermoplastic polyolefin</td><td>Synthetic rubber</td><td>Polyvinyl chloride</td></tr>
<tr><td>Usual color</td><td>White (reflective)</td><td>Black (white available)</td><td>White (reflective)</td></tr>
<tr><td>Seams</td><td>Heat-welded</td><td>Taped or glued</td><td>Heat-welded</td></tr>
<tr><td>Grease and chemicals</td><td>Fair</td><td>Poor with oils and grease</td><td>Good</td></tr>
<tr><td>Typical fit</td><td>Warm and mixed climates; most new commercial roofs</td><td>Cold climates; budget-conscious owners</td><td>Restaurants, kitchens, some industrial uses</td></tr>
<tr><td>Relative cost</td><td>Moderate</td><td>Often lowest</td><td>Highest of the three</td></tr></tbody></table>
<h2>How to choose</h2><ul><li><b>Climate and energy:</b> a white membrane reflects sunlight and can lower cooling loads in hot regions. Some local energy codes require a reflective ("cool") roof on low-slope commercial buildings.</li><li><b>Roof traffic:</b> if HVAC techs are on the roof often, ask about thicker membranes and walkway pads.</li><li><b>Exhaust and grease:</b> kitchen exhaust can damage EPDM and TPO; PVC or a protective pad near fans is common.</li><li><b>Attachment:</b> membranes can be mechanically fastened, fully adhered or ballasted. Wind exposure, deck type and budget decide which.</li><li><b>Insulation:</b> a replacement is often the time to add insulation under the membrane to meet current energy code.</li></ul>
<h2>Questions for bidders</h2><ul><li>What membrane thickness (mils) and attachment method are you quoting?</li><li>Is this a manufacturer-warranted system, and for how many years?</li><li>Will you remove the existing roof or recover over it, and did you take core samples to check for wet insulation?</li></ul>
<p>More: <a href="/flat-roof-types/">flat roof types</a>, <a href="/commercial-roof-coatings/">roof coatings</a> and <a href="/commercial-roofing/">commercial roofing</a>.</p>""",
 "TPO vs EPDM vs PVC", "roofsky",
 [("Is TPO better than EPDM?", "Neither is best everywhere. TPO is reflective with welded seams and suits hot climates. EPDM has a long track record and suits colder climates and tighter budgets."),
  ("Which flat roof membrane lasts longest?", "Lifespans overlap and depend heavily on installation, thickness and maintenance. Ask each bidder what warranty term the manufacturer will issue for the exact system quoted."),
  ("Why do restaurants use PVC roofs?", "PVC resists grease and many chemicals better than TPO or EPDM, which matters near kitchen exhaust fans."),
  ("Can a new membrane go over the old roof?", "Sometimes. Codes usually limit the number of roof layers, and wet insulation must be removed first. Core samples or a moisture survey tell you what's under there.")],
 "Single-ply membranes compared for commercial roofs.",
 ["/flat-roof-types/", "/commercial-roofing/", "/commercial-roof-coatings/", "/commercial-roof-replacement-cost/"]),

("/commercial-roof-replacement-cost/", "Commercial Roof Replacement Cost 2026: Per Sq Ft, by Size &amp; State", "How much does a commercial roof replacement cost?",
 "2026 commercial roof replacement cost: about $9.40 to $15.40 per sq ft for TPO, EPDM or PVC with tear-off and insulation. Costs by building size, system and state.",
 "Real 2026 numbers per square foot, by roof system, building size and state, plus what drives the price in each bid.",
 """<div class="callout quick"><b>Quick answer:</b> A commercial flat roof replacement with a single-ply membrane (TPO, EPDM or PVC) costs about <b>$9.40 to $15.40 per square foot</b> on 2026 national averages, including tear-off and code-required insulation. That's roughly <b>$94,000 to $154,000 for a 10,000 sq ft building</b>. A recover over a dry existing roof runs about <b>$4.15 to $6.45 per sq ft</b>, and a multi-ply modified bitumen roof about <b>$15.60 to $20.20 per sq ft</b> with tear-off. <span class="src">Source: <a href="https://roofobservations.com/single-ply-roof-cost-guide/" rel="nofollow noopener">Roof Observations, 2026 single-ply national averages</a>; <a href="https://roofobservations.com/modified-bitumen-roof-cost/" rel="nofollow noopener">Roof Observations, modified bitumen</a>.</span></div>
<h2>Commercial roof cost per square foot, by system</h2>
<table><thead><tr><th>Roof system</th><th>Recover (over existing roof)</th><th>Full replacement (tear-off + insulation)</th></tr></thead><tbody>
<tr><td>TPO (60-mil)</td><td>$4.55 to $5.35</td><td>$9.80 to $14.30</td></tr>
<tr><td>EPDM (60-mil)</td><td>$4.85 to $5.60</td><td>$10.10 to $14.55</td></tr>
<tr><td>PVC (60-mil)</td><td>$5.85 to $6.10</td><td>$13.20 to $15.00</td></tr>
<tr><td>Modified bitumen (2 to 3 ply)</td><td>$9.00 to $12.60</td><td>$15.60 to $20.20</td></tr>
</tbody></table>
<p><span class="src">Source: <a href="https://roofobservations.com/single-ply-roof-cost-guide/" rel="nofollow noopener">Roof Observations</a> (single-ply, ballasted to fully adhered, R-25 to R-30 insulation); <a href="https://roofobservations.com/modified-bitumen-roof-cost/" rel="nofollow noopener">Roof Observations</a> (modified bitumen), national averages updated January 2026.</span> Ranges run from ballasted (cheapest) to fully adhered (most expensive). Details by thickness and attachment are in <a href="/commercial-single-ply-roof-cost/">TPO, EPDM and PVC roof cost</a> and <a href="/commercial-modified-bitumen-roof/">modified bitumen roofing</a>.</p>
<h2>Commercial roof replacement cost by building size</h2>
<p>Multiply the roof area (not the floor area, though on a one-story flat-roof building they're close) by the price per square foot. Using the single-ply national averages above:</p>
<table><thead><tr><th>Roof area</th><th>Recover ($4.15 to $6.45)</th><th>Tear-off and replace ($9.40 to $15.40)</th></tr></thead><tbody>
<tr><td>5,000 sq ft (small retail, restaurant)</td><td>$20,750 to $32,250</td><td>$47,000 to $77,000</td></tr>
<tr><td>10,000 sq ft (strip center bay, church, office)</td><td>$41,500 to $64,500</td><td>$94,000 to $154,000</td></tr>
<tr><td>25,000 sq ft (school wing, small warehouse)</td><td>$103,750 to $161,250</td><td>$235,000 to $385,000</td></tr>
<tr><td>50,000 sq ft (warehouse, big-box)</td><td>$207,500 to $322,500</td><td>$470,000 to $770,000</td></tr>
<tr><td>100,000 sq ft (distribution center)</td><td>$415,000 to $645,000</td><td>$940,000 to $1,540,000</td></tr>
</tbody></table>
<p>Very large roofs often come in lower per square foot because setup, cranes and mobilization are spread over more area, while small, cut-up roofs with many HVAC units and drains cost more per square foot.</p>
<h2 id="solar">Roof + solar on commercial buildings</h2>
<p>If solar panels are going on the building in the next few years, plan the roof and the array as one project. A solar array has a useful economic life of 25 years or more, and the roof under it should match or outlast it. Taking an array off to replace the roof, then putting it back, is often cost-prohibitive, so the best time to install solar is right after a new roof.</p>
<ul><li><b>Roof life left.</b> If the membrane has less life left than the array (about 25 years), replace or recover it first. A core cut or moisture survey shows whether the insulation is dry enough to keep.</li>
<li><b>Weight.</b> Ballasted racking, which is held down by concrete blocks instead of bolts, can add up to 5 pounds per square foot. A structural engineer should confirm the deck and framing can carry it.</li>
<li><b>Protect the membrane.</b> Ballasted systems should sit on a protection or separation sheet, and roof manufacturers may require it for warranty coverage. Walkway pads and a hard cover board help where crews walk.</li>
<li><b>Fire access.</b> Plan about a 4-foot clear path around the roof edges and 8-foot-wide pathways between arrays for smoke ventilation, then check the local fire code.</li>
<li><b>Warranty.</b> Ask for a roof warranty that lasts as long as the array is expected to, and get it in writing who pays to remove and reset panels if the roof leaks.</li></ul>
<p><span class="src">Source: <a href="https://www.gaf.com/en-us/blog/building-science/roof-design-considerations-when-incorporating-solar-49b20371-7654-49fd-9cf6-244ef3df979d" rel="nofollow noopener">GAF Building Science, roof design considerations when incorporating solar</a> (2019; check current code).</span></p>
<p><b>The federal deadline is close.</b> Business solar under 1 megawatt (AC) can still earn a 30% federal credit, but a project that starts construction now has to be running by <b>December 31, 2027</b>. If the roof has to come first, the roofing contract needs to be signed early enough to leave time for the array. <span class="src">Source: <a href="https://www.law.cornell.edu/uscode/text/26/48E" rel="nofollow noopener">26 U.S.C. &sect; 48E</a>; <a href="https://www.irs.gov/pub/irs-drop/n-25-42.pdf" rel="nofollow noopener">IRS Notice 2025-42</a>.</span></p>
<h3>Commercial solar rules by state: Florida and Pennsylvania to Massachusetts</h3>
<table><thead><tr><th style="overflow-wrap:normal;hyphens:manual">State</th><th>Net metering size limit for a business</th><th>How extra power is credited</th></tr></thead><tbody>
<tr><td style="overflow-wrap:normal;hyphens:manual">Pennsylvania</td><td>Up to 3 MW per non-residential service location (up to 5 MW in some cases; 500 kW and up needs PUC approval)</td><td>Full retail rate up to your usage, extra kWh carry forward; leftover credit is paid at the price to compare at year end</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">New Jersey</td><td>Net metered non-residential projects up to 5 MW in the ADI program; larger ones go to the Competitive Solar Incentive</td><td>ADI pays per SREC-II: $110 for rooftop, carport or canopy under 1 MW and $100 from 1 to 5 MW; ground mounts get $90 and $85 (BPU order of May 21, 2026, which kept these values)</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">Delaware</td><td>Up to 2 MW per Delmarva meter, 500 kW per co-op or municipal utility meter</td><td>Extra kWh become credits that carry to later bills and later years, valued at supply and distribution charges since January 1, 2024</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">Florida</td><td>Up to 2 MW with investor-owned utilities; over 100 kW, the utility can require up to $2 million of liability insurance</td><td>Credited against the next month's use for up to 12 months, then paid out at year end at a lower rate</td></tr>
<tr><td style="overflow-wrap:normal;hyphens:manual">Massachusetts</td><td>SMART program, 2027 applications open January 4, 2027</td><td>Paid per kWh by system size, with a $0.03 per kWh adder for solar on a building</td></tr>
</tbody></table>
<p><span class="src">Sources: <a href="https://law.cornell.edu/regulations/pennsylvania/52-Pa-Code-SS-75-13" rel="nofollow noopener">52 Pa. Code &sect; 75.13</a>; <a href="https://www.nj.gov/bpu/pdf/New%20Jersey%20Solar%20Factsheet_FINAL.pdf" rel="nofollow noopener">NJ BPU solar fact sheet</a>; <a href="https://law.justia.com/codes/delaware/title-26/chapter-10/section-1014/" rel="nofollow noopener">26 Del. C. &sect; 1014</a>; <a href="https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-25-6-065" rel="nofollow noopener">Fla. Admin. Code 25-6.065</a>; <a href="https://www.mass.gov/doc/smart-30-py27-annual-report/download" rel="nofollow noopener">Massachusetts SMART 2027 program year report</a>.</span></p>
<p>On a 50,000 sq ft warehouse, a full tear-off and replacement runs about $470,000 to $770,000 on the national averages above, so doing the roof and the array in one plan avoids paying for a second removal later. See <a href="/replace-roof-before-solar/">replacing a roof before solar</a>.</p>
<p class="chips"><a class="chip" href="#quote" data-pre="comsolar">Commercial roof + solar project &rarr;</a></p>
<h2>Commercial roof replacement cost by state</h2>
<p>Typical price for a 10,000 sq ft single-ply tear-off and replacement, scaled from the national averages by each state's overall price level (U.S. Bureau of Economic Analysis Regional Price Parities) and rounded to $100. Treat it as a rough budget, not a quote; union labor, building height and access can move it a lot. Click a state for local roofers and licensing rules.</p>
""" + _state_cost_table("Commercial roof cost", 124000, 94000, 154000) + """
<h2 id="insulation">The insulation your code may add to the price</h2>
<p>Insulation is a big reason a tear-off costs about twice as much as a recover. These are the usual minimum levels above the deck on a non-residential roof:</p>
<table><thead><tr><th>State</th><th>Minimum R-value above the deck</th></tr></thead><tbody>
<tr><td>Pennsylvania, New Jersey, Delaware, New York, Connecticut, Rhode Island, Massachusetts, New Hampshire, Maryland</td><td>R-30</td></tr>
<tr><td>Florida, Miami area (climate zone 1)</td><td>R-20</td></tr>
<tr><td>Florida, rest of the state (climate zone 2)</td><td>R-25</td></tr>
<tr><td>Texas</td><td>R-25, or R-30 in zone 4</td></tr>
<tr><td>Illinois, Michigan, Wisconsin</td><td>R-30, or R-35 in northern Michigan</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://www.gaf.com/en-us/document-library/documents/technical-bulletins-&-notes/minimum-r-value-requirements-by-state-tech-note.pdf" rel="nofollow noopener">GAF, minimum R-value requirements by state (September 2025)</a>.</span> The building department has the last word. In Philadelphia, sound insulation above the deck can stay, but insulation that is wet, damaged or removed has to be replaced to the current energy code, unless parapets, curbs or door sills leave no room for the extra height. <span class="src">Source: <a href="https://www.phila.gov/media/20250519125910/PB_004_FAQ-Roof-Covering-Replacement_-Energy-Code-2021-code.pdf" rel="nofollow noopener">Philadelphia L&amp;I, roof covering replacement FAQ</a>.</span> Ask each bidder to list the R-value they priced; a bid that leaves insulation out will look cheap until the permit review.</p>
<h2 id="florida-25">Florida: repairing 25% or more of a commercial roof</h2>
<p>If the roof was built or replaced to the 2007 Florida Building Code or later, a repair to 25% or more of it only has to bring that part up to today's code. The rest can stay, and cities can't add a stricter local version. Older roofs don't get that exception, so find the last roof permit before you budget. <span class="src">Source: <a href="https://m.flsenate.gov/statutes/553.844" rel="nofollow noopener">Florida Statutes s. 553.844(5) (2026)</a>.</span></p>
<h2 id="tax">Can you write off a commercial roof in one year?</h2>
<p>Possibly. The IRS lets a business elect to deduct a new roof on an existing non-residential building under <b>Section 179</b> in the year it goes into service, instead of spreading it over decades. For 2026 the limit is <b>$2,560,000</b>, and it shrinks once you place more than $4,090,000 of qualifying property in service. The deduction can't be more than your business income, but the unused part carries forward. <span class="src">Source: <a href="https://www.irs.gov/pub/irs-prior/p946--2025.pdf" rel="nofollow noopener">IRS Publication 946</a>; <a href="https://www.irs.gov/pub/irs-drop/rp-25-32.pdf" rel="nofollow noopener">IRS Rev. Proc. 2025-32</a>.</span></p>
<p>On the national averages above, even a 100,000 sq ft tear-off ($940,000 to $1,540,000) fits under the limit. Apartment buildings are residential property and don't fall under this rule, and landlords face extra tests, so check with your accountant before the work is scheduled.</p>
<h2>What drives the price in each bid</h2><ul><li><b>Roof system:</b> TPO, EPDM, PVC, modified bitumen, built-up, metal or a coating. See <a href="/tpo-vs-epdm/">TPO vs EPDM vs PVC</a>.</li><li><b>Tear-off or recover:</b> removing old layers costs about $1 to $2 per sq ft more but finds wet insulation and deck damage. Codes limit how many layers you can have. See <a href="/commercial-roof-recover/">commercial roof recover</a>.</li><li><b>Insulation:</b> energy codes usually require added insulation on a full replacement, which is why tear-off prices roughly double. Tapered insulation fixes ponding water.</li><li><b>Deck repairs:</b> rusted metal deck or rotted wood is priced per unit once exposed. Ask for those unit prices in the bid.</li><li><b>Penetrations and details:</b> HVAC curbs, drains, skylights, parapet walls and edge metal add labor.</li><li><b>Access and height:</b> cranes, hoists, street permits and working around tenants or business hours.</li><li><b>Warranty level:</b> a manufacturer's 20 or 30-year NDL system warranty requires specific materials and inspections, which raises cost. See <a href="/commercial-roof-warranty/">commercial roof warranties</a>.</li></ul>
<h2>How to compare bids</h2><ol><li>Give every bidder the same scope, ideally in writing.</li><li>Ask for core samples or an infrared or moisture survey so everyone prices the same conditions.</li><li>Get unit prices for deck and insulation replacement.</li><li>Confirm who pulls the permit and who handles HVAC disconnects.</li><li>Check the contractor's license and insurance with your state. See <a href="/commercial-roofing-contractor/">choosing a commercial roofing contractor</a>.</li></ol>
<h2>Repair, coat or replace?</h2><p>If the insulation is mostly dry and the membrane is sound, a repair, a recover or a <a href="/commercial-roof-coatings/">restoration coating</a> can extend the roof's life for well under half the cost of a tear-off. Widespread wet insulation or repeated leaks usually mean replacement. To spread the cost over several years, see <a href="/commercial-roof-budget/">budgeting for a commercial roof</a>; for upkeep, the <a href="/commercial-roof-maintenance/">maintenance checklist</a>.</p>
<h2>Get real numbers for your building</h2><p>National averages only get you a budget. Bedrock Roof connects owners and managers of offices, retail, warehouses, churches, apartments and HOAs with independent commercial roofers who can measure the roof, take cores and give you a written price. Choose "Commercial" on the <a href="#quote">free quote form</a>.</p>""",
 "Commercial roof cost", "crew1",
 [("How much does a commercial roof replacement cost per square foot?", "About $9.40 to $15.40 per square foot for a TPO, EPDM or PVC roof with tear-off and code insulation, on 2026 national averages (Roof Observations). A recover over a dry existing roof runs about $4.15 to $6.45 per square foot."),
  ("How much does it cost to replace a 10,000 sq ft commercial roof?", "Roughly $94,000 to $154,000 for a single-ply tear-off and replacement on national averages, or about $41,500 to $64,500 for a recover if the existing roof and insulation are dry."),
  ("What is the cheapest commercial roof replacement?", "A ballasted EPDM or TPO system, or a recover or coating over a sound, dry roof. Ballasted systems need a structure that can carry the stone and usually get shorter warranties."),
  ("How is commercial roofing priced?", "Usually per square foot or per square (100 square feet), plus line items for tear-off, insulation, deck repairs, flashing and edge metal."),
  ("Why are commercial roof bids so different?", "Bidders often assume different scopes, such as recover vs tear-off, insulation thickness or warranty level. Give everyone the same written scope."),
  ("Can roof replacement be deducted for a business?", "Often, yes. A new roof on an existing non-residential building can qualify for the Section 179 deduction, up to $2,560,000 for tax years beginning in 2026 and limited to business income. Apartment buildings don't qualify under that rule. Ask your accountant how it applies to you."),
  ("How much insulation does a commercial roof replacement need?", "Commonly R-30 above the deck from Delaware to New Hampshire, and R-20 to R-25 in Florida. Your building department confirms the number and any exception.")],
 "Per sq ft, by building size, system and state.",
 ["/commercial-single-ply-roof-cost/", "/commercial-roof-recover/", "/commercial-roof-budget/", "/commercial-roofing/"]),

("/commercial-roof-leak/", "Commercial Roof Leak: What to Do First | Bedrock Roof", "Commercial or flat roof leak: what to do first",
 "Steps for property managers when a commercial or flat roof leaks: protect people and equipment, document, find the source, temporary repairs and warranty claims.",
 "Leaks on flat roofs are hard to trace because water travels. Here's how to respond quickly and in the right order.",
 """<div class="callout quick"><b>Quick answer:</b> Protect people and equipment first, then document the leak with photos, times and weather. Check for clogged drains and ponding water, which cause many flat-roof leaks. If the roof is under a manufacturer or contractor warranty, call the warranty holder before anyone else works on it, so the warranty isn't voided. Water travels under membranes, so the leak inside is often not directly under the hole.</div>
<h2>First hour</h2><ol><li>Move people away, and shut off power to anything wet if you can do it safely.</li><li>Contain the water with bins, tarps and plastic sheeting.</li><li>A bulging ceiling is holding water. Keep people out from under it.</li><li>Photograph the ceiling, the floor and any stains. Write down the time and the weather.</li><li>If the roof is safe to walk, have maintenance check the drains and scuppers for clogs. Never do this in a storm or on snow and ice.</li></ol>
<h2>The first two days: dry it or throw it out</h2>
<p>The EPA's guide for commercial buildings is built around drying wet materials within <b>24 to 48 hours</b> to prevent mold:</p>
<table><thead><tr><th>Wet with clean water</th><th>What the EPA says</th></tr></thead><tbody>
<tr><td>Ceiling tiles</td><td>Throw out and replace</td></tr>
<tr><td>Fiberglass or cellulose insulation</td><td>Throw out and replace</td></tr>
<tr><td>Drywall</td><td>Can dry in place if it isn't swollen and the seams are intact; otherwise replace</td></tr>
<tr><td>Carpet</td><td>Extract the water, then dry with fans and dehumidifiers within 24 to 48 hours</td></tr>
<tr><td>Concrete or block</td><td>Extract the water, then dry with fans, heaters or dehumidifiers</td></tr></tbody></table>
<p><span class="src">Source: <a href="https://epa.gov/mold/mold-remediation-schools-and-commercial-buildings-guide-chapter-4" rel="nofollow noopener">EPA, Mold Remediation in Schools and Commercial Buildings</a>.</span> Take photos before anything goes in the dumpster.</p>
<h2>What the timing of the leak tells you</h2>
<table><thead><tr><th>It leaks when...</th><th>Check first</th></tr></thead><tbody>
<tr><td>Rain comes with wind</td><td>Wall flashing, parapet caps, edge metal, rooftop unit curbs</td></tr>
<tr><td>Any steady rain falls</td><td>Seams, punctures, drains</td></tr>
<tr><td>A day or more after rain</td><td>Ponding water, or wet insulation slowly draining</td></tr>
<tr><td>Snow melts</td><td>Frozen drains, flashing at drifts and walls</td></tr>
<tr><td>The weather is dry</td><td>Air conditioner drain lines, plumbing or condensation, not the roof</td></tr></tbody></table>
<p>Water can travel a long way across the deck, so the drip is a clue, not the address.</p>
<h2>Finding wet insulation without tearing up the roof</h2>
<ul><li><b>Infrared scan:</b> wet areas hold heat after sunset and show up warm at night.</li><li><b>Nuclear gauge:</b> readings on a grid, usually every 5 to 10 feet.</li><li><b>Electrical impedance scanner:</b> compares moisture across the roof without cutting it.</li></ul>
<p>All three only point to likely wet spots. Core cuts have to confirm them, so be wary of a report with no cores. <span class="src">Source: <a href="https://professionalroofing.net/articles/article/5681" rel="nofollow noopener">Professional Roofing, Surveying roof moisture</a>.</span> An infrared or moisture scan runs about $1,000 to $3,000 or more. <span class="src">Source: <a href="https://www.officefinder.com/officeblog/commercial-roof-inspection-cost-in-2026-what-to-expect/" rel="nofollow noopener">OfficeFinder, 2026</a>.</span> That is cheap next to replacing a roof that only has one wet corner.</p>
<h2>What does the repair cost?</h2>
<p>For a small flat roof, national averages put a minor seal-up at $150 to $500, most leak repairs at $500 to $1,200, and larger leaks with structural damage at $1,200 to $3,000. Many contractors charge $200 to $300 for an emergency visit. <span class="src">Source: <a href="https://homeguide.com/costs/flat-roof-repair-cost" rel="nofollow noopener">HomeGuide, flat roof repair</a>.</span> These lean on homes and small buildings, so expect more on a large or tall building. If wet insulation is widespread, patching stops making sense: see <a href="/commercial-roof-repair-or-replace/">repair or replace a commercial roof</a>.</p>
<h2>Warranty and lease: who to call</h2><ul><li><b>Under warranty?</b> Call the warranty holder before anyone else touches the roof. Many warranties only allow approved contractors to make repairs. See <a href="/commercial-roof-warranty/">commercial roof warranties</a>.</li>
<li><b>Tenant?</b> Tell the landlord in writing the same day, with photos, and check who the lease makes responsible for the roof.</li>
<li><b>Solar panels over the leak?</b> Call the solar company too. Panels may have to be moved to reach the membrane, and that is electrical work.</li></ul>
<h2>Will insurance cover a commercial roof leak?</h2>
<p>It depends on how the water got in. The common "special form" commercial policy has three rules that decide many leak claims:</p>
<ul><li><b>Rain damage inside</b> is covered only if a covered cause, such as wind or hail, first damaged the roof or walls and let the rain in. Damage from thawing snow or ice on the building is an exception.</li>
<li><b>Slow leaks</b> that go on for 14 days or more are excluded. Dated photos and quick action protect you.</li>
<li><b>Wear and tear, rust, decay and poor maintenance</b> are excluded.</li></ul>
<p><span class="src">Source: <a href="https://ogs.ny.gov/system/files/documents/2021/09/cp10300917-sample.pdf" rel="nofollow noopener">ISO form CP 10 30 09 17 (sample)</a>.</span> So ask the roofer to write down what opened the roof, with photos, before the repair covers it up. Your own policy may differ. More: <a href="/commercial-roof-insurance-claim/">commercial roof insurance claims</a>.</p>
<h2>Preventing the next one</h2><p>Twice-yearly inspections and after-storm checks catch most problems early. Use our <a href="/commercial-roof-maintenance/">commercial roof maintenance checklist</a>.</p>""",
 "Commercial roof leak", "crew3",
 [("Why does my flat roof leak only sometimes?", "Leaks that appear with wind-driven rain or heavy storms often come from flashing, edges or HVAC curbs. Leaks after any rain often point to drains, seams or punctures."),
  ("How much does it cost to find a leak in a commercial roof?", "An infrared or moisture scan runs about $1,000 to $3,000 or more. Core cuts should confirm what the scan shows before you pay for repairs."),
  ("Does insurance cover a commercial roof leak?", "Often only if a covered event such as wind or hail opened the roof first. Common policy forms exclude wear and tear, poor maintenance and leaks that continue for 14 days or more. Check your own policy."),
  ("Is the leak above where the water drips?", "Not always. Water can travel across the deck or through insulation before it shows up inside."),
  ("Should I call the original installer?", "If the roof is under warranty, yes. Repairs by others can void some warranties."),
  ("How fast should a commercial leak be fixed?", "As soon as possible. Wet insulation loses value and can lead to deck rust or rot and mold.")],
 "Protect, document, trace the source and use the warranty.",
 ["/commercial-roof-maintenance/", "/commercial-roofing/", "/roof-leak/", "/commercial-roof-warranty/"]),

("/commercial-roof-warranty/", "Commercial Roof Warranties Explained | Bedrock Roof", "Commercial roof warranties: manufacturer vs. contractor",
 "How commercial roof warranties work: manufacturer NDL system warranties, material-only warranties, contractor workmanship warranties, and what voids them.",
 "A commercial roof warranty is only as useful as its fine print. Here's what the common types cover.",
 """<div class="callout quick"><b>Quick answer:</b> Commercial roofs usually carry two kinds of warranty. A manufacturer warranty covers materials and, in the stronger "system" or "no dollar limit" (NDL) versions, the cost of repairing leaks caused by materials or installation, for a set number of years. A contractor workmanship warranty covers installation errors, often for a shorter period. Read both, since exclusions and maintenance requirements decide whether they pay.</div>
<h2>Common warranty types</h2>
<table><thead><tr><th>Type</th><th>Usually covers</th><th>Watch for</th></tr></thead><tbody>
<tr><td>Material-only</td><td>Defective membrane or components</td><td>May not cover labor to fix leaks</td></tr>
<tr><td>System / NDL</td><td>Leak repairs from materials or workmanship, no dollar cap</td><td>Requires approved contractor, specific materials and a final inspection</td></tr>
<tr><td>Contractor workmanship</td><td>Installation mistakes</td><td>Often shorter; only as good as the contractor's staying power</td></tr></tbody></table>
<h2>What commonly voids or limits coverage</h2><ul><li>Repairs or new penetrations by unauthorized contractors.</li><li>Skipped maintenance, like clogged drains or debris left on the roof.</li><li>Damage from foot traffic, other trades or rooftop equipment.</li><li>Severe weather beyond stated wind speeds; check the wind rating.</li><li>Not registering the warranty or paying the issuing fee.</li></ul>
<h2>Tips before you sign</h2><ul><li>Ask for a sample warranty document from the manufacturer, not a brochure.</li><li>Confirm the term, wind speed rating and whether it transfers if you sell.</li><li>Keep inspection and maintenance records on file.</li></ul>
<p>Homeowner version: <a href="/roof-warranty/">residential roof warranties</a>.</p>""",
 "Commercial warranty", "roofsky",
 [("What is an NDL roof warranty?", "No Dollar Limit: a manufacturer system warranty that pays for covered leak repairs without a cap on the dollar amount, for its term."),
  ("Who issues a commercial roof warranty?", "The membrane manufacturer issues the material or system warranty; the installing contractor issues the workmanship warranty."),
  ("Does maintenance affect my roof warranty?", "Often yes. Many warranties require reasonable maintenance and may exclude damage from clogged drains or debris."),
  ("Can I transfer a commercial roof warranty?", "Some are transferable with notice and a fee. Check the terms before you sell.")],
 "Manufacturer vs contractor, NDL and what voids coverage.",
 ["/commercial-roofing/", "/commercial-roof-maintenance/", "/roof-warranty/", "/tpo-vs-epdm/"]),

("/hoa-roof-replacement/", "HOA and Condo Roof Replacement: A Board's Guide | Bedrock Roof", "HOA and condo roof replacement: a guide for boards",
 "How HOA and condo boards can plan a roof replacement: reserve studies, who is responsible, bidding, communicating with owners, insurance and scheduling.",
 "Replacing roofs across a community is a big project. Here's how boards and managers keep it organized and fair.",
 """<div class="callout quick"><b>Quick answer:</b> Read the governing documents first to see whether the association or each owner is responsible for roofs. Then get a roof-by-roof condition report, compare it with the reserve study, and decide what to phase. Bid one written scope to at least three roofers. Two outside rules now push the timing: Fannie Mae's minimum reserve line for condo projects rises from 10% to 15% of budgeted assessments for loan applications from January 4, 2027, and states such as Florida and New Jersey require reserve studies. <span class="src">Sources: <a href="https://www.jdsupra.com/legalnews/client-alert-fannie-mae-announces-5098877/" rel="nofollow noopener">client alert on Fannie Mae LL-2026-03</a>; <a href="https://www.nj.gov/dca/codes/forms/pdf_pred/str_int_cap_res_faq.pdf" rel="nofollow noopener">NJ DCA reserve study FAQ</a>.</span></div>
<h2>1. Know who is responsible</h2><p>The declaration (CC&amp;Rs) and bylaws decide it, and state law can add to them, especially for condos. Look for three phrases: "common elements," "limited common elements" and "maintenance responsibility." A common result is that a condo association replaces the roofs, while a townhouse or single-family association may leave them to owners. If the documents conflict, ask the association's attorney before you bid, not after an owner objects.</p>
<h2 id="cost">2. Put a number on it</h2>
<p>Asphalt shingle replacement runs about $4 to $11 per square foot nationally, or $400 to $1,100 per roofing square (100 square feet). <span class="src">Source: <a href="https://www.angi.com/articles/how-much-does-roof-replacement-cost.htm" rel="nofollow noopener">Angi, updated October 2026</a>.</span> Here is what that means for a sample community of 12 buildings with 60 squares of roof each:</p>
<table><thead><tr><th>Plan</th><th>Squares per year</th><th>Cost per year at $400 to $1,100</th></tr></thead><tbody>
<tr><td>All 12 buildings in one year</td><td>720</td><td>$288,000 to $792,000</td></tr>
<tr><td>6 buildings a year for 2 years</td><td>360</td><td>$144,000 to $396,000</td></tr>
<tr><td>3 buildings a year for 4 years</td><td>180</td><td>$72,000 to $198,000</td></tr>
</tbody></table>
<p class="small">Our arithmetic, before price increases, decking repairs and gutters. Flat-roofed condo buildings cost more per square foot; see <a href="/commercial-roof-replacement-cost/">commercial roof replacement cost</a>.</p>
<p>Phasing spreads the bill, but you pay to bring crews back each time and later phases may cost more. Ask bidders for both prices: everything at once, and a phased price with a written cap on yearly increases.</p>
<h2 id="reserves">3. Check the reserve rules</h2>
<table><thead><tr><th>Rule</th><th>What it means for a roof</th></tr></thead><tbody>
<tr><td><b>Florida condos and co-ops, 3 or more habitable stories</b></td><td>The structural integrity reserve study must cover the roof and is repeated at least every 10 years. The deadline for a first study was moved to December 31, 2025. Since 2025, owner-controlled associations that need the study can fund these reserves with a loan, line of credit or special assessment if a majority of voting interests approves</td></tr>
<tr><td><b>New Jersey planned developments</b></td><td>A reserve study with a 30-year funding plan is required, unless common area capital assets total under $25,000. An existing association may fund at 85% of a study's plan for up to five fiscal years, but it has to warn owners in bold type of the assessment or loan it expects</td></tr>
<tr><td><b>Fannie Mae condo loans, nationwide</b></td><td>For loan applications dated January 4, 2027 or later, at least 15% of budgeted assessment income must go to reserves, up from 10%. A reserve study can support a different figure, but the budget must use the study's highest recommended amount</td></tr>
</tbody></table>
<p><span class="src">Sources: <a href="https://flsenate.gov/Session/Bill/2022D/5D/Analyses/h0005Dz1.APC.PDF" rel="nofollow noopener">Florida House analysis, HB 5D</a>; <a href="https://flsenate.gov/Committees/BillSummaries/2025/html/913" rel="nofollow noopener">Florida Senate, HB 913 summary</a>; <a href="https://www.nj.gov/dca/codes/forms/pdf_pred/str_int_cap_res_faq.pdf" rel="nofollow noopener">NJ DCA reserve study FAQ</a>; <a href="https://www.jdsupra.com/legalnews/client-alert-fannie-mae-announces-5098877/" rel="nofollow noopener">client alert on Fannie Mae LL-2026-03</a>.</span></p>
<p>The Fannie Mae change matters even if your roofs are fine. On $500,000 of yearly assessments, the minimum goes from $50,000 to $75,000. If the budget falls short, buyers may struggle to get a loan in your community, and that reaches every owner's sale price.</p>
<h2>4. Bid it right</h2>
<ul><li><b>Know if the law requires bids.</b> In Florida a condo association must seek competitive bids when a contract tops 5% of its annual budget including reserves. For a homeowners association the line is 10%. Neither has to take the lowest bid, and there are exceptions such as emergencies. <span class="src">Sources: <a href="https://m.flsenate.gov/Statutes/718.3026" rel="nofollow noopener">Fla. Stat. 718.3026</a>; <a href="https://m.flsenate.gov/statutes/720.3055" rel="nofollow noopener">Fla. Stat. 720.3055</a>.</span></li>
<li><b>Write one scope.</b> List the shingle or membrane, approved color, underlayment, flashing, ventilation, gutters, cleanup and warranty.</li>
<li><b>Fix the price of surprises.</b> Get a per-sheet price for rotted decking and a cap the board must approve before going past it.</li>
<li><b>Do one building first.</b> Walk it with the roofer, agree on the standard, then release the rest.</li>
<li><b>Tie payments to finished buildings,</b> not dates, and collect lien waivers with each one. See <a href="/roofing-contract/">what a roofing contract should include</a>.</li>
<li><b>Vet the bidders.</b> Use our <a href="/commercial-roofing-contractor/">commercial contractor checklist</a> and call another association of your size.</li></ul>
<h2 id="insurance">5. Read the master policy before a storm does it for you</h2>
<p>Find out whether the master policy pays <b>replacement cost</b> or <b>actual cash value</b> for roofs. Condo lending rules eased in 2026: roofs must still be insured, but a policy may now settle some roof losses, typically wind and hail, at actual cash value. That can pay well below the price of a new roof, and the association has to find the rest. <span class="src">Source: <a href="https://www.nar.realtor/washington-report/changes-in-condominium-underwriting-guidelines" rel="nofollow noopener">National Association of Realtors</a>.</span></p>
<p>Ask the agent three things: how roofs are valued, what the wind and hail deductible is in dollars, and whether older roofs are treated differently. After a storm, one person should speak for the board. Be wary of anyone going door to door asking individual owners to sign. See <a href="/roofing-scams/">roofing scams</a> and <a href="/commercial-roof-insurance-claim/">commercial roof insurance claims</a>.</p>
<h2 id="solar">6. Decide about solar before the new roofs go on</h2>
<ul><li><b>Shared roofs:</b> if solar for the clubhouse, hallways or a master meter is likely, plan it with the reroof so mounts are flashed once. An array put on two years later can complicate the new roof's warranty.</li>
<li><b>Owners' panels:</b> list which homes already have them. They must come off for the reroof, so settle who pays and give owners time to book their installer. See <a href="/solar-panel-removal-reinstall/">solar panel removal and reinstall</a>.</li>
<li><b>New Jersey limits what a board can refuse.</b> An association can't ban solar on a single-family home's roof that isn't common property, or on many townhouses whose owners are responsible for the roof. Reasonable rules on placement and installers are allowed, but not ones that raise the cost by more than an estimated 10% or stop the panels working at full efficiency. <span class="src">Source: <a href="https://law.justia.com/codes/new-jersey/2013/title-45/section-45-22a-48.2" rel="nofollow noopener">N.J.S.A. 45:22A-48.2</a>.</span></li></ul>
<p>The payoff for shared power is covered in <a href="/apartment-roofing/#solar">solar on apartment roofs</a>.</p>
<p class="chips"><a class="chip" href="#quote" data-pre="comsolar" data-prop="multifamily">Check our community's roofs for solar &rarr;</a></p>
<h2>7. Tell owners early and often</h2>
<table><thead><tr><th>When</th><th>Send</th></tr></thead><tbody>
<tr><td>Before the vote</td><td>The condition report with photos, the bids side by side, and what it costs per unit</td></tr>
<tr><td>30 days out</td><td>Building order, work hours, parking changes and one contact name</td></tr>
<tr><td>48 hours out</td><td>Move cars, clear patios and attics, take fragile items off walls, plan for pets and night-shift sleepers</td></tr>
<tr><td>After each building</td><td>Nail sweep done, how to report damage, and the deadline to do it</td></tr>
</tbody></table>
<p>Then file the permits, warranty, photos and final invoices in one place. The next board will need the installation date for insurance, lenders and the reserve study.</p>""",
 "HOA roof replacement", "home4",
 [("Who pays for roof replacement in an HOA?", "It depends on the governing documents and state law. In many condominiums the association pays from reserves; in many single-family HOAs owners pay."),
  ("Does an HOA need multiple roofing bids?", "Get at least three. In Florida, condo associations must seek competitive bids on contracts over 5% of the annual budget including reserves, and homeowners associations over 10%, with some exceptions. Your own documents may set a stricter rule."),
  ("How much should a condo association keep in reserves for roofs?", "Use a reserve study, because it depends on roof age, size and type. As a floor for condo mortgages, Fannie Mae will look for at least 15% of budgeted assessment income going to reserves on loan applications from January 4, 2027, up from 10%."),
  ("Can an HOA require a specific roof color or material?", "Usually, through architectural guidelines, though some states limit restrictions on certain materials like solar or impact-resistant shingles."),
  ("How long does a community roof project take?", "Each building often takes a few days, weather permitting. A whole community may be phased over weeks or years.")],
 "Responsibility, reserve studies, bidding and owner notices.",
 ["/commercial-roofing/", "/roofing-estimate/", "/insurance-roof-replacement/", "/choosing-a-roofer/"]),
("/free-roof-inspection/", "Free Roof Inspection: Get One From a Local Roofer | Bedrock Roof", "Get a free roof inspection from a local roofer",
 "Request a free, no-obligation roof inspection from an independent local roofer anywhere in the U.S. What's checked, how it works, and what you get afterward.",
 "Tell us about your roof and we'll connect you with an independent local roofer for a free inspection and a written quote.",
 """<div class="callout quick"><b>How it works:</b> fill in the short form on this page (about 30 seconds). We match your request with an independent roofer who serves your ZIP code. They call or text you to set up a time, inspect the roof, and give you their findings and a written quote if work is needed. The inspection is free and you don't have to hire anyone.</div>
<h2>Good times to get a free inspection</h2><ul><li>After hail, high wind or a hurricane, even if you don't see damage from the ground.</li><li>When you find a leak, a ceiling stain or shingles in the yard.</li><li>When the roof is 15 years old or more.</li><li>Before you buy or sell a home.</li><li>If your insurer has asked about your roof's age or condition.</li></ul>
<h2>What the roofer checks</h2><p>Shingles or panels, flashing around chimneys and walls, pipe boots and vents, gutters, signs of hail or wind damage, and the attic if it's accessible. Ask for photos of anything they find. See <a href="/roof-inspection/">what happens during a roof inspection</a>.</p>
<h2>Why use Bedrock Roof</h2><ul><li><b>Free for you.</b> You never pay us. Roofers may pay us for introductions.</li><li><b>One local roofer, not a flood of calls.</b> We try to match each request with one roofer who serves your area.</li><li><b>No pressure.</b> You can get more quotes and take your time. Our <a href="/choosing-a-roofer/">roofer checklist</a> helps you compare.</li></ul>
<p class="small">Bedrock Roof is a referral service, not a roofing contractor. Roofers are independent businesses. Check any contractor's license and insurance before you sign.</p>""",
 "Free roof inspection", "crew2",
 [("Is the roof inspection really free?", "Yes. The roofer we connect you with offers a free inspection and quote, and you never pay Bedrock Roof. You only pay if you choose to hire a roofer for work."),
  ("How soon can someone come out?", "It depends on the roofer's schedule and the weather, especially after big storms. Most roofers reach out within a business day to set a time."),
  ("Will the roofer help with my insurance claim?", "Many roofers document storm damage with photos and an estimate you can give your insurer. Your insurance company decides what's covered."),
  ("Do you inspect commercial roofs?", "Yes. Choose Commercial or Apts / HOA on the form and we'll look for a commercial roofer. See our <a href=\"/commercial-roof-inspection/\">commercial inspection page</a>.")],
 "Request a free inspection from a local roofer.",
 ["/roof-inspection/", "/storm-damage/", "/signs-you-need-a-new-roof/", "/choosing-a-roofer/"]),

("/commercial-roof-inspection/", "Free Commercial Roof Inspection and Quote | Bedrock Roof", "Free commercial roof inspection and quote",
 "Owners and property managers: request a free commercial or flat roof inspection and quote from an independent commercial roofer. What's checked and what to ask for.",
 "For offices, retail, warehouses, churches, apartments, condos and HOAs. We connect you with an independent commercial roofer for a free inspection.",
 """<div class="callout quick"><b>How it works:</b> send the short form on this page with Commercial or Apts / HOA selected. We look for an independent commercial roofer serving your ZIP code, who contacts you to inspect the roof and give you a written report and quote. It's free and there's no obligation.</div>
<h2>What a commercial inspection usually covers</h2><ul><li>Membrane condition, seams and punctures on TPO, EPDM, PVC, modified bitumen or built-up roofs.</li><li>Ponding water, drains, scuppers and gutters.</li><li>Flashing at parapet walls, curbs, HVAC units and other penetrations.</li><li>Roof edges and metal coping.</li><li>Signs of wet insulation; ask whether core samples or an infrared scan are recommended.</li></ul>
<h2>When to request one</h2><ul><li>Twice a year as routine maintenance, ideally spring and fall.</li><li>After hail, high wind or heavy snow.</li><li>When tenants report leaks or stains.</li><li>Before buying a building, renewing insurance or planning a reserve study.</li></ul>
<h2>What to ask for afterward</h2><p>Photos, a written condition report, and options: repair, restoration coating, or replacement, each with scope and warranty. Our guides on <a href="/commercial-roof-replacement-cost/">commercial roof cost drivers</a>, <a href="/tpo-vs-epdm/">TPO vs EPDM vs PVC</a> and <a href="/commercial-roof-warranty/">commercial warranties</a> help you compare.</p>
<p class="small">Bedrock Roof is a referral service, not a roofing contractor. Verify any contractor's license and insurance before signing.</p>""",
 "Commercial inspection", "roofsky",
 [("Is a commercial roof inspection free?", "The commercial roofer we connect you with offers a free inspection and quote. Specialized testing, like an infrared moisture survey, may cost extra; ask first."),
  ("How often should a commercial roof be inspected?", "Most roofing groups recommend twice a year and after major storms."),
  ("Can you help HOAs and apartment owners?", "Yes. Pick Apts / HOA on the form. See our <a href=\"/hoa-roof-replacement/\">HOA roof replacement guide</a>."),
  ("Do I need to be the owner?", "Owners, property managers and board members can all request an inspection.")],
 "Free inspection for commercial, apartment and HOA roofs.",
 ["/commercial-roofing/", "/commercial-roof-maintenance/", "/commercial-roof-leak/", "/tpo-vs-epdm/"]),
]
