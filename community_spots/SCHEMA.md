# Community trouble-spot list - draft schema (12/17/2026, not published)
One entry = one location + one app + one approach direction + one movement.
Fields:
- id
- lat, lon (the intersection or ramp diverge)
- road_from, road_to
- approach_direction (NB/SB/EB/WB or bearing)
- movement (straight / left / right / ramp-exit / ramp-merge / U-avoid)
- app (Hammer / InRoute / Google / other) + app version if known
- problem (what the app did wrong)
- fix (pin coordinates, the pin role: stop-bar/hold/removed pin/profile setting)
- vehicle_class (e.g. oversize 105' empty, 53' van) - only if relevant
- status: submitted -> verified (fix tested on a live route) -> confirmed
- votes_up / votes_down (each vote = a tested result, with date)
- last_confirmed date; entries older than ~12 months flagged for re-check
- NO permit numbers, company names, loads or lane schedules.
Rules: bots read verified/confirmed entries only as a starting point; still run the normal stop-bar audit. New entries go in as "submitted" until reviewed.

## Added 12/17 (user)
- Retention: keep only the top 3-10 fixes per spot+app+direction+movement, ranked by tested votes; drop the rest.
- Geo box: each successful pin location for a spot+app+direction+movement adds to a "known-good zone" (bounding box / hull of successful pins, failed pins marked as exclusions). New builds place the pin inside the zone (near its center, still on the stop bar / after diverge); the zone tightens as tested results come in.
- Storage (user 12/17, keep it lean): per spot+app+direction+movement store only a compact zone (min/max lat/lon + center, ~5 numbers, 5-decimal precision ~1 m), success/fail counts, last_confirmed, and the top 3-10 fixes. Raw individual pin reports are folded into the zone then discarded. Entries unconfirmed ~12 months are re-checked or pruned.
- Zone permanence (user 12/17): a discarded pin report or a fix dropped from the top 3-10 keeps its contribution to the geo box; dropping a record never shrinks the zone.
- Duplicates (user 12/17): a report matching an existing spot+app+direction+movement+fix is merged (adds a tested vote and its box contribution), never stored as a new entry or file.

## Skill rule votes (user 12/17)
- After each route, the bot scores the skill's rules it used (up/down) against the outcome: did the pins hold in the driver's app on the first try, and what needed a fix.
- Proposed rule changes come only from rules with repeated tested down votes, are written up as a suggestion, and change the skill only after owner review (same verify-first standard as spots).

## Core vs driver preferences (user 12/17)
- Two layers: shared core skill + each driver's preferences (Driver profile section, kept by that driver's bot).
- A preference may change style/format/assumptions for that driver, never the safety core (permit kill checks, stop-bar audit, permit governs, disclaimer).
- A preference is proposed to the core only when it lowers correction/pull-off counts across several drivers' routes (~5+ tests), trialed side by side, then versioned.
- Scoring: per route per app, count pins the driver corrected and spots that pulled off route.

## Changelog
- 2026-12-17: spots.json seeded. Added fields per entry: zone {min_lat,max_lat,min_lon,max_lon,center}, success_count, fail_count, exclusions [{lat,lon,why}], fixes [{lat,lon,role,ok,votes,fix}], optional note. Zone is built from successful pin fixes only; failed pins are exclusions.

## App behavior profiles (`app_profiles/`)
General, non-location-specific program quirks for each mapping app (`HAMMER.md`, `INROUTE.md`, `GOOGLE_MAPS.md`) live alongside `spots.json` in `app_profiles/`. When a failure pattern repeats across 3 or more trouble spots in an app, promote the general rule into that app's profile file.
