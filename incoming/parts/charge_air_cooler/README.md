# Charge air cooler

## Objects
- `charge_air_cooler`: core (13 flat tubes, 14 rows of folded fins, side plates), two header plates with weld seam, two cast tanks with necks, two upper brackets, lower lug. One piece.
- `charge_air_cooler_bolts` (2, M6), `charge_air_cooler_nut` (1, M6), `charge_air_cooler_stay` (strap with stud).

## From the manual
- Pages 5689 and 6294 step 2: tall core about 1.3 times as high as wide, double flange at each end, beads in the top plate, tank on the driver's side widening down to a low neck, tank on the passenger's side with the neck near mid height, upper bracket at each tank, lug above the driver's side neck, 2 flange bolts and 1 flange nut from below, 7.8-10.8 N·m.
- Photos: none shows the cooler (it sits below the cross member). Nothing is taken from them.

## Estimates
- All sizes in cm (core 16 x 20 x 6.2), number of tubes and fin pitch, ribs and parting line on the tanks, colours, weld seams, thread size M6 (from the torque).
- The stay: the manual shows only the nut and a lug, not what carries the stud. Strap, its place and its weld are a guess.
- The hidden rear of the core has flat fin faces instead of folded fins; bolt shanks inside the body have no thread cut.

## Differences from the drawing
- The drawing has the two bolts going rearward through ears beside the tanks. The body mounting faces of this model are under the cross member, so the brackets reach up to them and the bolts go upward. If the new body panels get front facing ears, turn the brackets.

## Joints
- `body.charge_air_cooler.1/.2`: same place, direction and size; `by` the bolts, `open: false` (mounting pad). Brackets now lie flat on the face.
- New: `charge_air_cooler.bolts.1/.2` (thread in the body), `charge_air_cooler.bolt_seat.1/.2` and `charge_air_cooler.nut_seat` (heads and nut on the part).
- New: `body.charge_air_cooler_stay` (weld, same underside of the cross member), `charge_air_cooler_stay.charge_air_cooler` (lug under the stay, held by the nut), `charge_air_cooler_stay.nut` (thread). Reason: the third fastener of the manual needs a stud. Whoever builds the body must keep the flat underside at x 14.9 to 16.7.
- Hose joints unchanged.

## New objects for the app
charge_air_cooler_bolts | Charge air cooler bolts | Two flange bolts that hold the upper brackets of the charge air cooler to the front cross member.
charge_air_cooler_nut | Charge air cooler nut | Flange nut that clamps the lower lug of the charge air cooler to its stud, tightened from below.
charge_air_cooler_stay | Charge air cooler stay | Strap under the front cross member that carries the stud for the lower lug of the charge air cooler.

## Left
Nothing open in the fit check. The stay should be checked on the car.
