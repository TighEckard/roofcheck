"""Insurer roof-claim guides and state roof-help pages (added 2026-12-14).

G11I: "Does <insurer> cover roof replacement?" for the biggest U.S. home insurers and the Texas/Florida
residual-market plans. G11S: "Roof replacement help and grants in <state>" for states with a verified
roof grant program. Same tuple layout as guides7.py. Every insurer- or program-specific fact is cited
inline to the page it came from (checked 2026-12-14; Farmers, Allstate, Travelers and Liberty Mutual re-checked
2026-12-29). Policy terms differ by state and by policy, so the
pages never promise coverage; they tell the reader how to check and how to report.
"""

def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

def _src(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"

UT = _a("https://insurance.utah.gov/wp-content/uploads/6ClaimAssistanceAndSupportResources.pdf", "Utah Insurance Department, insurer claim contacts (updated 07/2026)")
KY = _a("https://insurance.ky.gov/PPC/Documents/P&C%20TOLL%20FREE%20CLAIMS%20NUMBERS.pdf", "Kentucky Department of Insurance, toll-free claims numbers")
MO = lambda slug, name: _a(f"https://insurance.mo.gov/raising-roof-insurance-coverage/{slug}", f"Missouri Department of Commerce and Insurance, roof coverage summary for {name}")
FL627 = _a("https://www.flsenate.gov/Laws/Statutes/2024/627.70132", "Florida Statutes 627.70132")

_DISC = ("<p class=\"small\">Bedrock Roof is not affiliated with {n}. Phone numbers and policy details are taken from the sources cited on this page "
         "and can change; your policy documents and your insurer have the final word. Bedrock Roof is a free referral service, not a roofer or a public adjuster.</p>")

_LINKS = ('<p>More on roof claims: <a href="/roof-insurance-claim/">how a roof insurance claim works</a>, <a href="/insurance-roof-replacement/">does homeowners insurance cover roof replacement</a>, '
          '<a href="/roof-insurance-claim-letter/">free roof claim letter</a> and <a href="/roof-claim-denied/">what to do if a roof claim is denied</a>.</p>')

# Per-insurer content. Each entry: slug, name, short, phone, online, quick, sections (h2, html), faqs, related, photo.
AL_WH = _a("https://www.allstate.com/claims/catastrophe/wind-and-hail", "Allstate, wind and hail claims")
AL_FAQ = _a("https://www.allstate.com/help-support/claims/faqs", "Allstate, claims FAQ")
AL_REC = _a("https://www.allstate.com/claims/catastrophe/allstate-good-hands-recovery-guide", "Allstate, recovery guide")
AL_POL = _a("https://delivery.contenthub.allstate.com/api/public/content/29e94de4229a48dbb02cec33e45f128b?v=3222325b", "Allstate Vehicle and Property, Standard House &amp; Home Policy, form AVP128")
AL_OK = _a("https://www.oid.ok.gov/wp-content/uploads/2019/08/Allstate_AVP1HouseHome.pdf", "Oklahoma Insurance Department copy of Allstate's House &amp; Home form")
FA_HOME = _a("https://www.farmers.com/claims/home-insurance-claims/", "Farmers, home insurance claims")
FA_FAQ = _a("https://www.farmers.com/faq/claims/", "Farmers, claims FAQ")
FA_PA = _a("https://www.farmers.com/pennsylvania/home-insurance/", "Farmers, Pennsylvania home insurance")
FA_HAIL = _a("https://www.farmers.com/hail-preparation-insights/", "Farmers, hail preparation")
TR_FILE = _a("https://www.travelers.com/claims/file-claim/individual", "Travelers, file a claim")
TR_PROC = _a("https://www.travelers.com/claims/manage-claim/property-claim-process", "Travelers, property claim process")
TR_DEP = _a("https://www.travelers.com/claims/guides/understanding-depreciation", "Travelers, understanding depreciation")
TR_WIND = _a("https://www.travelers.com/resources/home/maintenance/homeowners-insurance-for-wind-damage", "Travelers, wind damage")
TR_ASK = _a("https://www.travelers.com/resources/home/insuring/should-i-file-a-property-damage-claim", "Travelers, should I file a claim")
LM_HOME = _a("https://www.libertymutual.com/claims-center/home-insurance-claims", "Liberty Mutual, home insurance claims")
LM_ROOF = _a("https://www.libertymutual.com/insurance-resources/property/roofs-and-home-insurance", "Liberty Mutual, roofs and home insurance")
LM_DISC = _a("https://www.libertymutual.com/claims-center/claims-faq/property-claims-disclosures", "Liberty Mutual, property claims disclosures")
LM_GUIDE = _a("https://www.libertymutual.com/insurance-content/documents/claims/liberty-mutual-guide-home-insurance-claims.pdf?v=2018072810093732", "Liberty Mutual, guide to home insurance claims")

INS = [
 dict(slug="state-farm", n="State Farm", photo="home1",
  quick=f"State Farm homeowners policies cover sudden roof damage from covered events like hail, wind and falling trees, not wear and age. Report it online at statefarm.com/claims, in the State Farm app, through your agent or at <b>800-732-5246</b> (800-SF-CLAIM), 24/7. You choose who repairs the roof. {_src(_a('https://www.statefarm.com/claims/home-and-property/roof-claims.html', 'State Farm, roof claims'))}",
  secs=[("How to report a roof claim to State Farm", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Online</td><td>statefarm.com/claims</td></tr><tr><td>App</td><td>The State Farm mobile app</td></tr>
<tr><td>Your agent</td><td>Your local State Farm agent can start the claim</td></tr><tr><td>Phone</td><td>800-732-5246 (800-SF-CLAIM), 24 hours a day</td></tr></tbody></table>
<p>State Farm's own roof-claim page says to report damage as soon as possible. {_src(_a('https://www.statefarm.com/claims/home-and-property/roof-claims.html', 'State Farm, roof claims'))}</p>"""),
   ("What State Farm says about hail versus wear", f"""<p>State Farm notes that a claim handler may explain the difference between normal wear and aging and damage caused by a hailstorm. The signs it lists for hail are random damage and impact marks, and on wood roofs, splits with sharp edges. Granule loss spread evenly across a roof, curling and cracking from age are the kind of things adjusters usually call wear. {_src(_a('https://www.statefarm.com/claims/home-and-property/roof-claims.html', 'State Farm, roof claims'))}</p>
<p>That's why it helps to have a roofer look first. A roofer can show you hail hits on soft metals, vents and shingles, and tell you honestly whether it looks like a claim or just an old roof. See <a href="/hail-damage-roof/">what roof hail damage looks like</a>.</p>"""),
   ("Choosing a roofer on a State Farm claim", f"""<p>"It is your choice as to who you select and hire," State Farm says. You can ask the claim handler whether your claim qualifies for its Select Service roofing program in your area, but you don't have to use it. State Farm suggests getting a detailed written estimate that covers materials (including vents and flashing), labor, start and finish dates, payment terms, permits and warranty, and checking references and insurance certificates. {_src(_a('https://www.statefarm.com/claims/home-and-property/roof-claims.html', 'State Farm, roof claims'))}</p>"""),
   ("How payment can work (Missouri example)", f"""<p>In the summary State Farm Fire and Casualty filed with Missouri regulators, the homeowners policy provides replacement cost: an initial actual cash value payment is made until repairs are complete, then the rest follows. It also lists an optional endorsement that, for a lower premium, limits wind or hail roof payments to a percentage on a fixed schedule, and notes that some roofing types may require a 2% minimum deductible. Terms vary by state, so check your declarations page. {_src(MO('state-farm-fire-and-casualty-company', 'State Farm Fire and Casualty'))}</p>""")],
  faqs=[("What is State Farm's claim number?", "800-732-5246 (800-SF-CLAIM), available 24/7. You can also file at statefarm.com/claims, in the app or through your agent."),
        ("Do I have to use State Farm's roofer?", "No. State Farm says the choice of who estimates and repairs your property is yours. It offers a Select Service roofing program in some areas as an option."),
        ("Will State Farm pay for an old roof?", "Damage from a covered event like hail or wind can be covered regardless of age, but wear and aging are not. Some policies or endorsements pay roofs on a depreciation schedule, so check your declarations page.")],
  rel=["/hail-damage-roof/", "/roof-insurance-claim/", "/insurance-roof-replacement/", "/roof-claim-denied/"]),

 dict(slug="allstate", n="Allstate", photo="home3",
  quick=f"Allstate covers roof damage from covered perils like wind, hail and fire, not wear and tear, minus your deductible. Report it in My Account at allstate.com/claims/file-track or call <b>1-800-255-7828</b>. Check one thing first: some Allstate House &amp; Home policies pay wind and hail damage to the roof surface at depreciated value only. {_src(AL_FAQ, AL_POL)}",
  secs=[("How to report a roof claim to Allstate", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Online</td><td>My Account, from allstate.com/claims/file-track</td></tr><tr><td>Claims support</td><td>1-800-255-7828 (1-800-ALLSTATE)</td></tr><tr><td>National Catastrophe Team</td><td>1-800-547-8676 (1-800-54-STORM), 24 hours a day</td></tr></tbody></table>
<p>{_src(AL_FAQ, AL_REC)}</p>"""),
   ("What happens after you file a wind or hail claim", f"""<ol><li><b>Inspection:</b> an inspection vendor contacts you within 24 to 72 hours to schedule, unless the inspection is waived. You need to be home for an interior inspection, not for an exterior one.</li>
<li><b>Review:</b> the vendor's photos go to an adjuster, who on average can evaluate the claim within 48 hours of introducing themselves. Severity, access and safety can slow that down.</li>
<li><b>Estimate and payment:</b> if the covered damage is above your deductible, the adjuster goes over payment options.</li>
<li><b>More damage found later:</b> contact the adjuster through MyClaim before the extra work is done. Your roofer sends an estimate for the new damage.</li></ol>
<p>Temporary repairs are fine right away: photograph the damage first and keep receipts. Allstate says not to make permanent repairs until the adjuster has reviewed the inspection. {_src(AL_WH)}</p>
<p>The person who photographs your roof may not be the person who decides the claim. Allstate recommends having your contractor there, which helps creased shingles and loose flashing get into the photos.</p>"""),
   ("Check whether your roof is paid at depreciated value", f"""<p>On many homeowners claims, the insurer pays actual cash value first, then the rest once the work is done. Two Allstate House &amp; Home forms we read leave the roof out of that second payment: it "will not apply to" roof surfaces "when the loss is caused by windstorm or hail." One form's text refers to the Pennsylvania governor; the other is posted by Oklahoma's insurance regulator. {_src(AL_POL, AL_OK)}</p>
<p>An example of what that means, using round numbers: a $16,000 roof that the adjuster depreciates by 50% has an actual cash value of $8,000. With a $1,000 deductible, the payment would be $7,000, with no second check for the roof surface. An endorsement on your policy can change this.</p>
<p>Other Allstate policies are better. In Missouri, Allstate Vehicle and Property tells the state that replacement cost applies to roof damage, depending on the product chosen. {_src(MO('allstate-vehicle-and-property-insurance-company', 'Allstate Vehicle and Property'))} To find out which you have, look for "roof surface" in your policy and endorsements, or ask your agent in writing: "Is wind damage to my roof paid at replacement cost or actual cash value?"</p>"""),
   ("Your deductible may be different for wind and hail", f"""<p>The same Missouri summary lists an all-peril deductible of $250 to $5,000, or 0.5% to 2%, plus an optional wind/hail deductible of $500 to $5,000, or 1% to 5%. {_src(MO('allstate-vehicle-and-property-insurance-company', 'Allstate Vehicle and Property'))}</p>
<p>A percentage deductible is normally figured on the dwelling coverage, not on the claim. On a home insured for $300,000, 2% is $6,000, which can be more than a small roof repair costs. See <a href="/roof-claim-vs-paying-out-of-pocket/">claim vs. paying out of pocket</a>.</p>"""),
   ("Mortgage company on the check, and the 180-day clock", f"""<p>Your mortgage company is usually named on payments above a set amount, so call the lender early to ask how to get its endorsement. You typically pay the deductible to the contractor once repairs are complete. If you disagree with the estimate, Allstate says to contact your claim representative. {_src(AL_FAQ)}</p>
<p>Where the second payment does apply (for example, decking or a loss caused by fire), the forms above require the repair within 180 days of the actual cash value payment. {_src(AL_POL)}</p>""")],
  faqs=[("What number do I call for an Allstate home claim?", "Allstate claims support is 1-800-255-7828. Its National Catastrophe Team line is 1-800-547-8676, 24 hours a day. You can also file in My Account."),
        ("Does Allstate pay full replacement cost for roofs?", "It depends on the policy. Some House & Home forms pay wind and hail damage to roof surfaces at actual cash value only, while Allstate's Missouri summary lists replacement cost. Look for the words roof surface in your policy."),
        ("How long does Allstate take to inspect a roof?", "Allstate says an inspection vendor contacts you within 24 to 72 hours of filing to schedule, unless the inspection is waived. Big storms can take longer."),
        ("Does Allstate have a separate wind or hail deductible?", "It can. Allstate's Missouri summary lists an optional wind/hail deductible of $500 to $5,000 or 1% to 5%. Your declarations page shows which you have.")],
  rel=["/roof-claim-vs-paying-out-of-pocket/", "/roof-insurance-claim/", "/hail-damage-roof/", "/storm-damage/"]),

 dict(slug="usaa", n="USAA", photo="home4",
  quick=f"USAA homeowners policies cover roof damage from covered events such as hail and wind. Report the claim on usaa.com or in the USAA Mobile App; for help, call <b>800-531-8722</b>. USAA pays covered damage minus your deductible, which you pay to the roofer. {_src(_a('https://www.usaa.com/support/insurance/claims/homeowners/', 'USAA, homeowners claims'))}",
  secs=[("How a USAA roof claim works", f"""<ol><li><b>Report the claim</b> on usaa.com or in the USAA Mobile App and tell them what happened.</li>
<li><b>Add details</b> in My Claims Center while USAA reviews coverage.</li>
<li><b>Evaluation:</b> USAA works out the payment based on coverage and deductible.</li>
<li><b>Settlement:</b> if covered, USAA pays you or a third party.</li></ol>
<p>USAA's example: $2,500 in damage with a $1,000 deductible means USAA pays $1,500, and you pay the deductible to the repair company. {_src(_a('https://www.usaa.com/support/insurance/claims/homeowners/', 'USAA, homeowners claims'))}</p>"""),
   ("What to gather before you file", f"""<p>USAA asks for photos of the damage, receipts for temporary repairs and a list of damaged items. For a roof, that means wide shots of each slope from the ground, close-ups of hail hits on vents, gutters and downspouts, any interior water stains, and the receipt for a tarp if you needed one. {_src(_a('https://www.usaa.com/support/insurance/claims/homeowners/', 'USAA, homeowners claims'))}</p>
<p>Many USAA members are military families who move often. If you're deployed or about to move, ask a roofer for a written inspection report and photos so the claim can move forward while you're away.</p>"""),
   ("Paying the deductible the right way", """<p>Because you pay the deductible to the roofer, watch out for any contractor who offers to "cover" or "waive" it. In many states that's illegal, and it can put your claim at risk. A fair quote shows the full price, and the deductible comes out of your pocket. See <a href="/roofing-scams/">roofing scams to avoid</a>.</p>""")],
  faqs=[("How do I file a roof claim with USAA?", "Start it on usaa.com or in the USAA Mobile App. If you need help, USAA lists 800-531-8722."),
        ("Who pays the deductible on a USAA roof claim?", "You do. USAA pays covered damage minus the deductible, and you pay the deductible directly to the repair company."),
        ("Can I pick my own roofer with USAA?", "You can hire a licensed, insured roofer of your choice. Get a written estimate so you can compare it with USAA's.")],
  rel=["/roof-insurance-claim/", "/hail-damage-roof/", "/roofing-scams/", "/insurance-roof-replacement/"]),

 dict(slug="liberty-mutual", n="Liberty Mutual", photo="home5",
  quick=f"Liberty Mutual can cover a roof damaged by wind, hail, fire or another covered event, but not one that has simply worn out. File in your online account (Liberty says it takes 5 to 10 minutes) or call <b>800-225-2467</b> (800-2CLAIMS), any time. The first payment is generally actual cash value, and in many states you have 6 months from it to claim the rest. {_src(LM_HOME, LM_ROOF, LM_DISC)}",
  secs=[("Liberty Mutual's claim steps", f"""<ol><li><b>File</b> in your online account or by phone. Have the approximate date and what happened.</li>
<li><b>Damage review.</b> In some cases only photos are needed. It may also be done by phone, by video chat or with a visit.</li>
<li><b>Estimate.</b> Liberty gives you a repair estimate and your adjuster goes over it with you.</li>
<li><b>Repairs.</b> You pay your deductible toward them, and Liberty covers the rest up to your limits. You can pick your own contractor or ask for one from its preferred network.</li>
<li><b>Track</b> the claim online.</li></ol><p>If your roofer's estimate is higher than Liberty's, its claims guide says to call them. Do that before work starts, and send the roofer's line-by-line estimate and photos. {_src(LM_HOME, LM_GUIDE)}</p>"""),
   ("How the first check is worked out", f"""<p>Liberty pays the actual cash value of the damage, meaning replacement cost minus depreciation, minus your deductible. Policies with replacement cost coverage may get more later. {_src(LM_HOME)}</p>
<p>Its own example shows how much age matters. A new roof costs $15,000, but the 20-year-old roof on the house has depreciated by 80%. On an actual cash value policy the payout is $3,000, minus the deductible. {_src(LM_ROOF)} With a $1,000 deductible, that leaves $2,000 toward a $15,000 job.</p>"""),
   ("The 6-month deadline for the second check", f"""<p>If you have replacement cost coverage, the money held back is called recoverable depreciation, and it isn't automatic. Liberty's state notices say you must claim it within 6 months of the later of:</p>
<ul><li>the last date you received an actual cash value payment, or</li><li>a final court order declaring your right to replacement cost.</li></ul>
<p>That wording appears for New Jersey, New York, Connecticut, Massachusetts, Delaware and Florida, among others. California's notice gives 12 months. Your policy and state law have the final word. {_src(LM_DISC)}</p>
<p>Roofers get backed up after a big storm, so put the date on your calendar when the first check arrives. If the work can't be finished in time, ask the adjuster in writing for an extension. Read <a href="/recoverable-depreciation/">how recoverable depreciation works</a>.</p>"""),
   ("Northeast rules in Liberty's notices", f"""<table><thead><tr><th>State</th><th>What the notice says</th></tr></thead><tbody>
<tr><td>New Jersey</td><td>You can appeal a decision to an internal committee, which finishes its review within 10 business days of receiving your letter</td></tr>
<tr><td>Pennsylvania</td><td>Liberty expects to complete its investigation within 45 days</td></tr>
<tr><td>New York</td><td>A lawsuit must start within two years after the date of loss; complaints go to the Department of Financial Services</td></tr>
<tr><td>Connecticut</td><td>A lawsuit must start within two years after the date of loss</td></tr>
<tr><td>Rhode Island</td><td>Two-year limit on property claims; denials can be reviewed by the state Insurance Division</td></tr></tbody></table><p>{_src(LM_DISC)}</p>"""),
   ("What Liberty says it won't pay for", f"""<p>Typical exclusions on its roof page are wear and tear, lack of maintenance, long-term mold or rot, bad installation, flooding and earthquakes. It also warns that some policies specifically exclude wind or hail, and that an endorsement can add it back. {_src(LM_ROOF)} If you live near the coast, check for that before the next storm.</p>
<p>If your policy says Safeco, which is part of the Liberty Mutual group, use the steps on our <a href="/safeco-roof-claim/">Safeco roof claim</a> page instead.</p>""")],
  faqs=[("What is Liberty Mutual's claim number?", "800-225-2467 (800-2CLAIMS), any time. You can also file in your online account."),
        ("Does Liberty Mutual pay the full roof cost up front?", "Usually not. Covered claims are generally paid at actual cash value first, with additional payments if you have replacement cost coverage."),
        ("How long do I have to claim recoverable depreciation from Liberty Mutual?", "Its notices for many states, including New Jersey, New York, Connecticut and Massachusetts, say 6 months from the last actual cash value payment or a final court order, whichever is later. California's says 12 months."),
        ("Is Safeco the same as Liberty Mutual?", "Safeco is part of the Liberty Mutual group, but it has its own claim line: 1-800-332-3226.")],
  rel=["/roof-insurance-claim/", "/insurance-roof-replacement/", "/old-roof-insurance/", "/roof-claim-denied/"]),

 dict(slug="farmers", n="Farmers Insurance", photo="home2",
  quick=f"Farmers home policies typically cover roof damage from events like wind, hail and fire. Report it online (Farmers says it takes under 5 minutes) or call the Farmers Claims Center at <b>1-800-435-7764</b>. Most claims are handled from photos, apps or drones, and an older or worn roof may be paid at actual cash value. {_src(FA_HOME, FA_FAQ, MO('farmers-insurance-exchange', 'Farmers Insurance Exchange'))}",
  secs=[("How a Farmers roof claim works", f"""<ol><li><b>Report it</b> online or at 1-800-435-7764. The same number arranges an on-site appointment.</li>
<li><b>Talk to the claims representative</b>, who reviews your coverage and goes over what happened.</li>
<li><b>Damage review.</b> Farmers says most claims are handled remotely with photos, mobile apps and drones, but some need an on-site inspection.</li>
<li><b>Choose how to repair.</b> Farmers can refer you to a contractor, and emergency services are available around the clock.</li>
<li><b>Payment.</b> Farmers can pay the contractor directly, reimburse you by direct deposit or debit card, or mail a check.</li></ol>
<p>In the claim portal you can upload receipts, read letters, see payments and check status. {_src(FA_HOME, FA_FAQ)}</p>"""),
   ("If your roof is reviewed from photos or a drone", """<p>Photos show missing shingles well. They are weaker on shingles that lifted, lost their seal and lay back down, because those can look normal from above. If a roofer finds creased or unsealed shingles, send Farmers close-up photos labeled by slope and ask for an on-site inspection. See <a href="/wind-damage-roof/">how to tell if wind damaged your roof</a>.</p>"""),
   ("When Farmers may pay only actual cash value", f"""<p>The clearest public description is the roof summary Farmers Insurance Exchange gave Missouri regulators:</p>
<table><thead><tr><th>Question</th><th>Farmers' Missouri answer</th></tr></thead><tbody>
<tr><td>Replacement cost or actual cash value?</td><td>Both are offered and the homeowner picks, but Farmers may require actual cash value based on the roof's condition</td></tr>
<tr><td>What condition?</td><td>The roof still protects the house but is past its expected life, or shows wear such as granule loss, minor lifting or shrinkage</td></tr>
<tr><td>Separate roof deductible?</td><td>No. The all-peril deductible applies, or a wind/hail deductible if you chose one</td></tr>
<tr><td>Labor</td><td>Depreciation of labor is listed as a limitation</td></tr>
<tr><td>Matching shingles</td><td>Limited; more matching coverage can be bought</td></tr>
<tr><td>Metal roofs</td><td>Marring is excluded unless you buy that coverage</td></tr></tbody></table>
<p>{_src(MO('farmers-insurance-exchange', 'Farmers Insurance Exchange'))} Other states can differ. On its Pennsylvania page, Farmers says some insurers may pay actual cash value on older roofs or ask for an inspection first. {_src(FA_PA)}</p>
<p>Labor is a large part of a roofing bill, so depreciating it lowers the first check. Ask the representative whether labor was depreciated and how much of the depreciation you can recover. See <a href="/recoverable-depreciation/">recoverable depreciation</a> and <a href="/shingle-matching-insurance/">shingle matching</a>.</p>"""),
   ("Before you call Farmers", f"""<ul><li>Photograph each slope, the gutters and any interior stains, with dates.</li><li>Cover any opening. Farmers gives a tarp over a hole in the roof as an example of preventing more damage, and says to keep all receipts for emergency repairs. {_src(FA_HAIL)}</li><li>Find your declarations page. Note the deductible, whether wind and hail have their own, and whether the roof is listed at actual cash value.</li><li>Get a roofer's written estimate so you know what a full repair costs.</li></ul>""")],
  faqs=[("What's the Farmers home claim phone number?", "The Farmers Claims Center is 1-800-435-7764. You can also report online."),
        ("Does Farmers pay actual cash value on roofs?", "It can. In Farmers' Missouri summary, the company may require it for roofs past their expected life or showing wear such as granule loss."),
        ("Does Farmers send someone to inspect the roof?", "Not always. Farmers says most claims are handled remotely with photos, apps and drones, and that some need an on-site inspection. You can ask for one."),
        ("Does Farmers match shingles after hail or wind?", "Its Missouri summary lists limited matching for roof materials, with more matching coverage available for extra premium. Check your policy.")],
  rel=["/shingle-matching-insurance/", "/roof-insurance-claim/", "/old-roof-insurance/", "/hail-damage-roof/"]),

 dict(slug="travelers", n="Travelers", photo="home1",
  quick=f"Travelers homeowners policies typically cover roof damage from wind and hail. File in MyTravelers, as a guest at travelers.com/claims/file-claim, or by phone at <b>1-800-252-4633</b>, 24 hours a day. The first payment is usually actual cash value minus your deductible, and Travelers asks you to tell them within 6 months or 180 days of the loss if you plan to recover the depreciation. {_src(TR_FILE, TR_DEP)}",
  secs=[("What happens after you file with Travelers", f"""<ol><li>A claim professional contacts you about the claim and may suggest registering for MyTravelers.</li>
<li>Travelers evaluates the damage and writes a repair estimate. The inspection can be virtual or on site.</li>
<li>You choose a contractor. Travelers says to use one that is licensed and bonded, and to give them a copy of its estimate. It may also offer you its repair network, with a short list of contractors, but the choice is yours.</li>
<li>If the loss is covered, payment is issued at or shortly after inspection, minus the deductible.</li></ol>
<p>If the repair may cost more than the estimate, Travelers asks you to contact the claim professional as soon as possible, so call before the roofer starts the extra work. {_src(TR_PROC)}</p>"""),
   ("How Travelers depreciates a roof", f"""<p>Travelers publishes its math. A 25-year composition shingle roof loses 4% a year under normal conditions, so a 10-year-old roof is depreciated 40%. {_src(TR_DEP)} Here is that rule applied to a $20,000 replacement with a $1,500 deductible (our numbers):</p>
<table><thead><tr><th>Roof age</th><th>Depreciation</th><th>First payment</th><th>Held back</th></tr></thead><tbody>
<tr><td>5 years</td><td>20%</td><td>$14,500</td><td>$4,000</td></tr>
<tr><td>10 years</td><td>40%</td><td>$10,500</td><td>$8,000</td></tr>
<tr><td>15 years</td><td>60%</td><td>$6,500</td><td>$12,000</td></tr></tbody></table>
<p>With replacement cost coverage you can recover the held-back part after the work is done, but only up to what you actually spend. With actual cash value coverage you don't get it. If your shingles are a longer-lived line, show the adjuster the product name, because a longer expected life means less depreciation.</p>"""),
   ("Deadline to recover the depreciation", f"""<p>In most cases, Travelers says to notify your claim professional that you intend to recover depreciation within 6 months or 180 days of the <b>date of loss</b>. That runs from the storm, not from the first check. Some states and policies give more or less time, so ask. For the December 28, 2026 storm, 180 days ends on June 26, 2027.</p>
<p>Keep the signed contract, invoice and proof of payment, and put the claim number on everything you send. {_src(TR_DEP)}</p>"""),
   ("Roof options and deductibles (Missouri example)", f"""<p>Travelers Home and Marine told Missouri regulators that its policy pays replacement cost for roof damage unless the customer chose actual cash value. It lists wind/hail deductibles of $1,500 to $5,000, or 1% to 10%. {_src(MO('travelers-home-and-marine-insurance-company', 'Travelers Home and Marine'))} A 1% deductible on a home insured for $400,000 is $4,000.</p>
<p>Travelers also says roof age and unresolved maintenance may affect how much is reimbursed, and that some states have higher deductibles for certain windstorms, such as hurricanes. {_src(TR_WIND)}</p>"""),
   ("When a claim may not be worth filing", f"""<p>Travelers' own example of a loss that may fall below the deductible is a few shingles blown off in a windstorm. {_src(TR_ASK)} Get a repair price first. But have the rest of the roof checked too, because shingles near the missing ones may be creased or unsealed. See <a href="/roof-claim-vs-paying-out-of-pocket/">claim vs. paying out of pocket</a>.</p>"""),
   ("Mortgage company on the check", f"""<p>If the payment includes your mortgage company, contact it as soon as possible about its release rules. ePay isn't available on those payments. {_src(TR_PROC)}</p>""")],
  faqs=[("What is the Travelers home claim number?", "1-800-252-4633, 24 hours a day. You can also file at travelers.com/claims/file-claim, with or without a MyTravelers login."),
        ("How does Travelers depreciate a roof?", "Its published example takes 4% a year off a 25-year shingle roof, so a 10-year-old roof is depreciated 40% for the first payment."),
        ("How long do I have to recover depreciation from Travelers?", "In most cases Travelers says to notify your claim professional within 6 months or 180 days of the date of loss. Some states and policies differ."),
        ("Does Travelers inspect roofs in person?", "Travelers says inspections can be virtual or on site, depending on the claim."),
        ("Can I get paid by direct deposit?", "Travelers offers ePay, but not when a mortgage company or lienholder has to be on the payment.")],
  rel=["/roof-insurance-claim/", "/storm-damage/", "/insurance-roof-replacement/", "/roof-claim-denied/"]),

 dict(slug="american-family", n="American Family", photo="home3",
  quick=f"American Family (AmFam) policies cover roof damage from covered perils like hail and wind. File at amfam.com/claims/file-your-claim or call <b>1-800-692-6326</b> (800-MYAMFAM). In at least some states, AmFam may settle a worn roof at actual cash value and excludes hail dents to metal trim that don't let water in. {_src(UT, MO('american-family-mutual-insurance-company-si', 'American Family Mutual'))}",
  secs=[("How to report to American Family", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Online</td><td>amfam.com/claims/file-your-claim</td></tr><tr><td>Phone</td><td>1-800-692-6326 (800-MYAMFAM)</td></tr><tr><td>Your agent</td><td>AmFam agents can help start a claim</td></tr></tbody></table><p>{_src(UT, KY)}</p>"""),
   ("Roof terms in AmFam's Missouri filing", f"""<p>American Family's Missouri roof summary says the company decides between replacement cost and actual cash value based on the roof's age, condition and construction, and lists an Actual Cash Value Roof Coverings endorsement. It excludes hail damage to metal vents, flashing, drip edge, ridges, valleys and trim unless it lets water into the structure, and lists an endorsement excluding appearance-only hail damage to metal roofs. Optional wind/hail deductibles of $500, $1,000 or $2,000 are listed. {_src(MO('american-family-mutual-insurance-company-si', 'American Family Mutual'))}</p>"""),
   ("What that means for a hail claim", """<p>If an adjuster says the shingles are fine and only the vents and gutters are dented, that may not be covered under these terms. If the shingles are bruised or cracked, ask the adjuster to mark the hits per test square. A roofer can walk the roof with the adjuster and point out damage. See <a href="/hail-damage-roof/">roof hail damage</a> and <a href="/impact-resistant-shingles/">impact-resistant shingles</a>.</p>""")],
  faqs=[("What's American Family's claim number?", "1-800-692-6326 (800-MYAMFAM), or file online at amfam.com/claims/file-your-claim."),
        ("Does American Family pay replacement cost on roofs?", "It depends. AmFam's Missouri summary says the company decides between replacement cost and actual cash value based on the roof's age, condition and construction."),
        ("Does AmFam cover hail dents on metal roofs?", "Its Missouri filing lists an endorsement that excludes appearance-only hail damage to metal roofs. Check your own policy.")],
  rel=["/hail-damage-roof/", "/impact-resistant-shingles/", "/old-roof-insurance/", "/roof-insurance-claim/"]),

 dict(slug="nationwide", n="Nationwide", photo="home4",
  quick=f"Nationwide homeowners policies cover roof damage from covered perils such as hail and wind. File online or call <b>1-800-421-3535</b>. Nationwide asks you not to start permanent, major repairs until you've spoken with your claims associate, but to protect the home with tarps right away. {_src(_a('https://www.nationwide.com/personal/insurance/claims/property-claims/pages/hail-damage', 'Nationwide, hail damage claims'))}",
  secs=[("Nationwide's hail claim steps", f"""<ol><li>File online or call 1-800-421-3535 with your policy number.</li><li>Cover broken windows, skylights or holes with tarps or plywood, and keep the receipts.</li>
<li>Hold off on permanent, major repairs until you've talked with your claims associate.</li><li>The associate reviews your policy and schedules an inspection if needed; some claims settle by phone.</li>
<li>Payment is based on coverage and damage, minus your deductible. You can use a contractor from Nationwide's repair network or your own.</li></ol>{_src(_a('https://www.nationwide.com/personal/insurance/claims/property-claims/pages/hail-damage', 'Nationwide, hail damage claims'))}"""),
   ("Nationwide's storm-chaser warnings", f"""<p>Nationwide warns homeowners about high-pressure contractors, and advises using licensed and insured contractors, never signing an incomplete contract, filing the claim yourself and paying only after the work is finished. Suspected fraud can be reported to the National Insurance Crime Bureau at 1-800-TEL-NICB. {_src(_a('https://www.nationwide.com/personal/insurance/claims/property-claims/pages/hail-damage', 'Nationwide, hail damage claims'))}</p>"""),
   ("Progressive and Nationwide", """<p>Some Progressive Home policies are written by Nationwide. If your declarations page names Nationwide as the insurer, the claim goes to Nationwide. See <a href="/progressive-roof-claim/">Progressive roof claims</a>.</p>""")],
  faqs=[("What's Nationwide's home claim number?", "1-800-421-3535. You can also file online."),
        ("Can I fix my roof before Nationwide sees it?", "Make temporary repairs like tarping and keep receipts, but Nationwide asks you not to start permanent, major repairs until you've spoken with your claims associate."),
        ("Do I have to use Nationwide's contractors?", "No. Nationwide says you can use a contractor from its repair network or your own.")],
  rel=["/roofing-scams/", "/hail-damage-roof/", "/roof-insurance-claim/", "/emergency-roof-tarp/"]),

 dict(slug="progressive", n="Progressive", photo="home5",
  quick=f"Progressive Home policies are placed with a range of insurers, and the insurer named on your policy handles the roof claim. Call Progressive at <b>1-800-776-4737</b> to be connected, or contact your insurer directly. Covered roof damage is paid by that insurer, and you can use any contractor you choose. {_src(_a('https://www.progressive.com/claims/property-process/', 'Progressive, property claim process'))}",
  secs=[("Find out who your insurer really is", f"""<p>Progressive says Progressive Home policies are placed through Progressive Advantage Agency with affiliated and unaffiliated insurers, and each insurer is solely responsible for the claims on its policies. Check your declarations page for the company name. A few of the claim lines Progressive lists:</p>
<table><thead><tr><th>Insurer on your policy</th><th>Claim phone</th></tr></thead><tbody>
<tr><td>ASI / Progressive</td><td>1-866-274-5677</td></tr><tr><td>Homesite</td><td>1-866-621-4823</td></tr><tr><td>Nationwide</td><td>1-800-421-3535</td></tr>
<tr><td>Tower Hill</td><td>1-800-342-3407</td></tr><tr><td>American Integrity</td><td>1-866-277-9871</td></tr><tr><td>SageSure</td><td>1-800-780-8423</td></tr><tr><td>Foremost</td><td>1-800-527-3907</td></tr></tbody></table>
<p>{_src(_a('https://www.progressive.com/claims/property-process/', 'Progressive, property claim process'))}</p>"""),
   ("The four steps", f"""<ol><li>Connect with your insurer (or call Progressive if you're not sure who it is).</li><li>The insurer builds an estimate, which may include photos, receipts or an adjuster visit, and reviews costs and your deductible.</li>
<li>The insurer sends payment for the estimate. You can use any repairer or contractor; uncovered damage gets a letter of explanation.</li><li>The home is repaired. If more damage turns up during the work, the insurer may send another payment.</li></ol>{_src(_a('https://www.progressive.com/claims/property-process/', 'Progressive, property claim process'))}"""),
   ("Hidden damage on a roof job", """<p>Rotten decking, a second layer of shingles or missing ice barrier often show up only after tear-off. Ask your roofer to photograph it before covering it and send the photos to the insurer as a supplement. Progressive's process allows another payment when more damage is found during repairs.</p>""")],
  faqs=[("Does Progressive handle my home claim?", "Not always. Progressive Home policies are written by different insurers, and the one on your policy handles the claim. Call 1-800-776-4737 if you're not sure."),
        ("What is ASI's claim number?", "Progressive lists 1-866-274-5677 for ASI/Progressive policies."),
        ("Can I use my own roofer on a Progressive Home claim?", "Yes. Progressive says you can use any repairer or contractor you choose.")],
  rel=["/roof-insurance-claim/", "/insurance-roof-replacement/", "/roof-decking-replacement/", "/storm-damage/"]),

 dict(slug="erie", n="Erie Insurance", photo="home2",
  quick=f"Erie Insurance sells home insurance in 12 states and Washington, D.C., and its policies cover roof damage from covered events like wind and hail. Erie's claims line on Kentucky's insurer list is <b>800-367-3743</b>; your Erie agent can also start the claim. {_src(_a('https://www.nerdwallet.com/insurance/homeowners/erie-home-insurance-review', 'NerdWallet, Erie home insurance review'), KY)}",
  secs=[("Where Erie writes home insurance", f"""<p>Erie sells home policies in Illinois, Indiana, Kentucky, Maryland, North Carolina, New York, Ohio, Pennsylvania, Tennessee, Virginia, Wisconsin, West Virginia and Washington, D.C. Erie is sold through local independent agents, so your agent is often the fastest way to start a claim. {_src(_a('https://www.nerdwallet.com/insurance/homeowners/erie-home-insurance-review', 'NerdWallet, Erie home insurance review'))}</p>"""),
   ("Guaranteed replacement cost", f"""<p>Some Erie policies include guaranteed replacement cost for the dwelling, which pays to rebuild even above the policy limit if the home is destroyed. It isn't offered in every state. Wear and tear is excluded, so an old roof that fails from age isn't covered. {_src(_a('https://www.nerdwallet.com/insurance/homeowners/erie-home-insurance-review', 'NerdWallet, Erie home insurance review'))}</p>
<p>For a roof claim, the questions that matter most are on your declarations page: the deductible, any separate wind or hail deductible, and whether the roof is covered at replacement cost.</p>"""),
   ("Storm roof claims in Erie's states", """<p>Erie's footprint runs from the Great Lakes snow belt to the Mid-Atlantic. Ice dams, wind and hail are the common roof claims. Ice dam leaks are often covered for the interior water damage while the cause (poor insulation or ventilation) is not, so ask a roofer to fix the cause before winter. See <a href="/ice-dams/">ice dams</a> and <a href="/wind-damage-roof/">wind damage</a>.</p>""")],
  faqs=[("What states does Erie sell home insurance in?", "Illinois, Indiana, Kentucky, Maryland, North Carolina, New York, Ohio, Pennsylvania, Tennessee, Virginia, Wisconsin, West Virginia and Washington, D.C."),
        ("How do I file an Erie roof claim?", "Call your Erie agent or Erie's claims line (800-367-3743 on Kentucky's insurer list)."),
        ("Does Erie cover ice dam damage?", "Interior water damage from an ice dam is often covered; the cause, such as poor attic ventilation, usually is not. Check your policy.")],
  rel=["/ice-dams/", "/wind-damage-roof/", "/roof-insurance-claim/", "/insurance-roof-replacement/"]),

 dict(slug="chubb", n="Chubb", photo="home4",
  quick=f"Chubb insures many higher-value homes and covers roof damage from storms and other covered perils. Report a claim online at chubb.com/us-en/claims or at <b>1-800-252-4670</b> (1-800-CLAIMS-0). Chubb reports that 97% of clients with a paid claim are highly satisfied. {_src(UT, _a('https://www.chubb.com/us-en/individuals-families/resources/chubb-makes-storm-recovery-a-breeze.html', 'Chubb, storm recovery'))}",
  secs=[("Reporting a storm roof claim to Chubb", f"""<p>Chubb says policyholders with wind or storm damage can file online or call 1-800-252-4670, and that it will respond quickly, arrange a place to stay if needed and repair the home back to its original condition. {_src(_a('https://www.chubb.com/us-en/individuals-families/resources/chubb-makes-storm-recovery-a-breeze.html', 'Chubb, storm recovery'))}</p>"""),
   ("Premium roofs need the right roofer", """<p>Chubb homes often have slate, clay or concrete tile, cedar shake, copper or standing-seam metal. Repairing those well takes a specialist, and matching an older slate or tile can take time to source. Ask for a roofer with experience in your material, and ask them to document the existing roof (material, profile, color, age) for the adjuster. See <a href="/slate-roof-cost/">slate roof costs</a>, <a href="/tile-roof/">tile roofs</a> and <a href="/cedar-shake-roof/">cedar shake roofs</a>.</p>"""),
   ("Before the adjuster comes", """<ul><li>Photograph the whole roof from the ground and any interior damage.</li><li>Keep pieces of broken slate or tile; they help identify the product.</li><li>Have temporary repairs done by someone who can work on that material without breaking more of it.</li></ul>""")],
  faqs=[("What is Chubb's claim number?", "1-800-252-4670 (1-800-CLAIMS-0), or file online at chubb.com/us-en/claims."),
        ("Does Chubb cover slate and tile roof repairs?", "Storm damage to a covered roof is covered like any other roof, subject to your policy. Use a roofer experienced with slate or tile."),
        ("Will Chubb help with a place to stay?", "Chubb says it will arrange a place to stay when storm damage makes the home unlivable, subject to your coverage.")],
  rel=["/roof-insurance-claim/", "/storm-damage/", "/historic-home-roofing/", "/insurance-roof-replacement/"]),

 dict(slug="auto-owners", n="Auto-Owners Insurance", photo="home1",
  quick=f"Auto-Owners covers roof damage from covered perils like wind and hail and is sold through independent agents in 25 states. Report at auto-owners.com/claims/report-aclaim, through your agent, or at <b>1-888-252-4626</b>. In at least one state, its policies switch older non-hail-resistant roofs to actual cash value for wind and hail. {_src(UT, _a('https://www.nerdwallet.com/insurance/homeowners/auto-owners-home-insurance-review', 'NerdWallet, Auto-Owners review'))}",
  secs=[("Where Auto-Owners writes home insurance", f"""<p>Alabama, Arkansas, Arizona, Colorado, Georgia, Iowa, Idaho, Illinois, Indiana, Kansas, Kentucky, Michigan, Minnesota, Missouri, North Carolina, North Dakota, Nebraska, Ohio, Pennsylvania, South Carolina, South Dakota, Tennessee, Utah, Virginia and Wisconsin. Policies are sold through independent agents. {_src(_a('https://www.nerdwallet.com/insurance/homeowners/auto-owners-home-insurance-review', 'NerdWallet, Auto-Owners review'))}</p>"""),
   ("Roof age rules in Auto-Owners' Missouri filing", f"""<table><thead><tr><th>Roof</th><th>Wind or hail settlement</th></tr></thead><tbody>
<tr><td>15 years old or newer, any surfacing</td><td>Replacement cost</td></tr>
<tr><td>Tile, concrete, synthetic polymer or hail-resistive metal, any age</td><td>Replacement cost</td></tr>
<tr><td>16 years or older with standard, hail-resistive or extended-life asphalt</td><td>Actual cash value, applied at new business or renewal</td></tr>
<tr><td>Homes built before 1940</td><td>Functional replacement cost may be chosen</td></tr></tbody></table>
<p>The homeowner can also choose ACV for wind and hail on any roof. Separate wind or hail deductibles are available. {_src(MO('auto-owners-insurance-company', 'Auto-Owners'))}</p>"""),
   ("Why roof age matters at renewal", """<p>Under terms like these, a 15-year-old asphalt roof and a 16-year-old one can be paid very differently after the same hailstorm. If your roof is near that line, it can be worth a roofer's inspection and quote before renewal, and asking your agent what replacing it would do to your coverage and premium. See <a href="/old-roof-insurance/">old roofs and insurance</a>.</p>""")],
  faqs=[("What is Auto-Owners' claim number?", "The Utah Insurance Department lists 1-888-252-4626 and auto-owners.com/claims/report-aclaim. Your independent agent can also start the claim."),
        ("Does Auto-Owners pay replacement cost on an old roof?", "In its Missouri filing, roofs 16+ years old with asphalt surfacing are paid at actual cash value for wind and hail, while tile, concrete and hail-resistive metal get replacement cost at any age."),
        ("Which states does Auto-Owners sell home insurance in?", "25 states, from Alabama to Wisconsin; see the list on this page.")],
  rel=["/old-roof-insurance/", "/impact-resistant-shingles/", "/roof-insurance-claim/", "/hail-damage-roof/"]),

 dict(slug="citizens-florida", n="Citizens Property Insurance", photo="home5",
  quick=f"Citizens Property Insurance Corporation is Florida's state-created insurer. Report a roof claim 24/7 at <b>866-411-2742</b> or online in myPolicy. Florida law gives you 1 year from the date of loss to report a new or reopened claim and 18 months for a supplemental claim. {_src(_a('https://citizensfla.com/report-a-claim', 'Citizens, report a claim'), FL627)}",
  secs=[("How to report to Citizens", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Phone</td><td>866-411-2742, 24 hours a day, 7 days a week. Citizens says to call even if you're missing some information.</td></tr>
<tr><td>Online</td><td>Log in to myPolicy, open the Claims tab and choose Report a Claim</td></tr></tbody></table>
<p>{_src(_a('https://citizensfla.com/report-a-claim', 'Citizens, report a claim'))}</p>"""),
   ("Florida's claim deadlines", f"""<p>Under Florida law, notice of an initial or reopened property claim must be given within 1 year after the date of loss, and a supplemental claim within 18 months. For hurricanes and other weather events, the date of loss is the landfall date or the date NOAA verifies the event. {_src(FL627)}</p>
<p>Don't wait until month eleven. Roof leaks after a storm get worse, and Citizens can ask whether you protected the home from further damage.</p>"""),
   ("Roof age and Florida coverage", """<p>Florida limits when insurers can refuse or non-renew a home just because of roof age, and a <a href="/four-point-inspection/">4-point inspection</a> or <a href="/wind-mitigation-inspection/">wind mitigation inspection</a> often decides coverage and price. See <a href="/florida-roof-age-insurance-law/">Florida's roof age insurance law</a>.</p>""")],
  faqs=[("What is the Citizens claim phone number?", "866-411-2742, available 24/7. You can also report in myPolicy."),
        ("How long do I have to file a roof claim in Florida?", "1 year from the date of loss for a new or reopened claim and 18 months for a supplemental claim, under Florida Statutes 627.70132."),
        ("Can I report a Citizens claim without all my information?", "Yes. Citizens says to call even if you're missing some of it.")],
  rel=["/florida-roof-age-insurance-law/", "/four-point-inspection/", "/wind-mitigation-inspection/", "/hurricane-roof-preparation/"]),

 dict(slug="twia", n="TWIA (Texas Windstorm Insurance Association)", photo="home3",
  quick=f"TWIA covers wind and hail damage for Texas coast properties that can't get it from a private insurer, and it excludes flood. You must report a TWIA claim within 1 year of the storm. Existing claims: <b>(800) 788-8247</b>; documents go through the Policyholder Portal. TWIA has 60 days to assess a claim once it has everything it asked for. {_src(_a('https://www.twia.org/claims/rights-and-responsibilities/', 'TWIA, claim rights and responsibilities'), _a('https://tdi.texas.gov/tips/what-is-windstorm-insurance.html', 'Texas Department of Insurance, windstorm insurance'))}",
  secs=[("TWIA's claim deadlines", f"""<table><thead><tr><th>Step</th><th>Deadline</th></tr></thead><tbody>
<tr><td>You report the claim</td><td>No later than 1 year after the event that caused the damage</td></tr>
<tr><td>TWIA asks for more information</td><td>Within 30 days of receiving the claim</td></tr>
<tr><td>TWIA assesses the claim</td><td>Within 60 days of receiving the claim and all requested information (TWIA says it usually takes 30)</td></tr>
<tr><td>TWIA pays what's owed</td><td>Within 10 days of sending the assessment letter</td></tr>
<tr><td>You ask for appraisal (actual cash value)</td><td>60 days from receiving the assessment letter</td></tr></tbody></table>
<p>{_src(_a('https://www.twia.org/claims/rights-and-responsibilities/', 'TWIA, claim rights and responsibilities'))}</p>"""),
   ("Who TWIA is for", f"""<p>On the Texas coast, a homeowners policy may not cover wind and hail, so many owners carry a separate windstorm policy, often from TWIA. To qualify you must be in TWIA's service area, have been turned down for wind and hail coverage by an insurer, and have an inspection and certificate showing the home was built or renovated to the required construction codes. You can't buy a TWIA policy while a hurricane is in the Gulf. {_src(_a('https://tdi.texas.gov/tips/what-is-windstorm-insurance.html', 'Texas Department of Insurance, windstorm insurance'))}</p>
<p>That certificate matters for reroofs too: a new roof on a TWIA-insured home should be installed and inspected to the windstorm code so the home stays eligible. Ask your roofer about the windstorm inspection before work starts.</p>"""),
   ("Two policies, two claims", """<p>After a hurricane, wind damage to the roof goes to TWIA, while other covered damage goes to your homeowners insurer and flood damage to your flood policy. Report to each one. See <a href="/texas-fair-plan-roof-claim/">Texas FAIR Plan roof claims</a> and <a href="/hurricane-roof-preparation/">hurricane roof preparation</a>.</p>""")],
  faqs=[("How long do I have to file a TWIA claim?", "No later than one year after the date of the event that caused the damage."),
        ("What is TWIA's claim phone number?", "(800) 788-8247 for existing claims. TWIA's Policyholder Portal is the main way to send documents."),
        ("Does TWIA cover flood damage?", "No. TWIA covers wind and hail; flood is excluded and needs a separate flood policy.")],
  rel=["/hurricane-roof-preparation/", "/wind-damage-roof/", "/roof-insurance-claim/", "/storm-damage/"]),

 dict(slug="texas-fair-plan", n="Texas FAIR Plan", photo="home2",
  quick=f"The Texas FAIR Plan Association insures Texas homes that have been turned down by at least two licensed insurers. Report a claim 24/7 at <b>800-979-6440, option 1</b>, or in the FAIR Plan's online Claims Center. In the 14 coastal counties, FAIR Plan policies may exclude wind and hail, which then goes through TWIA. {_src(_a('https://www.texasfairplan.org/contacts', 'Texas FAIR Plan, contacts'), _a('https://www.tdi.texas.gov/pubs/pc/fair-overview.pdf', 'Texas Department of Insurance, FAIR Plan overview'))}",
  secs=[("What the Texas FAIR Plan is", f"""<p>The FAIR Plan issues policies like an insurance company, through licensed Texas agents. To qualify, you must have been declined by at least two Texas-licensed residential insurers and not received a valid offer of comparable coverage. It writes homeowner, dwelling, condo and tenant policies on one-year terms, and policyholders must reapply in the regular market every two years. As of June 30, 2026, it had 118,486 policies in force, the most in Harris County. {_src(_a('https://www.tdi.texas.gov/pubs/pc/fair-overview.pdf', 'Texas Department of Insurance, FAIR Plan overview'))}</p>"""),
   ("Reporting a roof claim", f"""<ul><li>Phone: 800-979-6440, option 1</li><li>Online: the FAIR Plan Claims Center, open 24 hours a day</li><li>Fax: 800-979-6442</li></ul><p>{_src(_a('https://www.texasfairplan.org/contacts', 'Texas FAIR Plan, contacts'))}</p>"""),
   ("Wind and hail on the coast", f"""<p>In the designated catastrophe area (14 coastal counties, parts of Harris County east of State Highway 146 and certain listed cities), FAIR Plan policies may not include wind and hail, and owners sign a Windstorm and Hail Exclusion Agreement and buy that coverage from TWIA. {_src(_a('https://www.tdi.texas.gov/pubs/pc/fair-overview.pdf', 'Texas Department of Insurance, FAIR Plan overview'))} See <a href="/twia-roof-claim/">TWIA roof claims</a>.</p>
<p>Inland, hail is the most common Texas roof claim. A new roof with Class 4 impact-resistant shingles can help a home get back into the regular market. See <a href="/impact-resistant-shingles/">impact-resistant shingles</a>.</p>""")],
  faqs=[("What is the Texas FAIR Plan claim number?", "800-979-6440, option 1. You can also report online in the Claims Center, 24/7."),
        ("Who qualifies for the Texas FAIR Plan?", "Texas homeowners declined by at least two licensed insurers who haven't received a valid offer of comparable coverage."),
        ("Does the Texas FAIR Plan cover hail?", "Outside the coastal catastrophe area, generally yes, per your policy. In the 14 coastal counties and nearby areas, wind and hail may be excluded and covered by TWIA instead.")],
  rel=["/impact-resistant-shingles/", "/hail-damage-roof/", "/roof-insurance-claim/", "/old-roof-insurance/"]),
]

_PATH = {"citizens-florida": "/citizens-roof-claim/", "twia": "/twia-roof-claim/", "texas-fair-plan": "/texas-fair-plan-roof-claim/"}

def ins_path(d):
    return _PATH.get(d["slug"], f"/{d['slug']}-roof-claim/")

def _ins_tuple(d):
    n = d["n"]; short = n.split(" (")[0]
    path = ins_path(d)
    if d["slug"] in ("twia", "texas-fair-plan", "citizens-florida"):
        title = f"{short} Roof Claim: How to File, Deadlines & Phone | Bedrock Roof"
        h1 = f"{short} roof claims: how to file, deadlines and what's covered"
    else:
        title = f"Does {short} Cover Roof Replacement? Roof Claim Guide | Bedrock Roof"
        h1 = f"Does {short} cover roof replacement? How {short} roof claims work"
    desc = f"How to file a roof claim with {short}: the claim phone number, online and app options, how roof damage is paid and what to do before the adjuster comes. Sourced and updated for 2026."
    intro = f"Roof damaged by a storm and insured with {short}? Here's how to report it, what {short} has published about roof claims, and how to get a roofer's estimate to compare."
    body = f'<div class="callout quick"><b>Quick answer:</b> {d["quick"]}</div>\n'
    body += "".join(f"<h2>{h}</h2>\n{x}\n" for h, x in d["secs"])
    body += (f"<h2>Get a roofer's estimate to compare</h2><p>An adjuster works for {short}. A free inspection and written estimate from an independent local roofer tells you what the repair really costs, "
             f"so you can check the insurer's number line by line. Bedrock Roof can connect you with one: <a href=\"#quote\">request a free roof inspection</a> and mention that the claim is with {short}.</p>\n")
    body += _LINKS + _DISC.format(n=short)
    blurb = f"Claim phone, filing steps and roof payout rules for {short}."
    return (path, title, h1, desc, intro, body, f"{short} roof claim", d["photo"], d["faqs"], blurb, d["rel"])

G11I = [_ins_tuple(d) for d in INS]

# ------------------------------------------------------------------ state roof-help pages
USDA = _a("https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-repair-loans-grants", "USDA Rural Development, Section 504 home repair loans and grants")
WAP = _a("https://www.energy.gov/scep/wap/how-apply-weatherization-assistance", "U.S. Department of Energy, how to apply for weatherization assistance")

def _usda(sname, extra=""):
    return (f"<h2>USDA Section 504 repair loans and grants in {sname}</h2>"
            f"<p>In rural parts of {sname}, very-low-income homeowners who live in the home can borrow up to $40,000 at a fixed 1% for 20 years to repair it. Owners 62 or older can get grants of up to $10,000 to remove health and safety hazards, and loans and grants can be combined up to $50,000. A leaking, failing roof is a common reason to apply. Grants must be repaid if the home is sold within three years. Apply year-round at your local Rural Development office. {_src(USDA)}</p>{extra}")

STATE_HELP = [
 dict(st="AL", n="Alabama", photo="home1",
  quick=f"Alabama's <b>Strengthen Alabama Homes</b> program pays up to <b>$10,000</b> toward a roof built to the IBHS FORTIFIED Roof standard, for owner-occupied single-family homes in eligible counties. Once your roof is FORTIFIED, admitted insurers must give a discount on the wind portion of your premium. Low-income homeowners in rural areas can also look at USDA Section 504 repair loans and grants. {_src(_a('https://www.strengthenalabamahomes.com/', 'Strengthen Alabama Homes'))}",
  prog=f"""<h2>Strengthen Alabama Homes: how it works</h2>
<ul><li><b>Grant:</b> 100% of the mitigation cost up to $10,000. The grant may not cover the whole job; the homeowner pays anything over it.</li>
<li><b>Who qualifies:</b> owner-occupied, single-family primary residences in eligible counties, in good repair, insured (plus flood insurance in a special flood hazard area) and not listed for sale. Rentals, townhomes, condos and mobile homes don't qualify.</li>
<li><b>Where:</b> the program began in Mobile and Baldwin counties and opened to Jefferson, Tuscaloosa and Escambia counties on November 4, 2025. The program's grant schedule lists current counties.</li>
<li><b>Steps:</b> apply, upload documents within 7 days, pass a FORTIFIED evaluation, then get three bids from approved contractors.</li></ul>
<p>{_src(_a('https://www.strengthenalabamahomes.com/', 'Strengthen Alabama Homes'))}</p>
<h2>The insurance discount</h2><p>A FORTIFIED designation earns discounts on the wind portion of your homeowners premium. Admitted insurers must honor the certificate; surplus lines carriers are not obligated to. {_src(_a('https://www.strengthenalabamahomes.com/', 'Strengthen Alabama Homes'))}</p>""",
  rel=["/fortified-roof/", "/hurricane-roof-preparation/", "/roof-repair-assistance/", "/roof-financing/"]),
 dict(st="LA", n="Louisiana", photo="home3",
  quick=f"The <b>Louisiana Fortify Homes Program</b> pays up to <b>$10,000</b> toward a roof built to the IBHS FORTIFIED Roof standard, through periodic grant lotteries. You need a homestead exemption, an active policy with wind coverage, and flood insurance if you're in a FEMA flood zone. The FORTIFIED certificate earns an insurance discount. {_src(_a('https://ldi.la.gov/fortifyhomesfaq', 'Louisiana Department of Insurance, Fortify Homes FAQ'))}",
  prog=f"""<h2>Louisiana Fortify Homes: how it works</h2>
<ul><li><b>Grant:</b> up to $10,000 of roof construction cost, paid to the contractor once the job and the IBHS certificate are done. You pay permits, inspections and anything over $10,000.</li>
<li><b>Who qualifies:</b> primary residences (including duplexes), with a homestead exemption if selected, an active residential policy with wind coverage, and flood coverage in a Special Flood Hazard Area. New construction, condos and mobile homes don't qualify. The home must be in good repair.</li>
<li><b>How to get in:</b> create a profile at ldi.la.gov/fortifyhomes any time, then sign up for alerts. Grant lottery registration opens periodically.</li>
<li><b>Certificate:</b> lasts five years, transfers to a buyer, and is renewed by reinspection.</li></ul>
<p>{_src(_a('https://ldi.la.gov/fortifyhomesfaq', 'Louisiana Department of Insurance, Fortify Homes FAQ'))}</p>""",
  rel=["/fortified-roof/", "/hurricane-roof-preparation/", "/roof-repair-assistance/", "/wind-damage-roof/"]),
 dict(st="OK", n="Oklahoma", photo="home4",
  quick=f"<b>Strengthen Oklahoma Homes</b> pays up to <b>$10,000</b> toward a roof upgraded to IBHS FORTIFIED Roof, High Wind with the Hail Supplement. Applications are open to all Oklahoma ZIP codes in rounds through the year, for homeowners' primary residences. The evaluator fee is yours. {_src(_a('https://www.oid.ok.gov/okready', 'Oklahoma Insurance Department, OKReady'))}",
  prog=f"""<h2>Strengthen Oklahoma Homes: how it works</h2>
<ul><li><b>Grant:</b> up to $10,000 for the roof upgrade, paid to the contractor. You pay costs above that and the FORTIFIED evaluator's fee.</li>
<li><b>Standard:</b> FORTIFIED Home Roof, High Wind, with the Hail Supplement, which adds impact-resistant roof covering. That matters in a state where hail drives so many roof claims.</li>
<li><b>Who qualifies:</b> your primary residence, with wind coverage (and flood insurance in a special flood hazard area). Condos, duplexes, mobile and manufactured homes aren't eligible.</li>
<li><b>Where:</b> the fourth launch opened applications to all Oklahoma ZIP codes. Rounds open periodically while funds last.</li>
<li><b>Questions:</b> OKready@oid.ok.gov or 844-323-9657.</li></ul>
<p>{_src(_a('https://www.oid.ok.gov/okready', 'Oklahoma Insurance Department, OKReady'))}</p>""",
  rel=["/fortified-roof/", "/impact-resistant-shingles/", "/hail-damage-roof/", "/roof-repair-assistance/"]),
 dict(st="MS", n="Mississippi", photo="home5",
  quick=f"<b>Strengthen Mississippi Homes</b> pays up to <b>$10,000</b> toward a roof built to the FORTIFIED Home Roof standard for owner-occupied, single-family primary residences. <b>For 2026, only homes insured by the Mississippi Windstorm Underwriting Association for three straight policy years qualify</b>, chosen from interest forms already on file. The state expects to open it statewide in early 2027. {_src(_a('https://www.mid.ms.gov/wp-content/uploads/2026/06/Presrel060526.pdf', 'Mississippi Insurance Department, June 2026'), _a('https://www.mid.ms.gov/mississippi-insurance-department/preparedness/mitigation/smh/', 'Mississippi Insurance Department, Strengthen Mississippi Homes'))}",
  prog=f"""<h2>Strengthen Mississippi Homes: how it works</h2>
<ul><li><b>Grant:</b> up to $10,000 for the roof upgrade, paid to the contractor after the work and FORTIFIED certificate are submitted. The evaluator's fee isn't covered.</li>
<li><b>Who qualifies:</b> owner-occupied, single-family primary residences in good repair, with homeowners insurance (and flood insurance in a special flood hazard area). Townhomes, rentals, condos and mobile homes don't qualify. One grant per household.</li>
<li><b>Coastal counties:</b> in Hancock, Harrison, Jackson, Pearl River, Stone and George counties, the home must be in a jurisdiction that enforces a qualifying building code.</li>
<li><b>Certificate:</b> lasts five years and can be renewed with a re-designation inspection.</li>
<li><b>Questions:</b> SMH@mid.ms.gov.</li></ul>
<p>{_src(_a('https://www.mid.ms.gov/mississippi-insurance-department/preparedness/mitigation/smh/', 'Mississippi Insurance Department, Strengthen Mississippi Homes'))}</p>""",
  rel=["/fortified-roof/", "/hurricane-roof-preparation/", "/roof-repair-assistance/", "/storm-damage/"]),
 dict(st="SC", n="South Carolina", photo="home2",
  quick=f"<b>SC Safe Home</b> gives grants of up to <b>$7,500</b> for roof retrofits that meet IBHS FORTIFIED Roof, or up to $5,000 for roofs to SC Safe Home standards, for owner-occupied homes in designated coastal counties. Applications open twice a year through the online portal. {_src(_a('https://doi.sc.gov/605/SC-Safe-Home/Grant', 'South Carolina Department of Insurance, SC Safe Home grants'))}",
  prog=f"""<h2>SC Safe Home grant amounts</h2>
<table><thead><tr><th>Project</th><th>Non-matching grant</th><th>Matching grant</th></tr></thead><tbody>
<tr><td>Resilient: roof retrofit to SC Safe Home and IBHS FORTIFIED Roof</td><td>Up to $7,500</td><td>Up to $6,000</td></tr>
<tr><td>Sustainable: roof retrofit to SC Safe Home standards, or opening protection</td><td>Up to $5,000</td><td>Up to $4,000</td></tr>
<tr><td>Hurricane shutters and protective barriers</td><td>Up to $3,000</td><td>Up to $3,000</td></tr></tbody></table>
<p>Income doesn't cap eligibility; it sets the award level relative to area median income. You must live in a designated coastal county, own and occupy a single-family, freestanding home, carry homeowners insurance, not have had a Safe Home grant before, and have no prior storm damage or storm claim payouts on the home. Grant money can pay for roof deck attachment, a secondary water barrier, high wind-rated roof covering, gable bracing and roof-to-wall connections, but not general repairs. Apply at online.scsafehome.sc.gov; questions to scsafehome@doi.sc.gov or 803-737-6087. {_src(_a('https://doi.sc.gov/605/SC-Safe-Home/Grant', 'South Carolina Department of Insurance, SC Safe Home grants'))}</p>""",
  rel=["/fortified-roof/", "/hurricane-roof-preparation/", "/roof-underlayment/", "/roof-repair-assistance/"]),
 dict(st="NC", n="North Carolina", photo="home3",
  quick=f"North Carolina's <b>Strengthen Your Coastal Roof</b> program, run by the N.C. Insurance Underwriting Association (the Beach Plan), offers eligible NCIUA policyholders up to <b>$6,000</b> toward a FORTIFIED roof in coastal counties, and up to $10,000 on the Outer Banks and barrier islands. Funding is first-come, first-served. {_src(_a('https://www.ncdoi.gov/blog/2025/07/30/heres-opportunity-get-grant-new-stronger-roof', 'N.C. Department of Insurance'))}",
  prog=f"""<h2>Strengthen Your Coastal Roof: how it works</h2>
<ul><li><b>Who:</b> eligible NCIUA (Beach Plan) policyholders who install a roof meeting IBHS FORTIFIED standards, verified by a third party.</li>
<li><b>Grant:</b> up to $6,000 in coastal areas; up to $10,000 along the Outer Banks and barrier islands through a companion program.</li>
<li><b>Counties:</b> Brunswick, Carteret, New Hanover, Onslow, Beaufort, Camden, Chowan, Craven, Jones, Pender, Pasquotank, Perquimans, Tyrrell, Washington, Currituck, Dare, Hyde and Pamlico.</li>
<li><b>Apply:</b> StrengthenYourCoastalRoof.com, 877-472-6862 or NCRoofs@nciua.com.</li></ul>
<p>Other coastal policyholders may qualify for wind mitigation credits on their premium by installing a FORTIFIED roof. {_src(_a('https://www.ncdoi.gov/blog/2025/07/30/heres-opportunity-get-grant-new-stronger-roof', 'N.C. Department of Insurance'))}</p>""",
  rel=["/fortified-roof/", "/hurricane-roof-preparation/", "/wind-damage-roof/", "/roof-repair-assistance/"]),
 dict(st="FL", n="Florida", photo="home5",
  quick=f"<b>My Safe Florida Home</b> offers a free wind mitigation inspection and grants of up to <b>$10,000</b> per household for hurricane upgrades including roof replacement and roof-to-wall connections. The state generally pays $2 for every $1 you put in, and lower-income households may qualify with no match. Funding comes in windows and runs out, so check before you count on it. {_src(_a('https://www.kiplinger.com/real-estate/home-improvement/florida-home-hardening-grant-program', 'Kiplinger, My Safe Florida Home'), _a('https://www.flsenate.gov/Laws/Statutes/2025/215.5586', 'Florida Statutes 215.5586'))}",
  prog=f"""<h2>My Safe Florida Home: how it works</h2>
<ul><li><b>Step 1:</b> a free wind mitigation inspection, which is required.</li>
<li><b>Grant:</b> up to $10,000 per household, generally matched $2 from the state for every $1 from you. Lower-income households may qualify for a full grant.</li>
<li><b>Who qualifies:</b> full-time Florida homeowners with a site-built, single-family primary residence and an insured value under the program cap ($700,000 when Kiplinger reported in July 2025). Priority has gone to homeowners 60 and older.</li>
<li><b>Roof items:</b> roof reinforcement or replacement and improved roof-to-wall connections.</li></ul>
<p>{_src(_a('https://www.kiplinger.com/real-estate/home-improvement/florida-home-hardening-grant-program', 'Kiplinger, My Safe Florida Home'), _a('https://www.flsenate.gov/Laws/Statutes/2025/215.5586', 'Florida Statutes 215.5586'))}</p>
<h2>Even without a grant</h2><p>A new roof and a fresh <a href="/wind-mitigation-inspection/">wind mitigation inspection</a> can lower a Florida premium, and Florida law limits when insurers can drop a home for roof age alone. See <a href="/florida-roof-age-insurance-law/">Florida's roof age insurance law</a> and <a href="/citizens-roof-claim/">Citizens roof claims</a>.</p>""",
  rel=["/wind-mitigation-inspection/", "/florida-roof-age-insurance-law/", "/four-point-inspection/", "/roof-repair-assistance/"]),
 dict(st="CA", n="California", photo="home4",
  quick=f"California created the <b>Strengthen California Homes</b> grant program in 2025 (AB 888), with grants of up to <b>$12,000</b> for wildfire safety upgrades such as replacing an older or fire-prone roof with Class A fire-rated material. Grants go through local governments to insured homeowners in high or very high fire hazard ZIP codes who meet income limits; application dates had not been posted when we checked. {_src(_a('https://www.insurance.ca.gov/01-consumers/180-climate-change/Strengthen-California-Homes.cfm', 'California Department of Insurance, Strengthen California Homes'))}",
  prog=f"""<h2>Strengthen California Homes: what's known</h2>
<ul><li><b>Grant:</b> up to $12,000, paid through cities, counties, fire departments or special districts that receive the funds. A second track for homeowners applying directly is still being set up.</li>
<li><b>Who:</b> homeowners insured by an admitted insurer or the California FAIR Plan, in ZIP codes overlapping high or very high fire hazard severity zones, who meet county income limits.</li>
<li><b>Roofs:</b> most Class A roofs qualify, including asphalt shingles, concrete, clay and masonry tile and metal. Wood shake does not.</li>
<li><b>Insurance:</b> the work also helps homes qualify for discounts under California's Safer from Wildfires regulation.</li></ul>
<p>The state says guidelines and deadlines will be posted later, and homeowners should ask local leaders to apply when funds open. {_src(_a('https://www.insurance.ca.gov/01-consumers/180-climate-change/Strengthen-California-Homes.cfm', 'California Department of Insurance, Strengthen California Homes'))} Some counties also run home-hardening programs through the California Wildfire Mitigation Program; check with your county.</p>""",
  rel=["/best-roof-for-wildfire-areas/", "/metal-roof-vs-shingles/", "/roof-repair-assistance/", "/roof-financing/"]),
]

FORT = ('<h2>Why a FORTIFIED roof</h2><p>FORTIFIED is a voluntary roofing standard from the Insurance Institute for Business & Home Safety (IBHS): a sealed roof deck, ring-shank nails, stronger edges and a wind-rated covering. '
        'A certified evaluator inspects during the job, and the certificate is what unlocks grants and insurance discounts. Not every roofer is certified to install it, so ask before you get a bid. See <a href="/fortified-roof/">FORTIFIED roofs</a>.</p>')

def help_path(st):
    return "/roof-replacement-help-" + {d["st"]: d["n"] for d in STATE_HELP}[st].lower().replace(" ", "-") + "/"

def _help_tuple(d):
    sname = d["n"]; path = help_path(d["st"])
    title = f"{sname} Roof Replacement Grants & Help (2026) | Bedrock Roof"
    h1 = f"Roof replacement help and grants in {sname}"
    desc = f"Real programs that help pay for a new roof in {sname}: state FORTIFIED roof grants, USDA Section 504 repair loans and grants, and insurance discounts, with amounts, eligibility and official links."
    intro = f"Need a new roof in {sname} and can't cover it all? These are the programs that actually exist, what they pay and who qualifies."
    body = f'<div class="callout quick"><b>Quick answer:</b> {d["quick"]}</div>\n{d["prog"]}\n'
    if d["st"] in ("AL", "LA", "OK", "MS", "SC", "NC"): body += FORT + "\n"
    body += _usda(sname)
    body += (f"<h2>Weatherization help</h2><p>{sname}'s weatherization program, funded by the U.S. Department of Energy, helps low-income households cut energy costs. It's mainly insulation, air sealing and heating work rather than roof replacement, but it's worth asking your local provider what repairs they can do. Start with your state weatherization administrator. {_src(WAP)}</p>\n")
    body += (f"<h2>If a storm damaged the roof</h2><p>Storm damage is usually an insurance matter, not a grant matter. Document it, tarp it and file a claim. See <a href=\"/roof-insurance-claim/\">how a roof claim works</a>. "
             f"To see every program you may qualify for, use the <a href=\"/roof-help-finder/?s={d['st']}\">roof help finder</a>. For payment plans, see <a href=\"/roof-financing/\">roof financing</a>, and for more programs nationwide, <a href=\"/roof-repair-assistance/\">roof repair assistance</a>.</p>\n"
             f"<h2>Get a quote to apply with</h2><p>Most programs and lenders ask for a written roofer's estimate. Bedrock Roof can connect you with an independent local roofer in {sname} for a <a href=\"#quote\">free inspection and written quote</a>; mention the program you're applying to in the note.</p>"
             f'<p class="small">Program details change and funding runs out. Always confirm amounts and dates on the official site before you sign a contract. Bedrock Roof is a free referral service and does not run any of these programs.</p>')
    faqs = [(f"Are there grants for a new roof in {sname}?", d["quick"].split("<span")[0].replace("<b>", "").replace("</b>", "").strip()),
            (f"Can seniors in {sname} get help with a roof?", f"In rural areas, homeowners 62 or older with very low income can get USDA Section 504 grants of up to $10,000 for health and safety repairs, which can include a failing roof."),
            ("Does a FORTIFIED roof lower insurance?" if d["st"] != "CA" else "Does a Class A roof lower insurance in California?",
             "Usually. FORTIFIED certificates earn wind premium discounts in states with mitigation discount rules; ask your agent for the exact amount." if d["st"] != "CA" else "It can help. California's Safer from Wildfires regulation gives discounts for qualifying home-hardening steps; ask your insurer which ones it applies.")]
    blurb = f"State grants, USDA repair loans and insurance discounts for a new roof in {sname}."
    return (path, title, h1, desc, intro, body, f"Roof help in {sname}", d["photo"], faqs, blurb, d["rel"])

G11S = [_help_tuple(d) for d in STATE_HELP]
HELP_STATES = {d["st"] for d in STATE_HELP}

# ------------------------------------------------------------------ FORTIFIED roof explainer (linked from every state help page)
_FR = _a("https://fortifiedhome.org/roof/", "IBHS, FORTIFIED Roof")
_FS = _a("https://fortifiedhome.org/wp-content/uploads/2025-FORTIFIED-Home-Standard.pdf", "IBHS, 2025 FORTIFIED Home Standard")
_FQ = _a("https://fortifiedhome.org/frequently-asked-questions/", "IBHS, FORTIFIED FAQ")
_FN = _a("https://fortifiedhome.org/?p=6940", "IBHS, 2025 standard and technical resources")
_AL = _a("https://aldoi.gov/currentnewsitem.aspx?ID=1321", "Alabama Department of Insurance, Hurricane Sally study (May 2025)")
_FA = _a("https://fortifiedhome.org/incentives-alabama/", "IBHS, FORTIFIED incentives in Alabama")
G11F = [("/fortified-roof/", "What Is a FORTIFIED Roof? Requirements, Grants & Discounts | Bedrock Roof",
 "What is a FORTIFIED roof? Requirements, grants and insurance discounts",
 "A FORTIFIED roof is built to an IBHS standard with ring-shank nails, a sealed deck and stronger edges. What it requires, the hail supplement, state grants and insurance discounts.",
 "A FORTIFIED roof costs a little more to install than a code-minimum roof. In storm states it can unlock grants and cut the wind part of your insurance premium.",
 f"""<div class="callout quick"><b>Quick answer:</b> A FORTIFIED roof is built to a voluntary standard from the Insurance Institute for Business &amp; Home Safety (IBHS). It requires <b>ring-shank nails every 4 inches</b>, a <b>sealed roof deck</b>, stronger edges and shingles with the <b>highest wind ratings</b>. On a reroof it typically adds <b>$1,000 to $3,000</b>. The certificate lasts five years, can cut the wind part of your premium, and is what several states' grants of up to $10,000 pay for. {_src(_FS, _FQ)}</div>
<h2 id="requirements">FORTIFIED roof requirements</h2>
<p>These come from the 2025 FORTIFIED Home Standard, which applies to projects permitted on or after November 1, 2025. {_src(_FN)}</p>
<table><thead><tr><th>Part of the roof</th><th>What the standard requires</th><th>Why it matters</th></tr></thead><tbody>
<tr><td>Old roof</td><td>Removed down to the deck. New shingles over old ones are not allowed</td><td>The deck has to be renailed and sealed</td></tr>
<tr><td>Deck</td><td>Wood panels at least 7/16 inch thick</td><td>Gives the nails something to hold</td></tr>
<tr><td>Deck nails</td><td>8d ring-shank nails with full round heads, no more than 4 inches apart everywhere</td><td>IBHS says ring-shank nails in a tighter pattern can double the uplift a roof can take</td></tr>
<tr><td>Sealed deck</td><td>Seams taped under the underlayment, two layers of underlayment, or a full peel-and-stick membrane</td><td>Can cut water getting in by up to 95% if shingles blow off</td></tr>
<tr><td>Drip edge</td><td>New metal at every eave and rake, lapped 3 inches and nailed every 4 inches</td><td>Wind failures usually start at the edges</td></tr>
<tr><td>Starter strip</td><td>Fully stuck down along the edges</td><td>Keeps the first row of shingles from peeling</td></tr>
<tr><td>Shingles</td><td>ASTM D3161 Class F or ASTM D7158 Class H</td><td>The highest wind ratings for asphalt shingles</td></tr>
<tr><td>Metal, tile and low-slope</td><td>Tested for the wind pressures at your address. Tile set in mortar is not allowed</td><td>The standard is not only for shingles</td></tr>
<tr><td>Ridge vents</td><td>Rated for wind-driven rain (TAS 100(A))</td><td>Keeps rain out of the attic</td></tr>
<tr><td>Flashing</td><td>New. Old flashing can't be reused</td><td>A common leak point</td></tr></tbody></table>
<p>{_src(_FS, _FR)}</p>
<h3>Which homes can qualify</h3><p>Detached houses, duplexes and townhouses up to three stories can qualify, and so can HUD-code manufactured homes at the Roof level. A home on a dry-stacked masonry foundation has to be retrofitted first. Solar panels are allowed if an engineer signs off on the mounting; panels held down only by weight are not. {_src(_FS)}</p>
<h3>Can you qualify without a new roof?</h3><p>Sometimes. The standard has a path for an existing roof with more than five useful years left, one layer of roofing, no visible damage and a drip edge already in place. The deck is strengthened from inside the attic with foam adhesive. Ask a FORTIFIED evaluator whether your roof fits before you pay for a new one. {_src(_FS)}</p>
<h2 id="cost">How much more does a FORTIFIED roof cost?</h2><p>IBHS says the upgrade typically adds <b>$1,000 to $3,000</b> when you're already reroofing. You also pay for the evaluator's inspection, so ask for that fee up front. {_src(_FQ)} The upgrade is cheapest when the old roof is coming off anyway. For the base price, see <a href="/roof-replacement-cost/">roof replacement cost</a>.</p>
<h2 id="results">Do FORTIFIED roofs work?</h2><p>Hurricane Sally hit coastal Alabama in September 2020 and gave a real test. The state insurance department and the University of Alabama studied more than 40,000 insured homes, including 7,417 FORTIFIED ones. FORTIFIED homes had <b>55% to 74% fewer claims</b>, and the claims they did have were 15% to 40% smaller. {_src(_AL)}</p>
<h2>The hail supplement</h2><p>In hail country, FORTIFIED adds an optional hail supplement. Shingles must be rated Good or Excellent on IBHS's hail impact-resistant shingle ratings; metal and low-slope roofs need UL 2218 Class 4, and tile needs FM 4473 Class 4. Oklahoma's grant requires it. {_src(_FR, _a('https://www.oid.ok.gov/okready', 'Oklahoma Insurance Department, OKReady'))} See <a href="/impact-resistant-shingles/">impact-resistant shingles</a>.</p>
<h2>Roof, Silver and Gold</h2><p>FORTIFIED Roof is the first level. Silver adds protection for windows, doors and other openings, and Gold adds a continuous load path from roof to foundation. In Alabama, IBHS says insurers offer wind-premium discounts of roughly 25% to 35% for Roof, 35% to 45% for Silver and 45% to 55% for Gold. {_src(_FA)}</p>
<h2 id="grants">Grants for FORTIFIED roofs, by state</h2><p>Checked December 2026. Rounds open and close quickly, so confirm on the official site.</p>
<table><thead><tr><th style="width:27%">State</th><th>Pays up to</th><th>Program, and what to know</th></tr></thead><tbody>
<tr><td><a href="/roof-replacement-help-alabama/">Alabama</a></td><td>$10,000</td><td>Strengthen Alabama Homes. Opens county by county</td></tr>
<tr><td>Kentucky</td><td>$10,000</td><td>Strengthen Kentucky Homes. Round 1 closed October 1, 2026; the waitlist goes first next time</td></tr>
<tr><td><a href="/roof-replacement-help-louisiana/">Louisiana</a></td><td>$10,000</td><td>Fortify Homes Program. Winners are drawn by lottery</td></tr>
<tr><td>Maine</td><td>$10,000</td><td>Fortify Maine. Up to $15,000 for homeowners on SNAP or MaineCare. Closed; the state plans to reopen in 2027</td></tr>
<tr><td><a href="/roof-replacement-help-mississippi/">Mississippi</a></td><td>$10,000</td><td>Strengthen Mississippi Homes. In 2026, only for homes insured by the state wind pool for three straight policy years; statewide rollout expected in early 2027</td></tr>
<tr><td><a href="/roof-replacement-help-north-carolina/">North Carolina</a></td><td>$6,000</td><td>Strengthen Your Coastal Roof. Coastal counties only, with up to $10,000 on the Outer Banks</td></tr>
<tr><td><a href="/roof-replacement-help-oklahoma/">Oklahoma</a></td><td>$10,000</td><td>Strengthen Oklahoma Homes. Statewide since January 2026</td></tr>
<tr><td><a href="/roof-replacement-help-south-carolina/">South Carolina</a></td><td>$7,500</td><td>SC Safe Home. Coastal counties; based on income</td></tr></tbody></table>
<p>{_src(_a('https://www.smarthomeamerica.org/funding-opportunities', 'Smart Home America, funding opportunities'), _a('https://skh.ky.gov/', 'Strengthen Kentucky Homes'), _a('https://www1.maine.gov/pfr/insurance/node/1053', 'Maine Bureau of Insurance'), _a('https://www.mid.ms.gov/wp-content/uploads/2026/06/Presrel060526.pdf', 'Mississippi Insurance Department, June 2026'))}</p>
<p><b>Arkansas, Louisiana, Mississippi, New Mexico and Texas</b> have one more option. The Federal Home Loan Bank of Dallas FORTIFIED Fund pays up to <b>$17,000</b> per household to replace a roof, for households at or below the area's median income. You can't apply yourself: a member bank applies for a group of homeowners. The 2027 windows are January 19 to 21 and June 1 to 3, so call local banks now and ask if they take part. {_src(_a('https://www.fhlb.com/community-programs/fortifiedfund', 'FHLB Dallas, FORTIFIED Fund'))}</p>
<h2>How to get one</h2><ol><li>If you want a grant, <b>apply before you hire anyone</b>. Kentucky, for example, turns down homes where work has already started.</li><li>Hire a certified FORTIFIED roofing contractor. IBHS requires one for the roof. {_src(_FQ)}</li><li>Hire a FORTIFIED evaluator before the job starts. The nails and the sealed deck have to be documented before they're covered.</li>
<li>IBHS issues the certificate. It expires after <b>five years</b>, and most homes can renew with a simple inspection. {_src(_FQ)}</li>
<li>Send the certificate to your insurer and ask for the discount.</li></ol>
<p>Want a quote for a FORTIFIED roof? Bedrock Roof can connect you with an independent local roofer: <a href="#quote">request a free inspection and quote</a> and write "FORTIFIED" in the note.</p>""",
 "FORTIFIED roof", "home1",
 [("What is a FORTIFIED roof?", "A roof built to the IBHS FORTIFIED Roof standard: ring-shank nails in a tighter pattern, a sealed roof deck, a wider drip edge with adhered starter strip and top wind-rated shingles, checked by a certified evaluator."),
  ("How much insurance can a FORTIFIED roof save?", "It depends on the state and insurer. In Alabama, IBHS says wind-premium discounts run roughly 25% to 35% for FORTIFIED Roof."),
  ("Are there grants for FORTIFIED roofs?", "Yes. Alabama, Kentucky, Louisiana, Maine, Mississippi and Oklahoma have programs that pay up to $10,000 or more, South Carolina pays up to $7,500, and coastal North Carolina up to $6,000 or $10,000. Several were closed or limited in December 2026, so check the official site first."),
  ("What are the FORTIFIED roof requirements?", "The old roof comes off to the deck. The deck is nailed with 8d ring-shank nails no more than 4 inches apart and sealed against water. New metal drip edge goes on every eave and rake, with a fully stuck-down starter strip, and asphalt shingles must be rated ASTM D3161 Class F or D7158 Class H. An independent evaluator checks the work."),
  ("How much extra does a FORTIFIED roof cost?", "IBHS says it typically adds $1,000 to $3,000 when you are already replacing the roof. The evaluator's fee is separate."),
  ("How long does a FORTIFIED certificate last?", "Five years. Most homes can renew it with a simple inspection, and many insurers require the renewal to keep the discount."),
  ("Does FORTIFIED cover hail?", "The base standard targets wind and rain. An optional hail supplement adds impact-rated roof covering requirements.")],
 "What the IBHS standard requires, and the grants and discounts it unlocks.",
 ["/roof-replacement-help-alabama/", "/impact-resistant-shingles/", "/hurricane-roof-preparation/", "/wind-mitigation-inspection/"])]
