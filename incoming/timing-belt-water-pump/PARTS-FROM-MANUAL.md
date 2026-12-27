# Timing drive and water pump: what the manual shows

Goes into NEXT-PARTS.md, groups 5 and 6. Axes in cm as there: x driver's side, y rearward, z up. "Drawing" = counted or read from the picture. "Estimate" = not shown.

**Use page 1922, not 6282.** Page 1922 has its own "BP with TC" pictures for the turbo engine (cam marks). Page 6282 draws the VVT engine.

## Group 5: timing drive

| Object | Fasteners | Source |
|---|---|---|
| `timing_cover_upper` + `timing_cover_upper_bolts` | 4, estimate (as in the current model) | 1922 draws one bolt per cover as an example |
| `timing_cover_middle` + `_bolts` | 2, estimate | 1922 |
| `timing_cover_lower` + `_bolts` | 2, estimate | 1922 |
| `cam_sprocket_intake`, `cam_sprocket_exhaust` | 1 center bolt each, stays on in these jobs | 1922 drawing |
| `timing_tensioner` + `timing_tensioner_bolt` | 1 lock bolt through a slot in the tensioner plate | 1922 drawing |
| `timing_tensioner_spring` | none. One hook on the tensioner arm, one on a pin on the engine | 1922 drawing |
| `timing_idler` + `timing_idler_bolt` | 1 center bolt, no slot | 1922 drawing |
| `crank_sprocket` + `crank_sprocket_key` | 1 key, no bolt of its own | 1922 drawing |
| `timing_belt` | none | |

**The crankshaft pulley has to come apart**, because it comes off in four pieces. Please split `crank_pulley` into:
- `crank_pulley` + `crank_pulley_bolts`: **4 small bolts**. The boss has 4 threaded holes (1922 drawing), and miata.net's guide also counts 4
- `crank_sensor_plate`: thin plate behind the pulley with **4 projections** on its rim (5590 text) and the same 4 holes
- `crank_pulley_boss`: round hub with 4 holes and **1 locating pin** (1922)
- `crank_pulley_lock_bolt`: **1 large center bolt** (1922)

Shapes and places, seen from the front of the car (left = passenger side = intake):
- Order on the crankshaft, from the engine out: sprocket with key, boss, sensor plate, pulley (1922).
- The tensioner is on the **left** and the idler on the **right**. Both sit just below the head and press on the **outside** (smooth back) of the belt, pushing the two strands toward each other (1922).
- Both bolts are a little higher than the water pump shaft, about 0.3 (tensioner) and 0.4 (idler) of a tensioner pulley diameter above it, and about equally far out to each side (1922, measured off the drawing).
- Estimated centers: tensioner x -7.3, z -27.0. Idler x 8.7, z -26.6. Pulley diameter about 5.5. The drawing's proportions don't match the model's scale exactly, so adjust to clear the pump pulley flange and stay inside the covers.
- Tensioner: the slot runs down to the left, an arm on the right takes the spring, and a pivot lug points down to the right (1922).
- The spring runs to the right from the arm, across the top of the pump, inside a rubber sleeve. The chamfered end of the sleeve faces right (1922). Free length 59.2 mm (6282).
- The two cam sprockets are **different** on the turbo engine: the left one has curved slots around the rim and small round and oval holes, the right one has six spokes (1922, deflection drawing, and the "BP with TC" pictures).
- Sprocket diameter is about 0.78 of the distance between the camshafts (1922, measured): about 10.0 at the present 12.8 spacing. The crankshaft sprocket has half as many teeth as a camshaft sprocket.
- With the engine at its timing mark: the cam marks meet the two slanted arms of the Y-shaped rib on the plate between the sprockets, on the inner lower side of each sprocket. The crankshaft sprocket mark and the boss pin point straight up (1922). Please model the marks, they are what the job is about.
- The engine also has a tension mark ("A") beside the crankshaft sprocket, about 60 degrees to the left of straight up (1922, 6282).

## Group 6: water pump

| Object | Fasteners | Source |
|---|---|---|
| `water_pump` + `water_pump_bolts` | 4. The manual draws one as an example. miata.net's guide counts 4 (written for the 1.6) | 6204 |
| `water_pump_gasket` | round, one per pump | 6204 drawing |
| `water_pump_seal` | rubber strip glued along the flat top edge of the pump body | 6204 drawing and text |
| `water_pump_pulley` + `water_pump_pulley_bolts` | 3 | 1922 drawing, three-ear hub |
| `water_inlet_pipe` + `water_inlet_pipe_bolts` | 2, flange with two ears | 6204 drawing |
| `water_inlet_gasket` | two-ear gasket between inlet pipe and pump | 6204 drawing |
| `water_inlet_o_ring` | on the end of the water bypass pipe | 6204 drawing |

- The pump body is wide: it has a round recess at each end, behind the tensioner and behind the idler. That is why both come off first (6204, drawing of the back of the pump).
- The inlet port is at the lower driver's side of the pump (6204).

## Other objects the jobs need on their own
- `crank_sensor` + `crank_sensor_bolt` (1 bolt, 5594). Only its connector exists now. It points at the rim of the sensor plate with a gap of 0.5 to 1.5 mm (5590).
- `valve_cover_gasket`. The valve cover has 11 bolts: 4 on each side and 3 in the middle (1861).
