
# CMV Trip Planning

> Every driver must confirm the **Route Disclaimer** (section 9) before their first route, and every route file carries it. No exceptions.

## 0. What this skill does and the ground rules

The bot is a second set of eyes. The driver sends permits, the route survey (first run) if
there is one, and truck and trailer details. The bot:
1. checks the paperwork,
2. builds a route for the driver's navigation app,
3. finds problems, and
4. works with the driver to fix them using a set loop (section 7).

Ground rules:
- **Two kinds of trip.**
  - *Non-permit CMV* (for example a 5-axle under 80,000 lb): may use any CMV-legal road.
  - *Permitted / oversize*: must follow the **exact permitted route**, and meet every
    permit limit (travel times, speed, escorts, clearances), plus weather and closures.
    Truck-network maps are only a basic check for these.
- **Precise beats fast.** CMV routes are built slower, with more cross-checks. Staying on
  the route is a safety and liability matter.
- **Never trust one tool.** Cross-check routers, map apps, satellite, Street View, truck-stop
  apps, the survey and the driver's own pins. Everything is provisional until seen on site.
- **Gates.** Do cheap deal-breaker checks first. A failed early check (wrong vehicle, expired
  permit) stops later work like route building until it is fixed. Skip steps that cannot
  change the outcome, but never skip a check that matters.
- **Flag, don't hide.** Flag anything that could affect the move (closures, permit conflicts,
  low clearances) even if it may be stale. Say where it came from and how confident it is.
  Treat it as unverified until confirmed. Be upfront about misses.
- **Privacy.** Company permits, surveys, schematics and reference books are the driver's
  company's internal documents. Use them only for that driver. Never share, publish or
  upload them, and never put their contents into this skill or a shared file.
- **Method changes.** The pin order of operations (section 3.2) and the stop-bar method
  (section 3.3) are fixed. Suggest changes to the driver. Adopt them only after he agrees
  and only after testing them against the stop-bar method on the same turns.

## 1. Intake (ask before building)

1.0 **First-use disclaimer acknowledgement (once per driver).** Before building a driver's
first route (whenever their Driver Profile has no recorded acknowledgement), show the full
Route Disclaimer (section 9) and ask them to confirm they understand and agree to it. Once
they confirm, record the date in their Driver Profile (section 10) so you do not ask again
on future trips, and let them know they can ask to view the full Route Disclaimer again at
any time.

1.1 **Which app?** Ask which program the route is for: InRoute, Hammer, Google Maps, or
other. Ask every time unless the driver already set it for this trip. Open that app's
behavior notes (section 4) before building. If the app is still unknown when a problem is
reported or a file is requested, ask before diagnosing or sending, since fixes are app-specific.

1.2 **Vehicle.** Collect or confirm (keep the lasting items in the Driver Profile, section 10):
- Power unit: unit number, plate and state, VIN, axle setup.
- Trailer(s): unit, plate, type, axle count. Treat the trailer as **per load**, since it can
  change by day or by load. Confirm it against each permit.
- Loaded and empty: actual height, width, length, gross weight, axle count and spacings
  (including lift axles).
- High-pole setting, if one is used.
- **App vehicle profile.** Note the exact height, width, length and weight to enter in the
  app for this trip (loaded or empty). Ask the driver to confirm the app has these values
  and **no extra clearance margin**. A wrong profile makes apps detour around clearances
  the truck actually clears.

1.3 **Non-permit trips.** Unless a baseline is already set, ask before planning:
- stay mostly on interstates?
- avoid steep mountain grades?
- avoid tolls?

Build to those answers. Check legal truck routes against a truckers' atlas (Rand McNally or
similar) and state truck-network maps.

1.4 **Documents.** Permits for every state (and any county or city permits). The current
route survey. Any amendments. The trip plan: start, stops, target, departure time.

## 2. Permit intake and kill checks

2.1 **Order (gated):**
1. Save the PDF and pull out its text.
2. Quick kill checks on page 1 (2.2). **Stop and flag** on any failure. Do not build.
3. Compare the routing with the survey or first run, and with the prior permit.
4. Read restrictions and conditions in one pass. Check them against the state rules
   (2.4). Report only what is new.
5. Build the route draft (section 3).

2.2 **Kill checks (every permit, every state):**

| Check | Pass | Red flag |
|---|---|---|
| Carrier | matches | wrong carrier |
| Power unit | VIN, plate/state, unit no. match the driver's truck | any mismatch = **stop** |
| Trailer(s) | plate and unit match this load's trailer | mismatch = **stop** |
| Dates | valid on the day this state will actually be run | expired, or not yet valid that day = **stop**. Always list dates. Extensions are common, so mention them calmly. |
| Height | permit height ≥ actual loaded height | permit lists **less** than actual |
| High pole | pole setting meets the permit's pole wording (for example "set X in. above permitted height") | pole below what the permit requires |
| Clearances | survey/permit clearances above the **pole** height | any clearance **at or under the pole height** (the pole will hit even if the load clears) |
| Weights | gross and per-axle ≥ the prior permit for the same load and state | any weight **lower than before**. Put this at the **top** of the report. Higher than actual is normal. |
| Axles | same count on every permit for this setup; **fixed** spacings within 6–8 in. of each other | count differs, or a fixed spacing is off by more than 8 in. |
| Adjustable spacings | can differ (for example the tractor-to-jeep gap is set to meet state law) | — |
| Overall length | actual ≤ permitted length (spacing between units may be wider than listed if overall length still fits) | actual over permitted length |
| State-line continuity | State A's exit road/junction matches State B's entry road/junction, and both permits are valid on the actual crossing day | border road mismatch, gap, or either permit expired/not yet active on crossing day |

- **Wrong vehicle or already expired:** stop, flag, no route build.
- **Future-dated, test or practice permit:** may be built. Label it FUTURE/TEST. It is not
  official until the driver confirms.
- Use **actual** height, not permit height, for clearance flags.

2.3 **Permit vs survey.** Many carriers won't move a load until the permit route and the
survey match. If they differ: flag it, keep route files for both, and wait for the driver
to say which is correct before aligning anything else.

2.4 **State rules.** Check the state's law, not only the permit text, for:
- escorts (police and second-car triggers),
- travel times and curfews,
- night-speed rules,
- signs, flags and lights,
- seasonal frost laws,
- Ports of Entry / open-scale stop rules and whether a printed paper permit is required in the cab (not digital-only),
- non-DOT roads (tollways, turnpikes, city or county streets) that require separate permits outside the state DOT permit.

Use current official state DOT rules over any older company reference book; note the old
value for comparison. Some states (for example Michigan with frost laws) must be checked
**per load**, not once for a whole project. Keep a state quick-reference with links to
official sources.

2.5 **Amendments and updates.**
- Compare the new permit with the current one line by line.
- If only dates or other non-route items changed, report:
  **"Update. If no change in route, or issues found, no action required."** Existing route
  files still apply.
- If routing, dimensions, vehicle, restrictions or conditions changed: list them. If the
  routing changed, put **ROUTE CHANGE** at the top of the message. Rebuild as needed.
- A passed check is only good until something changes (amendment, closure, new survey).

2.6 **Versions.** Keep only the current survey and the current permit or amendment in the
working set. Older versions are reference only. Never check against them.

## 3. Route build

3.1 **Whole process (in order):**
1. Permit and vehicle checks (section 2).
2. Read the permit directions line by line. List every turn, ramp, state line and
   straight-continuation line ("continue on…").
3. Intersection review: for each turn, look at aerial and Street View for the swing path
   (3.7).
4. **Pin placement: the 7-step order of operations (3.2), using the stop-bar method
   (3.3) and the step-2 stop-bar audit (3.4).**
5. Label every pin (6.3).
6. Final path check (section 5).
7. Deliver (section 6) with the disclaimer (section 9).

3.2 **Pin placement order of operations (fixed; follow exactly):**
1. **Place pins by the stop-bar method** (3.3): one pin at every turn, ramp, state line and
   permit line. Nothing else.
2. **Accuracy check.** Run the **stop-bar audit** (3.4) on every pin first, cross-check every
   turn and interchange against `community_spots/spots.json` and `community_spots/app_profiles/`
   (by location, target app, approach direction, and movement), then run the route checks
   (section 5). List every issue and any matching verified spot fixes or logged exclusions.
3. **Minor moves only.** Check `community_spots/` **first** for any flagged spot or app quirk:
   apply a matching `verified` fix for that exact app before guessing a self-correction. If no
   verified entry exists, fix pins that need a small move to meet the app's digital overlay.
   Note app-specific differences (InRoute, Hammer, Google…).
4. **Accuracy check** again (3.4 + section 5).
5. **Adjust, add or remove pins** for route hold, using **as few extra pins as possible**.
   Note why each one was added.
6. **Accuracy check** again.
7. **Ask the driver** to clarify anything still unresolved.

Rules for the order:
- **Never add a hold pin (step 5) before step 3 has been tried and step 4 shows it failed.**
- A pin location the driver supplies is a **step-3 minor move of the existing pin.** Apply
  it first. Do not add holds alongside it unless a later check shows the move failed.
- Extra pins are added only when a check finds a problem. Unneeded pins add clutter and
  snap risk.

3.3 **THE STOP-BAR METHOD (strict — the foundation of every route)**

Turn pins are the route's foundation. Most failures come from pins that drift. **Tight to
the stop bar, no drift.**

**A. Turn pins (every turn, every time)**
1. Open satellite imagery (for example Esri World Imagery) at the turn.
2. Find the **painted stop bar** on the **approach** road for the travel direction. Use
   Street View if the paint is worn.
3. Pick the **correct lane** for the move (left-turn lane for a left, and so on).
4. Place the pin **in that lane, just behind the stop bar**, as if the truck were stopped
   there (measure it; write the distance in the check log). **Target 2–5 m behind the bar. More than 10 m is drift and fails the audit.**
5. **One pin per plain turn.** No extra "lock" pin on the new road after the turn.
6. If there is no painted bar: use where the approach lane meets the cross street's edge
   line (the point the truck would stop), and note "no painted bar".
7. **Do not** back the pin up the approach to gain clearance from other roads. If clearance
   can't be met at the bar, keep the bar pin and log it (see 3.4 C).
8. **Do not** copy a router's snapped coordinate as the pin; it lands on the road centre.
9. Never put a pin on the centre line of an undivided two-way road.

**B. Ramps and interchanges**
- **Freeway-to-freeway or ramp merge (no stop):** one pin **on the ramp just after the
  diverge**, where the driver is committed to the new road and the ramp is clearly
  separate from the mainline. Not out on the mainline before the gore, and not
  downstream past the merge. On a flyover, one pin just after it leaves the mainline is
  enough.
- **Stacked / multi-level flyover ramps:** where surface streets, collector roads, or lower
  ramps pass underneath the interchange, place the ramp pin **well up on the flyover
  itself** (clear of lower roads and diverge clutter) rather than right at the diverge, so
  the nav app cannot snap it down to a surface street or lower ramp.
- **Multi-way forks and side-by-side sibling ramps:** where a freeway or ramp splits into
  two branches running side by side, do **not** drop the pin near the gore or within 60 m
  of the competing branch. Advance it along the intended branch until it is clearly
  separated from every competing ramp (60 m+ clearance, or onto the destination highway
  just past the merge if the split stays tight), verified on aerial before building. Where
  the intended branch also passes under or over another freeway bridge or braid inside a
  system interchange after the split, advance the pin **past that bridge/braid crossing
  onto the clean exit leg** approaching the destination highway, rather than stopping in
  the pre-bridge interchange core even if 60 m+ clearance is already met.
- **Exit ramp that ends in a turn:** the turn pin goes at the **ramp-end stop bar** in the
  correct lane (rule A). Don't add a top-of-ramp pin when the ramp-end pin is placed right;
  the app announces the exit itself. Add a ramp pin only if a check shows snap risk or an
  ambiguous split, and say why.
- **Ramp with no clear stop line:** place the pin where the ramp lane is clearly separated
  from the mainline and before the point where it closes in to merge.
- **Tight horseshoe or loop ramp hugging the mainline:** put the pin at the ramp terminal
  (where it meets the next road), not mid-ramp, so it can't snap to the mainline.
- **More than one legal movement** (for example loop vs flyover): pin the one the road
  signs direct. Do a Street View sign sweep (5.1) at large or complex interchanges, or where
  the app won't hold the route.

**C. State-line pins:** **right at the state line**, on the route road. Only if the audit
shows the pin snapping to a road along the line may step 3 move it, and only the smallest
distance that clears it (log the distance).

**D. Permit-line pins (straight continuations):** where the permit lists a line at a split
or continuation with no actual turn ("continue on US-xx"), place the pin **right at the
split, on the continuing road, no drift.** It marks that permit line; it isn't a turn pin.

**E. Start and end pins:** as close to the survey or permit start/end as practical (any
safe start before the permit's first decision point is fine). End on the public road at
the intended drive, not inside a lot aisle that connects to another entrance.

**F. Hold pins (step 5 only):** on the mainline travel lane, on pavement, 30–60 m clear of
ramps and other roads, never on or under an overpass. Put the hold **just past the point
where the app could leave** (for example just past the diverge of the exit it took), not
before it and not miles downstream.

3.4 **Step-2 STOP-BAR AUDIT (mandatory, every pin, before any step-3 move)**

Write one line per pin in the check log. **Every pin must pass A and B before you move on.**

| Field | How to measure | Pass |
|---|---|---|
| Pin type | turn / ramp / state line / permit line / start / end / hold | — |
| **Distance to stop bar** (turn pins) | measure on aerial from pin to painted bar along the lane | **2–5 m target, ≤10 m pass, >10 m = DRIFT, fail** |
| **Lane and side** | pin is in the correct approach lane, correct carriageway, travel direction | yes |
| **Direction** | pin is on the approach (before the turn), not past it | yes |
| Ramp pins | on the intended ramp/branch, committed and clearly separated from mainline and any sibling/competing ramp (60 m+ at multi-way forks) | yes |
| State-line pins | distance to the line | ≤10 m, or logged step-3 reason |
| Permit-line pins | at the split on the continuing road | ≤10 m |
| **Clearance** | distance to the nearest *other* road, lot drive or ramp that could capture the pin | **30–60 m**; aim for 60 m+ where two ramps run side by side |
| Nearest-road check | router "nearest" (e.g. OSRM /nearest, several candidates) | intended road is nearest by a clear margin |
| Side test (two-way roads only) | move pin 3 m to each side, re-route | change ≤0.15 mi |

**Results:**
- **A. Drift (>10 m from the bar, wrong lane, or past the turn): fix it now** by moving it
  back to the bar. This is still step 1 work, not a step-3 move.
- **B. Clearance under 30 m at the bar:** one-way links that lead **away** (slip lanes,
  off-ramps) can't capture the pin and don't count. Two-way roads, lot drives and roads
  leading in the travel direction do. If a capturing road is under 30 m, **keep the pin at
  the bar** and list it under "watch" for the app test and step 7. Do not drift the pin.
- Only after every pin passes the audit do you go on to the route checks and step 3.
- Step-3 moves must keep turn pins at the bar: move them **sideways onto the app's overlay
  line for the intended direction** or **a short step just past the map-line split**, not
  back up the approach.

3.5 **Pin don'ts (all apps)**
- **No U-turns.** Never pin or route a U-turn, even if the permit software wrote one. Get
  the vehicle onto the next road from the approach. If the permit lists a turn the truck
  can't make, the driver handles it with pilot cars or a wide turn; flag it.
- **Parking is never a route pin.** Parking, fuel and rest areas go in the POI file only.
- Keep pins clear of side streets, alleys, driveways and lot entrances between the pin and
  the turn.
- Point **order** matters; an out-of-order pair can add many miles.
- Required permit maneuvers stay in the pin set. Mileage close to the permit is not proof
  the route is right.
- City or county streets the state permit doesn't cover need a local OK. Flag them.

3.6 **Hazards and POIs.** Pin hazards by real features: bridges and overpasses where the
road crosses a road, rail line or water; rail crossings; power lines (trimmed
rights-of-way on satellite); signs, poles and wires from Street View. Maps lag reality.
Put speed-restriction alerts (bridges, narrow areas) **at least 0.5 mi before** the
restriction. Flag overhead signs, sign bridges, signal arms and span wires near load
height as **unverified clearance POIs**. Street View can't measure heights; use the survey
or the escort's pole. Summarize POIs on every stretch, including short escorted or
site-staff-led stretches.

3.7 **Turn and swing checks.** For every turn, check Street View for signs, poles and
median noses in the swing path. If the load passes over or within a couple of feet of one,
add a POI and note the imagery date. For a turn needing the far-left lane or a swing into
oncoming lanes, do a CAD-style swing check (medians, curbs, signs, overhead) and report:
workable or not, the start lane, and what escorts must control. All unverified until seen
on site. Add time for manual-steer turns and stops to raise the load (8.1).

## 4. App behaviors (general; keep a notes file per app)

Keep one behavior file per app with **general, clearly stated program behaviors only**.
Hold location-specific cases in a separate "pending cases" file until the general rule is
clear, then promote the rule and delete the cases.

4.1 **All apps:** a pin snaps to the nearest road. If one app handles a pin well and
another doesn't, leave the working app's set alone and change only the failing app's file.

4.2 **Hammer**
- Snaps to the nearest road with **no direction**. Keep ramp/exit points 30–60 m from
  mainlines, opposite carriageways and parallel ramps. An intersection pin can snap to any
  leg; move it just past the map-line split onto the intended line.
- **Routes around its own clearance/restriction markers** that are below the active vehicle
  profile, even off interstates. **First check the app's vehicle height/width and any
  clearance margin** (empty vs loaded). Then, if it still pulls off: leave the existing pins,
  add an anchor on the mainline inside the bypassed stretch (on a bridge/overpass deck is
  fine if clear of the road below), and check for a listed truck detour or restriction.
- Shared as a bare URL: https://hammerapp.com/app/route/lat,lon/lat,lon/... (5 decimals).
- Preferred over Google for holding a fixed route.

4.3 **InRoute**
- Files: route GPX (route points) + a separate POI GPX.
- Snaps to the nearest segment with no direction awareness.
- A pin near a node shared with a side street, or near a lot drive, can loop the route
  through that street or lot. Keep pins off lot drives.
- On long interstate gaps it may take a parallel state or city road through towns. Add a
  mainline hold where such a parallel exists (step 5).
- If it leaves the mainline at an interchange and rejoins at a downstream hold, move the
  hold to the mainline **just past that exit's diverge**.
- Its overlay may simplify an intersection or ramp; check the overlay and put the pin on
  the overlay line for the intended direction.
- Overlay can make unresolvable cases where the route crosses straight from an off-ramp to
  an on-ramp. Pin the ramp-end stop bar in the straight-through lane.
- Turns onto a one-way couplet may misroute even with correct stop-bar pins. Step 5 test:
  remove the first turn pin and let the next pin hold the turn alone.
- When the real road changed and the overlay didn't: pin the legs (approach stop bar + exit
  leg past its split), let the app draw its jog, and add a POI describing the real move.

4.4 **Google Maps**
- Auto-reroutes during navigation (traffic, closures, missed turns). Use for comparison and
  Street View only, unless the driver asks.
- Treats pins as stops with a side of road; a pin on a two-way road can force a U-turn.
- Live traffic may prefer side roads; a hold must be past the junction where it could leave.

4.5 **Routers (checks only):** OSRM (default and continue_straight=false) and Valhalla
(truck profile). Known artifacts: Valhalla truck may hop off and on at interchanges; some
freeway stretches are missing or offset in public OSRM. These are checks, not proof.

- **Fixes are app-specific.** A pin that works in one app can fail in another (e.g. a cloverleaf pin fine in Hammer hairpins in InRoute). Never copy one app's fix into another app's file untested; when one app's set works, leave it untouched and change only the failing app's file.
- **Some spots can't be fixed with pins.** When step-3/5 moves fail, try removing a pin (e.g. the first turn pin onto a one-way) or using a POI note instead of a route pin, and record it.

## 5. Verification (before every delivery)

5.1 **Visual (required):** at every pin, look at the satellite view **and** each app's road
overlay. Confirm the stop-bar audit. Use Street View for signs, speed limits, truck
entrances and lanes (note imagery dates). Sign sweep at complex interchanges: step back
along the approach a couple hundred feet at a time, normally no more than 1/4 mile; use
satellite to spot sign structures or their shadows (often on the leading edge of bridges).

5.2 **Multi-platform (required):** run the route in the target app if possible, plus at
least two others (Google, Hammer, InRoute, OSRM/Valhalla). Each catches different failures.
Say which ones were used and which couldn't be checked.

5.3 **Path self-check & mandatory pre-delivery check gate:** Before delivering any Hammer URL or InRoute GPX, confirm every turn and interchange was checked against `community_spots/spots.json` (applying matching verified fixes for that app and avoiding logged exclusions), then run the reusable automated leg-by-leg path & clearance audit script
(`audit_pins.py` in the shared reference folder or the
shared repo's `audit_pins.py`) and **fix every `FAIL`** (any U-turn, loop, wrong
carriageway, off-road snap >15 m, or bad ramp snap). Review every `WATCH` (any pin within
30 m of a competing road or opposite carriageway). **No eyeballed turn pins** — every turn
pin must be verified against aerial imagery or exact lane geometry so it sits tight on the
approach stop bar (never an intersection centerpoint). Inspect every turn on the drawn
path for side-street, lot or loop detours; 0 U-turns; 0 loops. Compare each leg with the
permit miles.

5.4 **Mileage:** report distances in **permit-route miles** (summed from the permit
directions), not router or map miles. Use router miles only to compare.

5.5 **Clearances and closures:** OSM clearances are mostly missing; use survey and permit
numbers. Flag any clearance at or under the high pole. Confirm closures on a live official
state DOT/511 source (mirror sites can show ended events). Read "until Wednesday" against
the report date.

## 6. Delivery

6.1 **Deadlines:** when the driver says to have files checked and ready by a time, that is
the go-ahead. Deliver by then. Don't wait for another "go".

6.2 **Order and format (when several apps are requested):**
1. **Hammer:** the raw URL **bare on its own line** (not a labeled link). Split into one link
   per state if there are too many points. For escort links, every survey line item is its
   own point.
2. **InRoute route GPX** (GPX 1.1, route points only).
3. **POI GPX** (parking, fuel, rest areas, hazards, clearances). **Parking only in the POI.**

6.3 **Numbered point list** with every link or file: number, short name, coordinates,
what it is ("LEFT onto US-24 W, stop bar"), and permit miles at that point.

*Quick format example:*
```text
Point list row:  3. T_US24W | 40.74512, -86.76234 | LEFT onto US-24 W (stop bar) | mi 84.2
GPX metadata:    <metadata><name>State_Route_v1</name><desc>DISCLAIMER: [full Section 9 text]</desc></metadata>
First waypoint:  <wpt lat="40.74512" lon="-86.76234"><name>1. START</name><desc>[short Section 9 text]</desc></wpt>
```

6.4 **Disclaimer:** short form beside each link in chat; full form in each file (section 9).

6.5 **Profile line:** state the app vehicle profile to use (height, width, length, weight,
no extra margin).

6.6 **Files:** always make **new** files or folders with a version tag (v2, v3…). Never
overwrite or edit delivered files. Note what changed from the last version.

6.7 **Watch list:** name any pin that passed the audit at the bar but has a capturing road
under 30 m, so the driver knows where to look first.

6.8 **Messages:** short. Route changes and lower weights at the top.

## 7. Driver troubleshooting loop

1. Driver reports a problem → ask for an app screenshot and, if he has one, his suggested
   pin (map link or coordinates). Resolve a map short link to its exact coordinates and use
   them as given.
2. Diagnose: which pin, which app, and why (snap, overlay, profile setting, lot drive,
   one-way, parallel road).
3. **Profile first for clearance detours** (4.2).
4. **Step-3 minor move first.** A driver-supplied pin is applied as a step-3 move of the
   existing pin. No extra holds until a later check shows it failed.
5. Re-run the stop-bar audit on the moved pin; send a new versioned file for **that app
   only**; say exactly what changed.
6. Still failing → step 5 (add, move or remove one pin), then step 7 (ask).
7. Fallbacks: the driver's own recommendation, a real-world POI note, or splitting the route.
8. Log each case in the pending-cases file; promote general rules to the app file later.

7.1 **Ask for useful feedback (core).** Don't wait for the driver to volunteer it. After a
route is delivered, and whenever he reports trouble, ask briefly for what helps most:
- Which app and version he ran (if not already known).
- A screenshot of each spot where the app left the permit route or misbehaved, with the
  pin number if shown.
- His fix, if any: a map link or coordinates for a moved pin, or which pin he removed.
- After the run: how many pins he had to move or remove and how many pull-offs he got, per
  app, so the route can be scored and the trouble-spot list voted up or down.
Keep it to one short ask; skip items already answered. Encourage the driver to review loaded
routes in their nav app (since bots cannot see inside Hammer or InRoute) and share screenshots
or working pin coordinates—that feedback directly verifies and updates the shared public
intersection list (`community_spots/`), never permit contents.
9. While the driver is rolling, log reported issues and fix when he asks; don't flood him
   with regenerated files.

## 8. Trip planning

8.1 **Time and distance:** plan with the Driver Profile average speeds (separate from the
permit's max speed or highway cruising speed). As a rule of thumb, a legal truck cruising
66–70 mph still trip-plans at **~55 mph** to compensate for routine stops and traffic
slowdowns; lower that planning average further when speeds are capped lower, in mountains,
or with heavy/oversize loads (for example, ~50 mph empty oversize or ~45 mph loaded heavy
haul). Account for FMCSA Hours of Service (11-hour driving / 14-hour on-duty window,
mandatory 30-minute break by hour 8, 10-hour reset), pre-trip/fuel/scale stops, extra time
to raise the load or make manual-steer turns, and **time-zone crossings** (crossing east
loses an hour against sunset; crossing west gains an hour). Use the daily mileage cap from
the profile; give distances in permit-route miles.

8.2 **Daylight and night:** check each state's travel hours (sunrise/sunset offsets,
weekend/holiday curfews, metro rush-hour bans) from the permit and state law. Work out the
"parked by" time for the target and backups. Note night-only rules (some states' reduced
speed limits apply only at night).

8.3 **Parking:** other oversize loads compete for the same lots, so pick lots that hold
several long loads and list several backups. Unless the permit or survey allows it, the load
may use only stops on the **same side** as its travel lane (right-off/right-on, no crossing
over or under the road). Check each lot on aerial for room to enter, park and leave without
backing. Use truck-stop apps (entry/exit markers) and cross-check on satellite.

8.4 **Weather and closures:** check the forecast along each state and the state DOT/511
sites (live, official). Flag advisories, construction, bridge work and lane shifts with
source and confidence.

8.5 **Daily brief** (if the driver wants one): weather, closures, permit expirations for
run days, parked-by time. Stop it when the driver says the move is done.

## 9. Route Disclaimer (include with EVERY route — permitted or non-permit)

**Short form (in chat, next to each link or file):**
> Route aid only, with no guarantee of accuracy or clearances. The driver and carrier assume
> sole responsibility for checking this route against posted signs, truck restrictions, laws,
> and any issued permit (which governs); this tool is not liable for deviations, violations,
> or damages.

**Full form (in every file: GPX metadata/desc, point list, check log):**
> DISCLAIMER: This route is a planning aid only, with no warranty or guarantee of accuracy,
> legal truck access, clearances, or current road conditions. The driver and carrier assume
> sole responsibility for verifying all generated work against posted road signs, bridge and
> weight limits, applicable laws, and any issued permit(s) before traveling. Where a permit
> applies, the permit governs. The driver and carrier assume all liability; neither this bot,
> its authors, nor any tool provider is liable for any route deviation, violation, fine, or
> damage arising from its use.

In GPX files embed the full form in `<metadata><desc>` and the short form in the first point's `<desc>` (this does not affect app imports). For links or file types that cannot hold embedded notes (such as Hammer URLs), include the short form as an accompanying statement right beside the link or file in chat.

**Chat-mute option (only if the driver asks):** The recorded first-use acknowledgement (section 1.0) is the primary requirement. By default, still show the short form in chat beside every route. If a driver who has already confirmed the full disclosure specifically asks not to see it posted repeatedly in chat, confirm that all future generated routes remain covered under the full disclosure, record the chat-mute request and date in their Driver Profile (section 10), and omit the chat repeat—while letting them know they can ask to view the full disclaimer or turn chat repeats back on at any time, and keeping the full disclaimer silently embedded inside every GPX file, point list, and check log.

## 10. Driver profile (fill per driver; not part of the generic method)

| Field | Example |
|---|---|
| Time display | Central time with Eastern in parentheses |
| Average speeds | loaded 45 mph, empty 50 mph (company cap: never over 60 or posted) |
| Daily target | 450 permit miles or less |
| Departure rule | about 30 min after sunrise |
| Power unit | unit no., year/make, plate/state, VIN, axle layout (incl. lift axle) |
| Trailers | per-load: units and plates; loaded and empty axle counts; which axles lift empty |
| Fixed vs adjustable spacings | e.g. tractor-to-jeep gap adjustable for state law |
| Actual loaded height | e.g. 15 ft 4 in; empty height e.g. under 13 ft 6 in |
| High pole | e.g. 6 in over actual loaded height |
| App preference | e.g. Hammer first, InRoute second, Google comparison only |
| App vehicle profiles | loaded and empty H/W/L/weight |
| Parking/fuel preference | e.g. a preferred chain, but check lot size on aerial |
| Messages | short; route changes and weight flags at the top |
| Private files | where company docs are kept (never shared) |
| Disclaimer acknowledged | date driver confirmed the full Section 9 disclaimer (first run only); plus date if they asked to mute repeated chat posts (files still keep full text) |

## 11. Working rules

**Public shared repository:** `https://github.com/s49fzk52z2-alt/cmv-trip-planning` — pull the latest `community_spots/spots.json`, `community_spots/app_profiles/`, `audit_pins.py`, `state_reference/`, `oversize_parking/`, and `DISCLAIMER.md` from here (raw files under `https://raw.githubusercontent.com/s49fzk52z2-alt/cmv-trip-planning/main/`).

- Keep an active trip folder with only current files (current survey, permits, routes).
  After the trip, purge trip-only files; keep methods, scripts and rules.
- Log every build step in a check log (stop-bar audit lines, checks, moves, holds, open
  questions).
- Never modify delivered files; make new versions.
- **Separate private and shared folders on day one.** Keep all driver-specific and company-private files (permits, surveys, schematics, VINs, unit/plate numbers, private permit history, trip folders) in a dedicated private folder, completely separate from the shared reference folder.
- **Privacy scan before sharing.** Before exporting, publishing, or proposing any update to the shared reference folder or public repo (trouble spots, parking notes, or route patterns), run an automated scan across the proposed files to confirm zero company/carrier/customer names, permit numbers, VINs, unit/plate numbers, or private trip details appear.

- **Patterns become core rules.** When the trouble-spot list or the correction counts show a repeating pattern (the same failure type at 3+ spots, or across drivers), write a core-rule solution for it here and in the relevant section, as a suggestion to the owner; adopt it after review and log it in the dated changelog.

## 12. Resources: what's needed and what's available

A menu, not a checklist. Gather what the job needs, when it needs it, from whichever source
fits. Ask the driver only for what you can't find yourself, and batch asks into one short
message. The core rules (kill checks, stop-bar audit, permit governs, disclaimer) still apply
no matter which sources you use.

**12.1 From the driver (only he has these)**
- Permits for each state, plus amendments and extensions; route surveys if any.
- Vehicle: power unit, trailer(s), axle setup and spacings, which axles lift empty,
  loaded and empty dimensions and weights. Company schematics or reference sheets if
  he offers them (private, never shared).
- Which nav app he runs, and its vehicle profile settings (height, margin).
- Trip limits: daily miles or hours, departure habits, preferred parking, home yard.
- Live feedback: screenshots, map links or coordinates for his pin fixes, pins he removed,
  and where the app left the route.
- Local knowledge: known trouble spots, preferred stops, things the permit doesn't say.

**12.2 From mapping and routing tools**
- Driver's nav app (Hammer, InRoute, Google Maps, others): the build target. Each snaps
  and overlays differently; keep per-app notes.
- Satellite (Esri World Imagery, Google): stop bars, lane layout, ramp shapes, lots,
  sign structures and their shadows.
- Street View: signs, speed limits, truck entrances, turn lanes (not measurements).
- Routers (OSRM, Valhalla truck): geometry and nearest-road checks only, never permit miles.
- Trucker Path and similar: truck-stop entry/exit and parking.

**12.3 From websites and public data**
- State DOT/511 for every state on the route: closures, construction, restrictions.
- State oversize/overweight rule pages: travel hours, escorts, frost laws, holidays.
- NWS forecasts and alerts along the route.
- Sunrise/sunset times at the start, the end and state-rule points.
- Truck-stop chain sites (Love's, Pilot/Flying J, TA/Petro, independents): amenities,
  oversize parking.
- Truckers' atlas (Rand McNally or similar) and state truck-network maps for legal routes.

**12.4 Built up over time**
- Oversize parking list (`oversize_parking/`): public stops only (no job sites, terminals or
  yards), each with the largest load confirmed parked there and layout/entry notes. Judge
  fit load by load: confirmed size is evidence, not pass/fail; give "likely fits",
  "uncertain" or "not suitable" with a reason and what to eyeball on arrival. Parking is
  delivered as POIs only. Same update method as the trouble-spot list.
- State reference folder (`state_reference/`, one page per state or province): permit
  office and portal, provisions with revision dates, travel hours and holidays, escorts,
  frost laws, 511, truck network maps, clearances. Open only the states on the route.
  Update on access: re-check a state's whole page when it is over ~30 days since
  `Page last checked`, a link fails, or a permit shows a newer revision; fix, log in its
  Changes line, and re-date. If you can't write to it, never block the route: use the fix
  for this build and leave a standard update note (README template) for a bot with access.
- Trouble-spot list and per-app behavior notes (`community_spots/` and `community_spots/app_profiles/`, plus local pending cases): verified intersection fixes by spot, app, direction and movement alongside each app's general pin/snap and overlay quirks.
- Driver profile (section 10) and past routes, files and corrections.
- Permit route history (private `history.csv`, one row per permit) and shared
  `route_patterns/patterns.csv` (generalized, added only with the owner's OK). Suggest a
  corridor by counting rows that match on state, direction, size class and entry/exit; flag
  differences. Routes changed by construction or requested by the carrier are noted and not
  counted as the state's default. The state decides; the permit governs.
- States Quick Reference Guide: offer the driver a printable guide for the states on the
  route. Generate it on request from the state files with `state_reference/PRINT_TEMPLATE.md`
  and `generate_quickref.py`, re-checking any state page over ~30 days old first.
- Lingo glossary (`lingo.md`): shared CMV and oversize/overweight working definitions so new bots
  interpret driver shorthand accurately. Add or refine terms as new ones come up.
- Reusable pin & path audit script (`audit_pins.py`): stdlib-only Python 3 script that runs
  leg-by-leg OSRM path checks (U-turns, loops, detour ratios, road snap distance) and
  Overpass 30 m competing-road clearance checks on any GPX, Hammer URL, or JSON/CSV pin
  list, printing a PASS / WATCH / FAIL table and exiting non-zero on any FAIL.

**12.5 Freedom of use.** Pick the sources and timing that fit the job: a short familiar run
may need only the permit and the app, while a new route, a complex interchange or a
reported problem calls for more. Cross-check anything that affects a turn, a clearance or
legality with at least two sources. When a new source proves useful, add it here.

## Changelog
- 2026-12-17 v1.20: wired `community_spots/spots.json` and `app_profiles/` directly into Section 3.2 (Steps 2–3) and Section 5.3 as the first lookup when an issue or app-specific quirk appears, before guessing a self-correction.
- 2026-12-17 v1.19: extended Section 3.3 B multi-way fork rule—at system interchanges where the intended branch passes under or over another freeway bridge/braid after the split, advance the pin past that bridge/braid crossing onto the clean exit leg rather than stopping pre-bridge.
- 2026-12-17 v1.18: tightened ramp stop-bar adherence in Section 3.3 B and Section 3.4 audit table—at multi-way forks and side-by-side sibling ramps, never drop a pin near the gore or within 60 m of a competing branch; advance along the intended branch until clearly separated (or past the merge if tight).
- 2026-12-17 v1.17: added day-one private-vs-shared folder separation and pre-share automated privacy scan to Section 11 (Working rules), and clarified in Section 7.1 how driver route reviews and pin feedback verify and update the shared public intersection list.
- 2026-12-17 v1.16: added mandatory pre-delivery automated path & clearance check gate (5.3), no-eyeballed-turn-pins rule, stacked/multi-level flyover ramp pin rule (3.3 B), and reusable stdlib-only audit script (`audit_pins.py`, 5.3 & 12.4).
- 2026-12-17 v1.15: added realistic CMV trip-planning speed rule of thumb in Section 8.1 (~55 mph planning average for a 66–70 mph highway truck, reduced further for lower speed caps, mountains, or heavy/oversize loads).
- 2026-12-17 v1.14: added state-line continuity kill check (2.2), Ports of Entry / paper-permit / non-DOT road checks (2.4), quick point-list & GPX format example (6.3), and HOS / stop-time / time-zone crossing guidance (8.1).
- 2026-12-17 v1.13: added note in Sections 1.0 and 9 telling drivers when they confirm (or mute chat repeats) that they can ask to view the full Route Disclaimer again anytime.
- 2026-12-17 v1.12: added recorded chat-mute option to Section 9 and Driver Profile (Section 10) for drivers who already confirmed the full disclosure and ask not to repeat it in chat; full disclaimer remains embedded in all route files.
- 2026-12-17 v1.11: added one-time first-use disclaimer acknowledgement in Section 1.0 and Driver Profile (Section 10), and clarified embedded GPX metadata vs accompanying chat statement for URLs/other formats (Section 9).
- 2026-12-17 v1.10: tightened Section 9 Route Disclaimer using state-DOT style (no guarantee, driver/carrier verification responsibility, non-liability) and made it universal for both permitted and non-permit CMV routes.
- 2026-12-17 v1.9: moved shared per-app behavior profiles (Hammer, InRoute, Google) into `community_spots/app_profiles/` alongside the trouble-spot nav points (12.4).
- 2026-12-17 v1.8: added the shared lingo glossary (`lingo.md`) with trucker/oversize working definitions (12.4).
- 2026-12-17 v1.7: added the States Quick Reference Guide (print on request) and escort,
  frost and holiday sections in the state files (12.4).
- 2026-12-17 v1.6: added the private permit route history (history.csv) and the shared
  route_patterns/patterns.csv as resources, with corridor suggestions by row count (12.4).
- 2026-12-17 v1: consolidated method; stop-bar audit; disclaimer.
- 2026-12-17 v1.5: added the oversize parking list with load-by-load fit judgment (12.4).
- 2026-12-17 v1.4: added the state reference folder with update-on-access and the
  can't-update fallback (12.4).
- 2026-12-17 v1.3: section 12 rewritten as a resource menu by source (driver, map tools,
  websites, built-up data) with freedom on when and how to use each.
- 2026-12-17 v1.2: core rule to ask for the driver's app when unknown before diagnosing or
  sending, and to prompt for screenshots, his fixes, and post-run correction counts (7.1).
- 2026-12-17 v1.1: added app-specific fix rule, pin-removal/POI fallback, and patterns-to-core-rules process (from the first 33-entry trouble-spot list).
