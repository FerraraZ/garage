# Second pass: the structure moves to the scan
cm, x driver's side, y rearward, z up. Starts when the first merge is live. The engine and gearbox do NOT move: the scan was aligned to them. Numbers marked (fixed) are measured; (plan) can still change while the shapes are made, this file is then updated.

## One rule for everything under the car
Crossmember with its ears, steering gear, stabilizer pads, rail holes, undertray and wheels move together by **(0, -3.8, 0)** (plan). Reasons: the exterior thread's wheel center is y 15.8 instead of 19.6; the strut tower in the scan is y 20.7 instead of 24.4; and the undertray sat about 5 cm too far from the bumper tabs. Tried on the bay: nothing on the engine is in the way. It can't also go up by the 1.3 that the wheel center does, the steering gear would touch the belts: so only the wheels and knuckles change height (z -44.7), the arms take it up.

| | today | second pass |
|---|---|---|
| Lower arm ears (|x| 36.0, z -58.5) | y 17.1 / 51.1 | 13.3 / 47.3 |
| Upper arm ears (|x| 35.5, z -42.5) | y 11.6 / 33.6 | 7.8 / 29.8 |
| Steering gear axis (z -55.4) | y 0 | -3.8 |
| Tie rod start | (47.5, -0.94, -55.15) | (47.5, -4.74, -55.15) |
| Stabilizer pad (|x| 37.9, z -42.8) | y -8.4 | -12.2 |
| Crossmember studs (|x| 40.6) | y 18.8 / 26.5 | 15.0 / 22.7 |
| Crossmember rear bolts (|x| 30) | y 50.7, 63.9, 70.0 | 46.9, 60.1, 66.2 |
| Undertray bolts: rear, side, corner stud | y 5.4; -12.8, -26.5; -42.0 | 1.6; -16.6, -30.3; -45.8 |
| Engine mount seats (|x| 27, z -53.02) | y 22.4 | stay, the engine does not move |
| Bumper beam bolts on the rails | y -51.73 | stay (exterior's measured place) |

## Bay (from incoming/parts/scan_places.json, `_faces`)
| | today | second pass |
|---|---|---|
| Strut tower middle | |x| 54.0, y 24.4 | |x| 49.0, y 20.7 (fixed) |
| Tower top, sheet | z -16.5 | -13.6 (plan) |
| Strut studs from the tower middle | oblique | (45.0 / 42.75, 23.7) and (44.6 / 42.7, 17.8) are the BAR's nuts in the scan; shock studs stay as in the chassis file |
| Rail top, bay floor beside it | z -27.5 | -24.6 (fixed on the passenger's side) |
| Rail underside | z -37 | stays |
| Inner fender upper edge | z -10.5 to -6 | the scan's table: -2.4 (y -14) to 3.0 (y 46) |
| Firewall front / rear face | y 55.4 / 57.4 | 52.0 / 54.0 (plan, scan is fair there) |
| Cowl lip | none | y 50.8 to 54, z 6.7 middle, 5.6 at |x| 30, about 4 at |x| 55 |
| Upper radiator support, top | z -15.8 | the scan's table: -12.2 (y -33) to -15.0 (y -41) |
| Radiator mount studs | z -13.8 | (-31.2, -36.1) and (29.2, -35.9) (fixed) |

Around the brake booster the scan shows the wall at y 56.4: a dished field, front face there y 56.4 (plan).

## Cabin side
Floor at y 80: the scan is about 5 cm lower. Mazda's chart agrees (floor rail z -64.6, model -60). Plan: floor top -53.6 (today -48.6), rails under it -65 to -55. Toe board: wall down to z -36.9, then the slope of manual page 5429. The gearbox tunnel stays.
Front door pillar: hinge face y 74.1, hinges and door check as in incoming/power-windows.

## New mounts
Headlamps: incoming/parts/headlamps, four faces. Hood hinges (z 0), hood stops, front fender top bolts, cowl grille, wipers, windshield foot: incoming/exterior/anchors.json. Where a face of the scan and one of these joints differ, the scan's table wins for the sheet and I tell the owner.

## Order
1. First merge live. 2. Body outline and shapes (this thread). 3. Parts, chassis, undertray and pedals move to it, each in its own folder. 4. Checked together, one merge.

## Agreed (26 Dec, 08:25 UTC)
- Radiator support top follows the nuts of the radiator mounts; the brackets carry the 3.2 to 3.8 cm step up to the rubbers.
- Booster field in the firewall: front face y 56.4, centered at x 41.9, z -12.4, outline is an estimate.
- Headlamp faces: inner (±30.6, -42.0, -15.2), outer (±58.9, -18.4, -7.3); in front of y -20.8 the panel edge stays under the sloping arm (headlamps README).
- Clutch release fork ends at y 55.7 and the gearbox stays: the toe board needs a pocket there.
- Undertray moves with it, its thread makes the openings for air_pipe_4 and air_pipe_5 and new points for ps_cooler_pipe.
- Spring room, both sides: radius 5.8 round the line (55.6, 18.2, -53.1) to (49.0, 20.7, -13.6) from z -31 up to the tower sheet, radius 3 below. The rail's outer face gets a pocket there (y 13 to 26, |x| about 45.3 at z -27.5, 44.8 at z -24.6), the fender wall too. Air box and oil separator have to clear the same line.
- Shock: 2 cm longer, leans 9 degrees inward; spring 1 cm thinner, lower end 1 cm further out (chassis thread).
- Brake hose plate (55.6, 33.7, -30.5), hole radius 0.63; ABS cable tab (52.7, 30.5, -28.5), hole radius 0.34 (plan, same heights as today).

## Anchors first (the owner's rule, 26 Dec)
The move happens in the joints, not in the meshes: this thread changes the joints in anchors.json, shapes are then built from them. Every new mount (headlamps, hood hinges, fender bolts, door pillar, sill, floor seam) gets its joint with `by` before it gets a shape. No position is typed into a part script that a joint already gives.

## Pedal side, settled (08:26 UTC, replaces the -36.9 above)
- Clutch master cylinder axis z -12.2 (scan table: +2.2), x 57.4; flange on the front face y 52.0.
- Wall down to z -34.7 (22.5 below that axis, manual page 5429), then slope (0, .517, -.856) to the floor top at z -53.6, which it meets at about y 65.4. The release fork is then clear without a pocket.
- Booster field: front face y 56.4, rear face y 58.4, flat on the cabin side at least 10 wide and 12 high, centered at x 41.9, z -12.4.

## Seam at y 80 (08:32 UTC)
Floor and rails there drop by exactly 5.0 as a whole: beads -48.6 to -53.6, the flat -49.75 to -54.75, rails to -65 / -55. Rear pillar and the whole sill from y 80 back: rear body thread. Front pillar with its foot to y 80 in the same section (their sill_left, final one to come): this thread.


## Final (08:50 UTC). Joints and outline are in `second/` and win over every number above
Wheels: front y 17.7, rear y 244.2, z -45.3. Crossmember, steering gear, stabilizer pads and undertray stay at -3.8 as in the table. Shock (55.6, 20.1, -53.7) to (49.0, 20.7, -13.6). Hose plate y 35.6, ABS tab y 32.4. Cowl is a part of its own, `cowl`.
