# Air cleaner
Objects: `air_box` (cover, lower case, seal line, catches, one piece), `air_box_nut`, `air_box_bolt`, `iat_sensor_1`.

## From the sources
- Manual 6294 step 1: tall chamber at the rear, arm beside the air flow sensor, ribbed low front, ribs on all walls, oval port neck low on the driver's side, front foot with stud and nut, rear foot with bolt (19-22 N m), sensor boss on the driver's side, spring catch on the engine side, tongues on the driver's side.
- Manual 5610: place of intake air temperature sensor No. 1.
- Photo 0223: outline and height of the chamber, sloped front edge, round neck behind the air flow sensor, the two steps of the arm, >PP< mark, loop at the front corner of the joint line, plugged sensor.

## Estimates
Everything below the joint line and the engine side (hidden in the photo), number of ribs, two catches per side, both air flow sensor threads, bolt size M8, exact shape of both feet, inside.

## Forced by neighbours
- Front edge about 1.3 cm further back than in the photo, with a hollow in it: air hose No. 1 runs there.
- Arm about 1.5 cm narrower than in the photo: the fresh-air duct stands beside it.
- The port ends round, not oval: the end of the duct in the model is round. Its rim is lower on one side, where the duct bends back.
- Rear bolt goes sideways into the frame rail. The manual shows it from above, but the body face in joints.txt is the side of the rail.

## Joints
- `body.air_box`: same place, `by` added, marked as a pad.
- `body.air_box.front`: new, front foot on top of the frame rail (manual 6294, nut seen in photo 0223). In the photo the nut is about 3 cm nearer the engine; the flat top of the rail starts further out. The new body needs a flat top at z -24.015 there.
- `body.air_box_nut`, `body.air_box_bolt`: new threads. `air_box.air_box_nut`, `air_box.air_box_bolt`: seats of the heads.
- `air_box.maf_sensor`: `sink` removed, marked as a pad. Flat face exactly in the plane of the joint. Opening 5.96 cm wide centred on the joint, two threaded inserts 0.5 cm wide, 4.2 cm to each side of the centre (x 29.28 and 37.68, z -10.19).
- `air_box.fresh_air_duct`: same place, contact round the end of the duct.
- `air_box.iat_sensor_1`: new.

## New objects
air_box_nut | Air cleaner nut | Holds the front foot of the air cleaner on its stud on the frame rail.
air_box_bolt | Air cleaner bolt | Holds the rear foot of the air cleaner to the frame rail.
iat_sensor_1 | Intake air temperature sensor No. 1 | Measures the temperature of the filtered air in the air cleaner before it reaches the turbocharger.

## Left
- fit.py reports two lines at `air_box.maf_sensor` against the old air flow sensor, which has no flat flange at the joint. Check again with the new one.
- The wires of `iat_sensor_1` are not there; its connector ends without a lead.
