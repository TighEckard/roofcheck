"""Names of every U.S. city, town, village and Census place, for /ask/ town links (growth experiment 2026-12-28).

/ask/?src=fb-dm&c=harkers-island-nc should say "Roof help in Harkers Island, NC" even though we have no page for that town.
tools/ask.py turns this list into /ask/places/<state>.json (only the towns without a page); names only, no local facts.

Source: Census Gazetteer, places plus (where they are real local governments) county subdivisions such as PA and NJ townships.
Output tools/placenames.json: {state: {"n": [names], "dup": [names used by two or more places over 10 miles apart]}}.
For a "dup" name the form still asks for the ZIP, because the name alone doesn't say where the roof is.

Run by hand, about once a year:  python3 tools/placenames.py 2026
"""
import io, json, math, os, re, sys, urllib.request, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from censusstats import GAZ, GAZ_COUSUB, MCD_STATES, UA

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "placenames.json")
SUFFIX = re.compile(r" (charter township|city and borough|city|town|village|borough|municipality|CDP|township|plantation|corporation)$")
SUBDIV = re.compile(r" (charter township|township|town|village|borough|city|plantation)$")
DUP_MILES = 10


def rows(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
        z = zipfile.ZipFile(io.BytesIO(r.read()))
    lines = z.read(z.namelist()[0]).decode("utf-8").splitlines()
    sep = "|" if "|" in lines[0] else "\t"
    head = [h.strip() for h in lines[0].split(sep)]
    for ln in lines[1:]:
        yield dict(zip(head, (v.strip() for v in ln.split(sep))))


def names(full):
    """'Hughesville borough' -> ['Hughesville']; 'San Buenaventura (Ventura) city' -> both names; merged city-county governments -> []."""
    if "(balance)" in full or "government" in full or "/" in full or re.search(r"\d", full): return []
    base = SUFFIX.sub("", full).split(",")[0]  # "Islamorada, Village of Islands village"
    m = re.match(r"(.+?) \((.+)\)$", base)
    return [m[1], m[2]] if m else [base]


def miles(a, b):
    la, lo, lb, lp = map(math.radians, (*a, *b))
    h = math.sin((lb - la) / 2) ** 2 + math.cos(la) * math.cos(lb) * math.sin((lp - lo) / 2) ** 2
    return 7918 * math.asin(math.sqrt(h))


def main(year):
    at = {}
    for url, sub in ((GAZ, False), (GAZ_COUSUB, True)):
        for r in rows(url.format(y=year)):
            st, full = r["USPS"], r["NAME"]
            if st == "PR" or sub and (st not in MCD_STATES or not SUBDIV.search(full)): continue
            for n in names(full):
                at.setdefault(st, {}).setdefault(n, []).append((float(r["INTPTLAT"]), float(r["INTPTLONG"])))
    out = {st: {"n": sorted(d), "dup": sorted(n for n, p in d.items() if any(miles(p[0], x) > DUP_MILES for x in p[1:]))} for st, d in sorted(at.items())}
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("{" + ",\n".join(f'"{st}":' + json.dumps(v, ensure_ascii=False, separators=(",", ":")) for st, v in out.items()) + "}\n")
    print(sum(len(v["n"]) for v in out.values()), "names,", sum(len(v["dup"]) for v in out.values()), "shared")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2026")
