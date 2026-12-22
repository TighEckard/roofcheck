# Bedrock SEO direction

Written by the weekly SEO pace review (Sundays). The daily page builder and city research tasks read this first.
Last updated: 2026-12-21 (weekly review #2).

## Numbers this week
- Google Search Console NOT checked: the user's PC/Chrome was offline (same since ~12-19). Last real GSC data:
  daily impressions ~2.5K-6K through Dec 8, then 26-45/day Dec 9-14, 0 clicks since Dec 9 (Dec 2026 spam update).
  Index report (12-10): 1.54K indexed, 192 discovered-not-indexed, 12 crawled-not-indexed. No manual action (12-17).
- No evidence of recovery yet. Leads: 0. True human visitors ~0-2/day (dashboard count is mostly FB/YT link scanners).
- Work shipped 12-14..12-21: 0 new URLs since PR #95 (12-15). PR #100 hid 1,177 small towns from Google
  (noindex.json now 1,097 as researched towns return). PR #102 lean city pages. 655 city research files
  (tools/cityfacts/), ~23/run x 6 runs/day. Shared-text share 38.2% -> 36.0% (PR #130). Permit table for 431 cities
  on /roof-replacement-permit/ (PR #134). Commercial roof + solar sections (PR #130).

## Pace decision: HOLD at 0 new URLs (recovery mode, unchanged)
- Why: the resume rule is "daily Google impressions above ~1K for 5+ days", and the last data shows ~40/day.
  With no GSC access this week there is nothing showing recovery, so the playbook's doubling rule cannot apply.
- Batch size for new pages: 0. Batch size for improving existing pages: keep ~190 cities/day
  (page builder 25-40/run + research task ~23/run x 6/day).
- When GSC shows 5+ days above ~1K impressions: resume at 10 new pages/day (not 50), researched and unique only,
  then double weekly (10 -> 25 -> 50 -> 100 -> 150 max) while new pages index within ~7 days and
  crawled-not-indexed stays under 5%.
- Halve or stop at: crawled-not-indexed over 5%, clicks falling two weeks in a row, a page type mostly
  "crawled - currently not indexed" (pause that type and improve it). Any manual action: stop new pages, improve only.

## What to build, in order
1. Research + rewrite existing city pages in tools/reports/research-queue.csv order (since 12-22: South Florida and
   Philadelphia-to-New-England first, then the rest of Florida, then everywhere else; within each, Google-indexed
   pages by impressions, then hidden towns by population). Each city: tools/cityfacts/<slug>.json with official permit
   facts if found and 2-4 sourced notes for that city only. No invented facts. Skip repeat-fail rows.
2. Run python3 tools/indexing_plan.py before building, so researched towns return to Google automatically.
3. Upgrade existing guides (no new URLs), Sunwise priority first: solar-ready roofs, commercial roof + solar,
   PA/NJ/DE and South Florida pages. Then the biggest past-impression guides (storm-damage, roof-restoration, metal-roof-cost).
4. Lower shared text: target under 35% across city pages (36.0% now). Measure 8-gram share each run.

## Paused
- New city pages (towns under 19k), new programmatic page types (building types, insurer/state variants),
  any batch that adds URLs.

## Rules
- Never change URLs. Do not retitle pages that have clicks or rank in the top 20.
- Every SEO page keeps the inline quote form (sticky bar on mobile); leads carry their landing page.
- Build PREVIEW=0: 0 broken links, 0 duplicate titles, no personal names. Spot-read 5 changed pages.
- Request GSC indexing only for researched, rewritten pages (quota ~10/day) when the PC is on; IndexNow covers Bing.

## Watch next week (needs the PC on)
- GSC daily impressions (breakdown=date, last 28 days): any day above ~1K? Index report: indexed,
  crawled-not-indexed, discovered-not-indexed. Spot-check 10 researched city pages with URL inspection.
  Manual actions.
