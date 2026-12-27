# headlamps
Objects: `headlamps` (left and right lamp, two pieces, mirrored; only the sockets for the harness differ), `headlamp_bolts` (4 flange bolts M6 from above, 2 per lamp).

New object for the app:
headlamp_bolts | Headlamp bolts | Two bolts per lamp, put in from above, hold the headlamp housing to the body.

`nose.py` and `nose.json` in this folder are copies from the exterior; build.py reads the lamp opening from them.

## Body faces for the body modeler
All flat, normal straight up, seen from above. x is given for the driver's side, the passenger's side is the mirror image.

| joint (right / left) | center of the face, cm | face at least | bolt |
|---|---|---|---|
| `body.headlamps.3/.4` inner tab | ±30.6, -42.0, z -15.2 | 3.0 x 2.4, plate covers x 28.7 to 34.6, y -44.9 to -39.9 | M6 thread, 1.55 deep, straight down |
| `body.headlamps.5/.6` outer arm | ±58.9, -18.4, z -7.3 | 3.0 x 2.4, arm covers x 56.5 to 61.0 and lies at z -7.3 from y -16.3 to -20.8 | M6 thread, 1.55 deep, straight down |

- In front of y -20.8 the arm slopes down, z -8.7 at y -23.9 and -10.1 at y -28.2, to stay under the hood. The panel edge has to stay under that line.
- `body.headlamps.1/.2` (middle, under the old corner panel) are gone.
- The lens edge is 0.2 inside the seam. Behind it the housing rim is 0.4 to 0.9 inside the seam to 1.5 deep; from there on the housing is at least 1.5 inside. A return flange of the panels up to 0.3 inward and 1 deep fits.

## Sources
- Seam: `nose.car(nose.curve('lamp'))`.
- Scan and photo 0223: both tabs with their bolts (inner five-cornered plate with raised edge; outer ribbed arm), black shelf behind the lens, and inside the lamp the amber lamp at the inner tip, projector ring in the middle, big dark round lamp outside, two small round barrels between them, step line, three dimples and flutes on the shelf.
- Page 3366: two tabs, two bolts from above, small inner tab and long outer arm.
- Page 4185: two round bulb covers, aiming screws, sleeve, turn signal socket.

## Estimates
- Tab height and place are the mean of both sides in the scan, which differ by 1 to 2 cm.
- Bulge of the lens (about 1 cm over the seam in the middle), depth of the chrome bowl, projector and outer lamp details, everything on the rear. The scan shows round shapes under the two big lamps as well; they are taken as reflections in the chrome floor and not modeled.
- Small breather on the rear. It is needed: without an opening the build drops the inside of the lamp as a closed hollow.

## Materials
- `headlamp_lens` (own name, so it does not meet the exterior's `lens`): color, roughness and coat as asked, but alpha .12 instead of .5. The lens has an outer and an inner side, and with .5 it looked like milk glass. It is set to one-sided for the app.
- `reflector`: chrome, same values as in the exterior file.

## Joints
- The six harness joints keep place, direction and size. Sockets reach them on necks 7 to 9 cm long.
- The passenger's lamp has the igniter socket too, but the model has no leads there: it is left open.
- `headlamps.bolts.3-6`, `headlamps.bolt_seat.3-6` moved with the tabs, `.1/.2` removed.

## Left in the fit check
14 lines, all against the old `body`: 12 for the four new faces and threads that do not exist yet, 2 because the old front panel runs through the lamp.

## Against the present bumper cover
No overlap, nearest place 0.22. The cover's edge is not 0.2 from the seam everywhere: 0.3 to 0.8 at the inner end and 1.9 to 2.8 along the lower outer part (x 58 to 70), so a gap shows there until the panels are rebuilt.
