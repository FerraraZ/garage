# Footwell cupholder, install job
Key `cupholder`, prefix `cup_`, area cabin. 6 steps, 3 objects, 0.21 MB. The large version is modeled.
- State: tested in a copy of `next/` with a stand-in console (check/steps-with-stand-in-console.jpg). check-data: all right. NOT yet tested with the real `dash` file. Not ready to merge until then.
- Open: The owner may print another cupholder for the same screw. Then the cup and bracket models change; steps 1, 2 and 6 stay.
- Kit: 1 cupholder, 2 identical brackets, 2 screws. One bracket and one screw are fitted, the others are spares and not modeled.
- Sizes: inside 8.9 wide and 8.9 high from the maker; bracket 2.84 x 6.80 and screw 2.3 long measured from photos; wall, plate thickness and clearances estimated.
- Checks: closed meshes; cupholder slides 8 cm up with 0 crossings; nearest gap to the console plane 0.07 cm.
- The manual's console drawing (4526) shows the side screw but not its plastic cover. Two sellers' instructions mention the cover.
- `x_cupholder.py` goes in `model-src/model/`, `anchors.json` is its `spec/cup_anchors.json`. Pivots: use the joints, not node positions in the packed file.
- joins.js is written by hand; regenerate it from the joints if the tool covers this file.
