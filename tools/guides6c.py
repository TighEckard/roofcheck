"""Commercial roofing guides, batch 6C (added 2026-12-02). For building owners, property managers,
facility managers, HOA boards and apartment owners. Specific figures are cited inline; where no
source was verified, the text describes drivers instead of giving numbers."""

# Each: (path, title tag, h1, meta description, intro, body html, crumb, photo key, faq list, guide-list blurb, related paths)

_GAF_LIFE = '<a href="https://www.gaf.com/en-us/blog/commercial-roofing/what-is-the-lifespan-of-a-commercial-roof-understanding-how-roofs-age-over-time-281474980497101" rel="nofollow noopener">GAF</a>'
_BE_RECOVER = '<a href="https://www.buildingenclosureonline.com/articles/84345-roofing-code-recovering-versus-replacement" rel="nofollow noopener">Building Enclosure</a>'
_IIBEC_DRAIN = '<a href="https://iibec.org/secondary-drainage-ponding-requirements-ibc-iebc/" rel="nofollow noopener">IIBEC</a>'
_PMMAG = '<a href="https://www.pmmag.com/articles/105852-secondary-roof-drainage-an-essential-of-good-design" rel="nofollow noopener">Plumbing &amp; Mechanical</a>'
_FEMA_SNOW = '<a href="https://www.govinfo.gov/content/pkg/GOVPUB-HS5_100-PURL-gpo59955/pdf/GOVPUB-HS5_100-PURL-gpo59955.pdf" rel="nofollow noopener">FEMA P-957, Snow Load Safety Guide</a>'
_IBHS_COMM = '<a href="https://ibhs.org/wp-content/uploads/Commercial-Roofs-Best-Practices.pdf" rel="nofollow noopener">IBHS commercial roof best practices</a>'
_IBHS_SPF = '<a href="https://ibhs.org/guidance/ricowi-roof-guide-spray-foam/" rel="nofollow noopener">IBHS / RICOWI roof guide</a>'
_BE_EPDM = '<a href="https://www.buildingenclosureonline.com/articles/82472-long-term-service-life-study-of-epdm" rel="nofollow noopener">Building Enclosure</a>'
_ANGI_SPF = '<a href="https://www.angi.com/articles/how-long-spray-foam-roof-lasts.htm" rel="nofollow noopener">Angi</a>'
_IJ_CP1036 = '<a href="https://www.insurancejournal.com/magazines/mag-features/2026/09/07/883930.htm" rel="nofollow noopener">Insurance Journal</a>'
_BI_OLDROOF = '<a href="https://www.businessinsurance.com/article/20220816/NEWS06/912351810/Insurers-increase-scrutiny-of-older-commercial-building-roofs" rel="nofollow noopener">Business Insurance</a>'
_NAIC_BI = '<a href="https://content.naic.org/insurance-topics/business-interruption-and-business-owner-policy" rel="nofollow noopener">NAIC</a>'
_INSUREON = '<a href="https://www.insureon.com/insurance-glossary/wind-hail-deductible" rel="nofollow noopener">Insureon</a>'
_PC360_DED = '<a href="https://www.propertycasualty360.com/fcs/2012/05/16/wind-or-hail-percentage-deductible-calculations/" rel="nofollow noopener">PropertyCasualty360 (FC&amp;S)</a>'

_CP0010 = '<a href="https://www.propertyinsurancecoveragelaw.com/wp-content/uploads/2023/12/CP-00-10-10-12-Building-and-Personal-Property-Coverage-Form.pdf" rel="nofollow noopener">ISO form CP 00 10 10 12</a>'

_CAI_CA = '<a href="https://www.caionline.org/advocacy/advocacy-priorities-overview/reserve-requirements-and-funding/reserve-requirements-california/" rel="nofollow noopener">Community Associations Institute (California Civil Code 5550)</a>'
_FL_SIRS = '<a href="https://flsenate.gov/Session/Bill/2022D/5D/Analyses/h0005Dz1.APC.PDF" rel="nofollow noopener">Florida House bill analysis, CS/HB 5D (2022)</a>'

_SH_EMR = '<a href="https://safetyandhealthmagazine.com/articles/screening-for-safety" rel="nofollow noopener">Safety+Health magazine (National Safety Council)</a>'
_OSHA_FALLS = '<a href="https://www.osha.gov/stop-falls" rel="nofollow noopener">OSHA</a>'

G6C = [
# ---------------------------------------------------------------- 1
("/commercial-roof-repair-or-replace/", "Repair, Restore or Replace a Commercial Roof? | Bedrock Roof",
 "Should you repair, restore or replace a commercial roof?",
 "How to decide between repairing, coating or replacing a commercial flat roof: how much is damaged, wet insulation, roof age, code limits and budget.",
 "A practical decision guide for owners, property managers and HOA boards facing a worn or leaking low-slope roof.",
 """<div class="callout quick"><b>Quick answer:</b> Repair when the problem is isolated and the insulation underneath is dry. Restore (coat or recover) when the membrane is aging but still mostly watertight and a moisture survey shows the insulation is mostly dry. Replace when wet insulation is widespread, the deck is damaged, leaks keep coming back across the roof, or the roof already has two layers. Model building codes do not allow a new roof over one that is water soaked or already has two or more roof coverings. <span class="src">Source: IBC reroofing rules, as summarized by """ + _BE_RECOVER + """.</span></div>
<h2>The three options, defined</h2>
<p>Every commercial roof decision comes down to three paths, and they cost very different amounts.</p>
<ul>
<li><b>Repair:</b> fix a specific problem, such as a split seam, a failed flashing at an HVAC curb, a puncture or a clogged drain. The rest of the roof stays as it is.</li>
<li><b>Restore:</b> clean, repair and then cover the existing membrane with a liquid-applied <a href="/commercial-roof-coatings/">roof coating</a>, or install a new membrane over the old one (a <a href="/commercial-roof-recover/">roof recover</a>). The existing insulation stays in place, so it has to be dry.</li>
<li><b>Replace:</b> tear the roof down to the deck, fix the deck, add new insulation (often more than before, to meet energy code) and install a new system.</li>
</ul>
<h2>Question 1: how much of the roof is wet or damaged?</h2>
<p>The single most important number is how much of the insulation is wet, not how old the roof looks. Wet insulation loses much of its insulating value, adds weight, can rust a steel deck or rot wood, and will not hold a coating or new membrane well.</p>
<ul>
<li>Ask for a <b>moisture survey</b>: infrared scan, capacitance or nuclear meter, backed up by a few core cuts. These map wet areas so you are not guessing.</li>
<li>The model International Building Code does not set a percentage limit, but some state and local codes do. A common local rule says that if more than about 25 percent of the roof area is wet, the whole roof must be replaced. <span class="src">Source: """ + _BE_RECOVER + """.</span> Florida has its own version, explained <a href="#rule25">below</a>.</li>
<li>Small, scattered wet areas can be cut out and replaced as part of a restoration. Large, connected wet areas usually point to replacement.</li>
</ul>
<h2>Question 2: what does the code allow?</h2>
<p>Under the IBC reroofing rules, all existing layers must be removed (no recover allowed) when the existing roof is water soaked or deteriorated so it can't serve as a base, or when the roof already has two or more applications of any type of roof covering. <span class="src">Source: """ + _BE_RECOVER + """.</span> Your state or city may adopt a different edition or add amendments, and a permit is usually required for a recover or replacement.</p>
<p>Tearing off to the deck can also bring in today's energy code. In Philadelphia, for example, if insulation above the deck is removed or has to be replaced, the new insulation must meet the R-value for new construction. The city allows less only where parapets, curbs, window sills or door thresholds leave no room for the extra thickness. <span class="src">Source: <a href="https://www.phila.gov/media/20250519125910/PB_004_FAQ-Roof-Covering-Replacement_-Energy-Code-2021-code.pdf" rel="nofollow noopener">Philadelphia L&amp;I roof replacement energy code FAQ</a>.</span> Raised insulation can mean taller curbs and edge metal, so ask bidders to price that now rather than as a change order.</p>
<h3 id="rule25">Florida's 25 percent rule, and the exception most owners miss</h3>
<p>Florida's existing-building code says no more than 25 percent of a roof area or roof section can be repaired, replaced or recovered in any 12 months unless the whole roof or section conforms to the code. But state law makes an exception: if the roof was built, repaired or replaced to the <b>2007 Florida Building Code or later</b>, only the part you are working on has to meet the current code, even when it is more than 25 percent. The 2007 edition took effect March 1, 2009. <span class="src">Sources: <a href="https://m.flsenate.gov/statutes/553.844" rel="nofollow noopener">Fla. Stat. 553.844(5)</a>; <a href="https://jsheld.com/insights/articles/florida-building-code-25-rule-roofing" rel="nofollow noopener">J.S. Held on Florida Building Code 706.1.1</a>.</span></p>
<p>So before you accept "the code says you need a whole new roof," find the last roof permit and its date. Also ask where the roof <b>sections</b> begin and end. Parapets, expansion joints and changes in height or roof type can divide one building into several sections, and the rule is applied to each.</p>
<h2>Question 3: how old is the roof compared with its expected life?</h2>
<p>Age alone doesn't decide it, but it changes the math. A 5-year-old membrane with one bad seam is a repair. The same seam on a roof near the end of its typical life is a warning that more failures are coming. See <a href="/commercial-roof-lifespan/">how long commercial roofs last</a> for typical ranges by system.</p>
<p>A simple way to compare options is <b>cost per year of added life</b>: divide each option's price by the number of years the contractor expects it to add, then compare. A cheaper option that qualifies can win, and it can also lose.</p>
<table><thead><tr><th>10,000 sq ft single-ply roof</th><th>National price range</th><th>If it lasts</th><th>Cost per year</th></tr></thead><tbody>
<tr><td>Recover over a dry, sound roof</td><td>$41,500 to $64,500</td><td>15 years</td><td>$2,767 to $4,300</td></tr>
<tr><td>Recover that fails early because wet insulation was missed</td><td>$41,500 to $64,500</td><td>5 years</td><td>$8,300 to $12,900</td></tr>
<tr><td>Tear-off with new insulation</td><td>$94,000 to $154,000</td><td>25 years</td><td>$3,760 to $6,160</td></tr>
</tbody></table>
<p class="small">Our arithmetic. Prices are 2026 national single-ply averages of $4.15 to $6.45 (recover) and $9.40 to $15.40 (tear-off) per square foot from <a href="https://roofobservations.com/single-ply-roof-cost-guide/" rel="nofollow noopener">Roof Observations</a>. The years are examples: swap in what your bidder will put in writing.</p>
<p>The middle row is why a moisture survey is worth paying for before you choose the cheaper job.</p>
<h2 id="solar">Question 4: will you want solar on this roof?</h2>
<p>Solar changes the answer, because the roof has to outlast the panels sitting on it. Arrays have a useful life of up to 25 years or more, so a repair or coating that buys 8 or 10 years may leave you paying to lift the array off for a new roof. <span class="src">Source: <a href="https://www.gaf.com/en-us/blog/building-science/roof-design-considerations-when-incorporating-solar-49b20371-7654-49fd-9cf6-244ef3df979d" rel="nofollow noopener">GAF</a>.</span></p>
<ul>
<li><b>Roof is young and dry:</b> repair it, then have the array designed around it.</li>
<li><b>Roof is dry but aging:</b> compare a recover or replacement now with the cost of removing the array later. Don't put panels on a roof you plan to replace within their life.</li>
<li><b>Roof is under a manufacturer guarantee:</b> get written approval first. GAF, for one, reviews the solar documents and inspects before and after the panels go on, at $600 a visit, or the guarantee is at risk. <span class="src">Source: <a href="https://www.gaf.com/en-us/document-library/documents/technical-bulletins-&amp;-notes/c-01-solar-installations-and-gaf-guaranteed-roofing-systems-guidelines.pdf" rel="nofollow noopener">GAF bulletin C-01</a>.</span></li>
<li><b>Structure:</b> ballasted arrays can add up to 5 pounds per square foot. New roof layers use up some of the same spare capacity, so have an engineer look at both together. <span class="src">Source: <a href="https://www.gaf.com/en-us/blog/building-science/roof-design-considerations-when-incorporating-solar-49b20371-7654-49fd-9cf6-244ef3df979d" rel="nofollow noopener">GAF</a>.</span></li>
</ul>
<p class="chips"><a class="chip" href="#quote" data-pre="comsolar">Get the roof checked for solar first &rarr;</a></p>
<h2>Decision table</h2>
<table><thead><tr><th>What you find</th><th>Usually points to</th><th>Why</th></tr></thead><tbody>
<tr><td>One or a few leaks at seams, flashings or penetrations; insulation dry</td><td>Repair</td><td>The rest of the roof still has useful life</td></tr>
<tr><td>Aging membrane, minor surface wear, insulation mostly dry, one existing layer</td><td>Restore (coating or recover)</td><td>Adds years for less money and less disruption than tear-off</td></tr>
<tr><td>Scattered small wet areas</td><td>Restore after cutting out and replacing wet sections</td><td>Wet spots must be removed before any coating or recover</td></tr>
<tr><td>Widespread wet insulation (local rules may set a percentage)</td><td>Replace</td><td>A coating or overlay would trap water</td></tr>
<tr><td>Two or more existing roof layers</td><td>Replace (tear-off)</td><td>Model code does not allow another recover</td></tr>
<tr><td>Rusted, rotted or sagging deck; persistent ponding</td><td>Replace, with deck and drainage fixes</td><td>Structural and drainage problems must be solved underneath</td></tr>
<tr><td>Repeated leaks all over the roof, past expected life</td><td>Replace</td><td>Repairs become money spent on a roof that is failing everywhere</td></tr>
</tbody></table>
<h2>Budgeting the decision</h2>
<ul>
<li><b>Get the same scope priced three ways.</b> Ask each bidder to price repair, restoration and replacement, each with the warranty that comes with it.</li>
<li><b>Ask for unit prices</b> for wet insulation and deck replacement, so surprises during the job are priced in advance.</li>
<li><b>Think about timing.</b> A restoration can buy several years to build reserves for a full replacement. See <a href="/commercial-roof-budget/">planning and budgeting for a commercial roof</a>.</li>
<li><b>Check the warranty.</b> If the roof is still under a manufacturer warranty, call the warranty holder before anyone works on it. See <a href="/commercial-roof-warranty/">commercial roof warranties</a>.</li>
</ul>
<h2 id="taxes">How taxes treat a repair vs. a replacement</h2>
<p>The IRS rules turn mostly on how much of the roof you replace, not on what the invoice calls it.</p>
<table><thead><tr><th>Work</th><th>Usual federal treatment</th></tr></thead><tbody>
<tr><td>New membrane over the existing insulation and deck, similar material, to stop leaks</td><td>Can be a deductible repair. In the regulation's own example, an owner who replaced a worn, leaking rubber membrane with a comparable one did not have to capitalize it</td></tr>
<tr><td>Entire roof replaced, including rotted structure</td><td>Capitalized as an improvement, in the example right before that one</td></tr>
<tr><td>In between: a lot of new insulation or decking</td><td>Often a judgment call. One tax journal treats replacing more than about 40 percent of the decking as likely an improvement, and the same share of insulation as possibly one</td></tr>
</tbody></table>
<p><span class="src">Sources: <a href="https://bradfordtaxinstitute.com/Endnotes/Reg_1_263a-3k.pdf" rel="nofollow noopener">Treas. Reg. 1.263(a)-3(k), Examples 14 and 15</a>; <a href="https://www.thetaxadviser.com/newsletters/2017/jun/expensing-roofing-costs.html" rel="nofollow noopener">The Tax Adviser</a>.</span></p>
<p>A capitalized roof isn't always written off slowly. Roofs on existing <b>nonresidential</b> buildings are on the list of improvements that can qualify for Section 179 expensing. For tax years beginning in 2026 the limit is $2,560,000, shrinking once a business places more than $4,090,000 of qualifying property in service. <span class="src">Sources: <a href="https://www.law.cornell.edu/uscode/text/26/179" rel="nofollow noopener">26 U.S.C. 179(e)</a>; <a href="https://www.irs.gov/pub/irs-drop/rp-25-32.pdf" rel="nofollow noopener">IRS Rev. Proc. 2025-32</a>.</span> Limits and exceptions apply, and claiming a loss on the old roof can change the result, so show your CPA the itemized scope before you sign.</p>
<h2>Red flags in a recommendation</h2>
<ul>
<li>A coating or recover proposal with no moisture survey or core cuts.</li>
<li>A replacement push on a young roof with one isolated leak.</li>
<li>No mention of drains, ponding or flashing details, which cause many flat-roof leaks.</li>
<li>Pressure to sign the same day, or a price that only holds "today."</li>
</ul>
<h2>Get a second set of eyes</h2>
<p>If you aren't sure which option fits, an independent inspection with photos and a moisture survey settles most debates. Bedrock Roof can connect you with an independent local commercial roofer for a <a href="#quote">free inspection and quote</a>. Use the form below and choose Commercial or Apts / HOA.</p>""",
 "Repair or replace", "crew1",
 [("When should a commercial roof be replaced instead of repaired?", "Usually when wet insulation is widespread, the deck is damaged, leaks keep returning across the roof, or the roof already has two layers. Isolated leaks over dry insulation can normally be repaired."),
  ("Can you put a new roof over an old commercial roof?", "Often once, if the existing roof is dry and sound. Model building codes don't allow a recover over a water-soaked roof or over a roof that already has two or more coverings."),
  ("What is the 25 percent rule for roofs?", "In Florida, no more than 25 percent of a roof or roof section can be repaired or replaced in 12 months unless the whole section meets code. Roofs built or replaced to the 2007 Florida Building Code or later are exempt: only the part being worked on must meet current code. Some other places have local limits; the model IBC sets no percentage."),
  ("Is a commercial roof replacement tax deductible?", "It depends on the scope. Replacing only a worn membrane with a comparable one can be a deductible repair, while replacing the entire roof is normally capitalized. Roofs on existing nonresidential buildings can qualify for Section 179 expensing, with a limit of $2,560,000 for tax years beginning in 2026. Ask a CPA about your building."),
  ("Is a roof coating cheaper than replacing a commercial roof?", "Usually, if the membrane is mostly sound and the insulation is mostly dry. A coating won't fix wet insulation, deck damage or a failing roof."),
  ("How do I know if my roof insulation is wet?", "Ask for a moisture survey, such as an infrared scan or capacitance meter survey, confirmed with a few core cuts. Soft spots, blisters and lasting leaks are also clues.")],
 "Repair, restore or replace: a decision table for flat roofs.",
 ["/commercial-roof-coatings/", "/commercial-roof-recover/", "/commercial-roof-replacement-cost/", "/commercial-roof-inspection/"]),
# ---------------------------------------------------------------- 2
("/commercial-roof-drainage/", "Commercial Roof Drainage and Ponding Water | Bedrock Roof",
 "Commercial roof drainage and ponding water: what owners need to know",
 "How flat commercial roofs drain, when ponding is a problem, the 48-hour rule, code-required overflow drains, and why clogged drains can lead to collapse.",
 "Drains, scuppers, slope and overflow protection explained for building owners and facility managers.",
 """<div class="callout quick"><b>Quick answer:</b> A "flat" commercial roof should still drain. The building code describes positive roof drainage as enough slope that the roof drains within 48 hours after rain, so water still standing after about two days is a problem worth fixing. Where a parapet or raised edge could trap water if the main drains clog, codes require secondary (overflow) drains or scuppers. Each inch of standing water adds about 5.2 pounds per square foot, which is why blocked drains can overload a roof. <span class="src">Sources: """ + _IIBEC_DRAIN + """; """ + _PMMAG + """.</span></div>
<h2>How a commercial roof drains</h2>
<p>Low-slope roofs move water to a few collection points. Most buildings use one or a mix of these:</p>
<ul>
<li><b>Interior drains:</b> bowls set into the roof that pipe water down through the building to the storm sewer. Common on large roofs and buildings with parapet walls.</li>
<li><b>Scuppers:</b> openings through a parapet or edge that let water spill into a conductor head and downspout, or straight off the building.</li>
<li><b>Gutters and downspouts:</b> along an open roof edge, the same idea as on a house but sized for a larger roof.</li>
<li><b>Slope:</b> built into the structure, or created with <b>tapered insulation</b> (boards cut at a slight angle) that steer water toward drains.</li>
<li><b>Crickets and saddles:</b> small raised, sloped areas that push water around obstacles such as HVAC curbs and between drains, so it doesn't collect in valleys.</li>
</ul>
<h2>When is ponding water a problem?</h2>
<p>A little water for a few hours after a storm is normal. The common rule of thumb comes from the code's definition of positive roof drainage: the roof should drain within 48 hours after precipitation. <span class="src">Source: """ + _IIBEC_DRAIN + """.</span></p>
<p>Water that sits longer causes trouble:</p>
<ul>
<li>It speeds up membrane aging, and some coatings and warranties exclude damage from ponding.</li>
<li>Any small hole or open seam under a pond leaks continuously instead of briefly.</li>
<li>It adds weight. Water weighs about 5.2 pounds per square foot per inch of depth. A roof designed for a 50 pounds-per-square-foot load can hold only roughly 9 inches of water before reaching that load. <span class="src">Source: """ + _PMMAG + """.</span></li>
<li>Weight makes the deck sag, the sag holds more water, and the extra water causes more sag. Engineers call this progressive ponding, and it is a known cause of roof collapse.</li>
</ul>
<p>Engineers treat roof areas with less than 1/4 inch of slope per foot as more susceptible to ponding. <span class="src">Source: """ + _IIBEC_DRAIN + """.</span></p>
<h2>Overflow (secondary) drains and the code</h2>
<p>Primary drains clog. That is why the International Building Code and International Plumbing Code require a backup path for water where roof drains are required and the roof's edge is raised above the roof surface (for example, a parapet) so water could be trapped. <span class="src">Source: """ + _IIBEC_DRAIN + """.</span></p>
<ul>
<li><b>Secondary drains</b> sit slightly higher than the primary drains, so they only run when the primary system backs up. Model codes require them to be piped separately from the primary system and to discharge above grade, outside the building, where people can see water coming out. <span class="src">Source: """ + _PMMAG + """.</span></li>
<li><b>Overflow scuppers</b> through the parapet can serve the same purpose. Under the IBC, scuppers used for secondary drainage can't have an opening smaller than 4 inches. <span class="src">Source: """ + _IIBEC_DRAIN + """.</span></li>
<li><b>Water pouring from an overflow scupper or secondary drain is a warning,</b> not a feature working as normal: it usually means the primary drains are blocked. Check them as soon as it is safe.</li>
<li><b>On a reroof,</b> whether you must add secondary drainage depends on which code your jurisdiction uses and how it reads the reroofing sections. Ask your contractor and building department early, because adding drains changes scope and cost.</li>
</ul>
<h2>Common drainage problems and fixes</h2>
<table><thead><tr><th>Problem</th><th>Typical cause</th><th>Common fix</th></tr></thead><tbody>
<tr><td>Ponds in the same spots after every rain</td><td>Deck deflection, low spots, drains set too high</td><td>Tapered insulation, crickets, lowering or adding drains</td></tr>
<tr><td>Water backing up at drains</td><td>Leaves, gravel, debris, missing strainer domes</td><td>Clean drains, replace strainers, set a cleaning schedule</td></tr>
<tr><td>Water trapped behind HVAC units</td><td>No cricket on the upslope side</td><td>Add a cricket or saddle</td></tr>
<tr><td>Overflowing gutters or scuppers</td><td>Undersized or clogged outlets, crushed downspouts</td><td>Clean, resize or add outlets</td></tr>
<tr><td>Leaks around the drain bowl</td><td>Failed clamping ring or flashing</td><td>Reflash or replace the drain assembly</td></tr>
</tbody></table>
<h2>Clogged drains: why they matter so much</h2>
<p>Most drainage emergencies start with something simple: leaves, plastic bags, gravel or debris left by other trades. Before a major storm, and in fall when leaves drop, have someone trained clear every drain, scupper and gutter. In snow country, keep drains clear so meltwater can escape; see <a href="/commercial-roof-snow-load/">snow load and commercial roofs</a>.</p>
<p><b>Warning signs that a roof is overloaded</b> include sagging ceilings or sprinkler lines, doors that stick, popping or creaking sounds, and water collecting in places that don't normally hold it. If you see these, get people out of the area and call a structural engineer. Don't send anyone onto a roof that may be overloaded. <span class="src">Source: """ + _FEMA_SNOW + """.</span></p>
<h2>Drainage checklist for property managers</h2>
<ol>
<li>Walk the roof (safely, with fall protection rules followed) at least twice a year and after major storms. See the <a href="/commercial-roof-maintenance/">maintenance checklist</a>.</li>
<li>Confirm every drain has a strainer dome and is free-flowing.</li>
<li>Photograph ponds 48 hours after a rain and mark them on a roof plan.</li>
<li>Check that overflow drains and scuppers are open and visible from the ground.</li>
<li>Note sagging areas and new rooftop equipment, which add weight and create dams.</li>
<li>Fix drainage as part of any reroof. A new membrane over the same low spots ponds the same way.</li>
</ol>
<h2>Have a pro look at your drainage</h2>
<p>If water stands on your roof for days, or you aren't sure your building has overflow protection, an inspection is worth it. Request a <a href="#quote">free commercial roof inspection</a> below and Bedrock Roof will connect you with an independent local commercial roofer. If you already have a leak, start with our <a href="/commercial-roof-leak/">commercial roof leak guide</a>.</p>""",
 "Roof drainage", "roofsky",
 [("How long can water sit on a flat roof?", "As a rule of thumb, it should drain within 48 hours after rain. That comes from the building code's definition of positive roof drainage. Water standing longer is ponding that should be fixed."),
  ("Is ponding water on a commercial roof dangerous?", "It can be. Each inch of water adds about 5.2 pounds per square foot, and deep or growing ponds can make the deck sag and, in severe cases, collapse."),
  ("Are overflow drains required on commercial roofs?", "Generally yes, where roof drains are required and a parapet or raised edge could trap water. Model codes require secondary drains or scuppers, piped separately and discharging where they can be seen."),
  ("Why is water coming out of my overflow scupper?", "Usually because the primary drains are clogged or overwhelmed. Check and clear the main drains as soon as it is safe."),
  ("How do you fix ponding on a flat roof?", "Common fixes are tapered insulation to add slope, crickets around obstacles, and lowering, adding or clearing drains. Fixes are easiest during a reroof.")],
 "Drains, scuppers, the 48-hour rule and overflow protection.",
 ["/commercial-roof-leak/", "/commercial-roof-maintenance/", "/flat-roof-repair/", "/commercial-roof-snow-load/"]),
# ---------------------------------------------------------------- 3
("/commercial-roof-lifespan/", "How Long Does a Commercial Roof Last? | Bedrock Roof",
 "How long does a commercial roof last?",
 "Typical commercial roof lifespan by system: TPO, EPDM, PVC, mod bit, built-up, metal, spray foam and coatings, plus what shortens and extends roof life.",
 "Sourced lifespan ranges for every common low-slope roof system, and the habits that make a roof reach the top of its range.",
 """<div class="callout quick"><b>Quick answer:</b> Most commercial membrane roofs last roughly 15 to 30 years, depending on the system, the climate and how well they're maintained. One roofing manufacturer puts TPO at about 20&ndash;30 years, PVC at 15&ndash;30, built-up roofing at 15&ndash;20, SBS modified bitumen at 10&ndash;30 and metal at 40&ndash;60 years or more. Well-installed, maintained roofs can outlast these ranges; neglected roofs, ponding water and heavy foot traffic shorten them. <span class="src">Source: """ + _GAF_LIFE + """.</span></div>
<h2>Lifespan by roof system</h2>
<p>The ranges below are typical service lives reported by industry sources. Your roof's actual life depends on thickness, attachment method, installation quality, climate and maintenance.</p>
<table><thead><tr><th>System</th><th>Typical lifespan</th><th>Notes</th></tr></thead><tbody>
<tr><td>TPO (single-ply)</td><td>About 20&ndash;30 years</td><td>Heat-welded seams, white and reflective. Thicker sheets generally last longer.</td></tr>
<tr><td>EPDM (rubber single-ply)</td><td>10&ndash;15 years per one manufacturer; field studies of maintained roofs show far longer</td><td>An industry-sponsored study found 28&ndash;32-year-old EPDM roofs still performing close to new, and concluded EPDM roofs can approach or exceed 40 years. <span class="src">Source: """ + _BE_EPDM + """.</span></td></tr>
<tr><td>PVC (single-ply)</td><td>About 15&ndash;30 years</td><td>Heat-welded; resists grease and chemicals, common on restaurants.</td></tr>
<tr><td>Modified bitumen</td><td>SBS about 10&ndash;30 years; APP about 10&ndash;20 years</td><td>Multi-ply asphalt system; tough against foot traffic.</td></tr>
<tr><td>Built-up roofing (BUR)</td><td>About 15&ndash;20 years</td><td>Layers of felt and asphalt, often with gravel.</td></tr>
<tr><td>Metal</td><td>About 40&ndash;60+ years</td><td>Fasteners, sealants and coatings need upkeep along the way.</td></tr>
<tr><td>Spray polyurethane foam (SPF)</td><td>Maintained SPF roofs have lasted over 30 years; the top coating usually needs reapplying every 10&ndash;20 years</td><td>Seamless foam plus a protective coating. <span class="src">Source: """ + _IBHS_SPF + """.</span> Another source cites 25&ndash;30 years on average. <span class="src">Source: """ + _ANGI_SPF + """.</span></td></tr>
<tr><td>Liquid-applied membranes and coatings</td><td>About 5&ndash;30 years, depending on product and thickness</td><td>A restoration coating extends an existing roof rather than replacing it.</td></tr>
</tbody></table>
<p class="src">Ranges for TPO, EPDM (first figure), PVC, modified bitumen, BUR, metal and liquid membranes: """ + _GAF_LIFE + """.</p>
<p>Sources disagree, especially on EPDM, because results depend heavily on sheet thickness, ballasted vs adhered installation and climate. Treat any single number as a planning estimate, not a promise. Compare membranes in our <a href="/tpo-vs-epdm/">TPO vs EPDM vs PVC guide</a>.</p>
<h2>What shortens a commercial roof's life</h2>
<ul>
<li><b>Ponding water.</b> Water that stands for days speeds aging and turns small holes into steady leaks. See <a href="/commercial-roof-drainage/">roof drainage and ponding</a>.</li>
<li><b>UV and heat.</b> Sun exposure makes membranes less flexible over time, and hot climates age roofs faster.</li>
<li><b>Thermal cycling.</b> Daily expansion and contraction can split seams and loosen fasteners.</li>
<li><b>Wet insulation.</b> Leaks that go unrepaired soak insulation, which can damage the deck and support mold.</li>
<li><b>Foot traffic and rooftop equipment.</b> HVAC techs, dropped tools and new penetrations cause many punctures.</li>
<li><b>Grease and chemicals.</b> Restaurant exhaust and some industrial vents attack certain membranes.</li>
<li><b>Severe weather.</b> Hail, high wind and heavy snow can cut a roof's life short in a single event.</li>
</ul>
<p class="src">Source for the general aging factors: """ + _GAF_LIFE + """.</p>
<h2>What extends it</h2>
<ul>
<li><b>Twice-yearly inspections</b> plus checks after major storms, with small repairs done promptly. See our <a href="/commercial-roof-maintenance/">maintenance checklist</a>.</li>
<li><b>Clean drains</b> and a fix for any area that ponds regularly.</li>
<li><b>Walkway pads</b> to HVAC units and a rule that every new penetration is flashed by a roofer.</li>
<li><b>A restoration coating</b> applied while the roof is still sound, before the insulation gets wet. See <a href="/commercial-roof-coatings/">commercial roof coatings</a>.</li>
<li><b>Hail-rated systems</b> in hail country. IBHS recommends low-slope roofs in hail-prone areas meet FM 4470 Class 1-SH (severe hail) or UL 2218 Class 4. <span class="src">Source: """ + _IBHS_COMM + """.</span></li>
<li><b>Good records.</b> Installation date, warranty, inspection reports and repair invoices help you plan and keep warranties valid.</li>
</ul>
<h2>Regional differences</h2>
<p>Climate changes the math. Roofs in the hot Southwest and Gulf states see more UV and heat aging. The hail belt from Texas through the Plains and into Colorado sees more impact damage. Snow country adds weight and freeze-thaw cycles. Hurricane coasts put edges and attachment to the test. A local roofer can tell you which systems hold up best in your area.</p>
<h2>Signs a commercial roof is near the end of its life</h2>
<ul>
<li>Leaks in several areas, or the same areas leaking again after repairs.</li>
<li>Seams opening up across the roof, not just in one spot.</li>
<li>Widespread blistering, cracking, shrinkage pulling at the edges, or exposed scrim on single-ply sheets.</li>
<li>Soft or spongy areas underfoot, a sign of wet insulation.</li>
<li>Rust stains or sagging at the deck, seen from inside the building.</li>
<li>Repair costs climbing year after year.</li>
</ul>
<p>Any one of these on a roof near the end of its typical range is a reason to get a condition survey and start budgeting. Our guide on <a href="/commercial-roof-repair-or-replace/">whether to repair, restore or replace</a> walks through the decision.</p>
<h2>Roof life vs warranty term</h2>
<p>A warranty term is not the same as a lifespan. A 20-year manufacturer warranty means the manufacturer covers defined problems for 20 years if you meet its conditions; the roof may last longer or fail sooner. Read what's covered in our <a href="/commercial-roof-warranty/">commercial roof warranty guide</a>.</p>
<h2>How to estimate your roof's remaining life</h2>
<ol>
<li>Find the install date and system type (permits, warranty papers or the original contract).</li>
<li>Compare against the typical range above for your system.</li>
<li>Get an inspection with a moisture survey to see how much insulation is wet.</li>
<li>Ask the roofer for a written estimate of remaining life and the repairs that would extend it.</li>
<li>Put the replacement year into your capital plan. See <a href="/commercial-roof-budget/">budgeting for a commercial roof</a>.</li>
</ol>
<h2>Find out how much life your roof has left</h2>
<p>An inspection is the only way to know where your roof really stands. Use the form below to request a <a href="#quote">free commercial roof inspection</a> from an independent local roofer through Bedrock Roof.</p>""",
 "Commercial roof lifespan", "roofsky",
 [("How long does a TPO roof last?", "Roughly 20 to 30 years according to one major manufacturer, depending on sheet thickness, installation quality, climate and maintenance."),
  ("How long does an EPDM roof last?", "Estimates vary widely. One manufacturer lists 10 to 15 years, while an industry-sponsored study of roofs installed 28 to 32 years earlier concluded EPDM can approach or exceed 40 years."),
  ("How long does a commercial metal roof last?", "Typically about 40 to 60 years or more, with periodic attention to fasteners, sealants and coatings."),
  ("How long does a spray foam roof last?", "Maintained spray foam roofs have lasted more than 30 years, with the protective coating usually reapplied every 10 to 20 years."),
  ("What is the average life of a flat commercial roof?", "Most membrane systems fall roughly in the 15 to 30 year range. Maintenance, drainage and climate decide where in that range a roof ends up.")],
 "Lifespan ranges by system, and what shortens or extends them.",
 ["/tpo-vs-epdm/", "/commercial-roof-maintenance/", "/how-long-does-a-roof-last/", "/commercial-roof-repair-or-replace/"]),
# ---------------------------------------------------------------- 4
("/commercial-roof-insurance-claim/", "Commercial Roof Insurance Claims for Hail and Wind | Bedrock Roof",
 "Commercial roof insurance claims for hail and wind damage",
 "How commercial roof hail and wind claims work: policy types, ACV vs replacement cost, percentage deductibles, documentation and claim deadlines.",
 "What owners, property managers and HOA boards should know before and after filing a roof claim on a commercial policy.",
 """<div class="callout quick"><b>Quick answer:</b> Report hail or wind damage to your insurer promptly, document it with dated photos, and read your policy's roof terms before agreeing to anything. Commercial policies often use percentage wind/hail deductibles (commonly 1% to 5% of the building's insured value) and may pay older roofs at actual cash value (depreciated) rather than replacement cost, or exclude cosmetic hail damage. Your insurer decides what is covered. No roofer, adjuster or referral service can promise a claim will be approved. <span class="src">Sources: """ + _INSUREON + """; """ + _IJ_CP1036 + """.</span></div>
<h2>Which policy covers the roof?</h2>
<p>Start by finding out which policy applies, because the terms differ:</p>
<ul>
<li><b>Commercial property policy:</b> the standard coverage for office, retail, industrial and larger apartment buildings. Many are built on ISO's Building and Personal Property Coverage Form (CP 00 10) plus endorsements.</li>
<li><b>Business owner's policy (BOP):</b> a package of property, liability and business interruption coverage that is the most common small-business policy, generally for companies with 100 or fewer employees and up to $5 million in revenue. <span class="src">Source: """ + _NAIC_BI + """.</span></li>
<li><b>HOA or condo master policy:</b> covers common elements, often including roofs. Whether the association or individual owners are responsible depends on governing documents and state law. See our <a href="/hoa-roof-replacement/">HOA roof replacement guide</a>.</li>
<li><b>Landlord or dwelling policy:</b> for small rentals. Homeowner-style rules may apply; see <a href="/roof-insurance-claim/">filing a roof insurance claim</a>.</li>
</ul>
<h2>ACV vs replacement cost on commercial roofs</h2>
<p><b>Replacement cost (RC)</b> pays to repair or replace with like kind and quality, without subtracting depreciation. <b>Actual cash value (ACV)</b> subtracts depreciation for age and wear, so an older roof gets less.</p>
<ul>
<li>ISO's <b>CP 10 36 "Limitations on Coverage for Roof Surfacing"</b> endorsement can switch roof surfacing from replacement cost to ACV, and can exclude cosmetic wind or hail damage. The cosmetic exclusion isn't approved in every state. <span class="src">Source: """ + _IJ_CP1036 + """.</span></li>
<li>Insurers have increasingly covered older commercial roofs on an ACV basis, with roofs over 15 years old a common threshold, and in some high-risk markets for roofs as young as five years. <span class="src">Source: """ + _BI_OLDROOF + """.</span></li>
<li>On a replacement cost policy built on CP 00 10, the insurer generally won't pay the replacement cost amount until the roof is actually repaired or replaced, and the work must be done as soon as reasonably possible. You can take the ACV payment first and still claim the rest, if you notify the insurer within 180 days after the loss. <span class="src">Source: """ + _CP0010 + """.</span> Your policy wording controls; read it or ask your agent.</li>
</ul>
<p>Learn more about depreciation holdback in our <a href="/recoverable-depreciation/">recoverable depreciation guide</a>.</p>
<h2>Deductibles: percentage, not flat dollars</h2>
<p>Wind and hail deductibles on commercial property are often a percentage of the building's insured value rather than a flat dollar amount.</p>
<table><thead><tr><th>Building insured value</th><th>1% deductible</th><th>2% deductible</th><th>5% deductible</th></tr></thead><tbody>
<tr><td>$500,000</td><td>$5,000</td><td>$10,000</td><td>$25,000</td></tr>
<tr><td>$1,000,000</td><td>$10,000</td><td>$20,000</td><td>$50,000</td></tr>
<tr><td>$5,000,000</td><td>$50,000</td><td>$100,000</td><td>$250,000</td></tr>
</tbody></table>
<p class="small">Simple math on the percentages, for illustration only. Your policy's wording decides how the deductible is calculated.</p>
<ul>
<li>Typical wind/hail percentages run 1% to 5%; named storm or hurricane deductibles, where they apply, can be higher. <span class="src">Source: """ + _INSUREON + """.</span></li>
<li>Under the ISO percentage-deductible form discussed by FC&amp;S, the percentage applies to the limit on the building that was damaged, and each damaged building carries its own deductible. On a multi-building campus, that matters a lot. <span class="src">Source: """ + _PC360_DED + """.</span></li>
</ul>
<h2>Three clauses that shrink a roof payment</h2>
<p>All three are in the standard ISO building form. Look for them in yours before a storm, while you can still change the policy.</p>
<h3>1. Vacancy</h3>
<p>If the building was vacant for <b>more than 60 days in a row</b> before the loss, the form pays nothing for some causes, including vandalism, theft and water damage, and cuts other covered losses, such as wind or hail, by <b>15%</b>. For a building owner, "vacant" is broader than empty: it applies unless at least <b>31%</b> of the floor area is rented and used, or used by the owner for normal operations. A strip center with one small tenant left can qualify.</p>
<h3>2. Coinsurance</h3>
<p>If you insure the building for less than the required share of its value, you share the loss. The form's own example:</p>
<table><thead><tr><th>Item</th><th>Amount</th></tr></thead><tbody>
<tr><td>Building value</td><td>$250,000</td></tr>
<tr><td>Coinsurance percentage</td><td>80%, so $200,000 of insurance is required</td></tr>
<tr><td>Insurance bought</td><td>$100,000, half of what is required</td></tr>
<tr><td>Loss</td><td>$40,000</td></tr>
<tr><td>Paid after a $250 deductible</td><td><b>$19,750</b></td></tr></tbody></table>
<p>Replacement costs have moved, so an old building value is the usual trap. Ask your agent when yours was last updated.</p>
<h3>3. Code upgrades</h3>
<p>Replacement cost under the form does not include the added cost of meeting a building law. The built-in extra for a damaged building is only <b>$10,000 or 5% of its limit, whichever is less</b>. Roofs run into this often. In Philadelphia, for example, when old above-deck insulation comes out in a commercial roof replacement, the new insulation must meet current energy code levels, with an exception where the added thickness can't fit. <span class="src">Source: <a href="https://www.phila.gov/media/20250519125910/PB_004_FAQ-Roof-Covering-Replacement_-Energy-Code-2021-code.pdf" rel="nofollow noopener">City of Philadelphia, roof replacement and the energy code</a>.</span> Ask your agent about ordinance or law coverage, and ask your roofer to price code items as a separate line.</p>
<p class="src">Source for all three clauses: <a href="https://www.propertyinsurancecoveragelaw.com/wp-content/uploads/2023/12/CP-00-10-10-12-Building-and-Personal-Property-Coverage-Form.pdf" rel="nofollow noopener">ISO form CP 00 10 10 12</a>.</p>
<h2>Documentation that helps a claim</h2>
<ol>
<li><b>Date and storm details:</b> when it happened, and local hail size or wind reports if you have them.</li>
<li><b>Photos and video</b> of the roof, edge metal, rooftop units, skylights, gutters and interior damage, with dates, before cleanup.</li>
<li><b>A roof file:</b> install date, system, warranty, prior inspection reports and repair invoices. Proof that the roof was in good shape before the storm helps answer "pre-existing damage" questions.</li>
<li><b>A written inspection report</b> from a commercial roofer, ideally with test squares, hail-hit counts, core samples or moisture scans.</li>
<li><b>Emergency repair receipts:</b> most policies expect you to take reasonable steps to prevent further damage. Keep every invoice.</li>
<li><b>Business records</b> if operations were disrupted, for a business income claim.</li>
</ol>
<h2>Deadlines to know</h2>
<ul>
<li><b>Prompt notice:</b> commercial forms require prompt notice of a loss. Don't wait until the next renewal.</li>
<li><b>Proof of loss:</b> under CP 00 10, you must send a signed, sworn proof of loss within 60 days after the insurer requests it. <span class="src">Source: """ + _CP0010 + """.</span></li>
<li><b>Replacement cost:</b> the 180-day notice window above if you take ACV first.</li>
<li><b>Debris removal:</b> report these costs in writing within 180 days. <span class="src">Source: <a href="https://www.propertyinsurancecoveragelaw.com/wp-content/uploads/2023/12/CP-00-10-10-12-Building-and-Personal-Property-Coverage-Form.pdf" rel="nofollow noopener">ISO form CP 00 10 10 12</a>.</span></li>
<li><b>Payment:</b> the insurer pays within 30 days after it gets your sworn proof of loss, but only once you have met the policy terms and the amount is agreed or set by appraisal. <span class="src">Source: <a href="https://www.propertyinsurancecoveragelaw.com/wp-content/uploads/2023/12/CP-00-10-10-12-Building-and-Personal-Property-Coverage-Form.pdf" rel="nofollow noopener">ISO form CP 00 10 10 12</a>.</span></li>
<li><b>Lawsuits:</b> the standard conditions form allows two years from the date of the <i>damage</i>, not from the date of a denial. State law can change that. <span class="src">Source: <a href="https://www.propertycasualty360.com/fcs/2018/07/09/commercial-property-conditions/" rel="nofollow noopener">FC&amp;S, commercial property conditions</a>.</span></li>
<li><b>Florida:</b> a new or reopened property claim is barred unless the insurer has notice within one year of the date of loss, and a supplemental claim within 18 months. <span class="src">Source: <a href="https://m.flsenate.gov/statutes/627.70132" rel="nofollow noopener">Fla. Stat. &sect; 627.70132</a>.</span></li>
<li><b>Other states:</b> rules differ. Ask your agent, an attorney or the state insurance department.</li>
</ul>
<h2>Business interruption</h2>
<p>If roof damage forces you to close or limit operations, business interruption (business income) coverage may pay lost net income while repairs are made, and may also cover items like rent, payroll and relocation. It is generally triggered by physical damage from a covered peril. <span class="src">Source: """ + _NAIC_BI + """.</span> Check your policy for waiting periods and limits, and track lost revenue and extra expenses from day one.</p>
<h2>Working with adjusters and contractors</h2>
<ul>
<li>Ask that your roofer be present at the adjuster's inspection so both see the same damage.</li>
<li>If the roof is under a manufacturer warranty, tell the warranty holder before repairs begin.</li>
<li>Be wary of storm chasers who ask you to sign an assignment of benefits or a contract on the spot. See <a href="/roofing-scams/">roofing scams</a>.</li>
<li>If you disagree with the result, ask for the reasoning in writing, review appraisal provisions in the policy, and consider a licensed public adjuster or attorney. See <a href="/roof-claim-denied/">what to do if a roof claim is denied</a>.</li>
</ul>
<h2>Get the damage documented</h2>
<p>After hail or high wind, an independent inspection gives you photos and a written report to share with your insurer. Request a <a href="#quote">free commercial roof inspection</a> below. Bedrock Roof connects you with an independent local roofer; your insurer makes all coverage decisions.</p>""",
 "Commercial roof claim", "crew3",
 [("How does a wind and hail deductible work on a commercial policy?", "It is often a percentage of the damaged building's insured value, commonly 1% to 5%. For example, 2% on a building insured for $1,000,000 is a $20,000 deductible."),
  ("Will insurance pay to replace an old commercial roof?", "It depends on the policy and the damage. Many insurers now pay older roofs at actual cash value, which subtracts depreciation, and some exclude cosmetic hail damage. Your insurer decides coverage."),
  ("What is the CP 10 36 endorsement?", "An ISO commercial property endorsement that can change roof surfacing coverage from replacement cost to actual cash value and can exclude cosmetic wind or hail damage, where states allow it."),
  ("How long do I have to file a commercial roof claim?", "Policies require prompt notice. Standard ISO commercial forms require a sworn proof of loss within 60 days after the insurer asks for it. Other deadlines vary by policy and state."),
  ("Does business interruption insurance cover roof damage?", "It can cover lost income while repairs are made if covered physical damage, such as wind or hail, forces you to close or cut operations. Check your policy's terms and waiting period."),
  ("Does insurance pay for roof damage on a vacant commercial building?", "Often less. The standard ISO form cuts wind and hail payments by 15% once a building has been vacant more than 60 days in a row, and pays nothing for some other causes. An owner's building counts as vacant unless at least 31% of it is in use."),
  ("Does a commercial roof claim cover building code upgrades?", "Only a little by default. The standard form limits the added cost of code compliance to $10,000 or 5% of the building's limit, whichever is less. Ordinance or law coverage can add more.")],
 "Policies, deductibles, ACV vs RCV and deadlines for roof claims.",
 ["/hail-damage-roof/", "/wind-damage-roof/", "/roof-insurance-claim/", "/public-adjuster-roof-claim/"]),
# ---------------------------------------------------------------- 5
("/commercial-roof-snow-load/", "Snow Load and Commercial Roofs: Warning Signs | Bedrock Roof",
 "Snow load on commercial roofs: warning signs, drifts and safe removal",
 "How much snow a roof can hold, where drifts build up, signs of overload, safe snow removal, ASCE 7 design loads and when to call an engineer.",
 "Safety-first guidance for building owners, property managers and homeowners in snow country.",
 """<div class="callout quick"><b>Quick answer:</b> Snow weight varies enormously: one foot of fresh snow weighs about 3 pounds per square foot when light and dry, up to about 21 pounds per square foot when wet and heavy, and one foot of ice about 57. Warning signs of overload include sagging ceilings or sprinkler lines, popping or creaking sounds, and doors or windows that suddenly stick. If you see them, get everyone out of the building and call a structural engineer. Don't go up on a loaded roof yourself; FEMA recommends removing snow from the ground where possible and hiring a professional roofing contractor otherwise. <span class="src">Source: """ + _FEMA_SNOW + """.</span></div>
<h2>How much does snow on a roof weigh?</h2>
<p>Depth alone doesn't tell you the load. Water content does. FEMA gives these figures:</p>
<table><thead><tr><th>Type</th><th>Approximate weight</th></tr></thead><tbody>
<tr><td>Light, dry fresh snow (1 ft deep)</td><td>About 3 lb per square foot</td></tr>
<tr><td>Wet, heavy fresh snow (1 ft deep)</td><td>Up to about 21 lb per square foot</td></tr>
<tr><td>Ice (1 inch thick)</td><td>A little under 5 lb per square foot</td></tr>
<tr><td>Ice (1 ft thick)</td><td>About 57 lb per square foot</td></tr>
</tbody></table>
<p class="src">Source: """ + _FEMA_SNOW + """.</p>
<h3>A quick way to turn inches into pounds</h3>
<p>One inch of water weighs about 5 pounds per square foot, so count how much water is up there:</p>
<ul>
<li><b>10 to 12 inches of average fresh snow</b> is about 5 pounds per square foot. Wet, heavy snow can weigh four times that.</li>
<li><b>3 to 5 inches of old, packed snow</b> is about 5 pounds per square foot.</li>
<li><b>1 inch of ice</b> is about 5 pounds per square foot.</li>
</ul>
<p>Two feet of old snow under two feet of new snow can reach about 60 pounds per square foot. <span class="src">Source: <a href="https://www.maine.gov/mema/hazards/natural-hazards/severe-winter-storms/roof-snow-removal" rel="nofollow noopener">Maine Emergency Management Agency, citing IBHS</a>.</span></p>
<p><b>Rain on snow</b> is the classic trap. The snowpack soaks the rain up like a sponge, so the weight jumps while the depth hardly changes. If heavy rain is forecast on a deep snowpack, clear the drains and call your snow contractor before it starts.</p>
<h2>Where snow loads get dangerous: drifts</h2>
<p>Snow rarely sits evenly. Wind strips it off open areas and piles it up in the "shadow" of anything that sticks up. FEMA lists these common drift spots:</p>
<ul>
<li>Next to parapet walls.</li>
<li>Where a lower roof meets a taller wall or roof (roof steps), a frequent spot for overloads on strip centers and additions.</li>
<li>Around rooftop units, penthouses and other equipment.</li>
<li>Around chimneys, dormers and on the downwind side of ridges.</li>
</ul>
<p class="src">Source: """ + _FEMA_SNOW + """.</p>
<p>Snow sliding off a higher, sloped roof onto a lower flat roof also concentrates load. Large, flat roofs with long spans (warehouses, big-box stores, gyms, arenas) and older buildings designed to earlier standards deserve extra attention.</p>
<h2>Warning signs your roof is overloaded</h2>
<p>FEMA's snow load guide lists these signs of overstress during a snow event:</p>
<ul>
<li>Sagging ceiling tiles or boards, or sagging sprinkler lines and heads.</li>
<li>Popping, cracking and creaking noises.</li>
<li>Sagging roof members, including metal deck or plywood sheathing.</li>
<li>Bowing truss bottom chords or web members.</li>
<li>Doors or windows that can no longer be opened or closed.</li>
<li>Cracked or split wood members, or cracks in walls or masonry.</li>
<li>Severe roof leaks.</li>
<li>Water collecting in places on a low-slope roof that are not drain locations.</li>
</ul>
<p><b>If you see any of these, evacuate the building promptly and contact a qualified design professional such as a structural engineer.</b> If anyone is removing snow and there is concern the roof could collapse, they should stop and everyone should get out. <span class="src">Source: """ + _FEMA_SNOW + """.</span></p>
<h2>Safe snow removal: safety first</h2>
<p>Roof snow removal injures and kills people every winter, through falls, roof collapses and sliding snow. FEMA notes that trying to remove snow from a roof can be more hazardous than beneficial. The safest options, in order:</p>
<ol>
<li><b>Work from the ground</b> with a roof rake where you can reach, staying clear of the eave, falling snow, icicles and power lines.</li>
<li><b>Hire a licensed, insured professional roofing contractor</b> for anything that requires going on the roof. FEMA calls this highly recommended. Crews should follow OSHA rooftop rules and use fall protection.</li>
<li><b>Never send untrained staff or tenants onto a loaded roof,</b> and never go up yourself during or after a big storm.</li>
</ol>
<p>Sending your own employees up makes you responsible for their safety. Massachusetts, for one, requires fall protection even on flat roofs unless a railing protects the whole edge, guarded skylights, and at least 10 feet between workers or ladders and power lines. The employer also has to judge whether the roof can hold the crew. <span class="src">Source: <a href="https://www.mass.gov/doc/safety-requirements-for-removing-snow-from-rooftops/download" rel="nofollow noopener">Massachusetts Department of Labor Standards</a>.</span></p>
<p>Practices professionals should follow, per FEMA:</p>
<ul>
<li>Remove drifted snow first, at parapets, roof steps and around equipment, then clear the rest working along the direction of the main structural members.</li>
<li>Leave at least 2 inches of snow on the roof to protect the membrane.</li>
<li>Use plastic tools, not metal shovels, sharp tools or snow blowers that can cut the membrane.</li>
<li>Don't pile removed snow on another part of the roof, and keep it away from exits, drains, vents and equipment.</li>
<li>Mark skylights and roof hatches before winter; buried skylights are a fall hazard.</li>
<li>Keep a spotter on the ground to keep people away from falling snow.</li>
</ul>
<p class="src">Source: """ + _FEMA_SNOW + """.</p>
<h2>Design snow loads and ASCE 7, in general terms</h2>
<p>Building codes base roof snow design on the ASCE 7 standard. The engineer starts with the <b>ground snow load</b> for the site and converts it to a <b>roof snow load</b> using wind exposure, roof slope, how warm the roof stays and how the building is used. Then come extra loads for drifts, sliding snow and rain on snow.</p>
<h3>Snow load numbers in Massachusetts and New Jersey</h3>
<p>Massachusetts publishes a table by town. These are in pounds per square foot:</p>
<table><thead><tr><th>Town</th><th>Ground snow load</th><th>Lowest flat roof design load</th></tr></thead><tbody>
<tr><td>Worcester</td><td>50</td><td>35</td></tr>
<tr><td>Lowell</td><td>50</td><td>30</td></tr>
<tr><td>Boston</td><td>40</td><td>30</td></tr>
<tr><td>Springfield</td><td>35</td><td>35</td></tr>
<tr><td>Plymouth</td><td>30</td><td>30</td></tr>
<tr><td>Nantucket</td><td>25</td><td>25</td></tr>
</tbody></table>
<p>The design load is the larger of the calculated figure and the number in the last column. Sites well above a town's average elevation use a higher ground load. <span class="src">Source: <a href="https://www.mass.gov/doc/10th-edition-chapter-16-structural-design/download" rel="nofollow noopener">Massachusetts building code, 10th edition, Table 1604.11</a>.</span></p>
<p>New Jersey dropped its old statewide list. Most counties now look up the exact address in the ASCE Hazard Tool. Where the tool says a site needs a case study, the state gives these ground loads: Sussex 50, Passaic 40, Morris, Warren and Hunterdon 35, and Somerset 30. <span class="src">Source: <a href="https://www.nj.gov/dca/codes/publications/pdf_bulletins/b_19_1.pdf" rel="nofollow noopener">NJ DCA Bulletin 19-1, revised November 2026</a>.</span></p>
<p>By the rule of thumb above, 30 pounds per square foot is 5 to 6 feet of average fresh snow, 18 to 30 inches of old packed snow, or only about 17 inches of the wettest fresh snow. That is our arithmetic for a sound roof with an even load, not a safe limit. Drifts, rot, rust or added equipment can make the real limit much lower.</p>
<p>Older buildings were designed to the standards of their day, and later additions, new rooftop units or solar panels can change how snow drifts and how much load the roof carries. For existing buildings, IBHS recommends having a structural engineer determine the roof's snow load threshold, then comparing estimated snow loads against it during winter. <span class="src">Source: """ + _IBHS_COMM + """.</span> FEMA also recommends consulting a licensed professional engineer if the design snow load is unknown or drawings aren't available. <span class="src">Source: """ + _FEMA_SNOW + """.</span></p>
<h2 id="solar">Solar panels and snow on a flat roof</h2>
<p>Panels are a permanent weight, and they change where snow settles. Both need checking before the array goes up:</p>
<ul>
<li><b>Two checks, not one.</b> Portland, Oregon, for example, wants the existing roof checked with and without the array, including the point loads where the racking stands, and says drifts created by the panels must be considered. <span class="src">Source: <a href="https://www.portland.gov/ppd/solar-development/structural-engineering/structural-design-requirements-solar-installations" rel="nofollow noopener">City of Portland, Oregon</a>.</span></li>
<li><b>Low racking causes less drifting.</b> Chicago's guidelines let designers skip panel drift when the highest edge is 18 inches or less above the roof. Taller racks need a licensed professional to work out the drift. <span class="src">Source: <a href="https://www.chicago.gov/content/dam/city/depts/bldgs/general/Solar/Photovoltaic_Guidelines.pdf" rel="nofollow noopener">City of Chicago solar guidelines</a>.</span></li>
<li><b>Ballast uses up spare capacity.</b> Racks held down with concrete blocks weigh more than racks fastened to the structure, which matters most on roofs designed close to their snow load.</li>
<li><b>Plan the snow crew's path.</b> Leave clear lanes to the drains, hatches and roof steps, where drifts have to come off first.</li>
</ul>
<p>If the roof needs replacing as well, one engineer's visit can cover the snow load, new insulation and the array. See <a href="/commercial-roof-replacement-cost/#solar">roof and solar on commercial buildings</a>.</p>
<p class="chips"><a class="chip" href="#quote" data-pre="comsolar">Get a roof checked for snow and solar &rarr;</a></p>
<h2>When to call an engineer</h2>
<ul>
<li>You see any of the warning signs above.</li>
<li>You don't know the roof's design snow load or have no drawings.</li>
<li>You plan to add rooftop equipment, solar or an addition that creates a roof step.</li>
<li>The roof has known sagging or ponding areas. IBHS recommends that low-slope roofs and bays prone to ponding be evaluated by a licensed engineer. <span class="src">Source: """ + _IBHS_COMM + """.</span></li>
<li>After a heavy winter, to check framing and deck for damage from below.</li>
</ul>
<h2>Before winter: a checklist</h2>
<ol>
<li>Clear drains, scuppers and gutters so meltwater can escape. See <a href="/commercial-roof-drainage/">roof drainage and ponding</a>.</li>
<li>Repair flashing and seams; meltwater finds every weak spot.</li>
<li>Mark skylights, hatches and drains with flagged poles.</li>
<li>Line up a snow removal contractor before the first storm, with proof of insurance on file.</li>
<li>Write a simple plan: who monitors snow depth, who watches for warning signs, and who decides to evacuate.</li>
</ol>
<p><b>Homeowners in snow country:</b> the same warning signs apply. Use a roof rake from the ground, never climb onto a snowy roof, and see our guide to <a href="/ice-dams/">ice dams</a> and <a href="/sagging-roof/">sagging roofs</a>.</p>
<h2>Does insurance cover snow damage to a commercial roof?</h2>
<p>The common "special form" commercial policy lists the weight of snow, ice or sleet among its specified causes of loss. It leaves out wear and tear, rust, decay and poor maintenance, so an old sagging roof can turn into an argument. Photos from a fall inspection help you show the roof was sound. <span class="src">Source: <a href="https://ogs.ny.gov/system/files/documents/2021/09/cp10300917-sample.pdf" rel="nofollow noopener">ISO form CP 10 30 09 17 (sample)</a>.</span> Your own policy decides, so read it or ask your agent. See <a href="/commercial-roof-insurance-claim/">commercial roof insurance claims</a>.</p>
<h2>After the snow melts</h2>
<p>Heavy snow seasons can leave punctures from shovels, crushed insulation, split seams and stressed framing. Once it is safe, have the roof inspected. Request a <a href="#quote">free roof inspection</a> below and Bedrock Roof will connect you with an independent local roofer.</p>""",
 "Snow load", "roofsky",
 [("How much snow can a commercial roof hold?", "It depends on the roof's design snow load, which varies by location and building. Snow weight also varies: one foot of fresh snow can weigh about 3 to 21 pounds per square foot. Ask a structural engineer for your roof's limit."),
  ("What are the signs a roof may collapse from snow?", "Sagging ceilings or sprinkler lines, popping or creaking sounds, sagging deck or trusses, doors that stick and new cracks in walls. If you see them, evacuate and call a structural engineer."),
  ("Should I shovel snow off my flat roof?", "Not yourself. FEMA recommends removing snow from the ground where possible and hiring a licensed, insured roofing contractor for rooftop removal, leaving about 2 inches of snow to protect the roof."),
  ("Where does snow drift on a commercial roof?", "Next to parapets, where a low roof meets a taller wall, around rooftop equipment and on the downwind side of ridges. Drifts should be removed first."),
  ("How many inches of snow is 30 pounds per square foot?", "It depends on the snow: about 17 inches of very wet fresh snow, 18 to 30 inches of old packed snow, 5 to 6 feet of average fresh snow, or 6 inches of ice. These are rules of thumb. Drifts and rain on snow can reach the same weight at a much lower depth."),
  ("Can a flat roof hold solar panels and snow?", "Often, but an engineer has to check. The roof must carry the panels, the racking and the design snow load together, plus any drift the panels cause. Low racking causes less drifting than tall tilted racks."),
  ("What is ASCE 7 snow load?", "ASCE 7 is the national standard that building codes use for design loads. It starts with a site's ground snow load and adjusts for exposure, temperature, building use, slope, drifts and sliding snow.")],
 "Snow weight, drifts, warning signs and safe removal.",
 ["/commercial-roof-drainage/", "/ice-dams/", "/sagging-roof/", "/commercial-roof-maintenance/"]),
# ---------------------------------------------------------------- 6
("/commercial-roof-budget/", "Planning and Budgeting a Commercial Roof Replacement | Bedrock Roof",
 "How to plan and budget for a commercial roof replacement",
 "Capital planning for commercial, apartment and HOA roofs: condition surveys, reserve studies, roof asset management, phasing, bids and a project timeline.",
 "A step-by-step plan for owners, facility managers and boards who want to replace a roof on their schedule, not in an emergency.",
 """<div class="callout quick"><b>Quick answer:</b> Plan a commercial roof replacement three to five years out, not after the roof fails. Start with a condition survey that estimates remaining life for each roof section, put the replacement year and a cost range into your capital plan or reserve study, and update it every year with inspection results. Get bids from several qualified contractors on one written scope, and schedule the work for good weather and low tenant impact. Some states require HOA and condo reserve studies; California, for example, requires a visual inspection at least every three years. <span class="src">Source: """ + _CAI_CA + """.</span></div>
<h2>Why planning beats reacting</h2>
<p>Emergency replacements cost more and give you fewer choices. You end up taking whoever can start soonest, working in bad weather, and paying for interior damage that a planned project would have avoided. A planned project lets you compare systems, line up financing or reserves, time the work around tenants and get competitive bids.</p>
<h2>Step 1: know what you have (roof asset management)</h2>
<p>"Roof asset management" is a simple idea: treat each roof like any other building system with a known age, condition and replacement date.</p>
<ul>
<li><b>Inventory every roof section:</b> size, system type, install date, contractor, warranty and expiration.</li>
<li><b>Get a condition survey</b> from a commercial roofer or consultant: photos, a roof plan, problem areas, and an estimate of remaining life for each section. A moisture survey (infrared or meter) shows how much insulation is wet.</li>
<li><b>Rank sections</b> as good, fair, poor or critical, with a recommended action and year.</li>
<li><b>Track repairs.</b> A section that needs more repairs every year is telling you its replacement date.</li>
</ul>
<p>Typical lifespans by system are in our <a href="/commercial-roof-lifespan/">commercial roof lifespan guide</a>.</p>
<h2>Step 2: put it in the capital plan or reserve study</h2>
<p>For commercial owners, the roof belongs in the capital expenditure plan with a target year and a cost range. For associations, it belongs in the reserve study.</p>
<ul>
<li><b>California:</b> boards must have a visual inspection of major components at least every three years and review the reserve study annually. The study must cover major components with a remaining useful life of less than 30 years, estimate their replacement costs, and include a funding plan. <span class="src">Source: """ + _CAI_CA + """.</span></li>
<li><b>Florida:</b> condominium buildings three stories or higher must have a structural integrity reserve study (SIRS) at least every 10 years, and the roof is one of the items it covers. Owners can no longer waive or underfund reserves for those items. <span class="src">Source: """ + _FL_SIRS + """.</span> Florida has amended deadlines and details since 2022, so check current law with the association's attorney.</li>
<li><b>Other states</b> have their own rules, and some have none. Your governing documents may require reserve studies even when state law doesn't.</li>
</ul>
<p>Underfunded reserves usually end in a special assessment or a loan. See our <a href="/hoa-roof-replacement/">HOA roof replacement guide</a> for the board side of the project.</p>
<h2>Step 3: build a realistic budget</h2>
<p>We don't publish a single national price for commercial roofing because it varies too much by system, region, building and scope. What drives the number is covered in <a href="/commercial-roof-replacement-cost/">commercial roof replacement cost</a>. When you budget, include:</p>
<table><thead><tr><th>Budget line</th><th>What it covers</th><th>Tip</th></tr></thead><tbody>
<tr><td>Base roof system</td><td>Membrane, insulation, flashing, edge metal</td><td>Price at least two systems</td></tr>
<tr><td>Tear-off and disposal</td><td>Removing existing layers</td><td>A recover may avoid it if code and conditions allow</td></tr>
<tr><td>Deck repair allowance</td><td>Rusted metal or rotted wood found after tear-off</td><td>Ask for unit prices per square foot or sheet</td></tr>
<tr><td>Insulation upgrades</td><td>Meeting current energy code; tapered insulation for drainage</td><td>Lowers energy costs for the roof's life</td></tr>
<tr><td>Drainage and code items</td><td>New drains, overflow scuppers, crickets</td><td>See <a href="/commercial-roof-drainage/">roof drainage</a></td></tr>
<tr><td>Rooftop equipment</td><td>Disconnecting and resetting HVAC units, curbs, solar</td><td>Coordinate with mechanical and electrical trades</td></tr>
<tr><td>Design, testing and oversight</td><td>Roof consultant, moisture survey, inspections</td><td>Often pays for itself on large roofs</td></tr>
<tr><td>Permits and warranty fees</td><td>Building permit, manufacturer warranty inspection</td><td>Confirm who pulls the permit</td></tr>
<tr><td>Contingency</td><td>Unknowns</td><td>Set a contingency based on the roof's condition and age</td></tr>
</tbody></table>
<h2>Step 4: consider phasing</h2>
<p>Phasing spreads cost over several budget years and is common for campuses, apartment complexes and HOAs with many buildings.</p>
<ul>
<li>Replace the worst sections first, based on the condition survey.</li>
<li>Repair or coat fair-condition sections to stretch them a few more years. See <a href="/commercial-roof-repair-or-replace/">repair, restore or replace</a>.</li>
<li>Bundle phases into one multi-year contract if you can, which may improve pricing and keep details consistent.</li>
<li>Watch for warranty gaps between new and old sections where they meet.</li>
</ul>
<h2>Step 5: bid it right</h2>
<ol>
<li>Write one scope (or have a consultant write specs) so every bidder prices the same thing.</li>
<li>Invite three or more qualified commercial contractors. See <a href="/commercial-roofing-contractor/">how to choose a commercial roofing contractor</a>.</li>
<li>Hold a pre-bid site walk so everyone sees access, equipment and problem areas.</li>
<li>Require unit prices, a schedule, the warranty offered and proof of insurance with each bid.</li>
<li>Compare bids line by line, not just by total.</li>
</ol>
<h2>A typical timeline</h2>
<table><thead><tr><th>When</th><th>What happens</th></tr></thead><tbody>
<tr><td>3&ndash;5 years out</td><td>Condition survey; add replacement year and range to the capital plan or reserve study</td></tr>
<tr><td>Every year</td><td>Inspections, repairs, update remaining-life estimate and budget</td></tr>
<tr><td>12&ndash;18 months out</td><td>Confirm funding; hire a consultant if using one; choose system options</td></tr>
<tr><td>6&ndash;9 months out</td><td>Write specs, bid, select contractor, sign contract</td></tr>
<tr><td>2&ndash;3 months out</td><td>Permits, material orders, tenant and owner notices, staging and crane plans</td></tr>
<tr><td>Construction</td><td>Weather-dependent; ask the contractor for a day-by-day plan per section</td></tr>
<tr><td>Closeout</td><td>Final inspection, manufacturer warranty inspection, as-built records and warranty documents filed</td></tr>
</tbody></table>
<p class="small">Timeline ranges are general planning guidance, not requirements. Material lead times and contractor backlogs vary by region and season, and both can stretch after major storms.</p>
<h2>Paying for it</h2>
<ul>
<li><b>Reserves and capital budgets</b> are the cleanest path.</li>
<li><b>Loans or special assessments</b> for associations; check governing documents for voting rules.</li>
<li><b>Insurance</b> only covers sudden damage from covered perils like hail or wind, not wear and tear. See <a href="/commercial-roof-insurance-claim/">commercial roof insurance claims</a>.</li>
<li><b>Tax treatment</b> of a roof replacement for a business property is a question for your accountant.</li>
</ul>
<h2>Start with a condition survey</h2>
<p>A good budget starts with knowing where each roof stands today. Request a <a href="#quote">free commercial roof inspection and quote</a> below, and Bedrock Roof will connect you with an independent local commercial roofer.</p>""",
 "Roof budget planning", "crew1",
 [("How far in advance should you plan a commercial roof replacement?", "Ideally three to five years. That leaves time for a condition survey, reserves or financing, competitive bids and scheduling in good weather."),
  ("What is a roof reserve study?", "A reserve study estimates when major components like roofs will need replacing, what they will cost, and how much to set aside each year. Many HOAs and condos use them, and some states require them."),
  ("How often does California require an HOA reserve study?", "California requires a visual inspection of major components at least every three years, with the reserve study reviewed every year."),
  ("Does Florida require reserves for condo roofs?", "Florida requires a structural integrity reserve study, which includes the roof, at least every 10 years for condo buildings three stories or higher, and those reserves can no longer be waived. Check current law for deadlines."),
  ("Can you replace a commercial roof in phases?", "Yes. Many owners replace the worst sections first and repair or coat the rest, spreading cost over several budget years.")],
 "Capital planning, reserve studies, phasing, bids and timeline.",
 ["/commercial-roof-replacement-cost/", "/hoa-roof-replacement/", "/commercial-roof-lifespan/", "/commercial-roofing-contractor/"]),
# ---------------------------------------------------------------- 7
("/commercial-roofing-contractor/", "How to Choose a Commercial Roofing Contractor | Bedrock Roof",
 "How to choose a commercial roofing contractor",
 "How to vet a commercial roofer: state licensing, insurance certificates, manufacturer certification for NDL warranties, bid specs, safety records and red flags.",
 "A vetting checklist for owners, property managers, facility managers and HOA boards hiring for a low-slope or commercial roof.",
 """<div class="callout quick"><b>Quick answer:</b> Hire a commercial roofer that is licensed where your building is (requirements vary by state and city), carries general liability and workers' compensation insurance you have verified, and is certified by the manufacturer of the system you want if you need a no-dollar-limit (NDL) warranty. Ask for its safety record: an experience modification rate (EMR) of 1.0 is the industry average and lower is better. Then compare bids on the same written scope, check references on similar buildings, and walk away from pressure tactics. <span class="src">Source for EMR: """ + _SH_EMR + """.</span></div>
<h2>Commercial work is different from residential</h2>
<p>A contractor who does great work on houses isn't automatically right for a 50,000-square-foot warehouse or a 12-building condo complex. Commercial roofing involves different systems (TPO, EPDM, PVC, modified bitumen, built-up, metal, spray foam and coatings), crane logistics, rooftop equipment, occupied buildings, code-required drainage and manufacturer inspections. Ask how many roofs like yours, by system and size, the contractor completed in the last few years.</p>
<h2>1. Licensing: check your state and city</h2>
<p>There is no national roofing license, and a number that sounds official may only cover houses. Here is how five states differ:</p>
<table><thead><tr><th>State</th><th>What to check on a commercial job</th></tr></thead><tbody>
<tr><td>Florida</td><td>Roofing contractor is its own license. A <b>certified</b> contractor can work anywhere in the state; a <b>registered</b> one only in the jurisdictions where it is registered. Solar contractor is a separate license category</td></tr>
<tr><td>Pennsylvania</td><td>The state does not license most construction contractors. Its home improvement registration is a consumer program for houses, so cities matter more. Philadelphia requires a contractor license, with at least $500,000 per occurrence in general liability cover and an OSHA 30-trained supervisor</td></tr>
<tr><td>New Jersey</td><td>Home improvement contractor registration covers residential property only. A registration number says nothing about commercial experience, so lean on insurance, references and manufacturer approval</td></tr>
<tr><td>Massachusetts</td><td>On buildings under 35,000 cubic feet, a licensed construction supervisor or a registered design professional must oversee construction. Above that size, an engineer or architect must control it. Ask the building official how your reroof is treated</td></tr>
<tr><td>New York</td><td>Labor Law 240 puts the duty to provide proper safety equipment on building <b>owners</b> as well as contractors. Only owners of one- and two-family homes who don't direct the work are exempt. Have your broker review the roofer's policy for exclusions on injuries to its own workers</td></tr>
</tbody></table>
<p><span class="src">Sources: <a href="https://flsenate.gov/Laws/Statutes/2024/489.105" rel="nofollow noopener">Fla. Stat. 489.105</a>; <a href="https://www.pa.gov/agencies/dli/programs-services/labor-management-relations/bureau-of-occupational-and-industrial-safety/uniform-construction-code-home/contractor-licensing" rel="nofollow noopener">Pennsylvania Department of Labor &amp; Industry</a>; <a href="https://www.phila.gov/services/permits-violations-licenses/get-a-license/trade-licenses/get-a-contractor-license" rel="nofollow noopener">City of Philadelphia</a>; <a href="https://njconsumeraffairs.gov/hic/Pages/FAQ.aspx" rel="nofollow noopener">NJ Division of Consumer Affairs</a>; <a href="https://www.mass.gov/info-details/when-is-a-construction-supervisor-license-required" rel="nofollow noopener">Mass.gov</a>; <a href="https://newyork.public.law/laws/n.y._labor_law_section_240" rel="nofollow noopener">N.Y. Labor Law 240</a>.</span> For other states, see our <a href="/roofers/">state pages</a>.</p>
<ul>
<li>Look the company up on your state licensing board's website and confirm the license is active, the name matches the bid, and there are no unresolved disciplinary actions.</li>
<li>Ask your local building department what license it requires to pull a commercial reroof permit.</li>
<li>On public work, check bonding and prevailing-wage rules. Federal construction contracts over $150,000 generally need performance and payment bonds, so ask for proof the roofer can be bonded for your job size. <span class="src">Source: <a href="https://www.acquisition.gov/far/28.102-1" rel="nofollow noopener">FAR 28.102-1</a>.</span> State and local thresholds differ.</li>
</ul>
<h2>2. Insurance: verify, don't just accept a PDF</h2>
<ul>
<li><b>General liability</b> covers damage to your property or injuries to third parties.</li>
<li><b>Workers' compensation</b> covers the crew. Roofing is high-risk work; if an uninsured worker is hurt on your property, you may face claims.</li>
<li><b>Auto and umbrella/excess liability</b> are common requirements on larger jobs.</li>
<li>Ask the contractor's insurance agent to send the certificate of insurance (COI) <b>directly to you</b>, naming you (and your property manager or association) as certificate holder, and as additional insured if your contract requires it. Call the agent to confirm it's current.</li>
</ul>
<p>IBHS's commercial roof guidance also recommends keeping certificates of insurance on file and getting several bids. <span class="src">Source: """ + _IBHS_COMM + """.</span></p>
<h2>3. Manufacturer certification and NDL warranties</h2>
<p>If you want a manufacturer's system or no-dollar-limit warranty, the installer usually has to be approved or certified by that manufacturer, use the specified components, and pass a final inspection by the manufacturer's representative. Ask:</p>
<ul>
<li>Which manufacturers are you certified or authorized with, and at what level?</li>
<li>Can you provide the exact warranty you are offering, with term, wind speed rating and exclusions, as a sample document?</li>
<li>What is your own workmanship warranty, and for how long?</li>
</ul>
<p>Details are in our <a href="/commercial-roof-warranty/">commercial roof warranty guide</a>.</p>
<h2>4. Safety record: EMR, OSHA logs and a written plan</h2>
<p>OSHA calls falls the leading cause of death in construction: in 2024 there were 389 fatal falls to a lower level out of 1,034 construction fatalities, based on BLS data. <span class="src">Source: """ + _OSHA_FALLS + """.</span> Roofers work near the edge every day. A contractor's safety culture affects your liability, your schedule and your tenants.</p>
<ul>
<li><b>EMR (experience modification rate):</b> compares a contractor's workers' comp losses with others in the same industry. A rating of 1.0 is the industry average; above 1.0 means higher-than-average losses. Many owners require below 1.0, and one safety expert says an EMR above 1.25 or 1.5 should raise a red flag. <span class="src">Source: """ + _SH_EMR + """.</span></li>
<li><b>OSHA 300 logs:</b> ask to see recent logs. They can show whether there's a pattern of problems or a single incident. <span class="src">Source: """ + _SH_EMR + """.</span></li>
<li><b>What you should see on the roof:</b> on low-slope roofs, OSHA requires fall protection where workers could fall 6 feet or more. That can be guardrails, nets, harnesses, or a flagged warning line used together with one of those or a safety monitor. The line sits at least 6 feet from the edge, or 10 feet where mechanical equipment is used. A monitor alone is allowed only on roofs 50 feet wide or less. If a crew is working at the edge of your 200-foot-wide building with none of this, stop and call the contractor's office. <span class="src">Source: <a href="https://osha.gov/Publications/OSHA3755.pdf" rel="nofollow noopener">OSHA 3755</a>.</span></li>
<li><b>Written safety and fall protection plan</b> for your site, plus a hot work program if torches or hot asphalt will be used. IBHS lists written safety plans and a written hot work program among the documents to request. <span class="src">Source: """ + _IBHS_COMM + """.</span></li>
</ul>
<h2>5. Bid scope and specs</h2>
<p>The bid is only as good as the scope behind it. A good commercial bid spells out:</p>
<table><thead><tr><th>Item</th><th>What to look for</th></tr></thead><tbody>
<tr><td>Roof system</td><td>Manufacturer, membrane type and thickness, attachment method</td></tr>
<tr><td>Tear-off or recover</td><td>Number of layers removed; code compliance</td></tr>
<tr><td>Insulation</td><td>Type, thickness, R-value, tapered layout for drainage</td></tr>
<tr><td>Deck repair</td><td>Unit price per square foot or sheet for replacement</td></tr>
<tr><td>Flashing and edge metal</td><td>Curbs, walls, penetrations, coping, gauge of metal</td></tr>
<tr><td>Drainage</td><td>Drain replacement, overflow scuppers, crickets</td></tr>
<tr><td>Rooftop equipment</td><td>Who disconnects and resets HVAC, and at whose cost</td></tr>
<tr><td>Warranty</td><td>Manufacturer warranty type and term; workmanship warranty term</td></tr>
<tr><td>Schedule and logistics</td><td>Start date, duration, work hours, staging, crane, tenant protection</td></tr>
<tr><td>Permits and cleanup</td><td>Who pulls permits; debris removal; daily dry-in</td></tr>
</tbody></table>
<p>On larger roofs, consider hiring an independent roof consultant to write specifications and observe the work. It keeps bids comparable. See <a href="/roofing-estimate/">how to read a roofing estimate</a>.</p>
<h2>6. Comparing bids</h2>
<ol>
<li>Line up bids item by item, not by total. Missing items are often the reason one bid is low.</li>
<li>Compare unit prices for deck and wet insulation, where surprises happen.</li>
<li>Compare warranties side by side: type, term and who issues them.</li>
<li>Ask each finalist to walk you through their schedule and how they will keep the building dry each night.</li>
<li>Read the contract's payment schedule. See <a href="/roofing-contract/">what a roofing contract should include</a>.</li>
</ol>
<h2 id="solar">If solar is part of the plan, vet the pair</h2>
<p>A roof and an array are usually two contractors with two warranties, and the gap between them is where leaks go unowned. Before you sign either contract, settle these points in writing:</p>
<ul>
<li><b>Who may touch the membrane.</b> On a GAF-guaranteed roof, for example, the work has to be done by a contractor certified at one of GAF's top commercial levels, and GAF inspects before and after the panels go on. Ask your roof's manufacturer for its version. <span class="src">Source: <a href="https://www.gaf.com/en-us/document-library/documents/technical-bulletins-&amp;-notes/c-01-solar-installations-and-gaf-guaranteed-roofing-systems-guidelines.pdf" rel="nofollow noopener">GAF bulletin C-01</a>.</span></li>
<li><b>Who flashes the penetrations.</b> The roofer should, even if the solar crew sets the racking.</li>
<li><b>Who pays to move panels</b> for a leak repair, and how fast.</li>
<li><b>Who signs off on the structure.</b> Ask for an engineer's letter that covers the new roof and the array together.</li>
</ul>
<p class="chips"><a class="chip" href="#quote" data-pre="comsolar">Commercial roof + solar project &rarr;</a></p>
<h2>7. References and track record</h2>
<ul>
<li>Ask for three or more references on buildings like yours, finished in the last few years, and call them.</li>
<li>Ask references: Was the job on schedule? How were surprises priced? Have there been leaks, and how fast did they respond?</li>
<li>Check how long the company has operated under its current name; a warranty is only as good as the company behind it.</li>
</ul>
<h2>Red flags</h2>
<ul>
<li>No verifiable license or insurance, or a COI that comes from the contractor instead of the agent.</li>
<li>Recommending a coating or recover without checking for wet insulation.</li>
<li>Vague bids ("replace roof, $X") with no system, thickness or warranty listed.</li>
<li>Large deposits before materials are delivered; see <a href="/roofer-deposit/">roofer deposits</a>.</li>
<li>Storm chasers knocking after hail, offering to "handle the insurance," or asking for an assignment of benefits. See <a href="/roofing-scams/">roofing scams</a>.</li>
<li>Refusal to share EMR, safety plans or references.</li>
</ul>
<h2>Get matched with a local commercial roofer</h2>
<p>Bedrock Roof is a free referral service, not a contractor. Tell us about your building using the form below and we'll connect you with an independent local commercial roofer for a <a href="#quote">free inspection and quote</a>. Use this checklist to vet them like you would any bidder.</p>""",
 "Commercial contractor", "crew3",
 [("What should I look for in a commercial roofing contractor?", "A valid license where your building is, verified general liability and workers' compensation insurance, manufacturer certification for the system you want, a solid safety record and references on similar buildings."),
  ("What is a good EMR for a roofing contractor?", "1.0 is the industry average and lower is better. Many owners require an EMR below 1.0, and ratings above about 1.25 to 1.5 are often treated as a red flag."),
  ("Do commercial roofers need to be licensed?", "It depends on the state and sometimes the city. Some states license roofers specifically, others use general contractor licenses or local registration. Check your state licensing board and building department."),
  ("Does Pennsylvania or New Jersey license commercial roofers?", "Pennsylvania has no state license for most construction contractors, though cities can require one, and Philadelphia does. New Jersey's home improvement contractor registration covers residential property only. In both states, check insurance, references and manufacturer approval for a commercial job."),
  ("Who can install a roof with an NDL warranty?", "Usually only contractors approved or certified by the membrane manufacturer, using the specified components and passing the manufacturer's final inspection."),
  ("How many bids should I get for a commercial roof?", "At least three from qualified commercial contractors, all pricing the same written scope so you can compare them line by line.")],
 "Licensing, insurance, certification, safety records and red flags.",
 ["/choosing-a-roofer/", "/commercial-roof-warranty/", "/questions-to-ask-a-roofer/", "/commercial-roof-budget/"]),
]
