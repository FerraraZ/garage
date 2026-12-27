# Central locking
Job id `centralLocking`, file key `locks`, starts with checks. Tree and which answers reach each end: `tree.md`.

## In numbers
- 48 checks, 33 causes with a fix, 6 ends with advice, 3 "works normally". 713 paths without after-fix loops, longest 17. 31 procedures used, 29 of them here, the rest shared.
- Model: 60 objects (20 on the driver's door, 19 of them mirrored as `_r`; the key switch and its plug have a mesh of their own there, for the violet wire, 21 trunk and module), 1.27 MB packed, 74 joints.
- Door parts, views and motions are written once for the driver's side. Checks and causes exist once per door, made by `door()` in `checks.js` (`_d` driver's, `_p` passenger's), each with `side`.

## Build
`python3 model/x_locks_door.py`, `x_locks_trunk.py`, `x_locks.py`, then `export_area.py -- locks`. Checks: `check_all.sh` in model-src. Joints: `anchors.json` (the two `anchors_locks_*` files are what the scripts read, in `spec/`).

## Tested
- All joints between the lock parts close, and parts without a joint don’t touch. Joints to the body and `pedal_firewall` can only be measured after the merge.
- Against the finished door (`power-windows/x_door.blend`): the lock parts touch it only at their seats, clip holes, cable eyes and the holes for the switch wires. One clip head presses on the door screen. The glass clears every part over its whole travel (closest 1.4 cm). The lock comes out through the rear opening of the inner panel.
- `check-data.mjs`: all right. A picture of every check and every step once per procedure, with the finished door: `checks_pictures/`. The steps that belong to the door job are stand-ins in them.
- With dash and wiring: `checks_pictures/with_dash.jpg`. The module comes out clear of the wiring.
- Not tested: pedals next to the module, rods and cables while they move.

## Fastener counts
| Part | Count | From |
|---|---|---|
| Latch screws | 3 per door | manual draws one; 3 tagged "Check on car" |
| Cable bracket nut | 1 | manual |
| Striker screws | 2 | manual |
| Trunk lock bolts | 2 | manual |
| Trunk key cylinder bolts | 2 | manual |
| Trunk striker bolts, trunk trim fasteners | 2, 4 as modeled | estimate |
| Module bracket bolt | 1 | estimate |

## Estimates
All sizes, the latch screw positions, the lock switch position in the pull handle, its plug on the back of the trim, the module bracket, the trunk lid and panel (plain pieces), fuse positions, connector locations X-10 and X-11, socket and driver sizes.

## Where the manual disagrees
- D.LOCK fuse: 10 A in the wiring diagrams, 30 A in one terminal table. The job says 10 A.
- The manual disconnects the battery before the trim comes off. The checks need power with the trim off, so here the battery is disconnected after the checks.
- The BTN 2 fuse is said to feed D.LOCK in the diagrams. No rating is given in the text.
