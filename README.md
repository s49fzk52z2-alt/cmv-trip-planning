# CMV Trip Planning — shared reference data and audit tooling

> **IMPORTANT SAFETY NOTICE & WAIVER OF LIABILITY:** Everything in this repository is a **planning aid only**, provided **"AS IS"** with **no warranty of any kind**. Issued permits, route surveys, DOT/MTO regulations, posted road signs, bridge/weight limits, and real-time road conditions **always govern**. The driver and carrier assume **sole responsibility and all risk** for verifying every route before and during travel; the owner, authors, and contributors accept **zero liability** for any damage, injury, citation, permit violation, delay, or loss. Read the full [DISCLAIMER.md](DISCLAIMER.md) and [LICENSE](LICENSE) before using any file here.

Generic reference data, app notes and a pin-audit script for the **CMV Trip Planning** skill.
The skill plans and checks routes for commercial trucks, both permitted oversize/overweight
loads and regular non-permit trucks. Everything here is public, generic information that any
driver's bot can read.

## Folder map

| Path | What it holds |
|---|---|
| `DISCLAIMER.md` | Full public safety disclosure, assumption of risk, and waiver of liability (read before use). |
| `LICENSE` | MIT License (`AS IS`, no warranty, limitation of liability). |
| `skill_body.md` | The current skill text (method, kill checks, pin order of operations, stop-bar method, disclaimer). |
| `audit_pins.py` | Reusable pin and path audit (Python 3, standard library only). Reads a GPX, a Hammer URL or .txt, or a JSON/CSV pin list. Runs leg-by-leg OSRM checks for U-turns, loops and snap distance, and a 30 m competing-road check. Prints a PASS / WATCH / FAIL table plus each leg's highway route-number chain, and exits non-zero on any FAIL. |
| `DRIVER_SETUP.md` | One-page day-one checklist for a new driver setting up their bot. |
| `state_reference/` | One page per state or province: permit office, provisions, travel hours, escorts, frost laws, 511. Includes `PRINT_TEMPLATE.md` and `generate_quickref.py`. Printable state quick-reference guides are generated **on demand** for the states on a route, not pre-filled for every state. |
| `community_spots/` | Driver-verified trouble spots and fixes, by spot, app, direction and movement (`spots.json`, `spots_summary.md`, `SCHEMA.md`). |
| `community_spots/app_profiles/` | General behavior notes per nav app (Hammer, InRoute, Google Maps). |
| `oversize_parking/` | Public-access oversize parking only (truck stops, travel centers, rest areas), with the largest load confirmed parked there and layout notes. |
| `route_patterns/` | Generalized permitted-route corridors by state, size class and entry/exit, with counts. |
| `lingo.md` | Shared glossary of CMV and oversize/overweight terms. |
| `quickref_samples/` | A sample printable quick-reference guide (MI, OH, IN) showing the on-demand output. |

## Privacy boundary

**Belongs here:** generic methods, public official state information, public parking,
general app behaviors, generalized route patterns, and intersection fixes described only by
public roads and coordinates.

**Stays strictly private on each driver's own computer, never here:**
- company permits, surveys, schematics, reference books and any permit numbers
- company, carrier, customer, project or private yard/site names
- VINs, unit numbers, plate numbers
- a driver's own profile, trip files, chat logs and private permit route history
- raw notes, screenshots or exports from a driver's conversations

Before proposing any addition, check it against this list. If a fact only makes sense with a
company, permit, vehicle or customer attached, it stays private.

## Updates and contributions

- **Review your routes and send feedback.** Bots cannot see directly inside Hammer, InRoute, or
  other nav apps, so a quick 30-second visual check on tight cloverleafs, stacked flyovers, and
  active work zones is part of normal use. When you spot a pull-off or move a pin to make an
  interchange hold cleanly, share the app name, a quick screenshot, and the working coordinates
  (with no permit or company details)—that feedback directly verifies and updates the public
  `community_spots/` intersection list for everyone.
- **Driver-verified votes.** Entries carry `votes_up` / `votes_down` (or `votes`) and
  `last_confirmed`. A fix a driver confirms on the road gets a vote up and a new
  `last_confirmed` date. A fix that fails gets a vote down. Submitted entries stay
  unverified until confirmed.
- **State files update on access.** Re-check a state page when it is more than about 30 days
  old, a link fails, or a permit shows a newer revision. Log the change in that page's
  Changes line. Quick-reference guides are built on request from those pages.
- **Route patterns** are added or changed only with the repository owner's OK. The permit
  always governs.
- **Review gate.** Proposed changes come in as pull requests or notes and are reviewed by the
  owner before merging, including a privacy check against the boundary above.

## Route disclaimer

> DISCLAIMER: This route is a planning aid only, with no warranty or guarantee of accuracy,
> legal truck access, clearances, or current road conditions. The driver and carrier assume
> sole responsibility for verifying all generated work against posted road signs, bridge and
> weight limits, applicable laws, and any issued permit(s) before traveling. Where a permit
> applies, the permit governs. The driver and carrier assume all liability; neither this bot,
> its authors, nor any tool provider is liable for any route deviation, violation, fine, or
> damage arising from its use.

Data here can be out of date. Always verify against official sources, posted signs and the
issued permit.
