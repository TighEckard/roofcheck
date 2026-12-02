"""Interactive roof tools (added 2026-12-02): insurance claim checker, repair-or-replace quiz,
roof age / remaining life estimator. Each runs in the browser (assets/tools.js), shows a result,
then hands the visitor to the quote form with their answers attached to the lead.
Scoring is a plain-English rule of thumb, shown on each page. Nothing here promises coverage or a price."""
import json

def _opt(t, s=0, f=None, a=None, **kw):
    o = {"t": t, "s": s}
    if f: o["f"] = f
    if a: o["a"] = a
    o.update(kw)
    return o

# ------------------------------------------------------------------ insurance claim checker
CLAIM = {
 "id": "claim", "name": "Insurance claim checker", "abbr": "Claim check",
 "start": "Check my roof", "h": "Could insurance cover your roof?",
 "lead": "7 quick questions. Nothing is sent unless you ask for a roofer.",
 "qs": [
  {"id": "cause", "q": "What happened to your roof?", "opts": [
    _opt("Hail", 3, "Hail is a covered peril on most standard homeowners policies.", "hail", need="storm"),
    _opt("High wind or a hurricane", 3, "Wind damage is usually covered, though coastal policies often carry a separate wind or hurricane deductible.", "wind", need="storm"),
    _opt("A tree or debris fell on it", 3, "Sudden damage from a falling tree is usually covered.", "tree", need="storm"),
    _opt("It's leaking, not sure why", 0, "Leaks from age or wear usually aren't covered, but a leak can also be the first sign of storm damage. A roofer can tell the difference.", "leak", need="repair"),
    _opt("It's just old or worn out", -3, "Normal wear and tear from age generally isn't covered by insurance.", "old", need="replacement")]},
  {"id": "when", "q": "When did it happen?", "opts": [
    _opt("In the last month", 2, None, "<1mo"),
    _opt("1 to 6 months ago", 1, None, "1-6mo"),
    _opt("6 to 12 months ago", 0, "Report damage promptly. Most policies require prompt notice, and waiting makes it harder to tie damage to one storm.", "6-12mo"),
    _opt("Over a year ago", -2, "Many policies and some states set time limits on filing roof claims, often one to two years after the storm. Check yours soon.", "1yr+"),
    _opt("Not sure", 0, "It helps to pin down the storm date. Local news or weather service reports of hail or high winds are useful evidence.", "date?")]},
  {"id": "see", "q": "What can you see from the ground or inside?", "help": "Please don't climb on the roof.", "opts": [
    _opt("Missing, torn or lifted shingles", 2, None, "shingles"),
    _opt("Dents on gutters, vents or the AC unit", 2, "Dents on soft metal like gutters, vents and AC fins are a common sign that hail was big enough to damage a roof.", "dents"),
    _opt("A leak or ceiling stain", 1, None, "leak"),
    _opt("Nothing yet, but neighbors are getting roofs", 1, "Hail bruising is often invisible from the ground. Neighbors getting new roofs after the same storm is a strong reason to get yours checked.", "neighbors"),
    _opt("Nothing I can see", 0, None, "nothing")]},
  {"id": "age", "q": "About how old is the roof?", "opts": [
    _opt("Under 10 years", 2, None, "<10y"),
    _opt("10 to 15 years", 1, None, "10-15y"),
    _opt("15 to 20 years", 0, "Older roofs are often paid at actual cash value, which subtracts depreciation for age, so the check may be smaller.", "15-20y"),
    _opt("Over 20 years", -1, "On roofs over about 20 years old, many insurers pay actual cash value or use a roof payment schedule, and some limit coverage. Storm damage can still be covered.", "20y+"),
    _opt("Not sure", 0, None, "age?")]},
  {"id": "nbr", "q": "Did the same storm hit your neighborhood?", "opts": [
    _opt("Yes, I've seen roofers or tarps nearby", 2, None, "area hit"),
    _opt("I think so", 1, None, "maybe area"),
    _opt("No or not sure", 0, None, "area?")]},
  {"id": "ded", "q": "What kind of deductible do you have?", "help": "It's on your policy's declarations page.", "opts": [
    _opt("A flat amount, like $1,000 or $2,500", 0, None, "flat ded"),
    _opt("A percentage for wind, hail or hurricanes", 0, "A percentage deductible is figured on your home's insured value, not the claim. On a $300,000 home, a 2% deductible is $6,000, so a small repair may not be worth filing.", "% ded"),
    _opt("I don't know", 0, "Look up your deductible before you file. A roofer's free estimate tells you whether the damage is likely to be more than it.", "ded?")]},
  {"id": "prop", "q": "What kind of property is it?", "opts": [
    _opt("A home I own", 0, None, "home", prop="home"),
    _opt("A commercial building", 0, None, "commercial", prop="commercial"),
    _opt("Apartments, condos or an HOA", 0, None, "HOA", prop="multifamily")]},
 ],
 "results": [
  {"min": 8, "k": "Strong", "cls": "good", "h": "Strong signs of a claim worth checking",
   "p": "Your answers match the kind of sudden storm damage most homeowners policies cover. The next step is a free inspection, so a roofer can document the damage with photos and a written estimate before you call your insurer.",
   "need": "storm", "cta": "Get a free storm damage inspection"},
  {"min": 4, "k": "Possible", "cls": "mid", "h": "Possibly covered. Get it inspected before you file.",
   "p": "There are some signs of covered damage, but it isn't clear yet. A roofer can inspect for free and tell you whether the damage looks storm-related and is likely to be more than your deductible. That way you don't open a claim that won't pay.",
   "need": "storm", "cta": "Get a free inspection first"},
  {"min": -99, "k": "Unlikely", "cls": "low", "h": "Probably not an insurance claim",
   "p": "From your answers this sounds more like age or wear, which insurance usually doesn't pay for. You may still need a repair or a new roof, and a local roofer can give you a free written quote. If a storm did hit recently, an inspection can still find damage you can't see.",
   "need": "repair", "cta": "Get a free repair or replacement quote"}],
 "foot": "This is a rule-of-thumb check, not insurance advice. Only your insurer decides what's covered.",
}

# ------------------------------------------------------------------ repair or replace quiz
RR = {
 "id": "rr", "name": "Repair or replace quiz", "abbr": "R/R quiz",
 "start": "Start the quiz", "h": "Should you repair or replace your roof?",
 "lead": "7 questions, about a minute. Nothing is sent unless you ask for a roofer.",
 "qs": [
  {"id": "mat", "q": "What is your roof made of?", "opts": [
    _opt("Asphalt shingles", 0, None, "asphalt"),
    _opt("Metal", -2, "Metal roofs often last 40 years or more, so a repair usually goes a long way.", "metal"),
    _opt("Clay or concrete tile", -1, "Tiles can last 50 years or more, but the underlayment beneath them often wears out sooner. A tile roof can sometimes be relaid on new underlayment instead of replaced.", "tile"),
    _opt("Flat roof (TPO, EPDM, tar)", 0, "Flat roofs can sometimes be restored with a coating instead of a full replacement.", "flat"),
    _opt("Not sure", 0, None, "mat?")]},
  {"id": "age", "q": "About how old is the roof?", "opts": [
    _opt("Under 10 years", 0, None, "<10y"),
    _opt("10 to 15 years", 1, None, "10-15y"),
    _opt("15 to 20 years", 2, None, "15-20y"),
    _opt("20 to 25 years", 3, "At 20 years or more, an asphalt roof is near or past the end of its typical life.", "20-25y"),
    _opt("Over 25 years", 4, "A roof over 25 years old is past the typical lifespan of asphalt shingles.", "25y+"),
    _opt("Not sure", 1, None, "age?")]},
  {"id": "prob", "q": "What's the main problem?", "opts": [
    _opt("One leak or one damaged spot", 0, "Damage limited to one spot is usually a repair.", "1 spot", need="repair"),
    _opt("Leaks or damage in several places", 3, "Problems in several places often mean the roof is wearing out overall.", "several", need="replacement"),
    _opt("Curling, cracking or bald shingles all over", 3, "Widespread curling, cracking and granule loss are signs the shingles have reached the end of their life.", "worn", need="replacement"),
    _opt("Sagging or soft spots", 4, "Sagging or soft spots can mean water-damaged decking or framing. Have it looked at soon.", "sagging", need="replacement"),
    _opt("No problem, just planning ahead", 0, None, "planning", need="inspection")]},
  {"id": "area", "q": "How much of the roof is affected?", "opts": [
    _opt("A small area", 0, None, "small"),
    _opt("Up to about a third", 2, None, "third"),
    _opt("More than a third", 3, "When much of the roof is damaged, patching it costs more per square foot and often doesn't match.", "most"),
    _opt("Not sure", 1, None, "area?")]},
  {"id": "reps", "q": "How many repairs in the last 5 years?", "opts": [
    _opt("None", 0, None, "0 repairs"),
    _opt("One", 1, None, "1 repair"),
    _opt("Two or more", 2, "Repairs adding up year after year are one of the clearest signs it's time to replace.", "2+ repairs")]},
  {"id": "ins", "q": "Has your insurer said anything about the roof?", "opts": [
    _opt("No", 0, None, "ins ok"),
    _opt("They asked about its age or condition", 1, "Insurers often ask about roof age at renewal. A newer roof can make coverage easier to keep.", "ins asked"),
    _opt("They won't renew, or want it replaced", 3, "If your insurer won't renew because of the roof, replacement is usually the way to keep coverage. Ask how long you have.", "ins drop")]},
  {"id": "stay", "q": "How long do you plan to stay?", "opts": [
    _opt("5 years or more", 1, None, "staying"),
    _opt("Selling in the next couple of years", 0, "Buyers' home inspectors check the roof closely. An old roof can come up in price negotiations.", "selling"),
    _opt("Not sure", 0, None, "stay?")]},
 ],
 "results": [
  {"min": 9, "k": "Replace", "cls": "low", "h": "It's probably time to replace",
   "p": "Several of your answers point to a roof near the end of its life. More repairs may only buy a little time. Get a written replacement quote, and if storm damage is involved, ask the roofer whether part of it could be an insurance claim.",
   "need": "replacement", "cta": "Get a free replacement quote"},
  {"min": 5, "k": "Toss-up", "cls": "mid", "h": "It could go either way. Get both prices.",
   "p": "A repair might buy several more years, or replacement might be the better value. Ask a roofer to price both options in writing so you can compare cost per year of roof life.",
   "need": "repair", "cta": "Get repair and replacement prices"},
  {"min": -99, "k": "Repair", "cls": "good", "h": "A repair is probably enough",
   "p": "Your answers point to a roof with life left in it. Fixing the problem now, before water spreads, is usually the cheapest option. A local roofer can give you a free repair quote.",
   "need": "repair", "cta": "Get a free repair quote"}],
 "foot": "This is a rule of thumb. A roofer's inspection is the only way to know the condition of the decking and underlayment.",
}

# ------------------------------------------------------------------ roof age / remaining life estimator
Y = 2026
AGE = {
 "id": "age", "name": "Roof age and life estimator", "abbr": "Age est", "kind": "age", "year": Y,
 "start": "Estimate my roof's life", "h": "How much life is left in your roof?",
 "lead": "6 quick questions. Nothing is sent unless you ask for a roofer.",
 "qs": [
  {"id": "mat", "q": "What is your roof made of?", "opts": [
    _opt("3-tab asphalt shingles (flat, thin)", 0, None, "3-tab", life=[15, 20]),
    _opt("Architectural shingles (thick, layered look)", 0, None, "arch", life=[22, 30]),
    _opt("Asphalt shingles, not sure which", 0, None, "asphalt", life=[15, 30]),
    _opt("Metal", 0, None, "metal", life=[40, 60]),
    _opt("Wood shakes", 0, None, "wood", life=[20, 40]),
    _opt("Clay or concrete tile", 0, "Tiles themselves can last 50 years or more, but the underlayment under them often needs replacing after about 20 to 30 years.", "tile", life=[50, 80]),
    _opt("Slate", 0, None, "slate", life=[75, 100]),
    _opt("Flat roof (TPO, EPDM, modified bitumen)", 0, None, "flat", life=[15, 30])]},
  {"id": "yr", "q": "What year was the roof put on?", "help": "Check your home inspection report, permit records or closing papers. A guess is fine.", "type": "year"},
  {"id": "clim", "q": "What's the weather like where you live?", "opts": [
    _opt("Hot and sunny most of the year", 0, "Strong sun and heat dry out asphalt shingles faster.", "hot", m=0.88),
    _opt("Hail or strong spring storms", 0, "Hail can shorten a roof's life even when damage isn't visible from the ground.", "hail", m=0.88),
    _opt("Coastal, hurricanes or salt air", 0, "Wind and salt air wear on shingles, flashing and fasteners.", "coastal", m=0.9),
    _opt("Cold winters with snow and ice", 0, "Freeze-thaw cycles and ice dams wear on the roof edges.", "cold", m=0.93),
    _opt("Mild", 0, None, "mild", m=1)]},
  {"id": "vent", "q": "How is your attic?", "opts": [
    _opt("Very hot or stuffy, or we get ice dams", 0, "Poor attic ventilation traps heat and moisture, which can cut years off a shingle roof.", "hot attic", m=0.88),
    _opt("Seems fine", 0, None, "attic ok", m=1),
    _opt("Not sure", 0, None, "attic?", m=0.97)]},
  {"id": "lay", "q": "Anything else about the roof?", "opts": [
    _opt("It was put over an old layer of shingles", 0, "Shingles laid over an old layer usually run hotter and wear out sooner, and both layers must come off at replacement.", "overlay", m=0.9),
    _opt("Big trees hang over it", 0, "Overhanging branches drop debris, hold moisture and scrape shingles.", "trees", m=0.94),
    _opt("Neither", 0, None, "none", m=1)]},
  {"id": "cond", "q": "What does it look like now?", "help": "From the ground or the attic. Please don't climb on the roof.", "opts": [
    _opt("Looks good", 0, None, "looks good", c=0),
    _opt("Some granules in gutters or a few curled shingles", 0, "Granule loss and curling are early signs of aging.", "some wear", c=1),
    _opt("Missing shingles, leaks, stains or sagging", 0, "Leaks, missing shingles and sagging matter more than age. Get it inspected soon, whatever the year.", "damage", c=2)]},
 ],
 "results": [
  {"min": 6, "k": "Healthy", "cls": "good", "h": "Your roof likely has years left",
   "p": "Based on your answers, the roof should have a good amount of life left. Keep gutters clean, trim branches and have it checked after big storms. A free inspection can confirm its condition.",
   "need": "inspection", "cta": "Get a free roof inspection"},
  {"min": 1, "k": "Plan soon", "cls": "mid", "h": "Start planning for a new roof",
   "p": "Your roof is getting near the end of its typical life. Now is a good time to get a free inspection and a written replacement quote, so you can budget and choose a roofer before a leak forces a rushed decision.",
   "need": "replacement", "cta": "Get a free inspection and quote"},
  {"min": -999, "k": "Past life", "cls": "low", "h": "Your roof is at or past its typical lifespan",
   "p": "Roofs this age often still work, but leaks, insurance questions and storm damage get more likely every year. Get a free inspection and a written replacement quote so you know where you stand.",
   "need": "replacement", "cta": "Get a free replacement quote"}],
 "foot": "Lifespans are typical ranges. Installation quality, maintenance and storms can move the real number a lot.",
}

def widget(cfg):
    data = json.dumps(cfg, separators=(",", ":")).replace("</", "<\\/")
    return f"""<div class="card quiz" id="tool" data-quiz>
<link rel="stylesheet" href="/assets/tools.css?v=TOOLS_CSS_V">
<h2>{cfg['h']}</h2><p class="lead">{cfg['lead']}</p>
<div class="qz-body"><noscript><p>This tool needs JavaScript. You can still <a href="/get-quotes/">request a free quote</a>.</p></noscript></div>
<script type="application/json" class="qz-data">{data}</script>
<script src="/assets/tools.js?v=TOOLS_JS_V" defer></script></div>"""

# ------------------------------------------------------------------ pages
# (path, title, h1, desc, intro, blurb, crumb, photo, body, faq, related, cfg)
CLAIM_BODY = """<p class="note"><i>General information, not insurance or legal advice. Your policy and your insurer decide what's covered.</i></p>
<div class="callout quick"><b>Quick answer:</b> Homeowners insurance usually pays for roof damage from sudden events like hail, wind or a falling tree, minus your deductible. It usually doesn't pay for wear and tear, old age or slow leaks from lack of maintenance. Answer the questions below to see how your situation lines up, then get a free inspection before you file.</div>
WIDGET
<h2>How the checker works</h2>
<p>Each answer moves the score up or down based on how insurers usually treat roof claims:</p>
<ul><li><b>Cause.</b> Hail, wind and falling trees are sudden, covered perils on most policies. Age and wear are not.</li>
<li><b>Timing.</b> Recent damage is easier to tie to one storm, and many policies set deadlines for reporting.</li>
<li><b>Visible signs.</b> Missing shingles and dents on gutters, vents and AC units are common evidence of a damaging storm.</li>
<li><b>Roof age.</b> An older roof can still be covered, but the payout is often reduced for depreciation (actual cash value).</li>
<li><b>Your neighborhood.</b> Many claims after the same storm suggest it was strong enough to damage roofs.</li></ul>
<p>The deductible question doesn't change the score, but it matters a lot: if repairs cost less than your deductible, filing a claim won't pay anything.</p>
<h2>Before you file a claim</h2>
<ol><li><b>Get a free inspection first.</b> A roofer can tell you if the damage looks storm-related and roughly what repairs cost, so you know whether it's more than your deductible.</li>
<li><b>Document the damage</b> with dated photos from the ground and inside, and note the storm date.</li>
<li><b>Prevent more damage</b> with a tarp if water is getting in, and keep the receipts.</li>
<li><b>Read your policy</b> for your deductible, whether the roof is paid at replacement cost or actual cash value, and filing deadlines.</li></ol>
<p>Then follow our step-by-step guide to <a href="/roof-insurance-claim/">filing a roof insurance claim</a>.</p>
<h2>Watch out for</h2><ul><li>Anyone who offers to pay or waive your deductible. That is insurance fraud in many states.</li><li>Pressure to sign a contract before your claim is decided.</li><li>Damage you're told about but can't see in photos. See <a href="/roofing-scams/">roofing scams</a>.</li></ul>"""

CLAIM_FAQ = [
 ("Will my insurance cover a new roof?", "It may if a covered event like hail, wind or a falling tree damaged the roof. Insurers usually don't pay to replace a roof that is simply old or worn. Your policy and your insurer make the final decision."),
 ("Should I call my insurer or a roofer first?", "Many homeowners get a free roof inspection first. A roofer can tell you whether the damage looks storm-related and whether repairs are likely to cost more than your deductible, before you open a claim."),
 ("How long do I have to file a roof claim?", "It depends on your policy and your state. Many policies require prompt notice of damage, and some states set limits of about one to two years for wind and hail claims. Check your policy and report damage as soon as you can."),
 ("Does insurance cover an old roof?", "Storm damage to an older roof can still be covered, but many insurers pay actual cash value, which subtracts depreciation, or use a payment schedule based on roof age. Some insurers limit coverage on roofs over about 20 years old."),
 ("Will filing a roof claim raise my premium?", "It can with some insurers, which is one reason to get an inspection and estimate before filing. Ask your agent how claims affect your rates."),
]

RR_BODY = """<div class="callout quick"><b>Quick answer:</b> Repair usually makes sense when damage is limited to one area and the roof has years of life left. Replacement usually makes more sense when the roof is near the end of its expected life, damage is spread across the roof, the decking is soft or sagging, or repairs keep adding up. Take the quiz below for a quick read on your roof.</div>
WIDGET
<h2>How the quiz scores your answers</h2>
<p>Each answer adds points toward replacement:</p>
<ul><li><b>Age:</b> 0 points under 10 years, up to 4 points over 25 years. Metal and tile roofs get points back because they last much longer.</li>
<li><b>The problem:</b> one spot adds nothing. Damage in several places or worn shingles everywhere adds 3. Sagging or soft spots adds 4.</li>
<li><b>How much is affected:</b> up to 3 points when more than a third of the roof is damaged.</li>
<li><b>Repair history:</b> up to 2 points for two or more repairs in five years.</li>
<li><b>Insurance:</b> up to 3 points if your insurer won't renew because of the roof.</li></ul>
<p>Nine or more points points to replacement, five to eight is a toss-up, and under five usually means a repair.</p>
<h2>A simple way to compare prices</h2>
<p>Divide each price by the years of roof life it buys. A $1,200 repair that buys 6 more years costs $200 a year. A $14,000 roof that lasts 25 years costs $560 a year, but it also resets the clock on leaks, insurance questions and resale. When a single repair costs a big share of a new roof, or you'd need several repairs in the next few years, replacement often wins.</p>
<p>See typical prices in our <a href="/roof-repair-cost/">roof repair cost guide</a> and ballpark a new roof with the <a href="/roof-cost-calculator/">roof cost calculator</a>.</p>
<h2>Ask for both options in writing</h2>
<p>An honest roofer will show you photos of what they found and explain why they recommend a repair or a replacement. For a big decision, getting a second opinion is reasonable. See <a href="/choosing-a-roofer/">how to choose a roofer</a>.</p>"""

RR_FAQ = [
 ("When is it better to replace a roof than repair it?", "Usually when the roof is near the end of its expected life, damage is spread across the roof, the decking is soft or sagging, or repairs keep adding up year after year."),
 ("Can you replace only part of a roof?", "Sometimes, such as one slope with storm damage. New shingles may not match the old ones, and some roofers won't warranty a partial replacement, so ask about both."),
 ("How long will a roof repair last?", "A good repair on a sound roof can last for years. On a roof near the end of its life, new leaks often show up nearby because the rest of the shingles are wearing out too."),
 ("Is a roofer biased toward replacement?", "A replacement is a bigger job, so it's fair to ask. Ask for photos, ask for repair and replacement prices in writing, and get a second opinion on any big recommendation."),
]

AGE_BODY = """<div class="callout quick"><b>Quick answer:</b> Asphalt shingle roofs typically last about 15 to 30 years, metal often 40 years or more, tile 50 years or more and slate 75 years or more. Heat, hail, poor attic ventilation and overhanging trees shorten that. Enter your roof's details below to estimate how many years it has left.</div>
WIDGET
<h2>How the estimator works</h2>
<ol><li><b>Typical lifespan</b> for your material: 3-tab asphalt 15 to 20 years, architectural shingles about 22 to 30, metal 40 to 60, wood shakes 20 to 40, tile 50 to 80, slate 75 to 100, flat roofs 15 to 30.</li>
<li><b>Adjustments</b> that shorten it: hot sun or hail (about 12% less), coastal wind and salt air (10%), cold winters with ice (7%), a hot attic or ice dams (12%), shingles laid over an old layer (10%) and overhanging trees (6%).</li>
<li><b>Your roof's age</b> from the year it was installed, subtracted from the adjusted lifespan.</li>
<li><b>Condition.</b> Visible wear takes a few years off the estimate. Leaks, missing shingles or sagging mean it should be inspected soon, whatever its age.</li></ol>
<h2>How to find out when your roof was installed</h2>
<ul><li>Your home inspection report or seller's disclosure from when you bought the house.</li>
<li>Permit records from your city or county building department. Many are searchable online.</li>
<li>Receipts or warranty paperwork from the roofer.</li>
<li>A roofer can usually estimate the age from the shingle type and wear during a free inspection.</li></ul>
<h2>Why roof age matters for insurance</h2>
<p>Many insurers ask about roof age at renewal. On older roofs some pay actual cash value instead of full replacement cost, and some won't write new policies above a certain age. See <a href="/old-roof-insurance/">old roofs and insurance</a>.</p>
<p>Planning ahead? Use the <a href="/roof-cost-calculator/">roof cost calculator</a> to budget, or read about the <a href="/best-time-to-replace-roof/">best time of year to replace a roof</a>.</p>"""

AGE_FAQ = [
 ("How do I know how old my roof is?", "Check your home inspection report, seller's disclosure, permit records from your building department, or the roofer's receipts and warranty paperwork. A roofer can also estimate age from the shingle type and wear."),
 ("How long does an asphalt shingle roof last?", "Typically about 15 to 30 years. Thin 3-tab shingles are at the shorter end and architectural shingles at the longer end. Climate, ventilation and installation quality matter a lot."),
 ("Should I replace my roof just because of its age?", "Not always. A roof past its typical lifespan can still keep water out. Age is a reason to get it inspected and to start budgeting, especially before storm season or an insurance renewal."),
 ("Does a 30-year shingle last 30 years?", "Not necessarily. The number is a warranty label, not a promise of lifespan, and real life depends on climate, ventilation and installation."),
]

TOOLS = [
 ("/roof-insurance-claim-checker/", "Will Insurance Cover My Roof? Free Claim Checker | Bedrock Roof", "Will insurance cover your roof? Free claim checker",
  "Answer 7 quick questions to see whether your roof damage looks like an insurance claim, what could reduce the payout, and what to do before you file.",
  "Answer 7 quick questions to see whether your roof damage looks like something insurance usually covers, and what to do before you call your insurer.",
  "See if your roof damage looks like an insurance claim.", "Roof insurance claim checker", "roofsky", CLAIM_BODY, CLAIM_FAQ,
  ["/roof-insurance-claim/", "/insurance-roof-replacement/", "/hail-damage-roof/", "/old-roof-insurance/"], CLAIM),
 ("/repair-or-replace-roof-quiz/", "Repair or Replace My Roof? Free 1-Minute Quiz | Bedrock Roof", "Repair or replace your roof? Take the 1-minute quiz",
  "Answer 7 questions about your roof's age, damage and repair history to see whether a repair or a full replacement makes more sense.",
  "Answer 7 quick questions about your roof's age, damage and repair history to see whether a repair or a replacement makes more sense.",
  "A quick quiz to decide between a repair and a new roof.", "Repair or replace quiz", "home5", RR_BODY, RR_FAQ,
  ["/roof-repair-or-replace/", "/roof-repair-cost/", "/roof-cost-calculator/", "/signs-you-need-a-new-roof/"], RR),
 ("/roof-life-calculator/", "Roof Age & Remaining Life Calculator (Free) | Bedrock Roof", "Roof life calculator: how many years does your roof have left?",
  "Free roof age calculator: enter your roof material, install year, climate and condition to estimate how many years of life your roof has left.",
  "Enter your roof material, install year, climate and condition to estimate how much life your roof has left and when to plan a replacement.",
  "Estimate how many years your roof has left.", "Roof life calculator", "home2", AGE_BODY, AGE_FAQ,
  ["/how-long-does-a-roof-last/", "/signs-you-need-a-new-roof/", "/roof-cost-calculator/", "/old-roof-insurance/"], AGE),
]

# Short "try the tool" callouts placed near the top of related guides.
PROMOS = {
 "/roof-insurance-claim/": "/roof-insurance-claim-checker/", "/insurance-roof-replacement/": "/roof-insurance-claim-checker/",
 "/hail-damage-roof/": "/roof-insurance-claim-checker/", "/storm-damage/": "/roof-insurance-claim-checker/",
 "/old-roof-insurance/": "/roof-life-calculator/", "/roof-repair-or-replace/": "/repair-or-replace-roof-quiz/",
 "/roof-repair-cost/": "/repair-or-replace-roof-quiz/", "/roof-leak/": "/repair-or-replace-roof-quiz/",
 "/how-long-does-a-roof-last/": "/roof-life-calculator/", "/signs-you-need-a-new-roof/": "/roof-life-calculator/",
 "/roof-cost-calculator/": "/roof-life-calculator/",
}
PROMO_TEXT = {
 "/roof-insurance-claim-checker/": ("Not sure insurance will pay?", "Try our free 1-minute roof claim checker"),
 "/repair-or-replace-roof-quiz/": ("Can't decide?", "Take the 1-minute repair or replace quiz"),
 "/roof-life-calculator/": ("How much life is left in your roof?", "Try the free roof life calculator"),
}

def promo(target):
    a, b = PROMO_TEXT[target]
    return f'<p class="toolpromo"><b>{a}</b> <a href="{target}">{b} &rarr;</a></p>'
