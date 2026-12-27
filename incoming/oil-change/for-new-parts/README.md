# Oil change job with Astra's 7b (transmission) and 8b (oil pan, plug, washer)

Tested 2026-12-24 in a private copy. Views, labels and motions stay as they are.

## The one change: two text lines
Manual page 6301 (picture 330297989) shows the drain plug on the passenger side, so the side no longer needs "Check on car".
This doesn't depend on 7b or 8b. It can go in with the first merge.

`data/procedures.js`, drainOil, "Loosen the drain plug" step:
- old: `['Where', 'Passenger side of the oil pan', 'check']`
- new: `['Where', 'Passenger side of the oil pan']`

`data/parts.js`, oilDrainPlug:
- old: `['Location', 'Passenger side of the oil pan', 'check']`
- new: `['Location', 'Passenger side of the oil pan']`

Keep the tag on the 17 mm socket and on 5W-20. Neither is confirmed.
The handed-over README says page 6301 doesn't show the plug. That is wrong.

## When 8b goes in
- 8b brings its own oil_pan, oil_drain_plug and oil_drain_washer. Don't run `oil_drain.swap_side` or the other pan fixes in astra_fix.py on it. They are for the group 1 pan.
- Add `oil_drain_plug` and `oil_drain_washer` to the astra nodes in `data/versions.js`.
- Keep our own plug and washer in the first set. The viewer takes arrows and labels from there, and both plugs sit at the same place.

## Results
- All 26 steps rendered at phone size, Astra set with 7b and 8b, and Opus set: no text overflow, no hidden labels. Drain plug steps at three moments each: `drain-plug-steps.jpg`.
- Plug and washer removal path, checked against every part in steps of about 0.4 cm: clear. Only the screw threads touch inside the hole, as the animation slides the plug out without turning it.
- A straight socket up to 32 mm across, 8 cm long, fits over the plug without touching anything.
- The 12 connection checks for the oil parts pass.

## Seen in the full connection check with 7b and 8b
The full run gives 680 passes and 2 failures. These are not from the oil job:
- `engine_block.gearbox` and `gearbox.oil_pan`: the test points already named in INTEGRATION.txt.
- New: `oxygen_sensor_rear` cuts 0.44 cm into the 7b gearbox at (8.1, 73.2, -43.8), away from their joint. The current gearbox doesn't do this.
- gearbox_bolts and both gearbox plugs have no joint yet in my copy. It doesn't include the transmission job's joints.

Not tested: together with the transmission and timing jobs, with 5b and 6b, or on a real iPhone.
