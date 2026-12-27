# vtcs_valves
Objects: `vtcs_valves` (two pieces: solenoid valve, shutter valve actuator), `vtcs_valves_bolts` (two bolts, one for each piece). `car.jpg` shows the actuator from the front below, with the parts in front of it hidden.

**From the sources**
- 5816: both places; solenoid valve standing upright near the rear of the manifold with two hoses; actuator at the front end, hose from above.
- 6294 step 3: vacuum can at the front end of the manifold, lying across, on a yoke bracket, rod towards a lever, long pipe to the delay valve. 5664 (table): actuator with one bolt, rod held by an E-ring.
- 5807: build of the solenoid valve (coil can, head with ports, plug housing at the other end).
- No photo and no usable place in the scan shows either part; in 0216, 0218, 0223 and 0224 other parts lie in front.

**Estimates**
- All sizes, both brackets, M6 bolts, route of the steel pipe, place of the shutter shaft and length of the lever, plug housing.

**Joints**
- `manifold.vtcs_valve`: only `by` and `open: false` added.
- `manifold.vtcs_actuator`: changed. The old one was a plate sunk 0.5 cm into the round side of runner 1. It is now the front edge of the head flange of the manifold (12.17 to the right, z -14.35), the only nearly flat place there. That edge is slightly hollow (0.09 cm), so the foot rests on its two high zones.
- new `manifold.vtcs_shaft`: end of the shutter shaft with its bush against runner 1; it only rests, the bolt holds the part.
- new `vtcs_valves.bolts.1`, `.2` (threads in the manifold) and `.1.seat`, `.2.seat` (heads on the brackets).
- Hose joints are unchanged.

**New object for the app**
vtcs_valves_bolts | VTCS valve bolts | Hold the VTCS solenoid valve and the shutter valve actuator to the intake manifold.

**Left**
- The manifold has no drilled holes for the two bolts and no boss for the shaft; the shanks stand 0.7 cm deep in the casting.
- The model has no wire to the VTCS solenoid valve, so its plug housing is open.
