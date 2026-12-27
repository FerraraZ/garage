# Transmission fluid job: what to merge

- `parts.js`, `details.js`, `safety.js`, `procedures.js`, `jobs.js`: additions for the files of the same name in `data/`. `changed` in `parts.js` replaces the gearbox line. `procedures.js` has five constants above the export that go with it.
- `model.patch`: against `modeling/v2` sources of 2026-12-24 (`patch -p1` in the folder that holds `model/` and `spec/`). Adds joints `gearbox.fill_plug` and `gearbox.drain_plug`, a boss and hole for each on the gearbox, and the objects `gearbox_fill_plug` and `gearbox_drain_plug`.
- `data/joins.js`: run `model/regen_joins.sh`. It adds both plugs as mounted on the gearbox.
- No new `related` links.
- `raiseWholeCar` and `lowerWholeCar` put the car level on 4 stands. The fluid level is only right on a level car, so don't swap them for a front-only lift.
- Astra's `group7` (gearbox, gearbox_bolts, both plugs) fits this job as it is. The plugs in `model.patch` sit on the same centre lines (within 0.1 cm), because the app takes the arrow and label positions from the first version of the model. So apply the patch even though Astra's gearbox is shown by default. If Astra moves a plug, move its joint too.
- `gearbox_bolts` is new in group 7: 8 bolts, transmission to engine, 48-65 ft-lb (manual 2485). It needs its own entry in `parts.js`; it isn't in these files.
- Baking: add both plugs to the first `LATE` group in `export.py` and `export_cpu.py`, and the same for the Astra export, so the seats aren't black once a plug is out. Astra's holes looked pale in my test only because I didn't bake that file.

## Sources
- Capacity 1.70–1.80 L (1.79–1.90 qt): manual 6449. 75W-90: 2605, 6450. GL-4 satisfies both 2605 (GL-4 or GL-5) and 6450 (GL-4).
- Plug torque 27–48 Nm (20–35 ft-lb), a new gasket on each plug, driver's side, drain hole lower and further back: drawing on 2533, items 23 and 24.
- Level at the bottom edge of the fill hole: drawing on 2483.
- Jack and stand points: 6375. Drive and leak check: 2485.
- Not in the manual: 18 mm gasket (Flyin' Miata 04-37016 listing), 24 mm plug size (owner guides; one reader says 23 mm, so it's tagged Check on car). Plug positions in the model are estimates.

## Tested
All 21 steps at phone size in Opus and with Astra's group 7, no text overflow. check.py, joints.py and attach.py with the patch: nothing new fails. The test model was baked with 1 sample, so bake again.
