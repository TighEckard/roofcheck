# Bedrock SEO direction

Written by the weekly SEO pace review (Sundays) and corrected by the daily macro manager. Page builder and city research read this first.
Last updated: 2026-12-27 (weekly review, live Search Console data through Dec 26).

## Numbers (Search Console, read 2026-12-27)
- Last 7 days: 0 clicks, 215 impressions, position 68.6. Week before: 0 clicks, 223, 66.4. Flat, no recovery.
- 28 days: 11 clicks, 38.3K impressions, nearly all from before Dec 9. Daily range Dec 9-26: 18-45.
- Index report (Dec 24): 2.55K indexed, 13 crawled-not-indexed (0.5%), 126 discovered (was 25), 4 noindex. No manual action.
  The first examples in the discovered jump are mostly hidden towns from sitemap-recrawl.xml: Google has listed them, not read them.
- Googlebot: about 25 requests/day since the Dec 14 spike. External links: 4, from 3 sites. Leads: 0.

## Key finding: rewrites only count after an indexing request
Inspected 10 pages, all indexed:
- Indexing requested Dec 25-27 (hollywood-fl, miami-fl, replace-roof-before-solar, metal-roof-cost): 4 of 4 re-read, Dec 25-27.
- Not requested: sacramento, fresno, loveland, burnsville and coral-terrace were last read Nov 27 to Dec 16, before their
  research was merged. corpus-christi was read Dec 18, within hours of its merge, so unclear.
- So probably most of the researched text is still unseen by Google. Flat impressions do not yet show whether the research works.
- Early hints, too small to be proof: fort-lauderdale 0 -> 13 impressions/week, metal-roof-cost position 57 -> 46.

## Pace decision: HOLD at 0 new URLs
- Why: the resume rule is 5+ days above ~1K impressions/day, and we are near 30. Good indexing alone does not
  trigger doubling while traffic is down ~99%.
- Existing pages: up to ~190 cities/day may continue, but indexing requests are now the bottleneck, so do those first.
- Resume at 10 new pages/day, researched and unique only, then double weekly (10 -> 25 -> 50 -> 100 -> 150 max) while
  new pages index within ~7 days and crawled-not-indexed stays under 5%.
- Halve or stop at: crawled-not-indexed over 5%, clicks falling two weeks in a row after a restart, or a page type mostly
  "crawled - currently not indexed" (pause that type and improve it). Any manual action: improve only.

## What to do, in order
1. EVERY DAY the PC is on: use the full indexing-request quota (~10) on pages already rewritten but not re-read.
   Order: South Florida and Philadelphia-to-New-England cities, solar and commercial guides, then pages with the most
   impressions (corpus-christi-tx, houston-tx, baltimore-md, bellevue-wa, tampa-fl). Log each URL so none repeats.
2. Upgrade guides (no new URLs). They hold our best positions: roofing-materials 32, metal-roof-cost 46,
   emergency-roof-tarp 43 for its main search. Answer the exact search in the first lines. Then request indexing.
3. Research + rewrite city pages in tools/reports/research-queue.csv order: tools/cityfacts/<slug>.json with official
   permit facts if found and 2-4 sourced notes for that city only. No invented facts. Skip repeat-fail rows.
4. Run python3 tools/indexing_plan.py before building, so researched towns return to Google automatically.
5. Earn links (permit findings, hail data): the likely fix for slow crawling. Keep shared text under 35% (31.5% on 12-27).

## Paused
- New city pages (towns under 19k), new programmatic page types, any batch that adds URLs.

## Rules
- Never change URLs. Do not retitle pages that have clicks or rank in the top 20.
- Every SEO page keeps the inline quote form (sticky bar on mobile); leads carry their landing page.
- Build PREVIEW=0: 0 broken links, 0 duplicate titles, no personal names. Spot-read 5 changed pages.
- Keep sitemap-recrawl.xml until ~900 pages show "Excluded by noindex", or March 2027.

## Watch next week (needs the PC on)
- Compare impressions and position for requested pages vs researched pages never requested. If the requested pages
  show no gain about 2-3 weeks after being re-read, the rewrite is not enough: shift effort from research to links.
