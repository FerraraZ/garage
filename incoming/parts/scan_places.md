# Where things really stand (scan) against the model

cm, x driver side, y rearward, z up. Shift = scan minus model; add it to the model part. "Model" is accepted/ on base/live.blend. Numbers for machines: scan_places.json.

## The 10 largest differences
| Part | dx | dy | dz | length | confidence |
|---|---|---|---|---|---|
| fuse_box | +7.3 | -10.8 | +7.9 | 15.2 | good |
| abs_unit | +4.4 | -9.5 | +6.0 | 12.1 | good |
| washer_tank | -3.9 | -9.0 | +6.8 | 11.9 | fair |
| duct_bracket | -4.8 | -4.0 | +7.8 | 10.0 | fair |
| coolant_reservoir | +5.1 | -4.9 | +6.8 | 9.8 | fair |
| brakes | -6.4 | -5.8 | +4.2 | 9.6 | fair |
| valve_bracket | +5.0 | -5.0 | +5.0 | 8.7 | fair |
| clutch_master_cylinder | -6.1 | -5.1 | +2.2 | 8.2 | fair |
| power_steering_reservoir | -3.4 | -0.9 | +6.8 | 7.7 | fair |
| purge_canister | +2.5 | -1.6 | +6.8 | 7.4 | fair |

## How sure
- Second witness: the camera of photo 0223 was solved again from 37 scan points alone (photo_check.py). Median miss 0.3 cm, 90 % under 0.9 cm, from fuse box to radiator and to both cylinders on the driver side. The same solve with the model points misses by 1.1 (90 %: 2.4). So the scan is right and the model is stretched, also where the old camera solve agreed with it.
- Letting the photo stretch the scan gives y x 0.996, z x 1.041: no error in y worth mentioning; heights in the scan may be up to 4 % too small (0.4 cm on 10).
- Pattern: parts in the model stand too far out and too far back, are 4 to 8 too low, and most are 8 to 15 % too big.
- rz is 0 everywhere: no part needs a turn as a whole; exceptions are in the notes (igniter, oil separator, strut bar ends).
- confidence: good = 3 or more points agree on ONE rigid shift within 1 cm (radiator: after making it 5 to 8 % narrower). "fair" with "photo agrees" means: the scan place of each point is sure to about 1 cm, but the model part has another size or shape, so no single shift fits all of it. Then place by the scan points, not by dx, dy, dz.
- spread = largest miss of one point from the shift, over x, y, z. Where it is large the part has another size or shape; see the note.

## All parts
| Part | dx | dy | dz | spread | within 1 cm | confidence | photo agrees | follows |
|---|---|---|---|---|---|---|---|---|
| maf_sensor | -2.5 | -2.1 | +4.2 | 0.9 | 5 of 5 | good | yes |  |
| air_box | -4.5 | -3.2 | +4.3 | 1.7 | 2 of 3 | fair | yes |  |
| brakes | -6.4 | -5.8 | +4.2 | 0.8 | 3 of 3 | fair | yes |  |
| clutch_master_cylinder | -6.1 | -5.1 | +2.2 | 1.0 | 2 of 2 | fair | yes |  |
| abs_unit | +4.4 | -9.5 | +6.0 | 1.9 | 5 of 7 | good | yes |  |
| fuse_box | +7.3 | -10.8 | +7.9 | 0.8 | 5 of 5 | good | yes |  |
| coolant_reservoir | +5.1 | -4.9 | +6.8 | 3.2 | 2 of 6 | fair | yes |  |
| power_steering_reservoir | -3.4 | -0.9 | +6.8 | 0.0 | 1 of 1 | fair | yes |  |
| xenon | -2.6 | +0.1 | -1.4 | 1.5 | 5 of 9 | good | yes |  |
| valve_bracket | +5.0 | -5.0 | +5.0 | 1.7 | 2 of 3 | fair | yes |  |
| radiator_cap | +2.0 | -0.9 | +7.0 | 0.0 | 1 of 1 | fair | yes | radiator |
| radiator | +0.7 | -0.2 | +6.3 | 3.3 | 9 of 11 | good | yes |  |
| radiator_mounts.passenger | +2.2 | -0.6 | +4.2 | 1.8 | 0 of 2 | fair | yes |  |
| radiator_mounts.driver | -0.3 | +0.5 | +3.5 | 2.1 | 0 of 2 | fair | yes |  |
| cooling_fans | +0.4 | -0.7 | +7.2 | 0.5 | 2 of 2 | fair |  | radiator |
| duct_bracket | -4.8 | -4.0 | +7.8 | 2.6 | 1 of 3 | fair | yes |  |
| strut_bar.passenger_end | +4.2 | -3.7 | +2.3 | 1.8 | 1 of 3 | fair | yes |  |
| strut_bar.driver_end | -4.9 | -4.3 | +1.9 | 1.7 | 0 of 2 | fair | yes |  |
| strut_bar.middle | +0.0 | -3.1 | +0.8 | 1.5 | 1 of 3 | fair |  |  |
| fresh_air_duct | -3.5 | -0.2 | -1.0 | 2.8 | 2 of 6 | fair | yes |  |
| air_pipe_3 | -3.8 | -0.5 | +3.9 | 1.8 | 2 of 4 | fair | yes |  |
| washer_tank | -3.9 | -9.0 | +6.8 | 1.3 | 0 of 2 | fair | yes |  |
| purge_canister | +2.5 | -1.6 | +6.8 | 0.4 | 3 of 3 | fair |  |  |
| front_bracket | +1.9 | +1.0 | -2.1 | 1.8 | 0 of 2 | fair | yes |  |
| oil_separator | +6.0 | -2.5 | +2.6 | 8.1 | 1 of 3 | fair |  | strut_bar.passenger_end |
| ac_condenser | - | - | - | - | - | not visible |  | radiator |
| charge_air_cooler | - | - | - | - | - | not visible |  | radiator |
| front_crossmember | - | - | - | - | - | not visible |  | radiator |
| ac_joint_bracket | - | - | - | - | - | not visible |  | coolant_reservoir |
| brake_pipe_joint | - | - | - | - | - | not visible |  | brakes |
| pulsation_damper | - | - | - | - | - | not visible |  | purge_canister |
| air_pipe_4 | - | - | - | - | - | not visible |  | air_pipe_3 |
| air_hose_5 | - | - | - | - | - | not visible |  | air_pipe_3 |

## Notes and points

### maf_sensor
Sits in the air box; moves 2 cm less than the lid because the model box is too long and too wide.

| Point | model | scan | difference |
|---|---|---|---|
| blue dot on MAF cover | 35.1, 1.1, -5.7 | 32.6, -1.9, -1.4 | -2.5, -3.0, +4.3 |
| MAF cover rear corner, passenger side | 30.1, 3.9, -5.7 | 27.8, 2.5, -1.6 | -2.3, -1.4, +4.1 |
| MAF cover rear corner, driver side | 37.6, 3.4, -5.9 | 34.9, 1.3, -1.7 | -2.7, -2.1, +4.2 |
| MAF cover front corner, driver side | 37.0, -1.5, -5.7 | 34.2, -3.5, -2.1 | -2.8, -2.0, +3.6 |
| MAF cover front corner, passenger side | 29.5, -1.0, -5.7 | 27.6, -3.2, -1.5 | -1.9, -2.2, +4.2 |

### air_box
Lid is about 12 cm wide in the scan, 13.3 in the model: the lid shifts by -4.8/-4.1, the front lobe by -2.8/-2.5. Move, then narrow by about 10 %.

| Point | model | scan | difference |
|---|---|---|---|
| lid top middle | 37.2, 14.8, -5.9 | 32.4, 10.7, -0.8 | -4.8, -4.1, +5.1 |
| front lobe, tip | 40.2, -3.3, -10.3 | 37.4, -5.8, -6.0 | -2.8, -2.5, +4.3 |
| side plug | 45.9, 8.6, -8.3 | 41.4, 5.4, -4.0 | -4.5, -3.2, +4.3 |

### brakes
Cap diameter 7.7 (model 8.3). Booster radius about 10.7 at the visible ring (model 9.7). Reservoir and booster move together.

| Point | model | scan | difference |
|---|---|---|---|
| reservoir cap centre | 48.0, 44.7, -1.8 | 41.6, 39.4, 1.6 | -6.4, -5.3, +3.4 |
| vacuum hose elbow at the booster | 53.5, 47.5, - | 47.7, 41.2, - | -5.8, -6.3, - |
| booster shell, axis (circle through the top of the shell; y not measurable, crest is under the cowl lip) | 48.5, -, -17.4 | 41.9, -, -12.4 | -6.6, -, +5.0 |

### clutch_master_cylinder
The banjo bolt lies 5.4 in front of the cap and 2.4 to the engine side (model 3.5 and 0.9): the cylinder is tilted or longer on the car. Place by the mean, then correct the shape.

| Point | model | scan | difference |
|---|---|---|---|
| reservoir cap centre | 62.6, 49.9, -4.1 | 57.3, 45.8, -2.6 | -5.3, -4.1, +1.5 |
| banjo bolt | 61.7, 46.4, -10.4 | 54.9, 40.4, -7.5 | -6.8, -6.0, +2.9 |

### abs_unit
Heights from block, housing and bushing nut only (over the pipe nuts the ray hits pipes in the model). Block 5.2 x 2.9 between nuts, model 5.7 x 3.5: model about 10-15 % too big.

| Point | model | scan | difference |
|---|---|---|---|
| front pipe nut, passenger side | -53.3, 50.2, - | -48.4, 40.7, - | +4.9, -9.5, - |
| front pipe nut, driver side | -47.6, 50.4, - | -43.2, 40.9, - | +4.4, -9.5, - |
| rear pipe nut, passenger side | -53.2, 53.6, - | -48.5, 43.6, - | +4.7, -10.0, - |
| rear pipe nut, driver side | -47.5, 53.8, - | -43.5, 43.5, - | +4.0, -10.3, - |
| block top, front passenger corner | -54.1, 48.7, -7.8 | -49.7, 40.0, -1.8 | +4.4, -8.7, +6.0 |
| motor/coil housing top, middle | -50.3, 46.3, -9.3 | -46.3, 37.3, -2.2 | +4.0, -9.0, +7.1 |
| bushing nut, passenger side | -56.3, 51.9, -9.4 | -51.2, 44.3, -4.0 | +5.1, -7.6, +5.4 |

### fuse_box
Printed fields span 7.5 cm in the scan, 8.4 in the model: model about 12 % too long. Five points on one flat lid, very sure.

| Point | model | scan | difference |
|---|---|---|---|
| label FAN 40A | -67.5, 51.8, -6.0 | -60.2, 40.5, 1.9 | +7.3, -11.3, +7.9 |
| label HEAD 40A | -67.5, 43.4, -6.0 | -60.1, 33.0, 2.0 | +7.4, -10.4, +8.0 |
| label EGI MAIN | -65.3, 45.1, -6.0 | -58.0, 34.3, 2.0 | +7.3, -10.8, +8.0 |
| empty label field | -65.3, 48.7, -6.0 | -58.0, 37.6, 1.9 | +7.3, -11.1, +7.9 |
| front latch, middle | -65.7, 41.2, -8.6 | -58.3, 31.2, -0.8 | +7.4, -10.0, +7.8 |

### coolant_reservoir
The FRONT bolt is already right (within 1 cm), the rear bolt and all of the tank top go by about +4.8/-4.7/+6.8. So the tank is taller over its front foot, not lifted off it. dx,dy,dz are for the tank; leave the front foot.

| Point | model | scan | difference |
|---|---|---|---|
| cap centre | -61.6, 8.2, -7.6 | -57.6, 3.6, -0.5 | +4.0, -4.6, +7.1 |
| hose nipple on the cap | -60.8, 9.0, -6.0 | -56.0, 3.7, 0.3 | +4.8, -5.3, +6.3 |
| print BP8J | -55.6, 3.5, -10.3 | -50.3, -0.0, -3.6 | +5.3, -3.5, +6.7 |
| print COOLANT ONLY | -56.2, -0.4, -10.6 | -50.4, -5.7, -3.7 | +5.8, -5.3, +6.9 |
| front corner, engine side | -52.1, -4.4, -11.4 | -47.7, -6.1, -5.4 | +4.4, -1.7, +6.0 |
| front bracket bolt | -46.9, -2.5, -16.3 | -47.6, -1.9, -17.2 | -0.7, +0.6, -0.9 |
| rear bolt, outer | -70.2, 17.5, -10.7 | -64.7, 11.1, -3.9 | +5.5, -6.4, +6.8 |

### power_steering_reservoir
Only the cap grip is clear in the scan; the photo ray at z -6.8 gives 36.4, -13.5. One point: no rotation known.

| Point | model | scan | difference |
|---|---|---|---|
| cap grip | 39.7, -11.9, -13.5 | 36.3, -12.8, -6.7 | -3.4, -0.9, +6.8 |

### xenon
Box 6.0 wide in the scan, 7.5 in the model. The ballast leans down to the engine side (driver edge z -2.0, engine side edge -3.9). The igniter is turned about 20 degrees against the model.

| Point | model | scan | difference |
|---|---|---|---|
| ballast, star on the label | 59.6, 25.3, -1.7 | 57.3, 25.7, -3.5 | -2.3, +0.4, -1.8 |
| ballast corner, front passenger side | 58.8, 22.3, -1.7 | 56.1, 22.7, -4.2 | -2.7, +0.4, -2.5 |
| ballast corner, front driver side | 66.0, 22.8, -1.7 | 61.9, 22.5, -2.1 | -4.1, -0.3, -0.4 |
| ballast corner, rear driver side | 65.6, 29.5, -1.6 | 62.0, 29.5, -1.8 | -3.6, +0.0, -0.2 |
| ballast corner, rear passenger side | 58.2, 28.8, -1.6 | 56.7, 29.7, -3.6 | -1.5, +0.9, -2.0 |
| bracket screw behind the ballast | 60.6, 30.6, -4.6 | 58.0, 31.3, -6.6 | -2.6, +0.7, -2.0 |
| bracket screw in front of the ballast | 63.0, 21.3, -4.8 | 60.0, 21.4, -5.8 | -3.0, +0.1, -1.0 |
| bracket bolt between the boxes | 61.3, 18.8, -4.8 | 59.4, 18.8, -6.2 | -1.9, +0.0, -1.4 |
| igniter, flash sign | 62.0, 15.4, -2.7 | 59.5, 15.3, -3.6 | -2.5, -0.1, -0.9 |

### valve_bracket
Labelled sensor in the model is boost_sensor. The bracket bolt moves 1.5 cm less: bracket shape.

| Point | model | scan | difference |
|---|---|---|---|
| yellow label on the solenoid | -63.1, 27.3, -4.0 | -58.1, 21.7, 1.0 | +5.0, -5.6, +5.0 |
| bracket plate, outer tip | -69.5, 26.8, -5.9 | -63.8, 21.8, -0.7 | +5.7, -5.0, +5.2 |
| bracket bolt | -62.0, 20.7, -7.9 | -58.7, 16.5, -3.7 | +3.3, -4.2, +4.2 |

### radiator_cap
| Point | model | scan | difference |
|---|---|---|---|
| cap centre | -2.7, -28.3, -13.2 | -0.7, -29.2, -6.2 | +2.0, -0.9, +7.0 |

### radiator
Model tank is 70.6 wide, Mishimoto lists 66.5, scan 66.9. Make it 66.5 wide with its middle at x -1.2 first; dx here is the shift of that middle. y is right already (-0.3). Only the top is measured: whether the bottom goes up by 6 as well depends on the true core height. Best line through all points on the tank: x_new = 0.924 * x_old +1.2.

| Point | model | scan | difference |
|---|---|---|---|
| cap centre | -2.7, -28.3, -13.2 | -0.7, -29.2, -6.2 | +2.0, -0.9, +7.0 |
| weld line on the tank | 4.5, -28.0, -15.9 | 5.7, -28.3, -10.4 | +1.2, -0.3, +5.5 |
| MISHIMOTO, first letter | 6.5, -28.5, -16.0 | 7.7, -28.7, -10.4 | +1.2, -0.2, +5.6 |
| rear pipe stub 1 (passenger end) | -33.3, -23.8, -16.0 | -29.3, -24.0, -9.2 | +4.0, -0.2, +6.8 |
| rear pipe stub 2 | -9.0, -23.8, -16.0 | -7.1, -24.3, -9.3 | +1.9, -0.5, +6.7 |
| rear pipe stub 3 | 2.3, -23.8, -16.0 | 3.4, -24.2, -9.8 | +1.1, -0.4, +6.2 |
| rear pipe stub 4 (driver end) | 26.9, -23.8, -16.0 | 25.5, -24.0, -9.7 | -1.4, -0.2, +6.3 |
| upper hose outlet, weld | -26.3, -26.0, -15.7 | -22.5, -27.3, -8.7 | +3.8, -1.3, +7.0 |
| tank top, driver end | 32.7, -26.3, -16.0 | 30.7, -26.3, -9.8 | -2.0, +0.0, +6.2 |
| tank top, passenger end | -36.5, -27.0, -16.0 | -34.3, -27.0, -10.2 | +2.2, +0.0, +5.8 |
| tank top, middle | -8.3, -27.0, -16.0 | -6.0, -27.0, -9.1 | +2.3, +0.0, +6.9 |

### radiator_mounts.passenger
Passenger +2.2 in x, driver -0.3. The rubbers go up by 5.8, the nuts only by 2: on the car the bracket steps up 3.2 to 3.8 from nut to rubber, in the model it is flat.

| Point | model | scan | difference |
|---|---|---|---|
| passenger rubber, pin | -33.4, -28.2, -14.1 | -31.2, -29.2, -8.1 | +2.2, -1.0, +6.0 |
| passenger nut | -33.4, -36.0, -13.8 | -31.2, -36.2, -11.4 | +2.2, -0.2, +2.4 |

### radiator_mounts.driver
See passenger mount.

| Point | model | scan | difference |
|---|---|---|---|
| driver rubber, pin | 29.6, -29.6, -14.1 | 29.4, -29.3, -8.5 | -0.2, +0.3, +5.6 |
| driver nut | 29.6, -36.6, -13.8 | 29.2, -35.9, -12.3 | -0.4, +0.7, +1.5 |

### cooling_fans
Seen: slots in the shroud behind the tank. Follows the radiator in z.

| Point | model | scan | difference |
|---|---|---|---|
| slot in shroud, passenger side | -18.0, -21.0, -19.9 | -17.8, -21.7, -12.2 | +0.2, -0.7, +7.7 |
| slot in shroud, driver side | 14.2, -21.0, -20.1 | 14.8, -21.7, -13.3 | +0.6, -0.7, +6.8 |

### duct_bracket
Flat bar is about 4.4 wide between the two corners, model 6.0; the photo rays agree within 0.7.

| Point | model | scan | difference |
|---|---|---|---|
| front corner, driver side | 52.7, -6.5, -11.8 | 46.3, -10.5, -4.0 | -6.4, -4.0, +7.8 |
| rear end | 52.4, -1.3, -11.8 | 48.8, -2.7, -2.3 | -3.6, -1.4, +9.5 |
| front corner, engine side | 46.7, -6.3, -11.8 | 41.9, -10.7, -4.2 | -4.8, -4.4, +7.6 |

### strut_bar.passenger_end
Not rigid as a whole: each end moves in by its own amount, the middle stays in height. The bar must be reshaped: nuts 5.7 apart in y, straight in y (model has them oblique). Third bolt at -36.2, 23.9, 3.1.

| Point | model | scan | difference |
|---|---|---|---|
| passenger rear nut | -47.6, 27.7, -3.7 | -44.5, 23.8, -1.4 | +3.1, -3.9, +2.3 |
| passenger front nut | -48.7, 21.7, -3.7 | -44.5, 18.0, -1.4 | +4.2, -3.7, +2.3 |
| passenger third bolt | -42.2, 26.4, 0.5 | -36.2, 23.9, 3.1 | +6.0, -2.5, +2.6 |

### strut_bar.driver_end
See passenger end.

| Point | model | scan | difference |
|---|---|---|---|
| driver rear nut | 46.0, 28.2, -3.7 | 42.8, 23.4, -1.7 | -3.2, -4.8, +2.0 |
| driver front nut | 49.2, 21.7, -3.7 | 42.7, 17.8, -2.0 | -6.5, -3.9, +1.7 |

### strut_bar.middle
Tube seen as y 24.3 to 26; z unchanged.

| Point | model | scan | difference |
|---|---|---|---|
| middle, top | 0.0, 28.2, 4.5 | 0.0, 25.1, 4.3 | +0.0, -3.1, -0.2 |
| front edge of the tube at x 0 | 0.0, 26.9, - | 0.0, 24.3, - | +0.0, -2.6, - |
| breather pipe behind it at x 0 | 0.0, 31.9, 2.9 | 0.0, 27.3, 4.7 | +0.0, -4.6, +1.8 |

### fresh_air_duct
Bend is 15.5 wide in the scan (x 43 to 58.3), 20 in the model (42.3 to 62). The white plug hardly moves, all else by -3 to -4 in x. Narrow it first.

| Point | model | scan | difference |
|---|---|---|---|
| white plug | 50.0, 10.1, -1.6 | 49.3, 9.2, -3.0 | -0.7, -0.9, -1.4 |
| resonator, rear bend | 55.2, 22.2, -1.2 | 51.5, 21.8, -3.5 | -3.7, -0.4, -2.3 |
| resonator, closed end | 55.5, 11.0, -1.7 | 52.8, 11.3, -3.1 | -2.7, +0.3, -1.4 |
| inner side of the bend | 54.7, 3.0, -3.8 | 50.5, 3.0, -3.3 | -4.2, +0.0, +0.5 |
| mouth at the front | 58.8, -8.0, -7.1 | 55.5, -6.3, -7.7 | -3.3, +1.7, -0.6 |
| bend, middle of the pipe | 54.3, 6.0, -2.1 | 50.3, 5.0, -2.2 | -4.0, -1.0, -0.1 |

### air_pipe_3
The bright pipe across the driver front. Its hose-5 end goes in by 5.6, its hose-2 end by 2.2: shorten by about 3.4.

| Point | model | scan | difference |
|---|---|---|---|
| bracket bolt | 43.9, -24.9, -13.9 | 40.1, -24.7, -10.3 | -3.8, +0.2, +3.6 |
| end at hose 2 | 33.0, -19.2, -11.6 | 30.8, -19.7, -7.8 | -2.2, -0.5, +3.8 |
| end at hose 5 | 57.3, -13.8, -17.2 | 51.7, -14.7, -13.1 | -5.6, -0.9, +4.1 |
| middle above the bracket | 43.9, -18.8, -12.6 | 40.1, -19.3, -7.8 | -3.8, -0.5, +4.8 |

### washer_tank
Pale and smooth, so blurred in the scan; the photo confirms the cap within 0.5 cm. Cap z 4.6: the tank stands almost as high as the bar.

| Point | model | scan | difference |
|---|---|---|---|
| cap centre (flat top; photo ray gives 29.2, 31.1) | 33.2, 41.5, -2.5 | 28.7, 31.2, 4.6 | -4.5, -10.3, +7.1 |
| rear corner of the tank, engine side | 28.4, 46.0, -4.6 | 25.2, 38.2, 2.0 | -3.2, -7.8, +6.6 |

### purge_canister
Same can size as the model (radius about 3.5 at the shoulder). The holder must get taller: rail top only goes up by 3.

| Point | model | scan | difference |
|---|---|---|---|
| axis of the can (circle through its front, scan z -12, model z -19) | -43.5, 6.9, - | -41.4, 5.1, - | +2.1, -1.8, - |
| top of the can at the front | -43.4, 4.5, -15.4 | -40.7, 2.9, -8.6 | +2.7, -1.6, +6.8 |
| lower rim, front (scan z from the photo ray) | -43.5, 2.5, -24.3 | -41.0, 1.0, -17.5 | +2.5, -1.5, +6.8 |

### front_bracket
Smeared in the scan; bolt agrees with the photo ray (-33.3, -9.7 at z -19) within 0.3. On the car the cap stands about 4 above the bolt, in the model level with it.

| Point | model | scan | difference |
|---|---|---|---|
| bolt | -34.5, -10.4, -15.6 | -33.0, -9.8, -19.5 | +1.5, +0.6, -3.9 |
| cap (white/red) | -34.3, -8.2, -14.9 | -32.0, -6.7, -15.2 | +2.3, +1.5, -0.3 |

### oil_separator
Shape and direction differ from the model (outlet is right under the bar foot, high up), so a rigid shift does not fit. dx,dy,dz is that of the bolt through the strut bar; after that the can must turn/reach about 4 to 5 further forward.

| Point | model | scan | difference |
|---|---|---|---|
| bolt through the strut bar | -42.2, 26.4, 0.5 | -36.2, 23.9, 3.1 | +6.0, -2.5, +2.6 |
| top of the can, middle | -38.9, 24.6, -5.6 | -37.7, 18.0, -2.4 | +1.2, -6.6, +3.2 |
| drain hose clamp at the outlet | -44.0, 22.8, -12.7 | -38.3, 14.9, -2.0 | +5.7, -7.9, +10.7 |

### ac_condenser
Hidden by the front panel. Follows the radiator / front panel.


### charge_air_cooler
Hidden. Follows the radiator / front panel.


### front_crossmember
Hidden under the radiator. Follows the front panel; the engine mounts and the subframe stay with the engine.


### ac_joint_bracket
Under the coolant reservoir. Follows its foot on the inner fender.


### brake_pipe_joint
Not to be told apart from the pipes. Two steel pipes run from the hose clamp (34, 45, 1) down to about 31.5, 42.5, -4 and vanish there; the joint may be right below. Follows firewall and booster.


### pulsation_damper
Hoses lie over it in scan and photo. Follows the passenger rail (z +3).


### air_pipe_4
Below the bright pipe. Its upper end follows the hose-5 end of air_pipe_3 (-5.6, -0.9, +4.1).


### air_hose_5
Only a pale smear at 53.5, -14.5. Follows the hose-5 end of air_pipe_3 (-5.6, -0.9, +4.1).


## Engine check
Engine against scan. Oil cap and coils agree. NOT in agreement: throttle body and intake manifold (scan 4.3 further forward, 1 to 3 to the middle, 1.5 to 2.5 higher), upper ends of air pipes 1 and 2 (2 to 3.6 forward, 1.2 to 1.9 to the middle), lettering DOHC (5 cm further forward) and the rear end of the cover (scan y 44.1, photo about 43, model 41.3). The photo, solved from the scan alone, confirms the scan at manifold bolts, throttle bolt and hose mark within 0.6 cm. Thermostat cover bolt: not visible in the scan.

| Point | model | scan | difference |
|---|---|---|---|
| oil cap centre | 6.5, 9.1, 2.1 | 6.4, 9.3, 2.2 | -0.1, +0.2, +0.1 |
| intake manifold bolt 1 | -26.8, 15.3, -4.0 | -25.0, 10.9, -2.5 | +1.8, -4.4, +1.5 |
| throttle flange bolt, passenger side | -28.5, 3.2, -4.6 | -25.2, -1.1, -3.0 | +3.3, -4.3, +1.6 |
| throttle flange bolt, engine side | -20.5, 3.2, -4.6 | -19.2, -1.1, -3.3 | +1.3, -4.3, +1.3 |
| air pipe 1, front end (clamp) | 12.8, -4.4, -4.0 | 13.0, -5.7, -2.0 | +0.2, -1.3, +2.0 |
| air pipe 1, rear end | 17.8, 12.5, -4.6 | 15.9, 9.8, -0.7 | -1.9, -2.7, +3.9 |
| air pipe 2, rear end | 21.5, 13.9, -1.3 | 20.3, 11.8, -0.0 | -1.2, -2.1, +1.3 |
| hose 3, yellow mark | 21.7, 19.0, -1.3 | 20.1, 15.4, 0.2 | -1.6, -3.6, +1.5 |
| hose 2, yellow mark | 20.9, -5.8, -4.0 | 19.6, -6.8, -3.2 | -1.3, -1.0, +0.8 |
| coil plug front | -0.5, 13.9, 0.1 | -0.7, 13.5, 0.9 | -0.2, -0.4, +0.8 |
| coil plug rear | -0.5, 32.9, - | -1.3, 32.2, - | -0.8, -0.7, - |
| lettering mazda, first letter | 7.2, 18.3, 0.0 | 6.8, 18.9, -1.6 | -0.4, +0.6, -1.6 |
| lettering DOHC, first letter | -5.5, 12.0, 0.0 | -6.1, 6.6, -1.1 | -0.6, -5.4, -1.1 |
| solenoid bracket bolt on the cylinder head front | -1.1, -2.6, -5.4 | 0.4, -2.8, -2.1 | +1.5, -0.2, +3.3 |
| intake manifold bolt 2 | -27.4, 26.7, -4.1 | -26.5, 22.5, -1.5 | +0.9, -4.2, +2.6 |
| crown of the valve cover, rear end | -5.0, 41.3, - | -5.0, 44.1, - | +0.0, +2.8, - |

## Body faces
- **strut_tower_top** (good in x,y, fair in z): old middle at |x| 50.5, y 25.5, z -4.5 (live.blend; solids.blend had 54.0, 24.4); new middle at x -49.2, y 20.6 and x 48.7, y 20.8 (98 apart = factory; from car-scans/README, checked by eye here). Recessed cup, bottom of the visible cup about z -8 to -9 (passenger), -12 beside the strut (driver); shiny and dark, z +-2.
- **strut_bracket_top** (good): old z -5.9; new z -2.5 passenger (x -46.7 to -44, y 14 to 26.5), -3.0 driver (x up to 45.3, y 13 to 27); bar foot top about -1.8, nuts -1.4 / -1.8.
- **strut_studs** (good): old [[-47.6, 27.7], [-48.7, 21.7], [46.0, 28.2], [49.2, 21.7]]; new [[-44.5, 23.8], [-44.5, 18.0], [42.8, 23.5], [42.7, 17.7]].
- **radiator_support_studs** (good): old [[-33.4, -36.0, -13.8], [29.6, -36.6, -13.8]]; new [[-31.2, -36.1, -11.3], [29.2, -35.9, -12.3]]. z = top of the nut
- **front_panel_top** (good): old z -15.8 at y -35 to -40, ribs -14.8; new {"y -33": -12.2, "y -34": -12.0, "y -35": -12.5, "y -36": -12.9, "y -39": -14.3, "y -40": -14.7, "y -41": -15.0}. same within 0.6 from x -26 to 20; passenger side 0.5 higher. Rear edge y -31.7. Side arms start at x -36 / 35 and rise: bosses at -46.4,-27.9,-8.2; -55.3,-21.0,-4.2; 44.2,-27.7,-9.0; 53.7,-20.5,-5.5
- **fender_ledge_passenger** (good): old {"y": [-14, 0, 16, 40], "z": [-10.2, -7.5, -5.7, -5.3], "inner_edge_x": -70}; new {"y": [-14, -8, 0, 8, 16, 24, 32, 40, 46], "z_at_x-65": [-3.1, -1.6, -0.1, 1.2, 1.9, 2.7, 3.2, 3.2, null], "inner_edge_x": "-63 (y -8), -64 (y 9 to 24), -65 (y 32), -64 (y 40), -66 (y 46)"}.
- **fender_ledge_driver** (good): old {"y": [-14, 0, 16, 40], "z": [-10.3, -7.7, -6.5, -6.1], "inner_edge_x": 65}; new {"y": [-14, -8, 0, 8, 16, 24, 32, 40, 46], "z_at_x64": [-2.4, -1.6, -0.9, 0.2, 1.2, 1.8, 2.5, 2.5, 3.0], "inner_edge_x": "62.5 behind y 20, 61.3 in front of y 14"}. step: between y 20 and 14 the inner edge steps about 1.2 inward. Passenger ledge has no such single step.
- **frame_rail_top_passenger** (good): old -27.5; new -24.6 (x -41, y -5 to 1), -24.3 (x -36, y -18). driver rail not visible
- **cowl_lip** (good): old none; firewall top plate z -2.5 from y 55.4; new raised lip y 50.8 to 54, z 6.7 in the middle, 5.6 at |x| 30, 4.5 at x -55, 3.8 at x 55.
- **firewall** (fair): old y 55.4; new y 52.0 (x -40 to -28 and 20: 51.5 to 52.6, z 0 to -8; x 50 to 58: 51.5 to 52.6). dark and partly behind pipes. Around the booster (x 40 to 47) the surface lies at 56.4.

## Rules
- First merge keeps today's places. Second pass: everything moves to this table at once. Then place by the scan points of each part, not only by dx dy dz.
- Intake manifold and throttle body stand about 4.3 cm further forward and 1 to 3 cm nearer the middle in the scan. The scan wins (photo 0223 solved from scan points alone misses by 0.3 cm median). The engine block itself has no scan points of its own low down.
- About 1 cm is good enough. Heights may be up to 4 % too small.
- Numbers only. The scan mesh never goes into the app.
