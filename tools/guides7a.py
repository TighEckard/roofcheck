"""Commercial roofing by building type (added 2026-12-02): warehouses, churches, schools, apartments, restaurants,
retail centers, medical buildings, offices, hotels, industrial plants, self-storage and farm buildings.
Dollar figures are cited inline to sources already used on the site's cost guides; everything else is general practice."""

def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

def _src(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"

RO_SP = _a("https://roofobservations.com/single-ply-roof-cost-guide/", "Roof Observations, 2026 single-ply national averages")
MCA = _a("https://www.metalconstruction.org/retrofit", "Metal Construction Association")
MCA60 = _a("https://www.roofingcontractor.com/articles/90677-mca-and-zac-association-research-concludes-metal-roofs-can-last-60-years-or-more", "Roofing Contractor (MCA study)")
DOE = _a("https://www.energy.gov/energysaver/cool-roofs", "U.S. Department of Energy")
CEC = _a("https://www.energy.ca.gov/2025-nonresidential-cool-roofs", "California Energy Commission")
BEO = _a("https://www.buildingenclosureonline.com/articles/84345-roofing-code-recovering-versus-replacement", "Building Enclosure")
ANGI_PVC = _a("https://angi.com/articles/pvc-roofing-cost.htm", "Angi")
EPA_SCH = _a("https://www.epa.gov/asbestos/asbestos-and-school-buildings", "U.S. EPA, asbestos and school buildings")
OSHA = _a("https://www.osha.gov/fall-protection", "OSHA, fall protection")
GSA = _a("https://gsa.gov/real-estate/historic-preservation/historic-preservation-policy-tools/preservation-tools-resources/technical-procedures/removing-and-replacing-a-builtup-asphalt-roof", "U.S. General Services Administration")

SP_COST = (f"For budgeting, national averages for a single-ply roof (TPO, EPDM or PVC) run about $4.15 to $6.45 per square foot for the membrane alone "
           f"and about $9.40 to $15.40 per square foot once tear-off and code-level insulation are included. {_src(RO_SP)}")

# Each: (path, title tag, h1, meta description, intro, body html, crumb, photo key, faq list, guide-list blurb, related paths)
G7A = [
# ---------------------------------------------------------------- WAREHOUSE
("/warehouse-roofing/", "Warehouse Roofing: Repair, Replacement and Costs | Bedrock Roof", "Warehouse roofing: repair, replacement and what it costs",
 "Warehouse roof repair, recover and replacement: metal vs TPO, skylight fall hazards, ponding, insulation codes and how to budget a big roof. Free quotes.",
 "Big roofs, thin margins and inventory underneath. How warehouse owners and managers choose between repair, coating, recover and full replacement.",
 f"""<div class="callout quick"><b>Quick answer:</b> Most warehouses have either a <b>metal roof</b> (exposed-fastener or standing seam) or a <b>low-slope single-ply membrane</b> (TPO or EPDM). Because the roof area is so large, small per-square-foot differences add up fast, so the cheapest long-term option is usually the one that avoids a full tear-off: targeted repairs, a restoration coating, or a recover or metal retrofit over the old roof when the insulation underneath is dry. {SP_COST}</div>
<h2>What makes warehouse roofs different</h2>
<ul><li><b>Sheer size.</b> A 100,000 sq ft distribution building has more roof than 40 houses. Every decision, from membrane thickness to attachment, is multiplied.</li>
<li><b>Long, low-slope spans.</b> Wide bays and minimal slope mean water drains slowly. Clogged drains, deflected purlins and sagging deck sections create ponding that ages a membrane early.</li>
<li><b>Operations can't stop.</b> Racking, forklifts and inventory sit directly below. Crews plan tear-off in sections so no part of the building is open overnight.</li>
<li><b>Skylights and smoke vents.</b> Many warehouses have dozens of plastic skylights. They yellow, crack and leak, and they're a serious fall hazard for anyone on the roof. OSHA's fall protection rules cover skylight openings, which is why many owners add screens or replace them with fall-rated units during a reroof. {_src(OSHA)}</li></ul>
<h2>Metal vs. single-ply on a warehouse</h2>
<table><thead><tr><th></th><th>Metal (exposed-fastener or standing seam)</th><th>Single-ply (TPO, EPDM)</th></tr></thead><tbody>
<tr><td>Typical use</td><td>Pre-engineered metal buildings, older industrial roofs</td><td>Tilt-up and block buildings with steel deck</td></tr>
<tr><td>Main wear points</td><td>Loose or rusted fasteners, failed sealant at laps, rusted panel ends</td><td>Seams, flashings at curbs and walls, punctures from foot traffic</td></tr>
<tr><td>Restoration option</td><td>Fastener replacement plus seam treatment and an elastomeric coating</td><td>Silicone or acrylic coating if the membrane is sound and insulation dry</td></tr>
<tr><td>Over-the-top option</td><td>Retrofit framing with new metal or a single-ply over the panels</td><td>Recover board and a new membrane, where code allows</td></tr></tbody></table>
<p>The Metal Construction Association describes retrofit systems that frame a new sloped metal roof over an existing flat roof, using the building's existing structure and adding insulation in between. {_src(MCA)} Research for the association concluded an unpainted Galvalume roof built today with best practices can last more than 60 years. {_src(MCA60)} See <a href="/commercial-metal-roof/">commercial metal roofs</a> and <a href="/commercial-roof-recover/">roof recover vs. tear-off</a>.</p>
<h2>Recover, coat or tear off?</h2>
<p>The answer depends on what's under the membrane. A moisture survey (infrared, nuclear or capacitance, confirmed with core cuts) shows where insulation is wet. Building codes generally don't allow a recover over a water-soaked roof or a roof that already has two coverings, and some local codes require full replacement once a set share of the roof is wet. {_src(BEO)} On a big warehouse, cutting out and replacing only the wet areas before a recover or coating can save a large share of the cost. See <a href="/commercial-roof-repair-or-replace/">commercial roof repair or replace</a>.</p>
<h2>Energy code and insulation</h2>
<p>When a roof is removed down to the deck, energy codes usually require the new roof to meet current insulation levels. That can mean several inches of polyiso, taller curbs and raised edge metal, which is often the largest line item. Unconditioned warehouses may qualify for lower requirements, so tell your roofer how the space is heated and cooled. A white roof can cut cooling loads in hot climates; the Department of Energy notes a reflective roof can stay more than 50&deg;F cooler than a conventional one on a sunny afternoon. {_src(DOE)}</p>
<h2>Planning a warehouse reroof</h2>
<ol><li>Get a roof survey with drain locations, ponding areas, curbs and skylights mapped.</li>
<li>Ask for a moisture survey before you choose between coating, recover and replacement.</li>
<li>Decide what to do with skylights and smoke vents (replace, screen or deck over).</li>
<li>Check whether you want the roof solar-ready: structural capacity, conduit paths and a membrane warranty that allows panels.</li>
<li>Plan phasing around peak shipping seasons, and protect inventory under each work zone.</li>
<li>Compare manufacturer system warranties (length, wind rating, what's excluded) as well as price.</li></ol>
<h2>Get a free warehouse roof inspection</h2>
<p>Bedrock Roof connects warehouse owners, landlords and logistics managers with independent commercial roofers for a <a href="#quote">free inspection and quote</a>. Tell us the approximate roof size and type and what you're seeing (leaks, ponding, rust).</p>""",
 "Warehouse roofing", "metal",
 [("What is the best roof for a warehouse?", "There's no single best roof. Metal suits pre-engineered buildings and can last decades with fastener maintenance; TPO and EPDM suit low-slope steel decks. On an existing warehouse, the best choice is usually whatever lets you avoid a full tear-off while meeting code."),
  ("How much does a warehouse roof cost?", "For single-ply roofs, national averages run about $4.15 to $6.45 per square foot for the membrane alone and about $9.40 to $15.40 per square foot with tear-off and code-level insulation, according to Roof Observations' 2026 figures. A coating or recover usually costs less."),
  ("Can you put a new roof over an old warehouse roof?", "Often, yes, if the existing insulation is dry and the building has only one existing roof covering. Codes generally require a tear-off when the roof is water soaked or already has two layers."),
  ("Do warehouse skylights need fall protection?", "Yes. Skylight openings are a fall hazard and fall under OSHA's fall protection rules, so owners commonly add screens or fall-rated skylights during a reroof.")],
 "Metal vs TPO, recover vs tear-off and skylight safety on big roofs.",
 ["/commercial-metal-roof/", "/commercial-roof-recover/", "/commercial-single-ply-roof-cost/", "/commercial-roof-drainage/"]),

# ---------------------------------------------------------------- CHURCH
("/church-roofing/", "Church Roof Replacement and Repair Guide | Bedrock Roof", "Church roof replacement and repair: a guide for congregations",
 "How churches plan a roof repair or replacement: steep and flat sections, steeples, slate, budgets and capital campaigns, insurance and hiring. Free quotes.",
 "For pastors, trustees and building committees: how to understand a church roof, plan the money, and hire a roofer you can trust.",
 f"""<div class="callout quick"><b>Quick answer:</b> Church roofs are usually a mix: a steep main roof (asphalt shingles, slate or metal), flat or low-slope sections over the fellowship hall, offices or additions, plus a steeple or bell tower. The best first step is a full inspection that covers every section separately, so you can repair what's sound, budget the rest, and replace sections in phases if funds are limited.</div>
<h2>Why church roofs are their own category</h2>
<ul><li><b>Mixed roof types.</b> A sanctuary with a steep slate roof might connect to a 1970s flat-roofed education wing. Each needs a different specialist, and the joints between them leak most often.</li>
<li><b>Height and access.</b> Tall sanctuary roofs and steeples need lifts, scaffolding or rope access, which adds cost before any material goes on.</li>
<li><b>Historic materials.</b> Older churches often have slate, copper or clay tile that can last generations if the flashing is maintained. Replacing a sound slate roof because a few slates are broken is a common and expensive mistake. See <a href="/slate-roof-cost/">slate roof cost</a>.</li>
<li><b>Volunteer decision-making.</b> Building committees change, records get lost, and approvals take time, so a clear written scope matters more than usual.</li></ul>
<h2>Common problems we see on church buildings</h2>
<ul><li>Leaks at valleys and where the sanctuary roof meets towers, parapets and lower roofs.</li>
<li>Failed flashing around steeples, crosses and bell towers; water often shows up far from where it enters.</li>
<li>Ponding and worn membranes on flat-roofed additions.</li>
<li>Clogged gutters and downspouts on tall walls, leading to stained masonry and damaged fascia.</li>
<li>Ice dams over heated sanctuaries in cold climates. See <a href="/ice-dams/">ice dams</a>.</li></ul>
<h2>Planning the money</h2>
<p>Most congregations pay for a roof from reserves, a capital campaign, a loan or a mix. A good inspection report helps with all three because it shows what is urgent and what can wait.</p>
<ol><li><b>Prioritize by risk.</b> Active leaks over the sanctuary, electrical systems or organ come first. Worn but watertight sections can often wait a few years.</li>
<li><b>Phase the work.</b> Splitting the project by roof section can match a campaign's pledge schedule, as long as each phase ends watertight.</li>
<li><b>Ask about alternates.</b> Ask bidders to price options: repair vs. replace on the flat roofs, shingle vs. metal on the steep roof, coating vs. new membrane.</li>
<li><b>Check insurance first.</b> If a storm caused the damage, file before the work starts. See <a href="/roof-insurance-claim/">roof insurance claims</a>.</li></ol>
<h2>Scheduling around services</h2>
<p>Ask the roofer to work weekdays and keep the site clear and quiet for weekend services, weddings and funerals. Agree on a daily cleanup standard, where materials and dumpsters will sit, and how parking and entrances stay safe for preschool or weekday ministries.</p>
<h2>Questions to ask a church roofer</h2>
<ul><li>Have you worked on steeples, slate or copper, and can we see photos of that work?</li>
<li>Will you price each roof section separately so we can phase the project?</li>
<li>Who carries liability and workers' comp insurance on the crew, including any subcontractors?</li>
<li>What manufacturer and workmanship warranties come with each section, and are they transferable?</li>
<li>Will you provide a written maintenance plan after the job?</li></ul>
<p>Also read <a href="/choosing-a-roofer/">how to choose a roofer</a> and <a href="/roofing-contract/">what belongs in a roofing contract</a>.</p>
<h2>Get a free church roof inspection</h2>
<p>Bedrock Roof connects churches and nonprofits with independent local roofers for a <a href="#quote">free inspection and written quote</a>. Mention the building size, the roof types you know of, and any active leaks.</p>""",
 "Church roofing", "roofsky",
 [("How much does a church roof replacement cost?", "It varies more than most roofs because church buildings mix steep and flat sections, often at height. Ask for each section to be priced separately, plus access costs such as lifts or scaffolding, so you can compare bids and phase the work."),
  ("Should a church repair or replace a slate roof?", "If the slates themselves are sound, repairing flashing and replacing broken slates is usually far cheaper than a new roof. Slate can last many decades; flashing and fasteners usually fail first."),
  ("Can a church roof project be done in phases?", "Yes. Many congregations replace one roof section at a time to match their budget or campaign, as long as each phase leaves the building watertight and the joints between old and new sections are flashed properly."),
  ("Does insurance cover a church roof?", "Sudden storm damage such as hail or wind is often covered under a property policy, while wear and age usually are not. File the claim before repairs and document the damage with photos.")],
 "Steeples, slate, flat additions, phasing and paying for the work.",
 ["/slate-roof-cost/", "/commercial-roofing-contractor/", "/commercial-roof-budget/", "/roof-insurance-claim/"]),

# ---------------------------------------------------------------- SCHOOL
("/school-roofing/", "School Roof Replacement: Planning, Timing and Bids | Bedrock Roof", "School roof replacement: planning, timing and bids",
 "How schools and districts plan roof replacements: summer timing, public bidding, asbestos in old roofs, occupied-building safety and long-term roof plans.",
 "For facilities directors, private school administrators and charter operators: how to get a school roof replaced on time and on budget.",
 f"""<div class="callout quick"><b>Quick answer:</b> School roofs are usually large low-slope roofs (built-up, modified bitumen, TPO or EPDM) with many additions of different ages. The key constraints are <b>timing</b> (most work is squeezed into summer break), <b>procurement</b> (public schools usually must bid formally), and <b>hazardous materials</b> (older roofs and mastics can contain asbestos). Planning a year ahead is normal.</div>
<h2>Start with a roof asset plan</h2>
<p>Most campuses have several roof areas of different ages and systems. A roof asset plan maps every area with its system, age, condition and a recommended action (maintain, repair, restore or replace) and a year. It lets you replace the worst roofs first, spread capital spending, and back up budget requests with evidence. See <a href="/commercial-roof-budget/">commercial roof budgeting</a> and <a href="/commercial-roof-lifespan/">commercial roof lifespan</a>.</p>
<h2>Timing: working with the school calendar</h2>
<ul><li><b>Design and bidding</b> usually happen in winter and spring so a contract is in place before school lets out.</li>
<li><b>Materials lead times</b> for insulation, membranes and custom edge metal can stretch for weeks, so order early.</li>
<li><b>Summer installation</b> keeps crews away from students, but summer also brings storms and heat. Ask how the contractor will keep the building watertight each night.</li>
<li><b>Occupied work</b> during the school year is possible on some areas with fenced zones, controlled hours and no work above occupied rooms during odors or noisy tear-off.</li></ul>
<h2>Asbestos and old roofs</h2>
<p>Older built-up roofs, roofing felts, mastics and flashing cements can contain asbestos. The EPA's AHERA rules require K-12 schools to inspect for asbestos-containing building materials and keep a management plan. {_src(EPA_SCH)} Check your management plan and test suspect roof materials before tear-off; if asbestos is present, removal must follow federal, state and local rules, which affects cost and schedule.</p>
<h2>Bidding and specifications</h2>
<ul><li>Public schools usually must advertise and award to the lowest responsive, responsible bidder, so the specification decides quality. Name the system, thickness, insulation R-value, attachment, edge metal and warranty you require.</li>
<li>Many districts hire a roof consultant or architect to write specs and inspect the work.</li>
<li>Ask for a manufacturer's system warranty with periodic inspections, and require the installer to be certified by that manufacturer.</li>
<li>Prevailing wage, bonding and background-check requirements may apply; include them in the bid package so prices are comparable.</li></ul>
<h2>Systems that suit schools</h2>
<p>Durability under foot traffic (HVAC technicians, balls retrieved from roofs) matters. Thicker membranes, walkway pads to equipment, and protected roof access help. In hot climates, reflective membranes or coatings reduce cooling loads; the Department of Energy explains how cool roofs lower roof temperatures. {_src(DOE)} In California, nonresidential cool roof requirements apply to many reroofs. {_src(CEC)} {SP_COST}</p>
<h2>Repairs between replacements</h2>
<p>Leaks over classrooms get attention fast, but repeated patches on a failing roof waste money. If one area needs repairs every season, a moisture survey can show whether the insulation is saturated and replacement should move up the list. See <a href="/commercial-roof-leak/">commercial roof leaks</a>.</p>
<h2>Get a free school roof assessment</h2>
<p>Private schools, charter schools and districts can use Bedrock Roof to connect with an independent commercial roofer for a <a href="#quote">free inspection and quote</a>, useful for budget planning even before a formal bid.</p>""",
 "School roofing", "roofsky",
 [("When should a school roof be replaced?", "Most school roofs are replaced during summer break, with design and bidding in the winter and spring before. Plan about a year ahead for a large roof."),
  ("Do school roofs contain asbestos?", "Older built-up roofs, felts and mastics can. K-12 schools must keep an asbestos management plan under EPA's AHERA rules, and suspect roof materials should be tested before tear-off."),
  ("What roof system is best for a school?", "Common choices are TPO, EPDM, PVC, modified bitumen and built-up roofs. Durability under foot traffic, a strong manufacturer warranty, and reflective surfaces in hot climates are usually priorities."),
  ("Can a school roof be replaced while school is in session?", "Sometimes, on areas away from occupied rooms, with fenced work zones, controlled hours and odor control. Most districts still prefer summer for tear-off.")],
 "Summer timing, public bidding, asbestos and campus roof plans.",
 ["/commercial-roof-budget/", "/commercial-roof-lifespan/", "/commercial-roof-warranty/", "/commercial-roof-leak/"]),

# ---------------------------------------------------------------- APARTMENT
("/apartment-roofing/", "Apartment Building Roof Replacement Guide | Bedrock Roof", "Apartment building roof replacement: a guide for owners and managers",
 "Multifamily roof repair and replacement: pitched vs flat apartment roofs, resident notices, phasing, lenders and insurance, and comparing bids. Free quotes.",
 "For apartment owners, multifamily managers and small landlords: how to replace a roof over people's homes with as little disruption as possible.",
 f"""<div class="callout quick"><b>Quick answer:</b> Garden-style apartments usually have pitched shingle roofs, while mid-rise and urban buildings usually have flat membrane roofs. Either way, the biggest differences from a house are <b>scale</b> (often several buildings), <b>residents</b> (notice, safety and noise), and <b>money</b> (reserves, lenders and insurance). Get one inspection that covers every building, then decide which to replace now and which to repair.</div>
<h2>Know what's on your buildings</h2>
<ul><li><b>Pitched shingle roofs</b> on garden-style complexes: replaced building by building, like houses but with more ventilation, more penetrations (bath and dryer vents) and longer runs of gutter.</li>
<li><b>Flat roofs</b> on mid-rise buildings: TPO, EPDM, modified bitumen or built-up, with rooftop HVAC, exhaust fans and parapets. See <a href="/flat-roof-types/">flat roof types</a>.</li>
<li><b>Mansard and mixed roofs</b>: a steep shingled band around a flat center. The transition between the two is a common leak point.</li></ul>
<h2>Residents come first</h2>
<ul><li>Give written notice well before work begins, with dates, hours and what residents should do (move cars, secure balcony items, keep pets in).</li>
<li>Plan parking, dumpster and material staging so fire lanes and accessible routes stay open.</li>
<li>Ask the roofer for daily magnet sweeps for nails around buildings, walkways and parking areas.</li>
<li>On flat roofs, plan for odors from adhesives or hot asphalt near air intakes and windows.</li>
<li>Have a plan for leaks into units during the work: who residents call, and how fast someone responds.</li></ul>
<h2>Repair, restore or replace</h2>
<p>On a complex, roofs installed at the same time rarely age at the same rate. Sun exposure, tree cover and drainage make some fail early. Ask for a building-by-building condition report with photos so you can replace the worst first and repair the rest. For flat roofs, a moisture survey shows whether a coating or recover is still possible. See <a href="/commercial-roof-repair-or-replace/">repair or replace</a> and <a href="/commercial-roof-coatings/">roof coatings</a>. {SP_COST}</p>
<h2>Paying for it</h2>
<ul><li><b>Reserves and capital plans:</b> lenders and buyers look at roof age. A documented replacement plan helps refinancing and sale.</li>
<li><b>Insurance:</b> hail and wind damage across a complex can be a large claim. Document damage on every building before repairs start and keep the adjuster's estimate. See <a href="/commercial-roof-insurance-claim/">commercial roof insurance claims</a>.</li>
<li><b>Lender requirements:</b> some loans require lender approval for major capital work or specific contractor insurance. Check before you sign.</li></ul>
<h2>Comparing bids</h2>
<p>Ask every bidder to price the same scope per building: tear-off layers, decking replacement per sheet, underlayment, ventilation, flashing, gutters and warranty. For multi-building jobs, ask for a schedule showing how many buildings will be open at once. Read <a href="/roofing-estimate/">how to read a roofing estimate</a>.</p>
<h2>Get a free multifamily roof inspection</h2>
<p>Bedrock Roof connects apartment owners and property managers with independent roofers who handle multifamily work. <a href="#quote">Request a free inspection</a> and tell us how many buildings and what kind of roofs.</p>""",
 "Apartment roofing", "home3",
 [("How long does it take to reroof an apartment building?", "A single garden-style building with a shingle roof often takes a few days. A large complex or a mid-rise flat roof can take several weeks, depending on size, weather and how many buildings are worked at once."),
  ("Do residents have to leave during a roof replacement?", "Usually not. Residents normally stay home, but they should get written notice, move cars from work zones, and expect noise during working hours."),
  ("Should all buildings in a complex be reroofed at the same time?", "Not necessarily. Replacing the worst roofs first and repairing the rest can spread costs, though doing several at once may lower the price per building."),
  ("What roof is best for a flat apartment roof?", "TPO, EPDM, PVC and modified bitumen are all common. Drainage, rooftop equipment, foot traffic and local climate matter more than the brand.")],
 "Pitched vs flat multifamily roofs, resident notices and phasing.",
 ["/hoa-roof-replacement/", "/flat-roof-types/", "/commercial-roof-repair-or-replace/", "/roofing-estimate/"]),

# ---------------------------------------------------------------- RESTAURANT
("/restaurant-roofing/", "Restaurant Roofing: Grease, Exhaust Fans and Leaks | Bedrock Roof", "Restaurant roofing: grease, exhaust fans and leaks",
 "Why restaurant roofs fail early from kitchen exhaust grease, which membranes resist it, grease containment and repairs that keep the kitchen open.",
 "Kitchen exhaust is hard on roofs. What restaurant owners and landlords should know about grease damage, PVC roofs and keeping the doors open during repairs.",
 f"""<div class="callout quick"><b>Quick answer:</b> Grease blown out of kitchen exhaust fans settles on the roof and softens, swells and breaks down many roofing materials, especially EPDM rubber and asphalt-based roofs. The usual fixes are a <b>grease containment system</b> at each exhaust fan, regular fan and roof cleaning, and, when the roof is replaced, a <b>grease-resistant membrane such as PVC</b> around the kitchen area or across the whole roof.</div>
<h2>How grease damages a roof</h2>
<p>Commercial kitchen hoods pull hot, grease-laden air up through rooftop exhaust fans. Some grease escapes the filters and ductwork and drips or sprays from the fan onto the roof. Over time it:</p>
<ul><li>Softens and swells EPDM rubber and asphalt (modified bitumen, built-up, shingles), so seams open and the surface cracks.</li>
<li>Collects in low spots and drains, slowing drainage.</li>
<li>Becomes a fire risk when it builds up around the fan and on the roof.</li>
<li>Makes the roof slippery for anyone servicing equipment.</li></ul>
<p>PVC membranes resist grease and many chemicals, which is why they're commonly used on restaurants. {_src(ANGI_PVC)} Some TPO products are rated for limited grease exposure; ask the manufacturer what's covered by the warranty.</p>
<h2>Grease containment: the cheapest fix</h2>
<p>A grease containment unit sits under or around the exhaust fan and catches grease in absorbent filters before it reaches the roof. It needs regular filter changes, often scheduled with the hood cleaning company. Ask your hood cleaner and roofer to coordinate: cleaning the fan without containment can wash grease across the roof.</p>
<h2>Other restaurant roof trouble spots</h2>
<ul><li><b>Rooftop HVAC and make-up air units:</b> frequent service traffic wears paths in the membrane. Walkway pads help.</li>
<li><b>Many penetrations:</b> gas lines, flues, walk-in cooler condensers and signage all need proper flashing.</li>
<li><b>Condensate:</b> lines from refrigeration units that dump water onto the roof keep areas permanently wet.</li>
<li><b>Shared roofs:</b> in strip centers, the restaurant's grease can damage the whole roof, so leases often assign responsibility. See <a href="/retail-roofing/">retail and shopping center roofing</a>.</li></ul>
<h2>Repair or replace?</h2>
<p>If grease damage is limited to the area around the fans, a roofer can often cut out and replace that section with a grease-resistant membrane and add containment. If grease has spread across the roof or soaked into insulation, replacement is usually the better value. See <a href="/commercial-roof-repair-or-replace/">commercial roof repair or replace</a> and <a href="/tpo-vs-pvc/">TPO vs. PVC</a>.</p>
<h2>Keeping the restaurant open</h2>
<ul><li>Schedule noisy work and tear-off outside service hours where possible.</li>
<li>Protect the kitchen and dining room from debris; ask how the roofer will handle a surprise leak during service.</li>
<li>Keep make-up air intakes clear of adhesive fumes; some cold-applied or heat-welded systems produce fewer odors.</li>
<li>Coordinate with your HVAC and hood contractors if units must be lifted or disconnected.</li></ul>
<h2>Get a free restaurant roof inspection</h2>
<p>Bedrock Roof connects restaurant owners and landlords with independent commercial roofers for a <a href="#quote">free inspection and quote</a>. Mention how many exhaust fans you have and whether there's grease on the roof.</p>""",
 "Restaurant roofing", "metal",
 [("What is the best roof for a restaurant?", "PVC is widely used because it resists grease and many chemicals. Whatever the membrane, add grease containment at every kitchen exhaust fan and keep it maintained."),
  ("Does grease damage a roof?", "Yes. Kitchen exhaust grease softens and breaks down EPDM rubber and asphalt-based roofing, leading to cracks, open seams and leaks, and it creates a fire and slip hazard."),
  ("What is a rooftop grease containment system?", "It's a unit around or under a kitchen exhaust fan that catches grease in absorbent filters before it reaches the roof. Filters need regular replacement."),
  ("Who pays to fix grease damage on a shared roof?", "It depends on the lease. Many shopping center leases make the restaurant tenant responsible for grease containment and damage around its equipment.")],
 "Grease damage, PVC membranes and rooftop grease containment.",
 ["/tpo-vs-pvc/", "/commercial-roof-repair-or-replace/", "/commercial-roof-maintenance/", "/retail-roofing/"]),

# ---------------------------------------------------------------- RETAIL
("/retail-roofing/", "Retail and Shopping Center Roofing Guide | Bedrock Roof", "Retail and shopping center roofing: a guide for owners and tenants",
 "Strip mall and shopping center roofing: who pays under NNN leases and CAM, tenant HVAC damage, working around store hours, and repair vs replacement.",
 "For shopping center owners, landlords, property managers and retail tenants: how shared roofs get maintained, paid for and replaced.",
 f"""<div class="callout quick"><b>Quick answer:</b> Most strip malls and shopping centers have one large low-slope roof (TPO, EPDM, modified bitumen or built-up) shared by many tenants, each with its own rooftop HVAC. The landlord usually controls the roof, while the lease decides who pays: under many net leases, routine roof maintenance is passed through to tenants as common area maintenance (CAM), and replacement is treated as a capital cost. Read the lease before you schedule work.</div>
<h2>Who is responsible for the roof?</h2>
<ul><li><b>Triple-net (NNN) leases</b> often pass roof maintenance and repair costs to tenants through CAM charges, sometimes including a share of replacement amortized over time.</li>
<li><b>Gross or modified gross leases</b> usually leave the roof to the landlord.</li>
<li><b>Tenant-caused damage</b> (grease from a restaurant, a contractor cutting a hole for new equipment) is commonly the tenant's cost.</li>
<li><b>Roof warranties</b> can be voided by unauthorized penetrations, so most leases require landlord approval and an approved roofer for any rooftop work.</li></ul>
<p>Lease terms vary widely, so have counsel or your property manager check yours. This page is general information.</p>
<h2>Common shopping center roof problems</h2>
<ul><li><b>Tenant HVAC traffic:</b> each tenant hires its own HVAC company, and service techs damage membranes and leave panels and screws on the roof.</li>
<li><b>Unflashed penetrations:</b> new signs, satellite dishes, exhaust fans and gas lines added by tenants over the years.</li>
<li><b>Ponding at demising walls and additions</b> where buildings of different ages meet.</li>
<li><b>Parapets and storefront canopies:</b> coping and wall flashing failures put water into the walls and storefronts.</li>
<li><b>Leaks over sales floors</b> that damage merchandise and ceilings, and lead to tenant complaints and rent disputes.</li></ul>
<h2>A roof program for multi-tenant buildings</h2>
<ol><li>Keep a roof plan showing each tenant's equipment and roof areas.</li>
<li>Require roof access sign-in and approved contractors for all rooftop work.</li>
<li>Install walkway pads to every rooftop unit.</li>
<li>Inspect twice a year and after major storms; fix small issues before they become claims. See <a href="/commercial-roof-maintenance/">commercial roof maintenance</a>.</li>
<li>Track leaks by tenant space so you can see when an area needs replacement instead of patches.</li></ol>
<h2>Replacing a roof over open stores</h2>
<p>Tear-off is done in sections that are made watertight every night. Expect noise and some dust inside; ask the roofer how they'll protect merchandise and keep customer entrances and parking safe. Many centers replace roofs building by building, starting with the worst. {SP_COST} See <a href="/commercial-roof-replacement-cost/">commercial roof replacement cost</a>.</p>
<h2>For tenants</h2>
<p>If your space leaks, report it to the landlord in writing with photos and dates, and ask what the lease says about repair timing and rent abatement. Don't let your own contractor cut into the roof without approval.</p>
<h2>Get a free shopping center roof inspection</h2>
<p>Bedrock Roof connects retail owners and managers with independent commercial roofers for a <a href="#quote">free inspection and written quote</a>.</p>""",
 "Retail roofing", "metal",
 [("Who pays for the roof in a strip mall?", "It depends on the lease. Under many triple-net leases, routine roof maintenance is passed to tenants through CAM charges, while replacement is a landlord capital cost that may be partly passed through. Gross leases usually leave it to the landlord."),
  ("Can tenants hire their own roofer?", "Usually not without landlord approval. Unauthorized roof work can void the roof warranty, so most leases require an approved roofer."),
  ("Can a shopping center roof be replaced while stores stay open?", "Yes. Crews work in sections and make each area watertight every night, with protection for merchandise and safe customer access."),
  ("Why does my store's roof keep leaking?", "Common causes are damaged membrane around rooftop HVAC, unflashed penetrations from past tenants, failing parapet flashing and ponding water. A roofer can trace the source.")],
 "NNN leases, CAM, tenant HVAC damage and reroofing open stores.",
 ["/commercial-roof-maintenance/", "/commercial-roof-replacement-cost/", "/restaurant-roofing/", "/commercial-roof-leak/"]),

# ---------------------------------------------------------------- MEDICAL
("/medical-building-roofing/", "Medical Office and Healthcare Roofing Guide | Bedrock Roof", "Medical office and healthcare building roofing",
 "Roofing for medical offices, clinics, surgery centers and senior living: infection control, air intakes and odors, 24/7 operations and leak response.",
 "For practice owners, healthcare facility managers and senior living operators: how roof work is planned when patients are in the building.",
 f"""<div class="callout quick"><b>Quick answer:</b> Roof work on healthcare buildings follows the same basics as any commercial roof, plus three extras: <b>controlling dust and moisture</b> that could reach patient areas, <b>keeping fumes away from air intakes</b>, and <b>never leaving the building open</b> overnight. Low-odor systems, careful phasing and a written leak-response plan are standard asks.</div>
<h2>What's different about healthcare roofs</h2>
<ul><li><b>Air intakes everywhere.</b> Rooftop air handlers pull outside air into exam rooms, labs and operating rooms. Solvent adhesives, hot asphalt and torch work near intakes can bring odors inside. Heat-welded single-ply membranes and low-VOC adhesives reduce this; some facilities shut down or filter intakes during work.</li>
<li><b>Infection control.</b> Hospitals and surgery centers usually require an infection control risk assessment before construction that can release dust into the building, including roof work above ceilings.</li>
<li><b>Continuous operation.</b> Many facilities run around the clock. Work zones must be small enough to close up quickly if weather turns.</li>
<li><b>Sensitive equipment.</b> Imaging rooms, pharmacies and records areas can't tolerate a leak. Map them before work starts and schedule those areas for the best weather.</li></ul>
<h2>Choosing a roof system</h2>
<p>Single-ply membranes (TPO, PVC, EPDM) are common on medical office buildings and clinics because they install quickly with little odor when heat-welded or mechanically attached. Spray foam and coatings can restore an aging roof without tear-off, but spray work near intakes needs extra care. In hot climates, reflective roofs cut cooling loads on buildings that run HVAC constantly. {_src(DOE)} {SP_COST}</p>
<h2>Senior living and assisted living</h2>
<p>Residents are home all day, so noise, odors and safety around entrances matter. Plan resident notices, protected walkways, and quiet hours. Pitched shingle roofs on cottages and memory care buildings are replaced building by building.</p>
<h2>A leak response plan</h2>
<ol><li>Name a contractor who will respond to leaks within hours, not days.</li>
<li>Keep emergency supplies (tarps, buckets, plastic sheeting) on site.</li>
<li>Document the location, time and weather of every leak so the roofer can trace patterns.</li>
<li>Check ceiling tiles and insulation for wetness after leaks; wet materials can grow mold. See <a href="/commercial-roof-leak/">commercial roof leaks</a>.</li></ol>
<h2>Questions to ask bidders</h2>
<ul><li>Have you worked on occupied healthcare buildings, and what dust and odor controls do you use?</li>
<li>Which membrane and adhesive system do you propose near air intakes?</li>
<li>How large will each daily work zone be, and how fast can it be closed?</li>
<li>Can your crew meet our facility's background check and safety training requirements?</li></ul>
<h2>Get a free healthcare roof inspection</h2>
<p>Bedrock Roof connects medical practices and healthcare operators with independent commercial roofers for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Medical building roofing", "roofsky",
 [("Can a roof be replaced on an open medical office?", "Yes. Crews work in small zones that are sealed every night, use low-odor systems near air intakes, and schedule work around sensitive areas."),
  ("What roof system has the least odor?", "Heat-welded or mechanically attached single-ply membranes such as TPO and PVC generally produce less odor than hot asphalt, torch-applied or solvent-adhered systems."),
  ("Do hospitals need special approvals for roof work?", "Hospitals and surgery centers commonly require an infection control risk assessment before construction that could release dust, plus contractor safety and background requirements."),
  ("What should a clinic do when the roof leaks?", "Protect patients and equipment first, call a roofer for a temporary repair, and document the leak. Check wet ceiling tiles and insulation, since wet materials can grow mold.")],
 "Infection control, air intakes, odors and 24/7 operations.",
 ["/commercial-roof-leak/", "/commercial-single-ply-roof-cost/", "/commercial-roof-inspection/", "/commercial-roofing-contractor/"]),

# ---------------------------------------------------------------- OFFICE
("/office-building-roofing/", "Office Building Roof Repair and Replacement | Bedrock Roof", "Office building roof repair and replacement",
 "Roofing for office buildings: low-slope systems, rooftop equipment, energy code on reroofs, tenant disruption, lease responsibility and capital planning.",
 "For office owners, asset managers and building engineers: how to keep an office roof dry and plan replacement without upsetting tenants.",
 f"""<div class="callout quick"><b>Quick answer:</b> Most office buildings have low-slope membrane roofs crowded with HVAC equipment, and many have a mix of roof levels, plazas and parapets. A twice-yearly inspection program and fast repairs are the cheapest way to extend their life. When replacement comes, energy code insulation, rooftop equipment work and tenant disruption usually drive cost more than the membrane itself.</div>
<h2>Typical office roof systems</h2>
<ul><li><b>Single-ply (TPO, EPDM, PVC):</b> the most common choice on suburban office buildings. See <a href="/tpo-vs-epdm/">TPO vs. EPDM vs. PVC</a>.</li>
<li><b>Modified bitumen and built-up roofs:</b> on many older buildings; durable under foot traffic. See <a href="/modified-bitumen-vs-tpo/">modified bitumen vs. TPO</a>.</li>
<li><b>Plaza decks and green roofs:</b> waterproofing under pavers, soil or amenity decks. These are expensive to open up, so leaks there need specialist diagnosis.</li>
<li><b>Metal:</b> on low-rise office parks and flex buildings.</li></ul>
<h2>Rooftop equipment drives the job</h2>
<p>Office roofs carry large air handlers, cooling towers, exhaust fans and antennas. During replacement, units may need to be raised on new curbs to clear thicker insulation, which brings in mechanical and electrical contractors and crane lifts. Ask the roofer to coordinate those trades and to price curb work clearly. Replacing an HVAC unit near the end of its life at the same time as the roof avoids cutting into a new roof later.</p>
<h2>Energy code and cool roofs</h2>
<p>When a roof is replaced down to the deck, energy codes usually require current insulation levels, and some jurisdictions require reflective roofing. California applies cool roof rules to many nonresidential reroofs. {_src(CEC)} Better insulation and a reflective surface can lower energy costs for buildings with high cooling loads. {_src(DOE)} Insulation levels by state are in our <a href="/commercial-roof-replacement-cost/">commercial roof cost guide</a>, and reflectance rules for Florida, New York City and Philadelphia are in the <a href="/commercial-cool-roof/">cool roof guide</a>.</p>
<h2>Keeping tenants happy</h2>
<ul><li>Schedule noisy tear-off early in the morning or on weekends where possible.</li>
<li>Communicate dates, elevator and loading dock use, and parking changes in advance.</li>
<li>Watch for odors near fresh-air intakes; choose low-odor systems in occupied buildings.</li>
<li>Have a plan for leaks into suites, including after-hours contact numbers.</li></ul>
<h2>Budgeting and capital planning</h2>
<p>Asset managers usually plan roofs in a 10-year capital plan. A condition survey with remaining-life estimates by roof area helps you time replacement before leaks hurt leasing, and shows buyers and lenders the roof is managed. {SP_COST} See <a href="/commercial-roof-budget/">commercial roof budgeting</a>.</p>
<h2>Landlord or tenant: who pays for the roof?</h2>
<p>The lease decides, and repairing a roof is not the same as replacing it. A tenant who agreed to make roof repairs hasn't automatically agreed to buy a new roof, but a lease that also says the building must be returned in good condition can lead there. Attorneys suggest naming who pays for repair <i>and</i> who pays for replacement. <span class="src">Source: <a href="https://faegredrinker.com/en/insights/publications/2016/8/how-to-avoid-unexpected-maintenance-expenses-when-structuring-a-commercial-lease" rel="nofollow noopener">Faegre Drinker</a>.</span> Settle this before you collect bids, because it also decides who signs the contract and who talks to the insurer.</p>
<h2 id="solar">Does solar make sense on an office roof?</h2>
<p>Low, wide offices do best. A three-story building has three floors of lights and computers under one roof, so panels cover a smaller share of the bill. Here is the arithmetic for a 15,000 square foot roof:</p>
<table><thead><tr><th></th><th>One story (15,000 sq ft)</th><th>Three stories (45,000 sq ft)</th></tr></thead><tbody>
<tr><td>Electricity used in a year</td><td>About 198,000 kWh</td><td>About 594,000 kWh</td></tr>
<tr><td>Solar that fits</td><td>About 76 kW</td><td>About 76 kW</td></tr>
<tr><td>Solar made in a year</td><td>About 84,000 kWh</td><td>About 84,000 kWh</td></tr>
<tr><td>Share of use covered</td><td><b>About 42%</b></td><td><b>About 14%</b></td></tr></tbody></table>
<p>How we got there: offices of 10,001 to 100,000 square feet use about 13.2 kWh per square foot a year. A national lab study found about 49% of the roof on medium-size buildings suits solar, which works out to roughly 10 watts per usable square foot on a flat roof. We assumed 1,100 kWh a year per kW, below the 1,300 Pennsylvania's utility commission gives for ideal conditions in the southeast of the state. <span class="src">Source: <a href="https://www.eia.gov/consumption/commercial/data/2018/ce/pdf/c21.pdf" rel="nofollow noopener">EIA commercial building survey, Table C21</a>; <a href="https://nrel.gov/docs/fy16osti/65298.pdf" rel="nofollow noopener">NREL rooftop solar study, 2016</a>; <a href="https://www.PUC.pa.gov/media/2794/24_solar_electricity_faqs.pdf" rel="nofollow noopener">Pennsylvania PUC solar FAQ</a>.</span> Newer panels fit more power into the same space, and a roof crowded with air handlers fits less.</p>
<h3>Make the new roof solar-ready</h3>
<ul><li><b>Group the equipment.</b> When units go up on new curbs, move vents and small units together to leave one open, unshaded area.</li>
<li><b>Ask the engineer about both at once.</b> The same visit can check the new insulation, heavier rooftop units and a future array.</li>
<li><b>Run a conduit now.</b> A sealed path from the roof to the electrical room is simple while the roof is open.</li>
<li><b>Get the roof warranty holder's approval in writing</b> before panels go on.</li></ul>
<h3>Who gets the savings when tenants pay the electric bill?</h3>
<p>The owner pays for the panels, but the tenant sees the lower bill. One way around it is for the owner to keep the system and sell the power to the tenant below the utility's price. A Massachusetts shopping center owner did this with a 253 kW rooftop system that covers about 65% of one store's use. <span class="src">Source: <a href="https://betterbuildingssolutioncenter.energy.gov/implementation-models/regency-centers-landlord-retailer-ppa-enables-rooftop-solar" rel="nofollow noopener">U.S. DOE Better Buildings</a>.</span> Another is to use the power for shared loads such as lobbies, elevators and central air. States regulate power sales to tenants, so ask your utility and attorney first.</p>
<h3>Dates and rules to know</h3>
<ul><li><b>Federal credit:</b> 30% for systems under 1 megawatt (AC), but a project that starts construction now must be running by December 31, 2027. <span class="src">Source: <a href="https://www.law.cornell.edu/uscode/text/26/48E" rel="nofollow noopener">26 U.S.C. &sect; 48E</a>; <a href="https://www.irs.gov/pub/irs-drop/n-25-42.pdf" rel="nofollow noopener">IRS Notice 2025-42</a>.</span></li>
<li><b>New York City:</b> most buildings over 25,000 square feet face emissions limits under Local Law 97, with a penalty of $268 per ton over the limit. A roof project is a good time to look at insulation and solar together. <span class="src">Source: <a href="https://www.nyc.gov/site/buildings/dob/pr-ll97-improve-sustainability.page" rel="nofollow noopener">NYC Department of Buildings, April 2026</a>.</span></li>
<li><b>Other states:</b> net metering limits from Florida to Massachusetts are in our <a href="/commercial-roof-replacement-cost/#solar">commercial roof and solar guide</a>.</li></ul>
<p class="chips"><a class="chip" href="#quote" data-pre="comsolar">Price an office roof with solar &rarr;</a></p>
<h2>Get a free office roof inspection</h2>
<p>Bedrock Roof connects office owners and managers with independent commercial roofers for a <a href="#quote">free inspection and written quote</a>.</p>""",
 "Office building roofing", "roofsky",
 [("How often should an office roof be inspected?", "Twice a year, usually spring and fall, and after major storms. Regular inspections catch damaged flashing, clogged drains and equipment-related damage early."),
  ("Why do HVAC units add cost to an office reroof?", "Thicker code-required insulation often means raising units on new curbs, which needs mechanical and electrical contractors and sometimes a crane."),
  ("Do office roofs have to meet energy code when replaced?", "Usually, yes. A roof removed down to the deck generally must meet current insulation requirements, and some areas also require reflective roofing."),
  ("How much of an office's power can rooftop solar cover?", "It depends on the number of floors. By our estimate, a 15,000 square foot roof could cover about 42% of the yearly electricity for a one-story office in the Philadelphia area, but only about 14% for a three-story office under the same roof."),
  ("Does the landlord or the tenant pay for a new office roof?", "The lease decides. Agreeing to repair a roof doesn't automatically mean agreeing to replace it, so the lease should name who pays for each."),
  ("Can tenants stay during an office roof replacement?", "Yes. Most office roofs are replaced over occupied buildings, with work zones sealed nightly and noisy tasks scheduled to minimize disruption.")],
 "Rooftop equipment, energy code, tenants and capital plans.",
 ["/commercial-roof-budget/", "/commercial-cool-roof/", "/commercial-roof-inspection/", "/modified-bitumen-vs-tpo/"]),

# ---------------------------------------------------------------- HOTEL
("/hotel-roofing/", "Hotel Roof Replacement and Repair Guide | Bedrock Roof", "Hotel and motel roof replacement and repair",
 "Roofing for hotels and motels: guest noise and odor, occupancy-based scheduling, brand standards, rooftop amenities, hurricanes and fast leak response.",
 "For hotel owners, GMs and engineering teams: how to replace or repair a roof without hurting reviews and occupancy.",
 f"""<div class="callout quick"><b>Quick answer:</b> Hotels need roofs replaced with almost no guest impact. That means scheduling around occupancy, choosing quiet and low-odor installation methods, phasing work so only a few rooms below the work zone are affected at a time, and having a fast leak-response plan. Motels and limited-service hotels often have pitched shingle or metal roofs; larger hotels usually have low-slope membrane roofs.</div>
<h2>Plan around occupancy</h2>
<ul><li>Use your occupancy forecast to schedule tear-off in the slowest weeks of the year.</li>
<li>Block rooms directly under the active work zone when noise is highest, and rotate as crews move.</li>
<li>Limit noisy work to daytime hours that don't overlap with late checkouts and early check-ins where possible.</li>
<li>Coordinate deliveries, cranes and dumpsters away from the entrance, pool and guest parking.</li></ul>
<h2>Noise and odor control</h2>
<p>Tear-off is the loudest phase, and some systems smell more than others. Mechanically attached or heat-welded single-ply membranes generally produce less odor than hot asphalt or solvent adhesives. Keep work away from fresh-air intakes for guest corridors. See <a href="/commercial-single-ply-roof-cost/">single-ply roof costs</a>.</p>
<h2>Hotel-specific roof features</h2>
<ul><li><b>PTAC and rooftop units:</b> many penetrations and condensate lines.</li>
<li><b>Rooftop bars, pools and amenity decks:</b> waterproofing under pavers or pool decks needs specialist work and careful flood testing.</li>
<li><b>Signage and antennas:</b> brand signs and cell equipment must be flashed correctly and coordinated with their owners.</li>
<li><b>Laundry and kitchen exhaust:</b> lint and grease can damage membranes. See <a href="/restaurant-roofing/">restaurant roofing</a>.</li></ul>
<h2>Storm and hurricane areas</h2>
<p>Coastal hotels should confirm the new roof meets local wind uplift requirements, and keep records of the installation for insurers. In Florida, the High-Velocity Hurricane Zone and statewide code rules affect system choice. See <a href="/hurricane-roof-preparation/">hurricane roof preparation</a> and <a href="/wind-mitigation-inspection/">wind mitigation inspections</a>.</p>
<h2>Leaks hurt reviews</h2>
<p>A single leak into a guest room means comped nights and bad reviews. Train engineering staff to report leaks with room numbers and photos, keep a roofer on call, and track repeat locations. Recurring leaks in one wing usually mean that area is due for replacement. {SP_COST}</p>
<h2>Brand and franchise requirements</h2>
<p>Franchise property improvement plans sometimes call for roof work on a deadline. Check whether your brand has preferred specifications or vendors before bidding.</p>
<h2>Get a free hotel roof inspection</h2>
<p>Bedrock Roof connects hotel and motel owners with independent commercial roofers for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Hotel roofing", "roofsky",
 [("Can a hotel stay open during a roof replacement?", "Yes. Most hotels stay open, blocking only the rooms under the active work zone and scheduling the loudest work during low occupancy."),
  ("What roof system is quietest to install on a hotel?", "Mechanically attached or heat-welded single-ply membranes are generally quieter and lower-odor than hot asphalt or torch-applied systems, though tear-off is noisy with any system."),
  ("How do hotels handle roof leaks?", "Move the guest, protect the room, call a roofer for a temporary repair, and log the room number and conditions. Repeat leaks in one area often mean replacement is due."),
  ("Do rooftop pools and decks need special roofing?", "Yes. Waterproofing under pools, pavers and amenity decks is a specialty and is usually flood tested before finishes go back on.")],
 "Occupancy scheduling, noise, odors and guest-room leaks.",
 ["/commercial-single-ply-roof-cost/", "/hurricane-roof-preparation/", "/commercial-roof-leak/", "/commercial-roof-warranty/"]),

# ---------------------------------------------------------------- INDUSTRIAL
("/industrial-roofing/", "Industrial and Manufacturing Plant Roofing | Bedrock Roof", "Industrial and manufacturing plant roofing",
 "Roofing for factories and industrial plants: chemical and heat exhaust, metal retrofit, insurer roof requirements, heavy equipment and shutdown planning.",
 "For plant managers and industrial owners: roofs that face exhaust, heat and heavy equipment, and how to replace them without stopping production.",
 f"""<div class="callout quick"><b>Quick answer:</b> Industrial roofs face things office roofs don't: chemical and oil-laden exhaust, process heat, vibration and heavy rooftop equipment. Match the membrane to what the roof is exposed to (PVC and some TPO products resist many chemicals and oils; metal suits large pre-engineered buildings), confirm your property insurer's roof requirements before choosing a system, and plan work around production schedules.</div>
<h2>Exposure decides the system</h2>
<ul><li><b>Chemical and oil exhaust:</b> ask the membrane manufacturer for a chemical resistance chart and confirm your exposure is covered by the warranty. PVC is often chosen for grease and chemical resistance. {_src(ANGI_PVC)}</li>
<li><b>Process heat:</b> hot exhaust stacks need proper curbs, clearances and heat-resistant flashing.</li>
<li><b>Metal dust and debris:</b> abrasive particles wear coatings and membranes; walkways and regular cleaning help.</li>
<li><b>Vibration:</b> equipment vibration can loosen fasteners and crack flashing; isolate equipment and inspect more often.</li></ul>
<h2>Insurance requirements</h2>
<p>Many industrial properties are insured by carriers that require specific tested roof assemblies for wind uplift and fire. Before you buy a roof, ask your insurer and your roofer to confirm the assembly, attachment pattern and edge metal meet the policy's requirements. Getting this wrong can mean redoing work or losing coverage.</p>
<h2>Metal roofs and retrofits</h2>
<p>Pre-engineered metal buildings are common in manufacturing. Old exposed-fastener roofs can often be restored with new fasteners, seam sealant and coating, or retrofitted with new metal or single-ply over the existing panels, keeping the plant dry during the work. {_src(MCA)} See <a href="/commercial-metal-roof/">commercial metal roofs</a>.</p>
<h2>Working around production</h2>
<ol><li>Map processes under each roof area and identify zones that can't tolerate dust or water.</li>
<li>Schedule the most sensitive areas for planned shutdowns or the best weather window.</li>
<li>Agree on hot work permits for any torch or welding work.</li>
<li>Require the roofer to follow your site safety program, including fall protection and lockout of rooftop equipment. {_src(OSHA)}</li></ol>
<h2>Repair, recover or replace</h2>
<p>A moisture survey shows whether insulation is wet. Codes generally don't allow a recover over a water-soaked roof or one with two existing coverings. {_src(BEO)} {SP_COST} See <a href="/commercial-roof-repair-or-replace/">commercial roof repair or replace</a>.</p>
<h2>Get a free industrial roof inspection</h2>
<p>Bedrock Roof connects plant managers and industrial owners with independent commercial roofers for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Industrial roofing", "metal",
 [("What is the best roof for a factory?", "It depends on exposure. Metal suits many pre-engineered buildings; PVC or chemical-resistant TPO suits roofs exposed to oils and chemical exhaust. Always confirm your exposure is covered by the warranty."),
  ("Does my insurer care what roof I install?", "Often, yes. Many industrial property insurers require tested roof assemblies for wind and fire. Confirm the assembly with your carrier before you sign."),
  ("Can a plant roof be replaced without shutting down?", "Usually. Crews work in sections, schedule sensitive areas for shutdowns or good weather, and keep each section watertight every night."),
  ("Can a metal factory roof be restored instead of replaced?", "If rust is surface-level and the panels are sound, new fasteners, seam treatment and an elastomeric coating can extend its life. A retrofit over the old panels is another option.")],
 "Chemical exhaust, insurer requirements and metal retrofits.",
 ["/commercial-metal-roof/", "/tpo-vs-pvc/", "/commercial-roof-repair-or-replace/", "/warehouse-roofing/"]),

# ---------------------------------------------------------------- SELF-STORAGE
("/self-storage-roofing/", "Self-Storage Facility Roofing Guide | Bedrock Roof", "Self-storage facility roofing",
 "Roofing for self-storage: metal roofs on many low buildings, condensation in unheated units, leaks and tenant claims, coatings and phased replacement.",
 "For self-storage owners and operators: how to keep units dry across many buildings and budget roof work across a whole facility.",
 f"""<div class="callout quick"><b>Quick answer:</b> Most self-storage facilities have many long, low buildings with <b>metal roofs</b>, plus a climate-controlled building that may have a flat membrane roof. Leaks into units mean damaged customer goods and complaints, and condensation dripping from the underside of unheated metal roofs can look like a leak. Fastener maintenance, coatings and building-by-building replacement are the main tools.</div>
<h2>Leak or condensation?</h2>
<p>Warm, humid air meets the cold underside of a metal roof and condenses, then drips onto stored items. It happens most on cool nights after warm, humid days and in buildings without a vapor barrier or insulation under the panels. Real leaks follow rain; condensation can appear on dry days. A roofer can check fasteners and laps, and solutions for condensation include insulation with a vapor retarder or anti-condensation backing on new panels. See <a href="/attic-condensation-vs-roof-leak/">condensation under roofs</a>.</p>
<h2>Common metal roof problems at storage facilities</h2>
<ul><li>Fasteners backing out or washers drying out, leaving pinholes over units.</li>
<li>Rust at panel ends, laps and gutters.</li>
<li>Low-slope runs where water backs up under laps.</li>
<li>Gutters and downspouts overflowing onto drive aisles and doors.</li>
<li>Hail dents; some insurers treat cosmetic hail damage on metal differently from functional damage, so read your policy.</li></ul>
<h2>Restore, coat or replace?</h2>
<p>If panels are sound with surface rust, replacing fasteners, sealing laps and applying an elastomeric coating can extend life at a fraction of replacement. If rust has perforated panels across a building, replacement or a retrofit over the old roof is better. Research for the Metal Construction Association suggests modern unpainted Galvalume roofs can last over 60 years with good practices. {_src(MCA60)} See <a href="/commercial-metal-roof/">commercial metal roofs</a> and <a href="/silicone-vs-acrylic-roof-coating/">silicone vs. acrylic coatings</a>.</p>
<h2>Planning across many buildings</h2>
<ol><li>Rate every building's roof condition with photos.</li>
<li>Prioritize buildings with active leaks and high-value climate-controlled units.</li>
<li>Bundle similar buildings into one contract for better pricing.</li>
<li>Notify affected tenants before work starts and keep drive aisles open.</li></ol>
<h2>Get a free storage facility roof inspection</h2>
<p>Bedrock Roof connects self-storage owners with independent commercial roofers for a <a href="#quote">free inspection and quote</a>. Tell us how many buildings and roof types.</p>""",
 "Self-storage roofing", "metal",
 [("Why is water dripping in my storage units when it hasn't rained?", "Likely condensation: humid air condenses on the cold underside of metal roof panels. Insulation with a vapor retarder or anti-condensation panel backing helps."),
  ("Can old metal storage roofs be coated?", "Yes, if panels are sound. Replacing fasteners, sealing laps and applying an elastomeric coating is a common, lower-cost way to extend life."),
  ("How long do metal roofs on storage buildings last?", "Well-built metal roofs can last decades. Research for the Metal Construction Association found modern unpainted Galvalume roofs can exceed 60 years with best practices."),
  ("Should all storage buildings be reroofed at once?", "Not necessarily. Rate each building, fix the worst first, and bundle similar buildings into one contract for better pricing.")],
 "Metal roofs, condensation in units and multi-building plans.",
 ["/commercial-metal-roof/", "/silicone-vs-acrylic-roof-coating/", "/attic-condensation-vs-roof-leak/", "/warehouse-roofing/"]),

# ---------------------------------------------------------------- BARN / AG
("/barn-roofing/", "Barn and Farm Building Roofing: Metal, Repairs, Costs | Bedrock Roof", "Barn and farm building roofing",
 "Barn, pole barn and farm building roofs: metal panels, condensation, livestock ammonia corrosion, wind damage, repairs and replacement planning.",
 "For farmers, ranchers and rural owners: what wears out barn and outbuilding roofs, and how to repair or replace them.",
 f"""<div class="callout quick"><b>Quick answer:</b> Most barns and post-frame (pole) buildings have exposed-fastener steel roofs. They're economical and fast to install, but they need fastener maintenance, and roofs over livestock face extra corrosion from ammonia and moisture. Condensation under the panels, wind damage at edges and rust at the eaves are the most common problems.</div>
<h2>Common barn roof problems</h2>
<ul><li><b>Condensation:</b> warm, moist air from animals or stored crops condenses on cold steel and drips, rusting panels and purlins from below. Ventilation (ridge vents, eave openings) and condensation-control backing on new panels help.</li>
<li><b>Ammonia corrosion:</b> manure gases plus moisture attack steel coatings in livestock barns. Better ventilation and panels with corrosion-resistant coatings or liners extend life.</li>
<li><b>Fastener failure:</b> rubber washers dry out and screws loosen with thermal movement, causing pinhole leaks. Replacing screws with oversized ones is a routine repair.</li>
<li><b>Wind damage:</b> lifted edges and ridge caps are the first to go. Wind can peel panels from the eave if fasteners are corroded.</li>
<li><b>Old roofs:</b> cedar shakes, asphalt rolled roofing or very old corrugated metal on historic barns.</li></ul>
<h2>Repair, restore or replace?</h2>
<ul><li><b>Repair:</b> replace damaged panels, ridge caps and failed fasteners.</li>
<li><b>Restore:</b> on sound panels with surface rust, clean, treat rust, replace fasteners and apply a coating.</li>
<li><b>Replace or overlay:</b> when rust has eaten through or purlins are weak. New metal can sometimes go over old metal on added purlins, avoiding tear-off. {_src(MCA)}</li></ul>
<p>See <a href="/aluminum-vs-steel-roof/">aluminum vs. steel roofing</a> and <a href="/metal-roof-cost/">metal roof cost</a>.</p>
<h2>Historic barns</h2>
<p>Some barns are historic structures worth preserving. Check whether state barn preservation programs or local grants exist, and ask roofers experienced with older timber framing to inspect rafters before adding weight.</p>
<h2>Safety</h2>
<p>Barn roofs are often steep, high and slippery, and older roofs may have translucent panels that won't hold a person. Falls through skylight panels are a known hazard. {_src(OSHA)} Hire insured crews and don't walk an old barn roof yourself.</p>
<h2>Insurance</h2>
<p>Farm policies vary. Check whether outbuildings are covered for wind and hail, at replacement cost or actual cash value, before a storm season. See <a href="/recoverable-depreciation/">ACV vs. replacement cost</a>.</p>
<h2>Get a free barn roof inspection</h2>
<p>Bedrock Roof connects rural owners with independent roofers who work on metal and agricultural buildings. <a href="#quote">Request a free quote</a> and tell us the building size and what it's used for.</p>""",
 "Barn roofing", "metal",
 [("What is the best roof for a barn?", "Exposed-fastener steel is the most common because it's economical and fast to install. In livestock barns, choose corrosion-resistant coatings and plan ventilation to control ammonia and condensation."),
  ("Why is my barn roof dripping inside?", "Often condensation: warm, moist air from animals or crops condenses on cold steel. Ventilation and condensation-control backing on panels help. Loose fasteners are the other common cause."),
  ("Can you put new metal over an old barn roof?", "Often, by adding purlins over the old roof and installing new panels on top, if the framing is sound and can carry the extra weight."),
  ("How often do barn roof screws need replacing?", "Inspect every few years. Washers dry out and screws loosen over time, especially on older roofs; replacing failed fasteners prevents pinhole leaks.")],
 "Pole barns, condensation, ammonia corrosion and wind damage.",
 ["/aluminum-vs-steel-roof/", "/metal-roof-cost/", "/wind-damage-roof/", "/self-storage-roofing/"]),
]

# Building types listed on the commercial hub (path, short label)
BUILDING_TYPES = [(g[0], g[6]) for g in G7A]
