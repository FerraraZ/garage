# valve_cover
One object, `valve_cover`, material `red`. No new objects.

**From the sources**
- Photo 0223: wide arched hood over the cam wheels standing slightly above the lobes, its size and front roll, two flat-arched bulges on its front, rounded lobes, valley, tabs and bolt towers on the rim, flared PCV socket, oil filler neck, small posts on the exhaust side of the valley.
- 3794: hood shape, bolt places, bosses. 5615: coil seats and four plug wells in the valley, posts along the valley wall.
- 0216, 0218, 0224 and 0208 do not show the cover (0224 has a red corner of it only).

**Estimates**
- Hollow underside, wall about 0.45 cm; pockets under the valley; gasket groove (cut from the present gasket).
- Number and height of the valley posts (5); depth of all holes; rear ends of the lobes below the top edge.
- Lower edge of the hood between the bulges (hidden by the solenoid bracket) and the cut corner beside the timing cover bolt.

**Fits**
- Heights at lettering, bolts, coil seats, oil filler and breather are those of the joints. Bolt seats stand 0.03-0.08 above the bosses as machined spots.
- Threads for the four coil bolts are at the places of the new `ignition_coils` group (offsets from the coil joints; if that group moves its bolts, change them here too).
- Seat for the solenoid bracket: flat, in the plane of the joint.
- On the left (x+) the hood is drawn in 0.1 cm clear of `air_pipe_1`.

**Joints**
- `cylinder_head.valve_cover`: only `by` added. Its place is 0.47 below the real joint face and its size is the whole outline, so it can not pass; it was not moved because other joints hang on it.
- new `cylinder_head.valve_cover.1` and `.2`: the two real strips of contact on the head, held by `valve_cover_bolts`.
- `timing_cover_upper.valve_cover.1` and `.2`: only `by` added.

**Left**
See the lines of `fit.py`:
- `cam_sensor` (3 CUTTING IN, 2 NO BY): sensor gets rebuilt.
- `ignition_coils`: old coils sink into the valley floor. With the new coils in place these lines are gone.
- `solenoid_bracket`: old bracket is tilted against the joint plane; the seat on the cover is flat there.
- `valve_cover.gasket`: the gasket is a narrow ring, the joint asks for contact over the whole 23.4 x 37.2 area. The groove fits the ring.
- `valve_cover.oil_cap`: underside of the cap is a cone and has no flat face; the neck meets it round the rim.
- The crinkle of the `red` material is finer and weaker than on the photo. That is the shared material, not changed here.
