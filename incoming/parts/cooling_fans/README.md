# cooling_fans
Objects: `cooling_fans` (cowling, two motors, two fans, one connected piece), `cooling_fans_bolts` (5).

## From the manual
- Page 6219: one frame for both fans with a partition in the middle, stepped top rail, large rings behind it, three ears on top, three tabs at the bottom, seven curved blades per fan, a motor plug on the upper side of each motor.
- Page 6219, fixing: the lines run from one bolt to the three top ears and from the other to the left and middle bottom tabs, so five bolts (7.8-10.8 N·m). The bottom tab on the driver's side has no bolt, only a tapered peg.
- Page 2001: motor from behind into a ring on broad spokes, three screws from the front, fan on the motor shaft with one nut, rolled frame edge.
## From photo 0223
- Black plastic; two raised covers behind the top tank with a pair of ribs on each, lower gap between them, ring edges showing behind.
## Estimates
- Depths, wall thickness, motor size and its vent holes, spoke width, gussets, blade pitch, shape of the plug sockets and leads.
- Four spokes per ring: page 2001 shows them only partly.
- Recess in the lower rail for the lower radiator hose (the model's hose passes there).

## Joints
- Kept: radiator.cooling_fans.1, .2 (bottom, bolted), .4 (bottom, peg tab, rests), .5, .6, .8 (top, bolted). Same places, directions and sizes, no sink.
- Removed: radiator.cooling_fans.3 and .7. The manual has three points on top and three at the bottom. On top .6 fits the gap between the two covers, .7 lies behind the driver's side cover.
- New: cooling_fans.bolts.1-5 (thread in the radiator), cooling_fans.bolt_seat.1-5 (heads on the cowling).
- cooling_fans.fan_harness_fittings unchanged: it is the socket of the passenger's side motor.

## New objects for the app
cooling_fans_bolts | Cooling fan bolts | Five bolts hold the frame with both cooling fans on the radiator.

## Left
- Built for the pads of the rebuilt radiator. `kit/fit.py` alone still tests against the old radiator, whose edges do not lie on the joints; `python check_with_new_radiator.py fit.py cooling_fans` tests against groups/radiator.
- The peg of .4 needs no hole; the rebuilt radiator has threaded holes in pads .3, .4 and .7 that stay empty.
- The model has no harness branch to the driver's side motor (connector No. 2), so its socket is open.
