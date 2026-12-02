"""Round 3 (added 2026-12-02): shingle brand comparisons, roofer certifications, and home-type pages.
Brand facts are limited to well-documented product and program names; readers are told to confirm current terms with the manufacturer."""

def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

def _src(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"

GAF = _a("https://www.gaf.com/en-us/roofing-materials/residential-roofing-materials/shingles", "GAF")
OC = _a("https://www.owenscorning.com/en-us/roofing/shingles", "Owens Corning")
CT = _a("https://www.certainteed.com/roofing/", "CertainTeed")
NW_ROOF = _a("https://www.nerdwallet.com/home-ownership/home-improvement/learn/roof-replacement-cost", "NerdWallet, citing Angi data")
GSA = _a("https://gsa.gov/real-estate/historic-preservation/historic-preservation-policy-tools/preservation-tools-resources/technical-procedures/removing-and-replacing-a-builtup-asphalt-roof", "U.S. General Services Administration")
NSA = _a("https://www.slateassociation.org/common-myths-about-slate-roofing/", "National Slate Association")
CSSB = _a("https://www.cedarbureau.org/cms-assets/documents/26244-377055.difference-between.pdf", "Cedar Shake &amp; Shingle Bureau")
EPA_LEAD = _a("https://www.epa.gov/lead/renovation-repair-and-painting-program", "U.S. EPA, Renovation, Repair and Painting rule")

BRAND_NOTE = ("<p class=\"small\">Product lines, warranty names and terms change. Confirm current details on the manufacturer's site and "
              "in the written warranty before you sign. Bedrock Roof isn't paid by any shingle manufacturer.</p>")

G9A = [
# ================================================================ BRANDS
("/gaf-vs-owens-corning/", "GAF vs Owens Corning Shingles: Honest Comparison | Bedrock Roof", "GAF vs. Owens Corning shingles",
 "GAF Timberline vs Owens Corning Duration shingles compared: nailing zones, Class 4 options, warranties, certified contractor programs and what matters more.",
 "The two biggest names in asphalt shingles. How their best-selling lines and warranty programs compare, and what actually decides how your roof performs.",
 f"""<div class="callout quick"><b>Quick answer:</b> Both make good architectural shingles, and installation quality matters far more than the logo. <b>GAF</b>'s Timberline HDZ line highlights a wide nailing area (StrikeZone) and its LayerLock design; <b>Owens Corning</b>'s Duration line uses SureNail technology, a reinforced fabric strip in the nailing zone. Both offer Class 4 impact-resistant lines and enhanced warranties that require installation by their certified contractors. Pick the brand your best-qualified local roofer is certified to install. {_src(GAF, OC)}</div>
<h2>Side-by-side</h2>
<table><thead><tr><th></th><th>GAF</th><th>Owens Corning</th></tr></thead><tbody>
<tr><td>Best-selling architectural line</td><td>Timberline HDZ</td><td>Duration</td></tr>
<tr><td>Nailing zone feature</td><td>Wide StrikeZone nailing area, LayerLock</td><td>SureNail reinforced fabric strip</td></tr>
<tr><td>Impact-resistant (Class 4) options</td><td>Timberline AS II and others</td><td>Duration FLEX and Duration STORM</td></tr>
<tr><td>Certified contractor tiers</td><td>Certified, Master Elite</td><td>Preferred, Platinum Preferred</td></tr>
<tr><td>Enhanced warranty names</td><td>System Plus, Silver Pledge, Golden Pledge</td><td>System Protection, Preferred Protection, Platinum Protection</td></tr></tbody></table>
<p>{_src(GAF, OC)}</p>
<h2>What really matters</h2>
<ul><li><b>Installer quality:</b> nailing, starter strips, flashing and ventilation decide most failures, not brand.</li>
<li><b>Warranty tier:</b> the basic limited warranty mostly covers manufacturing defects. Enhanced system warranties add coverage when you use the brand's accessories, and the top tiers can include some workmanship coverage when a top-tier certified contractor installs it. See <a href="/roof-warranty/">roof warranties</a>.</li>
<li><b>Local availability and colors:</b> supply houses stock certain lines and colors by region.</li>
<li><b>Hail and wind:</b> if you're in hail country, compare Class 4 lines and ask your insurer about discounts. See <a href="/best-roof-for-hail/">best roof for hail</a>.</li></ul>
<h2>Questions to ask your roofer</h2>
<ol><li>Which brands are you certified for, and at what tier?</li>
<li>Which warranty will I get, in writing, and does it include workmanship?</li>
<li>Will you use the manufacturer's starter, underlayment, ridge cap and ventilation so the system warranty applies?</li>
<li>Is the warranty transferable if I sell?</li></ol>
{BRAND_NOTE}
<h2>Get quotes from certified roofers</h2>
<p>Bedrock Roof connects homeowners with independent local roofers. <a href="#quote">Request a free quote</a> and ask which brands they install.</p>""",
 "GAF vs Owens Corning", "shingles",
 [("Is GAF or Owens Corning better?", "Both make quality architectural shingles. Installation quality and the warranty tier you get matter more than the brand."),
  ("What is the difference between Timberline HDZ and Duration?", "Timberline HDZ highlights a wide StrikeZone nailing area; Duration uses SureNail, a reinforced fabric strip in the nailing zone. Both are popular architectural shingles."),
  ("Do GAF and Owens Corning offer Class 4 shingles?", "Yes. GAF offers Timberline AS II among others, and Owens Corning offers Duration FLEX and Duration STORM."),
  ("Do I need a certified contractor for the best warranty?", "Yes. Both brands' top enhanced warranties require installation by their top-tier certified contractors.")],
 "Timberline vs Duration, Class 4 lines and warranties.",
 ["/roof-warranty/", "/gaf-vs-certainteed/", "/roofer-certifications/", "/architectural-vs-3-tab-shingles/"]),

("/gaf-vs-certainteed/", "GAF vs CertainTeed Shingles Compared | Bedrock Roof", "GAF vs. CertainTeed shingles",
 "GAF Timberline vs CertainTeed Landmark shingles compared: product lines, Class 4 options, luxury shingles, warranties and certified contractor programs.",
 "Two major shingle makers with loyal roofers on each side. How they compare and how to choose.",
 f"""<div class="callout quick"><b>Quick answer:</b> GAF's Timberline HDZ and CertainTeed's Landmark are both widely used architectural shingles, and both brands offer Class 4 impact-resistant lines, heavier designer shingles, and enhanced warranties that require their certified contractors. CertainTeed is known for heavier luxury lines like Presidential Shake; GAF has the larger contractor network in many areas. Choose based on your roofer's certification, the warranty you'll actually get, and colors you like. {_src(GAF, CT)}</div>
<h2>Side-by-side</h2>
<table><thead><tr><th></th><th>GAF</th><th>CertainTeed</th></tr></thead><tbody>
<tr><td>Core architectural line</td><td>Timberline HDZ</td><td>Landmark (and Landmark PRO)</td></tr>
<tr><td>Impact-resistant options</td><td>Timberline AS II and others</td><td>Landmark ClimateFlex and others</td></tr>
<tr><td>Luxury/designer lines</td><td>Designer shingles (several lines)</td><td>Presidential Shake, Grand Manor and others</td></tr>
<tr><td>Certified contractor tiers</td><td>Certified, Master Elite</td><td>ShingleMaster, SELECT ShingleMaster</td></tr>
<tr><td>Enhanced warranty names</td><td>System Plus, Silver Pledge, Golden Pledge</td><td>SureStart PLUS 3-Star, 4-Star, 5-Star</td></tr></tbody></table>
<p>{_src(GAF, CT)}</p>
<h2>How to choose</h2>
<ul><li><b>Your roofer's certification:</b> top-tier warranties (such as GAF Golden Pledge or CertainTeed 5-Star) require top-tier certified installers.</li>
<li><b>Look:</b> CertainTeed's heavier luxury shingles give a deeper shake or slate look; compare samples in daylight.</li>
<li><b>Climate:</b> compare Class 4 and algae-resistant options for your region. See <a href="/best-roof-for-hail/">best roof for hail</a> and <a href="/roof-algae-black-streaks/">algae streaks</a>.</li>
<li><b>Price:</b> differences between comparable lines are usually small next to labor and tear-off. See <a href="/roof-replacement-cost/">roof replacement cost</a>.</li></ul>
{BRAND_NOTE}
<h2>Get quotes</h2>
<p><a href="#quote">Request a free quote</a> through Bedrock Roof and ask each roofer which brands and warranty tiers they offer.</p>""",
 "GAF vs CertainTeed", "shingles",
 [("Is CertainTeed better than GAF?", "Neither is better everywhere. Both make quality shingles; CertainTeed is known for heavier luxury lines, GAF for a large contractor network. Installer and warranty matter most."),
  ("What is CertainTeed's equivalent of Timberline HDZ?", "CertainTeed's Landmark series is its core architectural shingle line."),
  ("What is the best CertainTeed warranty?", "Its top SureStart PLUS tier (5-Star) requires a SELECT ShingleMaster contractor. Confirm current terms with CertainTeed."),
  ("What is the best GAF warranty?", "GAF's top enhanced warranty, Golden Pledge, requires a Master Elite contractor. Confirm current terms with GAF.")],
 "Timberline vs Landmark, luxury lines and warranties.",
 ["/gaf-vs-owens-corning/", "/owens-corning-vs-certainteed/", "/roofer-certifications/", "/roof-warranty/"]),

("/owens-corning-vs-certainteed/", "Owens Corning vs CertainTeed Shingles Compared | Bedrock Roof", "Owens Corning vs. CertainTeed shingles",
 "Owens Corning Duration vs CertainTeed Landmark: nailing technology, impact-resistant lines, designer shingles, warranties and contractor programs compared.",
 "Comparing two of the most common shingle brands roofers quote, and what to ask before you choose.",
 f"""<div class="callout quick"><b>Quick answer:</b> Owens Corning Duration and CertainTeed Landmark are both solid architectural shingles. Duration's SureNail strip reinforces the nailing zone; CertainTeed is known for heavy designer lines like Presidential Shake. Both offer Class 4 lines (Duration FLEX and STORM; Landmark ClimateFlex) and enhanced warranties through certified contractors (Owens Corning Platinum Preferred; CertainTeed SELECT ShingleMaster). {_src(OC, CT)}</div>
<h2>Side-by-side</h2>
<table><thead><tr><th></th><th>Owens Corning</th><th>CertainTeed</th></tr></thead><tbody>
<tr><td>Core architectural line</td><td>Duration</td><td>Landmark</td></tr>
<tr><td>Nailing feature</td><td>SureNail reinforced strip</td><td>Standard nailing line; check product specs</td></tr>
<tr><td>Class 4 options</td><td>Duration FLEX, Duration STORM</td><td>Landmark ClimateFlex</td></tr>
<tr><td>Designer lines</td><td>Several, including shake and slate looks</td><td>Presidential Shake, Grand Manor and others</td></tr>
<tr><td>Top contractor tier</td><td>Platinum Preferred</td><td>SELECT ShingleMaster</td></tr>
<tr><td>Top enhanced warranty</td><td>Platinum Protection</td><td>SureStart PLUS 5-Star</td></tr></tbody></table>
<p>{_src(OC, CT)}</p>
<h2>Deciding</h2>
<ol><li>Find roofers certified at the top tier for either brand in your area.</li>
<li>Compare the written warranties: what's covered, for how long, workmanship, and transferability.</li>
<li>Look at full-size samples and nearby homes with each color.</li>
<li>In hail areas, compare Class 4 lines and insurer discounts. See <a href="/impact-resistant-shingles/">impact-resistant shingles</a>.</li></ol>
{BRAND_NOTE}
<h2>Get quotes</h2>
<p><a href="#quote">Request a free quote</a> through Bedrock Roof.</p>""",
 "Owens Corning vs CertainTeed", "shingles",
 [("Is Owens Corning or CertainTeed better?", "Both are reputable. Choose based on your roofer's certification, the warranty you'll receive, local availability and color."),
  ("What is SureNail technology?", "Owens Corning's reinforced fabric strip in the nailing zone of Duration shingles, designed to improve nail holding."),
  ("Do both brands make Class 4 shingles?", "Yes. Owens Corning offers Duration FLEX and STORM, and CertainTeed offers Landmark ClimateFlex."),
  ("Which brand has better warranties?", "Both offer tiered enhanced warranties through certified contractors. Compare the written terms side by side.")],
 "Duration vs Landmark, Class 4 lines and warranties.",
 ["/gaf-vs-owens-corning/", "/gaf-vs-certainteed/", "/roofer-certifications/", "/impact-resistant-shingles/"]),

("/roofer-certifications/", "Roofer Certifications Explained: Master Elite and More | Bedrock Roof", "Roofer certifications explained",
 "What GAF Master Elite, Owens Corning Platinum Preferred and CertainTeed SELECT ShingleMaster mean, how they affect your warranty, and what they don't guarantee.",
 "Manufacturer badges on a roofer's truck can unlock better warranties, but they aren't a license or a guarantee. Here's what they mean.",
 f"""<div class="callout quick"><b>Quick answer:</b> Shingle manufacturers certify contractors who meet their requirements (such as being licensed where required, insured, and trained). Top tiers include <b>GAF Master Elite</b>, <b>Owens Corning Platinum Preferred</b> and <b>CertainTeed SELECT ShingleMaster</b>. The main benefit to you: only these contractors can offer the manufacturer's top enhanced warranties, which may include workmanship coverage. A certification doesn't replace checking the license, insurance and reviews. {_src(GAF, OC, CT)}</div>
<h2>Main manufacturer programs</h2>
<table><thead><tr><th>Manufacturer</th><th>Tiers</th><th>Top warranty unlocked</th></tr></thead><tbody>
<tr><td>GAF</td><td>Certified, Master Elite</td><td>Golden Pledge</td></tr>
<tr><td>Owens Corning</td><td>Preferred, Platinum Preferred</td><td>Platinum Protection</td></tr>
<tr><td>CertainTeed</td><td>ShingleMaster, SELECT ShingleMaster</td><td>SureStart PLUS 5-Star</td></tr></tbody></table>
<p>{_src(GAF, OC, CT)} Commercial membrane manufacturers have their own approved-installer programs, often required for system warranties. See <a href="/commercial-roofing-contractor/">choosing a commercial roofer</a>.</p>
<h2>What certification does and doesn't mean</h2>
<ul><li><b>Does:</b> the contractor met the program's requirements and can register enhanced warranties.</li>
<li><b>Doesn't:</b> guarantee every crew or job is perfect, replace a state license, or mean the manufacturer supervises the work.</li></ul>
<h2>How to verify</h2>
<ol><li>Use the manufacturer's contractor locator to confirm the company and tier.</li>
<li>Check the state or local license. See our <a href="/roofers/">state pages</a>.</li>
<li>Get insurance certificates sent directly from the insurer.</li>
<li>Ask for the warranty registration in your name after the job.</li></ol>
<p>See <a href="/choosing-a-roofer/">how to choose a roofer</a> and <a href="/questions-to-ask-a-roofer/">questions to ask</a>.</p>
{BRAND_NOTE}
<h2>Find a roofer</h2>
<p><a href="#quote">Request a free quote</a> through Bedrock Roof and ask which certifications the roofer holds.</p>""",
 "Roofer certifications", "crew2",
 [("What does GAF Master Elite mean?", "It's GAF's top contractor certification tier. Master Elite contractors can offer GAF's top enhanced warranty, Golden Pledge."),
  ("Is a certified roofer better?", "Certification shows the contractor met a manufacturer's requirements and can offer enhanced warranties, but you should still check license, insurance and reviews."),
  ("Does certification replace a roofing license?", "No. Licensing is set by states or cities; manufacturer certification is separate."),
  ("How do I check a roofer's certification?", "Use the manufacturer's online contractor locator and confirm the company name and tier.")],
 "Master Elite, Platinum Preferred, SELECT ShingleMaster.",
 ["/choosing-a-roofer/", "/roof-warranty/", "/gaf-vs-owens-corning/", "/questions-to-ask-a-roofer/"]),

# ================================================================ HOME TYPES
("/townhouse-roofing/", "Townhouse Roof Replacement: Shared Roofs Explained | Bedrock Roof", "Townhouse roof replacement and shared roofs",
 "Replacing a townhouse or row house roof: who owns the roof, HOA rules, coordinating with neighbors, firewalls and seams between units, and costs.",
 "When your roof is connected to your neighbors', replacement takes coordination. Here's how it works.",
 f"""<div class="callout quick"><b>Quick answer:</b> First find out who's responsible: in many townhouse communities the HOA maintains roofs; in others, each owner handles the roof over their unit. If you replace your section alone, the roofer must tie the new roof into the neighbors' roofs at the unit lines with proper flashing, and the HOA may require matching materials and colors. Coordinating with neighbors to replace a whole building at once usually gives a better roof and often a better price.</div>
<h2>Who is responsible?</h2>
<ul><li><b>HOA-maintained:</b> the association schedules and pays from reserves or assessments. See <a href="/hoa-roof-replacement/">HOA roof replacement</a>.</li>
<li><b>Owner-maintained:</b> each owner replaces their own section, often with HOA approval of materials.</li>
<li><b>Fee-simple row houses</b> without an HOA: owners coordinate directly.</li></ul>
<p>Read your deed, plat and HOA documents before you get quotes.</p>
<h2>Technical issues at unit lines</h2>
<ul><li>New and old roofs meet at the property line; the transition needs careful flashing and shingle weaving or a cap.</li>
<li>Firewalls or parapets between units need proper flashing and coping.</li>
<li>Shared gutters and downspouts may need to be coordinated.</li>
<li>Flat-roofed row houses: membrane seams between units are common leak points. See <a href="/flat-roof-repair/">flat roof repair</a>.</li></ul>
<h2>Replacing the whole building together</h2>
<ul><li>One continuous roof without patchwork seams.</li>
<li>Better pricing from a single mobilization.</li>
<li>Matching look that HOAs prefer.</li>
<li>Split costs by roof area per unit; put the agreement in writing.</li></ul>
<h2>Costs</h2>
<p>Asphalt shingle replacement typically runs about $4 to $11 per square foot nationally. {_src(NW_ROOF)} Small single-unit jobs often cost more per square foot because of setup and tie-in work. See <a href="/roof-replacement-cost/">roof replacement cost</a>.</p>
<h2>Get a quote</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof; mention if neighbors want quotes too.</p>""",
 "Townhouse roofing", "home3",
 [("Who replaces a townhouse roof?", "It depends on your HOA documents. Some associations maintain all roofs; in others, each owner handles their own section."),
  ("Can I replace my townhouse roof without my neighbors?", "Usually, with proper tie-ins at the unit lines and HOA approval of materials, though doing the whole building together is often better."),
  ("Why do townhouse roofs leak between units?", "Transitions at unit lines, firewalls and parapets, and membrane seams on flat roofs are common leak points."),
  ("How do neighbors split a shared roof replacement?", "Often by each unit's roof area, with a written agreement and one contract or matching contracts.")],
 "Who's responsible, unit-line tie-ins and shared replacements.",
 ["/hoa-roof-replacement/", "/roof-replacement-cost/", "/flat-roof-repair/", "/roof-flashing/"]),

("/rental-property-roofing/", "Roof Replacement for Rental Properties and Landlords | Bedrock Roof", "Roof replacement for rental properties",
 "A landlord's guide to rental roofs: repair vs replace economics, tenant notice and leaks, insurance, depreciation, and managing several properties.",
 "For landlords and small investors: how to handle roof leaks with tenants in place and plan replacements across properties.",
 f"""<div class="callout quick"><b>Quick answer:</b> Treat leaks at rentals as urgent: many state and local laws require landlords to keep the home weatherproof, and slow repairs lead to tenant damage claims and mold. For replacement, compare remaining roof life against your hold period, choose durable mid-range materials, give tenants written notice, and keep invoices for taxes. A new roof on a rental is generally a capital improvement depreciated over time rather than deducted at once; ask your tax professional. See <a href="/new-roof-tax-deduction/">new roof tax rules</a>.</div>
<h2>Handling leaks with tenants</h2>
<ol><li>Respond fast: get a roofer out for a temporary repair or tarp. See <a href="/emergency-roof-tarp/">emergency roof tarping</a>.</li>
<li>Document the leak, photos and dates, and your response.</li>
<li>Check for wet insulation and drywall to prevent mold.</li>
<li>Tell tenants what's happening and when.</li></ol>
<h2>Repair or replace?</h2>
<ul><li>If you'll hold the property longer than the roof's remaining life, replacement usually wins.</li>
<li>Repeated leaks cost money in repairs, tenant turnover and vacancy.</li>
<li>A newer roof can help with insurance, refinancing and sale. See <a href="/old-roof-insurance/">older roofs and insurance</a>.</li></ul>
<p>See <a href="/roof-repair-or-replace/">repair or replace</a>.</p>
<h2>During replacement</h2>
<ul><li>Give written notice per your lease and local law, with dates and access needs.</li>
<li>Ask tenants to move cars and secure items; plan for pets.</li>
<li>Ask the roofer for daily nail sweeps around entrances and parking.</li></ul>
<h2>Managing several properties</h2>
<p>Keep a simple roof log: address, roof age, material, last inspection and repairs. Bundle replacements with one roofer for better pricing. For multifamily buildings see <a href="/apartment-roofing/">apartment roofing</a>.</p>
<h2>Costs</h2>
<p>Asphalt shingle replacement typically runs about $4 to $11 per square foot nationally. {_src(NW_ROOF)}</p>
<h2>Get quotes</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof.</p>""",
 "Rental property roofing", "home1",
 [("Do landlords have to fix roof leaks quickly?", "Generally yes. Many state and local laws require rental homes to be kept weatherproof, and delays risk tenant damage and mold."),
  ("Can a new roof on a rental be deducted?", "A replacement is generally a capital improvement depreciated over time rather than deducted at once. Ask a tax professional."),
  ("Do tenants need notice before roof work?", "Usually. Follow your lease and local law and give written notice with dates."),
  ("Should I repair or replace a rental roof?", "Compare remaining roof life with how long you'll own the property, and count turnover and vacancy costs from repeated leaks.")],
 "Tenant leaks, notice, taxes and multi-property plans.",
 ["/apartment-roofing/", "/new-roof-tax-deduction/", "/roof-repair-or-replace/", "/emergency-roof-tarp/"]),

("/historic-home-roofing/", "Historic Home Roofing: Slate, Wood, Tile and Rules | Bedrock Roof", "Roofing a historic home",
 "Repairing or replacing roofs on historic and older homes: slate, wood shingles, clay tile and metal, historic district rules, lead paint and specialists.",
 "Older homes often have roofs worth saving, and rules about what can replace them. Here's how to approach it.",
 f"""<div class="callout quick"><b>Quick answer:</b> On historic homes, repair before you replace: slate, clay tile and copper can last a century or more if flashing and fasteners are maintained. If you're in a historic district, check with the local preservation commission before changing materials or colors; many require approval. Hire specialists who work on traditional materials, and follow lead-safe rules when work disturbs old painted trim on pre-1978 homes. {_src(NSA, EPA_LEAD)}</div>
<h2>Traditional roofing materials</h2>
<ul><li><b>Slate:</b> often repairable slate by slate; see <a href="/slate-roof-cost/">slate roof cost</a>.</li>
<li><b>Wood shingles and shakes:</b> see <a href="/cedar-shake-roof/">cedar shake roofs</a>; the Cedar Shake &amp; Shingle Bureau explains shingles vs. shakes. {_src(CSSB)}</li>
<li><b>Clay tile:</b> long-lived; underlayment is usually what needs replacing. See <a href="/tile-roof/">tile roofs</a>.</li>
<li><b>Standing seam terne or copper:</b> traditional on porches and low slopes.</li></ul>
<h2>Historic district rules</h2>
<ol><li>Check whether your home is in a local historic district or individually listed.</li>
<li>Ask the commission what needs approval (material, color, profile, skylights, solar).</li>
<li>Submit the roofer's scope and product samples before work begins.</li>
<li>Ask about tax credits or grants for qualifying rehabilitation in your state.</li></ol>
<p>Federal preservation guidance also exists for low-slope historic roofs. {_src(GSA)}</p>
<h2>Lead and hazardous materials</h2>
<p>Work that disturbs painted fascia, soffits or trim on homes built before 1978 is covered by the EPA's Renovation, Repair and Painting rule, which requires lead-safe practices by certified firms. {_src(EPA_LEAD)} Old roofing cements and some materials may contain asbestos; test before removal.</p>
<h2>Finding the right roofer</h2>
<ul><li>Ask for photos and addresses of historic projects.</li>
<li>Ask how they source matching salvaged slate or tile.</li>
<li>Ask about copper and soldered flashing experience.</li></ul>
<h2>Get an inspection</h2>
<p><a href="#quote">Request a free inspection</a> through Bedrock Roof and mention the home's age and roof material.</p>""",
 "Historic home roofing", "home4",
 [("Should I repair or replace an old slate roof?", "Repair first if the slates are sound. Flashing and fasteners usually fail before slate itself."),
  ("Do I need permission to replace a roof in a historic district?", "Often, yes. Many local preservation commissions require approval for material, color or profile changes."),
  ("Does lead paint matter for roof work?", "Yes, when work disturbs painted trim on pre-1978 homes; the EPA's RRP rule requires lead-safe practices by certified firms."),
  ("Can I put asphalt shingles on a historic house?", "Sometimes, depending on local rules and the home's original material. Check with your preservation commission.")],
 "Slate, wood and tile, district rules and lead safety.",
 ["/slate-roof-cost/", "/cedar-shake-roof/", "/tile-roof/", "/church-roofing/"]),
]
