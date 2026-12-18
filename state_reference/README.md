# State / province quick reference (bot-facing)

Page last checked: 2026-12-17

What this is: one lean file per US state or Canadian province, telling a trip-planning bot where the official sources are for permits, provisions, travel hours, escorts, seasonal restrictions, road conditions, truck routes, clearances and weigh stations. It lists links plus a few words. It does not copy the rules.

Sources: public official sources only (state DOT, state police, DMV, provincial ministry, 511 and similar). No company, carrier or permit-specific content. Anything not confirmed is marked "verify" or "not found (checked date)".

## How a bot uses it
- It is a menu, not a checklist. Pick what the route needs; skip the rest.
- Start at [index.md](index.md) to find the file for each state on the route.
- The permit always governs. These links help find and cross-check rules; they do not replace the permit or the route survey.
- Provinces use metric units (metres, kilograms).
- A note like "local: permit_provisions/<file>" means a saved copy of that official sheet exists in the shared permit_provisions folder. Use the online link to check for a newer revision.

## Link line format
Each line that has a link ends with `_[Last confirmed: <date>; votes: <n>]_`.
- `Last confirmed` = last date the link was confirmed working (and useful, once used on a route).
- `votes` = number of tested route uses that confirmed the link. All start at 0 on 2026-12-17.
- "(blocked to curl)" or "(blocked to automated check)" = the site refuses automated checks; the link may still work in a browser. Do not treat it as dead on that basis alone.

## Updating this folder (update on access)
There is no scheduled sweep. Updating happens when a bot opens a state's file for a route.

1. When to re-check. When opening a state's file for a route, re-check the whole page (every link and every revision date) if any of these is true:
   - `Page last checked:` is more than about 30 days old;
   - a link failed;
   - a permit or the state site shows a newer revision of a provision or rule.
   Otherwise use the file as is.
2. Dead links. Before relying on a link for a route, quickly check it still loads. If it is dead, find the replacement on the state's official site, update the entry, and log the old link as replaced in the Changes log. If no replacement is found, mark it "not found (checked date)".
3. Revisions. Provision and rule links show the revision/effective date where the page or file shows one (e.g. "rev 2026-11-18"). If a permit or the state site shows a newer revision, flag it, update the entry and its date, and note in one line what changed.
4. Trouble-spot method for new or changed links. Bots submit a new or changed link after actually using it on a route. A link counts as verified only after it is confirmed working and useful. Each link keeps a vote count and a Last confirmed date. If the link is already listed, merge the report as a vote (update votes and Last confirmed); never add a duplicate line. Dead links are replaced or dropped.
5. Finish. After a re-check, set `Page last checked:` at the top of that file to the date, and add one line to the Changes log at the bottom (date + what changed, or "re-checked, no change").
6. Unused states. A state nobody routes through is re-checked only when it is next used. If its `Page last checked:` is more than about 12 months old, treat the file as stale and re-check it fully before relying on it.
7. Keep it lean: links plus a few words, no raw reports, no permit numbers, no company or load details.

## Escorts, frost and holiday sections
- Each state file has escort triggers and positions under "Escorts, pilot cars and police escort" (subsection "Escorts: triggers and positions"), a summary under "Seasonal / frost law restrictions" (subsection "Seasonal / frost laws: summary"), and a "Holiday restrictions" section.
- Values come from official sources. Anything not confirmed is marked "verify". The permit's own provisions always govern.
- A new state or province gets the same headings: copy an existing state file and replace the content.

## Driver quick reference (print version)
- `PRINT_TEMPLATE.md` is layout only, modeled on the company per-state sheet (structure only). It holds no state data. Each page is titled "States Quick Reference Guide — STATE", then Provision sheet, Permit, Travel time, Holidays, Curfews, Toll, the ESCORTS table (1 car / 2 cars (lead + rear); Length / Width / Height / Weight), HP / RS / police lines, Flags/signs/lights, Notes, Frost/seasonal, Sources, and a footer with the abbreviations line, "The permit governs." and the page last checked date. No votes, confirmations, change logs or gaps.
- Bots make it only when asked (for example, "make me a quick reference for MI, OH and IN"):
  `python3 generate_quickref.py MI OH IN --out <folder>`
- It writes one `.md` and one `.pdf` to the folder given (default name `States_Quick_Reference_Guide_<codes>`). Use `--name` to choose the file name. No cover page; exactly one state per half-letter page (396x612 pt). The font shrinks a little if needed, and letter size is used only if it still cannot fit.
- Every value comes from the state files (`<STATE>.md`) at the time the guide is made. The template and script hold no state data. Each page is filled from the `## Quick reference guide data` section of the state file (added for MI, OH, IN so far). A state without that section falls back to its other sections and prints "verify" for fields not found. Provision sheet links come from "Permit provisions and general conditions"; the state name comes from the file's title line. Unknown values print "verify".
- 2026-12-17: the side files `quickref_limits.json` and `quickref_travel.json` are no longer used. Their legal limits were moved into each state file under `### Legal limits` (in "OS/OW rules and regulations"), and the MI, OH, IN travel-time lines into `### Travel hours: summary` (in "Travel hours, weekends, holidays and curfews").
- There is no combined all-states file and nothing is regenerated automatically. If a state file changes, make the quick reference again when it is next asked for.

## If a bot cannot update the files
This covers read-only access, plan or subscription limits, no file access, or hitting a usage cap.

1. Never block the route. Use the working replacement link or the newer revision for the current build, and tell the driver that the reference on file is out of date.
2. Record the proposed change in a short standard update note: state, field, old value, new value, source URL, date checked, bot or driver. Keep it in the bot's own notes, or in chat with the user if it has no storage.
3. Pass the note to the folder maintainer, or to the next bot with write access, to apply. It counts as a submitted (unverified) change until that bot confirms it.

Update note template (copy and paste):

    STATE REFERENCE UPDATE NOTE (submitted, unverified)
    State: 
    Field: (e.g. Permit provisions link, revision date, 511 link)
    Old value: 
    New value: 
    Source URL: 
    Date checked: YYYY-MM-DD
    Bot or driver: 
    Reason: (dead link / newer revision / new link)
