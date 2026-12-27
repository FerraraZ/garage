# thermostat
Objects: thermostat_housing (with its stud), thermostat_cover, thermostat_gasket, thermostat_cover_bolts (one flange bolt, one plain nut), coolant_tee, new: thermostat.

## From the manual
- 1999 / 6207: order of parts, one bolt (19-25 N·m) and one nut (20-30 N·m) on a stud. The stud stays in the housing, so it is modeled into thermostat_housing; the nut comes off with thermostat_cover_bolts.
- 6207 gasket: outline traced from the drawing, scaled on the two bolt places, turned 45 degrees as in the car.
- 1999: shape of the thermostat (point to the front, spring and wax element to the rear).

## From photos 0216, 0218, 0224
Cover: round dome, neck that comes in on its upper half, square corner at the bolt, step round the bolt head, ground-off sprue. Housing: square lug at the lower corner for the tee, side boss with a spare hole. Tee: yellow zinc tube out of the side of the lug, branch down. Colours (paint flakes and corrosion left out).

## Estimates
Back of the housing, neck into the head and what holds it there (drawn as a pressed-in neck), water passages, wall thickness, recess, bead of the cover nipple (hidden in the hose), stud and bolt length, M8, details of the thermostat, gasket thickness 0.12.

## Joints
- Hose joints, bolt places and the bore in the head: same place and size, now written as absolute positions because the joints they were measured from moved.
- thermostat_housing.thermostat_gasket, thermostat_cover.thermostat_gasket, thermostat_housing.thermostat_cover: middle moved to halfway between the two bolts, size = the opening (5.5), sinks removed: housing, gasket and cover lie flat on each other.
- thermostat_housing.coolant_tee: moved to the side face of the lug, as in photo 0218.
- thermostat_cover.bolts.1/.2 = seats of nut and bolt; .1 is 1.5 wide, .2 straight to the front.
- New: thermostat_housing.thermostat_cover_bolts.1 (nut on the stud) and .2 (bolt in the housing), thermostat_housing.thermostat, thermostat_cover.thermostat.

## New object for the app
thermostat | Thermostat | Keeps the coolant in the engine until it is warm, then opens the way to the radiator.

## Left
- The neck of the housing is cut away for the camshaft sprocket and the timing backplate, which stand in its way in the model. One small hole in its wall comes from that; it is behind the timing covers.
- The bracket of the air bypass valve covers part of the cover bolt from the front. In the photos the bolt is free. That bracket is not in this group.
