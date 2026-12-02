"""Homeowner guides batch 6e (added 2026-12-02): contracts, deposits, hiring questions,
taxes, home value, selling with an old roof, chimney leaks and sagging roofs.
Every law, tax rule and number is quoted from a named source checked when written.
Where no reliable figure was found (chimney and sagging-roof repair costs), the page
describes cost drivers instead of giving a number."""

FTC = '<a href="https://consumer.ftc.gov/articles/buyers-remorse-ftcs-cooling-rule-may-help" rel="nofollow noopener">FTC</a>'
CSLB = '<a href="https://www.cslb.ca.gov/Consumers/Hire_A_Contractor/Contracts_And_Binding_Agreements.aspx" rel="nofollow noopener">California CSLB</a>'
TDI = '<a href="https://www.tdi.texas.gov/Consumer/storms/roofing-and-insurance-know-the-law.html" rel="nofollow noopener">Texas Department of Insurance</a>'
FL489 = '<a href="https://www.flsenate.gov/Laws/Statutes/2026/489.147" rel="nofollow noopener">Florida Statutes 489.147</a>'
MA142A = '<a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXX/Chapter142A/Section2" rel="nofollow noopener">Mass. General Laws ch. 142A, sec. 2</a>'
ANGIDEP = '<a href="https://angi.com/articles/what-reasonable-down-payment-contractor.htm" rel="nofollow noopener">Angi</a>'
IRSOBBB = '<a href="https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25C-25D-25E-30C-30D-45L-45W-and-179D-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-obbb" rel="nofollow noopener">IRS</a>'
IRSRENT = '<a href="https://www.irs.gov/help-resources/tools-faqs/faqs-for-individuals/frequently-asked-tax-questions-answers/sale-or-trade-of-business-depreciation-rentals/depreciation-recapture/depreciation-recapture-4" rel="nofollow noopener">IRS</a>'
IRS551 = '<a href="https://www.irs.gov/publications/p551" rel="nofollow noopener">IRS Publication 551</a>'
USC179 = '<a href="https://www.law.cornell.edu/uscode/text/26/179" rel="nofollow noopener">26 U.S.C. 179</a>'
PR179 = '<a href="https://professionalroofing.net/articles/article/5646" rel="nofollow noopener">Professional Roofing (NRCA)</a>'
NW179 = '<a href="https://www.nerdwallet.com/taxes/learn/section-179-deduction" rel="nofollow noopener">NerdWallet</a>'
IRS515 = '<a href="https://www.irs.gov/taxtopics/tc515" rel="nofollow noopener">IRS Topic 515</a>'
IRSCAS = '<a href="https://www.irs.gov/forms-pubs/casualty-loss-deduction-expanded-and-made-permanent" rel="nofollow noopener">IRS</a>'
JLC = '<a href="https://www.jlconline.com/cost-vs-value/2025/national/" rel="nofollow noopener">Journal of Light Construction, 2025 Cost vs Value Report</a>'
NAR = '<a href="https://www.nar.realtor/press-releases/top-remodeling-projects-for-homeowner-satisfaction-and-cost-recovery-revealed-in-nar-report" rel="nofollow noopener">National Association of Realtors, 2025 Remodeling Impact Report</a>'
FHA = '<a href="https://www.fha.com/fha_article?id=687" rel="nofollow noopener">FHA.com, quoting HUD Handbook 4000.1</a>'
VA = '<a href="https://www.benefits.va.gov/WARMS/docs/admin26/m26-07/M26_7_Ch12_MPRs_NEW.docx" rel="nofollow noopener">VA Lenders Handbook, ch. 12</a>'


def src(*links):
    return '<span class="src">Source: ' + ", ".join(links) + '.</span>'


G6E = [
# ------------------------------------------------------------------ 1. roofing contract
("/roofing-contract/", "What Should Be in a Roofing Contract? Checklist | Bedrock Roof", "What should be in a roofing contract?",
 "Roofing contract checklist: scope, materials by brand, decking price per sheet, permits, payments, change orders, lien waivers, warranties and cancel rights.",
 "Use this line-by-line checklist before you sign any roofing contract, so nothing important is left to a handshake.",
 f"""<div class="callout quick"><b>Quick answer:</b> A good roofing contract names the exact work (tear-off, underlayment, flashing, ventilation), the materials by brand and product line, a per-sheet price for replacing rotted decking, who pulls the permit, a payment schedule tied to progress, how change orders work, lien waivers, both warranties, cleanup, start and finish dates, and your right to cancel. Under the FTC's Cooling-Off Rule, many contracts signed at your home ($25 or more) can be canceled until midnight of the third business day. {src(FTC)}</div>
<h2>Why the contract matters more than the price</h2>
<p>The contract is the only thing that decides what you actually get. Two quotes at the same price can describe very different roofs: one with new flashing, ice and water shield and ridge venting, the other reusing old flashing and skipping underlayment upgrades. If it isn't written down, assume it isn't included. Compare contracts line by line, the same way you'd compare an <a href="/roofing-estimate/">itemized roofing estimate</a>.</p>
<h2>The roofing contract checklist</h2>
<table><thead><tr><th>Item</th><th>What it should say</th><th>Why it matters</th></tr></thead><tbody>
<tr><td>Contractor details</td><td>Legal business name, address, phone, license or registration number (where your state requires one)</td><td>The name on the contract should match the license and insurance certificates</td></tr>
<tr><td>Scope of work</td><td>Tear-off of how many layers, deck inspection, underlayment type, ice and water shield locations, drip edge, flashing (new or reused), vents, gutters touched or not</td><td>Vague scope is where most disputes start</td></tr>
<tr><td>Materials</td><td>Manufacturer, product line and color (for example a named architectural shingle line), plus underlayment and accessory brands</td><td>Stops a cheaper substitute and helps qualify for system warranties</td></tr>
<tr><td>Decking replacement</td><td>Price per sheet of plywood or OSB, and how many sheets are included, if any</td><td>Rotted decking is only found after tear-off; a per-sheet price prevents a surprise bill</td></tr>
<tr><td>Permits and inspections</td><td>"Contractor obtains all permits and schedules inspections"; permit fee included or listed</td><td>Pulling a permit in your name can make you responsible for code problems</td></tr>
<tr><td>Price and payment schedule</td><td>Total price, deposit amount, payments tied to milestones (materials delivered, completion, final inspection)</td><td>Keeps your leverage until the work is done</td></tr>
<tr><td>Change orders</td><td>Any extra work must be written, priced and signed by you before it starts</td><td>Prevents "we found more problems" add-ons you never approved</td></tr>
<tr><td>Lien waivers</td><td>Contractor provides lien waivers from itself and major suppliers and subcontractors when paid</td><td>Protects you if the roofer doesn't pay its supplier</td></tr>
<tr><td>Warranties</td><td>Workmanship warranty length in years, manufacturer warranty name, who registers it</td><td>The workmanship warranty covers installation mistakes, which cause most early leaks</td></tr>
<tr><td>Insurance</td><td>Contractor carries general liability and workers' compensation; certificates attached</td><td>An injured uninsured worker can become your problem</td></tr>
<tr><td>Schedule</td><td>Estimated start date, expected duration, weather-delay policy</td><td>Gives you a basis to cancel if the job never starts</td></tr>
<tr><td>Site protection and cleanup</td><td>Tarps over landscaping, magnetic nail sweep, debris haul-away, dumpster placement</td><td>Stray nails in a driveway are a real hazard</td></tr>
<tr><td>Right to cancel</td><td>Written notice of your federal and state cancellation rights, with a cancellation form</td><td>Required for many home-solicitation sales</td></tr>
</tbody></table>
<h2>Your right to cancel: the FTC 3-day rule</h2>
<p>If a roofer sells you a job at your home, the FTC's Cooling-Off Rule usually lets you cancel for a full refund until midnight of the third business day after the sale. It covers home sales of $25 or more. Saturdays count as business days; Sundays and federal holidays don't. The seller must give you notice of the right and cancellation forms, and must refund your money within 10 days of a valid cancellation. {src(FTC)}</p>
<p>There are exceptions that matter for roofing. The rule doesn't apply to sales "needed to meet an emergency," and it doesn't cover repair work you asked the contractor to come do, though extra items sold beyond your request are covered. {src(FTC)} So if you called a roofer for an emergency tarp, don't assume a three-day window. Send any cancellation by a method you can prove, such as certified mail, postmarked before the deadline.</p>
<h2>State storm and home-improvement contract laws</h2>
<p>Many states add their own rules on top of the FTC's. A few examples you can check:</p>
<ul><li><b>California:</b> You may cancel within three days of signing a home improvement contract, and the down payment should never exceed 10% of the contract price or $1,000, whichever is less. {src(CSLB)}</li>
<li><b>Texas:</b> It's illegal for a contractor to offer to waive, rebate or absorb your insurance deductible, and contracts of $1,000 or more paid from an insurance settlement must include a notice that you're responsible for the deductible. A roofer also can't act as your public adjuster on a job it's doing. {src(TDI)}</li>
<li><b>Florida:</b> After a governor-declared state of emergency, you can cancel a roof repair or replacement contract signed within 180 days of the event without penalty within 10 days. Contractors can't offer gifts, cash or deductible waivers for a roof inspection or claim. {src(FL489)}</li>
<li><b>Massachusetts:</b> Home improvement contracts must include a notice of your three-day cancellation rights, and deposits are capped at one-third of the contract price, or the actual cost of special-order materials if greater. {src(MA142A)}</li></ul>
<p>If your state isn't listed, check your state attorney general's consumer protection page or contractor licensing board. Our <a href="/roofers/">state roofer pages</a> summarize licensing rules.</p>
<h2>Insurance-claim jobs: read the fine print</h2>
<p>If insurance is paying, look for clauses that assign your insurance benefits to the roofer, give it authority to negotiate with your insurer, or bind you to the roofer "if the claim is approved." These can be legal, but you should understand them before signing. The contract price should match the insurer's approved scope or explain the difference. Nobody, including the roofer, can promise your claim will be approved. See <a href="/roof-insurance-claim/">how to file a roof insurance claim</a>.</p>
<h2>Red flags in a roofing contract</h2>
<ul><li>Blank spaces, "TBD" prices, or "materials as needed" with no unit prices.</li>
<li>No license number, no business address, or a name that doesn't match the insurance certificate.</li>
<li>A large deposit due at signing, especially in cash.</li>
<li>No mention of permits, or a request that you pull the permit yourself.</li>
<li>A one-page form that says only "replace roof" and a price.</li>
<li>Language waiving your right to cancel at the same moment you sign.</li></ul>
<p>More warning signs are in our guide to <a href="/roofing-scams/">roofing scams</a>.</p>
<h2>Get contracts you can compare</h2>
<p>The easiest way to judge a contract is to have two or three to compare. Request a <a href="#quote">free quote</a> below and we'll connect you with an independent local roofer for an inspection and a written estimate. Bedrock Roof is a free referral service and isn't a party to any contract you sign.</p>""",
 "Roofing contract", "crew2",
 [("What should be included in a roofing contract?", "The scope of work, materials by brand and product line, a per-sheet decking replacement price, permits, total price and payment schedule, change-order rules, lien waivers, warranties, insurance, start and finish dates, cleanup, and notice of your right to cancel."),
  ("Can I cancel a roofing contract after signing?", "Often yes, for a short time. The FTC Cooling-Off Rule usually lets you cancel a sale made at your home until midnight of the third business day, and some states add longer or extra rights, such as Florida's 10-day window after a declared emergency."),
  ("Does the FTC 3-day rule apply to emergency roof repairs?", "Usually not. The FTC rule excludes sales needed to meet an emergency and repair work you requested, although extra goods or services sold beyond your request are covered."),
  ("Should a roofing contract include a price for decking?", "Yes. Rotted plywood or OSB is only found after the old roof is removed, so the contract should list a price per sheet and how many sheets, if any, are included."),
  ("What is a lien waiver on a roofing job?", "A lien waiver is a signed document saying the roofer, supplier or subcontractor has been paid and gives up the right to put a lien on your home for that amount. Ask for them when you make payments.")],
 "Line-by-line checklist, cancel rights and red flags.",
 ["/roofing-estimate/", "/choosing-a-roofer/", "/roofer-deposit/", "/roofing-scams/"]),

# ------------------------------------------------------------------ 2. roofer deposit
("/roofer-deposit/", "How Much Deposit Should a Roofer Ask For? | Bedrock Roof", "How much deposit should a roofer ask for?",
 "What's a normal roofing deposit, state limits like California's 10% or $1,000 cap, how material deposits work, why to pay by card or check, and red flags.",
 "A fair deposit protects both you and the roofer. Here's what's normal, what's legal in some states, and when to walk away.",
 f"""<div class="callout quick"><b>Quick answer:</b> In states without a legal cap, contractor down payments of about 10% to 25% of the job are common, and a request for more than 50% up front is a red flag. {src(ANGIDEP)} Some states set limits: in California, a home improvement down payment should never exceed 10% of the contract price or $1,000, whichever is less. {src(CSLB)} Pay by check or credit card, never cash, and tie later payments to progress.</div>
<h2>What's a normal roofing deposit?</h2>
<p>Most reputable roofers ask for some money before work starts, mainly to order materials. Angi reports that in states without legal caps you can expect a down payment of roughly 10% to 25% of the project cost, and that more than half of contractors it surveyed require one, with most willing to negotiate. {src(ANGIDEP)} Some established roofers ask for nothing until materials are delivered to your driveway. Others ask for a larger share for custom materials like metal panels that are cut to order.</p>
<p>The right amount depends on your state's law, the material, and the roofer's size. What matters most is that the deposit is reasonable, in writing, and followed by payments tied to real progress.</p>
<h2>State limits on roofing deposits</h2>
<p>Several states cap how much a home improvement contractor can collect before starting. These are examples, not a full list; check your own state's licensing board or attorney general.</p>
<table><thead><tr><th>State</th><th>Deposit rule</th><th>Source</th></tr></thead><tbody>
<tr><td>California</td><td>Down payment no more than 10% of the contract price or $1,000, whichever is less (an exception applies to contractors with a special blanket bond on file)</td><td>{CSLB}</td></tr>
<tr><td>Nevada</td><td>Advance payment limited to 10% of the estimated job cost or $1,000, whichever is lower</td><td>{ANGIDEP}</td></tr>
<tr><td>Massachusetts</td><td>No more than one-third of the contract price, or the actual cost of special-order materials if greater</td><td>{MA142A}</td></tr>
<tr><td>Maryland and Virginia</td><td>Advance payments limited to around one-third of the contract price</td><td>{ANGIDEP}</td></tr>
</tbody></table>
<p>If a roofer in a capped state asks for more, that's a reason to ask questions or move on.</p>
<h2>Material deposits and staged payments</h2>
<p>A sensible payment schedule for a typical shingle replacement looks something like this:</p>
<ol><li><b>Deposit at signing:</b> modest, and within your state's limit.</li>
<li><b>Materials delivered:</b> a payment when shingles, underlayment and flashing arrive at your home (you can check the labels against the contract).</li>
<li><b>Final payment:</b> after the roof is finished, the site is cleaned up, the permit inspection passes, and you've received lien waivers and warranty paperwork.</li></ol>
<p>Avoid paying the balance before the final inspection. That last payment is your leverage to get punch-list items fixed. For special-order products like standing seam metal or tile, a larger material deposit can be reasonable, but ask whether you can pay the supplier directly or get the supplier's invoice. See <a href="/roof-replacement-process/">the roof replacement process</a> for how a job usually flows.</p>
<h2>How to pay: card or check, never cash</h2>
<ul><li><b>Credit card:</b> creates a record and gives you the option to dispute the charge with your card issuer if work isn't delivered. Some roofers add a card fee; ask before you sign.</li>
<li><b>Check:</b> made out to the business name on the contract, never to an individual.</li>
<li><b>Financing:</b> if you're using a roofing loan, find out when the lender releases money to the roofer. Many release on completion. See <a href="/roof-financing/">roof financing options</a>.</li>
<li><b>Never cash.</b> A cash deposit leaves almost no trail if the crew disappears.</li></ul>
<p>Always get a receipt that shows the amount, date, and what it's for.</p>
<h2>Insurance claims and deposits</h2>
<p>If insurance is paying, your insurer typically sends an initial payment for the actual cash value and may hold back depreciation until work is done. Some roofers ask you to sign that first check over as a deposit. That can be normal, but make sure the amount matches the contract's payment schedule and your state's limits. You're still responsible for your deductible. In Texas, it's illegal for a contractor to offer to waive, rebate or absorb it. {src(TDI)}</p>
<h2>Red flags</h2>
<ul><li>Asking for more than half up front, or the full amount before starting. {src(ANGIDEP)}</li>
<li>Cash only, or a check made out to a person instead of the company.</li>
<li>A deposit above your state's legal limit.</li>
<li>Pressure to pay today to "lock in" a price or a crew.</li>
<li>No written contract, or a deposit with no start date.</li>
<li>A door-to-door crew from out of state that showed up after a storm.</li></ul>
<p>The disappearing-deposit scam is one of the most common roofing frauds. Read <a href="/roofing-scams/">roofing scams and red flags</a> before you hand over money.</p>
<h2>Questions to ask about the deposit</h2>
<ol><li>What exactly does the deposit pay for: materials, permit, scheduling?</li>
<li>Is the deposit within our state's legal limit?</li>
<li>When will materials be ordered and delivered?</li>
<li>Is any of the deposit refundable if I cancel within my legal cancellation window, or if you can't start by the date in the contract?</li>
<li>Will you give me a receipt and lien waivers as I pay?</li>
<li>Is there a fee for paying by card?</li></ol>
<p>Get the answers written into the contract. Our <a href="/roofing-contract/">roofing contract checklist</a> covers the other terms to look for.</p>
<h2>If a roofer takes your deposit and doesn't show</h2>
<p>Put your request for a start date or refund in writing. If that fails, dispute a card charge with your issuer, file a complaint with your state contractor licensing board and attorney general, and consider small claims court. Some states have recovery funds for homeowners harmed by licensed contractors.</p>
<h2>Compare roofers before paying anyone</h2>
<p>A deposit is easier to judge when you can compare payment terms side by side. Ask for a <a href="#quote">free quote</a> below and we'll connect you with an independent local roofer. Bedrock Roof never collects deposits or payments for roofing work.</p>""",
 "Roofer deposit", "crew1",
 [("How much should I pay a roofer up front?", "In states without a legal cap, deposits of about 10% to 25% are common, and more than 50% up front is a red flag. Check your state's rules, since some states, such as California, set lower limits."),
  ("Is it normal for a roofer to ask for a deposit?", "Yes. Many roofers ask for a deposit to order materials, while some ask for nothing until materials arrive. The amount should be reasonable, in writing and within your state's limit."),
  ("What is the maximum deposit for a contractor in California?", "California's Contractors State License Board says a home improvement down payment should never exceed 10% of the contract price or $1,000, whichever is less."),
  ("Should I pay a roofer in cash?", "No. Pay by check made out to the business or by credit card, so there's a record and, with a card, a way to dispute the charge if the work isn't done."),
  ("When should I make the final payment on a new roof?", "After the work is complete, the site is cleaned up, the permit inspection has passed, and you have lien waivers and the warranty paperwork.")],
 "Normal deposits, state limits and how to pay safely.",
 ["/roofing-contract/", "/roofing-scams/", "/roof-financing/", "/questions-to-ask-a-roofer/"]),

# ------------------------------------------------------------------ 3. questions to ask
("/questions-to-ask-a-roofer/", "25 Questions to Ask a Roofer Before Hiring | Bedrock Roof", "25 questions to ask a roofer before you hire",
 "25 practical questions to ask a roofer about the business, license and insurance, the job, money, warranties and insurance claims, plus answers to listen for.",
 "Go beyond the basics. These questions, and the answers to listen for, help you tell a solid roofer from a smooth talker.",
 """<div class="callout quick"><b>Quick answer:</b> Before hiring a roofer, ask about six things: the business (how long, where, who's on the roof), license and insurance (numbers and certificates you can verify), the job (tear-off, decking, underlayment, flashing, ventilation), money (deposit, payment schedule, change orders), warranties (workmanship years and manufacturer coverage), and insurance claims (what they will and won't do). Good roofers answer specifically and put the answers in writing.</div>
<h2>How to use this list</h2>
<p>You don't need to ask all 25 on the first call. Ask the business and insurance questions before anyone climbs on your roof, the job questions during the inspection, and the money and warranty questions when you review the written quote. Write down the answers, and compare them across roofers. If you want the short version, start with our <a href="/choosing-a-roofer/">7-question hiring checklist</a>; this page goes deeper.</p>
<h2>About the business (questions 1&ndash;5)</h2>
<ol>
<li><b>How long have you been in business under this name, and where is your office?</b> Listen for a physical local address. A workmanship warranty is only as good as the company's staying power.</li>
<li><b>Who will actually be on my roof: your employees or a subcontracted crew?</b> Subs are common and not a problem, but you want to know who supervises them and who carries their insurance.</li>
<li><b>Who is my point of contact during the job, and will a supervisor be on site?</b> Get a name and cell number.</li>
<li><b>How many roofs like mine did you do this year, and can I see two addresses?</b> Driving past a two- or three-year-old job tells you more than online reviews.</li>
<li><b>Are you certified by the shingle manufacturer you're proposing?</b> Manufacturer credentials can unlock enhanced system warranties. Ask which level and check it on the manufacturer's website.</li></ol>
<h2>License and insurance (questions 6&ndash;9)</h2>
<ol start="6">
<li><b>What's your license or registration number?</b> Look it up yourself on your state or local board. Our <a href="/roofers/">state pages</a> explain who licenses roofers where you live.</li>
<li><b>Can your insurance agent send me certificates of general liability and workers' compensation?</b> Certificates sent directly from the agent are harder to fake. Call to confirm they're current.</li>
<li><b>Will you pull the permit in your company's name?</b> The answer should be yes. See <a href="/roof-replacement-permit/">roof permits</a>.</li>
<li><b>Have you had any complaints with the licensing board, and how were they resolved?</b> A straight answer is a good sign; a perfect record is less common than an honest one.</li></ol>
<h2>The job itself (questions 10&ndash;16)</h2>
<ol start="10">
<li><b>Will you tear off the old roof, and how many layers are there now?</b> Overlays save money but hide the deck. See <a href="/roof-overlay-vs-tear-off/">overlay vs tear-off</a>.</li>
<li><b>How do you handle rotted decking, and what's the price per sheet?</b> You want a unit price in writing, plus a promise to show you damaged boards before replacing them.</li>
<li><b>What underlayment will you use, and where will ice and water shield go?</b> Valleys, eaves in snow country and around penetrations are typical.</li>
<li><b>Will you replace all flashing and pipe boots, or reuse some?</b> Reused step flashing and old pipe boots are a common source of leaks on new roofs.</li>
<li><b>How will you ventilate the attic?</b> Ask whether intake and exhaust are balanced; poor ventilation can shorten shingle life and void warranties.</li>
<li><b>How long will the job take, and what happens if it rains mid-job?</b> Listen for a plan to dry-in the roof every night.</li>
<li><b>How will you protect my landscaping, siding, and driveway, and how do you clean up nails?</b> A magnetic sweep of the yard and driveway should be standard.</li></ol>
<h2>Money (questions 17&ndash;20)</h2>
<ol start="17">
<li><b>How much is the deposit, and what's the payment schedule?</b> Payments should follow progress. See <a href="/roofer-deposit/">how much deposit a roofer should ask for</a>.</li>
<li><b>Is this price fixed, and what could make it change?</b> Decking, hidden damage and code upgrades are the usual reasons. Get them priced in advance.</li>
<li><b>How do change orders work?</b> The answer should be: in writing, priced, and signed by you before the work.</li>
<li><b>Will you provide lien waivers when I pay?</b> This protects you if the roofer doesn't pay its supplier.</li></ol>
<h2>Warranties (questions 21&ndash;23)</h2>
<ol start="21">
<li><b>How many years is your workmanship warranty, and is it in the contract?</b> Lengths vary widely; "lifetime" with no written terms isn't worth much.</li>
<li><b>Which manufacturer warranty will this roof qualify for, and will you register it?</b> Ask for the registration confirmation.</li>
<li><b>Is the warranty transferable if I sell, and what would void it?</b> Transferability can help at sale time. See <a href="/roof-warranty/">roof warranties explained</a>.</li></ol>
<h2>Insurance claims (questions 24&ndash;25)</h2>
<ol start="24">
<li><b>If I have storm damage, what will you do and not do on my claim?</b> A good roofer documents damage with photos, writes an estimate and may meet the adjuster. Only your insurer decides coverage, and in some states, such as Texas and Florida, contractors who aren't licensed adjusters can't negotiate or interpret your policy for you.</li>
<li><b>Will you charge me my deductible?</b> The only right answer is yes. Offers to waive or cover a deductible are illegal in several states and can put your claim at risk.</li></ol>
<h2>Answers that should worry you</h2>
<table><thead><tr><th>You hear</th><th>What it often means</th></tr></thead><tbody>
<tr><td>"We don't really need a permit for this."</td><td>Corners may be cut, and you may own the code problem later</td></tr>
<tr><td>"We'll take care of your deductible."</td><td>Possible insurance fraud; illegal in several states</td></tr>
<tr><td>"We need half today to hold your spot."</td><td>Too much money up front with little leverage left for you</td></tr>
<tr><td>"Decking? We'll see when we get there."</td><td>An open-ended bill after tear-off</td></tr>
<tr><td>"Our warranty is lifetime" (but nothing in writing)</td><td>No enforceable warranty</td></tr>
<tr><td>"This price is only good today."</td><td>Pressure sales; legitimate quotes don't expire in hours</td></tr></tbody></table>
<h2>Put these questions to work</h2>
<p>Print this list and use it on your next inspection. Request a <a href="#quote">free quote</a> below and we'll connect you with an independent local roofer you can interview. Bedrock Roof is a referral service, so you decide whether to hire anyone.</p>""",
 "Questions for a roofer", "crew3",
 [("What questions should I ask a roofer before hiring?", "Ask about the business and who will be on your roof, license and insurance proof, tear-off and decking pricing, underlayment and flashing, the deposit and payment schedule, change orders, lien waivers, warranties, and what they will do on any insurance claim."),
  ("How do I verify a roofer's insurance?", "Ask the roofer's insurance agent to send certificates of general liability and workers' compensation directly to you, then call the insurer to confirm the policies are active."),
  ("Should a roofer replace flashing on a new roof?", "In most cases new flashing and pipe boots are recommended with a new roof, because reused or worn flashing is a common cause of leaks. Ask the roofer to state in the quote what is replaced and what is reused."),
  ("What is a good workmanship warranty for a roof?", "Lengths vary widely between roofers. What matters most is that the warranty is written into the contract with a set number of years and that the company has a track record of being around to honor it."),
  ("Can a roofer pay my insurance deductible?", "No. Offering to waive, rebate or absorb a deductible is illegal in several states, including Texas and Florida, and can put your claim at risk.")],
 "Business, insurance, job, money, warranty and claim questions.",
 ["/choosing-a-roofer/", "/roofing-contract/", "/roof-warranty/", "/roofing-estimate/"]),

# ------------------------------------------------------------------ 4. tax deduction
("/new-roof-tax-deduction/", "Is a New Roof Tax Deductible? | Bedrock Roof", "Is a new roof tax deductible?",
 "Is a new roof tax deductible? Home cost basis, 27.5-year rental depreciation, Section 179 for commercial roofs, 2026 energy credits and disaster losses.",
 "The answer depends on whether the roof is on your home, a rental or a business building. Here's how the federal rules work in 2026.",
 f"""<div class="callout quick"><b>Quick answer:</b> A new roof on your primary home is generally not tax deductible, but replacing an entire roof is a capital improvement that increases your home's cost basis, which can lower taxable gain when you sell. {src(IRS551)} On a residential rental, a full roof replacement is depreciated over 27.5 years. {src(IRSRENT)} Roofs on nonresidential business property can qualify for Section 179 expensing. {src(USC179)} The federal 25C energy home improvement credit is not allowed for property placed in service after December 31, 2025. {src(IRSOBBB)}</div>
<div class="callout"><b>Not tax advice.</b> This page explains general federal rules as of late 2026. Tax law changes, and your situation (state taxes, mixed-use property, business structure) matters. Talk to a CPA, enrolled agent or other tax professional before you file.</div>
<h2>Your primary home: not deductible, but it raises your basis</h2>
<p>You can't deduct the cost of a new roof on the home you live in. What you can do is add it to your home's cost basis. The IRS lists "replacing an entire roof" as a capital improvement that increases basis, while ordinary repairs don't. {src(IRS551)}</p>
<p>A higher basis means less taxable gain when you sell. Many homeowners won't owe tax on a sale anyway because of the home-sale gain exclusion, but basis matters if your gain is large, if you've lived there a long time in a high-appreciation market, or if the home later becomes a rental. Keep the contract, invoice and proof of payment for as long as you own the home, and a few years after.</p>
<h2>Rental property: depreciation and repairs vs improvements</h2>
<p>If you own a residential rental, the tax treatment depends on whether the work is a repair or an improvement.</p>
<table><thead><tr><th>Work on a rental</th><th>Usual treatment</th></tr></thead><tbody>
<tr><td>Full roof replacement</td><td>Capital improvement, depreciated over 27.5 years (straight-line, mid-month) {src(IRSRENT)}</td></tr>
<tr><td>Small repair (a few shingles, a leak patch)</td><td>Generally a deductible repair expense in the year paid</td></tr>
<tr><td>Larger partial replacement</td><td>Gray area; depends on the IRS tangible property rules. Ask a tax pro.</td></tr></tbody></table>
<p>The IRS treats replacing an entire roof on a rental as a replacement of a major component and says it's a separate asset with its own placed-in-service date. It also notes that taxpayers with average annual gross receipts of $10 million or less may be able to elect a small-taxpayer safe harbor for certain repair and improvement costs, subject to limits. {src(IRSRENT)} Whether a specific roof job fits that safe harbor is a question for your tax professional.</p>
<h2>Business property: Section 179 for commercial roofs</h2>
<p>For nonresidential buildings (offices, retail, warehouses), the tax code lets a business expense certain improvements instead of depreciating them over decades. "Qualified real property" under Section 179 includes improvements to nonresidential real property such as roofs, HVAC, fire protection and alarm systems, and security systems, placed in service after the building was first placed in service. {src(USC179)}</p>
<ul><li><b>Limit:</b> the 2025 budget law raised the Section 179 limit from $1 million to $2.5 million, reduced dollar for dollar once qualifying purchases in a year exceed $4 million, effective for property placed in service after December 31, 2024. {src(USC179, PR179)}</li>
<li><b>2026 figures:</b> with inflation adjustments, NerdWallet lists a 2026 limit of $2,560,000 and a phase-out threshold of $4,090,000. {src(NW179)}</li>
<li><b>Residential rentals don't qualify</b> for this roof rule, because it covers nonresidential real property.</li>
<li>Section 179 is also limited by business taxable income, and states don't always follow the federal rules.</li></ul>
<p>If you manage commercial property, see our <a href="/commercial-roof-replacement-cost/">commercial roof replacement cost guide</a> and plan the tax timing with your accountant before the roof is placed in service.</p>
<h2>Energy and solar credits: mostly gone for 2026</h2>
<ul><li><b>Energy efficient home improvement credit (25C):</b> not allowed for any property placed in service after December 31, 2025. {src(IRSOBBB)}</li>
<li><b>Residential clean energy credit (25D), used for solar:</b> not allowed for any expenditures made after December 31, 2025. The IRS says an expenditure is treated as made when installation is completed, so a system finished in 2026 doesn't qualify. {src(IRSOBBB)}</li></ul>
<p>If a salesperson tells you a new roof or solar roof in 2026 earns a federal tax credit, ask them to show you the current IRS guidance. State or utility rebates may still exist, so check locally. If you're planning solar anyway, read <a href="/replace-roof-before-solar/">should you replace your roof before solar?</a></p>
<h2>Storm damage: casualty losses</h2>
<p>For personal-use property like your home, net casualty losses have generally been deductible only if caused by a federally declared disaster, and you must subtract insurance reimbursement, $100 per event, and 10% of your adjusted gross income. {src(IRS515)} The 2025 budget law made the personal casualty loss deduction permanent and, beginning in 2026, expanded it to also cover certain state-declared disasters. {src(IRSCAS)} In practice, most roof damage covered by insurance won't produce a deduction, because the reimbursement offsets the loss. See <a href="/roof-insurance-claim/">filing a roof insurance claim</a>.</p>
<h2>Records to keep</h2>
<ul><li>The signed contract and final invoice.</li><li>Proof of payment (card statements, canceled checks).</li><li>Permit and final inspection documents.</li><li>Insurance claim paperwork and payments, if any.</li><li>Product and warranty details.</li></ul>
<h2>Get the roof priced first</h2>
<p>Whatever the tax picture, you need a real number to plan around. Ask for a <a href="#quote">free quote</a> below and we'll connect you with an independent local roofer for an inspection and written estimate, for a home, rental or commercial building.</p>""",
 "Roof tax deduction", "home3",
 [("Can I deduct a new roof on my house?", "Generally no, not on your primary home. A full roof replacement is a capital improvement that increases your home's cost basis, which can reduce taxable gain when you sell. This is not tax advice; check with a tax professional."),
  ("How long do you depreciate a roof on a rental property?", "A full roof replacement on a residential rental is generally depreciated over 27.5 years using the straight-line method, according to the IRS."),
  ("Is there a tax credit for a new roof in 2026?", "Generally no federal credit. The 25C energy efficient home improvement credit is not allowed for property placed in service after December 31, 2025, and the 25D residential clean energy credit is not allowed for expenditures made after that date."),
  ("Can a business write off a new roof with Section 179?", "Roofs on nonresidential buildings can count as qualified real property under Section 179, which has a $2.5 million base limit after the 2025 law, adjusted for inflation. Residential rental roofs don't qualify. Confirm with your tax professional."),
  ("Is storm damage to my roof tax deductible?", "Only in limited cases. Personal casualty losses are generally deductible only for federally declared disasters and, starting in 2026, certain state-declared disasters, after subtracting insurance payments, $100 per event and 10% of your adjusted gross income.")],
 "Basis, rental depreciation, Section 179 and 2026 credits.",
 ["/roof-replacement-cost/", "/roof-financing/", "/replace-roof-before-solar/", "/commercial-roof-replacement-cost/"]),

# ------------------------------------------------------------------ 5. home value
("/new-roof-home-value/", "Does a New Roof Add Value to Your Home? | Bedrock Roof", "Does a new roof add value to your home?",
 "A new asphalt roof recoups about 67.5% of its cost at resale and metal about 50%, per the 2025 Cost vs Value report. Why it still helps a home sell.",
 "A new roof rarely pays for itself dollar for dollar, but it can make a home much easier to sell. Here's what the data says.",
 f"""<div class="callout quick"><b>Quick answer:</b> Yes, but usually not dollar for dollar. The 2025 Cost vs Value Report estimates an asphalt shingle roof replacement recoups about <b>67.5%</b> of its cost at resale (a $31,871 job adding about $21,501 in value), and a metal roof about <b>50.1%</b>. {src(JLC)} The bigger benefit is often a smoother sale: 37% of Realtors in a 2025 survey recommended sellers install a new roof before listing. {src(NAR)}</div>
<h2>What the Cost vs Value report says</h2>
<p>The Cost vs Value report, published by the Journal of Light Construction, estimates what common remodeling projects cost and how much of that cost they add to resale value nationally.</p>
<table><thead><tr><th>Project (2025, national)</th><th>Job cost</th><th>Resale value added</th><th>Cost recouped</th></tr></thead><tbody>
<tr><td>Roofing replacement, asphalt shingles</td><td>$31,871</td><td>$21,501</td><td>67.5%</td></tr>
<tr><td>Roofing replacement, metal</td><td>$51,865</td><td>$25,972</td><td>50.1%</td></tr></tbody></table>
<p class="src">Source: {JLC}.</p>
<p>The report prices a specific model project, so its job cost is higher than many homeowners pay. Angi data reported by NerdWallet puts the average roof replacement at about $9,500, with most jobs between about $5,800 and $46,000. <span class="src">Source: Angi data, as reported by <a href="https://www.nerdwallet.com/home-ownership/home-improvement/learn/roof-replacement-cost" rel="nofollow noopener">NerdWallet</a>.</span> See our <a href="/roof-replacement-cost/">roof replacement cost guide</a>. The useful takeaway from the report is the percentage: on paper, you get back roughly two-thirds of an asphalt roof's cost and about half of a metal roof's cost at resale. Results vary a lot by region and by the condition of the roof you're replacing.</p>
<h2>What Realtors say</h2>
<p>The National Association of Realtors' 2025 Remodeling Impact Report found:</p>
<ul><li>37% of Realtors recommended sellers install new roofing before listing.</li>
<li>43% saw increased demand for new roofing over the previous two years.</li>
<li>Homeowners gave new roofing a top "Joy Score" of 10 out of 10.</li></ul>
<p class="src">Source: {NAR}.</p>
<p>In other words, agents see a new roof less as a value booster and more as removing a reason for buyers to walk away or ask for a big discount.</p>
<h2>Why a new roof helps a sale more than the numbers show</h2>
<ul><li><b>Inspections.</b> A worn roof is one of the most common big-ticket items on a buyer's inspection report, and it often leads to a renegotiation.</li>
<li><b>Loans.</b> FHA and VA appraisals look at the roof. An FHA appraiser must flag a roof that doesn't keep out moisture or has less than about two years of remaining life. {src(FHA)} See <a href="/selling-house-old-roof/">selling a house with an old roof</a>.</li>
<li><b>Insurance.</b> Buyers need homeowners insurance to close, and some insurers limit coverage or pay only actual cash value on older roofs. A new roof removes that hurdle. See <a href="/old-roof-insurance/">old roof and insurance</a>.</li>
<li><b>Marketing.</b> "New roof, transferable warranty" is a line buyers notice.</li></ul>
<h2>Which roof upgrades add the most value?</h2>
<p>There's no reliable national figure for individual upgrades, but some features matter more in certain regions:</p>
<ul><li><b>Hail belt:</b> Class 4 impact-resistant shingles may earn insurance discounts in some states. See <a href="/impact-resistant-shingles/">impact-resistant shingles</a>.</li>
<li><b>Hurricane coast:</b> features that pass a wind mitigation inspection can lower premiums.</li>
<li><b>Wildfire West:</b> Class A fire-rated assemblies are expected by many buyers and insurers.</li>
<li><b>Snow country:</b> ice and water shield and good ventilation reduce ice dam risk.</li></ul>
<p>Whatever you choose, a transferable manufacturer warranty and a registered workmanship warranty are worth keeping in your sale file.</p>
<h2>Should you replace the roof before selling?</h2>
<table><thead><tr><th>Situation</th><th>Usually makes sense</th></tr></thead><tbody>
<tr><td>Roof is leaking or near the end of its life</td><td>Replace, or offer a credit; buyers and lenders will notice</td></tr>
<tr><td>Roof is middle-aged and sound</td><td>Get an inspection and repair minor issues; share the report</td></tr>
<tr><td>Roof is under 10 years old</td><td>Market it, with documents and warranty transfer details</td></tr>
<tr><td>Selling as-is to an investor</td><td>Price it in instead of replacing</td></tr></tbody></table>
<h2>Regional differences in payback</h2>
<p>The Cost vs Value report also publishes regional and city figures, and the share of cost recouped varies noticeably from one market to another. In general, a new roof pays back better where home prices are high relative to construction costs, where buyers expect move-in-ready homes, and where insurers are strict about roof age. In hail and hurricane regions, a roof's age and condition can also affect a buyer's insurance options, which makes a newer roof more valuable to them. If you're deciding mainly on resale value, ask a local agent how roof age is affecting offers in your neighborhood right now.</p>
<h2>How to get the most value from a new roof</h2>
<ul><li><b>Keep the paperwork:</b> contract, permit and final inspection, product names and warranty registration.</li>
<li><b>Ask about warranty transfer:</b> many manufacturer warranties can transfer once; know the steps and any fee.</li>
<li><b>Choose a color that fits the neighborhood:</b> neutral colors appeal to more buyers, and HOAs may limit choices.</li>
<li><b>Don't overbuild for the market:</b> a premium material on a starter home rarely pays back at sale.</li>
<li><b>Fix the whole system:</b> flashing, ventilation and gutters matter to inspectors as much as the shingles.</li></ul>
<h2>If you're staying, think about the full payoff</h2>
<p>If you're not selling soon, resale value is only part of the math. A new roof prevents water damage, may lower insurance premiums, and resets the clock on your biggest exterior system. See <a href="/how-long-does-a-roof-last/">how long a roof lasts</a> to judge where yours stands.</p>
<h2>Know your roof's condition</h2>
<p>Whether you're selling or staying, start with facts. Ask for a <a href="#quote">free quote</a> below and we'll connect you with an independent local roofer for an inspection and a written estimate.</p>""",
 "New roof home value", "home1",
 [("How much value does a new roof add to a house?", "The 2025 Cost vs Value Report estimates an asphalt shingle roof replacement recoups about 67.5% of its cost at resale and a metal roof about 50.1%, nationally. Results vary by region and home."),
  ("Is it worth replacing a roof before selling a house?", "Often, if the roof is old or leaking. In a 2025 NAR survey, 37% of Realtors recommended sellers install a new roof before listing, and an old roof can cause problems with inspections, loans and the buyer's insurance."),
  ("Does a metal roof add more value than shingles?", "Not as a percentage. The 2025 Cost vs Value Report shows metal roof replacement recouping about 50.1% versus about 67.5% for asphalt, though metal adds more dollars because it costs more."),
  ("Do buyers care about the age of the roof?", "Yes. Home inspectors report on roof condition, lenders' appraisers check it, and some insurers limit coverage on older roofs, so an old roof often leads to price negotiations.")],
 "Cost vs Value numbers, Realtor data and when it pays.",
 ["/roof-replacement-cost/", "/selling-house-old-roof/", "/how-long-does-a-roof-last/", "/metal-roof-vs-shingles/"]),

# ------------------------------------------------------------------ 6. selling with old roof
("/selling-house-old-roof/", "Selling a House With an Old Roof: Your Options | Bedrock Roof", "Selling a house with an old roof: what are your options?",
 "Selling a house with an old roof: disclosure, inspections, FHA and VA roof rules, buyer insurance issues, and whether to replace, repair, credit or price it in.",
 "An old roof doesn't have to sink your sale. Know what buyers, lenders and insurers will look for, then pick the option that nets you the most.",
 f"""<div class="callout quick"><b>Quick answer:</b> You can sell a house with an old roof, but you'll usually need to disclose known problems, and buyers' inspectors, lenders and insurers will look closely. FHA appraisers must flag a roof that doesn't keep out moisture or has less than two years of remaining life {src(FHA)}, and VA rules require a roof that prevents moisture entry and offers reasonable future utility. {src(VA)} Your options are to replace, repair, offer a credit, or price the home to reflect the roof.</div>
<h2>Disclosure: tell buyers what you know</h2>
<p>Most states require sellers to disclose known material defects, and leaks or roof damage almost always count. Disclosure forms vary by state; some ask the roof's age and any past leaks, repairs or insurance claims. Hiding a known leak can lead to lawsuits after closing. When in doubt, disclose and attach repair receipts. Your listing agent or a real estate attorney can tell you what your state's form requires.</p>
<h2>What the buyer's inspection will find</h2>
<p>A home inspector will note the roof's approximate age, visible wear (curling, missing or bruised shingles, granule loss), flashing problems, and any attic stains. Many inspectors recommend a roofer's evaluation if they see concerns. That recommendation is often what starts renegotiation. Getting your own <a href="/roof-inspection/">roof inspection</a> before listing lets you fix small issues or price the roof in on your terms, instead of reacting to the buyer's report.</p>
<h2>FHA and VA loan roof requirements</h2>
<p>If your buyer uses a government-backed loan, the appraiser checks the roof against federal property standards.</p>
<table><thead><tr><th>Loan type</th><th>Roof standard</th><th>What happens if it fails</th></tr></thead><tbody>
<tr><td>FHA</td><td>The appraiser must report a roof covering that doesn't prevent entrance of moisture or doesn't have a remaining physical life of at least two years {src(FHA)}</td><td>The appraisal may be made subject to repair or inspection by a professional roofer before closing</td></tr>
<tr><td>VA</td><td>Roof covering must prevent entrance of moisture and provide reasonable future utility, durability and economy of maintenance; if a defective roof with three or more layers is replaced, the old layers must be removed {src(VA)}</td><td>Repairs or replacement may be required before the loan closes</td></tr>
<tr><td>Conventional</td><td>Varies by lender and appraisal findings</td><td>Visible leaks or damage can still trigger repair conditions</td></tr></tbody></table>
<p>Required repairs can delay closing, and in many cases the seller ends up paying for them. If you expect FHA or VA buyers in your price range, deal with obvious roof problems before listing.</p>
<h2>The insurance problem for buyers</h2>
<p>Buyers need homeowners insurance to get a mortgage. In many states, insurers are tightening rules on older roofs: some won't write new policies on roofs past a certain age, some require an inspection or a roof certification, and some pay only actual cash value for older roofs. Requirements vary by insurer and state and are strictest in hurricane and hail regions. If a buyer can't get affordable coverage, the deal can fall apart late. Read <a href="/old-roof-insurance/">how insurers treat older roofs</a>.</p>
<h2>Your four options</h2>
<table><thead><tr><th>Option</th><th>Best when</th><th>Watch out for</th></tr></thead><tbody>
<tr><td>Replace before listing</td><td>Roof is at end of life or leaking; you expect FHA, VA or first-time buyers</td><td>You may not recoup the full cost; the 2025 Cost vs Value Report puts asphalt roof replacement at about 67.5% recouped {src(JLC)}</td></tr>
<tr><td>Repair</td><td>Roof has years left but needs fixes (flashing, a few shingles, pipe boots)</td><td>Get receipts and a roofer's written statement of condition</td></tr>
<tr><td>Offer a credit</td><td>Buyer wants to choose their own roofer and materials</td><td>Lenders limit seller concessions; the credit must fit loan rules</td></tr>
<tr><td>Price it in, sell as-is</td><td>Investor or cash buyers; you don't want to manage a project</td><td>Expect more negotiation and fewer financed buyers</td></tr></tbody></table>
<p>Replacing usually makes sense when the roof would fail a lender's appraisal anyway. A credit can work well with conventional buyers. To compare, get a replacement quote and a repair quote so you can price each option. Our <a href="/roof-repair-or-replace/">repair or replace guide</a> helps.</p>
<h2>What is a roof certification?</h2>
<p>A roof certification is a roofer's written statement that the roof is in good condition and expected to last a stated number of years, often with a short guarantee against leaks. It's common in some markets and sometimes requested by buyers, lenders or insurers. Terms aren't standardized, so read what's covered, for how long, and whether it transfers to the buyer. A roofer will usually inspect first and may require repairs before certifying.</p>
<h2>Negotiating after the buyer's inspection</h2>
<p>If the buyer's inspector flags the roof, you'll usually get a repair request or a request for a price reduction or credit. Before you answer:</p>
<ul><li>Ask for the inspector's exact wording and photos.</li>
<li>Get your own roofer to inspect and give a written opinion and quote. Home inspectors are generalists; a roofer can say whether the roof needs a repair or a replacement.</li>
<li>Compare the buyer's request with real quotes, not guesses.</li>
<li>If repairing, use a licensed, insured roofer, pull a permit where required, and give the buyer receipts and warranty details.</li></ul>
<p>If the roof was damaged by a recent storm, check with your insurer before you list. A covered claim could pay for a replacement that also helps the sale. See <a href="/roof-insurance-claim/">filing a roof insurance claim</a>.</p>
<h2>Pre-listing roof checklist</h2>
<ol><li>Find your roof's install date (permit records, receipts, or a roofer's estimate).</li>
<li>Get a pre-listing roof inspection with photos.</li>
<li>Fix active leaks and obvious flashing problems.</li>
<li>Gather warranty documents and check if they transfer.</li>
<li>Decide: replace, repair, credit, or price in.</li>
<li>Disclose known issues on your state's form.</li></ol>
<h2>Start with a roofer's opinion</h2>
<p>An independent inspection before you list gives you facts to negotiate with. Request a <a href="#quote">free quote</a> below and we'll connect you with a local roofer for an inspection and written estimate.</p>""",
 "Selling with an old roof", "home4",
 [("Can you sell a house with an old roof?", "Yes. You'll usually need to disclose known problems, and the roof can affect inspections, loan approval and the buyer's insurance. You can replace it, repair it, offer a credit or price the home accordingly."),
  ("Will an FHA loan go through with an old roof?", "It can if the roof keeps out moisture and has at least about two years of remaining life. If not, the FHA appraiser must report it, and repairs or a roofer's inspection may be required before closing."),
  ("What are VA roof requirements?", "VA rules require the roof covering to prevent moisture entry and provide reasonable future utility, durability and economy of maintenance. If a defective roof with three or more layers is replaced, the old layers must be removed."),
  ("Should I replace my roof or give the buyer a credit?", "Replace when the roof is leaking or would fail an FHA or VA appraisal. A credit can work for conventional buyers who want to choose their own roofer, within the lender's concession limits."),
  ("What is a roof certification when selling a house?", "It's a roofer's written statement of the roof's condition and expected remaining life, sometimes with a short leak guarantee. Terms vary, so check what's covered and whether it transfers.")],
 "Disclosure, FHA and VA rules, insurance and your options.",
 ["/new-roof-home-value/", "/old-roof-insurance/", "/roof-inspection/", "/roof-repair-or-replace/"]),

# ------------------------------------------------------------------ 7. chimney leak
("/chimney-leak/", "Chimney Leaking When It Rains? Causes and Fixes | Bedrock Roof", "Chimney leaking when it rains? Causes and fixes",
 "Why a chimney leaks in the rain: failed flashing, cracked crown, missing cap, porous brick or no cricket. How to find the source and who to call to fix it.",
 "Most chimney leaks come from a handful of spots. Here's how to narrow it down and whether you need a roofer, a chimney sweep or a mason.",
 """<div class="callout quick"><b>Quick answer:</b> Most chimney leaks come from failed flashing where the chimney meets the roof. Other common causes are a cracked chimney crown, a missing or damaged chimney cap, porous or cracked brick and mortar, and no cricket behind a wide chimney. Call a roofer for flashing and cricket problems, and a chimney sweep or mason for the crown, cap, flue and masonry. Fix it soon: chimney leaks often rot roof decking and framing out of sight.</div>
<h2>Where chimney leaks come from</h2>
<table><thead><tr><th>Cause</th><th>Clues</th><th>Usually fixed by</th></tr></thead><tbody>
<tr><td>Step or counter-flashing failure</td><td>Stains on ceiling or attic rafters next to the chimney; leaks during wind-driven rain</td><td>Roofer</td></tr>
<tr><td>Missing or poorly built cricket</td><td>Wide chimney on the uphill side; debris and standing water behind it</td><td>Roofer</td></tr>
<tr><td>Cracked chimney crown</td><td>Water inside the firebox or flue; cracks visible on top</td><td>Chimney sweep or mason</td></tr>
<tr><td>Missing or damaged cap</td><td>Water dripping into the fireplace; animals or debris in the flue</td><td>Chimney sweep</td></tr>
<tr><td>Porous brick or failed mortar</td><td>White staining (efflorescence), spalling brick, damp walls around the chimney</td><td>Mason</td></tr>
<tr><td>Condensation in the flue</td><td>Moisture without rain, often with gas appliances venting into an old flue</td><td>Chimney sweep</td></tr></tbody></table>
<h2>Flashing and counter-flashing</h2>
<p>Flashing is the metal that seals the gap between the chimney and the roof. A proper chimney job uses two layers: <b>step flashing</b> woven under each shingle course along the sides, and <b>counter-flashing</b> set into the mortar joints of the brick and lapped over the step flashing. Many leaking chimneys have a shortcut: one piece of metal glued to the brick with caulk or roofing cement. That seal fails as the house and chimney move and the sealant ages. When a roof is replaced, chimney flashing should usually be replaced, not reused. Learn more in our <a href="/roof-flashing/">roof flashing guide</a>.</p>
<h2>The chimney cricket</h2>
<p>A cricket (also called a saddle) is a small peaked structure on the uphill side of the chimney that splits water around it. Without one, water and debris pile up against the back of the chimney. The International Residential Code (section R903.2.2) generally requires a cricket or saddle on the ridge side of any chimney or penetration more than 30 inches wide. <span class="src">Source: <a href="https://www.gaf.com/en-us/blog/your-home/what-is-a-roof-cricket-281474980181998" rel="nofollow noopener">GAF</a>.</span> Local codes and adoption vary, so ask your roofer what applies where you live. Adding a cricket is usually done during a re-roof.</p>
<h2>Crown, cap and masonry</h2>
<ul><li><b>Crown:</b> the concrete or mortar slab on top of the chimney. It should slope away from the flue and overhang the brick. Cracks let water into the chimney's core.</li>
<li><b>Cap:</b> a metal cover over the flue opening that keeps rain, animals and debris out. A missing cap can let a surprising amount of water down the flue.</li>
<li><b>Masonry:</b> brick and mortar absorb water. Cracked joints, spalling brick and efflorescence are signs water is getting in. A mason can repoint joints and may recommend a breathable water repellent made for masonry. Avoid sealers that trap moisture.</li></ul>
<h2>How to find the source</h2>
<ol><li><b>Note when it leaks.</b> Only in wind-driven rain from one direction points to flashing on that side. Every rain, even light, points more to the crown, cap or flue.</li>
<li><b>Check the attic</b> (safely) with a flashlight during or after rain. Look for wet wood around the chimney chase.</li>
<li><b>Look from the ground</b> with binoculars for missing cap, cracked crown, caulked-on flashing or loose metal.</li>
<li><b>Don't climb on the roof.</b> Roofs around chimneys are steep and often slippery. Let a pro inspect.</li>
<li><b>A water test</b> by a pro, hosing one area at a time, can pinpoint stubborn leaks.</li></ol>
<p>For leaks that don't seem to involve the chimney, see our general <a href="/roof-leak/">roof leak guide</a>.</p>
<h2>Temporary fixes while you wait</h2>
<ul><li>Put a bucket or tray under drips and move belongings away.</li>
<li>Close the fireplace damper to keep rain from coming down the flue.</li>
<li>Don't use the fireplace if water has been getting into the firebox or flue until it's inspected.</li>
<li>Avoid smearing sealant on flashing yourself from a ladder; it rarely lasts and can hide the real problem from the roofer.</li>
<li>If water is near light fixtures or outlets, turn off power to that area if it's safe to do so.</li></ul>
<h2>Who to call: roofer or chimney sweep?</h2>
<p>If the leak shows up at the ceiling or rafters next to the chimney, start with a roofer, because flashing and crickets are part of the roof system. If water appears inside the fireplace or firebox, start with a chimney sweep, ideally one certified by a national chimney safety organization, who can inspect the crown, cap and flue. Many leaks involve both, so it's common for the roofer to handle flashing while a mason handles the brickwork above the roofline. Ask each one to put findings and photos in writing.</p>
<h2>What it costs</h2>
<p>Costs vary a lot by chimney size, roof pitch, material and region. A simple cap replacement is a small job; rebuilding a crown, repointing a tall chimney or re-flashing on a steep roof costs more; adding a cricket is usually best priced as part of a re-roof. Rotted decking or framing found during the repair adds to the bill. Get an itemized written quote. If your roof also has other issues, compare with <a href="/roof-repair-cost/">typical roof repair costs</a>.</p>
<h2>Stop the leak before it spreads</h2>
<p>A slow chimney leak can rot decking and framing for years before you see a stain. Ask for a <a href="#quote">free quote</a> below and we'll connect you with an independent local roofer to inspect the flashing and roof around your chimney.</p>""",
 "Chimney leak", "home2",
 [("Why does my chimney leak when it rains?", "The most common cause is failed flashing where the chimney meets the roof. Other causes include a cracked crown, a missing chimney cap, porous brick or mortar, and no cricket behind a wide chimney."),
  ("Should I call a roofer or a chimney sweep for a chimney leak?", "Call a roofer if water shows up on the ceiling or rafters next to the chimney, since that usually means flashing. Call a chimney sweep or mason if water appears inside the fireplace, which points to the crown, cap or flue."),
  ("Can I fix chimney flashing with caulk?", "Caulk or roofing cement can slow a leak temporarily, but it isn't a lasting fix. A proper repair uses step flashing under the shingles and counter-flashing set into the mortar joints."),
  ("What is a chimney cricket?", "A cricket, or saddle, is a small peaked structure on the uphill side of a chimney that diverts water around it. It's typically needed on wider chimneys and is usually installed during a roof replacement."),
  ("Is a leaking chimney an emergency?", "Not usually an emergency, but don't wait. Ongoing leaks can rot roof decking and framing, damage drywall and cause mold, and the damage often spreads out of sight.")],
 "Flashing, crown, cap, masonry and who to call.",
 ["/roof-flashing/", "/roof-leak/", "/roof-repair-cost/", "/emergency-roof-repair/"]),

# ------------------------------------------------------------------ 8. sagging roof
("/sagging-roof/", "Sagging Roof: Causes, Dangers and Repair | Bedrock Roof", "Sagging roof: causes, dangers and how to fix it",
 "What makes a roof sag (rot, weak rafters, snow, extra layers), when a sagging roof is an emergency, and when to call a roofer or a structural engineer.",
 "A sagging roof is a structural warning sign. Here's what causes it, how to tell if it's urgent, and who should fix it.",
 f"""<div class="callout quick"><b>Quick answer:</b> A sagging roof usually means something under the shingles is failing: rotted decking from long-term leaks, undersized or cracked rafters, too much weight from snow or extra roofing layers, or walls that are spreading. A sudden sag, new cracking sounds, doors that stop closing, or a bulging ceiling are emergencies: get everyone out of that area and call for help. Otherwise, have a roofer inspect and bring in a structural engineer if framing is involved.</div>
<div class="callout"><b>Safety first:</b> Don't go on a sagging roof, and don't stand under a sagging or bulging ceiling. If you hear cracking or see a fast-growing sag, leave the house and call 911 or your local emergency number.</div>
<h2>What a sagging roof looks like</h2>
<ul><li>A dip or wave in the roofline, often easiest to see from the street at an angle.</li>
<li>A ridge line that bows down in the middle instead of running straight.</li>
<li>Soft or spongy spots in the decking between rafters (individual boards sagging).</li>
<li>Inside: ceiling cracks, a bulging or stained ceiling, or doors and windows that suddenly stick.</li>
<li>In the attic: cracked or bowed rafters, daylight, wet or dark wood, or rafters pulling away from the ridge or walls.</li></ul>
<p>Some older homes have a gentle, stable sag that hasn't changed in decades. What matters most is whether it's new or getting worse.</p>
<h2>Common causes</h2>
<table><thead><tr><th>Cause</th><th>What happens</th><th>Typical fix</th></tr></thead><tbody>
<tr><td>Rotted decking</td><td>Long-term leaks soften plywood or boards, which dip between rafters</td><td>Replace decking sections, usually during a re-roof</td></tr>
<tr><td>Water damage to framing</td><td>Rafters or trusses rot at leaks, valleys or the eaves</td><td>Sister or replace rafters; fix the leak source</td></tr>
<tr><td>Undersized or overspanned rafters</td><td>Framing that was never strong enough slowly bends</td><td>Sistering, added purlins or supports, per engineer</td></tr>
<tr><td>Heavy snow and ice</td><td>Load beyond what the framing was built for, especially with drifts and ice dams</td><td>Safe snow removal; engineer evaluation if damaged</td></tr>
<tr><td>Too many roofing layers</td><td>Each overlay adds weight to framing that wasn't sized for it</td><td>Full tear-off to the deck</td></tr>
<tr><td>Missing ties or modified trusses</td><td>Rafters push walls outward; cut trusses lose strength</td><td>Add collar or rafter ties, repair trusses, per engineer</td></tr>
<tr><td>Poor ventilation</td><td>Trapped moisture in the attic rots decking from below</td><td>Fix ventilation along with decking</td></tr></tbody></table>
<h2>When a sagging roof is an emergency</h2>
<p>Treat it as an emergency if you notice any of these:</p>
<ul><li>The sag appeared suddenly, or got visibly worse in days.</li>
<li>Cracking, popping or creaking sounds from the attic or ceiling.</li>
<li>A ceiling bulging with water, or water pouring in.</li>
<li>Doors and windows that suddenly jam on an upper floor.</li>
<li>Heavy snow on a roof that is already sagging.</li></ul>
<p>Get people and pets out of the area, shut off power to wet areas if it's safe, and call emergency services if collapse seems possible. Then call a roofer for emergency stabilization. See <a href="/emergency-roof-repair/">emergency roof repair</a>.</p>
<h2>Snow load: a regional risk</h2>
<p>In snow country, the weight of snow and ice is a common reason roofs sag or fail. Wet, heavy snow and drifts on lower roofs and behind chimneys add load quickly, and ice dams trap water that leaks into framing. Don't climb onto a snowy roof. From the ground, a snow rake can remove some snow from the lower edge; for heavy loads, hire a pro. Read about <a href="/ice-dams/">ice dams</a>. Flat commercial roofs face similar risks, plus ponding water.</p>
<h2>How to prevent a roof from sagging</h2>
<ul><li><b>Fix leaks quickly.</b> Most rot starts with small leaks left for months or years.</li>
<li><b>Check the attic</b> once or twice a year for stains, damp insulation and dark wood.</li>
<li><b>Ventilate properly.</b> Balanced intake and exhaust vents keep attic moisture down. See <a href="/roof-ventilation/">roof ventilation</a>.</li>
<li><b>Don't stack layers.</b> When it's time to re-roof, a tear-off lets a roofer replace bad decking and avoids extra weight. See <a href="/roof-overlay-vs-tear-off/">overlay vs tear-off</a>.</li>
<li><b>Don't cut trusses.</b> Attic conversions and new equipment shouldn't cut or notch framing without an engineer's plan.</li>
<li><b>Plan for heavier materials.</b> Switching to tile or slate can require an engineer to confirm the framing can carry the weight.</li></ul>
<h2>Who to call: roofer or structural engineer?</h2>
<ul><li><b>Roofer first</b> if the sag is limited to soft decking between rafters. A roofer can replace decking, fix the leak and re-roof.</li>
<li><b>Structural engineer</b> if rafters, trusses, ridge beams or walls are involved, if the sag spans a large area, or if you're considering a heavier roofing material. An engineer can specify sistering, supports or truss repairs, and many building departments require engineered plans for structural repairs.</li>
<li><b>Permit:</b> structural repairs and re-roofs usually need a permit. See <a href="/roof-replacement-permit/">roof permits</a>.</li></ul>
<h2>What it costs</h2>
<p>There's no reliable national average for sagging roof repair because the work ranges from replacing a few sheets of decking to rebuilding framing. Cost drivers include how much decking or framing is damaged, whether an engineer and permit are needed, access and roof pitch, and whether the roof covering must be replaced at the same time. Insurance may cover sudden damage, such as a collapse from snow weight, depending on your policy, but generally not long-term rot or wear. Your insurer decides. Ask for a written, itemized quote and compare it with <a href="/roof-repair-or-replace/">repair vs replace</a> options.</p>
<h2>Get it looked at soon</h2>
<p>A sag rarely fixes itself, and it usually gets worse with each storm or snowfall. Request a <a href="#quote">free quote</a> below and we'll connect you with an independent local roofer for an inspection. For an urgent situation, make sure everyone is safe first.</p>""",
 "Sagging roof", "roofsky",
 [("Is a sagging roof dangerous?", "It can be. A sag means decking or framing is weakened. A sudden or growing sag, cracking sounds, a bulging ceiling or jammed doors are emergency signs; leave the area and call for help."),
  ("What causes a roof to sag?", "Common causes are rotted decking from long-term leaks, water-damaged or undersized rafters, heavy snow and ice, too many layers of roofing, missing rafter ties and poor attic ventilation."),
  ("Can a sagging roof be fixed without replacing it?", "Sometimes. Sagging decking is usually replaced during a re-roof, while framing problems can often be fixed by sistering rafters or adding supports, as specified by a structural engineer."),
  ("Do I need a structural engineer for a sagging roof?", "If rafters, trusses, the ridge or walls are involved, or the sag covers a large area, yes. Many building departments require engineered plans and a permit for structural repairs."),
  ("Does homeowners insurance cover a sagging roof?", "It depends on the cause and your policy. Sudden damage such as a collapse from snow weight may be covered, but sagging from long-term rot or wear usually isn't. Your insurer makes the decision.")],
 "Causes, emergency signs and when to call an engineer.",
 ["/emergency-roof-repair/", "/signs-you-need-a-new-roof/", "/roof-repair-or-replace/", "/ice-dams/"]),
]
