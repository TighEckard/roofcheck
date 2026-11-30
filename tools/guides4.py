"""High-intent service hub pages (added 2026-11-30).
Built for searches Google already shows us for in Search Console (e.g. "asphalt roof near me",
"rubber roofing contractors near me", "pvc roofing contractors", "emergency roof tarping",
"roof renewal", "residential roofing"). General statements only; no invented prices or stats."""

FIND = '<p>Looking for a roofer in a specific place? <a href="/roofers/">Find your city or state</a>, or just enter your ZIP code on the form below.</p>'

# Same tuple shape as guides2.G2:
# (path, title tag, h1, meta description, intro, body html, crumb, photo key, faq list, guide-list blurb, related paths)
G4 = [
("/asphalt-shingle-roofing/", "Asphalt Shingle Roofing Near You: Free Repair & Replacement Quotes | Bedrock Roof",
 "Asphalt shingle roofing near you: free repair and replacement quotes",
 "Get a free quote from a local asphalt shingle roofer for a new roof, a re-roof or a shingle repair. What to ask, 3-tab vs architectural, and what a fair quote includes.",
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
<p>Want a ballpark first? Use the <a href="/roof-cost-calculator/">roof cost calculator</a>. Already have a quote? Send it to us and we'll tell you what to ask about it, free.</p>
<h2>Repair or replace your shingle roof?</h2><p>A repair makes sense when damage is limited to one area and the roof has years left. Replacement makes sense when shingles are curling, cracking or shedding granules across the roof, or when leaks keep coming back. See <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a> and <a href="/roof-repair-or-replace/">repair or replace</a>.</p>
{FIND}""",
 "Asphalt shingle roofing", "shingles",
 [("How do I find an asphalt shingle roofer near me?", "Enter your ZIP code on the form on this page. We pass your request to an independent roofer serving your area, who will contact you to set up a free inspection and quote. It's free and there's no obligation."),
  ("How long does an asphalt shingle roof last?", "Roughly 15 to 30 years, depending on the shingle, the installation, attic ventilation and your climate. Heat, hail and high winds shorten it."),
  ("Can new shingles go over old ones?", "Some local codes allow one overlay layer, but many roofers recommend a full tear-off so they can inspect and repair the decking underneath. See our overlay vs tear-off guide."),
  ("Are architectural shingles worth it?", "For most homes, yes. They cost a bit more than 3-tab but usually last longer, look better and resist wind better, and many manufacturers have moved most of their lines to them.")],
 "Free local quotes, 3-tab vs architectural and what a fair quote includes.",
 ["/architectural-vs-3-tab-shingles/", "/roof-replacement-cost/", "/roof-overlay-vs-tear-off/", "/impact-resistant-shingles/"]),

("/flat-roof-repair/", "Flat Roof Repair & Replacement: Rubber (EPDM), TPO & PVC Roofers | Bedrock Roof",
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

("/roof-restoration/", "Roof Restoration & Roof Renewal Treatments: Do They Work? | Bedrock Roof",
 "Roof restoration and roof renewal treatments: do they work?",
 "Roof renewal sprays, rejuvenators, roof coatings and tile restoration explained: what they can and can't do, when they make sense, and when you need a new roof instead.",
 "Restoration can add years to some roofs and is a waste of money on others. Here's how to tell the difference.",
 f"""<div class="callout quick"><b>Quick answer:</b> "Roof restoration" covers several different things: spray-on shingle rejuvenators (often sold as "roof renewal"), coatings for flat and metal roofs, and cleaning and resealing for tile roofs. They can make sense on a roof that is still structurally sound and not leaking. They can't fix rotten decking, failed flashing, hail damage or shingles that are already cracking and shedding granules. Get an independent inspection before you pay for one.</div>
<h2>Types of roof restoration</h2><ul>
<li><b>Shingle rejuvenation ("roof renewal") sprays</b>: oil-based treatments sprayed on asphalt shingles to restore flexibility. Results depend heavily on the product and the roof's condition. Ask what the treatment's warranty covers and whether it affects your shingle manufacturer's warranty.</li>
<li><b>Roof coatings</b>: silicone, acrylic or polyurethane coatings over flat, low-slope and metal roofs to seal and reflect heat. Common on commercial buildings. See <a href="/commercial-roof-coatings/">coating vs replacement</a>.</li>
<li><b>Tile restoration</b>: cleaning, replacing cracked tiles and repairing underlayment and flashing. Tile often outlasts the underlayment beneath it. See <a href="/tile-roof/">tile roofs</a>.</li>
<li><b>Cleaning</b>: removing algae and moss with a soft wash, not a pressure washer. See <a href="/roof-algae-black-streaks/">black streaks</a>.</li></ul>
<h2>When restoration can make sense</h2><ul><li>The roof is dry inside, with no active leaks.</li><li>The decking is solid and the flashing is intact.</li><li>The surface is aging but not cracked, curled or bare.</li><li>For coatings: the membrane and insulation underneath are mostly dry.</li></ul>
<h2>When you need a new roof instead</h2><ul><li>Leaks in more than one place, or leaks that keep coming back.</li><li>Soft spots, sagging or rotten decking.</li><li>Shingles curling, cracking or missing across the roof, or heavy granule loss.</li><li>Storm damage, which may be an insurance matter rather than a maintenance one.</li></ul>
<p>See <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a> and <a href="/how-long-does-a-roof-last/">how long roofs last</a>.</p>
<h2>Questions to ask before you pay</h2><ol><li>What exactly is the product, and is there independent data on it?</li><li>What does the warranty cover, for how long, and who backs it?</li><li>Will it void the shingle or membrane manufacturer's warranty?</li><li>What repairs are needed first, and are they in the price?</li></ol>
<p>Not sure whether to restore or replace? Request a free inspection below and ask the roofer to price both.</p>
{FIND}""",
 "Roof restoration", "home3",
 [("Does roof renewal spray really work?", "It depends on the product and the roof. It may help an aging but sound shingle roof stay flexible, but it can't repair cracked or missing shingles, leaks, flashing or decking. Get an inspection first and read the warranty carefully."),
  ("Is roof restoration cheaper than replacement?", "Usually, yes, up front. Whether it's better value depends on how many extra years it actually adds. On a roof near the end of its life, the money is often better put toward a replacement."),
  ("Can a commercial roof be restored with a coating?", "Often, if the membrane and insulation are mostly dry and sound. A contractor can check with a moisture survey. Wet insulation usually has to be replaced first."),
  ("Will a roof treatment affect my warranty?", "It can. Ask the shingle or membrane manufacturer, or check the warranty terms, before applying any treatment.")],
 "Renewal sprays, coatings and tile restoration: when they make sense.",
 ["/commercial-roof-coatings/", "/signs-you-need-a-new-roof/", "/roof-repair-or-replace/", "/tile-roof/"]),

("/residential-roofing/", "Residential Roofing: Free Roof Repair & Replacement Quotes | Bedrock Roof",
 "Residential roofing: free roof repair and replacement quotes",
 "Free quotes from independent local roofers for residential roof repair, replacement, inspections and storm damage across the U.S. How it works and what to ask.",
 "Every common home roofing job, and how to get a free quote from a local roofer without being flooded with sales calls.",
 f"""<div class="callout quick"><b>Quick answer:</b> Bedrock Roof is a free referral service. Enter your ZIP code and what's going on with your roof, and we pass your request to an independent roofer serving your area, who contacts you for a free inspection and quote. There's no obligation, and we try to match you with one roofer instead of selling your number to a list.</div>
<h2>Residential roofing services</h2><ul>
<li><b>Roof replacement</b>: asphalt shingle, metal, tile and flat roofs. See <a href="/roof-replacement-cost/">roof replacement cost</a> and the <a href="/roof-cost-calculator/">calculator</a>.</li>
<li><b>Roof repair and leaks</b>: see <a href="/roof-repair-cost/">roof repair cost</a> and <a href="/roof-leak/">roof leak</a>.</li>
<li><b>Free roof inspections</b>: see <a href="/free-roof-inspection/">free roof inspection</a>.</li>
<li><b>Storm and hail damage</b>: see <a href="/emergency-roof-repair/">emergency roof repair</a> and <a href="/hail-damage-roof/">hail damage</a>.</li>
<li><b>Asphalt shingles</b>: see <a href="/asphalt-shingle-roofing/">asphalt shingle roofing</a>.</li>
<li><b>Flat and rubber roofs</b>: see <a href="/flat-roof-repair/">flat roof repair</a>.</li>
<li><b>Gutters, flashing and ventilation</b>: see <a href="/roof-flashing/">flashing</a> and <a href="/roof-ventilation/">ventilation</a>.</li></ul>
<h2>How it works</h2><ol><li>Tell us your ZIP code and what you need (two quick steps).</li><li>An independent local roofer contacts you, usually by phone or text.</li><li>They inspect the roof and give you a written quote. You decide whether to hire them.</li></ol>
<h2>Before you hire any roofer</h2><ul><li>Check the license with your state or local board, and ask for proof of insurance.</li><li>Get at least two or three written quotes for a replacement.</li><li>Don't pay a large deposit up front or sign over your insurance claim.</li></ul>
<p>Our <a href="/choosing-a-roofer/">roofer checklist</a> has the full list. Own a building, apartments or an HOA? See <a href="/commercial-roofing/">commercial roofing</a>.</p>
{FIND}""",
 "Residential roofing", "home1",
 [("Is Bedrock Roof a roofing contractor?", "No. We're a free referral service. We connect you with an independent local roofing contractor, and any work is between you and that contractor."),
  ("How much does a residential roof cost?", "It varies a lot with size, material and location. Our roof cost calculator gives a ballpark from published national data, and a local roofer can give you a written quote after an inspection."),
  ("Which areas do you cover?", "Homeowners anywhere in the United States can send a request. If we can't find a roofer serving your ZIP code, we'll tell you."),
  ("Will lots of companies call me?", "We try to match each request with one local roofer instead of sending your number to a long list.")],
 "Repair, replacement, inspections and storm damage for homes.",
 ["/roof-replacement-cost/", "/free-roof-inspection/", "/choosing-a-roofer/", "/roof-repair-cost/"]),
]
