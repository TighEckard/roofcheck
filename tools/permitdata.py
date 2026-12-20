"""Roof permit rules by city (growth experiment 2026-12-20): a link/AI-citation asset built from data we already own.

Why: the research pipeline has collected official, sourced reroof permit facts for 400+ cities (tools/cityfacts*.json)
but they only appear one city at a time. Packaged as one table on the EXISTING /roof-replacement-permit/ guide, a free
CSV on the EXISTING /roofing-data/ hub (roof-permits-by-city.csv) and a "Roof permits by city" block in llms-full.txt,
they become the kind of sourced, citable dataset that AI answer engines, bloggers and local news link to.
No new HTML URLs (12-17 rule). Only facts from the cited official pages; nothing is estimated here.

Measure (Clarity events, assets/permits.js): permit_search_used, permit_state_open, permit_csv_download,
permit_to_quote, permit_source_click. Lead notes from the table CTA start "Permit table:". Also watch referrers to
/roof-replacement-permit/ and chatgpt.com / bing sources in the dashboard (12-20 base: chatgpt 7, bing 2 over 30 days).
"""
import csv, hashlib, html, io, os, re

GUIDE = "/roof-replacement-permit/"
CSV_PATH = "/roofing-data/roof-permits-by-city.csv"
HEAD = ["city", "state", "permit_office", "permit_rules", "fee_rule", "source_name", "source_url", "second_source_url", "city_page"]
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
                    "u": u, "pop": b._POP.get((c, st), 0)})
    out.sort(key=lambda r: (b.STATES[r["st"]][0], r["c"]))
    return out


def csv_text(b):
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(HEAD)
    for r in rows(b):
        w.writerow([r["c"], r["st"], r["office"], " | ".join(r["all"]), r["fee"], r["src_name"], r["src"], r["src2"], b.SITE + r["u"]])
    return s.getvalue()


def dataset(b, url):
    rs = rows(b)
    return {"@type": "Dataset", "name": f"Roof replacement permit rules in {len(rs)} U.S. cities",
            "description": (f"For {len(rs)} U.S. cities: whether a reroof needs a permit, the local permit office, published permit fees "
                            "and inspection rules, each taken from the city or county building department page that is linked in every row."),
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
        blocks.append(f'<details class="pst" data-st="{st}"><summary>{b.STATES[st][0]} ({len(by[st])} {"city" if len(by[st]) == 1 else "cities"})</summary><ul>{lis}</ul></details>')
    n = len(rs); nfee = sum(1 for r in rs if r["fee"])
    return f"""<div class="wrap narrow prose" id="permits-by-city" data-tool="permits">
<style>.pst{{border:1px solid #d9dee5;border-radius:8px;margin:8px 0;padding:0 12px}}.pst summary{{cursor:pointer;padding:12px 0;font-weight:600}}.pst ul{{padding-left:18px}}.pst li{{margin:8px 0}}#pq{{width:100%}}.p-cta[hidden]{{display:none}}</style>
<h2>Roof permit rules in {n} U.S. cities</h2>
<p>We read the building department pages of {n} cities and counties and wrote down what each one says about reroof permits, fees and inspections, with a link to the official source for every city. {nfee} of them publish a fee or fee rule. Rules change, so confirm with the office before work starts.</p>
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
    return (f'<h2 id="permits">Roof permit rules by city</h2><p><b>roof-permits-by-city.csv</b>: for {len(rs)} cities, whether a reroof needs a permit, '
            f'the permit office, any published fee and the official source URL ({kb} KB). Browse it on our <a href="{GUIDE}#permits-by-city">roof permit guide</a>.</p>'
            f'<p class="dl"><a class="btn sec" href="{CSV_PATH}" download data-dl="permits">Download permit CSV</a></p>')


def llms_block(b, n=100):
    rs = sorted(rows(b), key=lambda r: (r["st"] not in EARLY, -r["pop"], r["c"]))[:n]
    lines = "\n".join(f'- **{r["c"]}, {r["st"]}:** {r["rule"]}' + (f' Fee: {r["fee"]}' if r["fee"] else "")
                      + f' (Source: {r["src_name"]}.) {b.SITE}{r["u"]}' for r in rs)
    return (f"## Roof permits by city (sourced)\n\nFrom official building department pages; full table at {b.SITE}{GUIDE}#permits-by-city, "
            f"CSV at {b.SITE}{CSV_PATH} (CC BY 4.0).\n\n{lines}")


def write_extra(b, root):
    os.makedirs(os.path.join(root, "roofing-data"), exist_ok=True)
    with open(os.path.join(root, CSV_PATH.strip("/")), "w", encoding="utf-8", newline="") as f:
        f.write(csv_text(b))
