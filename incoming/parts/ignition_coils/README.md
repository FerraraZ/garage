# ignition_coils
Objects: `ignition_coils` (2 coils, 2 leads with boots, 4 plug caps, connectors and their wire loom, one connected piece), `ignition_coils_bolts` (4).

## From the manual, page 5615 (places: 5614)
- Coil 1 sits on plug 2 and feeds plug 3, coil 2 sits on plug 4 and feeds plug 1. Connector at the front, tower for the lead at the rear. Shape of the plug caps: collar, grips, neck, sleeve.
- The page draws one bolt per coil: the front hole on one, the rear hole on the other. Taken as two per coil.
## From photo 0223
- Outline and steps of the coil, bright core edge beside the connector, grey connector with cells and latch, boots, grey leads, holder on each coil for the lead to plug 1, loop behind the engine, short loop to plug 3, dark loom along the driver's side, bolts on the driver's side of the foot.
- 0208, 0216, 0217, 0218, 0224 do not show the coils.
## Estimates
- Heights, everything under the strut bar, underside of the foot, core, ribs, length of the plug caps, bolt length, connector between loom and engine harness.
- The springs in the caps are not modeled (they cannot be seen).

## Set by the joints and the neighbours
- The whole set stands about 1.1 cm further forward than in the photo, on the given joints.
- Rear coil bolts about 2 cm further forward on the coil than in the photo: `valve_cover.bolts.9` is in the way at coil 2, and both coils are the same part.
- The boot on plug 1 is cut out round `valve_cover.bolts.1`, and its rim is 2.9 wide instead of 3.1.
- The lead dips under `breather_pipe` at coil 2.
- The caps lean by about 5 degrees at most: the joints of the cover and the wells of the cylinder head are not in one line.

## Joints
- `valve_cover.ignition_coils.1` and `.3`: sink removed, the boots lie on the floor of the valley, held by themselves. `.2` and `.4`: held by the bolts. Place, plane, size, type unchanged.
- New: `valve_cover.ignition_coils_bolts.1`-`.4` (thread in the cover), `ignition_coils.bolts.1`-`.4` (seat on the coil).

## New object for the app
ignition_coils_bolts | Ignition coil bolts | Four bolts hold the two ignition coils on the valve cover (7.9-10.7 N·m).

## Left
- The caps go into the wells of the rebuilt valve cover, so accept that cover first. In the old cover, which has no wells, they cut in. `build.py short` builds the set without the caps below the cover.
- The cover needs metal under the four coil bolts, 1 cm deep from z -3.4. Places in anchors.json.
