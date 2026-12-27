# Clutch pedal adjustment
Job key `clutchPedal`, file key `pedals`, area cabin. Shows `clutchMaster` from the engine bay.
Not confirmed as the cause of the reverse grind. The app doesn't promise that.

## Tree
```
prepare (run: parking brake, floor mat out)
height      in spec > freePlay | more, less > heightOff | can't measure > none
freePlay    in spec > totalPlay | more, less > playOff | can't feel > none
totalPlay   in spec > pressed | more, less > hydraulics | can't feel > none
pressed     2.68 in or more > release | less > hydraulics | can't measure > none
release     all right > fine | clutch doesn't release, pedal slow or stays down > hydraulics | none of these > none

heightOff   adjustPedalHeight, then > freePlay
playOff     adjustFreePlay, testClutchPedal, fitFloorMat, after: all in spec? yes > done, no > height
hydraulics  no fix, advice only: fluid level, air and leaks
fine        leave the pedal alone
none        advice only
```
Too high and too low share one cause: the steps are the same, only the direction of turning differs.
Total free play and pressed height only lead to `hydraulics` once height and free play are in spec.
After `fine`, `none` and `hydraulics` the app offers the floor mat step (`undo`).

## Files
- Data: parts, details, jobs, procedures, checks, safety, joins (.js), tried with `next-tools/merge.py APP pedals incoming/clutch-pedal`. joins.js is linked by hand. `data/areas.js`: `pedals: { name: 'pedals', area: 'cabin', model: 'model/pedals.glb.txt' }`.
- `app-changes.diff`: js/viewer.js only, against next/ of 07:16 UTC. New motion `swing`, `run`, `center` and `also` on `turn`, and `measure` on steps and checks.
- Model: `x_pedals.blend` (42 objects), `pedals.glb.txt` (1.89 MB packed), `anchors.json` (129 joints), scripts in `model/` (pd_clutch, pd_floor, pd_covers, x_pedals; checks: pd_check, pd_floor_check, pd_plug_check, pd_lock_check). `place_pedals.json` holds the shared places. `export_area.py` here has one optional addition, `o['plain']`.

## Places
- Built to the scan: clutch master cylinder axis x 57.4, brake booster axis x 41.8. **The bay has to move both before this goes in.** Pads at x 52.0, 39.6 and 28.5.
- Pads and foot rest follow the owner's car (scan and photos), not the pads drawn in the manual: clutch 10 slots, brake 6 slots, accelerator 2 screws, foot rest 3 screws. The lettering on the clutch and brake pads is left out.
- Pedal bracket, arm, pivot, push rod, switch: side outline matches the drawing on page 5429 laid over it.
- Floor -49, foot rest slid up onto it. The scan's floor is about 5 cm lower. Waiting for the body thread's number.

## Numbers
- Manual, pages 5428 to 5430: heights, free play, pressed distance, both locknut torques, order of the steps, torques of pedal bolt, bracket nuts, interlock switch and brake switch locknut.
- Tagged "Check on car": wrench sizes (12 and 14 mm), push rod travel per turn, all turning directions, holding the rod with pliers, paint marker, "until the push rod touches the piston".
- The step names say "clutch switch locknut" (A in the manual) and "push rod locknut" (C).
- Estimates in the model: sideways places inside the bracket, sheet and thread sizes, switch insides, connector and harness routes, foot rest support, how the pad covers are fastened, column bracket.
- The drawing shows the pressed pedal at 28 degrees, the app plays 23.5: there the pad is 2.7 in from the carpet, inside the spec.

## Motion (app units)
Pedal turns around [5.74, -1.051, -6.745], axis x, -23.5 degrees when fully pressed; clevis, push rod, its locknut and the piston slide 0.162 forward with it. The connector unplugs by +20 degrees around [5.064, -1.12, -7.777], axis [0, .883, .469], so its cable never shows a loose end.
Shown larger than real: free play 1.8 degrees (about 0.3 in at the pad), total free play 3.2 degrees (about 0.55 in), switch and nut travel.

## Checks
Joints 124 ok, 0 apart, 5 to other files. No overlap between the parts at rest beyond plugs, grommets and carpet feet. Clutch pedal sweep free of the footwell. check-data: all right, 31 paths, every one ends.
Known: the return spring stands still while the pedal moves, so its long leg goes 1 mm into the arm, hidden in the bracket.

Viewer: 164 pictures of psBelt, undertray, latchCaps and altBelt with and without app-changes.diff are identical.
Not tested: dark mode, a real phone, the bay with its parts at the moved places.

## Second pass (planned with the body thread, not built)
Settled 26 Dec: wall rear face y 54.0, floor top -53.6, bend z -34.7, clutch axis x 57.4 z -12.2, booster axis x 41.9 z -12.4 in a flat field with its rear face at y 58.4. See body/SECOND-PASS.md. The pedal set moves with it and the brake bracket gets 4.4 shorter. The brake arm is 5.25 shorter than drawn today because the booster sits at z -20; that shortening goes away. Views, pivots and measuring lines in checks.js and procedures.js move by the same amounts.

From the photos in car-scans/photos (pedals_and_dead_pedal, under_dash_*), to compare in the same pass: rubber boot round the steering shaft, plate and boot of the brake booster, accelerator bracket with its stop bolt, shape of the column's lower bracket. The two lower column fasteners stay as in the manual (page 2787), although their slots look empty in the photos.
Column (center-trim/final-place/PLACE.md): axis x 35.5, y 70, z -21.6, rising 20 degrees. Not further inboard, the accelerator lever is close. Support proposed to hang from the crossbar: threads (31.3 / 39.7, 84.0, -9.5) facing forward; lower column bolts (31.3 / 39.7, 79.4, -18.8), direction (0, .940, .342), confirmed by the gauge cluster thread; the joints column_left (x 39.7) and column_right (x 31.3) stay in this job. Steering shaft 1.84 thick to (35.5, 53.0, -24.8), falling 28 degrees: opening of 5 in the wall at (35.5, 54.0, -24.3), rubber boot modeled here. The new column and this second version go in together: with today's version its lower bracket meets the brake switch plug.
Floor and tunnel sheet end at y 80; behind it the carpet stays below TUNNEL in rear-body/rear_if.py. That also solves the window switch plug (wiring).

## Open
- After "No" in playOff the floor mat step has already run.
- "Pedal height out of spec" opened directly ends after the connector, without the mat step.
