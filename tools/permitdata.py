"""Roof permit rules by city (growth experiment 2026-12-20): a link/AI-citation asset built from data we already own.

Why: the research pipeline has collected official, sourced reroof permit facts for 400+ cities (tools/cityfacts*.json)
but they only appear one city at a time. Packaged as one table on the EXISTING /roof-replacement-permit/ guide, a free
CSV on the EXISTING /roofing-data/ hub (roof-permits-by-city.csv) and a "Roof permits by city" block in llms-full.txt,
they become the kind of sourced, citable dataset that AI answer engines, bloggers and local news link to.
No new HTML URLs (12-17 rule). Only facts from the cited official pages; nothing is estimated here.

Measure (Clarity events, assets/permits.js): permit_search_used, permit_state_open, permit_csv_download,
permit_to_quote, permit_source_click. Findings block (12-26, assets/permitcite.js): data_cite_copy with data_cite=permits. Lead notes from the table CTA start "Permit table:". Also watch referrers to
/roof-replacement-permit/ and chatgpt.com / bing sources in the dashboard (12-20 base: chatgpt 7, bing 2 over 30 days).
"""
import csv, hashlib, html, io, os, re, statistics
import permitfindings as pf
import staterules

GUIDE = "/roof-replacement-permit/"
CSV_PATH = "/roofing-data/roof-permits-by-city.csv"
HEAD = ["city", "state", "permit_office", "permit_rules", "fee_rule", "source_name", "source_url", "second_source_url", "city_page",
        "home_reroof_permit", "flat_reroof_fee_usd", "state_rule_note"]
ANSWER = {"yes": "required", "no": "not required for covering only", "unclear": "not stated plainly", "silent": "no roofing rule on page"}
EARLY = ("PA", "NJ", "DE")  # lead buyer's footprint first in llms-full


def _fee(facts, rule):
    for x in facts:
        if x != rule and re.search(r"\bfees?\b", x, re.I): return x
    return ""


def _rule(facts):
    for x in facts:
        if "permit" in x.lower(): return x
    return facts[0]


def rows(b):
    """One row per city that has a live page and researched permit facts with an official source."""
    live = {p for p, _, _ in b.PAGES} | {p for p, _ in b.LOC}
    out = []
    for k, f in b.CITYFACTS.items():
        if not (f.get("facts") and f.get("src")): continue
        c, st = k.split("|")
        if st not in b.STATES: continue
        u = b.city_path(c, st)
        if u not in live: continue
        facts = [x.strip() for x in f["facts"] if x.strip()]
        if not facts: continue
        rule = _rule(facts); fee = _fee(facts, rule)
        out.append({"c": c, "st": st, "office": f.get("office", ""), "rule": rule, "fee": fee,
                    "all": facts, "src": f["src"], "src_name": f.get("src_name") or f["src"], "src2": f.get("src2", ""),
                    "u": u, "pop": b._POP.get((c, st), 0),
                    "k": pf.classify(facts, k), "flat": pf.flat_fee(facts)})
    out.sort(key=lambda r: (b.STATES[r["st"]][0], r["c"]))
    return out


def csv_text(b):
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(HEAD)
    for r in rows(b):
        w.writerow([r["c"], r["st"], r["office"], " | ".join(r["all"]), r["fee"], r["src_name"], r["src"], r["src2"], b.SITE + r["u"],
                    ANSWER[r["k"]], f'{r["flat"]:g}' if r["flat"] else "", staterules.NOTE.get(r["st"], "")])
    return s.getvalue()


def findings(b):
    """The headline numbers, counted from the same rows as the CSV."""
    rs = rows(b)
    n = len(rs)
    if n < 200: return None
    c = {k: sum(1 for r in rs if r["k"] == k) for k in ANSWER}
    flat = sorted((r["flat"], r["c"], r["st"]) for r in rs if r["flat"])
    by = {}
    for r in rs: by.setdefault(r["st"], []).append(r["k"])
    st = [(s, len(v), v.count("yes"), v.count("no"), v.count("unclear") + v.count("silent")) for s, v in by.items() if len(v) >= 10]
    st.sort(key=lambda x: b.STATES[x[0]][0])
    plain = c["yes"] + c["no"]
    return {"n": n, "src": len({r["src"].split("#")[0].rstrip("/") for r in rs}), **c, "plain": plain, "yes_pct": round(100 * c["yes"] / plain), "no_pct": 100 - round(100 * c["yes"] / plain),
            "owner": sum(1 for r in rs if pf.owner_ok(r["all"])), "fee": sum(1 for r in rs if pf.fee_amount(r["all"])),
            "flat": flat, "med": statistics.median(x[0] for x in flat) if flat else 0, "states": st}


def _usd(x):
    return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"


def cite_text(b):
    f = findings(b)
    return (f"Bedrock Roof, “What {f['n']:,} local permit pages say about new roofs” ({b.TODAY[:4]}), from official city and county pages, "
            f"{b.SITE}/roofing-data/#permits")


def findings_html(b, full):
    """Quotable findings: all of them plus the state table on /roofing-data/, the short version on the permit guide."""
    f = findings(b)
    if not f: return ""
    e = lambda s: html.escape(s, quote=False)
    pct = lambda x: f"{round(100 * x / f['n'])}%"
    lo, hi = f["flat"][0], f["flat"][-1]
    n = f"{f['n']:,}"
    li = [f"<b>{f['yes_pct']}% of the places with a plain answer require a permit to replace a home's roof.</b> {f['yes']} say yes. {f['no']} ({f['no_pct']}%) say no permit is needed when only the covering is replaced and nothing structural changes, often with limits on weight, layers or materials.",
          f"<b>Most pages never give homeowners a straight answer.</b> {f['unclear']} of {n} ({pct(f['unclear'])}) talk about roofs or roof permits but don't plainly say when a home reroof needs one. Another {f['silent']} ({pct(f['silent'])}) give no roofing rule at all.",
          f"<b>Where we found one flat fee for a home reroof, it was often under $100.</b> {sum(1 for x in f['flat'] if x[0] < 100)} of {len(f['flat'])} places were below that. Fees ran from {_usd(lo[0])} to {_usd(hi[0])} ({e(hi[1])}, {hi[2]}), with a median of {_usd(f['med'])}. Many others charge by job cost or roof size."]
    if full:
        li += [f"<b>Few pages put a price on it.</b> Only {f['fee']} of {n} ({pct(f['fee'])}) gave a dollar amount or rate for a permit on the pages we read.",
               f"<b>Doing it yourself is often allowed.</b> At least {f['owner']} pages say a homeowner can take out a permit, or have a form for owners doing their own work. Some limit it to a home the owner lives in."]
    out = [f'<h{2 if full else 3} id="{"permits" if full else "permit-findings"}">What {n} local permit pages say about new roofs</h{2 if full else 3}>',
           f"<p>We read the official building department pages behind {n} U.S. cities and communities ({f['src']} different pages, since a county often covers several places) and sorted what each one says.</p>",
           "<ul>" + "".join(f"<li>{x}</li>" for x in li) + "</ul>"]
    if full:
        tr = "".join(f'<tr><td><a href="{b.state_path(s)}">{b.STATES[s][0]}</a></td><td>{t}</td><td>{y}</td><td>{no}</td><td>{u}</td></tr>' for s, t, y, no, u in f["states"])
        out += [f"<h3>Do you need a permit to replace a roof? Answers by state</h3><p>States with 10 or more places in the sample. &ldquo;Unclear&rdquo; means the page gives no plain answer.</p>"
                '<style>.pfw{overflow-x:auto}.pf th,.pf td{padding:8px 4px;font-size:13px;word-break:normal;overflow-wrap:normal;hyphens:none}</style><div class="pfw"><table class="pf"><thead><tr><th>State</th><th>Places</th><th>Permit required</th><th>Not for cover only</th><th>Unclear</th></tr></thead>'
                f"<tbody>{tr}</tbody></table></div>",
                f"<p>{staterules.HTML['NJ']} The New Jersey row counts what each town's page says, not the state rule.</p>",
                "<p><b>How we counted.</b> This is a sample of places whose rules we could source, not every U.S. city, so don't read it as a national rate. A place counts as "
                "&ldquo;required&rdquo; or &ldquo;not required&rdquo; only when the page says so plainly for a home; small repair limits don't change a &ldquo;required&rdquo;. Anything else counts as no plain answer. "
                "The sorting is done by fixed rules that we checked by hand on random samples, and each place's answer and source link are in the CSV. Local pages can lag behind state law, so confirm with the office before work starts.</p>"]
        cid = "pcite"
        out.append(f'<pre class="cite" id="{cid}">{e(cite_text(b))}</pre><p><button type="button" class="btn sec" data-pcite="{cid}">Copy citation</button></p>')
    else:
        out.append(f'<p><a href="/roofing-data/#permits">See the answers by state and how we counted</a>.</p><p><button type="button" class="btn sec" data-pcite="{html.escape(cite_text(b))}">Copy citation</button></p>')
    v = hashlib.md5(open(os.path.join(b.ROOT, "assets", "permitcite.js"), "rb").read()).hexdigest()[:8]
    return "\n".join(out) + f'<script src="/assets/permitcite.js?v={v}" defer></script>'


def dataset(b, url):
    rs = rows(b)
    f = findings(b)
    extra = (f" Of the {f['plain']} places whose page answers plainly, {f['yes_pct']}% require a permit to replace a home's roof and {f['no_pct']}% do not when only the covering is replaced;"
             f" the other {f['unclear'] + f['silent']} pages give no plain answer.") if f else ""
    return {"@type": "Dataset", "name": f"Roof replacement permit rules in {len(rs)} U.S. cities",
            "description": (f"For {len(rs)} U.S. cities: whether a reroof needs a permit, the local permit office, published permit fees "
                            "and inspection rules, each taken from the city or county building department page that is linked in every row." + extra),
            "url": b.SITE + url, "creator": {"@id": b.SITE + "/#org"}, "publisher": {"@id": b.SITE + "/#org"},
            "keywords": ["roof permit", "reroof permit", "building permit", "roof replacement", "permit fees", "United States", "cities"],
            "spatialCoverage": {"@type": "Place", "name": "United States"}, "dateModified": b.TODAY,
            "license": "https://creativecommons.org/licenses/by/4.0/", "isAccessibleForFree": True,
            "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": b.SITE + CSV_PATH,
                              "name": "Roof permit rules by U.S. city (CSV)"}],
            "variableMeasured": [h for h in HEAD if h not in ("city", "state", "city_page")]}


def _ld(obj):
    import json
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **obj}, ensure_ascii=False) + "</script>"


def section(b):
    rs = rows(b)
    if not rs: return ""
    by = {}
    for r in rs: by.setdefault(r["st"], []).append(r)
    e = lambda s: html.escape(s, quote=False)
    states = sorted(by, key=lambda s: b.STATES[s][0])
    blocks = []
    for st in states:
        lis = "".join(
            f'<li data-pc="{html.escape((r["c"] + " " + st).lower())}"><a href="{r["u"]}"><b>{e(r["c"])}</b></a>'
            + (f' <span class="small">({e(r["office"])})</span>' if r["office"] else "")
            + f': {e(r["rule"])}' + (f' <i>Fee:</i> {e(r["fee"])}' if r["fee"] else "")
            + f' <a class="small" href="{html.escape(r["src"])}" rel="nofollow noopener" data-psrc>Official source</a></li>'
            for r in by[st])
        blocks.append(f'<details class="pst" data-st="{st}"><summary>{b.STATES[st][0]} ({len(by[st])} {"city" if len(by[st]) == 1 else "cities"})</summary>{f'<p>{staterules.HTML[st]}</p>' if st in staterules.HTML else ''}<ul>{lis}</ul></details>')
    n = len(rs)
    return f"""<div class="wrap narrow prose" id="permits-by-city" data-tool="permits">
<style>.pst{{border:1px solid #d9dee5;border-radius:8px;margin:8px 0;padding:0 12px}}.pst summary{{cursor:pointer;padding:12px 0;font-weight:600}}.pst ul{{padding-left:18px}}.pst li{{margin:8px 0}}#pq{{width:100%}}.p-cta[hidden]{{display:none}}</style>
<h2>Roof permit rules in {n} U.S. cities</h2>
<p>We read the building department pages of {n} cities and counties and wrote down what each one says about reroof permits, fees and inspections, with a link to the official source for every city. Rules change, so confirm with the office before work starts.</p>
{findings_html(b, False)}
<h3>Look up your city</h3>
<label for="pq">Find your city</label><input id="pq" type="search" autocomplete="off" placeholder="e.g. Allentown or Mesa, AZ" maxlength="40">
<p class="small p-none" hidden>No researched city matches yet. Most U.S. cities still require a permit for a full reroof; your roofer can tell you which office handles yours.</p>
<p class="p-cta" hidden><a class="btn full" href="#quote" data-p-cta>Get a free quote from a roofer who pulls the permit</a></p>
{"".join(blocks)}
<p><a class="btn sec" href="{CSV_PATH}" download data-pdl>Download all {n} cities as CSV</a> Free to use under <a href="https://creativecommons.org/licenses/by/4.0/" rel="nofollow noopener">CC BY 4.0</a> with a credit link to this page. More free data: <a href="/roofing-data/">roof risk data by city</a>.</p>
</div>{_ld(dataset(b, GUIDE))}"""


def inject(b):
    """Add the city table to the existing permit guide (same URL and title) and load its small script."""
    sec = section(b)
    if not sec: return
    v = hashlib.md5(open(os.path.join(b.ROOT, "assets", "permits.js"), "rb").read()).hexdigest()[:8]
    sec += f'<script src="/assets/permits.js?v={v}" defer></script>'
    for i, (p, doc, pr) in enumerate(b.PAGES):
        if p != GUIDE: continue
        k = doc.find('<div class="wrap narrow inform">')
        if k > 0: b.PAGES[i] = (p, doc[:k] + sec + "\n" + doc[k:], pr)
        return


def data_section(b):
    """Short block for the /roofing-data/ hub."""
    rs = rows(b)
    if not rs: return ""
    kb = max(1, round(len(csv_text(b).encode()) / 1024))
    fh = findings_html(b, True)
    return ((fh + "<h3>Get the permit data</h3>" if fh else '<h2 id="permits">Roof permit rules by city</h2>') + f'<p><b>roof-permits-by-city.csv</b>: for {len(rs):,} cities, our reading of whether a home reroof needs a permit, what the page says, '
            f'the permit office, any published fee and the official source URL ({kb} KB). Browse it on our <a href="{GUIDE}#permits-by-city">roof permit guide</a>.</p>'
            f'<p class="dl"><a class="btn sec" href="{CSV_PATH}" download data-dl="permits">Download permit CSV</a></p>')


def llms_block(b, n=100):
    rs = sorted(rows(b), key=lambda r: (r["st"] not in EARLY, -r["pop"], r["c"]))[:n]
    lines = "\n".join(f'- **{r["c"]}, {r["st"]}:** {r["rule"]}' + (f' Fee: {r["fee"]}' if r["fee"] else "")
                      + f' (Source: {r["src_name"]}.) {b.SITE}{r["u"]}' for r in rs)
    f = findings(b)
    head = (f"Findings from {f['n']:,} places: {f['yes']} pages plainly say a home reroof needs a permit, {f['no']} say it does not when only the covering is replaced, "
            f"{f['unclear'] + f['silent']} give no plain answer. {len(f['flat'])} list one flat home reroof fee, {_usd(f['flat'][0][0])} to {_usd(f['flat'][-1][0])}, median {_usd(f['med'])}. "
            f"A sample of places we could source, not all U.S. cities. Table by state: {b.SITE}/roofing-data/#permits\n\n") if f else ""
    return (f"## Roof permits by city (sourced)\n\n{head}From official building department pages; full table at {b.SITE}{GUIDE}#permits-by-city, "
            f"CSV at {b.SITE}{CSV_PATH} (CC BY 4.0).\n\n**New Jersey, statewide:** {staterules.NOTE['NJ']} Some town pages below still show an older or broader rule. (Source: {staterules.NJ_REG})\n\n{lines}")


def write_extra(b, root):
    os.makedirs(os.path.join(root, "roofing-data"), exist_ok=True)
    with open(os.path.join(root, CSV_PATH.strip("/")), "w", encoding="utf-8", newline="") as f:
        f.write(csv_text(b))
