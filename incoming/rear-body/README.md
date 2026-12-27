# Rear body and floor (file keys `rear_floor`, `rear_trunk`)
Bare body from y 80 to the tail: cabin floor, floor rails, sills, door pillars with belt towers, bulkhead, soft top well, rear frame rails, trunk floor, wheelhouses with shock towers, rear end panel, lower corners, trunk opening frame. 21 objects, about 277,000 triangles, 1.68 and 1.12 MB before base64.
Made for the final places: rear wheel center y 244.2, z -45.3, second body with the floor at z -54.75.

## Merge
- `rear_floor.glb.txt`, `rear_trunk.glb.txt` to model/, `parts.js`, `details.js` (21 ids), `anchors.json`.
- data/areas.js: `rear_floor: { name: 'rear body', area: 'cabin', model: 'model/rear_floor.glb.txt' }`, `rear_trunk: { name: 'trunk', area: 'trunk', model: 'model/rear_trunk.glb.txt' }`.
- data/outer.js: none needed. Useful for See-through: 'trunkFloor', 'rearFloor', 'rearBulkhead', 'softTopWell', 'softTopWellR', 'trunkFrame', 'rearPanel'.
- Together with: exterior, chassis, second body, doors, wiring, windbreaker at (0, -1.9, +0.7) from its first place.
- These stand-ins go: `speaker_deck`, `lock_pillar`, `lock_trunk_panel`, `lock_trunk_lid`, the part of `dash_tunnel` that doubles the tunnel.

## Places
`cabin_points.json`: every place where other parts mount, final car coordinates. `anchors.json`: welds inside the body and to its neighbors, both sides written out. The joints of parts that mount here stay in the files of those parts, with these object names as `a`.
Scripts: `scripts/` (`rear_if.py` = all shared places and seams, taken from the neighbors' anchors; `place.py` = moves the finished meshes from the build frame, rear axle y 242.3, to the final places).

## Checks (model-src/check_all.sh --add, with the new exterior and chassis files)
- 53 of 54 welds pass. The one that fails is `rear_floor.body` at y 80: the front body in model-src is still the first one, 5 cm higher.
- Every sheet is one connected piece. Deepest overlap between two of these parts: trunk_floor and rear_corner .20 at (66, 297, -33), hidden; others .15 or less.
- sill and rear_fender are listed with .31 at (73.2, 141.8, -53.9). The section drawn there shows them touching, not cutting.
- Seam with the second body at y 80: checked by the body thread against second/body.blend, meets within .1, nothing deeper than .12.
- Not checked: the seats, the new wiring, battery and pipes against these sheets.

## Known misfits
- Sill seam at y 84: the front pillar's foot is wider at the top outer corner (x 75.55, here 74.5) and its step is .55 higher. Covered by the fender. Section here: `scripts/sill_y84.json`.
- rear_frame_rail and rear_end_panel stand .05 apart; the trunk floor's flange joins them.

## Estimates
Places come from anchors, the scan, Mazda's underbody chart and the manual. Estimated: pressed beads, drain holes, plugs, spot welds, sheet thickness, sections of rails and sills, shape of the soft top well and belt towers. Shapes follow the manual's drawings Z5U914WA4 (trunk), Z5U0910WA1 (rear end), and the sheets for belts, seats and battery. Counts read off drawings carry "check".

## Changes after the handover
- 2026-12-26, 10:00 UTC, for the new gearbox and the parking brake lever: shift lever opening radius 4.8 at (0, 123.5); lever threads at y 152 and 159, cable hole at y 164.5; new thread for the brake pipe clip in floor_rail_right and hole for the evap chamber's pin in rear_bulkhead. Checked against incoming/chassis/x_gearbox_new.blend: nothing touches, nearest .73. Changed files: x_rear_floor.blend, rear_floor.glb.txt, cabin_points.json.
- 2026-12-26, 10:20 UTC, for the rear wiring: hole of radius 1.2 along x at (55.6, 204.6, -18.5) through rear_bulkhead and rear_quarter_inner_left. Checked with incoming/wiring/new-parts/x_wiring_parts.blend: only connector X-07 touches the body, in its own hole. Same three files changed.
- 2026-12-26, 10:22 UTC, for the tail lamps and the antenna (incoming/exterior of 10:19 UTC): in rear_end_panel three round holes of 4.5 for the lamp sockets and an opening for the connector on both sides, and on the driver's side a way for the antenna's lead through roof and back wall of the lamp pocket. Sockets, connector and antenna no longer touch the panel. Changed files: x_rear_trunk.blend, rear_trunk.glb.txt.
- The rerouted fuel filler pipe (incoming/chassis, 10:23 UTC) clears all sheets; no change to the body was needed.
- 2026-12-26, 11:30 UTC: folder next/ holds the version for the update with seats, belts and trim (moved wiring holes). Batch 2 keeps the files here.
