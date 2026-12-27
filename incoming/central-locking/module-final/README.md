# New door and final lock module
Moved to the doors of power-windows version 5 (1.9 cm rearward, `door_fit.py shift`): don't run it on these files again. The lock module is on the nut at (50.3, 57.4, -16.7). `underDash` and `fuseBox` look at the dash, not the door, so they keep their place.

- Merge together with the new door (power-windows version 5), the pedals and the wiring built for this module place.
- Use these files instead of `power-windows/with-new-door/locks/`, which was made from an older lock model without the wire colors.
- `anchors.json`: every joint says what holds it (`by`). The handle cables and the handle rod are joined to the levers they hook into.
- Checked with `joints.py` beside the live files: same results as now, and the three lever joints that failed there pass.
- `../x_locks_door.py` still builds the old door place. Run `door_fit.py blend` and `joints` once on what it makes.

- For the second version of the car (firewall 3.4 forward, clutch pedal 2.2 up) the module gets a new place, nut at about (49.6, 55, -14.5), held by `body`. Not in these files.
