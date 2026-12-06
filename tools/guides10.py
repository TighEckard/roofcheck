"""Home-sale roof guides (added 2026-12-06): pages that real-estate agents, home inspectors and
buyers/sellers in escrow send people to, when a roof price is needed fast. Same tuple layout as guides7.py.
Every figure is cited inline to a source checked when written."""

def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

def _src(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"

HL = _a("https://www.homelight.com/blog/roof-inspection/", "HomeLight, roof inspections and selling a house")
AMS = _a("https://www.amerisave.com/learn/fha-minimum-property-standards-complete-checklist-for-home-buyers", "AmeriSave, FHA minimum property standards")
CHASE = _a("https://www.chase.com/personal/mortgage/education/buying-a-home/home-inspection-contigency", "Chase, home inspection contingency")
RF = _a("https://www.redfin.com/blog/negotiating-after-home-inspection/", "Redfin, negotiating after a home inspection")

G10 = [
# ---------------------------------------------------------------- 1. ROOF FLAGGED ON INSPECTION
("/roof-problems-home-inspection/", "Roof Problems on a Home Inspection? What Buyers & Sellers Can Do | Bedrock Roof",
 "Roof problems on the home inspection: what to do before your deadline",
 "The inspector flagged the roof. How buyers and sellers use a roofer's written quote to negotiate a credit, a price cut or a repair before the inspection contingency runs out.",
 "The inspector flagged the roof and the clock is running. Here's how to turn a vague note into a real number you can negotiate with.",
 f"""<div class="callout quick"><b>Quick answer:</b> A home inspector's job is to flag problems, not to price them. Before your inspection contingency ends (often about two weeks, but your contract sets the date), get a <b>roofer's written quote</b> for the repair or replacement. With a real number, a buyer can ask for a <b>closing credit</b>, a <b>price reduction</b> or a <b>seller repair</b>, or walk away; a seller can decide whether to fix, credit or hold firm. {_src(CHASE, RF)}</div>
<h2>Why the inspection report isn't enough</h2>
<p>Inspection reports use phrases like "near the end of its service life", "evaluate by a licensed roofer", "active leak suspected" or "multiple layers observed". Those notes are useful, but sellers rarely agree to a credit based on a phrase. Redfin's advice to buyers is to get estimates from licensed local contractors, because the more data you bring, the more seriously the seller takes the request. {_src(RF)}</p>
<h2>What buyers can ask for</h2>
<table><thead><tr><th>Option</th><th>When it fits</th><th>Watch out for</th></tr></thead><tbody>
<tr><td><b>Closing credit</b></td><td>Roof needs replacing or a sizable repair; you want to choose the roofer</td><td>Your lender must approve the credit, so keep the written estimate. {_src(RF)}</td></tr>
<tr><td><b>Price reduction</b></td><td>The seller won't do credits, or the lender caps them</td><td>Lowers your loan but you still need cash for the roof after closing</td></tr>
<tr><td><b>Seller repairs it</b></td><td>Small, clear fixes: a pipe boot, flashing, a few missing shingles</td><td>Sellers have less reason to make sure the work is done well; ask for the invoice and any warranty. {_src(RF)}</td></tr>
<tr><td><b>Walk away</b></td><td>The roof is failing and the seller won't move</td><td>Only inside your contingency period, as your contract defines it. {_src(CHASE)}</td></tr></tbody></table>
<h2>What sellers can do</h2>
<ul><li><b>Get your own quote.</b> A buyer's estimate is sometimes padded. Your own written quote from a local roofer tells you what a fair credit is.</li>
<li><b>Fix small items before closing.</b> Flashing, pipe boots and a handful of shingles are usually cheaper to fix than to argue about.</li>
<li><b>Consider a roof certification.</b> If the roof has a few years left, a roofer's certification can reassure the buyer and their lender. See <a href="/roof-certification/">roof certification for a home sale</a>.</li>
<li><b>Know the loan type.</b> FHA and VA appraisals are known for being strict about roofs, and FHA standards call for at least two years of remaining roof life. {_src(HL, AMS)}</li></ul>
<h2>How to get a roof quote before the deadline</h2>
<ol><li>Send the roofer the inspector's roof section and photos. It saves a trip up the ladder for obvious items.</li>
<li>Tell them your contingency date so they schedule around it.</li>
<li>Ask for a written quote that separates repair from full replacement, and that lists tear-off, decking allowance and permit.</li>
<li>If it's a replacement, ask how many years the current roof realistically has. That one sentence is often what settles the negotiation.</li></ol>
<p>Bedrock Roof can connect you with an independent local roofer for a <a href="#quote">free inspection and written quote</a>. Mention the closing date in the note so the roofer knows it's time-sensitive. For typical prices in your state, see <a href="/roof-replacement-cost/">roof replacement cost</a> or try the <a href="/roof-cost-calculator/">roof cost calculator</a>.</p>""",
 "Roof problems on inspection", "home2",
 [("What can I ask for if the home inspection finds roof problems?", "Buyers usually ask for a closing credit, a price reduction or a seller repair, or walk away inside the inspection contingency. A roofer's written quote gives you a real number to negotiate with."),
  ("How long do I have to negotiate after a home inspection?", "Your purchase contract sets the inspection contingency deadline. Chase describes it as generally about two weeks, but it varies."),
  ("Is a credit or a seller repair better for a roof?", "For a replacement or a big repair, many buyers prefer a credit so they can choose the roofer. Lenders must approve credits, so keep the written estimate."),
  ("Do FHA loans have roof requirements?", "Yes. FHA minimum property standards call for at least two years of remaining roof life, and the appraiser can ask for a professional roof inspection if the roof looks worn.")],
 "Turn the inspector's roof notes into a number you can negotiate with.",
 ["/roof-certification/", "/roof-inspection-before-buying/", "/selling-house-old-roof/", "/roof-replacement-cost/"]),

# ---------------------------------------------------------------- 2. ROOF CERTIFICATION
("/roof-certification/", "Roof Certification for a Home Sale: Cost, What It Covers | Bedrock Roof",
 "Roof certification: what it is, what it costs and when you need one",
 "A roof certification is a roofer's written statement of how many years a roof has left. When buyers, sellers, lenders and insurers ask for one, what it costs and how long it's valid.",
 "Buyers, lenders and insurers sometimes want a roofer's word on how long the roof will last. Here's what a certification is and how to get one.",
 f"""<div class="callout quick"><b>Quick answer:</b> A roof certification is a document from a roofing professional that states the roof's condition and how many more years it should last. It typically costs about <b>$75 to $200</b> and is usually valid for <b>two to five years</b>. Sellers use it to reassure buyers, and buyers use it before closing, especially with FHA or VA loans. If the roof doesn't pass, the roofer tells you what repairs it needs to be certified. {_src(HL)}</div>
<h2>Who asks for a roof certification</h2>
<ul><li><b>Buyers and their agents</b>, when the inspection report says the roof is old or worn. See <a href="/roof-problems-home-inspection/">roof problems on a home inspection</a>.</li>
<li><b>Lenders and appraisers</b>. FHA standards call for at least two years of remaining roof life, and an appraiser who sees curling shingles, heavy granule loss or several layers may call for a professional roof inspection. {_src(AMS)}</li>
<li><b>Sellers</b>, who want to price the home with confidence and head off a large credit request.</li>
<li><b>Insurers</b>, especially for older roofs. In Florida, the related document is the <a href="/four-point-inspection/">4-point inspection</a>.</li></ul>
<h2>Certification vs. home inspection vs. roof inspection</h2>
<table><thead><tr><th></th><th>Who does it</th><th>What you get</th></tr></thead><tbody>
<tr><td>Home inspection</td><td>General home inspector</td><td>Notes on the whole house; usually recommends a roofer for anything serious</td></tr>
<tr><td>Roof inspection</td><td>Roofer</td><td>Condition, problems found, repair or replacement quote</td></tr>
<tr><td>Roof certification</td><td>Roofer</td><td>A signed statement of remaining life (for example, "3 to 5 years"), sometimes after required repairs</td></tr></tbody></table>
<h2>What a roofer checks</h2>
<p>Expect the roofer to look at the shingles or roof covering, flashing at chimneys, walls and skylights, pipe boots and vents, gutters and drip edge, signs of leaks in the attic, soft decking, and the number of layers. A standard roof inspection typically costs $125 to $375 on its own. {_src(HL)}</p>
<h2>What if the roof won't certify?</h2>
<p>The roofer will say what it needs. Small repairs (flashing, a pipe boot, replacing damaged shingles) often get a roof certified. If the roof is at the end of its life, you'll get a replacement quote instead, which you can use to negotiate a credit or a price change. See <a href="/selling-house-old-roof/">selling a house with an old roof</a>.</p>
<h2>Tips for a smooth certification</h2>
<ol><li>Order it early. Lenders and contingency deadlines don't wait for roofer schedules.</li>
<li>Ask what the certification states and for how long, and whether it transfers to the buyer.</li>
<li>Keep the photos and any repair invoices with the certificate.</li>
<li>Get it from a licensed, insured roofer. See <a href="/questions-to-ask-a-roofer/">questions to ask a roofer</a>.</li></ol>
<p>Need a roofer to look at a roof before a sale? Bedrock Roof can connect you with an independent local roofer for a <a href="#quote">free inspection and quote</a>; tell them in the note that you need a certification.</p>""",
 "Roof certification", "home4",
 [("What is a roof certification?", "A document from a roofing professional that states the roof's condition and how many more years it should last, sometimes after required repairs."),
  ("How much does a roof certification cost?", "HomeLight puts it at about $75 to $200, depending on the home's size, the roof pitch and the company."),
  ("How long is a roof certification valid?", "Typically two to five years after the inspection, depending on what the roofer states."),
  ("Does an FHA loan need a roof certification?", "Not automatically. FHA standards call for at least two years of remaining roof life, and the appraiser may call for a professional roof inspection if the roof looks worn.")],
 "What a roofer's certification covers, what it costs and when you need one.",
 ["/roof-problems-home-inspection/", "/roof-inspection-before-buying/", "/four-point-inspection/", "/selling-house-old-roof/"]),
]
