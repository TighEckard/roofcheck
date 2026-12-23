# Bedrock SEO direction

Written by the weekly SEO pace review (Sundays) and corrected by the daily macro manager. Page builder and city research read this first.
Last updated: 2026-12-22 (manager, with live Search Console data).

## Numbers (Search Console, read 2026-12-22)
- Impressions 18-45/day every day Dec 9-21 (was 2.5K-6K/day to Dec 8). 1 click since Dec 9. No recovery. No manual action.
- Index report: 2.55K indexed, 42 not indexed (14 crawled, 24 discovered, only 3 "excluded by noindex").
- KEY FINDING: Google has not read most of the rewrite yet. Crawl stats: spikes of ~800 on Dec 1-2 and ~Dec 14, about 25 requests/day since.
  Last crawl of 6 sampled pages: fort-lauderdale Nov 18, church-roofing Dec 3, school-roofing Dec 3, miami Dec 5,
  cherry-hill Dec 16, philadelphia Dec 21. Small sample, but Dec 9-22 numbers probably say little about the researched pages.
- External links: 2, both from one junk site. This is the likely reason crawling is slow, and why Bing ignores us too.
- Leads: 0.

## What this changes
- sitemap-recrawl.xml (new, temporary) lists the hidden city pages so Google sees their noindex. Built by build.py from
  tools/noindex.json; these URLs stay OUT of sitemap.xml. Remove it once GSC shows ~900+ "Excluded by noindex", or by March 2027.
- Judge recovery only on pages with a last-crawl date after their rewrite.
- Getting recrawled and earning links now matter more than another rewrite of a page Google hasn't re-read.

## Pace decision: HOLD at 0 new URLs (recovery mode, unchanged)
- Why: the resume rule is "daily Google impressions above ~1K for 5+ days", and
  it is still ~35/day (read 12-22), so the playbook's doubling rule cannot apply.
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
