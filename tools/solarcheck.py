"""Solar-ready roof check (growth experiment 2026-12-21).

A 4-tap widget (5 for businesses) placed on the existing solar guides, on the building-type
guides in tools/solarbig.py (business only, first question skipped) and on the researched city pages in STATES. No new URLs. It ends in the page's own quote form, prefilled, so there
is no second form. Questions, rules and copy live in assets/solarcheck.js; this file only decides where the
widget goes. Keep DECIDES in step with the rules in that file.

Measure (Clarity): solarcheck_start, solarcheck_result_ready|reroof|inspect, solarcheck_to_quote,
solarcheck_lead_submitted. Leads carry "|solar=1|solarcheck" or "|solar=1|comsolar" at the end of the source.
"""
import hashlib, html, os, re
import solarbig

GUIDES = ("/replace-roof-before-solar/", "/solar-panel-removal-reinstall/", "/solar-shingles-vs-solar-panels/")
STATES = ("PA", "NJ", "DE", "FL", "NY", "CT", "MA", "RI", "MD")  # Northeast + Florida: where solar requests are worth most
WIDGET_RE = re.compile(r'<div class="card quiz scheck".*?<!--/scheck-->\n?', re.S)  # page_dates(): a widget isn't a content update

DECIDES = """<h2 id="solar-ready">Is your roof ready for solar? How to tell by age</h2>
<table><thead><tr><th>Roof</th><th>Usually solar-ready</th><th>Inspect first</th><th>Re-roof first</th></tr></thead><tbody>
<tr><td>Asphalt shingles (last about 15 to 30 years)</td><td>10 years old or less</td><td>11 to 15 years</td><td>16 years or more</td></tr>
<tr><td>Flat membrane: TPO, EPDM, modified bitumen (about 15 to 30 years)</td><td>10 years old or less</td><td>11 to 15 years</td><td>16 years or more</td></tr>
<tr><td>Metal, tile or slate (about 40 years or more)</td><td>20 years old or less</td><td>Over 20 years</td><td>Only if an inspection finds it worn out</td></tr>
</tbody></table>
<p>These cutoffs are our rule of thumb: panels commonly last 25 years or more, so a roof past the middle of its own <a href="/how-long-does-a-roof-last/">typical lifespan</a> will probably need replacing while the panels are still on it. Leaks, storm damage or heavy shade change the answer at any age.</p>
"""


def _v(b, name):
    return hashlib.md5(open(os.path.join(b.ROOT, "assets", name), "rb").read()).hexdigest()[:8]


def widget(b, place="", biz=""):
    return (f'<div class="card quiz scheck" id="solar-check" data-solarcheck data-place="{html.escape(place)}"{f' data-biz="{biz}"' if biz else ""}>'
            f'<link rel="stylesheet" href="/assets/tools.css?v={_v(b, "tools.css")}"><div class="qz-body"></div>'
            '<noscript><p><a href="/get-quotes/">Get a free roof check before solar</a></p></noscript>'
            f'<script src="/assets/solarcheck.js?v={_v(b, "solarcheck.js")}" defer></script></div><!--/scheck-->\n')


def _cities(b):
    """Path -> city name for STATES cities with researched local facts."""
    out = {}
    for k in b.CITYFACTS:
        c, st = k.split("|")
        if st in STATES: out[b.city_path(c, st)] = c
    return out


_MAP = None
placed = []


def inject(b, path, doc):
    global _MAP
    if _MAP is None: _MAP = _cities(b)
    if path in GUIDES:
        i = doc.find("<h2", doc.index("</figure>"))
        extra = DECIDES if path == GUIDES[0] else ""
    elif path in solarbig.SECTIONS:
        i = doc.find("<h2>Get a free ", doc.index('<h2 id="solar">'))
        extra = ""
    elif path in _MAP:
        i = doc.find('<h2 id="homes">')
        if i < 0: i = doc.find('<h2 id="replacement">')
        extra = ""
    else: return doc
    if i < 0 or 'id="quote"' not in doc:
        print("solarcheck: no slot on", path)
        return doc
    placed.append(path)
    place, biz = solarbig.SECTIONS[path][:2] if path in solarbig.SECTIONS else (_MAP.get(path, ""), "")
    return doc[:i] + widget(b, place, biz) + extra + doc[i:]
