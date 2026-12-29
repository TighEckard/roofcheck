"""Winter weather warnings: National Weather Service active alerts (api.weather.gov) for
Winter Storm, Ice Storm, Blizzard and High Wind warnings -> warning regions that cover
3 or more of our city pages -> tools/winter.json.

Run:  python3 tools/winter.py                 (fetches active alerts)
      python3 tools/winter.py --file alerts.json   (offline test with a saved API response)

One region = one NWS office + one warning type + the day it starts. Pages repeat only what the
NWS alert says (event, office, counties, start/end times, its one-line headline) and link the
alert. Regions stay in winter.json after they expire so their pages keep working; the build
shows the "Active winter weather" box on city pages only while a warning is still in effect.

After the storm (2026-12-29): once a warning has started, each run also collects what the NWS office
reported for the counties in it (wind gusts, snow totals, wind damage) from its storm reports (LSR)
and gust tables (PNS) into r["reports"], and writes tools/reports/fb-targets.json: towns whose warning
ended in the last 7 days, Sunwise states first, each with its /ask/ link. Reports are matched by county
or to the listed town only as written; a county report never means a town was damaged.
tools/cityfips.json: county FIPS for the cities that cities.json has none for (point in us-atlas county shape).
Those cities get listed on a warning page but don't count toward MIN_CITIES, so they add no new pages.
"""
import json, os, re, sys, datetime, urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import citygen
from places import slug

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "winter.json")
EVENTS = ["Winter Storm Warning", "Ice Storm Warning", "Blizzard Warning", "High Wind Warning"]
API = "https://api.weather.gov/alerts/active?status=actual&event=" + ",".join(e.replace(" ", "%20") for e in EVENTS)
# api.weather.gov asks for a User-Agent that identifies the app; generic name, no personal contact
UA = "bedrockroof-weather-check (static site build; https://bedrockroof.com)"
MIN_CITIES = 3
MAX_CITIES = 60   # list cap per page; the count still says how many matched
TARGETS = os.path.join(HERE, "reports", "fb-targets.json")
DAYS_BACK = 7     # the NWS API keeps alerts and reports for about a week
SUNWISE = ["PA", "NJ", "DE", "NY", "CT", "RI", "MA", "NH", "VT", "ME"]   # plus South Florida, see is_sunwise()
NOW = datetime.datetime.now(datetime.timezone.utc)

def fetch():
    req = urllib.request.Request(API, headers={"User-Agent": UA, "Accept": "application/geo+json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8", "replace"))

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/ld+json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8", "replace"))

def ts(s): return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))

def load_cities():
    """Every city page's city with a county FIPS; 'extra' marks the ones that must not create a page."""
    extra = json.load(open(os.path.join(HERE, "cityfips.json"), encoding="utf-8"))
    out = []
    for c in citygen.load():
        if c.get("fips"): out.append(c)
        elif f'{c["n"]}|{c["st"]}' in extra: out.append(dict(c, fips=extra[f'{c["n"]}|{c["st"]}'], extra=True))
    return out

def same_fips(p):
    return {s[-5:] for s in (p.get("geocode") or {}).get("SAME", []) if len(s) >= 5}

def wfo(p):
    """'NPWPHI' -> 'PHI', the office code its reports are filed under."""
    a = ((p.get("parameters") or {}).get("AWIPSidentifier") or [""])[0]
    return a[3:6] if len(a) == 6 else ""

def office(sender):
    """'NWS Denver CO' -> 'Denver, CO'."""
    s = re.sub(r"^NWS\s+", "", (sender or "").strip())
    m = re.match(r"(.*?)\s+([A-Z]{2})$", s)
    return f"{m.group(1)}, {m.group(2)}" if m else s

def _day(ts):
    return (ts or "")[:10]

def regions(data, cities, known=()):
    by_fips = {}
    for c in cities:
        if c.get("fips"): by_fips.setdefault(c["fips"], []).append(c)
    reg = {}
    for f in data.get("features", []):
        p = f.get("properties") or {}
        if p.get("event") not in EVENTS or p.get("status") != "Actual" or p.get("messageType") == "Cancel": continue
        start = p.get("onset") or p.get("effective") or p.get("sent")
        end = p.get("ends") or p.get("expires")
        if not start or not end: continue
        fips = same_fips(p)
        hit = [c for fp in fips for c in by_fips.get(fp, [])]
        if not hit: continue
        off = office(p.get("senderName"))
        key = f'{_day(start)}-{slug(p["event"])}-{slug(off)}'
        r = reg.setdefault(key, {"slug": key, "event": p["event"], "office": off, "start": start, "end": end,
                                 "headline": "", "counties": [], "cities": [], "ids": [], "fips": [], "wfo": wfo(p)})
        r["fips"] = sorted(set(r["fips"]) | fips)
        r["start"] = min(r["start"], start); r["end"] = max(r["end"], end)
        hl = ((p.get("parameters") or {}).get("NWSheadline") or [""])[0] or p.get("headline") or ""
        if hl and not r["headline"]: r["headline"] = re.sub(r"\s+", " ", hl).strip()
        for a in (p.get("areaDesc") or "").split(";"):
            a = a.strip()
            if a and a not in r["counties"]: r["counties"].append(a)
        if p.get("@id") or f.get("id"):
            i = p.get("@id") or f.get("id")
            if i not in r["ids"]: r["ids"].append(i)
        for c in hit:
            k = [c["n"], c["st"]]
            if k not in r["cities"]:
                r["cities"].append(k); r["_n"] = r.get("_n", 0) + (not c.get("extra"))
    return [r for r in reg.values() if r.pop("_n", 0) >= MIN_CITIES or r["slug"] in known]

def load():
    return json.load(open(OUT)) if os.path.exists(OUT) else []

def merge(old, new):
    """Add new regions; for ones we already have, extend the end time and add new cities/counties."""
    have = {r["slug"]: r for r in old}
    added = []
    for r in new:
        o = have.get(r["slug"])
        if not o:
            have[r["slug"]] = r; added.append(r["slug"]); continue
        o["end"] = max(o["end"], r["end"]); o["start"] = min(o["start"], r["start"])
        o["headline"] = r["headline"] or o["headline"]
        o["wfo"] = r["wfo"] or o.get("wfo", "")
        for k in ("counties", "cities", "ids", "fips"):
            for x in r[k]:
                if x not in o.setdefault(k, []): o[k].append(x)
        o["fips"].sort()
    out = sorted(have.values(), key=lambda r: (r["start"], r["slug"]), reverse=True)
    for r in out:
        r["cities"].sort(key=lambda k: (k[1], k[0]))
    return out, added

# ---------------------------------------------------------------- after the storm: what the NWS office reported
GUST, SNOW, DMG = "gust", "snow", "damage"
LSR_KIND = {"Non-Tstm Wnd Gst": GUST, "Tstm Wnd Gst": GUST, "Snow": SNOW, "Heavy Snow": SNOW, "Blizzard": SNOW,
            "Non-Tstm Wnd Dmg": DMG, "Tstm Wnd Dmg": DMG}
LSR_1 = re.compile(r"^(\d{4} [AP]M)\s+(.{17})(\S.*?)\s+\d[\d.]*N\s+\d[\d.]*W")
LSR_2 = re.compile(r"^(\d\d/\d\d/\d{4})\s\s(.{17})(.{18})\s([A-Z]{2})")
PER_COUNTY = {GUST: 3, SNOW: 3, DMG: 40}   # rows kept per county, highest first

def _local(day, clock): return datetime.datetime.strptime(f"{day} {clock}", "%m/%d/%Y %I%M %p").isoformat()

def parse_lsr(text):
    """Rows of a Local Storm Report: kind, local time, place, county, state, value, remark."""
    out = []; lines = text.replace("\r", "").split("\n"); i = 0
    while i < len(lines) - 1:
        a, b = LSR_1.match(lines[i]), LSR_2.match(lines[i + 1])
        if not (a and b): i += 1; continue
        i += 2; rem = []
        while i < len(lines) and not LSR_1.match(lines[i]) and not lines[i].startswith(("&&", "$$")):
            if lines[i].strip(): rem.append(lines[i].strip())
            i += 1
        kind = LSR_KIND.get(a.group(2).strip())
        if not kind: continue
        m = re.search(r"[MEU]?([\d.]+)", b.group(2)); v = float(m.group(1)) if m else None
        if kind != DMG and not v: continue
        out.append({"k": kind, "t": _local(b.group(1), a.group(1)), "p": a.group(3).strip(), "c": b.group(3).strip(), "s": b.group(4),
                    "v": v, "est": b.group(2).strip().startswith("E"), "x": " ".join(rem) if kind == DMG else ""})
    return out

def parse_pns(text):
    """Peak gusts from the METADATA lines of a Public Information Statement."""
    out = []
    for ln in text.replace("\r", "").split("\n"):
        f = [x.strip() for x in ln.lstrip(":").split(",")]
        if "PKGUST" not in f or len(f) < 8: continue
        i = f.index("PKGUST")
        try:
            v = float(f[i + 1])
            if f[i + 2].lower() != "mph" or v <= 0: continue
            out.append({"k": GUST, "t": _local(f[0], f[1]), "p": f[4], "c": f[3], "s": f[2], "v": v, "est": False, "x": ""})
        except (ValueError, IndexError): continue
    return out

_CO = {}
def county_names(fips, cities):
    """{('Ocean', 'NJ'), ...} for the FIPS codes of a warning (NWS county list)."""
    if not _CO:
        st = {c["st"]: c["fips"][:2] for c in cities}
        for f in get("https://api.weather.gov/zones?type=county")["@graph"]:
            if f.get("state") in st: _CO[st[f["state"]] + f["id"][-3:]] = (f["name"], f["state"])
    return {_CO[x] for x in fips if x in _CO}

def permalink(p):
    """Readable, permanent copy of the NWS text at the Iowa Environmental Mesonet archive."""
    m = re.search(r"^([A-Z]{4}\d\d) (K[A-Z]{3}|P[A-Z]{3}) \d{6}.*?\n([A-Z0-9]{4,6})\s*$", p["productText"].replace("\r", ""), re.M)
    if not m: return ""
    t = ts(p["issuanceTime"]).strftime("%Y%m%d%H%M")
    return f"https://mesonet.agron.iastate.edu/p.php?pid={t}-{m.group(2)}-{m.group(1)}-{m.group(3)}"

def backfill(r, cities):
    """Regions saved before 12-29 have no FIPS or office code: read them from the alert while the API still has it."""
    fips = set(r.get("fips") or [])
    for i in r["ids"]:
        try: p = json_props(get(i))
        except Exception: continue
        fips |= same_fips(p); r["wfo"] = wfo(p) or r.get("wfo", "")
    r["fips"] = sorted(fips)
    for c in cities:
        if c["fips"] in fips and [c["n"], c["st"]] not in r["cities"]: r["cities"].append([c["n"], c["st"]])
    r["cities"].sort(key=lambda k: (k[1], k[0]))

def json_props(a): return a.get("properties") or a

def add_reports(regs, cities):
    """Read each office's new LSR/PNS products once and file the rows under the warnings they fall in."""
    by = {}
    for r in regs:
        if r.get("wfo") and r.get("fips"): by.setdefault(r["wfo"], []).append(r)
    for w, rs in by.items():
        since = min(r.get("read_to") or r["start"] for r in rs)
        todo = []
        for t in ("LSR", "PNS"):
            todo += [(t, g["@id"], g["issuanceTime"]) for g in get(f"https://api.weather.gov/products/types/{t}/locations/{w}").get("@graph", [])
                     if ts(g["issuanceTime"]) > ts(since)]
        with ThreadPoolExecutor(6) as ex: prods = list(ex.map(lambda x: (x[0], x[2], get(x[1])), todo))
        prods.sort(key=lambda x: x[1])
        for r in rs:
            names = county_names(r["fips"], cities); rows = {(x["k"], x["p"], x["s"]) + ((x["t"],) if x["k"] == DMG else ()): x for x in r.get("reports", [])}
            a = ts(r["start"]).replace(tzinfo=None); b = ts(r["end"]).replace(tzinfo=None)
            for t, iss, p in prods:
                src = permalink(p)
                for x in (parse_lsr if t == "LSR" else parse_pns)(p["productText"]):
                    at = datetime.datetime.fromisoformat(x["t"])
                    late = datetime.timedelta(hours=24 if x["k"] == SNOW else 0)   # snow totals are measured after it stops
                    if (x["c"], x["s"]) not in names or not a <= at <= b + late: continue
                    key = (x["k"], x["p"], x["s"]) + ((x["t"],) if x["k"] == DMG else ())
                    if x["k"] == DMG or key not in rows or x["v"] >= rows[key]["v"]: rows[key] = dict(x, src=src)  # later corrections win for damage
            keep = []; per = {}
            for x in sorted(rows.values(), key=lambda x: ((GUST, SNOW, DMG).index(x["k"]), -(x["v"] or 0), x["t"], x["p"])):
                k = (x["k"], x["c"], x["s"]); per[k] = per.get(k, 0) + 1
                if per[k] <= PER_COUNTY[x["k"]]: keep.append(x)
            r["reports"] = keep
            if prods: r["read_to"] = max(ts(prods[-1][1]), ts(r.get("read_to") or r["start"])).isoformat()

ROOF = re.compile(r"\b(roof\w*|shingles?|siding|home|homes|house|houses|building|buildings)\b", re.I)

def is_sunwise(c): return c["st"] in SUNWISE or (c["st"] == "FL" and c["lat"] < 27.5)

def targets(allr, cities):
    """Towns whose warning ended in the last DAYS_BACK days, for the Facebook comment task. Newest warning per town."""
    pos = {(c["n"], c["st"]): c for c in cities}; out = {}; dmg = []
    for r in sorted(allr, key=lambda r: ts(r["end"])):
        if not NOW - datetime.timedelta(days=DAYS_BACK) <= ts(r["end"]) <= NOW: continue
        rep = r.get("reports", [])
        for x in rep:
            if x["k"] == DMG and ROOF.search(x["x"]):
                d = {"place": x["p"], "county": x["c"], "state": x["s"], "local_time": x["t"], "report": x["x"], "source": x["src"]}
                if d not in dmg: dmg.append(d)
        for n, st in r["cities"]:
            c = pos.get((n, st))
            if not c: continue
            co = next(iter(county_names([c["fips"]], cities)), None) if r.get("fips") else None
            g = max((x["v"] for x in rep if x["k"] == GUST and (x["c"], x["s"]) == co), default=None)
            out[(n, st)] = {"town": n, "state": st, "sunwise": is_sunwise(c), "event": r["event"], "ended": r["end"], "county": co[0] if co else None,
                            "county_top_gust_mph": g and round(g), "pop": c.get("pop") or 0, "ask": f"https://bedrockroof.com/ask/?src=fb-dm&c={slug(n)}-{st.lower()}&k=storm",
                            "page": f"https://bedrockroof.com/storms/{r['slug']}/"}
    rows = sorted(out.values(), key=lambda t: (not t["sunwise"], -(t["county_top_gust_mph"] or 0), -t["pop"], t["town"]))
    return {"about": "Towns whose NWS warning ended in the last 7 days; Sunwise states first, then strongest gust measured in the county. A county gust or "
                     "report does not mean the town was damaged: never say it was. DM the ask link only to people who wrote first.",
            "towns": rows, "roof_or_building_reports": sorted(dmg, key=lambda d: (d["state"] not in SUNWISE, d["state"], d["place"], d["local_time"]))}

def after_storm(allr, cities):
    recent = [r for r in allr if ts(r["start"]) <= NOW and ts(r["end"]) >= NOW - datetime.timedelta(days=DAYS_BACK)]
    try:
        for r in recent:
            if not r.get("wfo") or not r.get("fips"): backfill(r, cities)
        add_reports([r for r in recent if ts(r["end"]) >= NOW - datetime.timedelta(days=3) or not r.get("read_to")], cities)
    except Exception as e:   # warnings still publish when the report feed is down; the next run catches up
        print("storm reports skipped:", repr(e))
    try: t = targets(allr, cities)
    except Exception as e: print("fb-targets skipped:", repr(e)); return
    with open(TARGETS, "w", encoding="utf-8") as f: json.dump(t, f, ensure_ascii=False, indent=1)
    print(f"fb-targets: {len(t['towns'])} towns, {len(t['roof_or_building_reports'])} roof or building reports")

def main(argv):
    data = json.load(open(argv[1])) if argv[:1] == ["--file"] else fetch()
    cities = load_cities(); old = load()
    allr, added = merge(old, regions(data, cities, {r["slug"] for r in old}))
    after_storm(allr, cities)
    json.dump(allr, open(OUT, "w"), indent=1)
    print(f"{len(data.get('features', []))} alerts; {len(added)} new warning regions", *added, sep="\n  ")

if __name__ == "__main__":
    main(sys.argv[1:])
