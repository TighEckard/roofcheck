"""Ten-year hail and wind history for every city page, from the NOAA Storm Prediction Center's
official severe weather database (the "WCM" files: https://www.spc.noaa.gov/wcm/#data).
Runs in GitHub Actions (.github/workflows/hailstats.yml); the build reads tools/hailstats.json.

Run:  python3 tools/hailstats.py                      (downloads the newest SPC files)
      python3 tools/hailstats.py hail.csv wind.csv    (offline, from already-unzipped CSVs)

Per city: severe hail reports (1 in. or larger) and large hail reports (2 in. or larger) within
RADIUS_MI miles, largest hail, and severe wind reports (50 kt / 58 mph or more), over the last 10
years in the file. Reports are what spotters and the public sent to the National Weather Service,
so busier, more populated areas report more; pages say so.
"""
import csv, io, json, math, os, sys, zipfile, datetime, urllib.request
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import citygen
from places import slug

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "hailstats.json")
BASE = "https://www.spc.noaa.gov/wcm/data/"
RADIUS_MI = 10
RADIUS_KM = RADIUS_MI * 1.609
YEARS = 10
UA = {"User-Agent": "bedrockroof-hail-stats (static site build)"}

def fetch_zip(kind):
    """Newest '1955-YYYY_kind.csv.zip' that exists. Returns (csv text, file name)."""
    this = datetime.date.today().year
    for y in range(this, this - 5, -1):
        name = f"1955-{y}_{kind}.csv.zip"
        try:
            req = urllib.request.Request(BASE + name, headers=UA)
            with urllib.request.urlopen(req, timeout=180) as r:
                data = r.read()
        except Exception as e:
            print(f"  {name}: {e}")
            continue
        z = zipfile.ZipFile(io.BytesIO(data))
        inner = next(n for n in z.namelist() if n.lower().endswith(".csv"))
        return z.read(inner).decode("utf-8", "replace"), name
    raise SystemExit(f"No SPC {kind} file found")

def parse(text):
    out = []
    for row in csv.DictReader(io.StringIO(text)):
        try:
            yr = int(row["yr"]); lat = float(row["slat"]); lon = float(row["slon"]); mag = float(row["mag"])
        except (KeyError, TypeError, ValueError):
            continue
        if not lat or not lon: continue
        out.append((yr, lat, lon, mag, (row.get("st") or "").strip().upper()))
    return out

def cell(lat, lon):
    return (int(math.floor(lat * 4)), int(math.floor(lon * 4)))  # 0.25 degree cells

def main(argv):
    if len(argv) >= 2:
        hail_txt, wind_txt = open(argv[0]).read(), open(argv[1]).read()
        hail_src, wind_src = os.path.basename(argv[0]), os.path.basename(argv[1])
    else:
        hail_txt, hail_src = fetch_zip("hail")
        wind_txt, wind_src = fetch_zip("wind")
    hail, wind = parse(hail_txt), parse(wind_txt)
    last = max(r[0] for r in hail)
    first = last - YEARS + 1
    hail = [r for r in hail if first <= r[0] <= last and r[3] >= 1.0]
    wind = [r for r in wind if first <= r[0] <= last and r[3] >= 50]
    print(f"{hail_src}: {len(hail)} severe hail reports {first}-{last}; {wind_src}: {len(wind)} severe wind reports")

    grids = {}
    for name, reps in (("hail", hail), ("wind", wind)):
        g = defaultdict(list)
        for r in reps: g[cell(r[1], r[2])].append(r)
        grids[name] = g

    def near(c, kind):
        ci, cj = cell(c["lat"], c["lon"])
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                for r in grids[kind].get((ci + di, cj + dj), ()):
                    if citygen.dist_km(c, {"lat": r[1], "lon": r[2]}) <= RADIUS_KM:
                        yield r

    cities = {}
    for c in citygen.load():
        if not c.get("lat"): continue
        h = list(near(c, "hail")); w = list(near(c, "wind"))
        by_year = defaultdict(int)
        for r in h: by_year[r[0]] += 1
        cities[f'{slug(c["n"])}|{c["st"]}'] = {
            "h1": len(h), "h2": sum(1 for r in h if r[3] >= 2.0), "hmax": max((r[3] for r in h), default=0),
            "w": len(w), "wmax": int(max((r[3] for r in w), default=0)),
            "yrs": sum(1 for v in by_year.values() if v)}
    states = defaultdict(lambda: {"h1": 0, "h2": 0, "w": 0})
    for r in hail:
        states[r[4]]["h1"] += 1
        if r[3] >= 2.0: states[r[4]]["h2"] += 1
    for r in wind: states[r[4]]["w"] += 1
    json.dump({"first": first, "last": last, "radius_mi": RADIUS_MI, "hail_file": hail_src, "wind_file": wind_src,
               "made": datetime.date.today().isoformat(), "cities": cities, "states": dict(states)},
              open(OUT, "w"), separators=(",", ":"), sort_keys=True)
    print(f"wrote {OUT}: {len(cities)} cities")

if __name__ == "__main__":
    main(sys.argv[1:])
