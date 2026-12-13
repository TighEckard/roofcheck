# Bedrock Roof SEO direction

Written by the weekly SEO manager task. The daily page task reads this first and follows it.
Last updated: 2026-12-13 (first version, written when the Riside SEO playbook was applied).

## Numbers this week
- Google Search Console (28d, data thru 12-10): 15 clicks, 63.5K impressions, avg position 53.4.
- Page indexing (12-13): 1.53K indexed, 153 not indexed (139 discovered-not-indexed, 13 crawled-not-indexed, 1 canonical alternate). Manual actions: none.
- Leads: 0 real quote requests. About 18 real visitors in 7 days.

## Assessment: city pages
- 1,665 /roofers/ city pages. About 72% of each page's text (city name ignored) is shared with at least 30% of other city pages.
  The other ~28% is real per-city data (hand-written local note, Census home age, NOAA hail and wind history, state prices and licensing).
- Google is still indexing them and there is no manual action, so there is no penalty today. But this is the pattern Google's
  scaled-content rules target, and every new batch of smaller cities adds more template pages with less search demand.

## Decisions
1. Bulk city batches are PAUSED. Do not raise MIN_POP or SMALL_RELEASED. No batch 7.
2. Do not delete, rename or retitle existing city pages. Additive changes only.
3. Daily output is 3 to 4 genuinely useful, unique pages or page upgrades, not more.
4. A new city page is allowed only one at a time, only for a city that already shows impressions in GSC for "roofer(s) <city>"
   or "<city> roofing" queries, and only with researched local facts (counts toward the daily 3 to 4).

## What the daily task should work on (in this order)
1. De-template the city pages that get the most impressions: add a researched "Local roofing rules and costs in <City>"
   section with facts that are true only for that city (building department and permit fee or link, local code items such as
   wind-speed zone, ice barrier or hail requirements, historic districts or HOA rules, notable recent storms, typical house styles).
   Put these facts in a data file (e.g. tools/local_facts.json) read by build.py, cite the source URL, and never invent numbers.
2. New guide pages that answer real searches seen in GSC (questions, cost queries, "near me" variants) and are not already covered.
   Each new guide must link to related guides and to the city pages where the topic matters (build.py guide_cities() does this
   from weather flags; add a GUIDE_FLAGS entry for a weather topic).
3. Strengthen striking-distance pages (position 4 to 20) with a section that answers the exact query.

## Rules
- Do not change URLs. Do not change titles of pages that have clicks or rank in the top 20, unless this file says so.
- Every page must be useful on its own and different from every other page. No spun or swapped-name text.
- Every SEO page keeps the inline quote form. Leads carry their landing page in the source field.
- 0 broken links, 0 duplicate titles before merging.
- Speed up while new pages get indexed; slow down (1 page a day) if crawled-not-indexed grows above 5% of pages or clicks drop two weeks in a row.

## Watch next week
- Crawled-not-indexed count (13 now). If it climbs, stop new pages and de-template instead.
- Positions for the guides retitled 12-11 to 12-13 (storm, hail, insurance). Don't retitle them before about 12-23.
