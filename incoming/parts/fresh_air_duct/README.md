# Fresh-air duct
Objects: `fresh_air_duct` (pipe, closed resonator, push rivet, lug with rubber grommet and steel sleeve, one piece), `fresh_air_duct_bolt`.

## From the sources
- Manual 6294 step 1, item 5: one pipe with a bend, pipe end that goes into the port of the air cleaner case, open mouth, closed U-shaped branch on top, one lug with a rubber grommet, one bolt from above (7.8-10.8 N m). No clamp at the port, no bellows.
- Photo 0223: round smooth pipe without ribs or bellows, plain cut mouth, marks >PP< and BP6J in a frame open at the bottom, collar with a white rivet, the two branch tubes side by side with a web, closed end with a pinch line.
- Scan: fuller shoulder on the engine side of the bend, collar and rivet.

## Estimates
Wall 0.28 cm, everything below the bend (hidden), stop collar and seal bead at the port, turned-up edges of the lug, grommet and sleeve, bolt size M6.

## Port of the case
The end is 1.4 cm deep in the round socket of the case, with 0.01-0.035 cm play. The stop collar follows the sloping rim of the socket and lies on it. The manual shows this end oval; the socket of the case is round, so the duct is round there.

## Joints
- `air_box.fresh_air_duct`: same place, direction and size; `by` itself (pushed in).
- `body.fresh_air_duct`: same place, direction and size; `by` the bolt.
- `body.fresh_air_duct_bolt`, `fresh_air_duct.fresh_air_duct_bolt`: new, thread in the body and seat of the head on the sleeve (manual 6294).

## duct_bracket
The old duct had no mounting point for `duct_bracket`: no joint, no lug, nearest distance 0.4 cm. None was added. The gap is now about 0.8 cm to the old bracket. In the photo and the scan the hooked tip of the bracket reaches into the inner side of the bend; the joint between the two has to be settled with the new bracket.

## New objects
fresh_air_duct_bolt | Fresh-air duct bolt | Holds the lug of the fresh-air duct with its rubber grommet to the body.

## Left
- Places are today's. In the scan the bend is about 4.5 cm narrower and sits 3 to 4 cm nearer the engine.
- 0.36 cm to `strut_bar` at the rear of the resonator.
- The new body needs the bolt hole at `body.fresh_air_duct_bolt`.
