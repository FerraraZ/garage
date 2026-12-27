# ac_compressor_bracket

## Objects
- `ac_compressor_bracket`: cast frame with ribs, four windows, four lugs for the compressor and a foot on the block.
- `ac_compressor_bracket_bolts`, `ac_compressor_bolts`: new, see below.

## From the manual
- 2840: open cast frame with ribs towards the compressor, four corner lugs, four long compressor bolts (20-30 N m) from the outside.
- The photos do not show this part.

## Estimates
- All sizes, shape of windows and ribs. Number (four), place and M10 size of the bolts to the block: the drawing does not show them.
- No post at the rear between upper and lower lug. The drawing has a closed frame, but in the model only 0.4 cm is left there between the flange of the block and the compressor.

## Joints
- `engine_block.ac_compressor_bracket`: moved to the flat wall of the block (x 10.4) and turned to face it. The old one was slanted and ran into the edge of the block. Held by the new bolts.
- `ac_compressor_bracket.ac_compressor`: unchanged place and size, other joints are measured from it.
- New: `ac_compressor_bracket.ac_compressor.1-4` (the four real faces), `engine_block.ac_compressor_bracket_bolts.1-4`, `ac_compressor_bracket.bolts.1-4`, `ac_compressor_bracket.ac_compressor_bolts.1-4`, `ac_compressor.ac_compressor_bolts.1-4`.

## New objects
ac_compressor_bracket_bolts | A/C bracket bolts | Four bolts that hold the compressor bracket to the engine block.
ac_compressor_bolts | A/C compressor bolts | Four long bolts that hold the A/C compressor to its bracket.

## Left
- fit.py: POOR CONTACT on `ac_compressor_bracket.ac_compressor`. It asks for contact over a disc of 11.3 cm; the real contact is the four lugs.
- `ac_compressor_bolts` has shanks and threads only. The four heads are already part of the `ac_compressor` mesh, which stays, and the compressor has no holes. If the compressor is rebuilt, move the heads to the bolts.
