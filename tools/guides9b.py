"""Round 3 (added 2026-12-02): Florida 4-point and roof-age law, help paying for a roof, roof checks when buying a home.
Facts read from the cited official pages on 2026-12-02."""

def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

def _src(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"

FL_CFO = _a("https://www.myfloridacfo.com/docs-sf/insurance-consumer-advocate-libraries/ica-documents/four-point-inspection-guide.pdf", "Florida Insurance Consumer Advocate, four-point inspection guide")
FL_STAT = _a("https://m.flsenate.gov/Statutes/627.7011", "Florida Statutes s. 627.7011 (2026)")
FL_NOTICE = _a("https://m.flsenate.gov/statutes/627.4133", "Florida Statutes s. 627.4133 (2026)")
FL_DED = _a("https://m.flsenate.gov/statutes/627.701", "Florida Statutes s. 627.701(10) (2026)")
FL_25 = _a("https://m.flsenate.gov/statutes/553.844", "Florida Statutes s. 553.844(5) (2026)")
FL_HELP = _a("https://www.myfloridacfo.com/Division/Consumers/contactus.htm", "Florida Department of Financial Services")
CITIZENS = _a("https://www.citizensfla.com/inspections", "Citizens Property Insurance, inspections")
USDA = _a("https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-repair-loans-grants", "USDA Rural Development, home repair loans and grants")
CIT_RUL = _a("https://www.citizensfla.com/-/20260701-automatic-roof-age-retrieval-for-new-business", "Citizens, automatic roof age retrieval (July 2026)")
SB808 = _a("https://flsenate.gov/Session/Bill/2026/808/ByVersion", "Florida Senate, SB 808 (2026)")
CLAIM_1Y = _a("https://www.flsenate.gov/Laws/Statutes/2025/627.70132", "Florida Statutes s. 627.70132")
NW_ROOF = _a("https://www.nerdwallet.com/home-ownership/home-improvement/learn/roof-replacement-cost", "NerdWallet, citing Angi data")

G9B = [
("/four-point-inspection/", "Florida 4-Point Inspection: Roof Requirements | Bedrock Roof", "Florida four-point inspection: what it means for your roof",
 "What a Florida 4-point inspection covers, who can do it, what it costs, how insurers judge roof age and remaining life, and what to do if your roof fails.",
 "Buying or insuring an older Florida home? The four-point inspection decides a lot, and the roof is usually the part that matters most.",
 f"""<div class="callout quick"><b>Quick answer:</b> A four-point inspection checks a home's <b>roof, electrical, plumbing and HVAC</b>, and Florida insurers commonly require it when writing or renewing policies on older homes. It must be signed by a Florida-licensed professional, typically costs about $100 to $300 on its own, and for older roofs an insurer may require proof of at least <b>five years of remaining useful life</b>. {_src(FL_CFO)}</div>
<h2>What's inspected</h2>
<ul><li><b>Roof:</b> covering type, age, condition, signs of leaks or damage, and remaining useful life.</li>
<li><b>Electrical:</b> panel type and condition, wiring.</li>
<li><b>Plumbing:</b> pipe materials, water heater, leaks.</li>
<li><b>HVAC:</b> system age and condition.</li></ul>
<p>The form must be completed and signed by a verifiable Florida-licensed professional such as a home inspector or a general, residential or building contractor, and insurers often want it dated within about 30 days of the application. {_src(FL_CFO)}</p>
<h2>Roof age rules</h2>
<ul><li>The state guide says an insurer may require documentation of at least five years of remaining life for shingle roofs older than 15 years or tile and metal roofs older than 20 years. {_src(FL_CFO)}</li>
<li>Citizens requires a four-point inspection for applications on properties more than 20 years old, and requires proof of at least five years of remaining life on soft roofs (like shingle) older than 25 years or hard roofs (tile, slate, clay, concrete, metal) older than 50 years. {_src(CITIZENS)}</li>
<li>State law limits refusals based on roof age alone. See <a href="/florida-roof-age-insurance-law/">Florida's roof age insurance law</a>.</li></ul>
<h2>If the roof doesn't pass</h2>
<ol><li>Ask what failed: active leaks, damage, or simply age.</li>
<li>Get a roofer to repair specific issues and document them; a re-inspection may pass.</li>
<li>If remaining life is under five years, you may need a replacement before a policy is written. Citizens requires proof of full replacement in that case. {_src(CITIZENS)}</li>
<li>After a new roof, a <a href="/wind-mitigation-inspection/">wind mitigation inspection</a> can lower premiums.</li></ol>
<h2>Buying a Florida home</h2>
<p>Order the four-point early in your inspection period so you can negotiate a credit or repair if the roof is near the end of its life. See <a href="/roof-inspection-before-buying/">roof inspection before buying</a>.</p>
<h2>Get a roof inspection or quote</h2>
<p><a href="#quote">Request a free roof inspection</a> through Bedrock Roof. A roofer can tell you whether repairs or a replacement make sense before the insurer decides.</p>""",
 "Four-point inspection", "home5",
 [("What is a 4-point inspection in Florida?", "An inspection of the roof, electrical, plumbing and HVAC that Florida insurers commonly require when writing or renewing policies on older homes."),
  ("How much does a 4-point inspection cost?", "Florida's insurance consumer advocate says standalone inspections typically range from $100 to $300."),
  ("What roof age fails a 4-point inspection?", "Age alone isn't a pass or fail, but insurers may require proof of at least five years of remaining life on older roofs. Thresholds vary by insurer."),
  ("Who can do a 4-point inspection?", "A Florida-licensed professional, such as a home inspector or a general, residential or building contractor.")],
 "Roof, electrical, plumbing, HVAC and roof-age rules.",
 ["/florida-roof-age-insurance-law/", "/wind-mitigation-inspection/", "/old-roof-insurance/", "/roof-inspection-before-buying/"]),

("/florida-roof-age-insurance-law/", "Florida 15-Year Roof Law: Insurance and Roof Age | Bedrock Roof", "Florida's roof age insurance law explained",
 "Florida law bars insurers from refusing or non-renewing homes solely for roofs under 15 years old, and protects older roofs with 5+ years of life left.",
 "Florida limits when insurers can turn you down over roof age. Here's what the law says and how to use it.",
 f"""<div class="callout quick"><b>Quick answer:</b> Under Florida Statutes s. 627.7011, an insurer may not refuse to issue or renew a homeowners policy <b>solely because of roof age</b> if the roof is <b>less than 15 years old</b>. For roofs 15 years or older, the insurer must allow an inspection by an authorized inspector (at the homeowner's expense) before requiring replacement, and may not refuse or non-renew solely for age if the inspection shows <b>5 or more years of useful life remaining</b>. It applies to policies issued or renewed on or after July 1, 2022. {_src(FL_STAT)}</div>
<h2>What the law covers</h2>
<ul><li><b>Under 15 years:</b> roof age alone isn't a lawful reason to refuse or non-renew.</li>
<li><b>15 years or older:</b> you can get an inspection; 5+ years of remaining life protects you from an age-only refusal.</li>
<li><b>Who can inspect:</b> licensed home inspectors, certified building code inspectors, licensed general, building, residential or roofing contractors, licensed engineers or architects, or others the insurer recognizes.</li>
<li><b>How age is counted:</b> from the last date 100% of the roof surface was built or replaced to the code in force then. If the roof was replaced in stages, the clock starts with the first of the partial jobs that together covered all of it.</li></ul>
<p>{_src(FL_STAT)}</p>
<h2 id="by-age">Your roof's age, and what it means</h2>
<table><thead><tr><th>Roof age</th><th>What state law says</th><th>What Citizens asks for</th></tr></thead><tbody>
<tr><td>Under 15 years</td><td>No refusal or non-renewal for age alone</td><td>No remaining-life proof for age</td></tr>
<tr><td>15 to 25 years</td><td>You can get an inspection; 5 or more years of life left blocks an age-only refusal</td><td>No remaining-life proof for age</td></tr>
<tr><td>Over 25 years, shingle or other soft roof</td><td>Same inspection right</td><td>Proof of at least 5 years of life left, or a full replacement</td></tr>
<tr><td>Over 50 years, tile, slate, concrete or metal</td><td>Same inspection right</td><td>Proof of at least 5 years of life left, or a full replacement</td></tr></tbody></table>
<p>Citizens is the state-backed insurer; private companies set their own cutoffs within the law. Any insurer can still act on damage or poor condition. Citizens also requires a four-point inspection on homes more than 20 years old. {_src(FL_STAT, CITIZENS)}</p>
<h2 id="2026">Did the law change in 2026?</h2>
<p>No. A 2026 bill, SB 808, and its House twin, HB 815, would have barred insurers from refusing a home only because its roof was past a set age, and would have let more kinds of roof specialists do the inspection. Both died in committee on March 13, 2026, so the 15-year rule above still stands. {_src(SB808)}</p>
<h2 id="prove-age">How to prove how old your roof is</h2>
<ol><li><b>Search the permit record.</b> Look up your address on your city or county building portal and find the roof permit that was closed with a final inspection. Older records may need a public records request.</li>
<li><b>Check what the insurer already has.</b> Since July 2026, Citizens' system can pull the year of the last roof update from a data service when an agent starts a new application. If that year is wrong, the agent can correct it, but has to send proof. {_src(CIT_RUL)}</li>
<li><b>Keep the paid contract and final permit.</b> A listing that says "newer roof" proves nothing.</li></ol>
<p>A partial repair does not restart the clock. If one slope was replaced after a storm and the rest was not, the roof's age still runs from the last time all of it was done.</p>
<h2>What it doesn't do</h2>
<p>Insurers can still decline or non-renew for other lawful reasons or underwriting criteria, such as damage, leaks or poor condition. {_src(FL_STAT)} Some insurers also use roof age in pricing or in how they pay roof claims. See <a href="/old-roof-insurance/">older roofs and insurance</a> and <a href="/recoverable-depreciation/">ACV vs. replacement cost</a>.</p>
<h2 id="notice">How much warning you get: 120 days</h2>
<p>An insurer that won't renew a Florida home policy has to tell you in writing at least <b>120 days</b> ahead and give the reason. The renewal price has to arrive at least 45 days ahead. If a declared hurricane damaged the house, the insurer generally can't drop you until <b>90 days after the repairs are done</b>, with exceptions such as not paying the premium or dragging out the repairs. {_src(FL_NOTICE)}</p>
<h2>If your insurer says your roof is too old</h2>
<ol><li>Check the roof's actual age (permit records help).</li>
<li>Ask for a written reason.</li>
<li>Get an inspection from an authorized inspector showing remaining life.</li>
<li>If the roof truly needs replacement, get quotes and keep the permit and product approvals for your insurer. See <a href="/four-point-inspection/">four-point inspection</a>.</li>
<li>Call the state insurance helpline at 1-877-693-5236, weekdays 8 AM to 5 PM Eastern, if you believe the law isn't being followed. {_src(FL_HELP)}</li></ol>
<h2 id="roof-deductible">The separate roof deductible: read this before you sign it</h2>
<p>State law lets insurers offer a policy with its own, larger deductible for roof claims. It can be no more than <b>2% of your dwelling coverage or 50% of the cost to replace the roof, whichever is less</b>. The policy has to cost less in return, and you can turn it down by signing a form.</p>
<table><thead><tr><th>Example home</th><th>2% of dwelling coverage</th><th>50% of a new roof</th><th>Most the roof deductible can be</th></tr></thead><tbody>
<tr><td style="overflow-wrap:normal">$400,000 coverage, $30,000 roof</td><td style="overflow-wrap:normal">$8,000</td><td style="overflow-wrap:normal">$15,000</td><td style="overflow-wrap:normal">$8,000</td></tr>
<tr><td style="overflow-wrap:normal">$700,000 coverage, $24,000 roof</td><td style="overflow-wrap:normal">$14,000</td><td style="overflow-wrap:normal">$12,000</td><td style="overflow-wrap:normal">$12,000</td></tr></tbody></table>
<p>It does not apply to a hurricane loss, a total loss, a tree or other object that punches through the roof deck, or damage that needs less than half the roof repaired. When it does apply, the insurer can hold back the depreciation on the roof until you prove you paid the deductible. The home values above are examples. {_src(FL_DED, FL_STAT)}</p>
<h2 id="25-percent">Do you have to replace the whole roof if 25% is damaged?</h2>
<p>Not if the roof was built or replaced to the 2007 Florida Building Code or later. In that case only the part being repaired has to meet today's code, and a city or county can't override that. An older roof doesn't get this exception, which is one more reason to find your last roof permit. {_src(FL_25)}</p>
<h2 id="solar">Putting solar on an older Florida roof</h2>
<p>An insurance deadline can arrive long before solar panels wear out. If your shingle roof is past 15 years, settle the roof question first, because taking the array down for a forced replacement is a separate bill. See <a href="/replace-roof-before-solar/">roof before solar</a>.</p>
<h2 id="claims">Storm damage on an older roof: one year to report it</h2>
<p>Florida gives you one year from the date of loss to report a new or reopened property claim, and 18 months for a supplemental claim. For a hurricane, the date of loss is the day it made landfall. After that the claim is barred, so have an older roof checked soon after any big storm. {_src(CLAIM_1Y)}</p>
<h2>Get a roof inspection</h2>
<p><a href="#quote">Request a free roof inspection</a> through Bedrock Roof. This page is general information, not legal advice.</p>""",
 "Florida roof age law", "home5",
 [("Can Florida insurers drop me because my roof is old?", "Not solely for age if the roof is under 15 years old. For older roofs, an inspection showing 5+ years of remaining life prevents an age-only refusal."),
  ("What is the Florida 15-year roof law?", "Florida Statutes s. 627.7011 bars insurers from refusing or non-renewing homeowners policies solely because a roof is under 15 years old."),
  ("How much notice must a Florida insurer give before non-renewing?", "At least 120 days, in writing, with the reason. After damage from a declared hurricane, the insurer generally can't drop the policy until 90 days after repairs are finished."),
  ("Can I refuse a roof deductible in Florida?", "Yes. The insurer has to let you reject it by signing a form, both when the policy starts and if it is added at renewal. If you keep it, it can't be more than 2% of your dwelling coverage or half the cost of a new roof, whichever is less."),
  ("What is Florida's 25% roof rule?", "If 25% or more of a roof is being repaired and the roof was built to the 2007 Florida Building Code or later, only the repaired part must meet the current code. Roofs older than that don't get the exception."),
  ("Who pays for the roof inspection?", "Under the law, the inspection for roofs 15 years or older is at the homeowner's expense."),
  ("Did Florida change the roof age law in 2026?", "No. SB 808 and HB 815 would have widened the protection, but both died in committee on March 13, 2026. The 15-year rule in s. 627.7011 still applies."),
  ("Does replacing part of my roof reset its age?", "Not by itself. The law counts from the last date 100% of the roof surface was built or replaced to code, or from the start of partial jobs that together replaced all of it."),
  ("How old can a roof be for Citizens Insurance?", "Citizens asks for proof of at least five years of remaining life on shingle and other soft roofs over 25 years old and on tile, slate, concrete or metal roofs over 50."),
  ("Can insurers still refuse for roof condition?", "Yes. The law addresses age alone; insurers can still act on damage, leaks or other underwriting reasons.")],
 "Under 15 years, 5 years of life left, and inspections.",
 ["/four-point-inspection/", "/old-roof-insurance/", "/wind-mitigation-inspection/", "/hurricane-roof-preparation/"]),

("/roof-repair-assistance/", "Help Paying for a New Roof: Grants and Loans | Bedrock Roof", "Help paying for a roof: grants, loans and programs",
 "Ways to get help paying for roof repair or replacement: USDA home repair loans and grants for rural seniors, local programs, insurance, and financing.",
 "Can't afford a new roof right now? These programs and options can help, especially for seniors and lower-income homeowners.",
 f"""<div class="callout quick"><b>Quick answer:</b> The best-known federal option is USDA Rural Development's home repair program: in eligible rural areas, very-low-income homeowners can get <b>loans up to $40,000 at a fixed 1% rate over 20 years</b>, and those <b>62 or older</b> can get <b>grants up to $10,000</b> (combined up to $50,000). Beyond that, look at state and city housing programs, nonprofit repair programs, insurance if a storm caused the damage, and contractor or lender financing. {_src(USDA)}</div>
<h2>USDA home repair loans and grants (Section 504)</h2>
<table><thead><tr><th></th><th>Details</th></tr></thead><tbody>
<tr><td>Maximum loan</td><td>$40,000, fixed 1% interest, repaid over 20 years</td></tr>
<tr><td>Maximum grant</td><td>$10,000 lifetime, for homeowners age 62+</td></tr>
<tr><td>Combined</td><td>Up to $50,000</td></tr>
<tr><td>Income</td><td>At or below county income limits (very low for grants)</td></tr>
<tr><td>Location</td><td>Eligible rural area, checked by address</td></tr>
<tr><td>Grant repayment</td><td>Must be repaid if the home is sold within three years</td></tr></tbody></table>
<p>{_src(USDA)} Contact your local USDA Rural Development office to apply.</p>
<h2>Other places to look</h2>
<ul><li><b>State and city housing agencies:</b> many run home repair or rehab programs for seniors, people with disabilities and lower-income owners. Search your state housing finance agency and city housing department.</li>
<li><b>Area agencies on aging:</b> can point seniors to local repair programs.</li>
<li><b>Nonprofits:</b> local Habitat for Humanity affiliates and other groups run critical home repair programs in many areas.</li>
<li><b>Veterans:</b> ask your state veterans agency about home repair help.</li>
<li><b>Disaster assistance:</b> after a declared disaster, FEMA and SBA disaster loans may help with uninsured roof damage.</li></ul>
<h2>Insurance</h2>
<p>If a storm caused the damage, your homeowners policy may pay minus the deductible. See <a href="/roof-insurance-claim/">filing a roof claim</a> and <a href="/roof-claim-vs-paying-out-of-pocket/">claim vs. paying yourself</a>.</p>
<h2>Financing</h2>
<p>Many roofers offer financing, and home equity loans or lines of credit usually have lower rates than unsecured loans. See <a href="/roof-financing/">roof financing options</a>.</p>
<h2>Keep the cost down</h2>
<ul><li>Repair rather than replace if the roof has life left. See <a href="/roof-repair-or-replace/">repair or replace</a>.</li>
<li>Get at least two quotes. Asphalt shingle replacement typically runs about $4 to $11 per square foot. {_src(NW_ROOF)}</li>
<li>Avoid anyone offering to "waive" your deductible. See <a href="/roofing-scams/">roofing scams</a>.</li></ul>
<h2>Get a free estimate</h2>
<p>Most programs ask for a contractor's estimate. <a href="#quote">Request a free inspection and quote</a> through Bedrock Roof.</p>""",
 "Help paying for a roof", "couple",
 [("Are there grants for a new roof?", "USDA Rural Development offers home repair grants up to $10,000 for very-low-income homeowners 62 and older in eligible rural areas. State, city and nonprofit programs also exist."),
  ("What is the USDA 504 home repair loan?", "A loan of up to $40,000 at a fixed 1% rate over 20 years for very-low-income homeowners in eligible rural areas, for repairs including roofs."),
  ("Can seniors get help replacing a roof?", "Yes. Besides USDA grants for those 62+, area agencies on aging and local nonprofits often run repair programs."),
  ("Does insurance pay for a new roof?", "It may if a covered event like a storm caused the damage; wear and age usually aren't covered.")],
 "USDA 504 loans and grants, local programs, financing.",
 ["/roof-financing/", "/roof-insurance-claim/", "/roof-repair-or-replace/", "/roof-repair-cost/"]),

("/roof-inspection-before-buying/", "Roof Inspection Before Buying a House: What to Check | Bedrock Roof", "Roof inspection before buying a house",
 "What to check about the roof before you buy a home: age, condition, permits, insurance, home inspector vs roofer, and how to negotiate a credit or repair.",
 "The roof is one of the most expensive surprises in a home purchase. Here's how to size it up before you close.",
 f"""<div class="callout quick"><b>Quick answer:</b> During your inspection period, find out the roof's <b>age</b> (permits and seller records), have it <b>inspected</b> (a home inspector gives an overview; a roofer can give a closer look and a repair or replacement quote), and check whether you can <b>insure</b> it. If the roof is near the end of its life, use a written quote to negotiate a price credit, repair or replacement before closing.</div>
<h2>Step 1: Find the roof's age</h2>
<ul><li>Ask the seller for invoices, warranty papers and the roofer's name.</li>
<li>Look up the reroof permit with the city or county.</li>
<li>Check the disclosure statement for leaks, repairs and claims.</li></ul>
<h2>Step 2: Inspect it</h2>
<table><thead><tr><th></th><th>Home inspector</th><th>Roofer</th></tr></thead><tbody>
<tr><td>Scope</td><td>Whole house; roof overview</td><td>Roof in depth</td></tr>
<tr><td>Access</td><td>May inspect from the ground or with a drone</td><td>Usually walks the roof when safe</td></tr>
<tr><td>Output</td><td>Report with concerns</td><td>Repair or replacement estimate</td></tr></tbody></table>
<p>For older roofs or any concerns in the home inspection, get a roofer's opinion with a written estimate. See <a href="/roof-inspection/">what happens during a roof inspection</a>.</p>
<h2>Step 3: Check insurability</h2>
<p>Call an insurance agent before your inspection period ends. Older roofs can mean higher premiums, limited coverage or a required inspection; in Florida, insurers commonly require a <a href="/four-point-inspection/">four-point inspection</a> on older homes. See <a href="/old-roof-insurance/">older roofs and insurance</a>.</p>
<h2>Red flags</h2>
<ul><li>Multiple layers of shingles. See <a href="/roof-overlay-vs-tear-off/">overlay vs. tear-off</a>.</li>
<li>Sagging, soft spots or stains in the attic. See <a href="/sagging-roof/">sagging roof</a>.</li>
<li>Fresh paint over ceiling stains. See <a href="/ceiling-water-stain/">ceiling water stains</a>.</li>
<li>Curling, missing or granule-bare shingles. See <a href="/signs-you-need-a-new-roof/">signs you need a new roof</a>.</li></ul>
<h2>Step 4: Negotiate</h2>
<ul><li><b>Price credit:</b> often simplest; you choose the roofer after closing.</li>
<li><b>Seller repair or replacement:</b> get the scope, permit and warranty transfer in writing.</li>
<li><b>Escrow holdback:</b> funds held at closing for work done after.</li></ul>
<p>Asphalt shingle replacement typically runs about $4 to $11 per square foot nationally. {_src(NW_ROOF)} See <a href="/roof-replacement-cost/">roof replacement cost</a>. Selling instead? See <a href="/selling-house-old-roof/">selling a house with an old roof</a>.</p>
<h2>Get a roofer's opinion</h2>
<p><a href="#quote">Request a free roof inspection and estimate</a> through Bedrock Roof.</p>""",
 "Roof inspection before buying", "home2",
 [("Should I get a roof inspection before buying a house?", "Yes, especially if the roof is over about 15 years old or the home inspection raises concerns. A roofer can give a repair or replacement estimate for negotiation."),
  ("Does a home inspector check the roof?", "Yes, but often as an overview, sometimes from the ground or with a drone. A roofer gives a closer look."),
  ("How do I find out how old a roof is?", "Ask the seller for invoices and warranties, check permit records, and review the disclosure statement."),
  ("Can I ask the seller to replace the roof?", "You can negotiate a credit, a seller replacement with permit and warranty transfer, or an escrow holdback.")],
 "Roof age, inspections, insurance and negotiating.",
 ["/roof-inspection/", "/selling-house-old-roof/", "/old-roof-insurance/", "/four-point-inspection/"]),
]
