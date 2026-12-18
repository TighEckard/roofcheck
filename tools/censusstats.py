"""Housing age and home values for every city page, from the U.S. Census Bureau's American Community
Survey (ACS) 5-year estimates. Uses the keyless table-based Summary File downloads (the Census data API
now needs a key), plus the Census Gazetteer place list to match each city to its Census place.
Runs in GitHub Actions (.github/workflows/census.yml); the build reads tools/census.json.

Run:  python3 tools/censusstats.py            (downloads the newest ACS 5-year release)
      python3 tools/censusstats.py DIR        (offline: DIR holds acsdt5yYYYY-b25001.dat ... and the Gazetteer .txt)

Per city: housing units (B25001), owner-occupied share (B25003), median year built (B25035),
median home value of owner-occupied homes (B25077) and homes by year built (B25034).
"""
import io, json, math, os, re, sys, zipfile, datetime, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from places import slug

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "census.json")
SF = "https://www2.census.gov/programs-surveys/acs/summary_file/{y}/table-based-SF/data/5YRData/acsdt5y{y}-{t}.dat"
GAZ = "https://www2.census.gov/geo/docs/maps-data/data/gazetteer/{y}_Gazetteer/{y}_Gaz_place_national.zip"
GAZ_COUSUB = "https://www2.census.gov/geo/docs/maps-data/data/gazetteer/{y}_Gazetteer/{y}_Gaz_cousubs_national.zip"
# Cities whose Census "place" is missing or only a partial balance: use the whole county instead
# (each NYC borough is a county, San Francisco is a consolidated city-county, Louisville Metro = Jefferson County).
# States where county subdivisions (towns, townships) are real local governments, so their data describes the community.
MCD_STATES = {"CT", "MA", "ME", "NH", "NJ", "NY", "PA", "RI", "VT", "MI", "WI", "MN", "OH"}
COUNTY_CITIES = {("Brooklyn", "NY"), ("Queens", "NY"), ("Manhattan", "NY"), ("The Bronx", "NY"), ("Staten Island", "NY"),
                 ("San Francisco", "CA"), ("Louisville", "KY")}
TABLES = ["b25001", "b25003", "b25034", "b25035", "b25077"]
UA = {"User-Agent": "bedrockroof-census-stats (static site build)"}
SUFFIX = re.compile(r"\s+(city and borough|consolidated government|metropolitan government|metro government|unified government|urban county|"
                    r"charter township|city|town|village|borough|municipality|CDP|township|plantation|comunidad|zona urbana)(\s*\(.*\))?$", re.I)
# A loose name match must not land on a different, smaller place: "Branford Center CDP", "Cherry Hill Mall CDP",
# "Windsor Locks", "East Orange" and "Melbourne Village" are not Branford, Cherry Hill, Windsor, Orange or Melbourne.
NOT_SAME = {"center", "village", "downtown", "mall", "hill", "locks", "port", "heights", "east", "west", "north", "south"}

def get(url, timeout=600):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def load_table(text, want):
    """Rows for the wanted geographies, keyed by full GEO_ID (1600000US... place, 0500000US... county,
    0600000US... county subdivision): {geo_id: {col: value}}."""
    lines = text.splitlines()
    head = lines[0].split("|")
    out = {}
    for ln in lines[1:]:
        g = ln[:ln.find("|")]
        if g not in want: continue
        out[g] = {h: p for h, p in zip(head, ln.split("|"))}
    return out

def num(v):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return None if x < 0 else x

def norm(s):
    s = s.lower().replace("saint ", "st. ").replace("st ", "st. ").replace("ft. ", "fort ").replace("mt. ", "mount ")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def gaz_places(raw):
    """[(state, geoid, name, base_name, lat, lon)] from the Gazetteer file."""
    rows = []
    lines = raw.lstrip("\ufeff").splitlines()
    delim = "\t" if "\t" in lines[0] else "|" if "|" in lines[0] else ","
    head = [h.strip().strip('"').upper() for h in lines[0].split(delim)]
    print(f"  Gazetteer columns: {head}")
    ix = {h: i for i, h in enumerate(head)}
    nk = "NAME" if "NAME" in ix else next(h for h in head if h.startswith("NAME"))
    sk = "USPS" if "USPS" in ix else next(h for h in head if h in ("STUSPS", "STATE", "ST"))
    gk = "GEOID" if "GEOID" in ix else next(h for h in head if h.startswith("GEOID"))
    lak = next(h for h in head if h.startswith("INTPTLAT")); lok = next(h for h in head if h.startswith("INTPTLON"))
    for ln in lines[1:]:
        p = [x.strip().strip('"') for x in ln.split(delim)]
        if len(p) < len(head): continue
        name = p[ix[nk]]
        base = SUFFIX.sub("", name.replace(" (balance)", "")).split("/")[0]
        if "government" in name.lower(): base = base.split("-")[0]
        g = p[ix[gk]]; g = g.split("US")[-1]  # GEOIDFQ style "1600000US3755000" -> "3755000"
        rows.append((p[ix[sk]], g, name, base, float(p[ix[lak]]), float(p[ix[lok]])))
    return rows

def km(a, b, c, d):
    p = math.pi / 180
    x = (math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2)
    return 12742 * math.asin(math.sqrt(x))

def match(cities, places, prefix="1600000US"):
    """{key: (st, geo_id, name, ...)} for each city found in the Gazetteer rows."""
    by_st = {}
    for pl in places: by_st.setdefault(pl[0], []).append(pl)
    res = {}
    for c in cities:
        n, st = c["n"], c["st"]
        if n == "New York City": n = "New York"
        if st == "DC": n = "Washington"
        if prefix != "1600000US" and st not in MCD_STATES: continue
        cands = by_st.get(st, [])
        nn = norm(n)
        if prefix != "1600000US": nn = re.sub(r" (charter )?township$", "", nn)
        def dist(pl): return km(c["lat"], c["lon"], pl[4], pl[5]) if c.get("lat") else 0
        exact = [pl for pl in cands if norm(pl[3]) == nn]
        def loose(pl):  # words of the place name around the city name must not make it a different place
            extra = f" {norm(pl[2])} ".replace(f" {nn} ", " ", 1).split()
            return not NOT_SAME & set(extra)
        if not exact: exact = [pl for pl in cands if (norm(pl[3]).startswith(nn + " ") or norm(pl[2]).startswith(nn + " ")) and loose(pl)]
        if not exact and prefix == "1600000US": exact = [pl for pl in cands if f" {nn} " in f" {norm(pl[2])} " and loose(pl)]
        exact = [pl for pl in exact if dist(pl) <= 40]
        if not exact: continue
        pl = min(exact, key=dist)
        res[f"{slug(c['n'])}|{c['st']}"] = (pl[0], prefix + pl[1], pl[2]) + pl[3:]
    return res

def county_matches(cities):
    res = {}
    for c in cities:
        if (c["n"], c["st"]) in COUNTY_CITIES and c.get("fips"):
            res[f"{slug(c['n'])}|{c['st']}"] = (c["st"], "0500000US" + c["fips"], f"{c['county']} County, {c['st']}")
    return res

def find_year():
    this = datetime.date.today().year
    for y in range(this, this - 6, -1):
        try:
            req = urllib.request.Request(SF.format(y=y, t="b25035"), headers=dict(UA, Range="bytes=0-100"))
            with urllib.request.urlopen(req, timeout=60) as r:
                if r.read(10): return y
        except Exception as e:
            print(f"  ACS {y}: {e}")
    raise SystemExit("No ACS 5-year table-based summary file found")

def gazetteer(y, url=GAZ):
    for gy in [y, y + 1, y - 1, y - 2]:
        try:
            z = zipfile.ZipFile(io.BytesIO(get(url.format(y=gy))))
            inner = next(n for n in z.namelist() if n.endswith(".txt"))
            txt = z.read(inner).decode("latin-1")
            if len(gaz_places(txt)) < 1000: raise ValueError("too few places parsed")
            print(f"  Gazetteer {gy}")
            return txt
        except Exception as e:
            print(f"  Gazetteer {gy}: {e}")
    raise SystemExit("No Gazetteer place file found")

def main():
    cities = json.load(open(os.path.join(HERE, "cities.json")))
    offline = sys.argv[1] if len(sys.argv) > 1 else None
    if offline:
        y = int(re.search(r"acsdt5y(\d{4})", " ".join(os.listdir(offline))).group(1))
        gz = open(os.path.join(offline, next(f for f in os.listdir(offline) if "Gaz_place" in f)), encoding="latin-1").read()
        cf = [f for f in os.listdir(offline) if "Gaz_cousubs" in f]
        gzc = open(os.path.join(offline, cf[0]), encoding="latin-1").read() if cf else None
    else:
        y = find_year(); print(f"ACS 5-year {y - 4}-{y}")
        gz = gazetteer(y)
        try:
            gzc = gazetteer(y, GAZ_COUSUB)
        except SystemExit as e:
            print(f"  no county subdivision Gazetteer: {e}"); gzc = None
    m = match(cities, gaz_places(gz))
    print(f"matched {len(m)} of {len(cities)} cities to Census places")
    # Fallbacks, used only when the place has no ACS data (or no place exists): whole county for
    # consolidated city-counties, then county subdivisions (townships in NJ, MI, PA, NY, New England).
    alt = [county_matches(cities)]
    if gzc: alt.append(match(cities, gaz_places(gzc), "0600000US"))
    print(f"  fallbacks: {len(alt[0])} counties" + (f", {len(alt[1])} county subdivisions" if gzc else ""))
    want = {pl[1] for pl in m.values()} | {pl[1] for a in alt for pl in a.values()}
    def load_tabs(y):
        tabs, nat = {}, {}
        for t in TABLES:
            txt = open(os.path.join(offline, f"acsdt5y{y}-{t}.dat")).read() if offline else get(SF.format(y=y, t=t)).decode("latin-1")
            tabs[t] = load_table(txt, want)
            if t in ("b25035", "b25077"):  # national medians for comparison
                nat_line = next((ln for ln in txt.splitlines() if ln.startswith("0100000US|")), "")
                nat[t] = num(nat_line.split("|")[1]) if nat_line else None
            print(f"  {t}: {len(tabs[t])} places")
            # A new release can be listed before its files are complete (or still restricted): treat
            # a table with almost no places like a missing one so we fall back to the previous year.
            if not offline and len(tabs[t]) < 500: raise ValueError(f"{t} has only {len(tabs[t])} places")
        return tabs, nat
    for attempt in range(3):
        try:
            tabs, nat = load_tabs(y); break
        except Exception as e:
            if offline or attempt == 2: raise
            print(f"  ACS {y - 4}-{y} not usable ({e}); trying {y - 1}"); y -= 1
    nat_yb, nat_val = nat.get("b25035"), nat.get("b25077")
    out = {}
    def has(pl): return pl[1] in tabs["b25035"] and num(tabs["b25035"][pl[1]].get("B25035_E001"))
    keys = set(m) | {k for a in alt for k in a}
    for k in sorted(keys):
        pl = m.get(k)
        if k in alt[0] or not (pl and has(pl)):
            pl = next((a[k] for a in alt if k in a and has(a[k])), pl)
        if not pl: continue
        g = pl[1]
        hu = num(tabs["b25001"].get(g, {}).get("B25001_E001"))
        occ = num(tabs["b25003"].get(g, {}).get("B25003_E001")); own = num(tabs["b25003"].get(g, {}).get("B25003_E002"))
        yb = num(tabs["b25035"].get(g, {}).get("B25035_E001"))
        val = num(tabs["b25077"].get(g, {}).get("B25077_E001"))
        b = tabs["b25034"].get(g, {})
        tot = num(b.get("B25034_E001"))
        if not hu or not yb or not tot: continue
        cnt = [num(b.get(f"B25034_E{i:03d}")) or 0 for i in range(2, 12)]  # 2020+, 2010s, 2000s, 1990s, 1980s, 1970s, 1960s, 1950s, 1940s, <1940
        rec = {"geo": g[9:], "place": pl[2], "hu": int(hu), "yb": int(yb),
               "own": round(100 * own / occ) if occ and own is not None else None,
               "val": int(val) if val else None,
               "pre2000": round(100 * sum(cnt[3:]) / tot),   # built 1999 or earlier
               "pre1980": round(100 * sum(cnt[5:]) / tot),   # built 1979 or earlier
               "pre1940": round(100 * cnt[9] / tot),
               "since2010": round(100 * (cnt[0] + cnt[1]) / tot)}
        if not g.startswith("1600000US"): rec["kind"] = "county" if g.startswith("0500000US") else "county subdivision"
        out[k] = rec
    data = {"acs": f"{y - 4}-{y}", "year": y, "nat_yb": int(nat_yb) if nat_yb else 1980, "nat_val": int(nat_val) if nat_val else None,
            "source": f"https://www2.census.gov/programs-surveys/acs/summary_file/{y}/table-based-SF/", "cities": out}
    print("  not matched: " + ", ".join(sorted(f"{c['n']} {c['st']}" for c in cities if f"{slug(c['n'])}|{c['st']}" not in out))[:3000])
    json.dump(data, open(OUT, "w"), indent=0, sort_keys=True)
    print(f"wrote {OUT}: {len(out)} cities")

if __name__ == "__main__":
    main()
