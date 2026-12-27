# headlamps
Objects: `headlamps` (left and right lamp, two pieces), `headlamp_bolts` (new, 6 flange bolts M6, 3 per lamp).

New object for the app:
headlamp_bolts | Headlamp bolts | Three bolts per lamp hold the headlamp housing to the body.

## Sources
- Page 3366: leaf-shaped outline with narrow inner end, three round openings (small inner, middle, outer), lens in a channel round the seam, tabs on top, flange bolts.
- Page 4185: rear with two round bulb covers, D-shaped shell with ribs, sleeve tube at the bottom, two aiming screws, small socket and tab at the inner end.
- Photo 0223: line of the lamp from above (about 31 degrees swept back), black housing, rubber strip on top of the seam, clear lens edge, black inner tab bolted on top of the front panel, black bolt.

## Estimates
- Third (outer) tab and its place: the drawings show two bolts clearly. Bolts of the middle and outer tab come from below, because the model's panel is solid with a rubber plug above the joint. On the car the bolts go in from above.
- Which bulb is where (outer xenon low beam with projector, middle high beam, inner turn signal), depth of the reflectors, colour of the reflector frame, fluted side reflector, clips round the seam, form of sockets and screws.

## Compromises
- Lamp is 45 cm long along its seam and 17 cm high (real one about 20): the wheel-house floor of the model limits it at z -27.5.
- Seam sits about 3 cm further forward than in the photo to stay clear of the front panel and bumper support. Shell is flattened to the 11 cm between panel and floor.
- No clear material exists: the lens is its real outer skirt and rolled edge in `glass`, open in the middle so that the reflectors show.
- The passenger's lamp has the same xenon socket, but the model has no igniter leads there: it is left open.
- The inner tab sits on the corner panel about 6 cm further out than in the photo; the harness, a panel bead and the bumper support are in the way there.

## Joints
- `body.headlamps.1/.2`: same place, now a flat face on the underside of the corner panel (z -16.2) instead of 1.2 cm sunk in.
- New: `body.headlamps.3/.4` inner tabs on top of the corner panel, `.5/.6` outer tabs under it, `headlamps.bolts.1-6` threads, `headlamps.bolt_seat.1-6` heads on the tabs.
- The six harness joints keep place, direction and size. They are written in absolute numbers because they hung on `body.headlamps.1`.

Left: nothing open in the fit check.
