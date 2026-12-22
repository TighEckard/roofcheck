"""Google recovery plan: which city pages Google should index right now.

Background (2026-12-17): Google impressions fell ~99% on Dec 9, 2026 (December spam update), right
after ~1,400 small-town city pages went live in two weeks. Google's guidance for scaled-content
problems is to remove or noindex the low-value pages, so the site's best pages can be trusted again.

Rule: a /roofers/<city>/ page stays indexable for Google if the city has 50,000+ people, or the page
earned 10+ Google impressions in the 90 days to Dec 14 (tools/reports/gsc-pages.csv), or it has
researched local facts in tools/cityfacts.json. Every other city page gets <meta name="googlebot"
content="noindex,follow"> and leaves sitemap.xml. The pages stay live for visitors, keep their quote
form, and stay open to Bing, ChatGPT search and other engines (only Googlebot is told noindex).

To release a page back to Google: give it real local research in cityfacts.json (it is then kept
automatically) and rerun this script, or lower KEEP_POP. Output: tools/noindex.json (read by build.py).
Run: python3 tools/indexing_plan.py
"""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from places import slug  # noqa: E402

KEEP_POP = 50000
KEEP_IMPRESSIONS = 10
# Research order only (never affects which pages are indexed): where quote requests are worth the most.
# South Florida (Palm Beach, Broward, Miami-Dade, Monroe) and Philadelphia through New England, then the
# rest of Florida, then everywhere else.
NORTHEAST = {"PA", "NJ", "DE", "MD", "NY", "CT", "MA", "RI", "NH", "VT", "ME"}
SOUTH_FL_COUNTIES = {"Palm Beach", "Broward", "Miami-Dade", "Monroe"}


def area(c):
    if c["st"] in NORTHEAST or (c["st"] == "FL" and c.get("county") in SOUTH_FL_COUNTIES): return 0
    return 1 if c["st"] == "FL" else 2


def main():
    cities = json.load(open(os.path.join(HERE, "cities.json")))
    pop = {f"/roofers/{slug(c['n'])}-{c['st'].lower()}/": c["pop"] for c in cities}
    areas = {f"/roofers/{slug(c['n'])}-{c['st'].lower()}/": area(c) for c in cities}
    gsc = {}
    with open(os.path.join(HERE, "reports", "gsc-pages.csv")) as f:
        for r in csv.DictReader(f):
            gsc[r["url"]] = int(r["impressions_90d"])
    facts = json.load(open(os.path.join(HERE, "cityfacts.json")))
    import glob
    # A per-city file counts as researched only with 2+ sourced notes; thinner files stay in the queue for another pass.
    keys = [k for k in facts if "|" in k] + [d["key"] for d in (json.load(open(f)) for f in glob.glob(os.path.join(HERE, "cityfacts", "*.json"))) if len(d.get("notes", [])) >= 2]
    researched = {f"/roofers/{slug(k.split('|')[0])}-{k.split('|')[1].lower()}/" for k in keys}
    audit = os.path.join(HERE, "reports", "thin-audit-2026-12-16.csv")
    with open(audit) as f:
        urls = [r["url"] for r in csv.DictReader(f)]
    out = []
    for u in urls:
        if not (u.startswith("/roofers/") and u.count("/") == 3) or u not in pop:
            continue  # state hubs and non-city pages are always kept
        if pop[u] >= KEEP_POP or gsc.get(u, 0) >= KEEP_IMPRESSIONS or u in researched:
            continue
        out.append(u)
    # Research queue: priority areas first (see area()). Within an area, pages Google still indexes come
    # first (most impressions first), then hidden pages (biggest towns first). Research runs take the next unresearched rows from the top.
    rows = []
    for u in urls:
        if not (u.startswith("/roofers/") and u.count("/") == 3) or u not in pop or u in researched: continue
        rows.append((areas[u], 0 if u not in out else 1, -gsc.get(u, 0), -pop[u], u))
    rows.sort()
    with open(os.path.join(HERE, "reports", "research-queue.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["url", "google", "impressions_90d", "population"])
        for _, hidden, imp, p, u in rows: w.writerow([u, "hidden" if hidden else "indexed", -imp, -p])
    out.sort()
    with open(os.path.join(HERE, "noindex.json"), "w") as f:
        json.dump({"_about": "City pages hidden from Google only (googlebot noindex,follow) during the Dec 2026 recovery. Made by tools/indexing_plan.py.",
                   "paths": out}, f, indent=0)
    print(f"{len(out)} city pages set to googlebot noindex; {sum(1 for u in urls if u.startswith('/roofers/') and u.count('/') == 3) - len(out)} kept")


if __name__ == "__main__":
    main()
