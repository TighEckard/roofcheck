"""Roofing material cost guides (added 2026-12-02): metal, tile, slate, cedar, synthetic, standing seam, flat.
Every dollar figure and statistic is cited inline to a source checked when written. Prices are national and vary by region."""

def _a(url, name):
    return f'<a href="{url}" rel="nofollow noopener">{name}</a>'

IRS_OBBB = _a("https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25C-25D-25E-30C-30D-45L-45W-and-179D-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-obbb", "IRS, FAQs on the 2025 changes to section 25C")
NACHI_LIFE = _a("https://www.nachi.org/life-expectancy.html", "InterNACHI, estimated life expectancy chart")
HA_METAL = _a("https://www.homeadvisor.com/cost/roofing/metal-roof-installation", "HomeAdvisor, 2025 metal roof cost guide")
ANGI_STEEL = _a("https://www.angi.com/articles/steel-roof-cost.htm", "Angi, steel roof cost (2026 data, updated October 2026)")
HG_CORR = _a("https://homeguide.com/costs/corrugated-metal-roof-cost", "HomeGuide, corrugated metal roof cost")
RO_STEEL = _a("https://roofobservations.com/steel-roof-cost-guide/", "Roof Observations, steel roofing cost guide (January 2026)")
MCA_LIFE = _a("https://www.roofingcontractor.com/articles/90677-mca-and-zac-association-research-concludes-metal-roofs-can-last-60-years-or-more", "Roofing Contractor, on the Metal Construction Association and ZAC Association study")
NW_METAL = _a("https://www.nerdwallet.com/article/mortgages/metal-roof-cost", "NerdWallet, 2026 metal roof cost")
TOH_SS = _a("https://www.thisoldhouse.com/roofing/standing-seam-metal-roof-cost", "This Old House, standing seam cost (2026)")
ANGI_TILE = _a("https://www.angi.com/articles/how-much-does-tile-roof-cost.htm", "Angi, tile roof cost")
TOH_TILE = _a("https://www.thisoldhouse.com/roofing/tile-roof-cost", "This Old House, tile roof cost (2026)")
FIXR_TILE = _a("https://www.fixr.com/costs/repair-tile-roof", "Fixr, tile roof repair cost (2025)")
JLC_TILE = _a("https://www.jlconline.com/how-to/roofing/roofing-with-concrete-tile-1_o", "JLC, Roofing With Concrete Tile")
MD_FBC = _a("https://www.miamidade.gov/building/library/2023-fbc-roofing-code-changes.pdf", "Miami-Dade County, 2023 FBC roofing code changes")
HA_SLATE = _a("https://www.homeadvisor.com/cost/roofing/slate-roof", "HomeAdvisor, 2025 slate roof cost guide")
TOH_SLATE = _a("https://www.thisoldhouse.com/roofing/slate-roof-cost", "This Old House, slate roof cost (2026)")
NSA = _a("https://www.slateassociation.org/common-myths-about-slate-roofing/", "National Slate Association")
ANGI_CEDAR = _a("https://www.angi.com/articles/how-much-does-cedar-shake-roof-cost.htm", "Angi, cedar shake roof cost (2026 data)")
CSSB = _a("https://www.cedarbureau.org/cms-assets/documents/26244-377055.difference-between.pdf", "Cedar Shake &amp; Shingle Bureau")
FSM = _a("https://firesafemarin.org/home-hardening/roof/", "FIRESafe MARIN")
HA_SLREP = _a("https://www.homeadvisor.com/cost/roofing/slate-roofing-repair", "HomeAdvisor, slate roof repair cost (June 2026)")
RO_SLATE = _a("https://roofobservations.com/slate-roof-cost-guide/", "Roof Observations, slate roof cost guide (January 2026)")
RO_WEIGHT = _a("https://roofobservations.com/weight-of-roofing-materials/", "Roof Observations, weight of roofing materials")
NPS_29 = _a("https://www.nps.gov/orgs/1739/upload/preservation-brief-29-slate-roofs.pdf", "National Park Service, Preservation Brief 29")
NPS_SYN = _a("https://www.nps.gov/articles/should-i-replace-my-slate-roof-with-a-synthetic.htm", "National Park Service, replacing slate with a synthetic")
HG_COMP = _a("https://homeguide.com/costs/composite-roof-cost", "HomeGuide, composite roof cost")
IBHS_SYN = _a("https://ibhs.org/hail/impact-resistance-of-synthetic-composite-shingles/", "Insurance Institute for Business &amp; Home Safety")
CDI = _a("https://www.insurance.ca.gov/01-consumers/200-wrr/safer-from-wildfires.cfm", "California Department of Insurance, Safer from Wildfires")
ANGI_SYNSHAKE = _a("https://www.angi.com/articles/synthetic-cedar-shake-roofing-cost.htm", "Angi, synthetic cedar shake cost (2025 data)")
HG_SYNSLATE = _a("https://homeguide.com/costs/synthetic-slate-roofing-cost", "HomeGuide, synthetic slate roofing cost")
JLC_METAL = _a("https://www.jlconline.com/how-to/roofing/4-tips-for-trouble-free-metal-roofs/", "JLC, 4 Tips for Trouble-Free Metal Roofs")
SFS = _a("https://us.sfs.com/learn-more/replacing-metal-roof-screws", "SFS (fastener manufacturer), replacing metal roof screws")
TDI = _a("https://tdi.texas.gov/blog/metal-roofs-and-home-insurance-4-key-facts-for-homeowners.html", "Texas Department of Insurance")
DOE = _a("https://www.energy.gov/energysaver/cool-roofs", "U.S. Department of Energy, Energy Saver")
HA_FLAT = _a("https://www.homeadvisor.com/cost/roofing/flat-roof", "HomeAdvisor, 2025 flat roof cost guide")
TOH_FLAT = _a("https://www.thisoldhouse.com/roofing/flat-roof-replacement-cost", "This Old House, flat roof replacement cost (2026)")


import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from places import STATES as _STATES, slug as _slug
from states2 import STATE_NOTES as _SN


def _state_cost_table(label, avg, lo, hi):
    """National average/low/high scaled by each state's BEA Regional Price Parity, rounded to $100."""
    r = lambda x, f: int(round(x * f / 100) * 100)
    rows = []
    for st in sorted(_STATES, key=lambda k: _STATES[k][0]):
        nm = _STATES[st][0]; f = _SN[st]["rpp"] / 100
        rows.append(f'<tr><td><a href="/roofers/{_slug(nm)}/">{label} in {nm}</a></td><td>${r(avg, f):,}</td><td>${r(lo, f):,} to ${r(hi, f):,}</td></tr>')
    return ('<table class="snap"><thead><tr><th>State</th><th>Typical price</th><th>Most jobs</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table>")

_RPP_NOTE = ("Labor and materials cost more in some states than others. This table scales the national HomeAdvisor figures above by each state's overall price level "
             "(U.S. Bureau of Economic Analysis Regional Price Parities), rounded to the nearest $100, so treat it as a rough guide, not a quote. "
             "Click a state for local roofers, storm risks and licensing rules.")


def _src(*links):
    return '<span class="src">Source: ' + "; ".join(links) + ".</span>"


# Each: (path, title tag, h1, meta description, intro, body html, crumb, photo key, faq list, guide-list blurb, related paths)
G6A = [
# ---------------------------------------------------------------- 1. METAL ROOF COST
("/metal-roof-cost/", "Metal Roof Cost 2026: Price per Sq Ft, by Type, Size & State", "How much does a metal roof cost?",
 "Metal roof cost in 2026: about $5,700 to $17,700 for most U.S. homes, or $4 to $30 per sq ft. Prices by panel style, metal, roof size and all 50 states.",
 "Real 2025&ndash;2026 price ranges for every common type of metal roof, and what pushes your quote up or down.",
 f"""<div class="callout quick"><b>Quick answer:</b> A metal roof costs about <b>$4 to $30 per square foot</b> installed. HomeAdvisor's 2025 data puts most jobs at <b>$5,700 to $17,700</b>, averaging about <b>$11,700</b>. Angi's newer figures for <b>steel</b> roofs run higher: about <b>$11 per square foot</b>, or <b>$22,000 for a 2,000 sq ft roof</b>. Corrugated panels cost the least, standing seam costs more, and copper costs the most. {_src(HA_METAL, ANGI_STEEL)}</div>
<h2>Metal roof cost by style</h2>
<p>The style of panel matters more than anything else in your quote. Here are national installed ranges per square foot of roof (materials and labor):</p>
<table><thead><tr><th>Style</th><th>HomeAdvisor (2025)</th><th>NerdWallet (2026)</th><th>What it is</th></tr></thead><tbody>
<tr><td>Corrugated / exposed-fastener panels</td><td>$3.50&ndash;$15</td><td>$4&ndash;$7</td><td>Wavy or ribbed sheets screwed through the face; common on barns, sheds and budget homes</td></tr>
<tr><td>Metal shingles (including stone-coated steel)</td><td>$7&ndash;$22</td><td>$5&ndash;$12 (stone-coated)</td><td>Stamped to look like shingles, shakes, slate or tile</td></tr>
<tr><td>Standing seam</td><td>$7&ndash;$30</td><td>$8&ndash;$14</td><td>Smooth panels joined by raised seams, with hidden fasteners</td></tr></tbody></table>
<p>{_src(HA_METAL, NW_METAL)} One 2026 guide puts standing seam as wide as $8 to $39 per square foot once premium metals and complex roofs are included. {_src(TOH_SS)} For the differences between the two panel systems, see <a href="/standing-seam-metal-roof/">standing seam vs. exposed-fastener metal roofing</a>.</p>
<h2>Cost by metal: steel vs. aluminum vs. copper</h2>
<table><thead><tr><th>Metal</th><th>Installed cost per sq ft</th><th>Typical life</th><th>Notes</th></tr></thead><tbody>
<tr><td><a href="#steel">Steel</a> (galvanized or Galvalume)</td><td>$6&ndash;$16</td><td>40&ndash;70 years (metal roofs in general)</td><td>The most common residential metal; painted finishes</td></tr>
<tr><td>Aluminum</td><td>$4&ndash;$11</td><td>Nearly 50 years without major repairs</td><td>Lightweight and doesn't rust, so it's popular near salt water</td></tr>
<tr><td>Zinc</td><td>$6&ndash;$12</td><td>Over 100 years with proper care</td><td>Develops a natural patina; less common in the U.S.</td></tr>
<tr><td>Copper</td><td>$15&ndash;$30</td><td>Over 100 years</td><td>Premium look, often used on accents, bays and historic homes</td></tr></tbody></table>
<p>{_src(HA_METAL)} "Tin roof" is usually an old name for painted steel today.</p>
<h2 id="steel">How much is a steel roof?</h2>
<p>Steel is the metal on most homes. Angi's 2026 data puts a steel roof at about <b>$11 per square foot</b> installed, with most between $6 and $16. By size of roof:</p>
<table><thead><tr><th>Roof area</th><th>Average steel roof</th><th>Range</th></tr></thead><tbody>
<tr><td>1,200 sq ft</td><td>$13,200</td><td>$7,200&ndash;$19,200</td></tr>
<tr><td>1,500 sq ft</td><td>$16,500</td><td>$9,000&ndash;$24,000</td></tr>
<tr><td>2,000 sq ft</td><td>$22,000</td><td>$12,000&ndash;$32,000</td></tr>
<tr><td>2,500 sq ft</td><td>$27,500</td><td>$15,000&ndash;$40,000</td></tr>
<tr><td>3,000 sq ft</td><td>$33,000</td><td>$18,000&ndash;$48,000</td></tr></tbody></table>
<p>{_src(ANGI_STEEL)} Use the area of the roof, not the floor area of the house. Slope and overhangs make the roof bigger. Our <a href="/roof-cost-calculator/">roof cost calculator</a> estimates it for you.</p>
<h3>Steel price by gauge</h3>
<p>Gauge is the thickness of the steel, and a <b>lower number is thicker</b>. These are prices for corrugated galvanized steel sheets alone, before labor:</p>
<table><thead><tr><th>Gauge</th><th>Material only, per sq ft</th></tr></thead><tbody>
<tr><td>29 (thinnest here)</td><td>$1.00&ndash;$1.50</td></tr>
<tr><td>26</td><td>$1.00&ndash;$2.50</td></tr>
<tr><td>24</td><td>$2.00&ndash;$3.50</td></tr>
<tr><td>22 (thickest here)</td><td>$3.50&ndash;$5.00</td></tr></tbody></table>
<p>{_src(HG_CORR)} Labor is a large share of the bill, so thicker steel raises the total by less than these prices suggest.</p>
<h3>Paint finish: standard vs. Kynar (PVDF)</h3>
<p>One roofing consultant's 2026 averages, including labor and removal of the old roof, show what the better paint adds:</p>
<table><thead><tr><th>Steel style</th><th>Standard finish, per sq ft</th><th>PVDF (Kynar), per sq ft</th></tr></thead><tbody>
<tr><td>Exposed-fastener panels</td><td>$8.25</td><td>$10.30</td></tr>
<tr><td>Steel shingles</td><td>$10.50</td><td>$13.10</td></tr>
<tr><td>Standing seam</td><td>$12.75</td><td>$15.90</td></tr></tbody></table>
<p>{_src(RO_STEEL)}</p>
<h2 id="2000">Metal roof cost for a 2,000 sq ft roof, by style</h2>
<p>These totals multiply 2,000 square feet of roof (20 squares) by HomeAdvisor's ranges. Add tear-off of the old roof and any decking repair.</p>
<table><thead><tr><th>Style</th><th>Per sq ft</th><th>2,000 sq ft roof</th></tr></thead><tbody>
<tr><td>Corrugated / exposed-fastener</td><td>$3.50&ndash;$15</td><td>$7,000&ndash;$30,000</td></tr>
<tr><td>Metal shingles</td><td>$7&ndash;$22</td><td>$14,000&ndash;$44,000</td></tr>
<tr><td>Standing seam</td><td>$7&ndash;$30</td><td>$14,000&ndash;$60,000</td></tr>
<tr><td>Copper</td><td>$15&ndash;$30</td><td>$30,000&ndash;$60,000</td></tr></tbody></table>
<p>{_src(HA_METAL)}</p>
<h3>Why cost guides disagree</h3>
<p>For a 2,000 sq ft job, published averages for metal run from about $22,000 (Angi, steel) to more than $57,000 (This Old House, all metals). They use different metals, labor rates and definitions of size (roof area or house size). Treat any national average as a starting point, and compare at least two written quotes for the same panel. {_src(ANGI_STEEL, _a("https://www.thisoldhouse.com/roofing/metal-roofing-cost", "This Old House, metal roofing cost (2026)"))}</p>
<h2 id="state">Metal roof cost by state</h2>
<p>{_RPP_NOTE}</p>
""" + _state_cost_table("Metal roof cost", 11700, 5700, 17700) + f"""
<h2 id="per-year">Metal roof cost per year of life</h2>
<p>A metal roof costs more up front, so the fair comparison is cost per year it lasts. Home inspectors' life-expectancy chart puts metal roofs at 40 to 80 years, architectural asphalt shingles at about 30, 3-tab shingles at about 20, and copper at 70 or more, assuming normal maintenance. {_src(NACHI_LIFE)} At the national average of about $11,700, a metal roof that lasts 40 to 80 years works out to roughly $146 to $293 per year. The longer you plan to stay in the house, the more of that life you actually use; if you expect to sell within about 10 years, compare the up-front price instead, and see <a href="/metal-roof-vs-shingles/">metal vs. shingles</a>.</p>
<h2 id="tax-credit">Is there a tax credit for a metal roof in 2026?</h2>
<p>No federal one. The IRS says the energy efficient home improvement credit (section 25C) "will not be allowed for any property placed in service after December 31, 2025." {_src(IRS_OBBB)} A metal roof installed in 2026 doesn't qualify for a federal energy credit, whatever a sales pitch says. State programs and insurance discounts are a different matter: some states and insurers reward impact-rated or FORTIFIED roofs (see <a href="/fortified-roof/">FORTIFIED roofs</a>). Ask your insurer whether a metal roof lowers your premium before you sign.</p>
<h2>What drives the price</h2>
<ul><li><b>Labor:</b> about 60% of a metal roof's total cost, so local labor rates and crew experience swing the price. {_src(HA_METAL)}</li>
<li><b>Tear-off:</b> removing and disposing of the old roof typically adds $1,000 to $5,000. {_src(HA_METAL)} Some areas allow metal over one layer of shingles; see <a href="/roof-overlay-vs-tear-off/">overlay vs. tear-off</a>.</li>
<li><b>Permits:</b> often $250 to $500. {_src(HA_METAL)}</li>
<li><b>Roof shape:</b> steep pitches, valleys, dormers, chimneys and skylights mean more cutting, trim and flashing.</li>
<li><b>Panel gauge and finish:</b> thicker metal and premium paint systems cost more. Kynar 500 finishes commonly carry a 30-year paint warranty. {_src(TOH_SS)}</li>
<li><b>Extras:</b> snow guards in snow country, new underlayment, decking repair, gutters and ridge vents.</li></ul>
<h2>Is a metal roof worth it?</h2>
<p>For bare Galvalume standing seam there is field evidence: a study of 14 low-slope buildings in five U.S. climate regions found no significant red rust after up to 35 years, and projected a life of more than 60 years with yearly cleaning and inspection. The study was sponsored by metal roofing trade groups and peer reviewed by an outside engineering firm. {_src(MCA_LIFE)} A typical asphalt shingle replacement runs about $4 to $11 per square foot, so metal costs more up front but may outlast two shingle roofs. <span class="src">Source: Angi data, as reported by <a href="https://www.nerdwallet.com/home-ownership/home-improvement/learn/roof-replacement-cost" rel="nofollow noopener">NerdWallet</a>.</span> See <a href="/how-long-does-a-roof-last/">how long a roof lasts</a>.</p>
<ul><li><b>Resale:</b> homeowners recoup close to 60% of a new metal roof's cost at sale, on average. {_src(HA_METAL)}</li>
<li><b>Energy:</b> a reflective roof can stay more than 50&deg;F cooler than a conventional roof on a sunny afternoon, with the biggest savings in hot climates. Factory-painted "cool" metal performs better than bare metal, which reflects sunlight but sheds heat poorly. {_src(DOE)}</li>
<li><b>Insurance:</b> some insurers discount metal roofs, but a discount may come with a cosmetic damage exclusion, so hail dents that don't cause leaks may not be paid. {_src(TDI)} This matters most in the hail belt.</li></ul>
<p>Payback is best if you'll stay in the home for many years. If you plan to sell soon, compare against <a href="/metal-roof-vs-shingles/">architectural shingles</a>.</p>
<h2>What a fair metal roof quote includes</h2>
<ol><li>Panel style, metal, gauge and paint system by name.</li>
<li>Tear-off or overlay, plus a per-sheet price for any decking replacement.</li>
<li>Underlayment type (high-temperature synthetic is common under metal).</li>
<li>All trim and flashing: ridge, eaves, rakes, valleys, walls, chimneys and pipe boots.</li>
<li>Ventilation plan, snow guards if needed, permit and cleanup.</li>
<li>Manufacturer finish warranty plus the roofer's workmanship warranty in writing.</li></ol>
<h2>Get metal roof quotes you can compare</h2>
<p>Metal is a specialty. Ask at least two experienced metal installers to quote the same panel and scope, and ask each for photos of past metal jobs. Bedrock Roof connects you with independent local roofers for a <a href="#quote">free quote</a> and inspection.</p>""",
 "Metal roof cost", "metal",
 [("Can I get a tax credit for a metal roof in 2026?", "Not a federal one. The IRS says the energy efficient home improvement credit (section 25C) is not allowed for property placed in service after December 31, 2025. Check state, utility and insurer programs instead."),
  ("How long does a metal roof last?", "About 40 to 80 years with normal maintenance, according to InterNACHI's life-expectancy chart, compared with about 30 years for architectural asphalt shingles and 20 for 3-tab shingles."),
  ("How much does a metal roof cost?", "Most U.S. homes pay about $5,700 to $17,700 for a metal roof, with an average around $11,700, or roughly $4 to $30 per square foot installed, according to HomeAdvisor's 2025 data. Standing seam and copper cost the most."),
  ("How much is a metal roof on a 2,000 sq ft house?", "Measure the roof, not the floor: a 2,000 sq ft one-story house usually has more than 2,000 sq ft of roof. For 2,000 sq ft of roof, Angi's 2026 data puts a steel roof at about $22,000, with a range of $12,000 to $32,000. Corrugated panels can cost less and copper can reach $60,000."),
  ("Is a metal roof worth the extra cost?", "Often, if you stay long enough. Metal roofs are expected to last 40 to 70 years, much longer than typical asphalt shingles, so one metal roof can outlast two shingle roofs."),
  ("How much is a steel roof?", "About $11 per square foot installed, with a typical range of $6 to $16, according to Angi's 2026 data. That is about $16,500 for 1,500 sq ft of roof, $22,000 for 2,000 sq ft and $33,000 for 3,000 sq ft."),
  ("What is the cheapest type of metal roof?", "Exposed-fastener corrugated or ribbed steel panels are usually the cheapest, at about $3.50 to $15 per square foot installed. They need periodic screw maintenance."),
  ("Does a metal roof lower insurance?", "Some insurers offer a discount, but not all, and the discount may come with a cosmetic damage exclusion for hail dents. Ask your agent before you choose."),
  ("How much does it cost to replace a shingle roof with metal?", "Expect the metal price for your style plus tear-off of the old shingles, which typically adds $1,000 to $5,000. On a 2,000 sq ft roof that is roughly $8,000 to $35,000 for exposed-fastener panels and $15,000 to $65,000 for standing seam."),
  ("Is a metal roof cheaper in some states?", "Yes. Labor is about 60% of the cost, so states with lower overall prices, such as much of the South and Midwest, tend to come in below the national average, while California, Hawaii, New Jersey and the Northeast run higher. See the state table on this page.")],
 "Metal roof prices by style, metal and home size.",
 ["/standing-seam-metal-roof/", "/metal-roof-vs-shingles/", "/roof-replacement-cost/", "/roof-cost-calculator/"]),

# ---------------------------------------------------------------- 2. TILE ROOF COST
("/tile-roof-cost/", "Tile Roof Cost 2026: Clay vs Concrete Prices | Bedrock Roof", "How much does a tile roof cost?",
 "A tile roof costs about $8,500 to $26,200, or $7 to $25 per sq ft. Compare clay vs concrete, re-lay vs replacement, and Florida and Southwest factors.",
 "Clay and concrete tile prices, when an underlayment re-lay is enough, and what changes the cost in Florida, the Southwest and California.",
 f"""<div class="callout quick"><b>Quick answer:</b> A new tile roof typically costs about <b>$8,500 to $26,200</b>, with an average around <b>$17,300</b>, or <b>$7 to $25 per square foot</b> installed. Concrete tile runs about $9 to $18 per square foot and clay about $8 to $25. If your tiles are still sound, a lift-and-relay (new underlayment, same tiles) can avoid buying new tile. Switching from shingles to tile may need $1,000 to $10,000 of structural work. {_src(ANGI_TILE)}</div>
<h2>Clay vs. concrete tile cost</h2>
<table><thead><tr><th></th><th>Concrete tile</th><th>Clay tile</th></tr></thead><tbody>
<tr><td>Material only, per sq ft</td><td>$2&ndash;$4</td><td>$3&ndash;$7</td></tr>
<tr><td>Installed, per sq ft (Angi)</td><td>$9&ndash;$18</td><td>$8&ndash;$25</td></tr>
<tr><td>Installed, per sq ft (This Old House)</td><td>$7&ndash;$19</td><td>$8&ndash;$22</td></tr>
<tr><td>Expected life</td><td>Up to about 50 years</td><td>About 100 years when properly installed</td></tr>
<tr><td>Weight</td><td>About 9&frac12;&ndash;12 lb per sq ft (lightweight versions 5&frac12;&ndash;7)</td><td>Heavy; check the product spec</td></tr></tbody></table>
<p>{_src(ANGI_TILE, TOH_TILE, JLC_TILE)} For comparison, asphalt shingles weigh about 2&frac12; to 4 lb per square foot. {_src(JLC_TILE)} Concrete is the budget tile; clay costs more but keeps its color and usually lasts longer. Style matters too: barrel and mission profiles cost more to install than flat or interlocking tile. {_src(ANGI_TILE)} For background on both, see our <a href="/tile-roof/">tile roof guide</a>.</p>
<h2>Full replacement vs. underlayment-only re-lay</h2>
<p>On many tile roofs, the tiles outlast what's under them. Good underlayment lasts 25 years or more depending on climate, while tile can last 50 to 100. {_src(FIXR_TILE, TOH_TILE)} That gives you two very different jobs:</p>
<ul><li><b>Lift-and-relay (re-lay):</b> crews remove the tiles, replace the underlayment, battens and flashing, then reinstall the original tiles plus replacements for any broken ones. You skip the cost of new tile, but the labor is heavy. New underlayment alone runs about $2 to $3 per square foot. {_src(ANGI_TILE)}</li>
<li><b>Full replacement:</b> new tile, underlayment and flashing. It makes sense when the tiles are brittle, discontinued, cracked across large areas, or when you want a different look. Removing and disposing of the old roof adds about $1 to $5 per square foot. {_src(ANGI_TILE)}</li></ul>
<p>Expect breakage during a re-lay. Ask how many spare tiles the roofer plans for, and where they'll source matches. See <a href="/roof-underlayment/">roof underlayment</a>.</p>
<h2>Structural reinforcement</h2>
<p>Tile is several times heavier than shingles. If your home has never had tile, budget for a structural engineer's review and possible framing upgrades, which typically cost $1,000 to $10,000. {_src(ANGI_TILE)} Builders' guidance is to have the framing checked by an engineer before switching from shingles to concrete tile. {_src(JLC_TILE)} Lightweight concrete tile can reduce or avoid reinforcement. Replacing tile with tile usually doesn't need new framing, unless there's rot or sagging. See <a href="/sagging-roof/">sagging roof</a>.</p>
<h2>Regional factors: Florida, the Southwest and California</h2>
<p><b>Florida.</b> Tile roofs face strict hurricane rules. In Miami-Dade and Broward's High-Velocity Hurricane Zone, tile systems and their attachment are tested, and tile underlayments other than the standard 30/90 system need a Notice of Acceptance (product approval). Under the state's 25% rule, if 25% or more of a roof built under the 2007 code or later is repaired or replaced, that portion must meet the current code. {_src(MD_FBC)} Attachment method (foam adhesive, mortar or mechanical fasteners) affects price and wind rating, so ask which one each bidder is quoting. A <a href="/wind-mitigation-inspection/">wind mitigation inspection</a> afterward may lower your insurance premium.</p>
<p><b>Southwest (Arizona, Nevada, New Mexico, inland Texas).</b> Tile handles heat well, and clay is well suited to hot climates. {_src(TOH_TILE)} The weak point is usually the underlayment baking in the sun, so many owners face a re-lay before the tiles wear out. Monsoon storms then find any gaps.</p>
<p><b>California.</b> Clay and concrete tile are Class A fire-rated, which counts toward the state's Safer from Wildfires insurance discount program. {_src(CDI)} In wildfire areas, ask about closing the open ends of tiles at the eaves so embers can't lodge underneath.</p>
<p><b>Cold climates.</b> Tile doesn't stand up well to repeated freeze-thaw cycles, which can crack it. {_src(TOH_TILE)} If you're in snow country, ask for tile rated for freeze-thaw.</p>
<h2>Repair costs, if you don't need a whole roof</h2>
<p>Tile roof repairs typically cost $900 to $2,300, with a national average around $1,800. Fixing a cracked tile runs about $25 to $50 per tile. {_src(FIXR_TILE)} Angi suggests replacement becomes worth considering once a roof is older than about two-thirds of its expected life. {_src(ANGI_TILE)} See <a href="/roof-repair-or-replace/">repair or replace</a>.</p>
<h2>What a fair tile roof quote includes</h2>
<ol><li>Re-lay or replacement, stated clearly, with the tile brand and profile.</li>
<li>Underlayment type and number of layers, and whether it is code-approved locally.</li>
<li>Battens, flashing (valleys, walls, chimneys), and new pipe and vent flashings.</li>
<li>Attachment method and wind rating in hurricane areas.</li>
<li>Spare-tile allowance and price per extra broken tile.</li>
<li>Engineer's letter, if switching from a lighter roof; permit and cleanup.</li></ol>
<h2>Get a tile roof quote</h2>
<p>Not every roofer works on tile. Ask how many tile roofs the crew has done and how they walk on tile without breaking it. Bedrock Roof can connect you with independent local tile roofers for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Tile roof cost", "home5",
 [("How much does a tile roof cost?", "Most tile roofs cost about $8,500 to $26,200, with an average around $17,300, or $7 to $25 per square foot installed, according to Angi. Clay usually costs more than concrete."),
  ("Is clay or concrete tile cheaper?", "Concrete tile is usually cheaper, at about $2 to $4 per square foot for material versus $3 to $7 for clay. Clay tends to last longer and keep its color better."),
  ("Can you replace the underlayment and reuse the tiles?", "Yes, if the tiles are in good condition. A lift-and-relay removes the tiles, installs new underlayment and flashing, and puts the same tiles back, which avoids buying new tile."),
  ("How long does tile roof underlayment last?", "Good-quality underlayment lasts about 25 years or more depending on climate, which is usually much less than the tiles themselves."),
  ("Do I need to reinforce my roof for tile?", "Often, if the house had shingles before. Tile is several times heavier, so an engineer should check the framing; reinforcement typically costs $1,000 to $10,000.")],
 "Clay vs concrete prices, re-lay vs replace, regional costs.",
 ["/tile-roof/", "/roof-underlayment/", "/wind-mitigation-inspection/", "/roof-replacement-cost/"]),

# ---------------------------------------------------------------- 3. SLATE ROOF COST
("/slate-roof-cost/", "Slate Roof Cost 2026: Natural vs Synthetic Prices | Bedrock Roof", "How much does a slate roof cost?",
 "Natural slate costs about $20 to $30 per sq ft installed and synthetic $10 to $15. Totals by roof size, repair vs replace, weight and hiring a slater.",
 "What natural and synthetic slate cost, why slate repairs often beat replacement, and how to find a real slate specialist.",
 f"""<div class="callout quick"><b>Quick answer:</b> Natural slate typically costs about <b>$20 to $30 per square foot</b> installed, and synthetic slate about <b>$10 to $15</b>, according to HomeAdvisor's 2025 data. That's often around $30,000 for a 1,500 sq ft roof in natural slate. Natural slate can last 50 to 200 years, so on an existing slate roof, repairing it is often far cheaper: the average slate repair is about <b>$2,078</b>. {_src(HA_SLATE, TOH_SLATE, HA_SLREP)}</div>
<h2>Natural vs. synthetic slate cost</h2>
<table><thead><tr><th></th><th>Natural slate</th><th>Synthetic slate</th></tr></thead><tbody>
<tr><td>Installed cost per sq ft (HomeAdvisor)</td><td>$20&ndash;$30</td><td>$10&ndash;$15</td></tr>
<tr><td>Installed cost per sq ft (This Old House)</td><td>$10&ndash;$30, average $20</td><td>$4&ndash;$12, average $8</td></tr>
<tr><td>Lifespan</td><td>50&ndash;200 years (hard slate up to 200; soft slate 50&ndash;125)</td><td>50&ndash;100 years (newer products, shorter track record)</td></tr>
<tr><td>Weight</td><td>Up to about 4 times asphalt</td><td>Light; usually no reinforcement</td></tr></tbody></table>
<p>{_src(HA_SLATE, TOH_SLATE)} Published ranges differ because some include hybrid or bargain products and some don't. Treat them as starting points and get local bids. For more on look-alike options, see <a href="/synthetic-roofing/">synthetic slate and shake</a>.</p>
<h2>Slate cost per square, by type and thickness</h2>
<p>Roofers price by the "square", which is 100 square feet. These are one roofing consultant's 2026 national averages, installed:</p>
<table class="snap"><thead><tr><th>Slate</th><th>Per sq ft</th><th>Per square</th></tr></thead><tbody>
<tr><td>Synthetic slate (plastic or rubber composite)</td><td>$12.60</td><td>$1,260</td></tr>
<tr><td>Hybrid (short slates over a membrane)</td><td>$16.00</td><td>$1,600</td></tr>
<tr><td>Soft natural slate, 1/4 inch</td><td>$17.80</td><td>$1,780</td></tr>
<tr><td>Hard natural slate, 1/4 inch</td><td>$24.05</td><td>$2,405</td></tr>
<tr><td>Hard slate, 3/8 to 1/2 inch</td><td>$31.26</td><td>$3,126</td></tr>
<tr><td>Hard slate, 3/4 inch and up</td><td>$38.48</td><td>$3,848</td></tr></tbody></table>
<p>{_src(RO_SLATE)} The same guide says roofs steeper than 6 in 12 can cost up to 50% more, and many slate roofs are that steep. {_src(RO_SLATE)}</p>
<h2>Slate roof vs asphalt shingles</h2>
<p>Asphalt shingles run about $4 to $11 per square foot replaced, so natural slate at $20 to $30 costs roughly three to five times as much. In return, shingles commonly last 15 to 30 years and slate 50 to 200. Slate rarely pays back for someone selling in ten years. It makes most sense on a house that already has it, or one you mean to keep in the family. See <a href="/roof-replacement-cost/">roof replacement cost</a>.</p>
<h2>Total cost by roof size</h2>
<table><thead><tr><th>Roof size</th><th>Natural slate range</th><th>Average</th></tr></thead><tbody>
<tr><td>1,200 sq ft</td><td>$12,000&ndash;$36,000</td><td>$24,000</td></tr>
<tr><td>1,600 sq ft</td><td>$16,000&ndash;$48,000</td><td>$32,000</td></tr>
<tr><td>2,000 sq ft</td><td>$20,000&ndash;$60,000</td><td>$40,000</td></tr>
<tr><td>2,400 sq ft</td><td>$24,000&ndash;$72,000</td><td>$48,000</td></tr>
<tr><td>3,000 sq ft</td><td>$30,000&ndash;$90,000</td><td>$60,000</td></tr></tbody></table>
<p>{_src(TOH_SLATE)} Roof area is larger than your floor area, so measure the roof, not the house. Our <a href="/roof-cost-calculator/">roof cost calculator</a> can help.</p>
<h2>What drives slate roof cost</h2>
<ul><li><b>Slow, skilled labor:</b> labor is roughly 40% to 50% of the total, and a natural slate roof takes about 10 to 12 hours per square (100 sq ft) to install. {_src(HA_SLATE)}</li>
<li><b>Slate quality:</b> hard slate runs about $20 to $30 per square foot installed, soft slate $10 to $30. {_src(TOH_SLATE)}</li>
<li><b>Tear-off:</b> removing the existing roof typically costs $1,000 to $5,000. {_src(HA_SLATE)}</li>
<li><b>Structure:</b> reinforcement, if needed, runs $1,000 to $10,000. {_src(HA_SLATE)}</li>
<li><b>Flashing:</b> slate roofs are usually paired with long-lived copper flashing, valleys and snow guards, which add cost but match the slate's life.</li></ul>
<h2>Slate roof repair cost</h2>
<table class="snap"><thead><tr><th>Slate repair</th><th>Typical price</th></tr></thead><tbody>
<tr><td>Average repair</td><td>$2,078; most $791 to $3,366</td></tr>
<tr><td>One or two slates</td><td>About $400</td></tr>
<tr><td>Each slate on a larger repair</td><td>$50 to $200</td></tr>
<tr><td>Natural slate, by area</td><td>$5 to $15 per sq ft</td></tr>
<tr><td>Inspection, about every five years</td><td>$130 to $360</td></tr></tbody></table>
<p>{_src(HA_SLREP)} The first slate costs the most because you pay for the ladders and setup, so have every loose or cracked slate fixed in one visit.</p>
<h2>Repair vs. replace: why slate is different</h2>
<p>On most roofs, the covering wears out first. On a slate roof, the nails, flashing and underlayment often fail long before the stone does. That means an old slate roof that leaks may need targeted work, not a new roof.</p>
<ul><li>A broken slate can be removed with a tool called a slate ripper and replaced with a matching slate. {_src(NSA)}</li>
<li>Re-slating (reinstalling slate over sound structure, often reusing good slate) runs about $8 to $16 per square foot, below the cost of a new natural slate roof. {_src(TOH_SLATE)}</li>
<li><b>The 20% guide:</b> if 20% or more of the slates on a roof or slope are broken, cracked, missing or sliding, replacing that slope is usually cheaper than fixing slates one by one. {_src(NPS_29)}</li>
<li>Full replacement also makes sense when many slates are soft, flaking or splitting into layers, or when most fasteners have rusted through.</li></ul>
<p><b>Know your slate.</b> Where the stone was quarried tells you how much life is left. The National Park Service gives about 125 years for Vermont and New York slate, 175 years or more for Buckingham, Virginia slate, and more than 60 years for Pennsylvania soft-vein slate. {_src(NPS_29)} A 90-year-old Vermont slate roof may have decades left, while a soft-vein roof of the same age may be near its end.</p>
<p>Get a slate-experienced roofer to assess the slate itself before anyone quotes a tear-off. See <a href="/roof-repair-or-replace/">repair or replace</a>.</p>
<h2>Weight: can your house carry slate?</h2>
<p>Quarter-inch natural slate weighs about 935 pounds per square (about 9.35 lb per square foot), and half-inch slate about 18.7 lb per square foot. {_src(NSA)} For a house that has never had slate, a licensed structural engineer should confirm the framing can carry the load. {_src(NSA)} Replacing slate with slate on the same framing usually doesn't need new structure. Synthetic slate is much lighter, which is one reason people choose it when converting from shingles.</p>
<h2>Common slate roof problems that aren't the slate</h2>
<p>When an old slate roof leaks, the cause is usually one of these, and each can be fixed without replacing the whole roof:</p>
<ul><li><b>Worn flashing:</b> valleys, chimney and wall flashing made of thin steel or old copper eventually wear through.</li>
<li><b>Nail failure:</b> rusted nails let individual slates slip out of place, leaving gaps.</li>
<li><b>Broken slates:</b> often from people walking on the roof, falling limbs or ice.</li>
<li><b>Ridge and hip problems:</b> mortar or caps at the top of the roof loosen over time.</li>
<li><b>Gutters and snow guards:</b> damaged hangers and guards can tear slates loose.</li></ul>
<p>A good slater will tell you which of these you have and price repairs separately from any replacement option. See <a href="/roof-leak/">roof leak</a> for what to do in the meantime.</p>
<h2>Finding a slate specialist</h2>
<p>There are fewer slaters working today than 25 years ago. {_src(NSA)} General roofers sometimes recommend replacement because they don't repair slate. The National Park Service suggests looking the roof over every year and after bad storms, with a slate professional inspecting it every five to seven years. {_src(NPS_29)} Questions to ask:</p>
<ol><li>How many slate roofs have you repaired or installed in the last few years? Can I see some?</li>
<li>How will you access the roof without walking on and cracking the slate (hook ladders, roof brackets)?</li>
<li>Where will you source matching slate for repairs?</li>
<li>What nails and flashing metal will you use? (Copper or stainless are typical on slate.)</li></ol>
<p><b>Red flags:</b> smearing roof cement over slate, face-nailing replacements without a plan to seal, or pushing asphalt shingles over a roof that only needs repairs. See <a href="/questions-to-ask-a-roofer/">questions to ask a roofer</a>.</p>
<h2>Get a slate roof assessment</h2>
<p>Whether you're repairing a century-old slate roof or pricing a new one, start with an honest assessment from someone who works on slate. Bedrock Roof can connect you with independent local roofers for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Slate roof cost", "home3",
 [("How much does slate roof repair cost?", "The average is about $2,078, and most repairs fall between $791 and $3,366, according to HomeAdvisor's 2026 data. Replacing one or two slates runs about $400."),
  ("How much does slate cost per square?", "A square is 100 square feet. Roof Observations' 2026 averages are about $2,405 per square installed for standard hard slate, $1,780 for soft slate and $1,260 for synthetic."),
  ("How much does a slate roof cost?", "Natural slate typically costs about $20 to $30 per square foot installed and synthetic slate about $10 to $15, according to HomeAdvisor. A 1,500 sq ft natural slate roof often runs around $30,000."),
  ("Is synthetic slate cheaper than real slate?", "Yes. Synthetic slate usually costs roughly half as much installed, is much lighter, and rarely needs structural reinforcement, though its track record is far shorter than natural slate's."),
  ("How long does a slate roof last?", "Natural slate can last 50 to 200 years. Hard slate is at the top of that range and soft slate at the bottom, usually 50 to 125 years."),
  ("How much does a slate roof weigh?", "Quarter-inch slate weighs about 935 pounds per 100 square feet, or about 9.35 lb per square foot, according to the National Slate Association. Thicker slate weighs more."),
  ("Should I repair or replace my slate roof?", "If the slates themselves are still hard and sound, repairs to flashing, fasteners and broken slates are usually far cheaper than replacement. Have a slate specialist assess the stone first.")],
 "Natural vs synthetic slate prices, weight and repairs.",
 ["/synthetic-roofing/", "/roof-repair-or-replace/", "/roofing-materials/", "/how-long-does-a-roof-last/"]),

# ---------------------------------------------------------------- 4. CEDAR SHAKE ROOF
("/cedar-shake-roof/", "Cedar Shake Roof Cost 2026, Lifespan and Upkeep | Bedrock Roof", "Cedar shake roof: cost, lifespan and maintenance",
 "Cedar shake roofs cost about $15,800 to $30,000, or $6 to $15 per sq ft, and last up to 60 years with care. Shakes vs shingles, fire ratings and insurance.",
 "What a cedar roof costs, how long it really lasts, the upkeep it needs, and what to know in wildfire country.",
 f"""<div class="callout quick"><b>Quick answer:</b> A cedar shake roof typically costs about <b>$15,800 to $30,000</b>, with an average around <b>$21,000</b>, or <b>$6 to $15 per square foot</b> installed. With proper installation and maintenance it can last up to about 60 years. {_src(ANGI_CEDAR)} Untreated wood shakes are not Class A fire-rated, so in wildfire areas you'll want pressure-treated, fire-retardant shakes in a Class A assembly, or another material. {_src(CDI, FSM)}</div>
<h2>Shakes vs. shingles: what's the difference?</h2>
<p>Cedar "shakes" and cedar "shingles" are different products, and the industry says there's no such thing as a "shake shingle." {_src(CSSB)}</p>
<table><thead><tr><th></th><th>Cedar shakes</th><th>Cedar shingles</th></tr></thead><tbody>
<tr><td>How they're made</td><td>Split on at least one face (handsplit and resawn), or tapersawn on both sides</td><td>Sawn on both sides</td></tr>
<tr><td>Look</td><td>Thick, rustic, deep shadow lines</td><td>Thinner, smoother, tailored</td></tr>
<tr><td>Common lengths</td><td>18 and 24 inches</td><td>16, 18 and 24 inches</td></tr>
<tr><td>Cost</td><td>Higher</td><td>Usually lower</td></tr></tbody></table>
<p>{_src(CSSB, ANGI_CEDAR)}</p>
<h2>Cedar roof cost by grade</h2>
<table><thead><tr><th>Grade</th><th>Installed cost per sq ft</th></tr></thead><tbody>
<tr><td>Common</td><td>$6&ndash;$8</td></tr>
<tr><td>Select</td><td>$7&ndash;$11</td></tr>
<tr><td>Straight-grain (premium)</td><td>$8&ndash;$15</td></tr></tbody></table>
<p>{_src(ANGI_CEDAR)} Most roofs land between about $15,800 and $30,000, but very small or very large and complex roofs can fall anywhere from about $9,000 to $52,500. {_src(ANGI_CEDAR)} Fire-retardant treatment adds cost, typically $200 to $1,000 on average where it isn't already built into the product. {_src(ANGI_CEDAR)} Other drivers: roof pitch, tear-off, decking (many cedar roofs use spaced or "skip" sheathing), and the shrinking number of crews who install wood well.</p>
<h2>How long a cedar roof lasts</h2>
<p>A well-installed, well-maintained cedar roof can last up to about 60 years, roughly two to three times as long as asphalt shingles. {_src(ANGI_CEDAR)} In practice, life depends heavily on climate and care:</p>
<ul><li><b>Shade and moisture</b> (Pacific Northwest, New England, under trees) lead to moss, rot and shorter life.</li>
<li><b>Debris</b> left in valleys and between shakes traps water.</li>
<li><b>Ventilation</b> under and behind the wood lets it dry between storms.</li>
<li><b>Hot, dry sun</b> causes splitting and cupping over time.</li></ul>
<p>Compare materials in <a href="/how-long-does-a-roof-last/">how long a roof lasts</a>.</p>
<h2>Maintenance: what cedar needs</h2>
<ul><li><b>Keep it clean:</b> clear leaves and needles from valleys, gutters and keyways at least yearly.</li>
<li><b>Treat moss and algae:</b> an algaecide or fungicide treatment typically costs $200 to $1,000. {_src(ANGI_CEDAR)} Avoid high-pressure washing, which can strip and gouge the wood.</li>
<li><b>Preservative or sealant:</b> commonly about $2 to $5 per square foot. {_src(ANGI_CEDAR)}</li>
<li><b>Spot repairs:</b> replacing split or missing shakes averages about $750. {_src(ANGI_CEDAR)}</li>
<li><b>Trim trees</b> back from the roof to let it dry and reduce debris.</li></ul>
<p>A cedar roof that gets this upkeep usually costs far less over its life than one that's ignored until it needs replacing.</p>
<h2>Fire ratings and wildfire zones</h2>
<p>Roof coverings are rated Class A (most fire-resistant), B, C, or unrated. Class A should be the choice for anyone in a wildfire-prone area. {_src(FSM)} Key facts for wood:</p>
<ul><li>An untreated wood shake or shingle roof is considered the greatest threat to a home in a wildfire. If you can't find documentation, assume it's untreated. {_src(FSM)}</li>
<li>Shakes pressure-impregnated with fire-retardant chemicals can achieve a Class A rating as an assembly, meaning extra layers are required between the shakes and the sheathing. {_src(FSM)}</li>
<li>In California, treated shakes must pass a natural weathering test and be listed by the Office of the State Fire Marshal. Some communities, in and outside California, prohibit wood roofs even when treated. {_src(FSM)}</li></ul>
<p>If you're in the wildfire West, check with your city or county building department before you price cedar.</p>
<h2>Cedar roofs and home insurance</h2>
<p>California's insurance department notes that wood shake shingles are not Class A fire-resistant rated, while asphalt shingles, concrete and clay tile, and metal generally are. A Class A roof is one of the steps in the state's Safer from Wildfires program, which qualifies homeowners for insurance discounts. {_src(CDI)} Elsewhere, insurers set their own rules for wood roofs. Before you commit, ask your agent how a cedar roof would affect your premium, deductibles and ability to renew, and get the answer in writing. Nobody can promise how an insurer will treat a claim.</p>
<h2>Alternatives that keep the look</h2>
<p>If fire rules, insurance or maintenance rule out real cedar, consider <a href="/synthetic-roofing/">synthetic (composite) shake</a>, stone-coated steel shake (see <a href="/metal-roof-cost/">metal roof cost</a>), or architectural shingles with a wood-tone blend.</p>
<h2>Questions to ask a cedar roofer</h2>
<ol><li>Which grade and type are you quoting: handsplit shakes, tapersawn shakes or sawn shingles?</li>
<li>Are they treated with a pressure-impregnated fire retardant, and what is the fire rating of the full assembly?</li>
<li>Will you install over solid sheathing or spaced sheathing, and what underlayment or interlayment goes between courses?</li>
<li>What fasteners will you use? (Stainless steel nails are common for cedar.)</li>
<li>How many wood roofs has your crew installed, and can I see one that's a few years old?</li>
<li>What maintenance do you recommend in my climate, and do you offer it?</li></ol>
<h2>Get a cedar roof quote</h2>
<p>Ask for the grade, the treatment and fire rating, the underlayment and sheathing plan, and the crew's experience with wood. Bedrock Roof can connect you with independent local roofers for a <a href="#quote">free quote and inspection</a>.</p>""",
 "Cedar shake roof", "home2",
 [("How much does a cedar shake roof cost?", "Most cedar shake roofs cost about $15,800 to $30,000, with an average around $21,000, or $6 to $15 per square foot installed, according to Angi."),
  ("How long does a cedar shake roof last?", "Up to about 60 years with proper installation and regular maintenance. Shade, trapped debris and poor ventilation shorten its life."),
  ("Are cedar shake roofs fire resistant?", "Untreated cedar is not. Shakes pressure-treated with fire retardant can earn a Class A rating as part of a tested assembly, and some communities ban wood roofs entirely."),
  ("What's the difference between cedar shakes and shingles?", "Shakes are thicker and split on at least one face for a rustic look, while shingles are sawn on both sides for a thinner, tailored look. Shingles usually cost less."),
  ("Do cedar roofs raise insurance costs?", "They can. California notes wood shake is not Class A fire-rated, which matters for wildfire discounts. Ask your insurer how a cedar roof affects your premium before you choose.")],
 "Cedar costs, upkeep, fire ratings and insurance.",
 ["/synthetic-roofing/", "/roofing-materials/", "/how-long-does-a-roof-last/", "/roof-replacement-cost/"]),

# ---------------------------------------------------------------- 5. SYNTHETIC ROOFING
("/synthetic-roofing/", "Synthetic Slate and Shake Roofing: Cost, Pros, Cons | Bedrock Roof", "Synthetic slate and shake roofing: cost, pros and cons",
 "Synthetic slate costs about $9 to $12 per sq ft installed and synthetic shake averages $18,000. See how composite roofing compares with real slate and cedar.",
 "What fake slate and shake cost per square, what each brand charges, and where composite falls short of the real thing.",
 f"""<div class="callout quick"><b>Quick answer:</b> Synthetic (composite) slate typically costs about <b>$9 to $12 per square foot</b> installed, which is <b>$900 to $1,200 per square</b>, or about <b>$12,500 to $26,000</b> for a typical home, and synthetic cedar shake averages about <b>$18,000</b> (most $13,000 to $24,000). {_src(HG_SYNSLATE, ANGI_SYNSHAKE)} It's much lighter than real slate, most products carry Class 4 impact ratings, and it needs less upkeep than wood. The tradeoffs are a shorter track record, a look that isn't always convincing up close, and lifespans of roughly 30 to 50 years.</div>
<h2>What synthetic roofing is</h2>
<p>Synthetic or composite roofing is a manufactured shingle, usually molded from polymers, rubber or recycled plastics, shaped and colored to look like natural slate or hand-split cedar shakes. It installs much like a premium shingle, with nails over solid decking and underlayment, using the maker's own starter, hip and ridge pieces. Each brand has its own installation instructions, and the warranty usually depends on following them.</p>
<h2>Cost compared with the real thing</h2>
<table><thead><tr><th>Material</th><th>Installed cost</th><th>Typical life</th></tr></thead><tbody>
<tr><td>Synthetic slate</td><td>About $9&ndash;$12 per sq ft</td><td>About 30&ndash;50 years</td></tr>
<tr><td>Natural slate</td><td>About $20&ndash;$30 per sq ft</td><td>50&ndash;200 years</td></tr>
<tr><td>Synthetic cedar shake</td><td>Average about $18,000 per roof</td><td>30&ndash;50+ years</td></tr>
<tr><td>Real cedar shake</td><td>About $6&ndash;$15 per sq ft (average $21,000 per roof)</td><td>Up to about 60 years with care</td></tr></tbody></table>
<p>{_src(HG_SYNSLATE, HA_SLATE, ANGI_SYNSHAKE, ANGI_CEDAR)} Labor is about half of the installed cost of synthetic slate. {_src(HG_SYNSLATE)} Synthetic shake is only slightly cheaper than natural cedar up front; the savings come from lower maintenance. {_src(ANGI_SYNSHAKE)} Both cost more than asphalt shingles. See <a href="/slate-roof-cost/">slate roof cost</a> and <a href="/cedar-shake-roof/">cedar shake roofs</a> for the natural versions.</p>
<h2>Synthetic slate roof cost by size</h2>
<table class="snap"><thead><tr><th>Roof area</th><th>Synthetic slate</th><th>Any composite (slate, shake or tile look)</th></tr></thead><tbody>
<tr><td>1,500 sq ft</td><td>$13,500 to $18,000</td><td>$10,500 to $21,000</td></tr>
<tr><td>2,000 sq ft</td><td>$18,000 to $24,000</td><td>$14,000 to $28,000</td></tr>
<tr><td>2,500 sq ft</td><td>$22,500 to $30,000</td><td>$17,500 to $35,000</td></tr>
<tr><td>3,000 sq ft</td><td>$27,000 to $36,000</td><td>$21,000 to $42,000</td></tr></tbody></table>
<p>{_src(HG_SYNSLATE, HG_COMP)} A second 2026 guide averages a little higher, at $12.60 per square foot for composite slate. {_src(RO_SLATE)} Use the area of the roof, not the floor area.</p>
<h2>Price per square by brand</h2>
<p>These are prices for the <b>material alone</b>, per 100 square feet. Labor is about half of an installed job, so don't compare them with a roofer's total.</p>
<table class="snap"><thead><tr><th>Brand</th><th>Looks like</th><th>Material per square</th></tr></thead><tbody>
<tr><td>EcoStar</td><td>Slate, shake</td><td>$300 to $800</td></tr>
<tr><td>Euroshield (rubber)</td><td>Slate, shake</td><td>$400 to $800</td></tr>
<tr><td>DaVinci</td><td>Slate, shake</td><td>$400 to $1,200</td></tr>
<tr><td>Enviroslate, Enviroshake</td><td>Slate, shake</td><td>$570 to $1,000</td></tr>
<tr><td>Inspire</td><td>Slate</td><td>$600 to $1,050</td></tr>
<tr><td>Brava</td><td>Slate, shake, barrel tile</td><td>$700 to $1,150</td></tr>
<tr><td>CeDUR</td><td>Shake</td><td>$800 to $1,600</td></tr></tbody></table>
<p>{_src(HG_SYNSLATE, HG_COMP)} We don't sell or recommend any brand. Rubber slate is one kind of composite; HomeGuide notes that plastic composites generally outlast rubber. {_src(HG_SYNSLATE)}</p>
<h2>Pros of synthetic slate and shake</h2>
<ul><li><b>Light weight:</b> composite weighs about 3 lb per square foot, much like architectural shingles. Quarter-inch natural slate weighs about 10. {_src(RO_WEIGHT)} It usually needs no structural reinforcement. {_src(HG_SYNSLATE)}</li>
<li><b>Impact resistance:</b> most synthetic slate brands carry a Class 4 impact rating, the highest available, tested against 2-inch hail. {_src(HG_SYNSLATE)} That's a plus in the hail belt; compare <a href="/impact-resistant-shingles/">Class 4 shingles</a>. An insurance research group has run its own hail tests on three composite shingles, but the full results are for members only, so ask your insurer whether it gives a discount for the exact product. {_src(IBHS_SYN)}</li>
<li><b>Wind:</b> synthetic slate products are commonly rated for about 110 to 130 mph winds, depending on brand. {_src(HG_SYNSLATE)}</li>
<li><b>Low maintenance:</b> synthetic shake doesn't warp, swell in rain or attract insects, and resists hail and falling limbs better than wood. {_src(ANGI_SYNSHAKE)}</li>
<li><b>Easy repairs:</b> it doesn't age much visually, so replacement pieces blend in. {_src(ANGI_SYNSHAKE)}</li>
<li><b>Warranties:</b> synthetic slate often comes with a 50-year or limited lifetime manufacturer warranty. {_src(HG_SYNSLATE)}</li></ul>
<h2>Cons and things to watch</h2>
<ul><li><b>Shorter life than the real thing:</b> synthetic slate lasts roughly 30 to 50 years depending on the material, versus 50 to 200 for natural slate. {_src(HG_SYNSLATE, HA_SLATE)}</li>
<li><b>Look:</b> it may not perfectly replicate authentic slate, especially up close or on historic homes. {_src(HG_SYNSLATE)} Ask to see an installed roof, not just a sample.</li>
<li><b>Reported problems:</b> curling or cracking tiles are among the common complaints. {_src(HG_SYNSLATE)}</li>
<li><b>Track record:</b> many products have been on the market for far less time than their warranty terms, so read what the warranty actually covers and whether it's prorated. See <a href="/roof-warranty/">roof warranties</a>.</li>
<li><b>Installer experience:</b> mistakes with fastening, spacing and flashing can void the warranty.</li>
<li><b>Historic homes:</b> the National Park Service says historic slate should be repaired rather than replaced whenever possible, and some districts require natural materials. {_src(NPS_SYN)} Check before you buy.</li></ul>
<h2>Fire ratings</h2>
<p>Fire ratings vary by product. Some synthetic products reach Class A only as a tested assembly with a specific underlayment, and Class A versions can cost more than Class C. {_src(HG_SYNSLATE)} In wildfire areas, confirm the exact product and assembly are Class A and accepted by your local building department. In California, approved materials are listed by the Office of the State Fire Marshal. {_src(CDI)}</p>
<h2>Synthetic vs. other look-alike options</h2>
<p>Synthetic composite isn't the only way to get a slate or shake look without the weight or upkeep of the real thing:</p>
<ul><li><b>Stone-coated steel:</b> metal panels stamped as shake, slate or tile and coated with granules. NerdWallet puts stone-coated metal at about $5 to $12 per square foot. {_src(NW_METAL)} See <a href="/metal-roof-cost/">metal roof cost</a>.</li>
<li><b>Designer asphalt shingles:</b> thick, multi-layer shingles cut to mimic slate or shake. Usually the cheapest look-alike, with a shorter life than composite.</li>
<li><b>Fiber cement:</b> another manufactured slate alternative; This Old House lists fiber cement synthetic slate at about $5 to $12 per square foot. {_src(TOH_SLATE)}</li></ul>
<p>Ask a roofer to price two of these side by side with composite so you can see the tradeoff between cost, weight and lifespan on your roof.</p>
<h2>Is synthetic roofing right for you?</h2>
<ul><li><b>Good fit:</b> you want the slate or cedar look, your framing can't carry real slate, you're in hail country, or you don't want to maintain wood.</li>
<li><b>Maybe not:</b> you own a historic slate roof that can be repaired, you want a 100-year roof, or you're on a tight budget where architectural shingles make more sense.</li></ul>
<h2>Questions to ask before you sign</h2>
<ol><li>Which brand and product line, and what are its impact, wind and fire ratings?</li>
<li>Are you certified or trained by that manufacturer, and will you register the warranty?</li>
<li>Can I see a roof you installed with this product at least a few years ago?</li>
<li>What underlayment and flashing metal are included?</li></ol>
<h2>Get synthetic roofing quotes</h2>
<p>Ask two or three roofers to quote the same product and scope so you can compare fairly. Bedrock Roof can connect you with independent local roofers for a <a href="#quote">free quote</a>.</p>""",
 "Synthetic roofing", "home4",
 [("How much does synthetic slate cost per square?", "About $900 to $1,200 per square (100 square feet) installed, by HomeGuide's estimates. The material alone runs about $300 to $1,200 per square, depending on the brand."),
  ("How much does synthetic slate roofing cost?", "Synthetic slate typically costs about $9 to $12 per square foot installed, or about $12,500 to $26,000 for a typical home, according to HomeGuide."),
  ("How much does a synthetic cedar shake roof cost?", "Angi's 2025 data puts the average at about $18,000, with most roofs between $13,000 and $24,000."),
  ("How long does synthetic slate last?", "Most synthetic slate is expected to last roughly 30 to 50 years depending on the material, and many products carry 50-year or limited lifetime warranties."),
  ("Is synthetic slate better than real slate?", "It's cheaper and much lighter, and most products are Class 4 impact-rated. Real slate lasts far longer, often 50 to 200 years, and looks more authentic."),
  ("What are the disadvantages of synthetic roofing?", "A shorter track record than natural materials, a look that isn't always convincing up close, reported curling or cracking with some products, and higher cost than asphalt shingles.")],
 "Composite slate and shake costs, pros and cons.",
 ["/slate-roof-cost/", "/cedar-shake-roof/", "/impact-resistant-shingles/", "/roofing-materials/"]),

# ---------------------------------------------------------------- 6. STANDING SEAM VS EXPOSED FASTENER
("/standing-seam-metal-roof/", "Standing Seam vs Exposed Fastener Metal Roofs | Bedrock Roof", "Standing seam vs. exposed-fastener metal roofing: which should you choose?",
 "Standing seam hides its fasteners and costs more; exposed-fastener (screw-down) panels cost less but need screw upkeep. Compare cost, leaks, lifespan and fit.",
 "The two main kinds of metal roof look similar from the street but behave very differently over time.",
 f"""<div class="callout quick"><b>Quick answer:</b> Standing seam panels lock together at raised seams and are held down by hidden clips, so there are no screws through the roof surface. Exposed-fastener (screw-down) panels are screwed through the face with rubber-washered screws, which can number about 70 per square and can start leaking in 15 to 20 years as the gaskets age. {_src(JLC_METAL)} Screw-down panels cost less, about $3.50 to $15 per square foot installed versus $7 to $30 for standing seam. {_src(HA_METAL)} For a home you'll keep a long time, standing seam is usually the better roof; exposed fastener suits budgets, barns and outbuildings.</div>
<h2>How each system works</h2>
<p><b>Standing seam</b> uses long, flat panels with vertical legs on each edge. The legs of neighboring panels are snapped or machine-crimped together, forming raised seams. Clips or an integral flange fasten the panel to the deck under the seam, so there are no exposed fasteners. {_src(JLC_METAL)}</p>
<p><b>Exposed-fastener</b> roofing (also called screw-down or through-fastened, including corrugated and "R-panel" or ribbed styles) uses overlapping panels screwed straight through the metal into the deck or purlins. Each screw has a rubber (neoprene) washer that seals the hole. {_src(JLC_METAL)}</p>
<h2>Side-by-side comparison</h2>
<table><thead><tr><th></th><th>Standing seam</th><th>Exposed fastener (screw-down)</th></tr></thead><tbody>
<tr><td>Fasteners</td><td>Hidden under seams</td><td>Through the panel face, about 70 per square</td></tr>
<tr><td>Installed cost per sq ft</td><td>$7&ndash;$30</td><td>$3.50&ndash;$15 (corrugated)</td></tr>
<tr><td>Main leak risk</td><td>Flashing, trim and penetrations</td><td>Aging screw gaskets, plus flashing</td></tr>
<tr><td>Routine maintenance</td><td>Low</td><td>Inspect and replace screws over time</td></tr>
<tr><td>Typical life</td><td>About 50&ndash;80 years</td><td>Panels can last decades; fasteners need attention sooner</td></tr>
<tr><td>Look</td><td>Clean, modern lines</td><td>Visible screw rows; agricultural or rustic</td></tr>
<tr><td>Labor</td><td>Skilled crew, specialty tools</td><td>Simpler; about half the labor of hidden fasteners</td></tr></tbody></table>
<p>{_src(JLC_METAL, HA_METAL, TOH_SS)}</p>
<h2>Cost difference</h2>
<p>Exposed-fastener panels are cheaper to buy and to install. Exposed-fastener installation labor runs about half the cost of hidden-fastener systems. {_src(HA_METAL)} NerdWallet's narrower 2026 ranges are about $4 to $7 per square foot for corrugated and $8 to $14 for standing seam. {_src(NW_METAL)} On a 2,000 sq ft roof, that gap is several thousand dollars or more. Within standing seam, mechanically seamed panels cost more than snap-lock panels because they take extra time and labor; snap-lock installs faster. {_src(TOH_SS)} See the full breakdown in <a href="/metal-roof-cost/">metal roof cost</a>.</p>
<h2>Leaks and maintenance</h2>
<p>The biggest practical difference is what happens in year 15 and beyond.</p>
<ul><li><b>Gaskets age:</b> the neoprene washers are the weak point of a screw-down roof and can start leaking in 15 to 20 years. {_src(JLC_METAL)}</li>
<li><b>Screws back out:</b> panel movement can push screws out of their seats or damage washers, and overdriven or angled screws may never seal properly. {_src(SFS, JLC_METAL)}</li>
<li><b>Plan for re-screwing:</b> one fastener maker advises treating screws over about 20 years old as "on borrowed time," noting most won't safely make it past 30, and recommends inspecting twice a year and after severe weather. Replacement screws are usually one size wider so they bite into fresh metal. {_src(SFS)}</li>
<li><b>Standing seam</b> removes thousands of potential holes, so it has a better shot at a trouble-free life, though flashing at walls, chimneys and vents still needs to be done right. {_src(JLC_METAL)} See <a href="/roof-flashing/">roof flashing</a>.</li></ul>
<h2>Lifespan</h2>
<p>Standing seam roofs typically last about 50 to 80 years, and metal roofs in general 40 to 70. {_src(TOH_SS, HA_METAL)} An exposed-fastener roof's panels can last a long time too, but expect to budget for screw replacement during its life. Finish matters on both: Kynar 500 paint systems commonly carry 30-year finish warranties. {_src(TOH_SS)}</p>
<h2>Solar, snow guards and add-ons</h2>
<p>Standing seam is a favorite for solar because panels can be clamped to the seams without drilling. Experts recommend clamp-on brackets for solar and snow guards rather than exposed screws, even on standing seam. {_src(JLC_METAL)} If solar is in your plans, see <a href="/replace-roof-before-solar/">replace your roof before solar</a>.</p>
<h2>Insurance and hail</h2>
<p>Both systems can dent in hail. Some insurers that discount metal roofs pair the discount with a cosmetic damage exclusion, which means dents that don't affect function may not be paid. {_src(TDI)} Read your policy before and after you switch.</p>
<h2>Which should you choose?</h2>
<ul><li><b>Choose standing seam</b> for your primary home, low-maintenance goals, a clean modern look, solar plans, or snow country.</li>
<li><b>Choose exposed fastener</b> for barns, garages, sheds, porches and cabins, or when budget rules, and plan for periodic screw checks.</li>
<li><b>Either way:</b> hire a crew that installs metal regularly and ask for photos of jobs at least several years old.</li></ul>
<h2>Questions to ask a metal roofer</h2>
<ol><li>Which panel profile, gauge and paint system are you quoting?</li>
<li>For standing seam: snap-lock or mechanical seam, and fixed or floating clips?</li>
<li>For screw-down: what screw type and length, how many per square, and where on the rib or flat?</li>
<li>What underlayment goes under the metal?</li>
<li>What's your workmanship warranty on leaks?</li></ol>
<h2>Get both options priced</h2>
<p>The fairest way to decide is to see both systems quoted on your roof. Bedrock Roof can connect you with independent local metal roofers for a <a href="#quote">free quote</a>.</p>""",
 "Standing seam vs screw-down", "metal",
 [("What is the difference between standing seam and exposed fastener metal roofing?", "Standing seam panels join at raised seams and are held down by hidden clips, so no screws go through the roof surface. Exposed-fastener panels are screwed through the face with rubber-washered screws that need upkeep over time."),
  ("Is standing seam worth the extra cost?", "For a home you'll keep a long time, usually yes. It removes the screw holes that cause most metal roof leaks and typically lasts about 50 to 80 years."),
  ("How often do you replace screws on a metal roof?", "Gaskets can start leaking in 15 to 20 years. One fastener manufacturer advises treating screws over about 20 years old as near the end of their life and inspecting twice a year."),
  ("Do exposed fastener metal roofs leak?", "They can, mostly at screws whose rubber washers have aged, been overdriven, or backed out. Regular inspection and re-screwing keep them tight."),
  ("How much does standing seam cost compared to corrugated metal?", "HomeAdvisor's 2025 data puts standing seam at about $7 to $30 per square foot installed versus about $3.50 to $15 for corrugated panels.")],
 "Hidden vs screw-down metal panels: cost, leaks, life.",
 ["/metal-roof-cost/", "/metal-roof-vs-shingles/", "/roof-flashing/", "/replace-roof-before-solar/"]),

# ---------------------------------------------------------------- 7. FLAT ROOF REPLACEMENT COST
("/flat-roof-replacement-cost/", "Flat Roof Replacement Cost 2026: Per Sq Ft, by Material & State", "How much does a flat roof replacement cost?",
 "Flat roof replacement cost in 2026: about $7,400 on average, most jobs $3,300 to $11,500. Prices per sq ft for TPO, EPDM and mod bit, by roof size and all 50 states.",
 "Costs for replacing a low-slope roof on a house, porch, garage or addition, and what a complete quote should include.",
 f"""<div class="callout quick"><b>Quick answer:</b> Replacing a flat or low-slope roof on a home costs about <b>$7,400</b> on average, with most jobs between <b>$3,300 and $11,500</b>, according to HomeAdvisor's 2025 data. Common materials run about $4 to $8 per square foot for modified bitumen, $4 to $13 for EPDM rubber and $4 to $14 for TPO. Tear-off adds about $1 to $5 per square foot. Larger roofs cost more: a 2026 guide puts a 2,000 sq ft flat roof at about $11,300 to $37,700. {_src(HA_FLAT, TOH_FLAT)}</div>
<h2>Flat roof cost by material</h2>
<table><thead><tr><th>Material</th><th>HomeAdvisor (2025), per sq ft</th><th>This Old House (2026), per sq ft</th><th>Good to know</th></tr></thead><tbody>
<tr><td>Modified bitumen</td><td>$4&ndash;$8 (avg $6)</td><td>$7&ndash;$9</td><td>Asphalt-based rolls, torched or self-adhered; durable surface for foot traffic</td></tr>
<tr><td>Built-up (tar and gravel)</td><td>$4&ndash;$10 (avg $7)</td><td>$7&ndash;$9</td><td>Multiple plies; heavy; less common on new home jobs</td></tr>
<tr><td>EPDM (rubber)</td><td>$4&ndash;$13</td><td>$9&ndash;$13</td><td>Long track record; usually black; seams glued or taped</td></tr>
<tr><td>TPO</td><td>$4&ndash;$14 (avg $8.75)</td><td>$8&ndash;$11</td><td>Usually white and reflective; heat-welded seams</td></tr>
<tr><td>Fiberglass</td><td>$4&ndash;$6 (avg $5)</td><td>Not listed</td><td>Seamless layer; common on small decks and dormers in some regions</td></tr></tbody></table>
<p>{_src(HA_FLAT, TOH_FLAT)} The two sources differ because This Old House's figures are newer and based on a larger example roof. Use them as a range, not a promise; local labor and access matter a lot. For how the membranes differ, see <a href="/tpo-vs-epdm/">TPO vs. EPDM vs. PVC</a> and <a href="/flat-roof-types/">flat roof types</a>.</p>
<h2>Cost by roof size</h2>
<table><thead><tr><th>Roof size</th><th>Estimated range (HomeAdvisor)</th></tr></thead><tbody>
<tr><td>1,000 sq ft</td><td>$4,000&ndash;$14,000</td></tr>
<tr><td>1,500 sq ft</td><td>$6,000&ndash;$21,000</td></tr>
<tr><td>2,000 sq ft</td><td>$8,000&ndash;$28,000</td></tr>
<tr><td>2,500 sq ft</td><td>$10,000&ndash;$35,000</td></tr>
<tr><td>3,000 sq ft</td><td>$12,000&ndash;$42,000</td></tr></tbody></table>
<p>{_src(HA_FLAT)} Many residential flat roofs are much smaller, like a porch, garage or rear addition. Small jobs cost more per square foot because setup, flashing and minimum charges don't shrink with the roof.</p>
<h3 id="small">Garage, porch and addition roofs</h3>
<p>This table multiplies the HomeAdvisor per-square-foot ranges above by a small roof's area. Treat the low end as optimistic, since many roofers have a minimum charge.</p>
<table><thead><tr><th>Roof area</th><th>Modified bitumen</th><th>EPDM rubber</th><th>TPO</th></tr></thead><tbody>
<tr><td>200 sq ft (porch)</td><td>$800&ndash;$1,600</td><td>$800&ndash;$2,600</td><td>$800&ndash;$2,800</td></tr>
<tr><td>400 sq ft (addition)</td><td>$1,600&ndash;$3,200</td><td>$1,600&ndash;$5,200</td><td>$1,600&ndash;$5,600</td></tr>
<tr><td>600 sq ft (larger garage)</td><td>$2,400&ndash;$4,800</td><td>$2,400&ndash;$7,800</td><td>$2,400&ndash;$8,400</td></tr></tbody></table>
<p>HomeGuide prices flat garage roofs by the number of cars: about $850 to $3,100 for one, $1,200 to $4,400 for two and $2,500 to $9,200 for three. <span class="src">Source: <a href="https://homeguide.com/costs/flat-roof-replacement-cost" rel="nofollow noopener">HomeGuide, flat roof replacement cost (2026)</a>.</span></p>
<h3 id="per-square">Cost per square</h3>
<p>Roofers often quote by the &ldquo;square,&rdquo; which is 100 square feet. At $4 to $15 per square foot, a flat roof runs about $400 to $1,500 per square. {_src(HA_FLAT)}</p>
<h2 id="state">Flat roof replacement cost by state</h2>
<p>{_RPP_NOTE}</p>
""" + _state_cost_table("Flat roof replacement cost", 7400, 3300, 11500) + f"""
<p>Replacing a commercial flat roof is priced differently (insulation, drains, rooftop units and much larger areas). See <a href="/commercial-roof-replacement-cost/">commercial roof replacement cost</a>.</p>
<h2>Tear-off, decking and labor</h2>
<ul><li><b>Labor:</b> about $3 to $7 per square foot, or 20% to 30% of the bill. {_src(HA_FLAT)}</li>
<li><b>Tear-off:</b> removing the old roof runs about $1 to $5 per square foot. {_src(HA_FLAT)} Multiple old layers, limited access and hazardous materials raise it. {_src(TOH_FLAT)}</li>
<li><b>Decking:</b> flat roofs often hide rotted plywood under ponding spots. Ask for a per-sheet price in the contract so surprises are priced in advance.</li>
<li><b>Permits:</b> about $250 to $600. {_src(HA_FLAT)}</li>
<li><b>Contingency:</b> it's wise to set aside an extra 10% to 15% for surprises. {_src(TOH_FLAT)}</li></ul>
<p>Most codes limit how many roof layers you can have, and wet insulation should never be covered. See <a href="/roof-overlay-vs-tear-off/">overlay vs. tear-off</a>.</p>
<h2>Insulation and drainage</h2>
<p>Replacement is the cheapest time to fix two common flat roof problems: heat loss and ponding water.</p>
<ul><li><b>Insulation above the deck:</b> a "warm roof" with rigid insulation over the deck costs about $6 to $11 per square foot, versus $4 to $9 for a "cold roof" insulated below. {_src(HA_FLAT)} Your local energy code may require a minimum level of insulation when the roof is replaced.</li>
<li><b>Tapered insulation:</b> sloped boards that move water to drains or scuppers cost about $7 to $10 per square foot as a roof type. {_src(HA_FLAT)} If water sits on your roof for days after rain, ask about it.</li>
<li><b>Drainage work:</b> adding or rerouting drains typically costs $600 to $1,000. {_src(HA_FLAT)}</li></ul>
<h2 id="code">Code points that change the price</h2>
<ul><li><b>Shingles are out below 2:12.</b> The residential code doesn't allow asphalt shingles on a slope under 2 inches per foot, so a low porch or addition needs a membrane even if the main roof is shingled. <span class="src">Source: <a href="https://eastpointga.gov/wp-content/uploads/2024/03/2018-IRC-Building-Guide_Residential-Re-Roof_EPv01.pdf" rel="nofollow noopener">East Point, GA, guide to the 2018 residential code</a>; <a href="https://grandrapidsmi.gov/files/sharedassets/public/gr-digital/digital-services/paper-forms/development-center/roof-assembly-requirements.pdf" rel="nofollow noopener">Grand Rapids, MI, residential roof code sheet (R905, R908)</a>.</span></li>
<li><b>Two layers at most.</b> A roof that already has two coverings, or one that is water-soaked, has to be torn off. <span class="src">Source: <a href="https://eastpointga.gov/wp-content/uploads/2024/03/2018-IRC-Building-Guide_Residential-Re-Roof_EPv01.pdf" rel="nofollow noopener">East Point, GA, guide to the 2018 residential code</a>.</span></li>
<li><b>Slope and drainage.</b> New low-slope roofs are designed to drain at a quarter inch per foot. A replacement can be let off that slope if the roof already drains properly, so ask the roofer to show where the water goes. <span class="src">Source: <a href="https://grandrapidsmi.gov/files/sharedassets/public/gr-digital/digital-services/paper-forms/development-center/roof-assembly-requirements.pdf" rel="nofollow noopener">Grand Rapids, MI, residential roof code sheet (R905, R908)</a>.</span></li>
<li><b>Florida's 25% rule.</b> On a roof built to the 2007 code or later, repairing 25% or more doesn't force you to redo the rest. <span class="src">Source: <a href="https://m.flsenate.gov/statutes/553.844" rel="nofollow noopener">Florida Statutes s. 553.844(5) (2026)</a>.</span></li></ul>
<p>Local codes differ; your building department has the final answer.</p>
<h2 id="pitched">Should you convert a flat roof to a pitched roof?</h2>
<p>Framing a new pitched roof over a flat one costs about $9,000 to $37,500, and it can mean new siding, longer vents and a taller chimney. <span class="src">Source: <a href="https://homeguide.com/costs/flat-roof-replacement-cost" rel="nofollow noopener">HomeGuide, flat roof replacement cost (2026)</a>.</span> That is more than most flat roof replacements, so it rarely pays just to stop leaks. Tapered insulation usually fixes ponding for less.</p>
<h2 id="solar">Putting solar on a flat roof at home</h2>
<p>Flat roofs suit solar because the racks can be angled toward the sun, but most membranes won't outlast 25-year panels. If yours is past about 10 years, have it checked first, and ask whether the racks will be weighted down or bolted through the membrane. See <a href="/replace-roof-before-solar/">roof before solar</a>.</p>
<h2>When a coating is an option instead</h2>
<p>A roof coating (silicone, acrylic or similar) can extend the life of a flat roof that's still dry and structurally sound, at a fraction of replacement cost. It won't fix wet insulation, rotted decking or a roof at the end of its life. Coatings need renewing; one guide recommends recoating a flat roof about every five years. {_src(TOH_FLAT)} Learn more in <a href="/commercial-roof-coatings/">roof coatings</a>; the same basics apply to homes.</p>
<h2>How long a new flat roof lasts</h2>
<p>Flat roofs generally last about 15 to 20 years depending on material, and a well-maintained one up to about 25. {_src(TOH_FLAT, HA_FLAT)} Modified bitumen is often rated around 30 years. {_src(HA_FLAT)} Good drainage, flashing and twice-yearly checks matter more than the brand. If your current roof only has a few problem spots, a repair, which averages about $400, may buy time. {_src(HA_FLAT)} See <a href="/flat-roof-repair/">flat roof repair</a>.</p>
<h2>What a complete flat roof quote includes</h2>
<ol><li>Material, thickness (in mils for TPO and EPDM) and attachment method (adhered, mechanically fastened or torch-applied).</li>
<li>Tear-off of all layers, disposal, and a per-sheet price for decking replacement.</li>
<li>Insulation type and R-value, and any tapered system.</li>
<li>Edge metal, wall flashing, drains, scuppers and pipe flashings.</li>
<li>How the flat section ties into any pitched roof next to it.</li>
<li>Permit, cleanup, manufacturer warranty and workmanship warranty.</li></ol>
<h2>Get flat roof quotes</h2>
<p>Ask each roofer to quote the same material and insulation so you can compare fairly. Bedrock Roof can connect you with independent local roofers for a <a href="#quote">free inspection and quote</a>.</p>""",
 "Flat roof replacement cost", "roofsky",
 [("How much does it cost to replace a flat roof?", "HomeAdvisor's 2025 data puts the average at about $7,400, with most residential jobs between about $3,300 and $11,500, or roughly $4 to $15 per square foot depending on material."),
  ("How much does it cost to replace a flat garage roof?", "About $850 to $3,100 for a one-car garage and $1,200 to $4,400 for a two-car garage, according to HomeGuide. Rotted decking, extra layers and hard access push it higher."),
  ("Can you convert a flat roof to a pitched roof?", "Yes, but framing one costs about $9,000 to $37,500 (HomeGuide), usually more than a new flat roof. Tapered insulation is often a cheaper cure for standing water."),
  ("Can you put shingles on a flat roof?", "Not on a slope below 2:12. The residential code requires a different covering there, such as modified bitumen, EPDM or TPO."),
  ("What is the cheapest flat roof material?", "Modified bitumen and fiberglass are often at the low end, at about $4 to $8 and $4 to $6 per square foot. EPDM rubber can also be economical."),
  ("Is TPO or EPDM better for a house?", "Both work on homes. TPO is white and reflective with heat-welded seams, which suits hot climates; EPDM is a rubber membrane with a long track record that suits colder areas and smaller budgets."),
  ("How long does a flat roof last?", "Typically about 15 to 25 years depending on material, drainage and maintenance. Modified bitumen is often rated around 30 years."),
  ("Can you put a new flat roof over the old one?", "Sometimes, if codes allow another layer and the existing roof and insulation are dry. Wet insulation must be removed, so many roofers recommend a full tear-off.")],
 "Flat roof replacement prices by material and size.",
 ["/flat-roof-repair/", "/tpo-vs-epdm/", "/flat-roof-types/", "/roof-replacement-cost/"]),
]
