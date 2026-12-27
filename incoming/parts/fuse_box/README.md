# fuse_box
Objects: `fuse_box`, `fuse_box_bracket` (with welded stud), `fuse_box_nut` (1), `fuse_box_bracket_bolts` (2).

## From the manual, page 5189
- Names and ratings of the ten fuses (FAN 40A as on the Mazdaspeed), places of the two relays, side latch: two posts with a sprung tongue between them.
- Page 5751 shows only the relay cluster and harness, nothing used for the shape.
## From photo 0223
- Place, size and height of the cover, slopes of its sides, rim, position and size of every printed box, cut corner of the outline, reading directions. The posts, three pads and bars of the latch, the two small ribs above it.
- The upright stud with its nut and the zinc tab at the front left corner.
## Estimates
- Everything below the rim: height and ribs of the housing, floor cover, wire outlet (placed by the harness joint).
- The two hinge hooks at the rear, the two snap pegs in the shelf, the whole bracket behind the stud, number and size of the two bolts in the wall.
- Print: "EGI MAIN" is read from a blurred photo. The title along the right edge ("MAIN FUSE BLOCK") and the small mark in front ("12V") cannot be read; wording is assumed, place and length are from the photo.
- The real box looks turned by 2 to 4 degrees in the photo; the model stands straight. The lower right end of the latch is therefore about 0.3 cm off the photo.

## Joints
- `body.fuse_box` removed, replaced by `body.fuse_box_bracket`: same place and plane, height 2.0 instead of 1.2 because the plate is larger. The box does not touch the body, its bracket does.
- New: bracket to box (tab on the stud under the nut; floor on the shelf with snap pegs), nut and bolts.
- Harness joints: unchanged, only `by` added.

## New objects for the app
fuse_box_bracket | Fuse box bracket | Is bolted to the body wall and carries the main fuse block.
fuse_box_nut | Fuse box nut | Holds the front corner of the main fuse block on the stud of its bracket.
fuse_box_bracket_bolts | Fuse box bracket bolts | Two bolts hold the bracket of the main fuse block on the body wall.
