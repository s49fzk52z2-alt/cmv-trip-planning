# InRoute — program behavior profile
Record general, articulable program behaviors only (no location-specific logs).
## Files
- Route GPX (rtept shaping points) + separate POI GPX as markers; meet POIs, not pins.
## Pin / snap behaviors
- Snaps a shaping point to the nearest road segment with no direction awareness.
- A pin on or near a node shared with a side street can route the line through that side street.
- A pin placed past a turn or mid-ramp near a lot or service road can route a loop through the lot and adjacent local road.
- A pin off pavement holds only if one road is clearly nearest; place pins on the travel lane.
- Default: stop bar on the approach before the turn; hold pin just past ramp merges.
## Digital overlay behaviors
- Overlay can create unresolvable cases at interchanges where the route crosses an intersection from an off-ramp directly to an on-ramp.
- On a long interstate gap, InRoute may leave the interstate for a parallel state or city route through towns, then rejoin later. Add a mainline hold pin on the interstate (on pavement, 30–60 m clear of ramps and other roads, not at an interchange) where such a parallel route exists.
- (add more as identified)

## Ramp/interchange pins (user-confirmed 11/28/2026)
- For an interchange move (interstate-to-interstate or highway ramp), the stop-bar-method pin goes ON THE RAMP just after the diverge, where the driver is committed to the new road and clear of other roads. Do not put it on the downstream mainline past the merge. A downstream mainline pin leaves InRoute free to choose its own path; a ramp pin locks in the move.

## Pin review lessons (user, 11/28/2026)
- Always start with a stop-bar pin at every turn (the route's foundation); the step 2 accuracy check catches deviations, and extra hold pins are added only when a check finds a problem.
- Ramp/turn pins stay tight to the stop bar on the ramp; avoid drift past it.
- State-line pins go right at the state line.
- Permit reference pins: where permit directions list a split/continuation with no actual turn (route continues straight), the pin marks that permit line, not route cohesion; place it right at the split, no drift.
