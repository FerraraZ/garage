# Mass air flow sensor
Objects: `maf_sensor` (tube, flange, electronics case with lid, plugged connector, honeycomb, sensing element, one piece), `maf_sensor_bolts` (two flange screws).

## From the sources
- Manual 6294 step 1: tube with the flat case on top, connector on the engine side, ribs along the tube, two screws from the front into the air cleaner (7.8-10.8 N m).
- Manual 5610: the case lies on top of the tube, connector towards the engine.
- Manual 5694 holds only test values, nothing about the shape.
- Photo 0223: outline, turn and height of the lid, rounded corners, raised top with a step round it, two lines of the lid joint on the front edge, catches on the sides, blue dot, faint moulded warning triangle with a word above it.

## Estimates
Word on the lid (not readable in the photo, taken as CAUTION), flange outline (follows the seat on the air cleaner), number of ribs and catches, honeycomb, sensing element, five wires, shape of the plug, screw size, inside of the tube.

## Forced by neighbours
- Case 6.1 cm deep instead of about 6.6 in the photo, and turned 6 degrees instead of about 8: the round seat of the air cleaner stands right behind it.
- The driver's side of the flange is cut back at a slant: the wall of the air cleaner's arm stands 0.1 cm beside it. The metal sleeve of that screw lies almost at the edge, and the screw head is 0.07 cm from that wall. A real socket would not fit there; moving the arm of the air cleaner outwards would cure it. Both heads are smaller than usual for that reason.
- The tube bends slightly between flange and neck: the direction of air hose No. 1 is fixed.

## Joints
- `air_box.maf_sensor`: same place, `sink` gone, flat face on flat face, `by` the screws.
- `maf_sensor.bolts.1`, `.2`: new, threads in the inserts of the air cleaner. `maf_sensor.bolts.1.seat`, `.2.seat`: new, seats of the heads.
- `maf_sensor.air_hose_1`: unchanged, the neck sits 1.9 cm deep in the hose.

## New objects
maf_sensor_bolts | Mass air flow sensor screws | Two screws that hold the mass air flow sensor to the air cleaner.

## Left
- The plug ends without a lead: the model has no wires to this sensor.
- `beside.jpg` shows the old air cleaner, `car.jpg` the new one.
- fit.py for air_box still compares with the old sensor until this group is accepted.
