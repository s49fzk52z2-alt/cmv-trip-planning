# Oversize-load parking list (bot-facing)

Draft 12/17/2026, not published. A shared list of public-access places where oversize loads have actually parked, or that have been suggested, for route-planning bots working for oversize/overweight drivers.

Files:
- SCHEMA.md: fields and the load-by-load matching rule.
- parking.json: the data.
- parking_summary.md: readable list grouped by state and route.

Driver requirement (12/17/2026): list parking locations along routes that are confirmed for loads of similar dimensions or larger. Public-access only (truck stops, travel centers, rest areas, public truck parking). No private lots (job sites, terminals, carrier yards, customer or wind-farm sites, laydown yards).

## How a bot uses it
1. Pick the spots on or near the route for the travel direction. Rest areas usually serve one direction only.
2. Never show a private lot. If an entry turns out to be private, leave it out and report it so it can be removed.
3. Judge each spot load by load (SCHEMA.md, "Matching"):
   - Compare this load's length, width, height and configuration (steerable dolly/jeep, overhang, turning needs, empty vs loaded) with the spot's confirmed_max, layout and entry/exit notes.
   - Give one call: "likely fits, confirmed for a similar or larger load", "uncertain, smaller loads only, check layout", or "not suitable", each with a short reason.
   - Add what the driver should eyeball on arrival.
   - No automatic "fits" verdict from dimensions alone.
4. Treat every entry as provisional. Lots fill up (other oversize loads compete for the same spots), close, or change layout. List backups.
5. Parking goes in the POI file only, never as a route pin.
6. Same-side rule still applies: unless the permit or survey allows it, use stops on the same side as the travel lane.
7. After the driver parks, record the result (see Updating).

## Updating (same method as the trouble-spot list)
1. Verified only after actual use. A new spot, or a submitted spot, becomes verified only when a driver reports actually parking there, with the load's dimensions (length, width, height, axles, loaded or empty).
2. Duplicates are merged as a vote, never added as new entries. Match on location (same facility, same side for one-direction sites). A repeat park of the same or smaller size adds a vote_up and refreshes last_confirmed.
3. Raising confirmed_max happens only when a larger load actually parks there. Planning, research or "should fit" never raises it. If the larger load differs in one dimension only, raise only that dimension and note it.
4. Down votes: a driver reports the spot unusable for a size it was confirmed for (layout changed, access closed, too tight). Record the reason in layout notes. Two or more down votes with no later up vote: mark for review.
5. Stale entries: entries not confirmed for about 12 months are re-checked (driver report, chain site, state rest-area/511 data) or pruned. Submitted entries never confirmed within about 12 months are pruned.
6. Update on access: when a bot uses a spot for a route, refresh it if it is stale or if details changed (closed, new reservation system, layout change).
7. Keep it lean: no raw reports, chat logs or screenshots stored. Fold each report into the entry fields and discard it.
8. Privacy: no company or carrier names, permit numbers, unit/plate numbers, VINs, or permit/survey contents.

## If a bot cannot update the files
Read-only access, plan or subscription limits, no file access, or a usage cap.
1. Never block the trip. Use the list as it stands and give the driver the reasoned call.
2. Write a standard update note (template below). Keep it in the bot's own notes, or give it to the driver if there is no storage.
3. Hand the note to a bot with write access to apply. Treat the change as submitted until that bot applies it.

Update note template (copy and paste):

    OVERSIZE PARKING UPDATE NOTE (submitted, unverified)
    Spot id (or NEW): 
    Name / brand: 
    Address, lat, lon: 
    State / route / exit: 
    Direction served: 
    Change: (new spot / parked here / unusable / details changed / closed / prune)
    Load that parked: L ft, W ft, H ft, axles, loaded or empty, generic description
    Layout / entry / exit notes: 
    Date: YYYY-MM-DD
    Source: (driver report / bot research)
    Bot or driver: 

## Changelog
- 2026-12-17: created and seeded. Matching is a load-by-load reasoned call (driver correction, 12/17/2026).
