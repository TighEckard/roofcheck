"""Solar + roof sections for schools, churches, public buildings and big roofs (growth experiment 2026-12-22).

One section per existing building-type guide, written for that building; no new URLs. apply() adds it to the guide's
body (so llms-full.txt carries it too) just above the "Get a free ..." block, and adds one FAQ.
tools/solarcheck.py puts the solar-ready widget right below it on the same pages.

Program facts were read on the linked official pages on CHECKED. Recheck them when the dates in the text pass:
the federal placed-in-service cutoff (end of 2027), Massachusetts program year 2027 and Connecticut's next RFP.

Measure (Clarity): comsolar_cta (chip clicks), comsolar_lead_submitted, solarcheck_*. Leads end "|solar=1|comsolar".
"""
import re

CHECKED = "December 22, 2026"


def _a(url, name): return f'<a href="{url}" rel="nofollow noopener">{name}</a>'


USC48E = _a("https://www.law.cornell.edu/uscode/text/26/48E", "26 U.S.C. &sect; 48E")
USC45Y = _a("https://www.law.cornell.edu/uscode/text/26/45Y", "&sect; 45Y(g)(12)")
N2542 = _a("https://www.irs.gov/pub/irs-drop/n-25-42.pdf", "IRS Notice 2025-42")
EPAY = _a("https://www.irs.gov/credits-deductions/elective-pay-and-transferability-frequently-asked-questions-elective-pay", "IRS elective pay FAQ")
FED = (USC48E, USC45Y, N2542, EPAY)
S4S = _a("https://dced.pa.gov/programs/solar-for-schools-grant-program-s4s/", "PA DCED, Solar for Schools")
S4SDEP = _a("https://www.pa.gov/agencies/dep/newsroom/2026-08-25-shapiro-administration-invests-25-million-in-solar-for-schools-program", "PA DEP, August 25, 2026")
S4SMEMO = _a("https://www.pahouse.com/News/?id=144842", "PA House grant memo, August 17, 2026")
NJADI = _a("https://njcleanenergy.com/renewable-energy/programs/susi-program/adi-program", "NJ Clean Energy Program, ADI")
NJBPU = _a("https://www.nj.gov/bpu/pdf/boardorders/2026/20260521/8C%20ORDER%20ADI%203%20Year%20Review%20Cost%20Cap.pdf", "NJ BPU order, May 21, 2026")
MA27 = _a("https://www.mass.gov/doc/smart-30-py27-annual-report/download", "Massachusetts SMART 2027 program year report")
CTES = _a("https://www.eversource.com/business/save-money-energy/clean-energy-options/connecticut-non-residential-renewable-energy-solutions", "Eversource, Connecticut NRES")
CTOLR = _a("https://www.cga.ct.gov/2026/rpt/pdf/2026-R-0087.pdf", "Connecticut OLR report 2026-R-0087")
NYSUN = _a("https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Programs/NY-Sun/Contractor-Resources/program-manual.pdf", "NY-Sun program manual, December 2026")
FLNM = _a("https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-25-6-065", "Fla. Admin. Code 25-6.065")
FLPT = _a("https://florida.public.law/statutes/fla._stat._196.182", "Fla. Stat. 196.182")
FLST = _a("https://floridarevenue.com/taxes/tips/documents/TIP_19A01-09.pdf", "Florida Department of Revenue")


def _src(*links): return f'<p><span class="src">Sources, checked {CHECKED}: ' + "; ".join(links) + ".</span></p>"


def _table(head, rows):
    return ("<table><thead><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>")


def _cta(text, prop="commercial"):
    return f'<p class="chips"><a class="chip" href="#quote" data-pre="comsolar" data-prop="{prop}">{text} &rarr;</a></p>\n'


# path -> (word for the widget headline, property type, section html, (question, answer))
SECTIONS = {
"/church-roofing/": ("church", "commercial", f"""<h2 id="solar">Solar on a church roof: what a congregation can get paid for</h2>
<p>A church pays no income tax, so for years a solar tax credit was worth nothing to it. <b>Elective pay</b> changed that: the IRS pays the credit to a tax-exempt organization in cash after it files. The window is closing, though, so the roof question comes first.</p>
<ul><li><b>Which roof?</b> Panels usually belong on the plain, sunny section: a south-facing shingle slope or the flat roof over the hall or classrooms. Leave slate, copper and anything near a steeple alone.</li>
<li><b>Roof first if it is worn.</b> If that section needs replacing in the next ten years or so, do it before the panels. You can do just that section and leave the rest of the campaign for later.</li>
<li><b>Budget the roof on its own.</b> Don't count on the solar credit covering roofing. Ask a tax adviser before putting any roof cost in the claim.</li></ul>
<h3>The federal credit, in church terms</h3>
<ul><li><b>Size of the credit:</b> 30% of the solar cost for a system under 1 megawatt (AC), which covers nearly any church.</li>
<li><b>Deadline:</b> a project that starts construction now must be up and running by <b>December 31, 2027</b>. Only projects begun by July 4, 2026 escape that date.</li>
<li><b>Paperwork:</b> register with the IRS before filing, then claim it on a timely return, usually Form 990-T, even if your church normally files nothing. The money comes after filing, so you need reserves or a bridge loan until then.</li>
<li><b>Equipment:</b> construction started after 2025 can't use too much material from certain foreign-controlled companies. Ask the installer to certify this in writing.</li></ul>
<h3>State money</h3>
<p>In New Jersey a church counts as a non-residential customer: a rooftop system under 1 MW earns $110 per SREC-II (one per megawatt-hour) in the ADI program. The extra $20 for public entities does not include churches. Massachusetts pays a $0.03 per kWh building-mounted adder in its 2027 SMART program, open January 4, 2027. Pennsylvania's Solar for Schools grant is for public schools and colleges, not churches or parish schools.</p>
{_src(*FED, NJADI, NJBPU, MA27, S4S)}
<h3>If the congregation can't front the cost</h3>
<p>A solar company can own the panels and sell the church the power, or lease the roof. The company then claims the credit, not you. Read who pays to take the panels off for a roof repair, what happens if the building is sold, and how the price rises each year.</p>
{_cta("Get our church roof checked for solar")}""",
 ("Can a church get the solar tax credit?", "Yes, as a cash payment. Tax-exempt organizations, including churches, can use IRS elective pay for the clean electricity investment credit, worth 30% for systems under 1 megawatt. A solar project starting construction now must be in service by December 31, 2027, and the church has to register with the IRS before it files.")),

"/school-roofing/": ("school", "commercial", f"""<h2 id="solar">School solar: line it up with the roof plan</h2>
<p>A big flat school roof is good solar space, but only on sections with decades left. Use the roof asset plan to sort them: put panels on sections replaced recently, bundle panels with sections due soon, and skip the ones in between until their turn comes. Specify the array, walkway pads and roof warranty together so the roof manufacturer signs off on the panels.</p>
<h3>One summer break left for the federal credit</h3>
<p>School districts and nonprofit private schools can be paid the federal clean electricity credit in cash through <b>elective pay</b>. Solar that starts construction now has to be in service by <b>December 31, 2027</b>, so a district that installs over break has the summer of 2027 to work with, and design and bidding need to start this winter.</p>
<ul><li><b>Under 1 MW (AC):</b> 30% of the solar cost, with no U.S.-content test.</li>
<li><b>1 MW or more, starting construction in 2026 or later:</b> nothing unless the steel, iron and manufactured parts meet the U.S.-content rules or an exception applies. The rate is 6%, or 30% if prevailing wage and apprenticeship rules are met.</li></ul>
<p>For construction started after 2025, the array also can't rely too heavily on parts from certain foreign-controlled companies. Put that certification in the bid documents.</p>
<h3>State programs for schools</h3>
<ul><li><b>Pennsylvania:</b> Solar for Schools grants: 50%, 65% or 75% of project cost depending on the district's state aid ratio, up to $600,000, $780,000 or $900,000. For school districts, charter schools, intermediate units, career and technical schools and community colleges. The 2026-27 budget added $25 million. The latest notice we found (August 2026) said applications are taken on a rolling basis until the money runs out. Confirm with DCED.</li>
<li><b>New Jersey:</b> ADI pays public school districts $130 per SREC-II on a rooftop system under 1 MW, or $120 from 1 to 5 MW. Private schools get $110 or $100. Registration portal open. Space in each block is limited.</li>
<li><b>Connecticut:</b> NRES has its own School Solar category for public schools: up to 5 MW, first come, first served, 20-year tariff. The two 2026 bid windows are closed. State law ends the program by December 31, 2028; watch for the next utility RFP.</li>
<li><b>Massachusetts:</b> SMART adds $0.04 per kWh for public entities and $0.03 for building-mounted solar. 2027 program year opens January 4, 2027.</li>
<li><b>Florida:</b> Net metering up to 2 MW with investor-owned utilities. Solar equipment is exempt from sales tax. Ongoing; no state school solar grant that we could confirm.</li></ul>
{_src(*FED, S4S, S4SDEP, S4SMEMO, NJADI, NJBPU, CTES, CTOLR, MA27, FLNM, FLST)}
{_cta("Get a school roof + solar assessment")}""",
 ("Is there funding for solar on school roofs?", "Yes. Public and nonprofit schools can receive the federal 30% credit in cash through elective pay on systems under 1 megawatt if the solar is in service by December 31, 2027. Pennsylvania's Solar for Schools grants cover 50% to 75% of project cost up to $900,000, and New Jersey, Connecticut and Massachusetts pay public schools for solar power.")),

"/government-building-roofing/": ("public building", "commercial", f"""<h2 id="solar">Adding solar to public roofs</h2>
<p>Cities, counties and their agencies can now collect the federal solar credit themselves. That makes a roof replacement the natural moment to ask whether the building should carry panels too, because one bid package can cover the structure check, the roof and the array.</p>
<h3>Pick the buildings</h3>
<ol><li>From the roof inventory, shortlist roofs replaced in the last ten years and roofs already in the capital plan.</li>
<li>Rank them by daytime power use. Water plants, libraries and offices use solar power as it is made; a storage garage may not.</li>
<li>Leave out landmark buildings where panels would be visible, unless preservation review has cleared it.</li>
<li>At fire and police stations, keep roof hatches, antennas and fire access paths clear.</li></ol>
<h3>Keep each project's size in mind</h3>
<p>Under <b>1 megawatt (AC)</b>, a local government can receive 30% of the solar cost as an IRS elective payment. At 1 megawatt or more, a project that starts construction in 2026 or later gets no elective payment unless it meets the U.S.-content rules or qualifies for an exception, and the 30% rate also needs prevailing wage and apprenticeship compliance. Either way, solar begun after July 4, 2026 must be in service by <b>December 31, 2027</b>. That is tight for a public bid, so work back from that date. The finance office must register the project with the IRS before it files the return that claims the payment.</p>
<h3>State incentives for public entities</h3>
<ul><li><b>New Jersey:</b> state, county and municipal bodies get a $20 adder in the ADI program, for $130 per SREC-II on rooftops under 1 MW and $120 from 1 to 5 MW.</li>
<li><b>Massachusetts:</b> the 2027 SMART program (opens January 4, 2027) adds $0.04 per kWh for public entities, plus $0.03 for solar on a building.</li>
<li><b>Connecticut:</b> under NRES, state and municipal customers can share a system's bill credits with their other accounts, such as a school or police department. Both 2026 bid windows have closed, so plan for the next one.</li>
<li><b>Florida:</b> investor-owned utilities must net meter customer systems up to 2 MW. Above 100 kW, the utility can require up to $2 million of liability cover or proof of self-insurance.</li></ul>
{_src(*FED, NJADI, NJBPU, MA27, CTES, FLNM)}
{_cta("Get a public building checked for roof + solar")}""",
 ("Can a city or county get the federal solar credit?", "Yes. Local governments can receive it as a cash elective payment from the IRS: 30% of the solar cost for systems under 1 megawatt. Solar that begins construction after July 4, 2026 must be in service by December 31, 2027. Systems of 1 megawatt or more must also meet U.S.-content rules or an exception.")),

"/apartment-roofing/": ("apartment", "multifamily", f"""<h2 id="solar">Solar on apartment roofs: who gets the savings?</h2>
<p>On a house, the person who buys the panels also pays the power bill. In an apartment building it is often split, so settle this before you price anything:</p>
{_table(("How power is billed", "What rooftop solar can do"), (("Owner pays only for halls, laundry, elevators and pumps", "Size the system for the common-area meter. It is simple, but often smaller than the roof could hold"), ("One master meter for the building", "Solar offsets the whole bill, so a bigger system can make sense"), ("Every resident has a meter", "Savings reach residents only if your state and utility allow shared or community solar credits")))}
<p>Then match it to the roofs. In a garden complex, start with the buildings whose shingles were just replaced or are next in line. On a mid-rise, rooftop HVAC, vents and fire access paths can take up much of the flat roof, so get a layout before a price.</p>
<h3>Extra money for affordable housing</h3>
<ul><li><b>New York:</b> NY-Sun pays a higher rate when at least 25% of the units serve households at or below 80% of area or state median income: $1.60 per watt in Con Edison territory for ordinary systems, and $1.00 per watt in total on the first 200 kW upstate and on Long Island.</li>
<li><b>Massachusetts:</b> the 2027 SMART program (opens January 4, 2027) adds $0.06 per kWh for low income property and $0.03 for building-mounted solar.</li></ul>
<h3>Federal credit</h3>
<p>Owners that pay tax claim the clean electricity credit on their return. Nonprofit housing groups and public housing agencies can ask the IRS for the same amount in cash. It is 30% for systems under 1 megawatt (AC). Solar that starts now must be running by <b>December 31, 2027</b>.</p>
{_src(NYSUN, MA27, USC48E, N2542, EPAY)}
{_cta("Check our apartment roofs for solar", "multifamily")}""",
 ("Can you put solar panels on an apartment building?", "Yes, if the roof has enough life left and there is room around HVAC units and fire access paths. How power is metered decides the payoff: a master-metered building can offset its whole bill, while one with a meter per unit usually offsets common areas only, unless shared solar credits are allowed.")),

"/warehouse-roofing/": ("warehouse", "commercial", f"""<h2 id="solar">Warehouse roof + solar: use the power or rent out the roof</h2>
<p>A warehouse has more open roof than almost any building, and often a small power bill. That leads to two very different deals:</p>
<ul><li><b>You own the array.</b> This fits cold storage, conveyors, EV or forklift charging, or any site with a large daytime load. Your usage usually limits the size, not the roof.</li>
<li><b>You lease the roof.</b> A solar company owns the array, sells the power elsewhere where state rules allow it, and pays you rent. You give up control of the roof for 20 years or more, so the lease must say who moves panels for repairs and who pays for leaks. Tenants and your lender may have to agree too.</li></ul>
<h3>What stops a warehouse project</h3>
<ul><li><b>Weight.</b> Pre-engineered metal buildings and long bar-joist spans often have little spare load capacity. Pay for the structural review before the solar design.</li>
<li><b>Roof age.</b> Put a new or recovered membrane under the array first. On standing seam metal, clamps can hold racking with no holes. Exposed-fastener panels need more care.</li>
<li><b>Skylights and smoke vents.</b> They need clear space around them, which cuts the usable area.</li></ul>
<h3>Dates and dollars</h3>
<p>For a business, the federal clean electricity credit is 30% on systems under 1 megawatt (AC). At 1 megawatt and up it is 6%, or 30% when prevailing wage and apprenticeship rules are met. Solar that starts construction now must be in service by <b>December 31, 2027</b>, and its parts have to pass a foreign-sourcing test.</p>
<p>New Jersey pays $110 per SREC-II for rooftop systems under 1 MW and $100 from 1 to 5 MW. In Florida, net metering with investor-owned utilities stops at 2 MW, solar equipment is free of sales tax, and 80% of the equipment's assessed value is exempt from tangible personal property tax through 2037. See net metering limits for <a href="/commercial-roof-replacement-cost/#solar">Pennsylvania, New Jersey and Delaware</a>.</p>
{_src(USC48E, N2542, NJADI, NJBPU, FLNM, FLST, FLPT)}
{_cta("Get a warehouse roof + solar review")}""",
 ("Can I lease my warehouse roof for solar?", "Often, yes. A solar company installs and owns the panels and pays you rent. It works best on a large, open roof with 20 years or more of life left and spare structural capacity, in a state that lets the company sell the power. Settle roof repairs, panel removal and leak liability in the lease.")),

"/industrial-roofing/": ("plant", "commercial", f"""<h2 id="solar">Solar over a working plant</h2>
<p>Factories are one of the better matches for rooftop solar, because machines run while the sun is up and use the power on site. The roof is the harder part. Check these before you ask for a solar price:</p>
<ul><li><b>What comes out of the stacks.</b> Oil mist, dust and corrosive fumes coat panels and attack racking and wiring. Keep arrays upwind of exhaust points.</li>
<li><b>Your property insurer.</b> Panels change the roof's tested wind and fire rating. Get the carrier's written approval of the roof and array together.</li>
<li><b>Hanging loads.</b> Cranes, ducts and pipe racks may already use up the steel's capacity.</li>
<li><b>Future equipment.</b> Leave room for the next rooftop unit and a route to crane it in.</li>
<li><b>The tie-in.</b> Connecting solar can mean a short power shutdown. Schedule it with a planned outage.</li></ul>
<h3>Which comes first?</h3>
<p>If the moisture survey finds wet insulation, fix or replace the roof before anything is mounted on it. If the roof is dry but aging, compare a recover now with the cost of lifting the whole array off in ten years.</p>
<h3>The tax credit in 2026 and 2027</h3>
<p>Plants that pay tax can claim the federal clean electricity credit for solar in service by <b>December 31, 2027</b>, if construction starts now. A big plant roof can hold 1 megawatt or more. At that size the credit is 6%, or 30% if the contractors meet prevailing wage and apprenticeship rules, so write those rules into the contract. A system under 1 megawatt (AC) gets 30% without them. Any project begun after 2025 also needs supplier paperwork showing it stays within the limits on parts from certain foreign-controlled companies.</p>
{_src(USC48E, N2542)}
{_cta("Get a plant roof + solar review")}""",
 ("Is solar worth it on a factory roof?", "It can be, because a plant uses most of its power during the day. The roof has to be dry, have decades left and carry the added weight, and your property insurer should approve the design. Solar that starts construction now must be in service by December 31, 2027 to earn the federal credit.")),

"/self-storage-roofing/": ("storage facility", "commercial", f"""<h2 id="solar">Solar on storage buildings</h2>
<p>Long rows of low metal roofs with nothing on them look made for solar. Two things decide whether it works.</p>
<p><b>1. Do you use much power?</b> Drive-up units need little more than lights and gates, so a small array may cover them. The climate-controlled building is where the bill is. Start there, or ask whether your utility lets one system credit several meters on the property.</p>
<p><b>2. Can the metal roof take it?</b></p>
{_table(("Roof on the building", "Solar approach"), (("Standing seam in good shape", "Racking clamps to the seams, with no holes in the roof"), ("Exposed-fastener panels, sound", "Possible with brackets fixed into the purlins, but each one is a new hole to seal. Replace worn fasteners first"), ("Coated within the last few years", "Ask the coating maker whether mounts or foot traffic void the warranty"), ("Rusted through, or leaking at the laps", "Replace or retrofit first, and choose standing seam if solar is likely")))}
<p>Light-gauge storage buildings are often designed close to their load limits, so have an engineer check the frames before you sign. Leave a walking path to every lap and gutter, too, or the next leak over a unit will be hard to reach.</p>
<h3>What it can earn</h3>
<p>The federal clean electricity credit is 30% for systems under 1 megawatt (AC) if construction starts now and the system is running by <b>December 31, 2027</b>. In New Jersey, a rooftop system under 1 MW also earns $110 per SREC-II. In Florida, solar equipment is exempt from sales tax, and 80% of its assessed value is exempt from tangible personal property tax through 2037. A facility with more roof than load can also ask about renting roof space to a solar company.</p>
{_src(USC48E, N2542, NJADI, NJBPU, FLST, FLPT)}
{_cta("Check my storage roofs for solar")}""",
 ("Can solar panels go on metal self-storage roofs?", "Yes, if the panels and frame are sound. Standing seam roofs take clamp-on racking with no holes. Exposed-fastener roofs need brackets sealed into the purlins, so worn fasteners should be replaced first. Have an engineer check the frame, because light-gauge storage buildings often have little spare capacity.")),
}

SLOT = re.compile(r"<h2>Get a free ")


def apply(guides):
    """Return the guide list with the solar section and one FAQ added to each building-type guide."""
    out, done = [], set()
    for g in guides:
        if g[0] in SECTIONS:
            _, _, sec, faq = SECTIONS[g[0]]
            g = list(g)
            hits = list(SLOT.finditer(g[5]))
            assert len(hits) == 1, f"solarbig: no single slot on {g[0]}"
            i = hits[0].start()
            g[5] = g[5][:i] + sec + g[5][i:]
            g[8] = list(g[8]) + [faq]
            g = tuple(g)
            done.add(g[0])
        out.append(g)
    assert done == set(SECTIONS), f"solarbig: missing {set(SECTIONS) - done}"
    return out
