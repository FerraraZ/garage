# xenon
Objects: `xenon_ballast`, `xenon_igniter` (with its lead to the ballast), new: `xenon_bracket`, `xenon_bracket_bolts` (3), `xenon_ballast_screws` (2), `xenon_igniter_screws` (2), `xenon_ballast_lead`.

## From the manual
Pages 3366 and 4185 show only the lamp and its bulbs. The xenon kit is not a Mazda part, so nothing there describes it.
## From photo 0223
- Ballast: place, size, smooth grey housing with sunk label, screw lobe between two ribbed cable outlets in front. Label: blue bar, framed picture, table, red X with "enonic", red warning line, triangle, crossed circle and the two E-shaped marks, all upside down as seen from the front of the car.
- Igniter: black box with lid, yellow band with CAUTION, red disc with flash, dividing line, two square sockets for the leads, screw tab between them.
- Light plate under both boxes, one hexagon bolt between them, upright edge at the left of the ballast, way of the ballast lead beside the air duct.
## Estimates
- Right part of both boxes (outside the photo): widths, ribs on the ballast's right and rear side, rear screws, end of the lead between ballast and igniter.
- Bracket: that the light plate is a separate sheet and not body metal, its flange on the body, two of its three bolts, the sleeve under the third.
- End of the ballast lead: taped to the front harness under the duct; the photo loses it there.
- Print: "High Intensity Discharge System", "Electronic Module", "Part No", "9-16V", "35W" and "High" are read from a blurred photo. Lines too small to read are plain bars. The two characters below CAUTION are simplified.
- Yellow and blue are the existing materials; the real yellow is more lemon, the blue darker.
- The boxes stand up to about 1 cm off the photo, because the joints of the two igniter leads stay and the photo's calibration is weak at its edge.

## Joints
- `body.xenon_ballast` removed: the ballast poked 0.6 into the body. Now `body.xenon_bracket.1` (same body flange, larger face) and `.2` (sleeve on the inner panel at z -7.0).
- `xenon_ballast.xenon_igniter` (face) removed: both boxes stand on the bracket. New: `xenon_bracket.xenon_ballast`, `xenon_bracket.xenon_igniter`, `xenon_ballast.xenon_igniter.lead` (plug).
- New: threads of all bolts and screws, `xenon_ballast.lead`, `front_harness_left.xenon_ballast_lead`.
- The four lead joints of the igniter: unchanged, only `by` added.
- The hole in the bracket flange clears the plug in the body at x 67.9, y 24.8. If the body panel loses that plug, the hole can stay.

## New objects for the app
xenon_bracket | Xenon bracket | Is bolted to the body and carries the xenon ballast and the igniter.
xenon_bracket_bolts | Xenon bracket bolts | Three bolts hold the xenon bracket on the body.
xenon_ballast_screws | Xenon ballast screws | Two screws hold the ballast on its bracket.
xenon_igniter_screws | Xenon igniter screws | Two screws hold the igniter on its bracket.
xenon_ballast_lead | Xenon ballast lead | Brings battery power from the front harness to the ballast.
