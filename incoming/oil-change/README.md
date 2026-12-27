# Engine oil and filter job

Tested on 2026-12-24 in a private copy of the app: 26 steps, Opus and Astra models, phone size. Nothing shared was changed.

## App data
- `procedures`, `jobs`, `details`, `safety` `.snippet.js`: add the lines inside the `export default { ... }` of the file with the same name.
- `parts.snippet.js`: 4 new parts, then 4 lines that replace the ones already there (oilFilter, oilPan, oilCap, dipstick). The dipstick is now only the stick. The tube is its own part, `dipstickTube`, so it stays on the car when the stick is pulled out.
- Run `regen_joins.sh` afterwards for Connected parts.
- `raiseFront` and `lowerFront` hold nothing about oil and can be shared. The transmission job has `raiseWholeCar` and `lowerWholeCar`; an oil change needs only the front up.

## Model
- Copy `model/oil_drain.py` next to `solids.py`, apply `solids.patch` and `astra_fix.patch` (made against `modeling/v2/`), and merge `spec_additions.json` into the three files it names.
- New objects, one version for both sets: `oil_drain_plug`, `oil_drain_washer`, `oil_filter_stud` (page 6304; without it the oil cooler has an empty hole when the filter is off). `dipstick` gets 7 cm of blade inside its tube.
- Drain plug seat in both pans: x -8.0, y 34.0, z -58.16, pointing to -x. This is the place Codex should use, not the x -9.6 sent earlier. In our wider pan it sits in a round pocket.
- Bake: put `oil_filter`, `oil_drain_plug`, `oil_drain_washer` and `dipstick` in a LATE group of the export scripts, so the surfaces under them aren't black when they come off.
- Checks with these changes: check.py 0 failures, joints.py 682 of 682 in our set. With Astra, 682 of 682 too, using the corrected pan. attach.py: only its two known items.

## Sources
- Manual: 6306 (drain, torque 22-30 ft-lb, new washer, capacity, 5W-20), 6303 (filter, 1 1/6 turns, 8.7-11.5 ft-lb, O-ring), 6305 (level), 6307 (4.0 qt), 6375 (jacking), 6304 (stud), 6301 (dipstick tube nut), 1706 and 1746 (intervals).
- "Check on car": oil grade (6306 says 5W-20, 6308 says 10W-30 or 5W-30), drain plug side and wrench size. The manual shows neither the side nor the size. Guides for 1999-2005 cars put it on the passenger side; they disagree on 17 or 19 mm.
- Washer: Flyin' Miata lists a 14 mm washer for 1999-2005, Mazdaspeed included. 9956-41-400 is Mazda's 14 mm drain plug washer; no source found lists that number for this car by name.
