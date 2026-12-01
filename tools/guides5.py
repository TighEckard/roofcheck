"""Roofing glossary (added 2026-12-01).
Short, plain-English definitions of the words homeowners see in roofing quotes, insurance letters
and inspection reports. Written so search engines and AI assistants can quote a single definition.
General definitions only; no prices or statistics."""
import json, re

# (term, definition, optional link to the guide that explains it more)
TERMS = [
 ("Actual cash value (ACV)", "An insurance payout that deducts depreciation for the roof's age and wear, so an older roof gets less than the cost of a new one.", "/roof-insurance-claim/"),
 ("Architectural shingles", "Thicker asphalt shingles made of two or more bonded layers, giving a textured, dimensional look. Also called dimensional or laminated shingles.", "/architectural-vs-3-tab-shingles/"),
 ("Asphalt shingles", "The most common roof covering on U.S. homes: fiberglass mats coated with asphalt and topped with mineral granules.", "/asphalt-shingle-roofing/"),
 ("Built-up roof (BUR)", "A flat-roof system made of alternating layers of bitumen and reinforcing felts, often finished with gravel. Sometimes called tar and gravel.", "/flat-roof-types/"),
 ("Class 4 shingles", "Shingles that earned the highest impact rating under the UL 2218 test, which drops steel balls on the shingle. Some insurers discount premiums for them.", "/impact-resistant-shingles/"),
 ("Cricket", "A small peaked structure built behind a chimney or other roof obstruction to steer water around it instead of letting it pool.", "/roof-flashing/"),
 ("Decking", "The boards or sheets (usually plywood or OSB) nailed to the rafters that everything else on the roof is fastened to. Also called sheathing.", "/roof-replacement-process/"),
 ("Deductible", "The part of an insurance claim the homeowner pays. Roof claims in storm-prone states often have a separate wind or hail deductible set as a percentage of the home's insured value.", "/insurance-roof-replacement/"),
 ("Drip edge", "Bent metal strips installed along the eaves and rakes that guide water off the roof edge and into the gutter instead of behind it.", "/roofing-estimate/"),
 ("Eaves", "The lower edges of a roof that overhang the walls, where gutters are usually attached.", None),
 ("EPDM", "A synthetic rubber membrane used on flat and low-slope roofs, usually black, with seams joined by tape or adhesive.", "/tpo-vs-epdm/"),
 ("Fascia", "The board that runs along the roof edge, facing outward, which gutters are usually mounted to.", None),
 ("Flashing", "Thin metal (or sometimes rubber) pieces that seal the joints where a roof meets a wall, chimney, skylight, vent pipe or valley. A common source of leaks.", "/roof-flashing/"),
 ("Hip roof", "A roof whose sides all slope down to the walls, with no vertical gable ends.", None),
 ("Ice and water shield", "A self-adhering waterproof underlayment applied at eaves, valleys and around penetrations to stop leaks from ice dams and wind-driven rain.", "/ice-dams/"),
 ("Ice dam", "A ridge of ice at the roof edge that forms when heat from the house melts snow higher up and the water refreezes at the cold eaves, backing water under the shingles.", "/ice-dams/"),
 ("Low-slope roof", "A roof with very little pitch, common on commercial buildings, that needs a membrane or other continuous waterproof covering instead of shingles.", "/flat-roof-types/"),
 ("Manufacturer warranty", "A warranty from the shingle or membrane maker that covers defects in the materials. Extended versions can also cover some installation work when a certified contractor installs the roof.", "/roof-warranty/"),
 ("Modified bitumen", "An asphalt-based flat-roof membrane reinforced with polymers, installed in rolls by torch, hot asphalt, cold adhesive or self-adhering sheets.", "/flat-roof-types/"),
 ("No dollar limit (NDL) warranty", "A commercial roof warranty where the manufacturer covers leak repairs caused by materials or installation for a set number of years without a cap on repair cost.", "/commercial-roof-warranty/"),
 ("Overlay (re-cover)", "Installing a new layer of shingles over one existing layer instead of tearing the old roof off. Allowed only in some cases by local code.", "/roof-overlay-vs-tear-off/"),
 ("Pipe boot", "A rubber or metal collar that seals around a plumbing vent pipe where it comes through the roof. Cracked boots are a frequent leak source.", "/roof-leak/"),
 ("Pitch", "How steep a roof is, written as inches of rise per 12 inches of run (for example 6/12). Steeper roofs take more labor and safety gear.", "/roof-cost-calculator/"),
 ("Ponding water", "Water that stays on a flat or low-slope roof long after rain, often more than about two days. It speeds up wear and can signal drainage problems.", "/commercial-roof-maintenance/"),
 ("PVC roofing", "A heat-welded, single-ply thermoplastic membrane for flat roofs that resists grease and chemicals, which is why it's common on restaurants.", "/tpo-vs-epdm/"),
 ("Rake", "The sloped edge of a roof at a gable end, running from the eave up to the ridge.", None),
 ("Replacement cost value (RCV)", "An insurance payout based on what it costs to replace the roof today, often paid in two parts: actual cash value first, then the held-back depreciation once the work is done.", "/roof-insurance-claim/"),
 ("Ridge", "The highest horizontal line of a roof, where two sloping sides meet.", None),
 ("Ridge vent", "A vent that runs along the ridge and lets warm, moist attic air escape. It works with intake vents at the soffits.", "/roof-ventilation/"),
 ("Roof coating", "A liquid-applied layer (such as silicone, acrylic or polyurethane) rolled or sprayed onto a flat or metal roof to seal it and extend its life.", "/commercial-roof-coatings/"),
 ("Soffit", "The underside of the roof overhang. Soffit vents let outside air into the attic.", "/roof-ventilation/"),
 ("Square", "The unit roofers use to measure a roof: one square equals 100 square feet of roof surface.", "/roofing-estimate/"),
 ("Starter strip", "A row of shingles or a special starter product installed at the eaves and rakes so the first course of shingles seals down and resists wind.", None),
 ("Storm chaser", "A contractor who follows severe weather from town to town, knocking on doors for quick roof jobs and often leaving before warranty problems show up.", "/roofing-scams/"),
 ("Supplement", "An additional request to the insurance company, usually from the roofer, for items or damage missed in the adjuster's first estimate.", "/roof-insurance-claim/"),
 ("Tear-off", "Removing the old roof covering down to the decking before installing a new roof.", "/roof-overlay-vs-tear-off/"),
 ("3-tab shingles", "Thin, flat, single-layer asphalt shingles cut into three tabs per strip for a uniform look. Cheaper than architectural shingles.", "/architectural-vs-3-tab-shingles/"),
 ("TPO", "Thermoplastic polyolefin: a single-ply, usually white and reflective membrane with heat-welded seams, widely used on commercial flat roofs.", "/tpo-vs-epdm/"),
 ("Underlayment", "A water-resistant layer (synthetic or felt) installed over the decking before the shingles, metal or tile go on.", "/roof-underlayment/"),
 ("Valley", "The V-shaped channel where two roof slopes meet and water runs off. Valleys carry a lot of water and need careful flashing.", "/roof-flashing/"),
 ("Wind mitigation inspection", "An inspection that documents how well a home's roof and openings resist hurricane winds. In Florida, insurers must offer discounts for qualifying features.", "/wind-mitigation-inspection/"),
 ("Workmanship warranty", "The roofer's own warranty covering installation mistakes, separate from the manufacturer's material warranty. Get its length and terms in writing.", "/roof-warranty/"),
]
TERMS.sort(key=lambda t: re.sub(r"^\d+-", "", t[0]).lower())

PATH = "/roofing-glossary/"

def _id(term):
    return re.sub(r"[^a-z0-9]+", "-", term.lower()).strip("-")

def _schema():
    return {"@context": "https://schema.org", "@type": "DefinedTermSet", "@id": "https://bedrockroof.com" + PATH + "#glossary",
            "name": "Roofing glossary", "url": "https://bedrockroof.com" + PATH,
            "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": d, "url": f"https://bedrockroof.com{PATH}#{_id(t)}"} for t, d, _ in TERMS]}

_rows = "".join(f'<dt id="{_id(t)}"><b>{t}</b></dt><dd>{d}' + (f' <a href="{u}">Learn more</a>.' if u else "") + "</dd>" for t, d, u in TERMS)

BODY = f"""<div class="callout quick"><b>Quick answer:</b> Roofing quotes and insurance letters use a lot of trade words. The ones homeowners ask about most are <a href="#square">square</a> (100 square feet of roof), <a href="#decking">decking</a> (the wood the roof is nailed to), <a href="#flashing">flashing</a> (metal that seals joints and is a common leak source), <a href="#underlayment">underlayment</a>, <a href="#drip-edge">drip edge</a>, and the insurance terms <a href="#actual-cash-value-acv">ACV</a> and <a href="#replacement-cost-value-rcv">RCV</a>.</div>
<p>Plain-English definitions of {len(TERMS)} words you'll see in roofing quotes, inspection reports and insurance paperwork. Each one links to a guide with more detail.</p>
<dl class="glossary">{_rows}</dl>
<p>Not sure what something on your quote means? Send it to us with the form below and we'll explain it, free. Or see <a href="/roofing-estimate/">how to read a roofing estimate</a>.</p>
<script type="application/ld+json">{json.dumps(_schema(), separators=(",", ":"))}</script>"""

FAQ = [
 ("What does 'square' mean in roofing?", "A square is 100 square feet of roof surface. A roofer quoting 25 squares is talking about about 2,500 square feet of roof, which is larger than the home's floor area because of the pitch and overhangs."),
 ("What is the difference between flashing and drip edge?", "Flashing seals joints where the roof meets something else, like a chimney, wall, vent or valley. Drip edge is metal along the roof edges that directs water into the gutter and away from the fascia."),
 ("What is the difference between ACV and RCV insurance?", "Actual cash value (ACV) pays the roof's depreciated value, so older roofs get less. Replacement cost value (RCV) pays what a new roof costs today, often in two payments: ACV first, then the held-back depreciation after the work is done."),
]

G5 = [
(PATH, "Roofing Glossary: Plain-English Roofing Terms | Bedrock Roof", "Roofing glossary: plain-English roofing terms",
 "What do square, decking, flashing, drip edge, ACV and RCV mean? Plain-English definitions of the roofing words in quotes, inspection reports and insurance letters.",
 "The words on a roofing quote or insurance letter, explained in a sentence or two.",
 BODY, "Roofing glossary", "shingles", FAQ,
 "Square, decking, flashing, ACV vs RCV and 40+ more roofing words explained.",
 ["/roofing-estimate/", "/roof-insurance-claim/", "/roof-replacement-process/", "/roofing-materials/"]),
]
