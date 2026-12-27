# Wiring for the car with seats, belts and trim
Ready to go live. Replaces the wiring of 10:54 UTC, together with the files under "Goes in with".
Final car coordinates, 94 objects, 279 joints, 2.69 MB packed. `parts.js` and `details.js` are the same as in the live app.

## Steps
1. `wiring.glb.txt` to `model/`.
2. `anchors.json` and `x_wiring.blend` to `model-src/jobs/wiring/`, then `regen_joins.sh`.

## What moved
- Rear part of the cabin harness: flat under the scuff plate, up behind the quarter trim, outside the side wall, back in below the belt retractor. Connector X-07 sits on the outer face of the side wall.
- X-06 is 5.2 further forward and 2 higher, the interior fuse box 0.7 further forward, both clear of the front seaming welts.
- No clips on the sill any more: there is no height for them under the scuff plate.
- Under the package shelf the harness now runs at z -17.2, between the shelf and the fuel tank. The live version lies in the top of the tank.

## Goes in with
All at once, because the harness passes through holes that only the new sheets have:
- `incoming/rear-body/next/` (four holes)
- `incoming/body/with-cabin/` (front pillars)
- `incoming/cabin/` of 11:41 UTC or later (lane under the scuff plate, opening for the interior fuse box)
- `incoming/chassis/x_rear_underside.blend` and `rear_underside.glb.txt` of 11:55 UTC or later (a tank hose moved out of the way of the windbreaker plug)

## Small touches that stay
- Tape of the harness on the tank's pump plate .1, scuff plate .04, kick panel .10, quarter trim .10.
- The carpet lies over the console ground (-6.9, 78, -38.8) and three harness clips on the tunnel, up to .39: nothing to see from outside.

## Tests
- `tests/whole-car.py`: every wiring part except the ones in the doors against all 1300 parts of the live car, with the new sheets and trim in place of the old ones. What touches is listed above, the rest are the wiring's own mounting places and plugs.
- attach.py: no wiring part floats. joints.py: 35 of 35, and one cut of .12 at a taped splice, on purpose, as before.
- 51 of 51 wires as in the manual. Pedals pressed and the lock module's way out: nothing touches.
- On a copy of `next/` of 11:41 UTC with the new wiring, trim and rear floor files: check-data all right, soundRear, mirrorMotors and windowPower clicked through. The new front pillars and `regen_joins.sh` were not part of that copy.
