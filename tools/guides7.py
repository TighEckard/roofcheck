"""Winter roofing guides (added 2026-12-02): questions people search in December through February.
Every figure is cited inline to a source checked when written. Same tuple layout as guides6a.py."""

def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

def _src(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"

GAF_COOL = _a("https://www.gaf.com/en-us/blog/residential-roofing/cool-weather-roofing-must-know-tips-for-installing-shingles-in-cool-temperatures-281474980457570", "GAF, cool-weather shingle installation (2025)")
ARMA_COLD = _a("https://www.asphaltroofing.org/recommendations-for-installation-of-asphalt-roofing-shingles-in-cold-weather/", "Asphalt Roofing Manufacturers Association, cold-weather installation")
PNNL_COND = _a("https://basc.pnnl.gov/resource-guides/condensation-control-attics-and-roofs-cold-weather", "U.S. DOE Building America Solution Center, attic condensation control")
STRIB = _a("https://www.startribune.com/how-to-prevent-frost-in-the-attic/236530961", "Star Tribune / Structure Tech home inspectors, attic frost")
MEMA = _a("https://www.maine.gov/mema/hazards/natural-hazards/severe-winter-storms/roof-snow-removal", "Maine Emergency Management Agency, roof snow removal")
PNNL_SNOW = _a("https://basc.pnnl.gov/resource-guides/managing-snow-loads-roofs-and-decks", "U.S. DOE Building America Solution Center, snow loads")
GAF_SNOW = _a("https://www.gaf.com/en-us/blog/your-home/how-much-snow-can-a-roof-handle-safely-signs-risks-and-when-to-call-a-pro-281474980477586", "GAF, how much snow can a roof handle (2025)")
NWS_ICE = _a("https://forecast.weather.gov/glossary.php?word=ice+storm", "National Weather Service glossary, ice storm")
NWS_LWX = _a("https://www.weather.gov/lwx/IdentifyThreatsIce", "National Weather Service Baltimore/Washington, ice threats")
PROG = _a("https://www.progressive.com/answers/does-home-insurance-cover-roof-leaks/", "Progressive, roof leak coverage (2025)")
WA_OIC = _a("https://www.insurance.wa.gov/insurance-resources/home-insurance/how-home-insurance-works/leaks-water-damage-and-mold", "Washington State Insurance Commissioner, leaks, water damage and mold")
FL_1Y = _a("https://www.flsenate.gov/Laws/Statutes/2025/627.70132", "Florida Statutes s. 627.70132")
III_HO = _a("https://www.iii.org/fact-statistic/facts-statistics-homeowners-and-renters-insurance", "Insurance Information Institute, homeowners losses by cause 2020-2024 (Verisk/ISO data)")
NW_LEAK = _a("https://www.nerdwallet.com/insurance/homeowners/learn/does-homeowners-insurance-cover-roof-leaks", "NerdWallet, roof leak coverage (2026, citing Angi)")

G7 = [
# ---------------------------------------------------------------- 1. LEAK AFTER SNOW
("/roof-leak-after-snow/", "Roof Leaking After Snow or When Snow Melts? Causes & Fixes | Bedrock Roof", "Why is my roof leaking after snow?",
 "A roof that leaks only when snow melts usually has an ice dam, attic frost, or a flashing gap. How to tell which, what to do today, and when to call a roofer.",
 "The three usual causes of winter-only leaks, how to tell them apart from inside the house, and the safe first steps.",
 f"""<div class="callout quick"><b>Quick answer:</b> A roof that leaks only during a thaw almost always has one of three problems: an <b>ice dam</b> at the eaves pushing meltwater under the shingles, <b>attic frost</b> melting on the underside of the roof deck, or a <b>flashing or vent gap</b> that snowmelt finds but ordinary rain doesn't. Where the water shows up, and when, tells you which. Move belongings, catch the drip, and get a roofer to look once it's safe; don't climb a snowy roof. {_src(PNNL_COND, MEMA)}</div>
<h2>Cause 1: ice dams</h2>
<p>Heat escaping from the house warms the roof deck, snow melts, and the water refreezes at the cold eave. The ridge of ice traps the next round of meltwater, which backs up under the shingles. Ice-dam leaks show up near exterior walls, at the top of walls and around windows below the eaves, usually a day or two into sunny thaw weather. See our full guide to <a href="/ice-dams/">ice dams</a>. Roofs in ice-dam areas should have self-adhering, polymer-modified underlayment at the eaves; if yours doesn't, that's worth fixing at the next re-roof. {_src(ARMA_COLD)}</p>
<h2>Cause 2: attic frost (not a roof leak at all)</h2>
<p>Warm, moist indoor air leaks into the cold attic and its moisture freezes on the underside of the roof sheathing and nails. On the first warm day, that frost melts and rains down onto the insulation and ceiling, which looks exactly like a roof leak. Frost itself does little harm, but repeated meltwater causes stains, mold and rotted sheathing. {_src(PNNL_COND, STRIB)} Signs it's frost: drips spread across the attic instead of one spot, rusty nail tips poke through the deck, and it happens on sunny days with no rain or obvious ice dam. See <a href="/attic-condensation-vs-roof-leak/">attic condensation vs. roof leak</a>.</p>
<h2>Cause 3: flashing, vents and chimneys</h2>
<p>Snow sits against chimneys, skylights, walls and pipe boots for days, and slow meltwater finds small gaps that a quick rain runs past. Leaks in one spot around a chimney, skylight or bathroom vent point here. See <a href="/chimney-leak/">chimney leaks</a> and <a href="/roof-flashing/">roof flashing</a>.</p>
<h2>How to tell which one you have</h2>
<table><thead><tr><th>Clue</th><th>Most likely cause</th></tr></thead><tbody>
<tr><td>Water at the top of an exterior wall or window, icicles and a ridge of ice at the gutter</td><td>Ice dam</td></tr>
<tr><td>Damp insulation across a wide area, frost or wet wood on the underside of the deck, drips from nail tips</td><td>Attic frost / condensation</td></tr>
<tr><td>One wet spot below a chimney, skylight, vent pipe or wall</td><td>Flashing or vent boot</td></tr>
<tr><td>Ceiling sagging or bulging with water, cracks, doors suddenly sticking</td><td>Get people out of the room and call for help now (possible snow overload)</td></tr></tbody></table>
<p>The last row matters: sagging sections, cracked framing, sticking doors and popping sounds are signs a roof is overloaded, and emergency managers say to leave the building and have it inspected. {_src(MEMA)}</p>
<h2>What to do today</h2>
<ol><li>Move furniture and electronics, put down buckets and towels, and photograph the damage with dates.</li>
<li>If a ceiling bulges with water, a small hole at the lowest point drains it in a controlled way; keep the room clear.</li>
<li>From the ground only, pull snow off the lower few feet of roof with a roof rake, leaving a couple of inches on the shingles. Don't use ladders, heat guns or open flame, and keep aluminum rakes away from power lines. {_src(MEMA)}</li>
<li>Look in the attic with a flashlight: frost and wet nails mean condensation; a wet stripe near the eaves means an ice dam.</li>
<li>Call a roofer for anything that needs someone on the roof. Steaming ice dams off is a pro job.</li></ol>
<h2>Is a winter leak covered by insurance?</h2>
<p>Often it depends on the cause. Damage from the weight of ice and snow is a commonly covered peril, while leaks from wear and tear or lack of maintenance usually aren't. {_src(PROG)} Ice dam coverage varies by policy. See <a href="/roof-leak-insurance/">does homeowners insurance cover a roof leak</a>.</p>
<h2>Get it looked at before the next thaw</h2>
<p>Winter leaks tend to come back with every melt. A roofer can tell an ice dam from a flashing problem in one visit and make a temporary fix until spring. Bedrock Roof connects you with an independent local roofer for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Roof leak after snow", "home3",
 [("Why does my roof only leak when snow melts?", "Usually because of an ice dam at the eaves, frost in the attic melting on a warm day, or a flashing gap at a chimney, skylight or vent that slow snowmelt can reach but rain runs past."),
  ("Can melting snow leak through a roof that doesn't leak in rain?", "Yes. Snowmelt sits on the roof for days and can back up under shingles behind an ice dam. Attic frost can also melt and drip even when the roof itself is sound."),
  ("Should I get on the roof to remove snow?", "No. Emergency managers advise using a roof rake from the ground, leaving a couple of inches of snow, and hiring professionals for anything that requires getting on the roof."),
  ("Is a roof leak from an ice dam covered by insurance?", "It depends on your policy and the cause. Damage from the weight of ice and snow is commonly covered, while leaks from wear and tear usually aren't. Ask your insurer.")],
 "Ice dams, attic frost or flashing: how to tell and what to do.",
 ["/ice-dams/", "/attic-condensation-vs-roof-leak/", "/roof-leak/", "/snow-on-roof/"]),

# ---------------------------------------------------------------- 2. ATTIC CONDENSATION
("/attic-condensation-vs-roof-leak/", "Attic Condensation or Roof Leak? How to Tell (Frost, Wet Nails) | Bedrock Roof", "Attic condensation or roof leak: how to tell the difference",
 "Frost on attic nails and wet sheathing in winter usually means condensation, not a roof leak. How to tell, why it happens, and the fixes that actually work.",
 "Winter attic moisture fools a lot of homeowners into replacing a good roof. Here's how to read the signs.",
 f"""<div class="callout quick"><b>Quick answer:</b> If your attic has <b>frost on the nails and roof deck</b>, damp insulation spread over a wide area, or drips on sunny winter days with no rain, it's most likely <b>condensation</b>: warm, moist house air leaking into a cold attic. A roof leak usually leaves <b>one wet spot</b> that lines up with rain or an ice dam. The fix for condensation is sealing air leaks from the house into the attic and lowering indoor humidity, not a new roof. {_src(PNNL_COND, STRIB)}</div>
<h2>Why attics get frost and condensation</h2>
<p>Indoor air carries moisture from showers, cooking, people and humidifiers. When it leaks into the attic through gaps around light fixtures, pipes, chimneys, attic hatches and top plates, its vapor condenses on the coldest surfaces, which in winter are the roof sheathing and the nail tips poking through it. In cold weather it freezes as frost. Frost itself does little harm, but when it melts it soaks the wood and insulation, leading to stains, mold and delaminating sheathing. {_src(PNNL_COND, STRIB)}</p>
<h2>Condensation vs. roof leak: the signs</h2>
<table><thead><tr><th>What you see</th><th>Condensation</th><th>Roof leak</th></tr></thead><tbody>
<tr><td>Where</td><td>Spread across the attic, often worst on the north side and near the top</td><td>One spot or a stripe, usually under a chimney, vent, valley or the eaves</td></tr>
<tr><td>When</td><td>Cold snaps, then dripping on sunny days</td><td>During or right after rain, or during a thaw with an ice dam</td></tr>
<tr><td>Nails</td><td>Frost-covered or rusty nail tips, drips from many nails</td><td>Usually fine except at the leak</td></tr>
<tr><td>Wood</td><td>Dark staining or mold across many sheathing panels</td><td>A water trail running down rafters from one point</td></tr>
<tr><td>Insulation</td><td>Evenly damp or matted</td><td>A soaked patch</td></tr></tbody></table>
<h2>Fixes that work</h2>
<ol><li><b>Seal air leaks first.</b> Building scientists say the main fix is sealing air leaks at the ceiling plane: around fixtures, plumbing and wiring holes, the attic hatch and duct chases. {_src(PNNL_COND)} Home inspectors add that sealing should come before adding insulation, because extra insulation makes the attic colder and can make frost worse if leaks stay open. {_src(STRIB)}</li>
<li><b>Lower indoor humidity.</b> Aim for about 30% to 50% relative humidity in the heating season. {_src(PNNL_COND)} Vent bathroom fans outdoors, not into the attic, and run them 30 to 60 minutes after showers; use the kitchen fan when cooking; go easy on humidifiers. {_src(STRIB)}</li>
<li><b>Check ventilation, but don't start there.</b> Code minimum attic ventilation is about 1 sq ft of net free vent area per 150 sq ft of attic floor (or 1 per 300 with conditions), split between low intake and high exhaust, with baffles keeping about 2 inches of space above the insulation at the eaves. {_src(PNNL_COND)} Adding vents in the wrong places can pull more house air into the attic. {_src(STRIB)}</li>
<li><b>Dry out other moisture sources</b> such as wet basements and crawl spaces, and check that ductwork in the attic isn't leaking warm air. {_src(STRIB)}</li></ol>
<h2>When it is time to call a roofer</h2>
<ul><li>The wet area lines up with a chimney, skylight, vent or valley.</li>
<li>You see daylight through the deck, or the sheathing is soft when pressed.</li>
<li>Mold or rot has spread across many panels; sheathing may need replacing.</li>
<li>Bath fans vent into the attic, or soffit vents are blocked; many roofers fix both during a re-roof.</li></ul>
<p>A good roofer will tell you when the roof isn't the problem. Bedrock Roof connects you with an independent local roofer for a <a href="#quote">free inspection</a>. Related: <a href="/roof-ventilation/">roof ventilation</a>, <a href="/roof-leak-after-snow/">roof leaking after snow</a>.</p>""",
 "Attic condensation vs. leak", "home5",
 [("Is frost in the attic normal?", "A little frost on very cold nights is common, but heavy frost on nails and sheathing means too much warm, moist house air is leaking into the attic. When it melts it can stain and rot the wood."),
  ("How do I stop condensation in my attic?", "Seal air leaks from the house into the attic first, keep indoor humidity around 30% to 50% in winter, vent bathroom and kitchen fans outdoors, then check that intake and exhaust ventilation is balanced."),
  ("Will more attic insulation fix frost?", "Not on its own. Home inspectors warn that adding insulation before air sealing makes the attic colder and can increase frost. Seal leaks first."),
  ("Can attic condensation look like a roof leak?", "Yes. Melting frost drips onto insulation and ceilings on sunny winter days and is often mistaken for a roof leak. Condensation is usually spread out; a leak is usually one spot.")],
 "Frost, wet nails and damp insulation: condensation or a leak?",
 ["/roof-ventilation/", "/roof-leak-after-snow/", "/ice-dams/", "/roof-leak/"]),

# ---------------------------------------------------------------- 3. WINTER REPLACEMENT
("/winter-roof-replacement/", "Can You Replace a Roof in Winter? Cold-Weather Rules | Bedrock Roof", "Can you replace a roof in winter?",
 "Yes, a roof can be replaced in winter if the crew follows cold-weather rules: shingles stored warm, hand-sealing below 40°F, and a dry deck. Pros, cons and what to ask.",
 "What the shingle makers say about installing in the cold, the real pros and cons, and how to make sure a winter job is done right.",
 f"""<div class="callout quick"><b>Quick answer:</b> Yes. Asphalt shingles can be installed in winter when the crew follows the manufacturer's cold-weather instructions. GAF recommends installing at <b>40&deg;F or above</b>, and allows colder installs with precautions: store shingles warm (about 70&deg;F for 24 hours), <b>hand-seal</b> shingles with dabs of approved asphalt cement because the factory sealant strip needs warmth and sun to activate, and only work on a deck free of snow, frost and ice. Following those instructions keeps the warranty intact. {_src(GAF_COOL, ARMA_COLD)}</div>
<h2>Why cold matters</h2>
<ul><li><b>Brittle shingles:</b> below about 40&deg;F shingles lose flexibility and can crack when bent, dropped or nailed; hips, ridges and valleys are the riskiest. {_src(GAF_COOL, ARMA_COLD)}</li>
<li><b>Sealing:</b> most shingles use a heat-activated sealant strip. In cold weather it may not bond for weeks, so shingles are more exposed to wind until it does, which is why hand-sealing is recommended. {_src(ARMA_COLD, GAF_COOL)}</li>
<li><b>Nail guns:</b> cold drops air-compressor pressure, so nails can be under- or over-driven; GAF tells crews to check pressure often. {_src(GAF_COOL)}</li>
<li><b>Safety:</b> frost or ice on the deck makes sloped-roof work hazardous. {_src(ARMA_COLD)}</li></ul>
<h2>Pros of a winter roof replacement</h2>
<ul><li><b>Scheduling:</b> roofers are often less booked than in spring and fall storm season, so you may get a start date sooner. See <a href="/best-time-to-replace-roof/">the best time to replace a roof</a>.</li>
<li><b>Don't wait on a failing roof:</b> a roof that's already leaking or losing shingles usually costs more if it waits for spring, because water damages decking, insulation and ceilings.</li>
<li><b>Ice-dam protection:</b> a re-roof is the moment to add self-adhering ice barrier underlayment at the eaves in snow country. {_src(ARMA_COLD)}</li></ul>
<h2>Cons</h2>
<ul><li>Shorter days and weather delays can stretch the job.</li>
<li>Extra labor for warming and hand-sealing can add cost.</li>
<li>Not every roof type is a good fit; some low-slope membranes and adhesives have their own temperature limits, so ask about the specific product.</li></ul>
<h2>Questions to ask a roofer about a winter job</h2>
<ol><li>What are the manufacturer's cold-weather instructions for this shingle, and will you follow them?</li>
<li>Where will bundles be stored before they go on the roof?</li>
<li>Will you hand-seal, and with what product?</li>
<li>How will you clear snow and frost from the deck each morning?</li>
<li>How will you protect the open roof overnight if weather turns?</li>
<li>Will my manufacturer warranty be registered as normal?</li></ol>
<p>More: <a href="/questions-to-ask-a-roofer/">questions to ask a roofer</a>, <a href="/roof-replacement-process/">the roof replacement process</a>, <a href="/roof-replacement-cost/">roof replacement cost</a>.</p>
<h2>Get a winter quote</h2>
<p>Bedrock Roof connects you with independent local roofers for a <a href="#quote">free inspection and quote</a>, in any season.</p>""",
 "Winter roof replacement", "shingles",
 [("What is the lowest temperature to install shingles?", "GAF recommends installing at 40°F or above, and allows colder installation if crews follow its cool-weather precautions such as warm storage and hand-sealing. Always follow the specific manufacturer's instructions."),
  ("Do shingles seal in cold weather?", "The factory sealant strip needs warmth and sun to activate, so in cold weather it may not bond right away. Manufacturers recommend hand-sealing with approved asphalt cement."),
  ("Does a winter installation void the warranty?", "Not if the roofer follows all of the manufacturer's application instructions, including the cold-weather provisions, according to GAF."),
  ("Is winter a cheaper time to replace a roof?", "Roofers are often less busy in winter, which can mean faster scheduling and sometimes more room to negotiate, but cold-weather precautions can add labor. Compare at least two quotes.")],
 "Cold-weather rules, pros and cons, and what to ask.",
 ["/best-time-to-replace-roof/", "/roof-replacement-process/", "/roof-replacement-cost/", "/ice-dams/"]),

# ---------------------------------------------------------------- 4. SNOW ON ROOF
("/snow-on-roof/", "How Much Snow Can a Roof Hold? When to Remove It | Bedrock Roof", "How much snow can a roof hold?",
 "Most home roofs handle about 20 lb per sq ft: roughly 4 ft of fresh snow, 2 ft of packed snow, or a few inches of ice. Warning signs and safe removal.",
 "Snow weights in plain numbers, the warning signs of an overloaded roof, and how to clear snow without getting hurt.",
 f"""<div class="callout quick"><b>Quick answer:</b> A typical home roof can handle about <b>20 pounds per square foot</b> of snow and ice before it's stressed, unless it's damaged or decayed. That works out to roughly <b>4 feet of fresh snow</b> or about <b>2 feet of old, packed snow</b>, while <b>1 inch of ice</b> weighs about as much as a foot of fresh snow. Older roofs, or roofs with past problems, may handle less. {_src(MEMA, PNNL_SNOW)}</div>
<h2>How much snow weighs</h2>
<table><thead><tr><th>Type</th><th>Weight</th><th>Roughly how much makes 20 lb/sq ft</th></tr></thead><tbody>
<tr><td>Fresh, light snow</td><td>10&ndash;12 in &asymp; 5 lb/sq ft</td><td>About 4 ft</td></tr>
<tr><td>Old, packed snow</td><td>3&ndash;5 in &asymp; 5 lb/sq ft</td><td>About 2 ft</td></tr>
<tr><td>Heavy, wet snow</td><td>Up to about 21 lb/sq ft per foot</td><td>About 1 ft</td></tr>
<tr><td>Ice</td><td>1 in &asymp; 5 lb/sq ft</td><td>About 4 in</td></tr></tbody></table>
<p>{_src(MEMA, PNNL_SNOW)} Two feet of old snow plus two feet of new could weigh around 60 lb per square foot, which is well past what most homes are built for. {_src(MEMA)} Rain falling on snow, melt-refreeze cycles and drifting behind dormers and higher roofs make it heavier. {_src(PNNL_SNOW)} Many roofs are designed around a 20 psf baseline, but capacity depends on pitch, materials, age, local code and the condition of the framing. {_src(GAF_SNOW)}</p>
<h2>Warning signs of too much snow</h2>
<ul><li>A sagging roofline or ceiling.</li>
<li>New cracks in walls or ceilings, or interior doors and windows that suddenly stick or pop open.</li>
<li>Creaking, popping or cracking sounds.</li>
<li>Gutters pulling away, severe leaks, bent or split framing in the attic.</li></ul>
<p>{_src(MEMA, GAF_SNOW)} If you see these, emergency managers advise getting everyone out and having the building inspected. {_src(MEMA)}</p>
<h2>How to remove snow safely</h2>
<ol><li>Stay on the ground and use a long-handled roof rake. Work from the edge, pull small amounts at a time, and leave 2 to 3 inches on the roof so you don't tear shingles. {_src(MEMA)}</li>
<li>Keep metal rakes away from power lines: aluminum conducts electricity. {_src(MEMA)}</li>
<li>No ladders, heat guns, blowtorches or open flame. {_src(MEMA)}</li>
<li>For flat or low-slope roofs, use plastic shovels and leave an inch or two. {_src(PNNL_SNOW)}</li>
<li>Hire professionals for deep, compacted or icy snow, and for anything that means getting on the roof. {_src(GAF_SNOW, MEMA)}</li></ol>
<h2>After the snow</h2>
<p>Heavy snow seasons often leave behind ice-dam damage, bent gutters, cracked shingles and stressed framing. A spring inspection catches it while it's still a repair. If snow did damage the roof, the weight of ice and snow is a commonly covered peril on home insurance. {_src(PROG)} See <a href="/ice-dams/">ice dams</a>, <a href="/sagging-roof/">sagging roofs</a> and, for flat commercial roofs, <a href="/commercial-roof-snow-load/">commercial roof snow load</a>.</p>
<p>Worried about your roof? Bedrock Roof connects you with an independent local roofer for a <a href="#quote">free inspection</a>.</p>""",
 "How much snow a roof can hold", "home4",
 [("How much snow is too much for a roof?", "Most home roofs handle about 20 pounds per square foot. That's roughly 4 feet of fresh snow, about 2 feet of packed snow, or around 4 inches of ice. Older or damaged roofs may handle less."),
  ("Should I remove snow from my roof?", "Usually only if it's very deep, wet or icy, or you see warning signs like sagging, cracks or sticking doors. Use a roof rake from the ground and leave a few inches on the shingles."),
  ("What are signs a roof might collapse from snow?", "Sagging, new cracks in walls or ceilings, doors that stick or pop open, creaking or popping sounds, and bent or split framing. Get out and have the building inspected."),
  ("Does insurance cover roof damage from snow?", "Damage from the weight of ice, snow or sleet is a commonly covered peril on homeowners policies, but coverage depends on your policy and the roof's condition.")],
 "Snow weights, warning signs and safe removal.",
 ["/ice-dams/", "/sagging-roof/", "/roof-leak-after-snow/", "/commercial-roof-snow-load/"]),

# ---------------------------------------------------------------- 5. ICE STORM
("/ice-storm-roof-damage/", "Ice Storm Roof Damage: What to Check and Claim | Bedrock Roof", "Ice storm roof damage: what to check and what to do",
 "Ice storms damage roofs through falling limbs, ice weight and ice dams. What to check from the ground, what to photograph for insurance, and when to call a roofer.",
 "After freezing rain, the danger is mostly trees, weight and leaks. Here's a safe checklist.",
 f"""<div class="callout quick"><b>Quick answer:</b> The National Weather Service calls it an ice storm when freezing rain builds up damaging ice, usually <b>a quarter inch or more</b>, which brings down trees and power lines. For roofs, the main risks are <b>falling limbs</b>, the <b>weight of the ice</b> itself, and <b>leaks from ice dams</b> as it melts. Check from the ground, photograph everything, tarp only if it's safe, and call your insurer and a roofer. {_src(NWS_ICE)}</div>
<h2>How ice storms damage roofs</h2>
<ul><li><b>Trees and limbs:</b> ice-loaded branches break and fall onto roofs, puncturing shingles and decking. Storms with more than an inch of glaze on trees and lines are described by forecasters as catastrophic. {_src(NWS_LWX)} See <a href="/tree-fell-on-roof/">what to do when a tree falls on your roof</a>.</li>
<li><b>Weight:</b> an inch of ice weighs about 5 pounds per square foot, as much as a foot of fresh snow; most home roofs are built for about 20. {_src(MEMA, PNNL_SNOW)}</li>
<li><b>Gutters and eaves:</b> heavy ice pulls gutters and fascia loose.</li>
<li><b>Ice dams and leaks:</b> ice at the eaves traps meltwater that backs up under shingles. See <a href="/ice-dams/">ice dams</a>.</li></ul>
<h2>Safe checklist after the storm</h2>
<ol><li>Stay clear of downed power lines and hanging limbs; report lines to the utility.</li>
<li>From the ground, look for broken limbs on the roof, holes, missing shingles, sagging, and gutters pulled away.</li>
<li>Inside, check ceilings and the attic for water, light coming through, and cracked framing. Sagging, cracking sounds or sticking doors mean get out and have it inspected. {_src(MEMA)}</li>
<li>Photograph and video everything with dates before anything is moved, and keep receipts.</li>
<li>Don't climb an icy roof. A roofer or tree service can remove limbs and put on an <a href="/emergency-roof-tarp/">emergency tarp</a>.</li>
<li>Call your insurer early. Damage from falling trees and the weight of ice, snow or sleet are commonly covered perils. {_src(PROG)} See <a href="/roof-insurance-claim/">how to file a roof insurance claim</a>.</li></ol>
<h2>Watch for storm chasers</h2>
<p>Big ice storms bring out-of-town crews knocking on doors. Never sign anything on the spot, never pay large deposits up front, and check licenses and insurance. Our <a href="/roofing-scams/">roofing scams guide</a> lists the red flags.</p>
<h2>Get a local roofer out</h2>
<p>Bedrock Roof connects you with an independent local roofer for a <a href="#quote">free inspection</a> and written damage notes you can give your insurer. Related: <a href="/storm-damage/">what to do after storm damage</a>, <a href="/emergency-roof-repair/">emergency roof repair</a>.</p>""",
 "Ice storm roof damage", "roofsky",
 [("How much ice is an ice storm?", "The National Weather Service generally means damaging ice from freezing rain, usually a quarter inch or more. Warning criteria vary by state."),
  ("Can ice weight damage a roof?", "Yes. An inch of ice weighs about 5 pounds per square foot, the same as a foot of fresh snow, and most home roofs are built for about 20 pounds per square foot."),
  ("Does insurance cover ice storm roof damage?", "Damage from falling trees and from the weight of ice, snow or sleet is commonly covered on homeowners policies, minus your deductible. Wear and tear is not. Check your policy."),
  ("Should I get on the roof after an ice storm?", "No. Check from the ground and from the attic, and let a roofer or tree service handle limbs, tarping and anything on the roof.")],
 "Trees, ice weight and leaks: a safe after-storm checklist.",
 ["/tree-fell-on-roof/", "/storm-damage/", "/emergency-roof-tarp/", "/roof-insurance-claim/"]),

# ---------------------------------------------------------------- 6. LEAK INSURANCE
("/roof-leak-insurance/", "Does Homeowners Insurance Cover a Roof Leak? | Bedrock Roof", "Does homeowners insurance cover a roof leak?",
 "Insurance usually covers a roof leak caused by a sudden event like hail, wind, a fallen tree or snow weight, not wear and tear. What's covered, what isn't, and how to claim.",
 "What decides whether a leak is covered, what the payout looks like, and how to file without hurting your claim.",
 f"""<div class="callout quick"><b>Quick answer:</b> Usually <b>yes if a covered event caused it</b>, and <b>no if the roof simply wore out</b>. Leaks from hail, strong wind, falling trees, fire, lightning and the weight of ice, snow or sleet are commonly covered, up to your limit and minus your deductible. Leaks from age, wear and tear, lack of maintenance, animals or rot generally aren't. {_src(PROG, NW_LEAK)}</div>
<h2>Usually covered vs. usually not</h2>
<table><thead><tr><th>Usually covered (sudden, accidental)</th><th>Usually not covered</th></tr></thead><tbody>
<tr><td>Hail punctures or cracks shingles</td><td>Old, worn-out shingles</td></tr>
<tr><td>Wind tears shingles off</td><td>Lack of maintenance, clogged gutters</td></tr>
<tr><td>A tree falls on the roof</td><td>Animal or pest damage</td></tr>
<tr><td>Weight of ice, snow or sleet</td><td>Rot, mold from long-term leaks</td></tr>
<tr><td>Fire or lightning</td><td>Faulty workmanship, flooding, earthquakes</td></tr></tbody></table>
<p>{_src(PROG, NW_LEAK)} Interior damage from a covered leak, like ceilings and belongings, is often covered too, and mold from a covered leak may be paid up to a limit. {_src(PROG)}</p>
<h2 id="numbers">How common are water and roof claims?</h2>
<p>Water is one of the two biggest reasons homeowners file claims. In insurance industry data for 2020 to 2024, <b>water damage and freezing</b> made up 20.5% to 28.4% of all homeowners losses each year (22.2% in 2024), second only to <b>wind and hail</b> (39.1% to 48.2%; 46.4% in 2024). {_src(III_HO)}</p>
<table><thead><tr><th>Cause (2020-2024 average)</th><th>Claims per 100 insured homes per year</th><th>Average paid per claim</th></tr></thead><tbody>
<tr><td>Wind and hail</td><td>2.97</td><td>$15,708</td></tr>
<tr><td>Water damage and freezing</td><td>1.42</td><td>$17,240</td></tr>
<tr><td>Fire and lightning</td><td>0.21</td><td>$101,092</td></tr>
<tr><td>All property damage</td><td>5.48</td><td>$18,327</td></tr></tbody></table>
<p>{_src(III_HO)} Two things follow for a leak. First, when a storm opens the roof, the claim is often filed as wind or hail damage, and the water damage inside rides along with it. Second, the average water claim is far larger than the typical $360 to $1,550 leak repair, because the expensive part is usually the soaked drywall, insulation, flooring and belongings, not the roof. That is why stopping the water fast matters more than anything else you do.</p>
<h2 id="gradual">"Sudden and accidental" vs. "gradual": the word that decides most leak claims</h2>
<p>Policies generally pay for damage that happens suddenly, and exclude damage that builds slowly from wear, rot or a leak left alone. {_src(PROG, NW_LEAK)} In practice the adjuster looks for clues of age: dark rings on the ceiling from many wet-dry cycles, rotten decking around the leak, mold growth, or shingles that are worn bare across the roof. A fresh stain that appeared the morning after a windstorm, with missing shingles on the roof, points the other way. Report a new leak promptly and keep the dated photos; a claim filed months after the water first showed up is much easier to call "gradual."</p>
<p>State regulators give the same warning. Washington's insurance commissioner tells homeowners that damage developing over more than a couple of days usually isn't covered, that storm damage to a roof is usually covered only if you repair it quickly to stop more water, and that damage caused by putting off repairs usually isn't. Mold coverage is often limited and tied to a covered loss. {_src(WA_OIC)}</p>
<h2 id="worth-it">Is the leak worth a claim? Run the numbers first</h2>
<p>A percentage deductible is based on the insured value of the house, not on the size of the damage. That makes many small leaks a bill you pay yourself.</p>
<table><thead><tr><th>Home insured for</th><th>1% wind/hail deductible</th><th>2%</th><th>5%</th></tr></thead><tbody>
<tr><td>$250,000</td><td>$2,500</td><td>$5,000</td><td>$12,500</td></tr>
<tr><td>$400,000</td><td>$4,000</td><td>$8,000</td><td>$20,000</td></tr>
<tr><td>$600,000</td><td>$6,000</td><td>$12,000</td><td>$30,000</td></tr></tbody></table>
<p>So a $1,500 leak repair on a home insured for $400,000 with a 2% wind deductible pays nothing, while $15,000 of soaked ceilings, floors and decking would pay about $7,000 before any depreciation. Find the deductible on your declarations page; wind or hail may have its own line.</p>
<h2 id="examples">Five common leaks, sorted</h2>
<table><thead><tr><th>What happened</th><th>How insurers usually see it</th><th>Best first step</th></tr></thead><tbody>
<tr><td>Wind tore off shingles and it rained that night</td><td>Sudden storm damage</td><td>Photos, tarp, then call the insurer</td></tr>
<tr><td>A rubber pipe boot cracked with age</td><td>Wear and tear</td><td>Pay for the small repair now</td></tr>
<tr><td>A limb punched through the deck</td><td>Sudden, usually covered</td><td>Keep the limb photos and the tree crew's invoice</td></tr>
<tr><td>A ceiling stain that has grown for months</td><td>Gradual</td><td>Fix the source; ask the insurer before assuming</td></tr>
<tr><td>Ice dam backed water under the shingles</td><td>Varies by policy</td><td>Read the ice and water wording, take photos of the ice</td></tr></tbody></table>
<h2 id="deadlines">Don't wait: claim deadlines</h2>
<p>Policies set their own notice rules, and some states add a hard limit. In Florida, a new or reopened claim must be reported within one year of the date of loss and a supplemental claim within 18 months, or it is barred. {_src(FL_1Y)} Elsewhere, look for the "duties after loss" section of your policy.</p>
<h2>What the payout looks like</h2>
<ul><li><b>Deductible:</b> commonly $500 to $2,000. {_src(NW_LEAK)} Many coastal and hail-prone states use percentage deductibles for wind or hail.</li>
<li><b>Repair vs. deductible:</b> an average roof leak repair runs about $360 to $1,550, so a small leak can cost less than your deductible. {_src(NW_LEAK)} See <a href="/roof-repair-cost/">roof repair cost</a>.</li>
<li><b>Roof age:</b> actual cash value policies subtract depreciation based on the roof's age, so older roofs get paid less. {_src(NW_LEAK)} See <a href="/recoverable-depreciation/">recoverable depreciation</a> and <a href="/old-roof-insurance/">old roofs and insurance</a>.</li></ul>
<h2>How to file a roof leak claim</h2>
<ol><li>Stop more damage: catch water, move belongings, and get a tarp on if it's safe. Insurers expect reasonable steps to limit damage; keep receipts.</li>
<li>Photograph the roof (from the ground), the ceiling, attic and belongings, with dates.</li>
<li>Get a roofer's written inspection that names the cause (hail, wind, tree) with photos.</li>
<li>Call your insurer, get a claim number, and be there when the adjuster inspects.</li>
<li>If denied, ask for the reason in writing. See <a href="/roof-claim-denied/">roof claim denied</a>.</li></ol>
<p>More: <a href="/roof-insurance-claim/">roof insurance claim guide</a>, <a href="/roof-insurance-claim-checker/">claim checker tool</a>.</p>
<h2>Get the cause documented</h2>
<p>Whether a leak is covered usually comes down to the cause. Bedrock Roof connects you with an independent local roofer for a <a href="#quote">free inspection</a> with photos you can give your insurer. Whether a claim is approved is always up to your insurance company.</p>""",
 "Roof leak insurance", "couple",
 [("How common are water damage claims on homeowners insurance?", "Very common. Water damage and freezing made up 22.2% of homeowners insurance losses in 2024, second only to wind and hail at 46.4%, and the average water claim paid from 2020 to 2024 was $17,240 (Insurance Information Institute, Verisk/ISO data)."),
  ("How long do I have to file a roof leak claim in Florida?", "One year from the date of loss for a new or reopened claim and 18 months for a supplemental claim, under Florida Statutes s. 627.70132. For a hurricane, the date of loss is the day it made landfall."),
  ("Is a slow roof leak covered by insurance?", "Usually not. Policies cover sudden, accidental damage and generally exclude damage that develops gradually from wear, rot or a leak that was left unrepaired. Report a new leak right away and keep dated photos."),
  ("Does homeowners insurance cover a leaking roof?", "Usually, if a sudden covered event like hail, wind, a fallen tree or the weight of ice and snow caused the leak. Leaks from wear and tear, age or poor maintenance usually aren't covered."),
  ("Is a roof leak from an old roof covered?", "Generally not if the leak comes from age or wear. If a storm damaged an old roof, it may be covered, but actual cash value policies subtract depreciation for the roof's age."),
  ("Should I file a claim for a small roof leak?", "Compare the repair cost to your deductible. Average leak repairs run about $360 to $1,550 and deductibles are commonly $500 to $2,000, so small leaks are often cheaper to fix yourself."),
  ("Does insurance cover water damage from a roof leak?", "Interior damage caused by a covered leak, like ceilings and belongings, is often covered. Damage from a long-term, neglected leak usually isn't.")],
 "What's covered, what isn't, and how to claim.",
 ["/roof-insurance-claim/", "/roof-claim-denied/", "/roof-repair-cost/", "/roof-leak/"]),
]
