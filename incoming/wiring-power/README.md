# Wiring: starting and charging
File key `power`: 52 objects, 103,000 triangles, 1.07 MB packed. 14 wires, 48 parts, 5 circuits, 176 joints. All places are final car coordinates (cm): never run `shift.py` on this folder.

## Merge
Together with `../lights/` and `../grommet/`. The steps for both sets, the old objects that go and the table of what the neighbours must give are in `../lights/README.md`.
- New file key in `data/areas.js`: `power: { name: 'starting and charging wiring', area: 'cabin', model: 'model/power.glb.txt' }`.
- The light circuits go through `pwr_x08_f` and `pwr_x08_e`, so this set must be there when the lights go in.
- The circuits also use `wiring`, the gauge cluster and the pedals.

## Most important for this set
- pwr_floor_grommet: hole 3.0 in rear_floor at (-21.74, 191.45, -33.38).
- crankcase_breather_pipe runs through the starter and must move.

## From the manual
Pages 3583 (starting, charging), 2338 (alternator control), 3588 (warning lights), 3576 to 3578 (power, fuses, connectors), 3625 (grounds): colors, ends and fuses.

## Estimates
Course of the cables, clips, holes, tape and tube, cable thickness, size of the battery case (16.4 high) and of the engine computer (8.6 wide), bracket of X-04. The ground connection from the engine to the body is not in the diagrams and is tagged "Check on car".

## Limits
- pwr_ground_battery bends at radius 2.9, pwr_charge at 3.05 and pwr_cable_battery at 3.38. The rule is 3.5.
- pwr_cable_fuse ends 0.39 inside the outlet of the fuse box, on purpose.
- Starter bolts: the drawing says 38 to 51 N·m, the app says 44 to 60 N·m.

## Checked
- `model/tests/check.py`: 0 faults. Every stop of our wires has a joint to the next one. One pair without a joint is not ours: alternator to engine_block.
- Joints on the surfaces, one piece per object, check-data.mjs: all right.
- The battery cable is one object from the trunk to the starter. One wrap of tape covers the joint of its two covers at (-23.6, 60, -51.2).
- pwr_start_key ends in its hole of the real ignition switch plug wire_x03 at (33.69, 90.78, -16.77).
- No wire or loom of this set cuts the final set `wiring`. At the engine bay fuse box ours leave beside its three supply wires.
- Clicks, taken again for key to starter and charging: all stops and all of our objects open the right part.
- `pictures/`: every circuit at 1280 x 720 in a test copy with the final neighbours and the final set `wiring`.
