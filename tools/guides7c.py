"""Roof problem/symptom pages and roofing service pages (added 2026-12-02).
Service cost figures were read from the cited pages on 2026-12-02; problem pages are general practice with links to cost guides."""

def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

def _src(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"

EPA_MOLD = _a("https://www.epa.gov/mold", "U.S. EPA, mold")
HG_SHINGLE = _a("https://homeguide.com/costs/roof-shingle-repair-cost", "HomeGuide, shingle repair cost")
FIXR_ROOF = _a("https://www.fixr.com/costs/repair-roof", "Fixr, roof repair cost, January 2026")
GAF_126 = _a("https://gaf.com/en-us/document-library/documents/technical-bulletins-&amp;-notes/r-126-replacement-of-storm-damaged-shingles.pdf", "GAF bulletin R-126, storm-damaged shingles")
GAF_114 = _a("https://www.gaf.com/en-us/document-library/documents/technical-bulletins-&amp;-notes/r-114-hand-sealing-shingles.pdf", "GAF bulletin R-114, hand-sealing")
IKO_82 = _a("https://www.iko.com/na/document/tbr82-sealant-bond-damages-due-to-high-wind-events-product-bulletin/?doclang=en", "IKO bulletin R-82, wind and sealant bonds")
IKO_HOW = _a("https://www.iko.com/na/blog/how-to-replace-missing-shingles/", "IKO, how missing shingles are replaced")
ARMA_FIX = _a("https://asphaltroofing.org/asphalt-shingle-roofs-are-repairable-what-you-need-to-know/", "Asphalt Roofing Manufacturers Association")
HA_GUT = _a("https://www.homeadvisor.com/cost/gutters/install-gutters-and-downspouts", "HomeAdvisor, 2025 gutter replacement cost")
NW_GUT = _a("https://www.nerdwallet.com/home-ownership/home-improvement/learn/gutters-cost", "NerdWallet, gutter cost (2026)")
HA_SKY = _a("https://homeadvisor.com/cost/doors-and-windows/repair-or-seal-a-skylight", "HomeAdvisor, skylight replacement cost (2024 data)")
ANGI_SKY = _a("https://angi.com/articles/do-i-need-replace-skylights-roof-or-can-i-just-reflash-them.htm", "Angi, replacing vs. reflashing skylights")
HA_SOL = _a("https://www.homeadvisor.com/cost/energy-efficiency/solar-panel-removal-cost", "HomeAdvisor, 2025 solar panel removal cost")
ES_SOL = _a("https://www.energysage.com/solar/solar-panel-roof-replacement/", "EnergySage, roof replacement with solar (2026)")
ANGI_SOF = _a("https://www.angi.com/articles/soffit-replacement-cost.htm", "Angi, soffit replacement cost (2025 data)")
ANGI_SF = _a("https://angi.com/articles/how-much-does-it-cost-repair-fascia-and-soffit.htm", "Angi, soffit and fascia repair cost (2025 data)")
UF_SOF = _a("https://floridabuilding.org/FBC/commission/FBC_0812/HRAC/Task_5_Final_Report-Soffit.pdf", "University of Florida soffit study for the Florida Building Commission (2012, preliminary)")
JLC_SOF = _a("https://www.jlconline.com/how-to/exteriors/securing-soffits_o", "Journal of Light Construction, Securing Soffits")
HG_DECK = _a("https://homeguide.com/costs/cost-to-replace-roof-decking", "HomeGuide, roof decking replacement cost")
ANGI_DECK = _a("https://angi.com/articles/roof-sheathing-cost.htm", "Angi, roof sheathing cost (2026)")
TOH_SKY = _a("https://www.thisoldhouse.com/windows/skylight-installation-cost", "This Old House, skylight cost (2026)")
DOE_SKY = _a("https://www.energy.gov/energysaver/skylights", "U.S. Department of Energy, skylights")
IRS_25C = _a("https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-act-obbb", "IRS, energy credit changes")
ARMA_CLEAN = _a("https://www.asphaltroofing.org/algae-moss-prevention-cleaning-asphalt-roofing-systems/", "Asphalt Roofing Manufacturers Association")
ANGI_CLEAN = _a("https://www.angi.com/articles/what-does-roof-cleaning-cost.htm", "Angi, roof cleaning cost (2026 data)")
HA_CLEAN = _a("https://homeadvisor.com/cost/cleaning-services/clean-a-roof", "HomeAdvisor, roof cleaning cost")

REPAIR_LINK = 'For typical prices, see <a href="/roof-repair-cost/">roof repair cost</a>.'

G7C = [
# ================================================================ PROBLEMS
("/missing-shingles/", "Missing Shingles: What to Do and Repair Cost | Bedrock Roof", "Missing shingles: what to do right now",
 "Shingles blew off your roof? What to do first, whether a few missing shingles mean a leak, matching problems, insurance and when to replace.",
 "Found shingles in the yard after a windy night? Here's how serious it is and what to do today.",
 f"""<div class="callout quick"><b>Quick answer:</b> A few missing shingles is a repair, not a new roof. Get them replaced within days, because the layer underneath isn't meant to be the roof. Call today if you see bare wood, water inside, or gaps in several places. Replacing 3 to 25 shingles runs about $100 to $300, but many roofers have a $150 to $300 minimum, so expect at least that. {_src(HG_SHINGLE)}</div>
<h2>How urgent is it?</h2>
<table><thead><tr><th>What you see from the ground</th><th>How fast to act</th></tr></thead><tbody>
<tr><td>One to a few shingles gone, dark felt or synthetic layer still in place</td><td>Repair within days, before the next heavy rain if you can</td></tr>
<tr><td>Bare wood showing</td><td>Same-day tarp</td></tr>
<tr><td>Damp spot on a ceiling or in the attic</td><td>Same-day call. See <a href="/roof-leak/">roof leaking? what to do now</a></td></tr>
<tr><td>Ridge caps gone along the peak</td><td>Within a day or two. The gap underneath is often an open vent</td></tr>
<tr><td>Gaps on several slopes</td><td>Full inspection before anyone patches it</td></tr></tbody></table>
<h2>What to do first</h2>
<ol><li><b>Stay off the roof.</b> Use binoculars or your phone's zoom.</li>
<li><b>Photograph</b> the gaps, and the shingles on the ground next to something for scale. Write down the date of the storm.</li>
<li><b>Keep a fallen shingle.</b> It shows the roofer the brand, size and color to match, and the adjuster how it failed.</li>
<li><b>Check the attic</b> under the gap for daylight or damp wood.</li>
<li><b>Be careful with tarps.</b> GAF, a shingle maker, warns that nailing a tarp through good shingles damages them, and those shingles must then be replaced. Caulking the holes isn't a lasting fix. {_src(GAF_126)} A <a href="/emergency-roof-tarp/">roofer's tarp</a> is worth it for a real opening, not for one lost tab.</li></ol>
<h2>What a proper repair includes</h2>
<p>Replacing one shingle means disturbing its neighbors. The shingles above are sealed and nailed over it, so a roofer has to break those seals, pull nails from two rows, slide in a new shingle of the same size, and nail it all back. {_src(IKO_HOW)} Then comes the step cheap repairs skip:</p>
<ul><li><b>Hand-sealing.</b> GAF says the surrounding shingles "must be resealed by hand" after a storm repair. {_src(GAF_126)} That means quarter-sized dabs of roofing cement under each one. More isn't better, since too much can cause blisters. {_src(GAF_114)}</li>
<li><b>In winter it matters more.</b> Shingles normally bond with the sun's heat. In cold weather that may not happen for a long time, so ask the roofer to hand-seal and to say so on the invoice.</li>
<li><b>A check of the shingles that stayed.</b> After high wind, shingles can look fine and be loose. IKO says a broken bond usually won't get its full strength back, and recommends hand-sealing if there is no other damage. {_src(IKO_82)}</li></ul>
<p>A smear of roofing cement over the gap is a stopgap. The industry association warns against treating it as a permanent repair. {_src(ARMA_FIX)}</p>
<h2>What it costs</h2>
<table><thead><tr><th>Repair</th><th>Typical range</th></tr></thead><tbody>
<tr><td>Replace 3 to 25 shingles</td><td>$100 to $300 (HomeGuide)</td></tr>
<tr><td>Minimum call-out fee</td><td>$150 to $300 (HomeGuide)</td></tr>
<tr><td>Missing or damaged shingles, including larger patches</td><td>$150 to $700 (Fixr)</td></tr>
<tr><td>Same-day or next-day service</td><td>Add $100 to $300 (Fixr)</td></tr>
<tr><td>Roof decking, if the wood got wet and rotted</td><td>$150 to $1,000 (Fixr)</td></tr></tbody></table>
<p>{_src(HG_SHINGLE, FIXR_ROOF)} Because of the minimum fee, have small jobs done together: loose flashing, a cracked pipe boot, a few nail pops. {REPAIR_LINK}</p>
<h2>Why shingles blow off</h2>
<ul><li><b>Gusts</b> at edges, corners and ridges, where wind lifts hardest.</li>
<li><b>Seals that never bonded or gave out</b>, from cold-weather installation, dust or age.</li>
<li><b>Bad nailing:</b> too high, too few or driven through the shingle.</li>
<li><b>Brittle old shingles</b> that snap at the nail line.</li></ul>
<h2>Patch it or replace the roof?</h2>
<table><thead><tr><th>Patch</th><th>Think about replacing</th></tr></thead><tbody>
<tr><td>One area, after one storm</td><td>New gaps after every windy day</td></tr>
<tr><td>Shingles around it lie flat and bend without cracking</td><td>Shingles crack when a roofer lifts them, so the repair breaks more than it fixes</td></tr>
<tr><td>A close match is available</td><td>Your shingle size or line is no longer made</td></tr></tbody></table>
<p>For a match, look for spare bundles in the garage, or find the color name and installation year in your paperwork. {_src(ARMA_FIX)} See <a href="/roof-repair-or-replace/">repair or replace</a> and <a href="/shingle-matching-insurance/">shingle matching and insurance</a>.</p>
<h2>Will insurance pay?</h2>
<p>Wind damage is commonly covered, minus your deductible. Wear and tear isn't. The math often decides it: a $400 repair is under a $1,000 deductible, so a claim would pay nothing. Still take photos, and have the rest of the roof checked before you decide. GAF notes that storm damage to the shingles nearby "is difficult to assess" and may not show for years. {_src(GAF_126)} If the damage turns out to be wide, see <a href="/wind-damage-roof/">wind damage</a> and <a href="/roof-insurance-claim/">how to file a roof claim</a>.</p>
<p>Don't count on the shingle warranty for a storm. GAF's excludes storm damage, and its wind coverage depends on the product and how it was installed. {_src(GAF_126)}</p>
<h2>Get it fixed</h2>
<p>Bedrock Roof can connect you with an independent local roofer for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Missing shingles", "shingles",
 [("Is it OK to have a few missing shingles?", "Not for long. Missing shingles expose underlayment and nails to sun and rain, which leads to leaks. Get them replaced within days."),
  ("Does insurance cover missing shingles?", "Shingles lost to a windstorm are commonly covered minus your deductible. Shingles lost to age and wear usually are not."),
  ("Can a roofer match my old shingles?", "Often closely, but older shingles may be discontinued or faded. Ask the roofer to show you the closest match before the repair."),
  ("Why do my shingles keep blowing off?", "Usually failed sealant strips, poor nailing or old brittle shingles. If it keeps happening in different spots, the roof may need replacing."),
  ("How much does it cost to replace a few missing shingles?", "HomeGuide lists $100 to $300 for 3 to 25 shingles, with a common minimum fee of $150 to $300. Fixr puts missing or damaged shingles at $150 to $700."),
  ("Can shingles be replaced in winter?", "Yes, if the roof is free of ice and frost. Shingles may not seal on their own in the cold, so ask the roofer to hand-seal the new shingles and the ones around them.")],
 "What to do first, repair vs replace and insurance.",
 ["/wind-damage-roof/", "/roof-repair-cost/", "/emergency-roof-tarp/", "/shingle-matching-insurance/"]),

("/granules-in-gutters/", "Shingle Granules in Gutters: Is It a Problem? | Bedrock Roof", "Shingle granules in your gutters: what it means",
 "Finding sand-like granules in your gutters or downspouts? What's normal for new roofs, what signals an aging roof or hail damage, and what to do.",
 "That gritty sand at the bottom of your downspout comes from your shingles. Sometimes it's normal, sometimes it's a warning.",
 """<div class="callout quick"><b>Quick answer:</b> Some granule loss is normal, especially in the first year after a new roof as loose surplus granules wash off. Heavy granule loss on an older roof, bare spots where the black asphalt shows, or a sudden pile of granules after a hailstorm are signs the shingles are wearing out or were damaged. Have a roofer look if you see bare patches.</div>
<h2>Why shingles have granules</h2>
<p>The ceramic-coated granules on asphalt shingles protect the asphalt from UV light, add color and help with fire resistance. Once they're gone, sun breaks down the asphalt quickly, and the shingle becomes brittle.</p>
<h2>Normal vs. a warning sign</h2>
<table><thead><tr><th>What you see</th><th>Likely meaning</th></tr></thead><tbody>
<tr><td>Some granules in gutters, roof under 1&ndash;2 years old</td><td>Normal shedding of loose granules</td></tr>
<tr><td>Steady granules, roof 15+ years old</td><td>Shingles reaching end of life</td></tr>
<tr><td>Granules plus dark bare spots on shingles</td><td>Worn or damaged shingles; leaks may follow</td></tr>
<tr><td>Sudden heavy granules after hail</td><td>Possible hail bruising; document for insurance</td></tr>
<tr><td>Granules mostly below one area</td><td>Foot traffic, scraping branches or a downspout dumping onto a lower roof</td></tr></tbody></table>
<h2>What to do</h2>
<ol><li>Take photos of the granules and any bare spots you can see from the ground.</li>
<li>If a hailstorm passed recently, check for dents in gutters, vents and soft metals, which suggest hail hit the roof. See <a href="/hail-damage-roof/">hail damage</a>.</li>
<li>Have a roofer inspect. Granule loss alone rarely needs an emergency repair, but it tells you how much life is left. See <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a>.</li></ol>
<h2>Manufacturing defects</h2>
<p>Excessive granule loss on a fairly new roof can be a product problem. Find your installation paperwork and shingle brand, and ask about a warranty claim. See <a href="/roof-warranty/">roof warranties</a>.</p>
<h2>Get a roof check</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Granules in gutters", "shingles",
 [("Is it normal to find granules in gutters?", "Some, yes, especially on a new roof as loose granules wash off. Heavy loss on an older roof or bare spots on shingles mean the roof is wearing out."),
  ("Do granules in gutters mean I need a new roof?", "Not by themselves. Combined with bare spots, curling or an older roof, they suggest the roof is near the end of its life."),
  ("Can hail cause granule loss?", "Yes. Hail can knock granules off and bruise shingles. Document it soon after the storm for insurance."),
  ("Is shingle granule loss covered by warranty?", "Excessive loss on a fairly new roof may be a manufacturing issue. Check the shingle warranty and contact the manufacturer or installer.")],
 "Normal shedding vs worn-out or hail-damaged shingles.",
 ["/signs-you-need-a-new-roof/", "/hail-damage-roof/", "/roof-warranty/", "/how-long-does-a-roof-last/"]),

("/ceiling-water-stain/", "Water Stain on Ceiling: Causes and What to Do | Bedrock Roof", "Water stain on the ceiling: roof leak or something else?",
 "Brown water stain on your ceiling? How to tell a roof leak from plumbing, AC or condensation, what to do now, mold risk and repair costs.",
 "A brown ring on the ceiling means water got in somewhere. Here's how to find where it came from and what to do.",
 f"""<div class="callout quick"><b>Quick answer:</b> A ceiling stain on the top floor that grows or darkens after rain is most likely a roof leak. A stain below a bathroom, or one that appears on dry days, points to plumbing, an AC drain line or condensation. Check the attic above the stain, photograph it, and get the source fixed quickly; wet drywall and insulation can grow mold within a day or two. {_src(EPA_MOLD)}</div>
<h2>Roof leak or something else?</h2>
<table><thead><tr><th>Clue</th><th>Likely source</th></tr></thead><tbody>
<tr><td>Appears or grows after rain, top floor</td><td>Roof leak (flashing, shingles, vent boots)</td></tr>
<tr><td>Below a bathroom or kitchen, any weather</td><td>Plumbing leak</td></tr>
<tr><td>Near an attic air handler, summer</td><td>Clogged AC condensate line or pan</td></tr>
<tr><td>Many small spots in winter, cold climate</td><td>Attic condensation or frost melting</td></tr>
<tr><td>Near exterior wall after wind-driven rain</td><td>Siding, window or wall flashing</td></tr>
<tr><td>Under a chimney or skylight</td><td>Chimney or skylight flashing</td></tr></tbody></table>
<h2>What to do now</h2>
<ol><li>If the ceiling sags with water, put a bucket under it and poke a small hole at the lowest point to drain it, to prevent a collapse. Keep away from light fixtures; turn off power to that circuit if water is near wiring.</li>
<li>Check the attic above with a flashlight for wet decking, stains on rafters, or damp insulation.</li>
<li>Photograph the stain, attic and date. Outline the stain in pencil to see whether it grows.</li>
<li>Call a roofer (or plumber) depending on what you find.</li></ol>
<h2>Water travels</h2>
<p>Roof water often runs along rafters or the top of insulation before dripping, so the stain can be several feet from the hole. A roofer traces it from the attic and the roof surface. Common entry points are pipe boots, chimney flashing, skylights, valleys and nail pops. See <a href="/pipe-boot-leak/">pipe boot leaks</a>, <a href="/chimney-leak/">chimney leaks</a> and <a href="/skylight-leak/">skylight leaks</a>.</p>
<h2>After the leak is fixed</h2>
<p>Let the area dry fully, replace wet insulation and soft drywall, then seal the stain with a stain-blocking primer before painting, or it will bleed through. {REPAIR_LINK}</p>
<h2>Get the leak found</h2>
<p><a href="#quote">Request a free roof inspection</a> through Bedrock Roof. See also <a href="/roof-leak/">roof leaking? what to do now</a>.</p>""",
 "Ceiling water stain", "home5",
 [("Does a ceiling water stain mean a roof leak?", "On the top floor, especially if it grows after rain, very likely. Stains below bathrooms or that appear on dry days usually come from plumbing or AC lines."),
  ("Is a small ceiling water stain an emergency?", "Not usually, but fix the source quickly. Wet materials can grow mold within a day or two, and leaks get worse."),
  ("Can I just paint over a water stain?", "Only after the leak is fixed and the area is dry. Use a stain-blocking primer first or the stain will bleed through."),
  ("Why is the stain far from where the roof leaks?", "Water often runs along rafters or insulation before dripping, so the stain can be several feet from the entry point.")],
 "Roof vs plumbing vs AC, what to do now and mold risk.",
 ["/roof-leak/", "/roof-repair-cost/", "/pipe-boot-leak/", "/attic-condensation-vs-roof-leak/"]),

("/curling-shingles/", "Curling Shingles: Causes and Repair or Replace | Bedrock Roof", "Curling shingles: causes and what to do",
 "Why asphalt shingles curl or cup at the edges, whether curling means you need a new roof, ventilation and installation causes, and what it costs.",
 "Edges lifting or the middle of each shingle bowing up? Here's what causes curling and whether it can be fixed.",
 """<div class="callout quick"><b>Quick answer:</b> Curling (edges turning up, called cupping, or the middle lifting, called clawing) usually means shingles are drying out with age, cooking from a hot, poorly ventilated attic, or were installed wrong. Curled shingles break off in wind and let water under, so widespread curling generally means it's time to plan a replacement. A few curled shingles can be replaced individually.</div>
<h2>Common causes</h2>
<ul><li><b>Age:</b> as asphalt loses its oils, shingles shrink and curl. It's one of the most common end-of-life signs. See <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a>.</li>
<li><b>Poor attic ventilation:</b> heat and moisture from below age shingles faster. See <a href="/roof-ventilation/">roof ventilation</a>.</li>
<li><b>Installation problems:</b> nails placed wrong, shingles not aligned, or a second layer installed over a bumpy first layer.</li>
<li><b>Defective shingles:</b> early curling on a newer roof may be a warranty issue.</li>
<li><b>Moisture:</b> shaded, damp areas can curl first.</li></ul>
<h2>Is it fixable?</h2>
<p>Individual curled shingles can be replaced or, if barely lifted, sealed down by a roofer. Gluing down a whole roof isn't a real fix: brittle shingles crack when bent. If curling is widespread, plan a replacement, and fix ventilation at the same time so the new roof doesn't age early. See <a href="/roof-repair-or-replace/">repair or replace</a>.</p>
<h2>Insurance</h2>
<p>Curling from age isn't storm damage, so insurers usually won't cover it. Curled shingles that then blow off in a storm can complicate a claim, so keep up with repairs. See <a href="/old-roof-insurance/">older roofs and insurance</a>.</p>
<h2>Get an honest assessment</h2>
<p><a href="#quote">Request a free inspection</a> to find out how much life your roof has left.</p>""",
 "Curling shingles", "shingles",
 [("Do curling shingles mean I need a new roof?", "Widespread curling usually means the shingles are near the end of their life. A few curled shingles can be replaced individually."),
  ("Can curled shingles be glued down?", "A roofer can seal down slightly lifted shingles, but brittle shingles crack when bent, so it's not a fix for a whole roof."),
  ("What causes shingles to curl early?", "Poor attic ventilation, installation problems and defective products are the most common causes on newer roofs."),
  ("Does insurance cover curling shingles?", "Usually not, since curling from age is wear and tear rather than sudden storm damage.")],
 "Age, ventilation and install causes, and repair or replace.",
 ["/signs-you-need-a-new-roof/", "/roof-ventilation/", "/roof-repair-or-replace/", "/shingle-blisters/"]),

("/moss-on-roof/", "Moss on Roof: Is It Bad and How to Remove It | Bedrock Roof", "Moss on your roof: is it a problem?",
 "Is moss damaging your roof? How moss lifts shingles and holds water, safe removal without pressure washing, zinc strips and prevention.",
 "Green moss looks charming, but it holds water against the roof. Here's how to remove it safely and keep it away.",
 f"""<div class="callout quick"><b>Quick answer:</b> Yes, moss is bad for a roof over time. It holds moisture, grows under shingle edges and lifts them, and can lead to leaks and rot. Remove it gently with a soft-wash moss treatment or a brush from the top down, never a pressure washer, and keep it from coming back by trimming overhanging trees and installing zinc or copper strips near the ridge.</div>
<h2>How moss damages roofs</h2>
<ul><li>Acts like a sponge, keeping shingles and wood wet.</li>
<li>Roots work under shingle edges and lift them, letting wind-driven rain in.</li>
<li>Clogs gutters and valleys with debris.</li>
<li>Speeds rot on wood shakes. See <a href="/cedar-shake-roof/">cedar shake roofs</a>.</li></ul>
<p>Moss is different from the black streaks of algae, which are mostly cosmetic. See <a href="/roof-algae-black-streaks/">black streaks on the roof</a>.</p>
<h2>Safe removal</h2>
<ol><li><b>No pressure washers.</b> High pressure strips granules and can force water under shingles.</li>
<li>Apply a moss treatment made for roofs, following label directions and protecting plants below.</li>
<li>Let it work, then brush gently downward or let rain wash dead moss off over a few weeks.</li>
<li>Hire a pro for steep or high roofs; wet moss is very slippery.</li></ol>
<p>Professional roof cleaning typically costs about $295 to $622 nationally, per HomeAdvisor. {_src(HA_CLEAN)} See <a href="/roof-cleaning/">roof cleaning</a>.</p>
<h2>Prevention</h2>
<ul><li>Trim branches so the roof gets sun and dries quickly.</li>
<li>Keep gutters and valleys clear.</li>
<li>Install zinc or copper strips near the ridge; rain carries metal ions down the roof that discourage growth.</li>
<li>When replacing, consider algae-resistant shingles.</li></ul>
<h2>Check for damage</h2>
<p>After heavy moss, have a roofer check for lifted or rotted areas. <a href="#quote">Request a free inspection</a>.</p>""",
 "Moss on roof", "home2",
 [("Is moss on the roof bad?", "Yes. It holds moisture, lifts shingle edges and can lead to leaks and rot over time."),
  ("Can I pressure wash moss off my roof?", "No. Pressure washing strips granules and can force water under shingles. Use a roof-safe moss treatment and gentle brushing."),
  ("What kills moss on a roof permanently?", "Nothing is permanent, but more sun, clean gutters and zinc or copper strips near the ridge keep moss from returning."),
  ("Is moss the same as black streaks?", "No. Black streaks are usually algae, which is mostly cosmetic. Moss is thicker growth that holds water and lifts shingles.")],
 "Why moss harms shingles, safe removal and prevention.",
 ["/roof-cleaning/", "/roof-algae-black-streaks/", "/cedar-shake-roof/", "/roof-repair-cost/"]),

("/skylight-leak/", "Skylight Leaking? Causes and Fixes | Bedrock Roof", "Skylight leaking? Causes and fixes",
 "Why skylights leak (flashing, seals, condensation, cracked glazing), how to tell which one you have, repair vs replacement costs, and what to do now.",
 "Water dripping around a skylight usually comes from the flashing, not the glass. Here's how to tell and what to fix.",
 f"""<div class="callout quick"><b>Quick answer:</b> Most skylight leaks come from failed <b>flashing</b> where the skylight meets the roof, not from the glass. Other causes are failed seals, cracked glazing, and condensation that drips on cold days. Skylight leak repair typically costs about $225 to $800, while a full replacement averages around $923 nationally per HomeAdvisor's 2024 data. If the skylight is near the 15 to 20 year mark, replacing it is often smarter, especially during a reroof. {_src(HA_SKY, ANGI_SKY)}</div>
<h2>Find the cause</h2>
<table><thead><tr><th>What you see</th><th>Likely cause</th></tr></thead><tbody>
<tr><td>Drips at the edges or stains down the shaft after rain</td><td>Flashing or roof shingles around the curb</td></tr>
<tr><td>Fog between panes</td><td>Failed glass seal (insulated unit)</td></tr>
<tr><td>Water on the glass or frame on cold, dry days</td><td>Condensation from indoor humidity</td></tr>
<tr><td>Visible crack or crazing</td><td>Damaged glazing; replace the unit or glass</td></tr>
<tr><td>Leak only with wind-driven rain</td><td>Flashing at the head (uphill side) or debris buildup</td></tr></tbody></table>
<h2>Repair options</h2>
<ul><li><b>Reflash:</b> remove surrounding shingles and install new step flashing or a manufacturer flashing kit. Caulk alone is a short-term patch.</li>
<li><b>Clear debris</b> on the uphill side that dams water.</li>
<li><b>Reduce condensation</b> with bath and kitchen fans and lower indoor humidity.</li>
<li><b>Replace</b> if the unit is old, the seal has failed or the frame is rotted. Skylights typically last about 15 to 20 years. {_src(ANGI_SKY)}</li></ul>
<h2>Replace it with the roof</h2>
<p>If your roof is due for replacement, replace or reflash skylights at the same time. Reusing an old skylight under a new roof often means tearing into new shingles later. See <a href="/skylight-replacement/">skylight replacement</a>.</p>
<h2>Get it fixed</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof. See also <a href="/roof-leak/">roof leaks</a>.</p>""",
 "Skylight leak", "home4",
 [("Why is my skylight leaking?", "Most often the flashing around it has failed. Failed seals, cracked glass and condensation are other causes."),
  ("How much does it cost to fix a leaking skylight?", "HomeAdvisor lists skylight leak repair at about $225 to $800. Full replacement averages around $923 based on 2024 data."),
  ("Can a leaking skylight be fixed with caulk?", "Only temporarily. Lasting repairs usually mean new flashing installed with the surrounding shingles."),
  ("Is my skylight leaking or is it condensation?", "If water appears on cold, dry days and the glass is wet, it's likely condensation. Leaks show up during or after rain.")],
 "Flashing, seals and condensation, and repair vs replace.",
 ["/skylight-replacement/", "/roof-flashing/", "/roof-leak/", "/ceiling-water-stain/"]),

("/nail-pops/", "Roof Nail Pops: Causes, Leaks and Repair | Bedrock Roof", "Roof nail pops: causes and repair",
 "What roof nail pops are, why nails back out of the deck, how they cause leaks, how roofers fix them, and when they point to a bigger problem.",
 "Little bumps in your shingles can be nails working their way up. Left alone, they tear through and leak.",
 """<div class="callout quick"><b>Quick answer:</b> A nail pop is a roofing nail that has backed out of the deck and pushes up the shingle above it, or pokes through. Wood movement from temperature and moisture changes, nails that missed the rafter or decking, and short nails are common causes. Each pop can let water in, so a roofer should remove the nail, renail nearby, and replace or seal the damaged shingle.</div>
<h2>How to spot them</h2>
<ul><li>Small raised bumps in rows of shingles.</li>
<li>Shingles with a hole or a nail head showing.</li>
<li>Tiny leaks or ceiling spots with no obvious cause.</li>
<li>Rusty nail tips in the attic, which can also point to <a href="/attic-condensation-vs-roof-leak/">attic condensation</a>.</li></ul>
<h2>Why nails pop</h2>
<ul><li><b>Wood movement:</b> decking expands and shrinks with seasons and humidity, slowly pushing nails up.</li>
<li><b>Missed framing:</b> nails into a gap or the edge of a board don't hold.</li>
<li><b>Short or wrong nails:</b> not long enough to penetrate the deck properly.</li>
<li><b>Moist attics:</b> excess moisture swells and shrinks wood more.</li></ul>
<h2>How roofers fix them</h2>
<ol><li>Lift the shingle carefully and pull the popped nail.</li>
<li>Drive a new nail nearby into solid deck.</li>
<li>Seal the old hole and replace the shingle if it's torn.</li></ol>
<p>A few pops are a routine repair. Many pops across the roof can mean poor original nailing or a deck problem; ask the roofer to check the deck. See <a href="/roof-decking-replacement/">roof decking replacement</a> and <a href="/roof-repair-cost/">roof repair cost</a>.</p>
<h2>Get them fixed</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Nail pops", "shingles",
 [("What causes roof nail pops?", "Seasonal wood movement, nails that missed solid framing, short nails and moist attics are the usual causes."),
  ("Do nail pops cause leaks?", "They can. A popped nail lifts or punctures the shingle above and lets water in."),
  ("Can I just hammer popped nails back down?", "Not reliably. Roofers pull the nail, drive a new one nearby and seal or replace the shingle."),
  ("Are a lot of nail pops a bad sign?", "Many pops can point to poor original nailing or a deck problem, so have the roof deck checked.")],
 "Why nails back out, leak risk and how they're fixed.",
 ["/roof-repair-cost/", "/roof-decking-replacement/", "/attic-condensation-vs-roof-leak/", "/ceiling-water-stain/"]),

("/pipe-boot-leak/", "Plumbing Vent Pipe Boot Leak: Signs and Repair | Bedrock Roof", "Pipe boot leak: the most common small roof leak",
 "Leak around a plumbing vent pipe? How rubber pipe boots crack, signs of a pipe boot leak, repair options and when to replace boots with the roof.",
 "The rubber collar around your plumbing vent is one of the first parts of a roof to fail. Here's what to look for.",
 """<div class="callout quick"><b>Quick answer:</b> Plumbing vent pipes pass through the roof with a flashing "boot": a metal or plastic base with a rubber collar that seals around the pipe. The rubber dries out and cracks from sun, often well before the shingles wear out, letting water run down the pipe into the attic. Replacing a boot is a quick, inexpensive repair.</div>
<h2>Signs of a pipe boot leak</h2>
<ul><li>A stain on the ceiling near a bathroom, under where a vent pipe goes through the roof.</li>
<li>Water stains or rot on the decking around the pipe in the attic.</li>
<li>From the ground or a photo: cracked, split or missing rubber around the pipe.</li>
<li>Exposed nails on the boot's flange that have rusted or backed out.</li></ul>
<h2>Repair options</h2>
<ul><li><b>Replace the boot:</b> remove nearby shingles, install a new boot, and reinstall shingles. This is the standard fix.</li>
<li><b>Slip-over repair collar:</b> a rubber sleeve that goes over the old boot. It can work as a temporary or budget fix if the base is sound.</li>
<li><b>Upgraded boots:</b> all-metal (lead or copper) or boots with longer-lasting collars resist UV better.</li></ul>
<p>Avoid caulk-only fixes; they crack again quickly. See <a href="/roof-flashing/">roof flashing</a> and <a href="/roof-repair-cost/">roof repair cost</a>.</p>
<h2>Replace all boots with a new roof</h2>
<p>Old boots should never be reused under a new roof. A good roofing estimate lists new pipe boots, along with other flashings. See <a href="/roofing-estimate/">how to read a roofing estimate</a>.</p>
<h2>Get it fixed</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Pipe boot leak", "shingles",
 [("How do I know if my pipe boot is leaking?", "Look for ceiling stains below where a plumbing vent passes through the roof, wet decking around the pipe in the attic, or a cracked rubber collar."),
  ("How long do pipe boots last?", "Rubber collars often crack from sun exposure before the shingles wear out. Metal boots and upgraded collars last longer."),
  ("Can I fix a pipe boot with caulk?", "Only briefly. Replacing the boot or adding a proper repair collar is the lasting fix."),
  ("Should pipe boots be replaced with a new roof?", "Yes. Old boots shouldn't be reused under new shingles.")],
 "Cracked rubber collars, signs and repair options.",
 ["/roof-flashing/", "/roof-repair-cost/", "/ceiling-water-stain/", "/roof-leak/"]),

("/shingle-blisters/", "Shingle Blisters: Causes and Is It Hail Damage? | Bedrock Roof", "Shingle blisters: causes and what to do",
 "Bubbles or blisters on asphalt shingles: causes like trapped moisture and poor ventilation, how blisters differ from hail hits, warranties and insurance.",
 "Raised bubbles on shingles that pop and leave bare spots. Here's what causes blistering and how it's different from hail.",
 """<div class="callout quick"><b>Quick answer:</b> Blisters are small bubbles in asphalt shingles caused by moisture or gas trapped during manufacturing, made worse by a hot, poorly ventilated attic. When they pop, they leave pits with exposed asphalt that wear faster. Blistering is usually a manufacturing or ventilation issue, not storm damage, so insurers usually treat it as wear, but it may be a warranty claim.</div>
<h2>Blisters vs. hail damage</h2>
<table><thead><tr><th></th><th>Blisters</th><th>Hail hits</th></tr></thead><tbody>
<tr><td>Pattern</td><td>Random, often on sun-facing slopes</td><td>Concentrated on slopes facing the storm</td></tr>
<tr><td>Look</td><td>Raised bubbles or popped craters with sharp edges</td><td>Soft "bruises" or dark spots, granules pushed out</td></tr>
<tr><td>Other clues</td><td>No dents on vents or gutters</td><td>Dents on gutters, vents, AC fins after a storm</td></tr>
<tr><td>Usual coverage</td><td>Possible manufacturer warranty</td><td>Possible insurance claim</td></tr></tbody></table>
<p>See <a href="/hail-damage-roof/">hail damage</a> and <a href="/roof-claim-denied/">roof claim denied</a>.</p>
<h2>Causes</h2>
<ul><li>Moisture trapped in the shingle during manufacturing.</li>
<li>Excess attic heat from poor ventilation. See <a href="/roof-ventilation/">roof ventilation</a>.</li>
<li>Installation over damp decking or in very hot conditions.</li></ul>
<h2>What to do</h2>
<ol><li>Photograph the blisters close up and the slopes they're on.</li>
<li>Find your shingle brand and install date for a warranty claim. See <a href="/roof-warranty/">roof warranties</a>.</li>
<li>Have attic ventilation checked.</li>
<li>Have a roofer assess whether popped blisters are causing leaks or rapid wear.</li></ol>
<h2>Get an inspection</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Shingle blisters", "shingles",
 [("What causes blisters on shingles?", "Moisture or gas trapped in the shingle during manufacturing, often made worse by a hot, poorly ventilated attic."),
  ("Are shingle blisters hail damage?", "No. Blisters are random raised bubbles; hail leaves soft bruises concentrated on storm-facing slopes, with dents on gutters and vents."),
  ("Does insurance cover blistered shingles?", "Usually not, since it isn't storm damage, but blistering may be covered by the manufacturer's warranty."),
  ("Do blisters mean I need a new roof?", "Not always. Widespread popped blisters speed wear, so have a roofer assess how much life is left.")],
 "Causes, how blisters differ from hail, and warranties.",
 ["/hail-damage-roof/", "/roof-warranty/", "/roof-ventilation/", "/curling-shingles/"]),

# ================================================================ SERVICES
("/gutter-replacement/", "Gutter Replacement Cost 2026 and Gutters With a New Roof | Bedrock Roof", "Gutter replacement: cost, materials and timing with a new roof",
 "Gutter replacement costs about $626 to $1,718 on average, or $3 to $40 per linear foot. Materials, seamless vs sectional, guards and timing with a reroof.",
 "What new gutters cost, which material to choose, and why replacing them with your roof can save money.",
 f"""<div class="callout quick"><b>Quick answer:</b> HomeAdvisor's 2025 data puts the national average for gutter replacement around <b>$1,171</b>, with a normal range of about <b>$626 to $1,718</b>, or roughly <b>$3 to $40 per linear foot</b> depending on material and style. NerdWallet puts an average-size home with labor nearer $2,000 to $6,000, so get local quotes. Replacing gutters when you replace the roof avoids removing and rehanging them twice. {_src(HA_GUT, NW_GUT)}</div>
<h2>Cost by material (per linear foot)</h2>
<table><thead><tr><th>Material</th><th>Per linear foot</th><th>Notes</th></tr></thead><tbody>
<tr><td>Vinyl</td><td>$3&ndash;$7</td><td>Cheapest; can crack in cold and sag in heat</td></tr>
<tr><td>Aluminum</td><td>$3&ndash;$15</td><td>The most common; doesn't rust; seamless options</td></tr>
<tr><td>Galvanized steel</td><td>$5&ndash;$20</td><td>Stronger; can rust over time</td></tr>
<tr><td>Zinc</td><td>$15&ndash;$30</td><td>Long-lasting; develops a patina</td></tr>
<tr><td>Copper</td><td>$15&ndash;$40</td><td>Premium look; very long life</td></tr>
<tr><td>Wood</td><td>$20&ndash;$32</td><td>Historic homes</td></tr></tbody></table>
<p>{_src(HA_GUT)}</p>
<h2>Other costs</h2>
<ul><li>Removing old gutters: about $1 to $2 per linear foot, plus $150 to $350 for disposal. {_src(HA_GUT)}</li>
<li>Gutter guards: about $1,500 on average. {_src(HA_GUT)}</li>
<li>Height and access: two- and three-story homes cost more.</li>
<li>Fascia repair if the boards behind the gutters are rotten. See <a href="/soffit-and-fascia-repair/">soffit and fascia repair</a>.</li></ul>
<h2>Seamless vs. sectional</h2>
<p>Seamless gutters are formed on site in long runs, so there are fewer joints to leak. Sectional gutters come in pieces joined with connectors; they're easier for DIY but leak more at seams over time.</p>
<h2>Why replace gutters with the roof</h2>
<ul><li>Gutters often have to come off to install drip edge and ice and water membrane properly at the eaves.</li>
<li>Old gutters reinstalled on a new roof may not line up with new drip edge.</li>
<li>One crew, one schedule, and one warranty conversation.</li></ul>
<p>Ask your roofer to price gutters as a separate line item so you can compare. See <a href="/roofing-estimate/">reading a roofing estimate</a>.</p>
<h2>Signs your gutters need replacing</h2>
<ul><li>Sagging or pulling away from the house.</li>
<li>Rust holes, splits or leaking seams.</li>
<li>Water overflowing even when clean (undersized or poorly sloped).</li>
<li>Peeling paint, rot or stains on the fascia and siding below.</li></ul>
<h2>Get a quote</h2>
<p>Bedrock Roof connects homeowners with independent local roofers, many of whom install gutters. <a href="#quote">Request a free quote</a>.</p>""",
 "Gutter replacement", "home1",
 [("How much does gutter replacement cost?", "HomeAdvisor's 2025 data shows a national average around $1,171, typically $626 to $1,718, or about $3 to $40 per linear foot depending on material."),
  ("Should I replace gutters when I replace my roof?", "Often, yes. Gutters may need to come off for drip edge and eave membrane anyway, and doing both together avoids paying to remove and rehang them."),
  ("What is the best gutter material?", "Aluminum is the most common because it doesn't rust, is affordable and comes seamless. Steel is stronger; copper and zinc last longest."),
  ("Are seamless gutters worth it?", "Usually. Fewer joints mean fewer leaks, and seamless aluminum is widely available.")],
 "Costs by material, seamless vs sectional, timing with a reroof.",
 ["/soffit-and-fascia-repair/", "/roof-replacement-process/", "/roofing-estimate/", "/ice-dams/"]),

("/skylight-replacement/", "Skylight Replacement Cost and When to Replace | Bedrock Roof", "Skylight replacement: cost and when to do it",
 "Skylight replacement averages about $923 (2024 data), typically $454 to $1,460. Fixed vs venting vs tubular, reflash vs replace, and timing with a reroof.",
 "When an old skylight should be replaced instead of patched, what it costs, and why the best time is during a reroof.",
 f"""<div class="callout quick"><b>Quick answer:</b> HomeAdvisor's 2024 data puts skylight replacement at about <b>$923</b> on average, with most jobs between <b>$454 and $1,460</b> and a full range of $150 to $2,900. Fixed skylights cost least; venting skylights cost the most. Skylights typically last about 15 to 20 years, so if yours is that old and your roof is being replaced, replace the skylight too. {_src(HA_SKY, ANGI_SKY)}</div>
<h2>Cost by type</h2>
<table><thead><tr><th>Type</th><th>Typical cost</th><th>Notes</th></tr></thead><tbody>
<tr><td>Fixed</td><td>$200&ndash;$1,600</td><td>Doesn't open; simplest</td></tr>
<tr><td>Tubular</td><td>$450&ndash;$1,150</td><td>Small tube that brings daylight into halls and baths</td></tr>
<tr><td>Ventilating</td><td>$400&ndash;$2,000</td><td>Opens manually or with a motor for airflow</td></tr></tbody></table>
<p>{_src(HA_SKY)} Extras: steep roofs can add up to 20%, hard access up to 30% of labor, motors $350 to $700, frame repair $150 to $600, and permits $100 to $500. {_src(HA_SKY)}</p>
<h2>Skylight prices by size (unit only)</h2>
<p>2026 estimates for the skylight itself, before labor. The rough-opening size is usually on a label inside the frame.</p>
<table><thead><tr><th>Size</th><th>Range</th><th>Average</th></tr></thead><tbody>
<tr><td>25 x 25 in</td><td>$150&ndash;$500</td><td>$325</td></tr>
<tr><td>25 x 41 in</td><td>$300&ndash;$600</td><td>$450</td></tr>
<tr><td>25 x 57 in</td><td>$300&ndash;$800</td><td>$550</td></tr>
<tr><td>33 x 49 in</td><td>$300&ndash;$1,000</td><td>$650</td></tr>
<tr><td>49 x 49 in</td><td>$500&ndash;$1,900</td><td>$1,200</td></tr></tbody></table>
<p>{_src(TOH_SKY)} Replacing with the same size is the cheap route. A bigger opening means cutting framing, a new shaft and drywall work.</p>
<h2>Can you replace just the glass?</h2>
<p>Sometimes. If the frame and flashing are sound and the maker still sells the glass unit, a glass-only swap avoids touching the roof. Material prices run about $200 to $1,500 for tempered glass and $300 to $3,500 for double-paned glass, so on an older unit the whole skylight can cost less than its glass. Skylight glass has to be safety glazing, meaning tempered or laminated. {_src(TOH_SKY, DOE_SKY)}</p>
<h2>Reflash or replace?</h2>
<ul><li><b>Reflash</b> if the skylight is fairly new, the glass seal is intact and the leak is at the flashing.</li>
<li><b>Replace</b> if it's 15+ years old, the glass is fogged between panes, the frame is rotted, or it's cracked. Angi puts typical skylight repairs around $900 and replacement around $1,500. {_src(ANGI_SKY)}</li></ul>
<p>See <a href="/skylight-leak/">skylight leaks</a>.</p>
<h2>During a roof replacement</h2>
<p>With the shingles already off, a roofer can install a new skylight with its own flashing kit cleanly. Reusing an old skylight under a new roof risks leaks and tearing into new shingles later. Ask for skylights as a separate line on the estimate, with the brand, size, glass type and flashing kit written down.</p>
<h2>Picking the replacement</h2>
<ul><li><b>Size:</b> the Department of Energy suggests keeping skylight area under 5% of the floor area in rooms with many windows, and under 15% in rooms with few. For a 200 sq ft room that's 10 to 30 sq ft.</li>
<li><b>Direction:</b> north-facing gives steady, cool light. East brings morning sun, west brings hot afternoon sun, and south gives the most winter warmth but often too much summer heat.</li>
<li><b>Glass or plastic:</b> plastic costs less and resists breaking, but it scratches and can yellow. Glass lasts longer and doesn't discolor. A low-e coating cuts heat gain.</li>
<li><b>Leak protection:</b> it should sit above the roof surface on a curb with flashing, with waterproof membrane lapped under the roofing around it. The shaft through the attic needs insulation and air sealing, or you may see condensation that looks like a leak.</li></ul>
<p>{_src(DOE_SKY)}</p>
<h2>Is there a tax credit for a new skylight?</h2>
<p>Not a federal one for work done now. The energy efficient home improvement credit (25C), which used to cover qualifying skylights, isn't allowed for anything placed in service after December 31, 2025. {_src(IRS_25C)} Your utility may still offer a rebate for ENERGY STAR models.</p>
<h2>Removing a skylight</h2>
<p>If a skylight leaks often and you don't need the light, a roofer can remove it and deck over the opening during a reroof. Angi puts removing an old skylight at about $50 to $200 before the deck and shingle work. {_src(ANGI_SKY)}</p>
<h2>Get a quote</h2>
<p><a href="#quote">Request a free inspection and quote</a> through Bedrock Roof.</p>""",
 "Skylight replacement", "home4",
 [("How much does it cost to replace a skylight?", "HomeAdvisor's 2024 data shows about $923 on average, usually $454 to $1,460, depending on type, size and roof access."),
  ("Can I replace just the skylight glass?", "Sometimes, if the frame and flashing are sound and the maker still sells the glass unit. Tempered glass runs about $200 to $1,500 and double-paned glass $300 to $3,500 for materials, so compare it with a whole new skylight."),
  ("How long do skylights last?", "Typically about 15 to 20 years before seals and flashing fail."),
  ("Should I replace my skylight when I replace my roof?", "If it's more than about 15 years old, usually yes. It's easier and cheaper to install new flashing while the shingles are off."),
  ("Can a skylight be removed and roofed over?", "Yes. A roofer can remove it, frame and deck the opening, and shingle over it, often during a reroof.")],
 "Costs by type, reflash vs replace and timing with a reroof.",
 ["/skylight-leak/", "/roof-flashing/", "/roof-replacement-process/", "/roofing-estimate/"]),

("/soffit-and-fascia-repair/", "Soffit Repair Cost (2026): Soffit and Fascia Prices | Bedrock Roof", "Soffit repair and replacement: cost, signs of damage and fixes",
 "Soffit repair costs $6 to $30 per linear foot; full soffit replacement averages $2,200 and soffit and fascia repair about $3,300 (2025 data). Prices by material, signs of rot and pests.",
 "The boards along your roof's edge hold gutters, ventilate the attic and keep animals out. Here's when they need work and what it costs.",
 f"""<div class="callout quick"><b>Quick answer:</b> Angi's 2025 data puts soffit and fascia repair at about <b>$3,300</b> on average, with a typical range of <b>$600 to $6,000</b>. Fascia repair runs about $1 to $20 per linear foot depending on material (wood cheapest, aluminum highest). Rot usually starts where gutters overflow or the roof edge lacks drip edge, so fix the water source too. {_src(ANGI_SF)}</div>
<h2>What soffit and fascia do</h2>
<ul><li><b>Fascia</b> is the vertical board along the roof edge. It supports the gutters and the edge of the roof.</li>
<li><b>Soffit</b> is the underside of the overhang. Vented soffits let air into the attic, which keeps it cool and dry. See <a href="/roof-ventilation/">roof ventilation</a>.</li></ul>
<h2>Signs of damage</h2>
<ul><li>Peeling paint, soft or crumbling wood, and stains below gutters.</li>
<li>Gutters sagging or pulling away.</li>
<li>Holes, gnaw marks or nests: squirrels, birds, bats and wasps get in through damaged soffits.</li>
<li>Painted-over or blocked soffit vents.</li></ul>
<h2>Costs</h2>
<table><thead><tr><th>Item</th><th>Typical cost</th></tr></thead><tbody>
<tr><td>Fascia repair, wood</td><td>$1&ndash;$3 per linear foot</td></tr>
<tr><td>Fascia repair, composite</td><td>$2&ndash;$8 per linear foot</td></tr>
<tr><td>Fascia repair, vinyl</td><td>$5&ndash;$8 per linear foot</td></tr>
<tr><td>Fascia repair, aluminum</td><td>$8&ndash;$20 per linear foot</td></tr>
<tr><td>Water damage repair</td><td>$10&ndash;$23 per linear foot</td></tr>
<tr><td>Dry rot repair</td><td>$500&ndash;$4,000</td></tr>
<tr><td>Soffit vent upgrade</td><td>$3&ndash;$5 per sq ft</td></tr></tbody></table>
<p>{_src(ANGI_SF)}</p>
<h2 id="soffit-repair-cost">Soffit repair and replacement cost by material</h2>
<p>Soffit is priced by the linear foot of overhang. Angi's 2025 data puts soffit replacement at <b>$6 to $30 per linear foot</b> installed, about <b>$2,200</b> on average for a whole house (most pay $1,000 to $4,000). A small soffit repair, like replacing one damaged panel or a section chewed by animals, often costs a few hundred dollars, usually set by the roofer's minimum charge.</p>
<table><thead><tr><th>Soffit material</th><th>Installed cost per linear foot</th><th>Notes</th></tr></thead><tbody>
<tr><td>Wood</td><td>$5&ndash;$17</td><td>Classic look; needs paint and rots if wet</td></tr>
<tr><td>Composite</td><td>$5&ndash;$25</td><td>Rot resistant, paintable</td></tr>
<tr><td>Vinyl (PVC)</td><td>$7&ndash;$20</td><td>Most common; no painting; vented or solid panels</td></tr>
<tr><td>Aluminum</td><td>$9&ndash;$30</td><td>Durable, fire resistant, won't rot</td></tr></tbody></table>
<p>Labor is typically $5 to $20 per linear foot. {_src(ANGI_SOF)}</p>
<h2>Soffit repair vs. replacement</h2>
<ul><li><b>Repair</b> when damage is local: one rotten section under a bad gutter corner, a hole from animals, or a loose panel. The roofer cuts out the bad part, fixes the rafter tail or fascia behind it if needed, and patches in matching material.</li>
<li><b>Replace</b> when rot or sagging runs along several walls, when painted wood keeps peeling, or when the attic needs more intake ventilation. Covering old wood with vinyl or aluminum soffit only works if the wood underneath is sound and dry.</li></ul>
<h2>Can I repair soffit myself?</h2>
<p>A single vinyl panel on a one-story house is a reasonable DIY job: panels slide into J-channel and nail to the fascia. Leave second-story work, rotten rafter tails, animals in the overhang and anything behind the gutters to a roofer or carpenter. Doing it yourself saves about $1,300 on average on a full replacement. {_src(ANGI_SOF)}</p>
<h2 id="estimate">Work out your own ballpark</h2>
<p>Walk the outside of the house and add up the length of overhang in feet, then multiply by the per-foot range for your material. These examples use the installed ranges above.</p>
<table><thead><tr><th>Length of soffit</th><th>Vinyl ($7&ndash;$20/ft)</th><th>Wood ($5&ndash;$17/ft)</th><th>Aluminum ($9&ndash;$30/ft)</th></tr></thead><tbody>
<tr><td>20 ft (one short wall)</td><td>$140&ndash;$400</td><td>$100&ndash;$340</td><td>$180&ndash;$600</td></tr>
<tr><td>80 ft (front and back eaves)</td><td>$560&ndash;$1,600</td><td>$400&ndash;$1,360</td><td>$720&ndash;$2,400</td></tr>
<tr><td>150 ft (all the way around)</td><td>$1,050&ndash;$3,000</td><td>$750&ndash;$2,550</td><td>$1,350&ndash;$4,500</td></tr></tbody></table>
<p>Small jobs usually cost more than the math because contractors have a minimum charge. Rotten rafter tails, a second story and wide overhangs push the price up.</p>
<h2 id="hurricanes">Soffits in hurricane country</h2>
<p>When wind strips a soffit panel, it opens the attic to driven rain, even if every shingle stays on. After Hurricane Charley in 2004, about 75% of the houses assessed had lost soffit material. {_src(JLC_SOF)} A survey of 195 homes after that year's Florida storms found soffit damage on about 25% of homes built from 2002 to 2004 and 45% of those built from 1994 to 1998. {_src(UF_SOF)}</p>
<ul><li><b>Width matters.</b> In lab tests, most 1-foot overhangs held. Aluminum panels on 2-foot overhangs failed below their design pressure.</li>
<li><b>Corners are weak.</b> Six of nine aluminum corner sections and two of nine vinyl ones failed below design pressure. {_src(UF_SOF)}</li>
<li><b>No staples in vinyl.</b> Tests found they split it in almost every case.</li>
<li><b>Long panels need blocking</b> behind them, a step that is often skipped. {_src(JLC_SOF)}</li></ul>
<p>In coastal Florida and along the Gulf and Atlantic, ask the installer which product approval covers your overhang width and how the panels fasten at the wall, not only at the fascia. After a storm, look for panels hanging or missing and check the attic insulation below them for damp spots.</p>
<h2>Commercial buildings</h2>
<p>Strip malls, apartments and offices often have long runs of aluminum or stucco soffit. Damage there usually traces to roof drains, overflowing gutters or failed coping and edge metal. Fixing the soffit without fixing the roof edge brings the stain back. See <a href="/commercial-roof-leak/">commercial roof leaks</a>.</p>
<h2>Fix the cause</h2>
<ul><li>Clean or replace overflowing gutters. See <a href="/gutter-replacement/">gutter replacement</a>.</li>
<li>Add drip edge so water can't run behind the gutter.</li>
<li>Address ice dams in cold climates. See <a href="/ice-dams/">ice dams</a>.</li></ul>
<h2>With a new roof</h2>
<p>Rotten fascia is often found when gutters come off during a reroof. Ask for a per-foot price for fascia replacement in your estimate so surprise rot doesn't turn into a surprise bill. Wrapping wood fascia in aluminum or using PVC trim reduces future painting and rot.</p>
<h2>Get a quote</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Soffit and fascia repair", "home1",
 [("How much does soffit and fascia repair cost?", "Angi's 2025 data shows about $3,300 on average, with a typical range of $600 to $6,000 depending on material, length and damage."),
  ("What causes fascia to rot?", "Usually water from overflowing or leaking gutters, missing drip edge, or ice dams."),
  ("Do roofers repair soffit and fascia?", "Many do, especially during a roof replacement when the edge is exposed. Some homeowners use a carpenter or gutter company."),
  ("Why are soffit vents important?", "They let fresh air into the attic, which keeps it cool in summer and dry in winter, protecting shingles and decking."),
  ("How much does soffit repair cost per foot?", "Angi's 2025 data shows $6 to $30 per linear foot installed: about $5 to $17 for wood, $7 to $20 for vinyl and $9 to $30 for aluminum."),
  ("How much does it cost to replace all the soffit on a house?", "About $2,200 on average, with most homeowners paying $1,000 to $4,000 depending on overhang length, material and stories (Angi, 2025 data)."),
  ("How do I estimate the cost to replace soffit on my house?", "Measure the overhang in feet and multiply by the installed range for your material. At Angi's $7 to $20 per foot for vinyl, 150 feet works out to about $1,050 to $3,000."),
  ("Why do soffits blow out in hurricanes?", "Panels usually unlock from each other or pull free of their channel, most often at corners and on wide overhangs. Once a panel is gone, rain blows straight into the attic."),
  ("Does homeowners insurance cover soffit damage?", "Sudden damage from wind, hail, a falling tree or fire is often covered. Rot, wear and pest damage usually are not.")],
 "Costs, rot and pest signs, and fixing the water source.",
 ["/gutter-replacement/", "/roof-ventilation/", "/ridge-vent-vs-box-vent/", "/ice-dams/"]),

("/roof-decking-replacement/", "Roof Decking Replacement Cost: Plywood and OSB | Bedrock Roof", "Roof decking replacement: cost per sheet and when it's needed",
 "Roof decking (sheathing) replacement costs about $2 to $5 per sq ft installed; plywood sheets $16 to $64. Signs of bad decking and how roofers price it.",
 "The wood under your shingles isn't visible until tear-off. Here's how roofers decide what to replace and how to avoid surprise charges.",
 f"""<div class="callout quick"><b>Quick answer:</b> Replacing roof decking (sheathing) typically costs about <b>$2 to $5 per square foot</b> installed per HomeGuide, with plywood material at about $16 to $64 per sheet and OSB about $9 to $60. Angi's 2026 data puts a full sheathing job around $6,400 on average. Most reroofs only need a few sheets replaced, so ask for a per-sheet price in the contract. {_src(HG_DECK, ANGI_DECK)}</div>
<h2>When decking needs replacing</h2>
<ul><li>Soft or spongy spots when walking the roof.</li>
<li>Visible sagging between rafters. See <a href="/sagging-roof/">sagging roof</a>.</li>
<li>Rot, delamination or mold seen from the attic.</li>
<li>Old plank (board) decking with wide gaps, which some shingle manufacturers don't allow without a solid overlay.</li>
<li>Damage from long-term leaks, condensation or ice dams. See <a href="/attic-condensation-vs-roof-leak/">attic condensation</a>.</li></ul>
<h2>Costs</h2>
<table><thead><tr><th>Item</th><th>Typical cost</th></tr></thead><tbody>
<tr><td>Installed, per sq ft</td><td>$2&ndash;$5</td></tr>
<tr><td>Plywood, per 4x8 sheet (material)</td><td>$16&ndash;$64</td></tr>
<tr><td>OSB, per sheet (material)</td><td>$9&ndash;$60</td></tr>
<tr><td>Labor, per sq ft</td><td>$1.50&ndash;$3</td></tr>
<tr><td>Rafter replacement, per sq ft</td><td>$5&ndash;$14</td></tr></tbody></table>
<p>{_src(HG_DECK)} Full sheathing replacement averages about $6,400 nationally in 2026, with most jobs $2,600 to $9,000. {_src(ANGI_DECK)}</p>
<h2>Plywood vs. OSB</h2>
<p>Both are common and accepted by codes and shingle makers. Plywood handles getting wet a bit better and holds nails well; OSB is usually cheaper and very uniform. Thickness matters more than type: follow local code and the shingle manufacturer's requirements.</p>
<h2>Avoiding surprise charges</h2>
<ol><li>Ask for a per-sheet replacement price in the contract.</li>
<li>Ask whether an allowance (a number of sheets) is included.</li>
<li>Ask the roofer to photograph damaged decking before replacing it.</li></ol>
<p>See <a href="/roofing-contract/">what belongs in a roofing contract</a> and <a href="/roof-replacement-process/">the roof replacement process</a>.</p>
<h2>Get a quote</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Roof decking replacement", "tearoff",
 [("How much does it cost to replace roof decking?", "HomeGuide puts it at about $2 to $5 per square foot installed. Plywood sheets cost about $16 to $64 each for material."),
  ("How do I know if my roof decking is bad?", "Soft spots, sagging between rafters, and rot or mold visible in the attic are common signs. Most is found during tear-off."),
  ("Is OSB or plywood better for roof decking?", "Both are accepted. Plywood handles moisture a little better; OSB is usually cheaper. Thickness and correct installation matter most."),
  ("Do I need all new decking with a new roof?", "Usually not. Most reroofs replace only damaged sheets. Get a per-sheet price in your contract.")],
 "Per-sheet costs, warning signs and avoiding surprise charges.",
 ["/roof-replacement-process/", "/roofing-contract/", "/sagging-roof/", "/roof-overlay-vs-tear-off/"]),

("/solar-panel-removal-reinstall/", "Solar Panel Removal and Reinstall for a New Roof | Bedrock Roof", "Removing and reinstalling solar panels for a new roof",
 "Already have solar and need a new roof? Removal and reinstall typically costs $200 to $500 per panel. Who does it, warranties, permits and timing.",
 "Re-roofing under existing solar takes coordination between a roofer and a solar installer. Here's how it works and what it costs.",
 f"""<div class="callout quick"><b>Quick answer:</b> To replace a roof under existing solar panels, the panels and racking are removed, the roof is replaced, and the system is reinstalled and re-tested. HomeAdvisor's 2025 data puts removal at about <b>$200 to $500 per panel</b>, and EnergySage estimates removal and reinstall at about <b>$200 to $300 per panel</b>, or about $1,500 to $6,000 total. Check your solar warranty first: many require an approved installer to do the work. {_src(HA_SOL, ES_SOL)}</div>
<h2>Steps</h2>
<ol><li>Call your solar installer (or the company that services your system) to confirm warranty rules and schedule.</li>
<li>Get a roof quote that includes new flashing at every racking attachment point.</li>
<li>The solar crew shuts down and disconnects the system and removes panels and racking.</li>
<li>The roofer replaces the roof and installs flashing where mounts will go.</li>
<li>The solar crew reinstalls, reconnects and tests the system; inspections may be needed.</li></ol>
<h2>Costs to plan for</h2>
<table><thead><tr><th>Item</th><th>Typical cost</th></tr></thead><tbody>
<tr><td>Removal, per panel</td><td>$200&ndash;$500</td></tr>
<tr><td>Grid disconnection</td><td>$400&ndash;$600</td></tr>
<tr><td>Permits</td><td>$150&ndash;$1,000</td></tr>
<tr><td>Mounting hardware removal, per panel</td><td>$30&ndash;$50</td></tr></tbody></table>
<p>{_src(HA_SOL)} Some installers have minimum fees for small systems. Storage for panels during the reroof may also apply.</p>
<h2>Warranties</h2>
<ul><li><b>Solar warranties</b> may be voided if an unapproved company removes the system.</li>
<li><b>Roof warranties</b> may exclude leaks at solar mounts unless the roofer flashed them.</li>
<li>Get both companies to agree in writing who is responsible for leaks at mounts.</li></ul>
<h2>Insurance</h2>
<p>If the roof is being replaced after storm damage, ask your insurer whether solar removal and reinstall is included in the claim. It often is when the roof replacement is covered. See <a href="/roof-insurance-claim/">roof insurance claims</a>.</p>
<h2 id="production">What a reroof costs you in lost production</h2>
<p>While the panels are off, the system earns nothing. In Pennsylvania, net metering credits each kWh at the full retail rate up to what you use, so a few weeks offline means a higher electric bill for those weeks. In New Jersey, a residential system in the ADI program also loses the SREC-II it would have earned for each megawatt-hour: <b>$77</b> for systems registered on or after July 27, 2026, $85 for those registered from March 13, 2023 until then (<a href="https://www.nj.gov/bpu/pdf/boardorders/2026/20260521/8C%20ORDER%20ADI%203%20Year%20Review%20Cost%20Cap.pdf" rel="nofollow noopener">New Jersey BPU, ADI three-year review order (May 21, 2026)</a>). Ask both crews for a firm gap between removal and reinstall, and schedule the work outside peak summer production. <span class="src">Source: <a href="https://www.puc.pa.gov/media/2783/using_alternative_energy_at_home_in_pa_factsheet-feb2024.pdf" rel="nofollow noopener">Pennsylvania PUC, Using Alternative Energy at Home (Feb 2024)</a>; <a href="https://www.nj.gov/bpu/pdf/New%20Jersey%20Solar%20Factsheet_FINAL.pdf" rel="nofollow noopener">New Jersey BPU, Solar Successor Program fact sheet</a>.</span></p>
<h2 id="pa-nj-de">Permits in Pennsylvania, New Jersey and Delaware</h2>
<ul><li><b>Roof permit in New Jersey:</b> replacing the existing roof covering on a detached one- or two-family home needs no construction permit anywhere in the state, because the statewide code counts it as ordinary maintenance (<a href="https://law.cornell.edu/regulations/new-jersey/N-J-A-C-5-23-2-7" rel="nofollow noopener">N.J.A.C. 5:23-2.7</a>). Replacing roof sheathing is not included (<a href="https://www.nj.gov/dca/codes/codreg/pdf_rule_adoptions/ord_maint_adopt_3_5_18.pdf" rel="nofollow noopener">NJ DCA, 2018</a>), and neither are townhouses or commercial buildings. Some town websites still say a permit is needed, so confirm with your town first.</li>
<li><b>Putting the panels back in New Jersey:</b> on those same homes, the state says reinstalling existing panels after a typical reroof needs no building permit. An electrical permit is needed if the rails come off and the grounding or bonding is disturbed (<a href="https://nj.gov/dca/codes/publications/pdf_ccc/Spring_2025_CCC.pdf" rel="nofollow noopener">NJ DCA, Construction Code Communicator, Spring 2025</a>).</li>
<li><b>Roof permit in Pennsylvania and Delaware:</b> rules vary by town, and many want a building permit for a full reroof. Check your town's <a href="/roofers/">city page</a>.</li>
<li><b>Electrical elsewhere:</b> disconnecting and reconnecting the system usually needs an electrical permit and inspection, and your utility may need to be told before the system goes back online. In Pennsylvania, interconnection is handled through your utility's website.</li>
<li><b>Incentive paperwork:</b> New Jersey SREC-II registrations and Delaware Green Energy Program grants are tied to the system; ask your installer whether a removal and reinstall needs to be reported.</li></ul>
<p><span class="src">Source: <a href="https://www.puc.pa.gov/media/2783/using_alternative_energy_at_home_in_pa_factsheet-feb2024.pdf" rel="nofollow noopener">Pennsylvania PUC, Using Alternative Energy at Home (Feb 2024)</a>; <a href="https://www.nj.gov/bpu/pdf/New%20Jersey%20Solar%20Factsheet_FINAL.pdf" rel="nofollow noopener">New Jersey BPU, Solar Successor Program fact sheet</a>; <a href="https://dnrec.delaware.gov/climate-coastal-energy/energy-office/programs/gep/" rel="nofollow noopener">Delaware DNREC, Green Energy Program</a>.</span></p>
<h2 id="commercial">Commercial roofs with solar</h2>
<p>On flat commercial roofs, arrays are often ballasted or attached to the membrane. Reroofing under them means removing and storing the racking, sometimes with a crane. Before a commercial reroof, check whether the solar lease or power purchase agreement says who pays for removal and lost production. See <a href="/commercial-roof-replacement-cost/">commercial roof replacement cost</a>.</p>
<h2>Planning solar on an older roof?</h2>
<p>If you don't have solar yet, see <a href="/replace-roof-before-solar/">should you replace your roof before solar</a>.</p>
<h2>Get a roof quote</h2>
<p><a href="#quote">Request a free inspection and quote</a>, and mention you have solar.</p>""",
 "Solar removal and reinstall", "home2",
 [("Do I lose solar credits while the panels are off for a new roof?", "Yes. The system produces nothing while it is off. In New Jersey a residential ADI system also misses the SREC-II it would earn per megawatt-hour ($77 for systems registered since July 27, 2026; $85 for most earlier ones), so keep the gap short."),
 ("How much does it cost to remove and reinstall solar panels?", "EnergySage estimates about $200 to $300 per panel, or roughly $1,500 to $6,000 total. HomeAdvisor lists removal at about $200 to $500 per panel."),
  ("Who removes solar panels for a roof replacement?", "Usually the original solar installer or an approved solar contractor, to protect the system warranty. Some roofers coordinate it."),
  ("Does homeowners insurance pay for solar removal during a roof claim?", "Often, if the roof replacement itself is covered. Ask your adjuster to include it."),
  ("Can a roof be repaired without removing solar panels?", "Small repairs at the edges sometimes can. Repairs under the array usually require removing some panels.")],
 "Per-panel costs, warranties and coordinating two crews.",
 ["/replace-roof-before-solar/", "/roof-replacement-process/", "/roof-insurance-claim/", "/roof-flashing/"]),

("/roof-cleaning/", "Roof Cleaning Cost: Soft Wash vs Pressure Wash | Bedrock Roof", "Roof cleaning: cost and safe methods",
 "Roof cleaning costs about $295 to $622 on average. Soft wash vs pressure washing, removing algae and moss, cleaning by roof type, and how often to clean.",
 "Black streaks and moss make a roof look old. How to clean it without damaging it, and what a pro charges.",
 f"""<div class="callout quick"><b>Quick answer:</b> Professional roof cleaning typically costs about <b>$295 to $622</b>, with a national average around $458, or about $0.20 to $0.60 per square foot, per HomeAdvisor. Angi lists a soft wash for a 1,600 sq ft asphalt roof at about $560 to $900. Asphalt shingles should be soft-washed with low pressure and a cleaning solution, not pressure-washed. {_src(HA_CLEAN, ANGI_CLEAN)}</div>
<h2>Methods</h2>
<table><thead><tr><th>Method</th><th>Best for</th><th>1,600 sq ft roof (Angi)</th></tr></thead><tbody>
<tr><td>Soft wash</td><td>Asphalt, clay, concrete tile</td><td>$560&ndash;$900</td></tr>
<tr><td>Chemical wash</td><td>Tar and gravel, rubber</td><td>$450&ndash;$840</td></tr>
<tr><td>Low pressure</td><td>Wood, slate</td><td>$600&ndash;$1,100</td></tr>
<tr><td>High pressure</td><td>Metal</td><td>$350&ndash;$700</td></tr></tbody></table>
<p>{_src(ANGI_CLEAN)}</p>
<h2>Roof cleaning cost by roof size</h2>
<table><thead><tr><th>Roof area</th><th>Typical cost</th></tr></thead><tbody>
<tr><td>1,000 sq ft</td><td>$200&ndash;$600</td></tr>
<tr><td>1,500 sq ft</td><td>$300&ndash;$900</td></tr>
<tr><td>2,000 sq ft</td><td>$400&ndash;$1,200</td></tr>
<tr><td>2,500 sq ft</td><td>$500&ndash;$1,500</td></tr>
<tr><td>3,000 sq ft</td><td>$600&ndash;$1,800</td></tr></tbody></table>
<p>Use roof area, not floor area: slopes and overhangs make the roof bigger than the house below it. Steep pitches, three-story homes, heavy buildup and landscaping that has to be covered push the price up. Labor can be up to 90% of the bill. {_src(ANGI_CLEAN)}</p>
<h2>How to clean a shingle roof: the shingle makers' method</h2>
<p>The Asphalt Roofing Manufacturers Association publishes the method most shingle makers point to. Use it to check what a cleaning company plans to do:</p>
<ol><li>Mix laundry-strength liquid chlorine bleach and water, half and half.</li>
<li>Spray it on and leave it 15 to 20 minutes, without letting it dry completely.</li>
<li>Rinse well with low-pressure water.</li>
<li>Protect plants and nearby surfaces from the runoff the whole time.</li></ol>
<p>Moss lets go slowly. Once it's loose it can come off with a leaf blower, and thick growth may need more than one treatment. {_src(ARMA_CLEAN)} Don't scrape it or yank it off, since granules tend to come with it. Wet, treated shingles are very slippery, so this is a job for someone with fall protection.</p>
<h2>Why not pressure wash shingles?</h2>
<p>The manufacturers' association says never to use a pressure washer on asphalt shingles: it strips granules and very likely causes the roof to fail early. {_src(ARMA_CLEAN)} It can also lift shingles and push water underneath. Soft washing lets the solution do the work, then rinses gently.</p>
<h2>What you're cleaning</h2>
<ul><li><b>Black streaks</b> are usually algae, mostly cosmetic. See <a href="/roof-algae-black-streaks/">black streaks on the roof</a>.</li>
<li><b>Moss</b> holds water and lifts shingles. See <a href="/moss-on-roof/">moss on roof</a>.</li>
<li><b>Lichen</b> clings tightly and may need repeated treatment.</li></ul>
<h2>How often</h2>
<p>Angi suggests cleaning every 5 to 10 years, more often in humid, shady locations. {_src(ANGI_CLEAN)} In between, keep leaves and branches off the roof and trim back shade.</p>
<h2>Do zinc or copper strips stop moss?</h2>
<p>They help, but timing matters. The manufacturers' association recommends metal strips only when the roof is being replaced. Adding them to an existing roof leaves exposed nails or breaks the seal between shingles, and either one can start a leak. {_src(ARMA_CLEAN)} If you're due for a new roof soon, ask for strips or algae-resistant shingles in that bid.</p>
<h2>Clean or replace?</h2>
<p>Cleaning won't fix curling, missing or bald shingles. If the roof is near the end of its life, put the money toward a replacement with algae-resistant shingles. See <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a>.</p>
<h2>Get a roof inspection</h2>
<p><a href="#quote">Request a free inspection</a> to check whether your roof needs cleaning, repair or replacement.</p>""",
 "Roof cleaning", "home2",
 [("How much does roof cleaning cost?", "HomeAdvisor puts the national average around $458, typically $295 to $622, or about $0.20 to $0.60 per square foot."),
  ("Is it safe to pressure wash a roof?", "Not for asphalt shingles. High pressure strips granules and can force water under shingles. Soft washing is the safe method."),
  ("What do professionals use to clean roofs?", "For asphalt shingles, the manufacturers' method is a half-and-half mix of laundry-strength bleach and water, left 15 to 20 minutes and rinsed at low pressure."),
  ("How much does it cost to clean a 2,000 square foot roof?", "About $400 to $1,200, according to Angi, more for steep roofs or heavy moss."),
  ("How often should a roof be cleaned?", "Every 5 to 10 years is common, more often in humid, shady areas."),
  ("Does roof cleaning extend roof life?", "Removing moss and debris helps prevent moisture damage, but cleaning won't fix worn-out shingles.")],
 "Costs, soft wash vs pressure wash and how often.",
 ["/moss-on-roof/", "/roof-algae-black-streaks/", "/signs-you-need-a-new-roof/", "/gutter-replacement/"]),
]

PROBLEMS = [g[0] for g in G7C[:9]]
SERVICES = [g[0] for g in G7C[9:]]
