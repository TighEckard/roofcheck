# Bedrock SEO direction

Written by the weekly SEO pace review. The daily page task reads this first and follows it.
Last updated: 2026-12-14 (weekly review #1 under the Riside playbook).

## Numbers this week (GSC data still only thru 12-10; Google has not refreshed in 4 days)
- 7 days: 7 clicks (prev 7d: 4), 20.7K impressions (prev 18.2K), avg position 47.0 (prev 54.1). Clicks UP.
- 28 days: 15 clicks, 63.5K impressions, avg position 53.4.
- Page indexing (report dated 12-10): 1.54K indexed, 192 discovered-not-indexed, 12 crawled-not-indexed (~0.7%),
  1 canonical alternate. Manual actions: none.
- Spot-check (URL inspection, 12-14): 12-02 batch (30k-37k towns, 12 days old) 4/4 indexed. 12-12 and 12-13
  batches (769 pages, 1-2 days old) 0/8 known to Google yet: too new to judge, not a warning sign.
- Leads: 0 real quote requests. ~18 real visitors/7d.
- Top pages 28d: denver-co 576 imp, storm-damage 577, roof-restoration 390, springfield-mo (2 clicks), severn-md (2 clicks).

## Pace decision: DOUBLE to 100 pages/day
- Why: older batches were fully indexed within ~7-10 days, crawled-not-indexed is 0.7% (well under 5%), clicks rose,
  no manual action. The 12-12/12-13 batches are untested, so 100 (not 150) is the cap this week.
- Batch size: 100 new pages per day (split across the types below). Next week's size is set by this file.
- Rules for next week: go to 150 if most 12-12/12-13 city pages are indexed by ~12-21 and crawled-not-indexed stays
  under 5%. Halve (min 10) if crawled-not-indexed passes 5%, clicks fall two weeks in a row, or one page type is mostly
  "crawled - currently not indexed" (pause that type and improve it). Any manual action: stop new pages, improve only.
- Note: no page-builder PR shipped on 12-14. If a day is missed, do not double up the next day; just keep the pace.

## What to build (100/day), in order
1. Towns 15k-20k, biggest first (~60/day). All 20k+ towns are live (2,234 /roofers/ pages). Method: memory
   bedrock-city-batches (lower MIN_POP, raise SMALL_RELEASED). Each town needs a hand-written local note, Census housing/
   roof age, NOAA hail/wind, state prices and licensing, nearby cities, hub link, local FAQ. Skip neighborhoods, bases,
   duplicate names, stale-population places.
2. New page types (~40/day), each unique, with the inline form, linked to and from matching city/guide pages:
   - "Roofing for <building type / audience>" not on the site yet (church, school, HOA, landlord, restaurant,
     warehouse, medical office, hotel, apartment complex, auto shop, farm/barn, etc.).
   - "How to <task>" guides from real GSC queries (soffit repair 85 imp pos 14.6, new roof cost estimate pos 19).
   - Comparisons (material vs material, repair vs replace by situation).
3. Uniqueness on existing pages: ~50 city pages a day, biggest GSC impressions first (denver-co, springfield-mo,
   st-louis-mo, grand-junction-co, severn-md): researched local permit/code facts with source URLs, city-number FAQs.
   Never invent numbers. Target median shared-text share under 50% for new batches (60% now on city pages).

## Review passes (every batch)
- Build PREVIEW=0: 0 broken links, 0 duplicate titles, no personal names. Spot-read 5 random new pages in full.
- Shared-text check (8-gram, city name normalized); rewrite anything that reads swapped-name.

## Rules
- Do not change URLs. Do not change titles of pages that have clicks or rank in the top 20.
- Every SEO page keeps the inline quote form (sticky bar on mobile). Leads carry their landing page in the source field.
- Request GSC indexing for a few of the strongest new pages each day (quota ~10/day); IndexNow covers Bing.

## Watch next week
- Indexed share of the 12-12/12-13 city batches (spot-check 10), crawled-not-indexed count (12 now), clicks 7d (7 now).
