# clutch_master_cylinder

## Objects
- `clutch_master_cylinder`: black cast body with damper cylinder, joint bolt, joint pipe, bolt and three packings; reservoir with bushing, locating leg and cap; flange, gasket, spigot with piston end and snap ring.
- `clutch_master_cylinder_nuts`: two flange nuts, each with its stud through flange, gasket and firewall.

## From the manual
- 5433 (BP with TC), 5434: layout of body, damper cylinder at the front end leaning to the middle of the car, big hexagon, packings, joint pipe with its large end, bolt; collar and gussets behind the reservoir, ear beside the reservoir boss, bushing, MAX/MIN marks, ribbed cap with knob and pointer, snap ring, two nuts.
- 5433 gasket: outline with the corner that points up, hole proportions, slanted stud line (upper stud on the driver's side).

## From photo 0223
- Place and size of cap, tank, hexagon, bolt and joint pipe; black body, dark grey tank, yellow zinc hexagons, paler joint pipe; pointer to the front and the middle of the car. In the photo's view the parts sit within about 0.5 cm.

## Estimates
- All sizes in cm, underside, depth of the bore, length of the spigot, gusset shape, webs under the tank, size of the letters. The tank colour is a little lighter than in the photo.
- The joint pipe has a bend between eye and large end: the clutch pipe stays where it is, at an angle a straight joint pipe could not meet. In the drawing it is straight.

## Joints changed or added
- `body.clutch_master_cylinder`: same plane, moved 0.74 to the driver's side and 0.6 down, because photo 0223 puts cylinder and reservoir there. Size is the gasket. Held by the nuts.
- `clutch_master_cylinder.clutch_pipe_fittings`: unchanged place, written as absolute position.
- New: `body.clutch_master_cylinder.spigot` (through the firewall), `body.clutch_master_cylinder_nuts.1-2`, `clutch_master_cylinder.nuts.1-2`.

## New objects
clutch_master_cylinder_nuts | Clutch master cylinder nuts | Two nuts on studs that hold the clutch master cylinder to the firewall.

## Left
- fit.py reports one line, CUTTING IN on `body.clutch_master_cylinder`: the spigot goes through the firewall as in the manual, but the firewall has no hole yet. It needs a hole of 2.86 cm at x 62.4, z -15.0 and two of 0.86 cm at x 64.57, z -13.15 and x 60.23, z -16.85.
- Push rod and pedal side are not modeled.
