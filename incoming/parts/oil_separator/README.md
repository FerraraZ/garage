# oil_separator
Object: `oil_separator`, one piece: canister, two nipples, welded bracket with weld nut and the shank of the strut bar bolt.

From page 5072 (inset): drawn canister with rounded bottom and a lid with rolled seam, bracket welded on with one bolt hole at the top (point D), wide front leg that ends in a small tab with a hole and square nut, closed end and small tongue beside the lid, drain nipple with elbow at the bottom, big hose at the other end. One bolt, 19-25 N m, goes down through the strut bar into the bracket.
From page 5816: canister lies under the passenger's end of the strut bar.
From photo 0223: black, along the arm of the bar, length (about 13 cm), tab under the edge of the bar, elbow towards the front.

Estimates: thickness of the canister (about 5 x 4.5 cm), M8, weld nut, rear leg, weld beads, foot of the bracket.
Forced by the fixed hose joints:
- the upper hose nipple leaves the side wall; in the drawing it is at the lid
- the drain elbow is a U; in photo and drawing it is a short, sharper elbow at the bottom
- the canister covers part of the drain hose seen from the front; in the photo the hose lies in front of it

Joints
- `body.oil_separator` removed, `strut_bar.oil_separator` new: the manual bolts the part to the strut bar, not to the strut bracket.
- `oil_separator.strut_bar_bolt` new: thread of that bolt in the weld nut.
- `oil_separator.hose`, `oil_separator.drain_hose`: same place, direction and size, now absolute because they hung on the removed joint.

Left: the head of the bolt is modeled into `strut_bar`, the shank into this part, so there is no separate bolt object. When `strut_bar` is rebuilt, take the head out of it and the shank out of here and make `oil_separator_bolts` (1 piece). The bar has no hole yet. In the photo that bolt sits further along the arm than in the model.
New objects: none.
