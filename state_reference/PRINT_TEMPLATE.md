# PRINT_TEMPLATE.md - States Quick Reference Guide (print version)

Layout follows the per-state pages of the driver's company quick-reference sheet (structure only).
`generate_quickref.py` fills it from the state files, one state per page, only when asked.

Page title: **States Quick Reference Guide — <STATE>**
Page size: half letter (396 x 612 pt), same as the model.

Order on each page:
1. Header: States Quick Reference Guide — STATE NAME (CODE)
2. Provision sheet
3. Permit (type, validity, permit office)
4. Travel time (by size bands)
5. Holidays
6. Curfews
7. Toll
8. ESCORTS table: columns "1 car" and "2 cars (lead + rear)"; rows Length / Width / Height / Weight
9. Indented lines: HP, RS, police, 2nd car
10. Flags/signs/lights
11. Notes (speed, wind, scales)
12. Frost/seasonal (one or two lines)
13. Sources (short)
14. Footer: abbreviations line, then "The permit governs." and the last-checked date

Data source: the "## Quick reference guide data" section of each state file. If a state has none yet,
the generator builds what it can from the other sections and prints "verify" for the rest.

Rules:
- Public, generic information only. No permit numbers, company names, units or plates.
- Never copy "book (old)" values.
- Unknown value: print "verify".
- Exactly one state per page; no cover page.

---

# States Quick Reference Guide — {NAME} ({CODE})

**Provision sheet:** {PROVISION}

**Permit:** {PERMIT}

**Travel time:** {TRAVEL}

**Holidays:** {HOLIDAYS}

**Curfews:** {CURFEWS}

**Toll:** {TOLL}

| ESCORTS | 1 car | 2 cars (lead + rear) |
|---|---|---|
{ESCORT_ROWS}

{ESCORT_NOTES}

**Flags/signs/lights:** {FLAGS}

**Notes:** {NOTES}

**Frost/seasonal:** {FROST}

**Sources:** {SOURCES}

---
Abbrev: L = length, W = width, H = height, HP = height pole, RS = route survey, SP = state police/patrol, ½SR–½SS = ½ hr before sunrise to ½ hr after sunset, M–F = Mon–Fri.

**The permit governs.** Page last checked: {LAST_CHECKED}
