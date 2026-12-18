# Oversize-load parking list: schema (draft 12/17/2026, not published)

Modeled on community_spots/SCHEMA.md. One entry = one public-access parking location, for one direction where the site is one-directional (rest areas usually are; a rest area with separate EB and WB lots gets one entry per side).

## Scope
- Include only public-access places: truck stops, travel centers, rest areas, service plazas, public or bookable truck parking.
- Exclude private lots: job sites, terminals, carrier yards, shops, customer or wind-farm sites, laydown yards, pads. Also leave out highway shoulders, ramps and weigh-station staging areas: they are not parking facilities.
- Never present a private lot to a driver.

## Fields (parking.json, entries[])
| Field | Meaning |
|---|---|
| id | P001, P002 ... |
| name, brand, address | Facility name, chain/brand, street address if known (null if not) |
| lat, lon | Lot location (null if not recorded) |
| state | Two-letter state |
| route, exit | Highway/road and exit or mile marker |
| directions_served | NB/SB/EB/WB only, both, or unknown; which side of the road the lot is on when known |
| type | truck stop / travel plaza / rest area / service area / public truck parking |
| confirmed_max | The largest load that actually parked there: length_ft, width_ft, height_ft, axles, state (loaded/empty), load (generic description), date. All null when no park is confirmed. |
| confirmed_by | Each confirmed park (same keys), kept compact, one per distinct load size |
| layout | oversize_fits (where long loads fit: back row, fuel-island side, perimeter, lot edge), entry, exit, tight_turns, surface, reservation_or_paid, eyeball_on_arrival |
| status | verified = a driver actually parked there with a recorded size. submitted = planned, suggested or researched, not confirmed by a park. |
| votes_up / votes_down | up = a later park or driver report confirmed it usable for that size; down = a driver found it unusable (a full lot is not a down vote; a layout or access problem is) |
| last_confirmed | Date of the last actual park or driver confirmation; null if never confirmed |
| source_note | Driver report or bot research, in one line. Never permit contents. |
| public_access | Always true; an entry that turns out private is removed, not flagged |
| needs_driver_review | Optional: an open question for the driver |

## Matching: judged load by load (driver correction 12/17/2026)
The confirmed dimensions are evidence for the bot's judgment, not an automatic pass/fail. Do not output a mechanical "fits (confirmed)".

For each candidate spot and the current load, the bot compares the load's own length, width, height and configuration (steerable dolly or jeep, rear overhang, turning needs, empty vs loaded, axle count) with the spot's confirmed_max and its layout, entry and exit notes, then gives one reasoned call:

| Call | When |
|---|---|
| likely fits, confirmed for a similar or larger load | The spot is verified for a load at least as large in every dimension and similar in configuration, and nothing in the layout notes conflicts with this load. |
| uncertain, smaller loads only, check layout | The spot is confirmed only for smaller loads, or only submitted (no confirmed park), or a larger confirmed load had a different configuration (for example steerable vs fixed), or layout/entry notes raise a doubt. |
| not suitable | Layout, entry/exit, access or closure notes show this load cannot use it (for example angled stalls too short with no perimeter room, access closed, too tight to enter or leave without backing when backing is not possible). |

Each call carries a short reason (which dimension or layout point decided it) and anything the driver should eyeball on arrival (stall length, perimeter room, canopy or wires against the pole height, exit path, crowding).

Dimension comparison is only the first filter:
- A spot confirmed for a larger load can still be "uncertain" if the entry/exit notes matter for this configuration.
- A spot confirmed only for a smaller load is never called "likely fits" on size alone.
- A submitted spot with no confirmed dimensions is "uncertain" at best.
- Height: compare against the pole height when the driver runs a high pole, and check canopy/wire notes.

## Privacy
Shared with other users. No company or carrier names, permit numbers, unit or plate numbers, VINs, or permit/survey contents. Generic load descriptions only (e.g. "wind tower section, loaded").

## Changelog
- 2026-12-17: seeded from one driver's trip history. Matching rule set to a load-by-load reasoned call instead of an automatic "fits" verdict (driver correction, 12/17/2026).
