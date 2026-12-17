# Per-city research files

One JSON file per city, named `<city-slug>-<st>.json` (same slug as the page URL), for example
`cedar-rapids-ia.json`. Read by tools/build.py (merged into CITYFACTS) and tools/indexing_plan.py.

```json
{
 "key": "Cedar Rapids|IA",
 "office": "City of Cedar Rapids Building Services",
 "src": "https://...official page...", "src_name": "City of Cedar Rapids, Building Services FAQs",
 "facts": ["Only what the cited page says about roof permits, layers, inspections, fees, licensing."],
 "faq": "One-sentence answer to 'Do I need a permit to replace my roof in <city>?'",
 "notes": [
  {"h": "Short heading", "p": "120-200 words written for this city only: named storms with dates, local code (wind/snow/hurricane zone), historic districts or HOA rules, typical house styles and roof types, local programs. Every number from the cited source.",
   "src": "https://...", "src_name": "Publisher, page title"}
 ]
}
```

Rules: no invented facts or numbers; every note has its own source (official .gov, NWS/NOAA, Census, the city's own pages, or established local news). Never name roofing companies or people. 2 to 4 notes per city. `office/src/facts` are optional (omit when no official permit page is found).
