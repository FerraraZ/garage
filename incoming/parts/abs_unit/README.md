# abs_unit
Objects: `abs_unit`, `abs_unit_bracket`, `abs_unit_body_bracket`, `abs_unit_nuts` (2), `abs_unit_bracket_bolts` (2), `abs_unit_body_bracket_bolts` (2 bolts, 1 nut on a stud).

## From the manual, page 5269
- Block with four ports on top and one on the corner, stepped underneath with the pump motor below the step, marks beside the ports, plugs in the side.
- Arched solenoid cover, connector shell with cut corner, latches and lock lever on the driver's side.
- Two side studs in rubber mounts, each with one flange nut; U-shaped bracket with open forks, arched beads and windows, strip with foot, front lug, rubber mount with pin under the unit; two bolts from this bracket to the bracket on the body; that one held by one stud with nut and two smaller bolts.
## From photo 0223
- Outline of the block top, the two joined pockets and the small hole, colour of the metal, two bright cover screws, grooves and front edge of the cover, line of the connector shell, rubber mount, nut and stud end on the driver's side.
## Estimates
- Everything below and behind the unit: motor size, height of the block, lower half of the module, exact outline of both brackets.
- The motor is shorter than the real one (3.4 cm): the body wall in the model stands only 0.7 cm behind the top of the block.
- The manual puts one of the body bolts into the panel below. The model has no panel there, so all three fixings go into the wall at y 55.4.
- Letters beside the ports (R, LF, M1, M2) and side plugs: size and wording. The threads that nobody sees are plain shanks.
- The fifth port follows the given joint (upwards, tilted), on an ear at the rear corner. The manual shows it on the side facing the motor.

## Joints
- `body.abs_unit` removed, replaced by `body.abs_unit_body_bracket`: same place, plane and size, no sink. The unit does not touch the body, the brackets do.
- New: body bracket to bracket (2 faces), bracket to unit (2 rubber mounts, 1 lower mount that only rests), all nuts and bolts (thread in the carrier and seat on the bracket).
- All joints to pipes and harness: unchanged, only `by` added.

## New objects for the app
abs_unit_bracket | ABS unit bracket | Carries the ABS unit in rubber mounts, so that the vibration of its pump does not reach the body.
abs_unit_body_bracket | ABS unit bracket, body side | Is bolted to the body wall and carries the bracket of the ABS unit.
abs_unit_nuts | ABS unit nuts | Two flange nuts hold the ABS unit in its bracket.
abs_unit_bracket_bolts | ABS unit bracket bolts | Two bolts join the bracket of the ABS unit to the bracket on the body.
abs_unit_body_bracket_bolts | ABS body bracket bolts and nut | Two bolts and one nut hold the bracket on the body wall.

## Left
- If the body wall gets a recess here, the motor can grow to its real length (`L` in build.py).
