"""Thin-page audit (report only). Writes tools/reports/thin-audit-YYYY-MM-DD.csv.

For every URL in sitemap.xml: word count of the <main> text, 8-gram shared-text share,
days since first published (tools/pagedates.json), and how many other pages link to it.

Shared-text share: the fraction of a page's word 8-grams that also appear on at least
30% of the pages in its group (city pages, state pages, Spanish pages, guides/other).
City and state names are replaced with a placeholder first, so "swapped-name" text counts
as shared. Nothing here changes the site; the macro manager decides on noindex/merge.

Optional: tools/reports/gsc-pages.csv with columns url,impressions,clicks adds GSC columns.

Run after a build: python3 tools/thin_audit.py
"""
import csv, datetime, json, os, re, sys, zlib
from collections import Counter, defaultdict
from html import unescape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from places import STATES  # noqa: E402

TODAY = datetime.date.today()
DOMAIN = "https://bedrockroof.com"
SHARED_MIN = 0.30

def urls():
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    return [u.replace(DOMAIN, "") or "/" for u in re.findall(r"<loc>([^<]+)</loc>", sm)]

def read(url):
    p = os.path.join(ROOT, url.strip("/"), "index.html") if url != "/" else os.path.join(ROOT, "index.html")
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None

def main_text(doc):
    m = re.search(r"<main\b.*?</main>", doc, re.S)
    t = m.group(0) if m else doc
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return unescape(t)

def group(url):
    if url.startswith("/es/"): return "es"
    if url.startswith("/roofers/") and url.count("/") == 3:
        return "city" if re.search(r"-[a-z]{2}/$", url) and url.split("/")[2].rsplit("-", 1)[1].upper() in STATES else "state"
    if url.startswith("/roofers/"): return "state"
    return "guide"

def names_for(url, doc):
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", doc, re.S)
    out = []
    if url.startswith("/roofers/"):
        slug = url.strip("/").split("/")[-1]
        st = slug.rsplit("-", 1)[-1].upper()
        if st in STATES: out.append(STATES[st][0])
        if h1:
            first = re.sub(r"<[^>]+>", "", h1.group(1)).split(" roofers")[0].split(":")[0].strip()
            if first: out.append(unescape(first))
    return sorted(set(out), key=len, reverse=True)

def grams(text, names):
    for n in names:
        text = re.sub(re.escape(n), " NAME ", text, flags=re.I)
    w = re.findall(r"[a-z0-9$%']+", text.lower())
    return w, {zlib.crc32(" ".join(w[i:i + 8]).encode()) for i in range(len(w) - 7)}

def main():
    dates = json.load(open(os.path.join(ROOT, "tools", "pagedates.json")))
    gsc = {}
    gp = os.path.join(ROOT, "tools", "reports", "gsc-pages.csv")
    if os.path.exists(gp):
        for r in csv.DictReader(open(gp)): gsc[r["url"].replace(DOMAIN, "")] = r
    rows, inbound = {}, defaultdict(set)
    us = urls(); known = set(us)
    for u in us:
        doc = read(u)
        if doc is None: continue
        w, g = grams(main_text(doc), names_for(u, doc))
        rows[u] = dict(url=u, group=group(u), words=len(w), g=g)
        for h in set(re.findall(r'href="(/[^"#?]*)', doc)):
            if h in known and h != u: inbound[h].add(u)
    df = defaultdict(Counter); size = Counter()
    for r in rows.values():
        size[r["group"]] += 1; df[r["group"]].update(r["g"])
    out = []
    for u, r in rows.items():
        cut = max(2, SHARED_MIN * size[r["group"]])
        sh = sum(1 for x in r["g"] if df[r["group"]][x] >= cut) / len(r["g"]) if r["g"] else 0
        pub = dates.get(u, {}).get("pub")
        days = (TODAY - datetime.date.fromisoformat(pub)).days if pub else ""
        gs = gsc.get(u, {})
        out.append(dict(url=u, group=r["group"], words=r["words"], shared_pct=round(100 * sh), days_live=days,
                        published=pub or "", inbound_links=len(inbound[u]),
                        gsc_impressions=gs.get("impressions", ""), gsc_clicks=gs.get("clicks", "")))
    out.sort(key=lambda x: (x["group"], -x["shared_pct"], x["words"]))
    path = os.path.join(ROOT, "tools", "reports", f"thin-audit-{TODAY.isoformat()}.csv")
    with open(path, "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0])); wr.writeheader(); wr.writerows(out)
    print("wrote", os.path.relpath(path, ROOT), len(out), "pages")
    for gname in sorted(size):
        xs = sorted(x["shared_pct"] for x in out if x["group"] == gname)
        ws = sorted(x["words"] for x in out if x["group"] == gname)
        il = sorted(x["inbound_links"] for x in out if x["group"] == gname)
        print(f"{gname:6} n={len(xs):5} shared median {xs[len(xs)//2]}% (p90 {xs[int(len(xs)*.9)]}%), words median {ws[len(ws)//2]}, "
              f"inbound median {il[len(il)//2]}, <=2 inbound: {sum(1 for x in il if x <= 2)}, >=70% shared: {sum(1 for x in xs if x >= 70)}")

if __name__ == "__main__":
    main()
