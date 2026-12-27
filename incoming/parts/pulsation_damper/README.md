# pulsation_damper
Objects: `pulsation_damper`, `pulsation_damper_stay`, `pulsation_damper_bolt` (1).

## From the manual
- Page 5747: lying housing, crimped edge of the diaphragm, spring cap with adjuster at the front, plate at the back with notch and folded lower edge, bolt in the upper hole, second hole below, pipe A up from the housing, pipe B from behind the plate, a bead on each pipe, one bolt 7.9-10.7 N·m from the front into an upright tab of the body.
- Page 5751: place, front to back direction.
## Photos
- The damper is not to be made out in photo 0223 or 0224: hoses and throttle body lie in front of it.
## Estimates
- All sizes (scale: fuel pipe 8 mm), height, colour.
- The stay: the manual shows only its upright tab. Its foot, arm, gussets, weld nut and locating pin are estimates.

## Joints
- `body.pulsation_damper`: same rail, foot 4.4 x 1.4 round x -41.2 instead of 0.5 x 3.0 at -42.0, no sink. It now carries the stay (welded), because in the manual the damper is bolted to a tab of the body, not to the rail.
- New: `pulsation_damper_stay.pulsation_damper`, `pulsation_damper_stay.bolt`, `pulsation_damper.bolt`.
- The four joints to the fuel hoses and their connectors: same place, direction and size, written as absolute positions because the rail joint moved 9.5 cm up.

## New objects for the app
pulsation_damper_stay | Pulsation damper stay | Tab welded on the frame rail that carries the pulsation damper.
pulsation_damper_bolt | Pulsation damper bolt | Holds the pulsation damper on its stay, 7.9-10.7 N·m.

## Left
- Pipe ends are shorter than in the manual, and pipe B has a thin bent tip: the hoses run far into the connectors. Hidden when connected.
- `car.jpg` is taken with the intake, throttle body and some hoses hidden.
