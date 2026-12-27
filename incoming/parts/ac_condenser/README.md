# Air conditioning condenser

## Objects
- `ac_condenser` (one piece): core with 27 flat tubes, fins and U-shaped plates above and below; two header tubes in two halves with folded tabs and domed caps; receiver/drier with two bridges, holding band and screwed plug; inlet block (driver's side); outlet block (passenger's side); two mounting brackets; two lower pins.
- `ac_condenser_bolts`: two flange bolts M6.

## From the manual
- Page 4992, picture 3: flat core between two upright header tubes, rail above, receiver as a can beside the passenger's side header, one bracket near the top outside each header, one bolt each, put in from behind, flanged pipe joints with one bolt each, lower ends that sit in two holes.
- Pictures 1 and 2 show only the radiator being tilted to the rear. Page 2843 shows nothing of the condenser.
- Photo 0223: the condenser is hidden under the cross member. Nothing is taken from it.

## Estimates
All sizes (core about 63.6 x 28.5 x 2 cm), number of tubes, fin pitch, receiver size and band, tabs, colours (bare aluminium), thread M6 (the drawing gives no torque for the two mounting bolts), shape of the blocks and pins.

## Differences from the drawing
- The drawing has the brackets as short ears beside the headers. The mounting faces of the body are at x -27 and 27 on the rear of the cross member, so each bracket runs forward from the header and then inward to that face.
- The drawing has both pipe joints on the driver's side header (one high, one low) and the liquid pipe crossing to the passenger's side in front. The joints of the model have the hose and the charging pipe on one block low on the driver's side and the liquid pipe low on the passenger's side; the blocks follow the joints.
- The core stands lower than the old one (top z -24.5), so the bolt heads are free above it.
- The lower pins hang free: there is no body part for them to sit in.

## Joints
- `body.ac_condenser.1/.2`: same place and direction. Size 2.5 x 0.7 (placeholder) to 2.4 x 2.2, the bracket foot; `by` the bolts, `open: false`.
- New: `ac_condenser.bolts.1/.2` (thread in the body), `ac_condenser.bolt_seat.1/.2` (heads on the brackets).
- All hose and pipe joints unchanged. The fitting of the liquid pipe now goes into a real bore with its flange flat on the block; the hose fitting lies flat on the rear of the inlet block, the charging pipe stands on its top.

## New objects for the app
ac_condenser_bolts | Condenser bolts | Two flange bolts that hold the brackets of the air conditioning condenser to the front cross member.

## Left
- fit.py: 0 problems.
- The fins are upright ridges running behind the tubes, not folded strips in each row (triangle budget). The rear has fewer of them.
- The bolt of the hose fitting and of the liquid pipe belong to those pipes.
