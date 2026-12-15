"""Winter weather warnings: National Weather Service active alerts (api.weather.gov) for
Winter Storm, Ice Storm, Blizzard and High Wind warnings -> warning regions that cover
3 or more of our city pages -> tools/winter.json.

Run:  python3 tools/winter.py                 (fetches active alerts)
      python3 tools/winter.py --file alerts.json   (offline test with a saved API response)

One region = one NWS office + one warning type + the day it starts. Pages repeat only what the
NWS alert says (event, office, counties, start/end times, its one-line headline) and link the
alert. Regions stay in winter.json after they expire so their pages keep working; the build
shows the "Active winter weather" box on city pages only while a warning is still in effect.
"""
import json, os, re, sys, datetime, urllib.request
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

def fetch():
    req = urllib.request.Request(API, headers={"User-Agent": UA, "Accept": "application/geo+json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8", "replace"))

def office(sender):
    """'NWS Denver CO' -> 'Denver, CO'."""
    s = re.sub(r"^NWS\s+", "", (sender or "").strip())
    m = re.match(r"(.*?)\s+([A-Z]{2})$", s)
    return f"{m.group(1)}, {m.group(2)}" if m else s

def _day(ts):
    return (ts or "")[:10]

def regions(data, cities):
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
        fips = {s[-5:] for s in (p.get("geocode") or {}).get("SAME", []) if len(s) >= 5}
        hit = [c for fp in fips for c in by_fips.get(fp, [])]
        if not hit: continue
        off = office(p.get("senderName"))
        key = f'{_day(start)}-{slug(p["event"])}-{slug(off)}'
        r = reg.setdefault(key, {"slug": key, "event": p["event"], "office": off, "start": start, "end": end,
                                 "headline": "", "counties": [], "cities": [], "ids": []})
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
            if k not in r["cities"]: r["cities"].append(k)
    return [r for r in reg.values() if len(r["cities"]) >= MIN_CITIES]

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
        for k in ("counties", "cities", "ids"):
            for x in r[k]:
                if x not in o[k]: o[k].append(x)
    out = sorted(have.values(), key=lambda r: (r["start"], r["slug"]), reverse=True)
    for r in out:
        r["cities"].sort(key=lambda k: (k[1], k[0]))
    return out, added

def main(argv):
    data = json.load(open(argv[1])) if argv[:1] == ["--file"] else fetch()
    cities = [r for r in citygen.load() if r.get("fips")]
    allr, added = merge(load(), regions(data, cities))
    json.dump(allr, open(OUT, "w"), indent=1)
    print(f"{len(data.get('features', []))} alerts; {len(added)} new warning regions", *added, sep="\n  ")

if __name__ == "__main__":
    main(sys.argv[1:])
