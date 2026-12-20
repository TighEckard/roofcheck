"""Open roof-risk data hub (growth experiment 2026-12-14): /roofing-data/.

Why: the bottleneck is traffic, not the form. Journalists, bloggers, researchers and AI answer engines cite
downloadable data far more than guides, and Google Dataset Search lists pages whose Dataset schema has a
`distribution` (a real file). This page packages the NOAA hail/wind counts and Census home-age data the city
pages already use into two free CSVs (CC BY 4.0, with a credit link), a city lookup, a "cite this" box and a
quote form. Only numbers from tools/hailstats.json and tools/census.json; nothing is estimated here.

Measure (Clarity events, via RTcl in assets/datahub.js): data_lookup_used, data_to_quote, data_csv_download,
data_cite_copy. Lead notes from the lookup start "Data lookup:". Referrals from sites that cite us show up as
the first-touch source on leads, and as new referring domains in Search Console.
"""
import csv, html, io, json, os
import permitdata

PATH = "/roofing-data/"
CITY_CSV = PATH + "roof-risk-by-city.csv"
STATE_CSV = PATH + "roof-risk-by-state.csv"
CITY_COLS = [
    ("city", "City name"), ("state", "Two-letter state code"), ("population", "Population (GeoNames)"),
    ("hail_1in_reports", "NOAA reports of hail 1 inch or larger within RADIUS miles, FIRST-LAST"),
    ("hail_2in_reports", "NOAA reports of hail 2 inches or larger within RADIUS miles, FIRST-LAST"),
    ("largest_hail_in", "Largest hail reported within RADIUS miles, inches"),
    ("severe_hail_years", "Years (of the 10) with at least one 1-inch hail report"),
    ("wind_58mph_reports", "NOAA reports of damaging wind (58 mph or more) within RADIUS miles, FIRST-LAST"),
    ("median_year_built", "Median year built of all housing units (Census B25035)"),
    ("pct_built_before_1980", "Share of housing units built before 1980, % (B25034)"),
    ("pct_built_before_2000", "Share of housing units built before 2000, % (B25034)"),
    ("pct_built_2010_or_later", "Share of housing units built 2010 or later, % (B25034)"),
    ("median_home_value_usd", "Median value of owner-occupied homes, USD (B25077)"),
    ("housing_units", "Total housing units (B25001)"), ("pct_owner_occupied", "Owner-occupied share of occupied homes, % (B25003)"),
    ("city_page", "Bedrock Roof page for the city, with local roof risks, prices and licensing"),
]


def _rows(b):
    H, C = b.HAIL, b.CENSUS
    out = []
    for r in sorted(b.RECS, key=lambda r: (r["st"], r["n"])):
        k = b._hk(r["n"], r["st"])
        h = (H or {}).get("cities", {}).get(k) or {}
        c = (C or {}).get("cities", {}).get(k) or {}
        if not h and not c: continue
        g = lambda d, x: d.get(x, "") if d.get(x) is not None else ""
        out.append([r["n"], r["st"], r.get("pop") or "", g(h, "h1"), g(h, "h2"), g(h, "hmax"), g(h, "yrs"), g(h, "w"),
                    g(c, "yb"), g(c, "pre1980"), g(c, "pre2000"), g(c, "since2010"), g(c, "val"), g(c, "hu"), g(c, "own"),
                    b.SITE + b.city_path(r["n"], r["st"])])
    return out


def _state_rows(b):
    H, C = b.HAIL, b.CENSUS
    out = []
    for st in sorted(b.STATES, key=lambda s: b.STATES[s][0]):
        v = (H or {}).get("states", {}).get(st) or {}
        cs = [C["cities"][b._hk(r["n"], st)] for r in b.RECS if r["st"] == st and C and b._hk(r["n"], st) in C["cities"]]
        out.append([b.STATES[st][0], st, v.get("h1", ""), v.get("h2", ""), v.get("w", ""), len([r for r in b.RECS if r["st"] == st]),
                    min((c["yb"] for c in cs), default=""), b.SITE + b.state_path(st)])
    return out

STATE_HEAD = ["state", "state_code", "hail_1in_reports", "hail_2in_reports", "wind_58mph_reports", "cities_covered", "oldest_city_median_year_built", "state_page"]


def _csv(head, rows):
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(head); w.writerows(rows)
    return s.getvalue()


def _cols(b):
    H = b.HAIL
    f = lambda t: t.replace("RADIUS", str(H["radius_mi"])).replace("FIRST", str(H["first"])).replace("LAST", str(H["last"]))
    return [(c, f(d)) for c, d in CITY_COLS]


SCRIPT_TAG = '<script src="/assets/datahub.js?v=DATA_JS_V" defer></script>'


def build(b):
    if not (b.HAIL and b.CENSUS): return []
    SITE, H, C = b.SITE, b.HAIL, b.CENSUS
    rows = _rows(b)
    yrs = f'{H["first"]}&ndash;{H["last"]}'; rad = H["radius_mi"]; acs = C["acs"]
    n = len(rows)
    # Old homes + heavy hail: at least 70% of homes built before 2000 (25+ years old), ranked by severe hail reports.
    both = [x for x in rows if x[10] != "" and x[3] != "" and x[10] >= 70]
    both = sorted(both, key=lambda x: (-x[3], -x[4]))[:25]
    brow = "".join(f'<tr><td>{i}</td><td><a href="{x[15][len(SITE):]}">{html.escape(x[0])}, {x[1]}</a></td><td>{x[10]}%</td><td>{x[8]}</td><td>{x[3]}</td><td>{x[5]:.2f}"</td></tr>'
                   for i, x in enumerate(both, 1))
    top = both[0] if both else None
    cols = "".join(f"<tr><td><code>{c}</code></td><td>{html.escape(d)}</td></tr>" for c, d in _cols(b))
    city_kb = round(len(_csv([c for c, _ in CITY_COLS], rows).encode()) / 1024)
    cite = (f"Bedrock Roof, “U.S. roof risk data by city: hail, wind and home age” (NOAA Storm Prediction Center {H['first']}–{H['last']}; "
            f"U.S. Census Bureau ACS {acs}), {SITE}{PATH}")
    quick = (f"This free dataset gives, for {n:,} U.S. cities, ten years of NOAA severe hail and wind reports ({yrs}) and U.S. Census housing-age data (ACS {acs}): "
             f"how many reports of hail 1 inch or larger fell within {rad} miles, the largest hail, damaging wind reports, the median year homes were built and the share of homes 25+ years old. "
             + (f"Among cities where at least 70% of homes were built before 2000, {top[0]}, {top[1]} had the most severe hail reports ({top[3]}). " if top else "")
             + "Download it as CSV below; it's free to use with a credit link.")
    widget = f"""<div class="card calc" id="lookup" data-tool="data" data-csv="{CITY_CSV}">
<h2>Look up your city</h2><p class="lead">Type a city to see its hail, wind and home-age numbers.</p>
<label for="dq">City</label><input id="dq" type="search" autocomplete="off" placeholder="e.g. Denver or Wichita, KS" maxlength="40">
<div class="d-list" role="listbox" aria-label="Matching cities"></div>
<div class="d-out" aria-live="polite"></div></div>"""
    body = f"""<style>.d-list button{{display:block;width:100%;text-align:left;background:#fff;border:1px solid #d9dee5;border-radius:8px;padding:10px 12px;margin:6px 0;font:inherit;cursor:pointer}}
.d-out table{{margin:10px 0}}.dl{{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}}pre.cite{{white-space:pre-wrap;background:#f5f7fa;border-radius:8px;padding:12px;font-size:14px}}</style>
<section class="phero"><div class="wrap narrow"><p class="kick">Open data</p><h1>U.S. roof risk data by city: hail, wind and home age</h1>
<p class="sub">Free download: {yrs} NOAA hail and wind reports and Census home-age data for {n:,} U.S. cities, in one CSV you can sort, map or cite.</p>
<p class="dl"><a class="btn" href="{CITY_CSV}" download data-dl="city">Download city CSV ({city_kb} KB)</a> <a class="btn sec" href="{STATE_CSV}" download data-dl="state">Download state CSV</a></p></div></section>
<div class="wrap narrow prose">
<div class="callout quick"><b>Quick answer:</b> {quick}</div>
</div>
<div class="wrap narrow">{widget}</div>
<div class="wrap narrow prose">
<h2>Where old homes meet heavy hail</h2>
<p>Cities where at least 70% of homes were built before 2000, ranked by reports of hail 1 inch or larger within {rad} miles from {yrs}. These are places where many roofs are both old enough to be due and regularly hit by hail that can damage shingles.</p>
<table><thead><tr><th>#</th><th>City</th><th>Homes built before 2000</th><th>Median year built</th><th>Hail 1"+ reports</th><th>Largest hail</th></tr></thead><tbody>{brow}</tbody></table>
<p>Full rankings: <a href="{b.HAIL_PATH}">hail risk by city</a> and <a href="{b.HOME_AGE_PATH}">home age by city</a>.</p>
<h2>What's in the files</h2>
<p><b>roof-risk-by-city.csv</b>: one row per city ({n:,} rows). <b>roof-risk-by-state.csv</b>: state totals of severe hail and wind reports (all 50 states and D.C.). Blank cells mean no matching record.</p>
<table><thead><tr><th>Column</th><th>Meaning</th></tr></thead><tbody>{cols}</tbody></table>
{permitdata.data_section(b)}
<h2>Sources and method</h2>
<ul><li><b>Hail and wind:</b> <a href="{b.HAIL_SRC}" rel="nofollow noopener">NOAA Storm Prediction Center severe weather database</a> ({H["hail_file"]}, {H["wind_file"]}), reports within {rad} miles of each city's center point, {yrs}. Reports are sightings sent to the National Weather Service, so more populated places tend to log more.</li>
<li><b>Homes:</b> U.S. Census Bureau, <a href="{C["source"]}" rel="nofollow noopener">American Community Survey 5-year estimates</a> ({acs}), matched to each city's Census place (or town, township or county where that is the local government).</li>
<li><b>Population:</b> GeoNames. Updated when NOAA or the Census Bureau publishes a new year.</li></ul>
<h2>Use and cite this data</h2>
<p>Free to use, share and adapt for any purpose, including news stories, research, maps and commercial sites, under <a href="https://creativecommons.org/licenses/by/4.0/" rel="nofollow noopener">CC BY 4.0</a>. Please credit Bedrock Roof with a link to this page. The underlying NOAA and Census data are public-domain U.S. government data.</p>
<pre class="cite" id="cite">{html.escape(cite)}</pre>
<p><button type="button" class="btn sec" data-cite-copy>Copy citation</button></p>
<p>Want a custom cut (a state, a metro, a different radius) or a quote for a story? Email <a href="mailto:hello@bedrockroof.com?subject=Roof%20data%20request">hello@bedrockroof.com</a>. Real-estate, inspection and insurance sites can also add our free <a href="/partners/#embed">roof cost calculator</a>.</p>
<h2>Is your own roof due?</h2>
<p>Use the <a href="/is-my-roof-due/">roof age checker</a> for your city, see <a href="/hail-damage-roof/">what roof hail damage looks like</a>, or get a free inspection and written quote from an independent local roofer below.</p>
<p class="small">Updated <time datetime="@@MOD@@">@@MOD@@</time>.</p></div>
<div class="wrap narrow inform">{b.form("Get a free roof inspection", "a", "home", "inspection")}</div>"""
    fq = [("Is this roof risk data free to use?", "Yes. The files are free to use, share and adapt under CC BY 4.0, including for news stories and commercial sites. Please credit Bedrock Roof with a link to bedrockroof.com/roofing-data/."),
          ("Where does the hail data come from?", f"From the NOAA Storm Prediction Center's official severe weather database: reports of hail 1 inch or larger and 2 inches or larger, and damaging wind, within {rad} miles of each city, {H['first']} to {H['last']}."),
          ("Where does the home age data come from?", f"From the U.S. Census Bureau's American Community Survey 5-year estimates ({acs}): median year built, homes by year built, median home value, housing units and owner-occupied share."),
          ("Why do some cities have blank cells?", "A blank means there was no matching record, for example a city with no Census place match. Zero hail reports is shown as 0, not blank.")]
    dist = [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": SITE + CITY_CSV, "name": "Roof risk by U.S. city (CSV)"},
            {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": SITE + STATE_CSV, "name": "Severe hail and wind reports by state (CSV)"}]
    sch = [{"@type": "Dataset", "name": f"U.S. roof risk by city: hail, wind and home age ({H['first']}-{H['last']}, ACS {acs})",
            "description": f"For {n} U.S. cities: NOAA Storm Prediction Center reports of hail 1 inch or larger, hail 2 inches or larger, largest hail and damaging wind within {rad} miles ({H['first']}-{H['last']}), plus U.S. Census ACS {acs} median year built, share of homes built before 1980 and 2000, median home value, housing units and owner-occupied share.",
            "url": SITE + PATH, "creator": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
            "isBasedOn": ["https://www.spc.noaa.gov/wcm/", "https://www.census.gov/programs-surveys/acs"],
            "keywords": ["hail", "severe weather", "roofing", "housing age", "home value", "United States", "cities"],
            "temporalCoverage": f"{H['first']}/{H['last']}", "spatialCoverage": {"@type": "Place", "name": "United States"},
            "license": "https://creativecommons.org/licenses/by/4.0/", "isAccessibleForFree": True, "distribution": dist,
            "variableMeasured": [c for c, _ in CITY_COLS if c not in ("city", "state", "city_page")]},
           permitdata.dataset(b, PATH), b.faq_schema(fq)]
    doc = b.page(PATH, f"Free Roof Risk Data by City: Hail, Wind & Home Age (CSV) | {b.BRAND}",
                 f"Free CSV download: NOAA hail and wind reports ({H['first']}-{H['last']}) and Census home age and value for {n:,} U.S. cities. Look up your city, cite it or use it in your story.",
                 body + b.faq_block(fq, "Data questions") + SCRIPT_TAG.replace("DATA_JS_V", b.DATA_JS_V), sch, [("Roofing data", PATH)])
    return [(PATH, doc, "0.6")]


def write_extra(b, root):
    if not (b.HAIL and b.CENSUS): return
    d = os.path.join(root, PATH.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(root, CITY_CSV.strip("/")), "w", encoding="utf-8", newline="") as f:
        f.write(_csv([c for c, _ in CITY_COLS], _rows(b)))
    with open(os.path.join(root, STATE_CSV.strip("/")), "w", encoding="utf-8", newline="") as f:
        f.write(_csv(STATE_HEAD, _state_rows(b)))
