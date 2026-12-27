# Changes for Codex's groups 5c and 6b

Use `for-new-parts/procedures.js` in place of `snippets/procedures.js`. The other snippets stay as they are.

## Corrects MERGE.md
- Take `timing_cover_middle` and `thermostat_housing` from 5c. 6b has no cover. Ignore the line that says group 6.
- Use 5c and 6b together (5c replaces 5b), in place of groups 5 and 6. All object names are the same.
- Step counts are now 147 for Timing belt (155 with all options) and 189 for Water pump. jobs.js is unchanged.
- Everything else in MERGE.md still holds.

## What changed in procedures.js
Order, to match the manual (6282: center bolt 9, boss 10, covers 11, belt 12):
- removeFrontPulleys now ends with the center bolt and the pulley boss. The lower cover does not fit over the boss.
- removeTimingBelt starts by fitting the boss again to turn the crankshaft to the marks, then takes it off (6282, removal note).
- setBeltTension ends with the boss off again, so the covers can go on.
- fitFrontPulleys starts with the boss and the center bolt, 116–122 ft-lb.
- Tool lists follow the steps. The tip about sliding the lower cover over the boss is gone.

No torque or other spec changed. Movements in the 3D view:
- Middle cover goes 7 cm forward before it goes up, clear of the thermostat housing.
- Water pump pulley drops 8.5 mm before it comes forward, clear of the thermostat housing.
- Crankshaft center bolt comes straight out before it moves up. It is 11.7 cm long and cut through the pulley boss.
- Tensioner and its bolt move together, half as far.
- Timing belt slides straight forward.
- Idler moves past the bypass hose instead of through it.
- Crankshaft position sensor clears the A/C compressor bracket and pulley.
- A/C compressor drops down instead of cutting through the lower radiator hose.
- Water pump goes forward and down, away from the throttle body coolant hose. Its bolts come straight out.
- Bypass hose lifts off the inlet pipe before it moves away. Air pipe No. 1 starts out toward the driver's side.
- The new pump is taken out of the view after it is built up, so the gasket no longer passes through it.

## Tested, private copy with 5c and 6b in both sets
- All 189 steps rendered at 390x844 in Opus and Astra: no page errors, no text overflow. Cover, pulley, boss and tension steps also looked at one by one, during and after the movement.
- Data check: every part taken off goes back on, with and without the options.
- Overlap test of every moving part against the parts still on the car, covers included. Many objects are not closed meshes and could not be tested, among them cylinder_head, engine_block (Opus), ac_compressor, alternator, coolant_tee and thermostat_cover.

## Still open, none of it blocks a step
- Tensioner pushed 5 mm away from the belt cuts 0.47 cm3 into its pocket on `water_pump`. For Codex: more room on the passenger side.
- Timing belt cuts 0.7 cm3 into `water_pump` and 0.3 cm3 into `crank_sprocket` on the way off, because the model belt can't go slack.
- Loose hoses and wires stay where they are and get brushed by moving parts: crank sensor connector by the upper cover (8.5 cm3) and the belt (2.3 cm3), engine harness by the upper cover (5.7 cm3), throttle body coolant hose by the pump pulley (2.4 cm3), bypass hose by the middle cover (1.6 cm3), lower radiator hose by the inlet pipe (1.5 cm3).
