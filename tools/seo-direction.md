# Bedrock SEO direction

Written by the weekly SEO manager task. The daily page task reads this first and follows it.
Last updated: 2026-12-13 (v2: corrected plan from Riside, which gets nearly all signups from about 1,400 city pages).

## Numbers this week
- Google Search Console (28d, data thru 12-10): 15 clicks, 63.5K impressions, avg position 53.4.
- Page indexing (12-13): 1.53K indexed, 139 discovered-not-indexed, 13 crawled-not-indexed. Manual actions: none.
- Leads: 0 real quote requests. About 18 real visitors in 7 days.

## What works (Riside, corrected 12-13)
- Volume of local landing pages is the engine. Smaller towns have less competition, so cover every town with real demand.
- Ship in batches of about 50 to 150 pages a day. Double while GSC shows new pages getting indexed. Slow down at the first drop.
- Heavy effort on every page. Never one template with only the city name swapped.

## Assessment
- 1,665 /roofers/ city pages live. About 72% of each page's text is shared with at least 30% of other city pages
  (8-gram check, city name ignored). Google still indexes them, but new pages must be far more unique than that,
  and existing pages should be brought down over time.

## Pace (the daily task follows this)
- Today's batch size: 50 pages. Next week's size is set by this file.
- Double the batch (50 -> 100 -> 150 max) each week the last batches show mostly indexed in GSC within ~7 days and
  crawled-not-indexed stays under 5% of all pages.
- Halve the batch (minimum 10) if crawled-not-indexed rises above 5%, clicks drop two weeks in a row, or a page-type
  shows mostly "crawled - currently not indexed". Stop and only improve existing pages on any manual action.

## What to build, in order
1. Remaining towns, biggest first: the ~97 noted-ready candidates 25k-26.5k, then towns down to ~15k (then 10k if indexing holds).
   Method in memory bedrock-city-batches. Each new city needs: hand-written local note, Census housing/roof age, NOAA hail and wind,
   state prices and licensing, nearby cities, hub link, local FAQ.
2. Uniqueness work on every batch (new pages AND ~50 existing pages per day, biggest by GSC impressions first):
   - Write city-specific sentences from the data instead of shared boilerplate: vary which services/sections appear
     by climate, housing age, home value, hail count and coast distance; drop sections that don't fit the city.
   - Add a researched "Local rules and costs" fact set where possible (building department, permit link or fee, local code
     items like wind zone or ice barrier, historic districts) in a data file with source URLs. Never invent numbers.
   - Local FAQ answers built from the city's own numbers, not generic text.
   - Target: median shared-text share for a new batch under 50%, and falling for existing pages. Measure it every batch.
3. When towns run out, other page types people search, linked into the city pages and back:
   "roofing for <building type / audience>" (church, school, HOA, landlord, restaurant, warehouse, etc. beyond what exists),
   "how to <specific task>" guides, and comparisons. Each one unique, with the inline form.

## Review passes (every batch)
- Build PREVIEW=0. 0 broken links, 0 duplicate titles, no personal names. Spot-read at least 5 random new pages in full.
- Shared-text check on the batch; rewrite anything that reads swapped-name.

## Rules
- Do not change URLs. Do not change titles of pages that have clicks or rank in the top 20.
- Every SEO page keeps the inline quote form (sticky bar on mobile). Leads carry their landing page in the source field.
- Request GSC indexing for a few of the strongest new pages each day (quota ~10/day); IndexNow covers Bing.

## Watch next week
- Indexing of the first 50-page batch, crawled-not-indexed count (13 now), median shared-text share.
