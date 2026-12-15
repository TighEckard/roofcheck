"""Second batch of insurer roof-claim guides and state hail-claim guides (added 2026-12-15).

G12I: "Does <insurer> cover roof replacement?" for 15 more home insurers (regional, Florida and
online carriers), built with the same page builder as guides11 so every insurer page shares one layout.
G12H: "Hail damage roof claim in <state>" for the ten states with the most hail in our NOAA data. Each
one carries the state's own contractor/claim rules (cited to the statute or regulator page, checked
2026-12-15), the regulator's complaint contacts, and hail counts from tools/hailstats.json (filled in
by build.py, token HAILSTATS_<ST>). Nothing is stated without a source on the page.
"""
from guides11 import _a, _src, _ins_tuple, UT, MO, FL627

LIB = _a("https://www.libertymutual.com/claims-center/home-insurance-claims", "Liberty Mutual, home insurance claims")
AMR = _a("https://www.amica.com/en/resources/home/coverage/roof-replacement.html", "Amica, does home insurance cover roof replacement")
HIPC = _a("https://www.hippo.com/blog/hippo-claims-process", "Hippo, claims process")
HIPR = _a("https://www.hippo.com/learn-center/does-home-insurance-cover-roof-replacement", "Hippo, does home insurance cover roof replacement")
LEML = _a("https://www.lemonade.com/homeowners/explained/does-homeowners-insurance-cover-roof-leaks/", "Lemonade, roof leaks")
LEMH = _a("https://www.lemonade.com/homeowners/explained/hail-insurance-coverage/", "Lemonade, hail coverage")
HSB = _a("https://go.homesite.com/blog/does-my-insurance-policy-cover-roof-damage", "Homesite, does my policy cover roof damage")
UPC = _a("https://universalproperty.com/contact/", "Universal Property, contact")
UPCC = _a("https://universalproperty.com/claims-policyholder/", "Universal Property, file a claim")
HER = _a("https://www.heritagepci.com/claims-center/", "Heritage, claims center")
FPI = _a("https://www.floridapeninsula.com/blog/understanding-the-florida-peninsula-insurance-claims-process", "Florida Peninsula, claims process")
CINP = _a("https://www.cinfin.com/cincinnati-insurance-claims/process", "Cincinnati Insurance, report a claim")
CINH = _a("https://www.cinfin.com/cincinnati-insurance-resources/home-individuals-families/hail-and-home-damage", "Cincinnati Insurance, hail and home damage")
HAN = _a("https://www.hanover.com/claims/claims-services/report-claim", "The Hanover, report a claim")
HANF = _a("https://www.hanover.com/property-claims-frequently-asked-questions", "The Hanover, property claim FAQs")
CTY = _a("https://countryfinancial.com/en/customer-care/faq/home-and-renters-insurance/roof-damage-claim.html", "COUNTRY Financial, roof damage claim FAQ")
SHC = _a("https://www.shelterinsurance.com/claims/claimscentral/homeclaims/", "Shelter Insurance, home claims")
SHS = _a("https://www.shelterinsurance.com/claims/stormclaims/immediatesteps/", "Shelter Insurance, storm claim steps")
FBR = _a("https://www.fbfs.com/insurance/home-and-property-insurance/roof-coverage", "Farm Bureau Financial Services, roof coverage")
FBC = _a("https://www.fbfs.com/claims-center/property", "Farm Bureau Financial Services, property claims")
GER = _a("https://www.germaniainsurance.com/claims/report-claim", "Germania Insurance, report a claim")
GERH = _a("https://www.germaniainsurance.com/about/blogs-and-news/blogs/how-to-identify-roof-damage-after-a-texas-hail-storm", "Germania Insurance, roof damage after a Texas hail storm")
OPN = _a("https://openly.com/home-insurance-claims", "Openly, home insurance claims")
OPNH = _a("https://openly.com/the-open-door/articles/is-hail-damage-covered-by-home-insurance/", "Openly, is hail damage covered")
TDI_PAY = _a("https://tdi.texas.gov/tips/getting-your-insurance-claim-paid.html", "Texas Department of Insurance, getting your claim paid")
TDI_LAW = _a("https://www.tdi.texas.gov/Consumer/storms/roofing-and-insurance-know-the-law.html", "Texas Department of Insurance, roofing and insurance: know the law")

_FLDL = f"""<p>Florida law sets the clock for every Florida insurer: notice of a new or reopened property claim is due within 1 year after the date of loss, and a supplemental claim within 18 months. For hurricanes and other weather events, the date of loss is the landfall date or the date NOAA verifies the event. {_src(FL627)} See also <a href="/florida-roof-age-insurance-law/">Florida's roof age insurance law</a>.</p>"""

INS2 = [
 dict(slug="safeco", n="Safeco", photo="home2",
  quick=f"Safeco is part of the Liberty Mutual group. Its claim line is <b>1-800-332-3226</b>, and when we checked in December 2026, Safeco's home-claims web page forwarded to Liberty Mutual's claims center, where home claims can be filed online 24/7 or in the app. Covered roof damage is generally paid at actual cash value first, with more paid later if your policy has replacement cost coverage. {_src(UT, LIB)}",
  secs=[("Where Safeco home claims are filed", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Phone</td><td>1-800-332-3226 (Safeco's line in Utah's 2026 claim contact list)</td></tr>
<tr><td>Online</td><td>The Liberty Mutual group's claim site, which Liberty says takes 5 to 10 minutes, with no holds or wait times</td></tr>
<tr><td>App</td><td>File, track and take damage photos for an estimate</td></tr>
<tr><td>Your agent</td><td>Safeco is sold through independent agents, who can help start the claim</td></tr></tbody></table>
<p>{_src(UT, LIB)}</p>"""),
   ("How the payment usually works", f"""<p>Liberty Mutual's claims center describes four steps: file the claim, have the damage reviewed (sometimes photos are enough) and get a repair estimate, pay your deductible, and track the claim. It says you're paid the actual cash value of the damaged property, which is replacement cost minus depreciation, minus your deductible, and that additional payments may be made for policies with replacement cost coverage. {_src(LIB)}</p>
<p>On a roof, that held-back depreciation can be a large share of the bill. Ask the adjuster what proof they need once the roof is done (usually the roofer's final invoice and photos) and how long you have to send it. See <a href="/recoverable-depreciation/">recoverable depreciation</a>.</p>"""),
   ("Before you call", """<p>Write down the storm date, take wide photos of each roof slope from the ground and close-ups of dents on gutters, vents and downspouts, and photograph any ceiling stains. If water is getting in, a tarp is a reasonable step to prevent more damage; keep the receipt. Don't sign a roofer's contract that hands over your claim before you've read your Safeco policy's roof terms.</p>""")],
  faqs=[("What is Safeco's claim phone number?", "Utah's 2026 insurer claim contact list gives 1-800-332-3226 for Safeco."),
        ("Is Safeco the same as Liberty Mutual?", "Safeco is part of the Liberty Mutual group. When we checked in December 2026, Safeco's home-claims page forwarded to Liberty Mutual's claims center."),
        ("Does Safeco pay full replacement cost on a roof?", "It depends on your policy. Liberty Mutual's claims center says claims are generally paid at actual cash value first, with additional payments for policies with replacement cost coverage.")],
  rel=["/liberty-mutual-roof-claim/", "/recoverable-depreciation/", "/roof-insurance-claim/", "/hail-damage-roof/"]),

 dict(slug="amica", n="Amica", photo="home4",
  quick=f"Amica says home insurance may cover roof replacement when a covered peril like wind, hail or fire caused the damage; age, neglect and wear usually aren't covered. Report a claim at amica.com/en/claim-center or <b>1-800-242-6422</b>. You'll usually pay your deductible, and you can choose your own contractor. {_src(AMR, UT)}",
  secs=[("What Amica lists as commonly covered", f"""<p>Amica's roof guide names windstorms, hail, snow, sleet and ice, lightning, fire and falling objects such as trees as perils that are commonly covered. Damage from age, neglect or wear and tear usually is not. {_src(AMR)}</p>"""),
   ("ACV vs. replacement cost, in Amica's numbers", f"""<p>Amica's own example: a roof that costs $20,000 to replace, with $5,000 of depreciation, pays $15,000 under actual cash value or $20,000 under replacement cost value, minus your deductible either way. Older roofs carry more depreciation. {_src(AMR)}</p>
<table><thead><tr><th>Roof type</th><th>Typical life Amica lists</th></tr></thead><tbody>
<tr><td>Asphalt shingles</td><td>15 to 30 years</td></tr><tr><td>Wood</td><td>20 to 40 years</td></tr><tr><td>Metal</td><td>40 to 70 years</td></tr>
<tr><td>Clay or concrete tile</td><td>50 to 100 years</td></tr><tr><td>Slate</td><td>75 to 100+ years</td></tr><tr><td>PVC flat roof</td><td>20 to 30 years</td></tr></tbody></table><p>{_src(AMR)}</p>"""),
   ("Amica's claim steps for a roof", f"""<ol><li>Photograph the damage and note the date and weather. Hold off on major repairs until the adjuster inspects.</li>
<li>Contact Amica with the details and your photos.</li><li>An adjuster inspects. You can also get an estimate from a licensed roofing contractor.</li>
<li>Review the settlement and keep receipts and repair records.</li></ol><p>After a new roof goes on, Amica suggests telling your insurer, since a newer roof may qualify for a lower premium. {_src(AMR)}</p>""")],
  faqs=[("What is Amica's claim number?", "Utah's 2026 claim contact list gives 1-800-242-6422 and amica.com/en/claim-center for Amica."),
        ("Will Amica replace an old roof?", "Not because of age alone. Amica says damage from age, neglect or wear usually isn't covered; storm damage from a covered peril can be."),
        ("Can I use my own roofer on an Amica claim?", "Yes. Amica says your insurer may offer a vetted contractor, but the final choice is yours.")],
  rel=["/roof-insurance-claim/", "/how-long-does-a-roof-last/", "/insurance-roof-replacement/", "/wind-damage-roof/"]),

 dict(slug="homesite", n="Homesite", photo="home1",
  quick=f"Homesite says most policies cover roof damage from causes like fire, vandalism, wind, rain and hail, but not aging, wear or poor condition. Some policies look at roof age: a roof under 10 years old may get the full repair cost, while an older roof may get only its depreciated value. File at go.homesite.com/file-claim or <b>1-866-621-4823</b>. {_src(HSB, UT)}",
  secs=[("How Homesite treats roof age", f"""<p>Homesite's own roof-damage article says some policies take the roof's age into account: a roof less than 10 years old may be paid at the full cost of repair or replacement, while a roof over 10 years old may get only the depreciated value, which accounts for aging and wear. {_src(HSB)}</p>
<p>That makes your declarations page important. Look for words like "actual cash value" or a roof payment schedule next to the roof. If you see them, a 15-year-old roof can pay far less than the cost of a new one. Our <a href="/roof-claim-vs-paying-out-of-pocket/">claim vs. paying out of pocket</a> guide helps with that decision.</p>"""),
   ("How to report a Homesite claim", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Online</td><td>go.homesite.com/file-claim</td></tr><tr><td>Phone</td><td>1-866-621-4823</td></tr></tbody></table>
<p>Homesite says insurers usually send an inspector to verify a claim, and recommends before-and-after photos and keeping estimates, invoices and bills. {_src(UT, HSB)}</p>"""),
   ("Wear vs. storm damage", """<p>Curling, cracked or bald shingles spread evenly across the roof are wear, and Homesite says that kind of damage is normal maintenance. Hail leaves random hits, often with matching dents on gutters, vents and soft metals. A roofer's inspection photos are the best way to show the difference. See <a href="/hail-damage-roof/">what hail damage looks like</a>.</p>""")],
  faqs=[("What is Homesite's claim phone number?", "Utah's 2026 claim contact list gives 1-866-621-4823 and go.homesite.com/file-claim for Homesite."),
        ("Does Homesite pay less for older roofs?", "It can. Homesite says some policies pay the full cost for roofs under 10 years old but only the depreciated value for roofs older than that."),
        ("Does Homesite cover hail on a roof?", "Homesite says wind, rain and hail are covered, though many factors decide whether a specific claim is.")],
  rel=["/roof-claim-vs-paying-out-of-pocket/", "/hail-damage-roof/", "/recoverable-depreciation/", "/roof-insurance-claim/"]),

 dict(slug="hippo", n="Hippo", photo="home3",
  quick=f"Hippo takes claims 24/7 at <b>(855) 999-9746</b>, through the account portal or in its app where available. Payment is the agreed amount minus your deductible and any depreciation; on replacement cost policies the held-back depreciation is released after repairs. Hippo notes that some policies pay roofs on an age-based schedule or exclude cosmetic hail damage. {_src(HIPC, HIPR)}",
  secs=[("Hippo's claim steps", f"""<ol><li>Make the area safe and prevent more damage (for example, tarp a damaged roof section).</li><li>Start the claim. Have your policy number, the date and cause of loss and a list of affected areas.</li>
<li>Complete intake and document the loss.</li><li>Schedule the inspection.</li><li>Review the coverage decision.</li><li>Get the estimate, and dispute it if needed.</li><li>Receive payment.</li><li>Finish repairs and close the claim.</li></ol>
<p>Hippo says simple claims can reach a first payment in a few weeks; complex ones can take several months, and catastrophe storms stretch timelines. If you have a mortgage, the check is typically made out to you and your lender. {_src(HIPC)}</p>"""),
   ("Roof payment schedules and cosmetic damage", f"""<p>Hippo's roof guide explains two policy features that change roof payouts. A <b>roof payment schedule</b> pays a set share of replacement cost based on the roof's age and material, stepping down as the roof ages; percentages vary by insurer and state. A <b>cosmetic damage exclusion</b> can leave out dents that change how a roof looks but not how it works. It also notes wind and hail deductibles are often a percentage of the dwelling limit. {_src(HIPR)}</p>
<p>If your Hippo policy has either, ask your roofer to document functional damage (cracked or punctured shingles, broken seals, exposed mat), not just dents. See <a href="/hail-damage-roof/">what roof hail damage looks like</a>.</p>"""),
   ("Age alone doesn't trigger a new roof", f"""<p>Hippo says replacement depends on how much damage a storm caused, not the roof's age, and that insurers won't pay for a new roof just because it's old or worn out. The adjuster decides whether the damage is beyond repair. {_src(HIPR)}</p>""")],
  faqs=[("What is Hippo's claim phone number?", "(855) 999-9746, which Hippo says is staffed 24/7. The number is also on your declarations page."),
        ("How long does a Hippo claim take?", "Hippo says simple claims can see a first payment in a few weeks and complex claims can take several months."),
        ("Does Hippo cover cosmetic hail damage?", "Not if your policy has a cosmetic damage exclusion. Hippo says some policies exclude dents that only change how the roof looks.")],
  rel=["/hail-damage-roof/", "/recoverable-depreciation/", "/roof-claim-denied/", "/impact-resistant-shingles/"]),

 dict(slug="lemonade", n="Lemonade", photo="home5",
  quick=f"Lemonade says homeowners insurance covers roof leaks from sudden events like hail, a fallen branch or an ice dam, but not wear, neglect or lack of maintenance. You start a roof claim in the Lemonade app. In hail-prone areas a policy may carry a separate wind/hail deductible of 1% to 5% of dwelling coverage, and some policies exclude cosmetic damage. {_src(LEML, LEMH)}",
  secs=[("What Lemonade says about roof coverage", f"""<ul><li><b>Covered:</b> sudden, accidental events such as hail, a fallen branch or an ice dam. Interior damage may be covered even when the roof itself isn't.</li>
<li><b>Not covered:</b> wear and deterioration, neglect, lack of maintenance, flood and earthquake.</li>
<li><b>Ice dams:</b> if an inspector finds the dam formed partly from inadequate attic insulation or poorly maintained gutters, coverage could be disputed or reduced.</li>
<li><b>Pre-existing damage:</b> damage must happen after your Lemonade policy took effect.</li></ul><p>{_src(LEML, LEMH)}</p>"""),
   ("Hail deductibles and exclusions", f"""<p>Lemonade's hail page says that in hail-prone areas it may add a separate windstorm deductible of 1% to 5% of your dwelling coverage, that some policies in high-risk areas exclude windstorm and hail entirely, and that some exclude cosmetic damage so only damage affecting how the roof performs is paid. It also says roofs older than about 15 to 20 years may be covered less fully. {_src(LEMH)}</p>
<p>Check which of these apply before a storm, not after. On a $350,000 dwelling limit, a 2% deductible is $7,000. Our <a href="/roof-claim-vs-paying-out-of-pocket/">claim vs. out-of-pocket</a> guide shows how to decide.</p>"""),
   ("Filing in the app, and getting depreciation back", f"""<p>Lemonade says you can start a roof claim directly in the app and that filing there gets it moving faster. Roof claims may be paid on an actual cash value basis first; once repairs are done and you submit proof of payment, you can recover the withheld depreciation. {_src(LEML)} Keep the roofer's final invoice and completion photos ready.</p>""")],
  faqs=[("How do I file a roof claim with Lemonade?", "Start it in the Lemonade app. Lemonade says filing there gets a roof claim moving faster."),
        ("Does Lemonade cover hail damage to a roof?", "Hail is a covered peril in Lemonade homeowners policies, but some high-risk-area policies carry a 1% to 5% wind/hail deductible, a cosmetic damage exclusion, or exclude wind and hail entirely."),
        ("Does Lemonade cover ice dam leaks?", "Lemonade lists an ice dam as a sudden event that can be covered, but coverage could be reduced if poor insulation or gutters helped cause it.")],
  rel=["/ice-dams/", "/hail-damage-roof/", "/roof-leak/", "/roof-claim-vs-paying-out-of-pocket/"]),

 dict(slug="universal-property", n="Universal Property & Casualty", photo="home5",
  quick=f"Universal Property &amp; Casualty, a Florida-based home insurer, takes claims at <b>800-470-0599</b> (954-958-1200 locally) and online through its policyholder account. Have your policy number, date of loss, claim type, a short description and photos. Florida law gives you 1 year from the date of loss to report a new claim. {_src(UPC, UPCC, FL627)}",
  secs=[("How to report to Universal", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Phone</td><td>800-470-0599, or 954-958-1200 locally (general phone hours Monday to Friday, 8:30 a.m. to 6 p.m. ET)</td></tr>
<tr><td>Online</td><td>Log in at universalproperty.com and choose File a Claim; the same login shows claim status</td></tr></tbody></table>
<p>For an online claim, Universal asks for your policy number, the date of the incident, the claim type (water, wind, fire and so on), a brief description of the damage, and photos and documents. {_src(UPC, UPCC)}</p>"""),
   ("Florida's claim deadlines", _FLDL),
   ("After a hurricane or tropical storm", """<p>Wind claims after a named storm usually fall under a separate hurricane deductible, often a percentage of your dwelling limit, printed on your declarations page. Photograph the roof from every side before any tarp goes on, then tarp to stop water getting in and keep the receipt. A <a href="/wind-mitigation-inspection/">wind mitigation inspection</a> after a new roof can lower your premium. See <a href="/hurricane-roof-preparation/">hurricane roof preparation</a>.</p>""")],
  faqs=[("What is Universal Property's claim phone number?", "800-470-0599, or 954-958-1200 locally."),
        ("How long do I have to report a roof claim to Universal in Florida?", "Florida law requires notice of a new or reopened claim within 1 year after the date of loss, and a supplemental claim within 18 months."),
        ("What do I need to file a Universal claim online?", "Your policy number, the date of the incident, the claim type, a brief description of the damage, and supporting photos and documents.")],
  rel=["/florida-roof-age-insurance-law/", "/wind-mitigation-inspection/", "/hurricane-roof-preparation/", "/citizens-roof-claim/"]),

 dict(slug="heritage", n="Heritage Insurance", photo="home2",
  quick=f"Heritage Property &amp; Casualty takes new claims by phone at <b>855-415-7120</b>; its claims representatives are at 855-536-2744. After you call, Heritage may let you continue by text and send photos or videos of the damage. For a Florida home, the 1-year notice deadline in Florida law applies. {_src(HER, FL627)}",
  secs=[("How to report to Heritage", f"""<table><thead><tr><th>What you need</th><th>Number</th></tr></thead><tbody>
<tr><td>File a new claim</td><td>855-415-7120</td></tr><tr><td>Reach a claims representative</td><td>855-536-2744</td></tr>
<tr><td>Claim status</td><td>Your designated claims adjuster</td></tr></tbody></table>
<p>Heritage says that after calling, you may be offered the option to continue by text, which lets you share photos or videos for the claim review. {_src(HER)}</p>"""),
   ("Florida's claim deadlines", _FLDL),
   ("Photos that help a roof claim", """<p>Send wide shots of every roof slope, close-ups of missing or creased shingles, lifted tiles and damaged flashing, and inside shots of any ceiling stains with a date. Video walking the perimeter works well by text. Keep receipts for tarping or water extraction. Then compare Heritage's estimate with a roofer's written estimate line by line.</p>""")],
  faqs=[("What number do I call to file a Heritage claim?", "855-415-7120. Heritage lists 855-536-2744 for reaching a claims representative."),
        ("Can I send Heritage claim photos by text?", "Heritage says that after you call, you may have the option to continue by text and share photos or videos."),
        ("How long do I have to file a roof claim with Heritage in Florida?", "Florida law requires notice within 1 year of the date of loss for new or reopened claims and 18 months for supplemental claims.")],
  rel=["/best-roof-for-hurricanes/", "/florida-roof-age-insurance-law/", "/emergency-roof-tarp/", "/roof-claim-denied/"]),

 dict(slug="florida-peninsula", n="Florida Peninsula Insurance", photo="home4",
  quick=f"Florida Peninsula takes claims at <b>(866) 549-9672</b> (option 3 for a new claim) and online 24/7 once you have a policyholder account. It says an adjuster reaches out within 1 to 2 days and aims to inspect within a week of the reported loss. Florida law gives you 1 year from the date of loss to report a new claim. {_src(FPI, FL627)}",
  secs=[("Florida Peninsula's claim steps", f"""<ol><li>Document the loss with photos or video.</li><li>Prevent further loss, for example by covering damaged roof tiles with a tarp, and keep receipts.</li>
<li>File the claim online, by phone or through your agent.</li><li>An adjuster contacts you, usually within 1 to 2 days; the inspection goal is within 1 week of the reported loss.</li>
<li>Track the claim in the portal, by phone or with your agent.</li><li>Receive the written determination and explanation.</li></ol><p>{_src(FPI)}</p>"""),
   ("Florida's claim deadlines", _FLDL),
   ("Tile roofs and Florida claims", """<p>Many Florida Peninsula homes have concrete or clay tile. Cracked or slipped tiles can let water reach the underlayment, which is what actually keeps water out on a tile roof. Ask your roofer to check the underlayment's condition and age, not just the tiles, since that often decides repair versus replacement. See <a href="/tile-roof/">tile roofs</a> and <a href="/clay-vs-concrete-tile/">clay vs. concrete tile</a>.</p>""")],
  faqs=[("What is Florida Peninsula's claim number?", "(866) 549-9672. Press option 3 to start a new claim."),
        ("How fast does Florida Peninsula inspect a roof claim?", "It says the adjuster reaches out within 1 to 2 days and the goal is an inspection within 1 week of the reported loss, though this can vary."),
        ("Should I tarp my roof before Florida Peninsula inspects?", "Yes. Florida Peninsula lists covering damaged roof tiles with a tarp as a step to prevent further loss. Keep the receipt.")],
  rel=["/tile-roof/", "/florida-roof-age-insurance-law/", "/emergency-roof-tarp/", "/four-point-inspection/"]),

 dict(slug="cincinnati", n="Cincinnati Insurance", photo="home1",
  quick=f"Cincinnati Insurance takes claims 24/7 at <b>877-242-2544</b>, through your local independent agent, online or in the MyCincinnati app. Cincinnati's own hail guidance points to impact-resistant roofing such as Class 4 shingles, while noting no roof is entirely hail-proof. {_src(CINP, CINH)}",
  secs=[("How to report a roof claim to Cincinnati", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Phone</td><td>877-242-2544, any time, day or night</td></tr><tr><td>Your agent</td><td>Your local independent agent can report it</td></tr>
<tr><td>Online</td><td>Submit a Claim in the online service portal</td></tr><tr><td>App</td><td>MyCincinnati, for personal-lines policyholders</td></tr></tbody></table>
<p>Cincinnati's steps: report the claim, connect with a claims representative, evaluation of coverage under all applicable policies, and resolution, where it says it pays what is owed under each policy. {_src(CINP)}</p>"""),
   ("Cincinnati's advice on hail and roofs", f"""<p>Cincinnati's hail guide says impact-resistant materials such as synthetic slate, impact-resistant asphalt shingles and coated metal roofing add protection, that Class 4 shingles can help, and that skylights and vents can become brittle over time and should be inspected. After a storm, it says to cover roof openings to prevent water intrusion. {_src(CINH)}</p>
<p>If you replace the roof after a hail claim, ask your agent whether a Class 4 roof changes your premium. See <a href="/impact-resistant-shingles/">impact-resistant shingles</a>.</p>"""),
   ("Working through an independent agent", """<p>Cincinnati sells through independent agents, who often know the local claims representatives. Send your agent the storm date, photos and a roofer's written inspection report early. If the adjuster's estimate misses items like drip edge, ice and water shield or code-required ventilation, the roofer's estimate is what you point to.</p>""")],
  faqs=[("What is Cincinnati Insurance's claim number?", "877-242-2544, available 24 hours a day, 7 days a week."),
        ("Can I report a Cincinnati claim in the app?", "Yes. Personal-lines policyholders can report a claim in the MyCincinnati app at any time."),
        ("Does Cincinnati recommend impact-resistant roofs?", "Its hail guide says impact-resistant shingles, synthetic slate and coated metal add protection, and Class 4 shingles can help.")],
  rel=["/impact-resistant-shingles/", "/hail-damage-roof/", "/best-roof-for-hail/", "/roof-insurance-claim/"]),

 dict(slug="hanover", n="The Hanover", photo="home3",
  quick=f"The Hanover takes claims at <b>800-628-0250</b>, in your My Hanover account, without logging in online, or in the Hanover Mobile app. It says you'll generally hear from an adjuster within one business day; inspections can be virtual, by drone, self-service or in person. Digital payments typically arrive within 24 hours. {_src(HAN, HANF)}",
  secs=[("Ways to report a Hanover claim", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Phone</td><td>800-628-0250 (Prestige claims: 877-922-2774)</td></tr><tr><td>Online</td><td>My Hanover account, or report without logging in</td></tr><tr><td>App</td><td>Hanover Mobile</td></tr></tbody></table><p>{_src(HAN)}</p>"""),
   ("What The Hanover says to do after damage", f"""<ul><li>You have a duty to protect the property from further damage: make reasonable, necessary repairs and keep a record of the costs.</li>
<li>After emergency repairs, hold off on major repairs or reconstruction until the adjuster reviews the claim.</li>
<li>You can use The Hanover's vendor partners or a contractor outside its network. If your contractor finds more damage, contact your adjuster; if costs exceed the settlement, get a detailed estimate so the differences can be reconciled.</li>
<li>Payment: digital typically within 24 hours, a paper check 5 to 7 days. If a mortgage company is listed, the check goes through them.</li></ul><p>{_src(HANF)}</p>"""),
   ("Drone and virtual roof inspections", """<p>A drone or photo-based inspection is fast, but it can miss soft-metal dents, lifted shingle tabs and damage on low-slope sections. If the result looks thin, ask for an in-person re-inspection with your roofer on the roof. See <a href="/roof-claim-denied/">what to do if a roof claim is denied</a>.</p>""")],
  faqs=[("What is The Hanover's claim phone number?", "800-628-0250. Hanover Prestige policyholders can use 877-922-2774."),
        ("How fast will a Hanover adjuster call?", "The Hanover says you'll generally hear from your adjuster within one business day."),
        ("Can I use my own roofer on a Hanover claim?", "Yes. The Hanover has vendor partners, but you can use a contractor outside its network.")],
  rel=["/roof-claim-denied/", "/storm-damage/", "/roof-insurance-claim/", "/public-adjuster-roof-claim/"]),

 dict(slug="country-financial", n="COUNTRY Financial", photo="home2",
  quick=f"COUNTRY Financial says you need to file a claim before an adjuster can inspect your roof. Start it at my.countryfinancial.com, in the COUNTRY Financial app or at <b>866-COUNTRY (866-268-6879)</b>. Normal wear isn't covered, estimates assume similar materials, and you choose who does the repair. {_src(CTY)}",
  secs=[("How to start a COUNTRY roof claim", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Online</td><td>my.countryfinancial.com</td></tr><tr><td>App</td><td>COUNTRY Financial mobile app</td></tr><tr><td>Phone</td><td>866-COUNTRY (866-268-6879)</td></tr></tbody></table>
<p>COUNTRY says the claim has to be filed before a claims adjuster can inspect the roof. {_src(CTY)}</p>"""),
   ("What COUNTRY's roof claim FAQ says", f"""<ul><li>Standard policies typically don't cover normal wear and tear or maintenance issues.</li><li>Estimates reflect repair or replacement with similar materials; upgrades aren't covered.</li>
<li>You choose who does the repairs, though COUNTRY can provide contractor names.</li><li>Your deductible is the amount you're generally responsible for per covered claim.</li></ul><p>{_src(CTY)}</p>"""),
   ("Missouri roof coverage summary", f"""<p>In the roof summary filed with Missouri regulators, COUNTRY Mutual says roof damage is subject to the regular policy deductible, the dwelling is covered at replacement cost or actual cash value depending on the policy and the home's condition, and an underwriting restriction may exclude roof damage based on condition, design, installation, upkeep, age, existing damage or number of layers. It lists metal roof covering and matching provisions in its Missouri endorsement. {_src(MO('country-mutual-insurance-company', 'COUNTRY Mutual'))}</p>
<p>"Similar materials" matters if you want to upgrade. You can pay the difference for a Class 4 or metal roof; ask whether it earns a discount. See <a href="/shingle-matching-insurance/">shingle matching and insurance</a>.</p>""")],
  faqs=[("What is COUNTRY Financial's claim number?", "866-COUNTRY (866-268-6879). You can also file at my.countryfinancial.com or in the app."),
        ("Does COUNTRY pay for a roof upgrade?", "No. COUNTRY says estimates reflect similar materials and upgrades aren't covered; you can pay the difference yourself."),
        ("Can COUNTRY recommend a roofer?", "It can provide contractor names, but COUNTRY says the choice of who repairs is yours.")],
  rel=["/shingle-matching-insurance/", "/hail-damage-roof/", "/roof-insurance-claim/", "/metal-roof-vs-shingles/"]),

 dict(slug="shelter", n="Shelter Insurance", photo="home4",
  quick=f"Report a Shelter home claim at <b>1-800-SHELTER (1-800-743-5837)</b>, in your My Shelter account or through your agent; Shelter says early reporting after a severe storm is important. In its Missouri roof summary, Shelter lists wind/hail deductibles of 1% or 2% of the dwelling amount, a required 2% for wood shingle roofs, and actual cash value settlement for tin or rolled roofing. {_src(SHC, SHS, MO('shelter-mutual-insurance-company', 'Shelter Mutual'))}",
  secs=[("Shelter's steps after storm damage", f"""<ol><li>Photograph damaged items where you find them.</li><li>If street address markers were swept away, put up a temporary address sign so adjusters can find you.</li>
<li>Make necessary repairs to prevent more damage.</li><li>Keep receipts for repairs and any living expenses if you have to leave home.</li><li>Report the claim online, at 1-800-SHELTER or through your agent. An adjuster will contact you and explain the process.</li></ol><p>{_src(SHS, SHC)}</p>"""),
   ("Roof terms in Shelter's Missouri summary", f"""<table><thead><tr><th>Item</th><th>What Shelter filed in Missouri</th></tr></thead><tbody>
<tr><td>Policy deductible</td><td>$500, $750, $1,000, $1,500, $2,000, $2,500 or $5,000</td></tr>
<tr><td>Wind or hail deductible</td><td>1% or 2% of the Coverage A (dwelling) amount</td></tr>
<tr><td>Wood shingle roofs</td><td>Require a 2% wind or hail deductible</td></tr>
<tr><td>Tin or asphalt rolled roofing</td><td>Require actual cash value settlement on the roof</td></tr>
<tr><td>Eligibility</td><td>Roofs in poor condition, improperly installed or with more than two layers aren't eligible</td></tr></tbody></table>
<p>{_src(MO('shelter-mutual-insurance-company', 'Shelter Mutual'))} Other states differ; your declarations page shows your terms.</p>"""),
   ("What a 2% hail deductible means", """<p>On a home insured for $250,000, a 2% wind or hail deductible is $5,000. If a roofer's estimate for the hail repair is $6,500, the claim pays about $1,500. Knowing that before you file helps you decide whether a claim is worth it. See <a href="/roof-claim-vs-paying-out-of-pocket/">claim vs. paying out of pocket</a>.</p>""")],
  faqs=[("What is Shelter Insurance's claim number?", "1-800-SHELTER (1-800-743-5837). You can also report in My Shelter or through your agent."),
        ("Does Shelter have a separate hail deductible?", "In its Missouri roof summary, Shelter lists wind or hail deductible options of 1% or 2% of the dwelling amount, and requires 2% for wood shingle roofs."),
        ("Will Shelter cover a roof with three layers?", "Shelter's Missouri summary says roofs with more than two layers of roofing material are not eligible.")],
  rel=["/roof-claim-vs-paying-out-of-pocket/", "/hail-damage-roof/", "/roof-overlay-vs-tear-off/", "/storm-damage/"]),

 dict(slug="farm-bureau-financial-services", n="Farm Bureau Financial Services", photo="home1",
  quick=f"Farm Bureau Financial Services, which writes home insurance in Arizona, Iowa, Kansas, Minnesota, Nebraska, New Mexico, South Dakota and Utah, pays wind and hail roof claims on a roof payment schedule based on roof age and material. Replacement cost applies to roofs up to 15 years old (longer with its loyalty benefit), and UL Class 3 or 4 impact-resistant roofs get the top tier. Report claims 24/7 at <b>1-800-226-6383</b>, online or through your agent. {_src(FBR, FBC)}",
  secs=[("How the roof payment schedule works", f"""<ul><li>The schedule shows how wind and hail roof claims are paid based on roof age and materials. It doesn't apply in New Mexico.</li>
<li>Replacement cost is available for roofs up to 15 years old, and beyond that with the Roof Loyalty Benefit.</li>
<li>Under actual cash value, payment is reduced for roof age and condition.</li>
<li>UL Class 3 or 4 impact-resistant roofs qualify for the highest payout tier.</li></ul><p>{_src(FBR)}</p>"""),
   ("The Roof Loyalty Benefit", f"""<p>Farm Bureau's loyalty benefit applies after 10 or more consecutive years of property coverage with the company, for wind and hail losses on the dwelling. It excludes wood roofs and actual cash value loss settlement, depends on your renewal date, and took effect 6/23/26 (7/23/26 in Iowa). Farm Bureau also lists a new roof discount and an impact-resistant UL Class 3 or 4 discount. {_src(FBR)}</p>
<p>If your roof is near 15 years old and you're in hail country, a Class 4 replacement can change both your premium and how a future claim pays. See <a href="/impact-resistant-shingles/">impact-resistant shingles</a>.</p>"""),
   ("How to report a property claim", f"""<p>For policies issued in AZ, IA, KS, MN, NE, NM, SD and UT: report online, through your agent, or by calling the 24-hour customer service team at 1-800-226-6383. Have the insured's name and address, policy number and date of damage. Claim status and your adjuster's contact information are in your FBFS.com account. {_src(FBC)}</p>""")],
  faqs=[("What is Farm Bureau Financial Services' claim number?", "1-800-226-6383, answered 24 hours a day, for policies issued in AZ, IA, KS, MN, NE, NM, SD and UT."),
        ("How does Farm Bureau pay an old roof after hail?", "Wind and hail roof claims follow a payment schedule based on roof age and material. Replacement cost applies up to 15 years, and longer with the loyalty benefit."),
        ("Does a Class 4 roof help with Farm Bureau?", "Yes. UL Class 3 or 4 impact-resistant roofs get the highest tier of the roof payment schedule, and Farm Bureau lists an impact-resistant roof discount.")],
  rel=["/impact-resistant-shingles/", "/hail-damage-roof/", "/best-roof-for-hail/", "/how-long-does-a-roof-last/"]),

 dict(slug="germania", n="Germania Insurance", photo="home3",
  quick=f"Germania, a Texas insurer, takes claims at <b>877-GERMANIA (877-437-6264)</b>, online 24/7 or in its app. An adjuster usually calls within 24 to 48 business hours, and property claims may get a virtual or on-site inspection. Germania says most homeowners policies cover hail, except in certain Texas coastal areas. {_src(GER, GERH)}",
  secs=[("How to report a Germania claim", f"""<table><thead><tr><th>Way to report</th><th>Details</th></tr></thead><tbody>
<tr><td>Phone</td><td>877-GERMANIA (877-437-6264)</td></tr><tr><td>Online</td><td>germaniainsurance.com/claims/report-claim, available 24/7</td></tr><tr><td>App</td><td>File, add photos and track status</td></tr></tbody></table>
<p>Have your policy number, date, time and location of the damage, what happened, and your current contact information. {_src(GER)}</p>"""),
   ("Germania's hail damage checklist", f"""<ul><li>A leaky roof is a tell-tale sign.</li><li>Look for dents, cracks or breakage on gutters, roof caps, vents, metal valleys and skylights.</li>
<li>Asphalt shingles: stripped granules, brittle or cracked shingles, dents or bruises a roofer can feel.</li><li>Metal: small dents from small hail; larger hail can seriously warp it.</li>
<li>Clay tile: chips and cracks, or broken tiles from big hail.</li></ul><p>Germania says not to climb on the roof after a storm, and that a hail claim needs a professional evaluation. {_src(GERH)}</p>"""),
   ("Texas rules that protect you", f"""<ul><li>After it has what it needs, an insurer has 15 business days to say whether it will pay (extendable by 45 days with a reason), and must pay within five business days of agreeing to. {_src(TDI_PAY)}</li>
<li>A contractor can't waive or rebate your deductible, and can't act as your public adjuster or offer to negotiate your claim. {_src(TDI_LAW)}</li>
<li>On the coast, wind and hail may be covered by TWIA instead. See <a href="/twia-roof-claim/">TWIA roof claims</a> and <a href="/hail-damage-roof-claim-texas/">hail roof claims in Texas</a>.</li></ul>""")],
  faqs=[("What is Germania's claim phone number?", "877-GERMANIA (877-437-6264). Online claims are available 24/7."),
        ("How soon will a Germania adjuster call?", "Germania says an adjuster usually contacts you by phone within 24 to 48 business hours."),
        ("Does Germania cover hail on the Texas coast?", "Germania says most homeowners policies cover hail except in certain Texas coastal areas, where wind and hail are often covered by TWIA.")],
  rel=["/twia-roof-claim/", "/hail-damage-roof/", "/texas-fair-plan-roof-claim/", "/roofing-scams/"]),

 dict(slug="openly", n="Openly", photo="home5",
  quick=f"Openly sells home insurance through independent agents. Report a new claim in Openly's online claims portal or through your agent; for an existing claim, call <b>(888) 808-4842</b> (Monday to Friday 8 a.m. to 8 p.m. ET, Saturday 9 a.m. to 4 p.m. ET). You can use your own contractor or Openly's network. {_src(OPN)}",
  secs=[("Openly's claim steps", f"""<ol><li>Report the claim online or by phone, or through your independent agent.</li><li>Assessment: the claims team reviews it and an adjuster contacts you.</li>
<li>Estimate and repair: choose your own contractor or use Openly's network.</li><li>Payment and support through the end of the claim.</li></ol>
<p>Openly describes itself as a general agency and program administrator offering policies underwritten by unaffiliated insurers. In Utah's 2026 claim contact list, Openly's claim link appears under Rock Ridge Insurance Company. {_src(OPN, UT)}</p>"""),
   ("What Openly says about hail", f"""<p>Openly says most standard homeowners policies cover hail damage, generally under dwelling coverage, but there can be exclusions or limits, and insurers may set separate deductibles for wind and hail. After a storm it suggests inspecting for roof damage, photographing it, making temporary repairs such as tarping, and contacting your insurer as soon as it's safe with a detailed description and the photos. {_src(OPNH)}</p>"""),
   ("Using your independent agent", """<p>Because Openly is sold through agents, your agent can explain your roof terms (deductible type, roof settlement basis) before you file and help if the claim stalls. Send them a roofer's written inspection with photos. If the estimate and the adjuster's numbers differ, list each missing line item in writing.</p>""")],
  faqs=[("How do I file an Openly claim?", "Through Openly's online claims portal, or by contacting your independent agent. For an existing claim, call (888) 808-4842."),
        ("Can I choose my own roofer with Openly?", "Yes. Openly says you can choose your own contractor or use its network."),
        ("Who underwrites Openly policies?", "Openly says its policies are underwritten by unaffiliated insurers; Utah's 2026 claim list shows Openly's claim link under Rock Ridge Insurance Company.")],
  rel=["/hail-damage-roof/", "/roof-insurance-claim/", "/choosing-a-roofer/", "/storm-damage/"]),
]

G12I = [_ins_tuple(d) for d in INS2]

# ------------------------------------------------------------------ hail roof claim guides by state
HAIL_STATES = [
 dict(st="TX", n="Texas", photo="home2", reg="Texas Department of Insurance",
  rules=[("Insurer deadlines", f"Once it has what it needs, the insurer has 15 business days to accept or reject (it can extend by 45 days with a reason, and TDI can add 15 more after a weather catastrophe), and must pay within five business days of agreeing to pay. {_src(TDI_PAY)}"),
         ("Deductible", f"A contractor can't waive or rebate your deductible (Business and Commerce Code 27.02), and insurers may ask for proof you paid it (Insurance Code Chapter 707). {_src(TDI_LAW)}"),
         ("Contractors as adjusters", f"A contractor working on your property can't act as your public adjuster or offer to negotiate or file your claim (Insurance Code 4102.163). {_src(TDI_LAW)}")],
  contact=f"Texas Department of Insurance Help Line: 800-252-3439 (weekdays 8 a.m. to 5 p.m. Central). Complaints: tdi.texas.gov/consumer/get-help-with-an-insurance-complaint.html. Report contractor deductible violations to the Attorney General at 800-621-0508. {_src(TDI_PAY, TDI_LAW)}",
  extra='<p>On the coast, wind and hail can be covered by TWIA rather than your homeowners policy: see <a href="/twia-roof-claim/">TWIA roof claims</a>. Texas insurers covered here: <a href="/germania-roof-claim/">Germania</a>, <a href="/state-farm-roof-claim/">State Farm</a>, <a href="/allstate-roof-claim/">Allstate</a>, <a href="/usaa-roof-claim/">USAA</a>, <a href="/farmers-roof-claim/">Farmers</a> and the <a href="/texas-fair-plan-roof-claim/">Texas FAIR Plan</a>.</p>'),
 dict(st="CO", n="Colorado", photo="home3", reg="Colorado Division of Insurance",
  rules=[("Deductible", f"A roofing contractor paid from an insurance claim can't advertise or promise to pay, waive or rebate any part of your deductible. If one does, the insurer doesn't have to consider that contractor's estimate (C.R.S. 6-22-105). {_src(_a('https://colorado.public.law/statutes/crs_6-22-105', 'C.R.S. 6-22-105'))}"),
         ("Your own estimate", f"Colorado requires insurers to consider an estimate from a licensed contractor or architect that you submit (C.R.S. 10-4-110.8(8)). {_src(_a('https://colorado.public.law/statutes/crs_10-4-110.8', 'C.R.S. 10-4-110.8'))}"),
         ("What the Division advises", f"Contact your insurer or agent as soon as you can; wind/hail deductibles are often a percentage such as 1%, 2% or 5%; ask for an itemized settlement and a written denial citing the policy language; don't rush to settle; and a public adjuster must be licensed by the Division. {_src(_a('https://doi.colorado.gov/news-releases-consumer-advisories/consumer-advisory-division-of-insurance-shares-tips-after', 'Colorado Division of Insurance, hail advisory'))}")],
  contact=f"Colorado Division of Insurance Consumer Services: 303-894-7490 or DORA_Insurance@state.co.us; complaints through doi.colorado.gov (File a Complaint). General line 800-930-3745. {_src(_a('https://doi.colorado.gov/news-releases-consumer-advisories/consumer-advisory-division-of-insurance-shares-tips-after', 'Colorado Division of Insurance, hail advisory'))}",
  extra='<p>Front Range cities see some of the most hail reports in the country. Insurers covered here: <a href="/state-farm-roof-claim/">State Farm</a>, <a href="/allstate-roof-claim/">Allstate</a>, <a href="/usaa-roof-claim/">USAA</a>, <a href="/american-family-roof-claim/">American Family</a> and <a href="/farmers-roof-claim/">Farmers</a>.</p>'),
 dict(st="NE", n="Nebraska", photo="home1", reg="Nebraska Department of Insurance",
  rules=[("What hail size damages a roof", f"The Department says hail generally must be about 1 1/4 inches (half-dollar size) to damage heavy composite or wood shake shingles; lightweight composite may show damage from 1-inch hail. Hail damage shows as a random pattern of strikes, and granules at downspouts alone don't prove damage. {_src(_a('https://doi.nebraska.gov/node/2267', 'Nebraska Department of Insurance, hail damage'))}"),
         ("Repair deadline", f"With replacement coverage, repairs usually have to be made within 180 days, though your policy sets the actual limit. {_src(_a('https://doi.nebraska.gov/node/2267', 'Nebraska Department of Insurance, hail damage'))}"),
         ("Deductible rebates", f"Under Nebraska's Insured Homeowners Protection Act it's illegal for contractors to give back any part of your deductible as a rebate, contractors must notify the insurer within 5 business days of signing, and a contract that breaks the rules is void. {_src(_a('https://doi.nebraska.gov/node/2206', 'Nebraska Department of Insurance, Insured Homeowners Protection Act'))}")],
  contact=f"Nebraska Department of Insurance: (402) 471-2201; complaint hotline 877-564-7323 (in-state); file online at doi.nebraska.gov/consumer/file-complaint. The Department reviews whether the company followed Nebraska law but can't decide questions of fact like whether hail caused the damage. {_src(_a('https://doi.nebraska.gov/node/2267', 'Nebraska Department of Insurance, hail damage'))}",
  extra='<p>Farm Bureau policyholders: see <a href="/farm-bureau-financial-services-roof-claim/">Farm Bureau Financial Services roof claims</a> for its roof payment schedule. Also <a href="/state-farm-roof-claim/">State Farm</a>, <a href="/american-family-roof-claim/">American Family</a> and <a href="/allstate-roof-claim/">Allstate</a>.</p>'),
 dict(st="KS", n="Kansas", photo="home4", reg="Kansas Insurance Department",
  rules=[("Registered roofers", f"Roofers in Kansas register with the Attorney General and need at least $500,000 of liability insurance; a roofer not in good standing must stop soliciting new jobs (K.S.A. 50-6,125). Check a roofer's status in the AG's roofing registration directory. {_src(_a('https://ksrevisor.gov/statutes/chapters/ch50/050_006_0125.html', 'K.S.A. 50-6,125'), _a('https://www.ag.ks.gov/divisions/civil/licensing-inspections/roofing-registration/roofing-faqs-for-consumers', 'Kansas Attorney General, roofing FAQs'))}"),
         ("Before you hire", f"The AG suggests at least three written estimates, checking complaint records, confirming the permit with your local building department, and a written contract; be wary if a contractor asks you to pull the permit yourself. {_src(_a('https://www.ag.ks.gov/divisions/civil/licensing-inspections/roofing-registration/roofing-faqs-for-consumers', 'Kansas Attorney General, roofing FAQs'))}"),
         ("Complaint process", f"Call or email the Department, submit a written complaint, and it reviews and contacts the parties; if Kansas insurance law was broken it requests corrective action. {_src(_a('https://insurance.ks.gov/documents/department/publications/how-to-file-a-complaint-storms.pdf', 'Kansas Insurance Department, how to file a complaint'))}")],
  contact=f"Kansas Insurance Department Consumer Hotline: 1-800-432-2484 (in Kansas), 785-296-3071 out of state; kid.webcomplaints@ks.gov; insurance.kansas.gov/complaint. {_src(_a('https://insurance.ks.gov/documents/department/publications/how-to-file-a-complaint-storms.pdf', 'Kansas Insurance Department, how to file a complaint'))}",
  extra='<p>Insurers covered here: <a href="/farm-bureau-financial-services-roof-claim/">Farm Bureau Financial Services</a>, <a href="/state-farm-roof-claim/">State Farm</a>, <a href="/american-family-roof-claim/">American Family</a>, <a href="/shelter-roof-claim/">Shelter</a> and <a href="/allstate-roof-claim/">Allstate</a>.</p>'),
 dict(st="OK", n="Oklahoma", photo="home2", reg="Oklahoma Insurance Department",
  rules=[("Cancel after a denial", f"For a roofing contract paid from an insurance claim, you can cancel within 72 hours after the insurer tells you in writing that all or part of the claim is denied, by written notice to the contractor's address in the contract (59 O.S. 1151.21). {_src(_a('https://oklahoma.gov/content/dam/ok/en/cib/documents/your-industry/roofing-industry/title_59_roofing_contractor_registration_act.pdf', 'Oklahoma Roofing Contractor Registration Act'))}"),
         ("Registered roofers", f"Roofing contractors must register every year with the Construction Industries Board, and commercial roofers need a commercial endorsement. {_src(_a('https://oklahoma.gov/content/dam/ok/en/cib/documents/your-industry/roofing-industry/title_59_roofing_contractor_registration_act.pdf', 'Oklahoma Roofing Contractor Registration Act'))}"),
         ("Help paying for a stronger roof", 'Oklahoma\'s Strengthen Oklahoma Homes grant pays up to $10,000 toward a FORTIFIED roof with the hail supplement. See <a href="/roof-replacement-help-oklahoma/">roof replacement help in Oklahoma</a>.')],
  contact=f"Oklahoma Insurance Department: 800-522-0071 (OKC 405-521-2828, Tulsa 918-295-3700), weekdays 8 a.m. to 5 p.m.; complaints at oid.ok.gov/consumers/file-an-online-complaint. The Department also runs an Eagle Mediation Program for disputes. {_src(_a('https://www.oid.ok.gov/severe-weather-damage/', 'Oklahoma Insurance Department, severe weather'))}",
  extra='<p>Insurers covered here: <a href="/state-farm-roof-claim/">State Farm</a>, <a href="/allstate-roof-claim/">Allstate</a>, <a href="/farmers-roof-claim/">Farmers</a>, <a href="/shelter-roof-claim/">Shelter</a> and <a href="/usaa-roof-claim/">USAA</a>.</p>'),
 dict(st="MN", n="Minnesota", photo="home5", reg="Minnesota Department of Commerce",
  rules=[("Cancel after a denial", f"If a residential contract will be paid from an insurance claim, you can cancel within 72 hours after you're notified that the insurer denied the claim, and the contractor must return payments within ten days, except for emergency work (Minn. Stat. 326B.811). {_src(_a('https://www.revisor.mn.gov/statutes/?id=326B.811', 'Minn. Stat. 326B.811'))}"),
         ("Replacement cost holdback", f"Commerce's claims guide says the time to collect held-back replacement cost can range from 6 months to one year depending on law and policy, and to check whether your policy pays actual cash value on the roof but replacement cost on the rest of the house. {_src(_a('https://mn.gov/commerce-stat/insurance/2026_mn-post-disaster-claims-guide_FINAL.pdf', 'Minnesota Commerce, post-disaster claims guide 2026'))}"),
         ("Licensed contractors", f"Commerce says to check that a contractor is licensed or registered; with an unlicensed one you lose access to the Contractor's Recovery Fund. {_src(_a('https://mn.gov/commerce-stat/insurance/2026_mn-post-disaster-claims-guide_FINAL.pdf', 'Minnesota Commerce, post-disaster claims guide 2026'))}")],
  contact=f"Minnesota Commerce Consumer Services Center: 651-539-1600 or 800-657-3602 (greater Minnesota); consumer.protection@state.mn.us; mn.gov/commerce. {_src(_a('https://mn.gov/commerce-stat/insurance/2026_mn-post-disaster-claims-guide_FINAL.pdf', 'Minnesota Commerce, post-disaster claims guide 2026'))}",
  extra='<p>Minnesota also has ice-dam season after hail season: see <a href="/ice-dams/">ice dams</a>. Insurers covered here: <a href="/state-farm-roof-claim/">State Farm</a>, <a href="/american-family-roof-claim/">American Family</a>, <a href="/farm-bureau-financial-services-roof-claim/">Farm Bureau Financial Services</a> and <a href="/allstate-roof-claim/">Allstate</a>.</p>'),
 dict(st="SD", n="South Dakota", photo="home3", reg="South Dakota Division of Insurance",
  rules=[("Cancel after a denial", f"You can cancel a contract within 72 hours after signing it or after being told the insurer denied coverage in whole or in part, by written notice to the contractor; payments come back within ten days, minus a documented restocking fee and emergency repair costs (SDCL 37-24-51). {_src(_a('https://law.counselstack.com/statute/sd/37-24-51', 'SDCL 37-24-51'))}"),
         ("Insurer response time", f"Insurance companies must respond to all claim communications within 30 days. That doesn't oblige them to pay within 30 days, but most claims are paid in that time. {_src(_a('https://dlr.sd.gov/insurance/general_guidance/claims_process.aspx', 'South Dakota Division of Insurance, claims process'))}"),
         ("Don't rush a settlement", f"The Division says file promptly (your policy may set a notice deadline), get a written denial with the policy language, and don't make permanent repairs before contacting your insurer. {_src(_a('https://dlr.sd.gov/insurance/general_guidance/claims_process.aspx', 'South Dakota Division of Insurance, claims process'))}")],
  contact=f"South Dakota Division of Insurance: 605-773-3563, sdinsurance@state.sd.us; complaint form at dlr.sd.gov/insurance/doi_complaint.aspx. {_src(_a('https://dlr.sd.gov/insurance/general_guidance/claims_process.aspx', 'South Dakota Division of Insurance, claims process'))}",
  extra='<p>Rapid City sees far more hail reports than anywhere else in the state in our data. Insurers covered here: <a href="/farm-bureau-financial-services-roof-claim/">Farm Bureau Financial Services</a>, <a href="/state-farm-roof-claim/">State Farm</a> and <a href="/american-family-roof-claim/">American Family</a>.</p>'),
 dict(st="IA", n="Iowa", photo="home4", reg="Iowa Insurance Division",
  rules=[("Deductible rebates", f"A residential contractor can't advertise or promise to rebate any insurance deductible (Iowa Code 103A.71(2)). {_src(_a('https://law.justia.com/codes/iowa/2014/title-iii/subtitle-6/chapter-103a/section-103a.71', 'Iowa Code 103A.71'))}"),
         ("Contractors as adjusters", f"A contractor can't represent or negotiate for you on a roof or exterior insurance claim, and a contract that breaks these rules is void (Iowa Code 103A.71(3), (5)). {_src(_a('https://law.justia.com/codes/iowa/2014/title-iii/subtitle-6/chapter-103a/section-103a.71', 'Iowa Code 103A.71'))}"),
         ("The Division's tips", f"Get at least three written estimates for the same work, a written contract with dates and prices, be careful with an assignment of benefits, don't pay in full upfront or for materials before they're on site, and ask for ID and proof of liability and workers' comp insurance. {_src(_a('https://iid.iowa.gov/ten-post-disaster-tips', 'Iowa Insurance Division, 10 post-disaster tips'))}")],
  contact=f"Iowa Insurance Division: 515-654-6600; complaints at iid.iowa.gov/consumers/filing-complaints. {_src(_a('https://iid.iowa.gov/ten-post-disaster-tips', 'Iowa Insurance Division, 10 post-disaster tips'))}",
  extra='<p>Insurers covered here: <a href="/farm-bureau-financial-services-roof-claim/">Farm Bureau Financial Services</a>, <a href="/state-farm-roof-claim/">State Farm</a>, <a href="/american-family-roof-claim/">American Family</a> and <a href="/nationwide-roof-claim/">Nationwide</a>.</p>'),
 dict(st="MO", n="Missouri", photo="home1", reg="Missouri Department of Commerce and Insurance",
  rules=[("Cancel after a denial", f"If the insurer says in writing that all or part of the claim isn't covered, you can cancel the contract before midnight on the fifth business day, and the contractor must return payments within ten days except for emergency work you approved (RSMo 407.725). {_src(_a('https://revisor.mo.gov/main/OneSection.aspx?section=407.725', 'RSMo 407.725'))}"),
         ("Deductibles and adjusting", f"Contractors can't advertise or promise to pay or rebate your deductible, and can't represent or negotiate your roof claim (RSMo 407.725). {_src(_a('https://revisor.mo.gov/main/OneSection.aspx?section=407.725', 'RSMo 407.725'))}"),
         ("Compare insurers' roof terms", 'Missouri publishes each insurer\'s roof deductibles and settlement rules. Examples on this site: <a href="/state-farm-roof-claim/">State Farm</a>, <a href="/allstate-roof-claim/">Allstate</a>, <a href="/shelter-roof-claim/">Shelter</a> and <a href="/country-financial-roof-claim/">COUNTRY Financial</a>.')],
  contact=f"Missouri Insurance Consumer Hotline: 800-726-7390; DCI's consumer affairs staff can help with severe-weather claims, and complaints can be filed online. {_src(_a('https://insurance.mo.gov/consumers/weather', 'Missouri DCI, severe weather'))}",
  extra='<p>St. Louis and Kansas City suburbs lead the state in our hail counts. See also <a href="/roofers/st-louis-mo/">roofers in St. Louis</a>.</p>'),
 dict(st="IL", n="Illinois", photo="home5", reg="Illinois Department of Insurance",
  rules=[("Cancel after a denial", f"After a catastrophe such as a hailstorm damaging more than one home, you can cancel a roofing contract within five business days if your insurer says all or part of the claim isn't covered; the contractor must return all payments. The clause has to be in the contract in bold type. {_src(_a('https://idfpr.illinois.gov/content/dam/soi/en/web/idfpr/forms/brochures/rooferbrochure.pdf', 'IDFPR, hiring a roofer'))}"),
         ("Licensed roofers only", f"Illinois roofers are licensed by IDFPR; the license number (104-XXXXXX) must be on contracts and bids. Limited licenses cover homes and buildings of up to eight units. Contractors can't promise to pay your deductible or represent you on the claim. {_src(_a('https://idfpr.illinois.gov/content/dam/soi/en/web/idfpr/forms/brochures/rooferbrochure.pdf', 'IDFPR, hiring a roofer'))}"),
         ("Before repairs", f"IDOI says to contact your insurer as soon as possible, photograph before repairs, make temporary repairs and keep receipts, get your adjuster's agreement before contracting for repairs, and verify a public adjuster's license. {_src(_a('https://idoi.illinois.gov/consumers/disasters.html', 'Illinois Department of Insurance, disasters'))}")],
  contact=f"Illinois Department of Insurance: Chicago (312) 814-2420, Springfield (217) 782-4515; Insurance Hotline 1-800-444-3338; complaints at idoi.illinois.gov/consumers/file-a-complaint.html. Verify a roofer's license at idfpr.illinois.gov or 1-800-560-6420. {_src(_a('https://idoi.illinois.gov/consumers/disasters.html', 'Illinois Department of Insurance, disasters'), _a('https://idfpr.illinois.gov/content/dam/soi/en/web/idfpr/forms/brochures/rooferbrochure.pdf', 'IDFPR, hiring a roofer'))}",
  extra='<p>Insurers covered here: <a href="/state-farm-roof-claim/">State Farm</a>, <a href="/allstate-roof-claim/">Allstate</a>, <a href="/country-financial-roof-claim/">COUNTRY Financial</a>, <a href="/cincinnati-roof-claim/">Cincinnati</a> and <a href="/erie-roof-claim/">Erie</a>.</p>'),
]

def hail_path(st):
    return "/hail-damage-roof-claim-" + {d["st"]: d["n"] for d in HAIL_STATES}[st].lower().replace(" ", "-") + "/"

def _hail_tuple(d):
    s = d["n"]; st = d["st"]; path = hail_path(st)
    title = f"Hail Damage Roof Claim in {s}: Laws, Deadlines & Help | Bedrock Roof"
    h1 = f"Hail damage roof claims in {s}: your rights, deadlines and who to call"
    desc = f"How hail roof claims work in {s}: state contractor and claim rules with sources, the {d['reg']} complaint line, and NOAA hail counts for {s} cities."
    intro = f"Hail hit your roof in {s}? Here's what {s} law and the {d['reg']} say, how much hail the state really gets, and the steps that protect your claim."
    rows = "".join(f"<tr><td>{h}</td><td>{x}</td></tr>" for h, x in d["rules"])
    body = (f'<div class="callout quick"><b>Quick answer:</b> Report hail damage to your insurer promptly and get a written roofer\'s estimate to compare with the adjuster\'s. '
            f'{d["rules"][0][1].split("<span")[0].strip()} Questions or a stalled claim: the {d["reg"]}.</div>\n'
            f"<h2>How much hail {s} gets</h2>\nHAILSTATS_{st}\n"
            f"<h2>{s} rules that matter on a hail claim</h2><table><thead><tr><th>Topic</th><th>What {s} says</th></tr></thead><tbody>{rows}</tbody></table>\n"
            f"<h2>Hail claim steps that hold up</h2><ol><li><b>Write down the storm date</b> and save a local weather report or alert. The date of loss matters for deadlines.</li>"
            f"<li><b>Photograph from the ground:</b> dented gutters, downspouts, vents, AC fins, siding and car hoods, plus every roof slope. Don't climb on a wet or damaged roof.</li>"
            f"<li><b>Stop leaks</b> with a tarp if water is getting in, and keep the receipt.</li>"
            f"<li><b>Get a roofer's written inspection</b> with photos of hail hits on the shingles themselves (bruises, cracked mats, lost granules in a random pattern).</li>"
            f"<li><b>Check your deductible</b>. Many hail-state policies use a percentage wind/hail deductible; if the repair costs less, a claim may not be worth it.</li>"
            f"<li><b>Be there for the adjuster</b>, ideally with your roofer, and compare the two estimates line by line.</li>"
            f"<li><b>Get any denial in writing</b> with the policy language, then appeal, reinspect, or contact the regulator below.</li></ol>\n"
            f"<h2>Who to call in {s}</h2><p>{d['contact']}</p>\n{d['extra']}\n"
            f'<h2>More help</h2><p>See <a href="/hail-damage-roof/">what roof hail damage looks like</a>, <a href="/roof-insurance-claim/">how a roof claim works</a>, <a href="/roof-claim-denied/">what to do if it\'s denied</a>, <a href="/impact-resistant-shingles/">Class 4 impact-resistant shingles</a>, and <a href="/roofers/{s.lower().replace(" ", "-")}/">roofers in {s}</a>. '
            f'For a free inspection and written estimate from an independent local roofer, <a href="#quote">request a quote</a> and note the storm date.</p>\n'
            f'<p class="small">Laws and contacts are summarized from the sources linked on this page and can change; this isn\'t legal advice. Bedrock Roof is a free referral service, not a roofer, insurer or public adjuster.</p>')
    faqs = [(f"Who do I complain to about a hail claim in {s}?", d["contact"].split("<span")[0].strip()),
            (f"Can a roofer pay my deductible in {s}?", "No. " + next((x.split("<span")[0].strip() for h, x in d["rules"] if "educt" in h or "educt" in x), "Your policy makes the deductible your share of the repair. A roofer who offers to cover it is a red flag; see <a href=\"/roofing-scams/\">roofing scams</a>.")),
            (f"How do I know if hail damaged my roof in {s}?", "Look for fresh dents on gutters, vents and downspouts, random bruises or cracks on shingles, and granules missing in spots. A roofer's inspection with photos is the reliable check.")]
    blurb = f"State rules, complaint contacts and NOAA hail counts for hail roof claims in {s}."
    return (path, title, h1, desc, intro, body, f"Hail claims in {s}", d["photo"], faqs, blurb, ["/hail-damage-roof/", "/roof-insurance-claim/", "/impact-resistant-shingles/", "/roof-claim-denied/"])

G12H = [_hail_tuple(d) for d in HAIL_STATES]
HAIL_CLAIM_STATES = {d["st"] for d in HAIL_STATES}
