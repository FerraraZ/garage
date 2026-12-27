# washer_tank
Objects: `washer_tank` (tank, cap, washer motor with grommet and plug), `washer_tank_bolt`.

## From the manual
- 4082, except Canada, with ABS: one ear with one bolt, round neck with a snap cap and its tabs, shoulder, waist in the lower body, washer motor upright at a lower corner with the plug on top and the hose below.
- 4085: motor in a pocket of the tank, inlet through a stepped rubber grommet, nipple low on the housing, vertical recesses in the walls.
## From photo 0223
- Size and place of the cap, sunk middle with raised picture and wording, finger tab behind, strap in front; short neck; hump on the passenger's side with the thin tab of the parting seam; rounded shoulder; seam down the front; print "A NC7"; outline of the driver's side.
## Estimates
- Rear, underside, depth and volume; depth and place of the recesses; motor, grommet and plug sizes.
- Wording and picture on the cap: the photo shows raised print that cannot be read.
- The arm between tank and ear (7 cm). The mounting face is on the wall at y 55.4, the brake pipe joint block keeps the tank in front of it.

## Joints
- `body.washer_tank`: same place, plane and direction; no sink. Size is now the round ear (2.0) instead of the zinc strip (1.3 x 0.6). Held by `washer_tank_bolt`.
- New: `body.washer_tank_bolt.1`, `washer_tank.bolt.1`.
- `washer_tank.washer_hose`: unchanged.

## New object
washer_tank_bolt | Washer tank bolt | Holds the washer tank to the body by its ear.

## Left
- The photo shows a whitish plate with a bolt head and a slotted lug beside the tank on the driver's side (photo 1140-1185, 250-315). It may be the real ear of the tank. The model has no body face there, so it is not modeled and the ear stays at the given joint.
- The model's strut bar sits further back than in the photo and hides more of the cap.
- The fluid level seen in the photo is not shown: there is no material for it.
- The motor is part of `washer_tank`, because the hose joint names that part. Its two leads end short: the model has no wire for them.
