# coolant_reservoir
Objects: `coolant_reservoir` (tank with ears and foot, cap with strap and hose elbow), `coolant_reservoir_bracket` (body bracket under the front ear), `coolant_reservoir_bolts` (2).

## From the manual
- Pages 6238 and 6219 do not show the tank (drain plug, radiator and fans). Nothing taken from them.
## From photo 0223
- Outline from above, slanted front corner, raised step with its bead under the cap, shoulders, shallow height of the front, parting seam with its wavy run.
- Cap: rolled rim, raised marks in a ring, finger lip behind, strap to a button in front, hose at the rear edge.
- Print BP8J, COOLANT ONLY, level lines FULL and LOW on the driver's side with their reading direction.
- Rear ear flat on the side wall and front ear, one bolt each, both bolts at the place of the photo.
## Estimates
- Heights (one photo gives only the line of sight), underside, foot with its two seats, rear right corner behind the hoses.
- The elbow between cap and hose, the small mark >PP< (the photo shows a small print there that cannot be read).
- The whole body bracket: the photo shows the ear bolted down on a body panel that the model does not have there.
- Bolt size M6.

## Joints
- `body.coolant_reservoir.1`, `.2`: unchanged place, plane and size. They are now the two seats of the foot, held by the two bolts.
- New `body.coolant_reservoir.3`: rear ear on the inner side wall (photo).
- New `body.coolant_reservoir_bracket`: bracket welded on the right frame rail. New `coolant_reservoir_bracket.coolant_reservoir`: front ear on it.
- New: one thread joint per bolt into its carrier and one per bolt on the tank.
- `coolant_reservoir.overflow_hose`: unchanged.

## New objects for the app
coolant_reservoir_bracket | Coolant reservoir bracket | Carries the front ear of the coolant reservoir on the frame rail.
coolant_reservoir_bolts | Coolant reservoir bolts | Two bolts hold the coolant reservoir to the body and its bracket.

## Left
- If the new body gets a panel under the front ear (z -17.5), the bracket can go and the front ear sits on that panel.
- The cap sits about 1.5 cm nearer to the engine than in the photo, because the hose joint is fixed.
- A second bolt in the photo behind the tank (photo 128, 335) is taken as a body bolt, not one of the tank.
- The fluid level and the green stains are not shown.
