# Soft top latch caps, and soft top latch adjustment
Two jobs in Interior: `latchCaps` (22 steps, both latches in one job) and `latchAdjust` (6 steps). Tried in a copy of `next/` of 2026-12-26: every step looked at, phone size, light theme. check-data: all right for all nine jobs. Not tried on a phone.

## Merge
1. `snippets/*.js`: each file says what goes above and what goes inside the export.
2. `data/areas.js`, files: `roof: { area: 'cabin', model: 'model/roof.glb.txt' },` and copy `model/roof.glb.txt`.
3. `app.patch`, made against next/ and next-tools/. Both jobs need the first change:
   - `pose` on a step may also be a list of poses. Handle, hook and hook spring each turn round their own axis in one step. A single pose works as before.
   - A tap on a passenger's side part that is written as a part of its own (`_r` in its `nodes`) no longer switches the app to the passenger's side.
   - check-data.mjs reads lists of poses.
4. `model/export_area.py` has one new flag: `o['alone']` shades a part only by itself, for parts that are looked at off the car. Use it when `roof` is baked again.
5. Connected parts: from `model/anchors.json` with regen_joins.sh. Not generated here, so these parts show none until then.

## Facts and where they come from
- Cap: Flyin' Miata 29-19000 2003-05, replaces ND30-R1-311, one per latch, squared-off end. The latch has to come off to change it (seller). One screw holds it on the upper face of the latch (seller photos).
- Latch: 3 Phillips screws. 38-54 in-lb, striker bolts 87-130 in-lb (manual 3197). Factory threadlocker on the latch screws (Flyin' Miata latch lock instructions).
- Adjustment: gap 3-7 mm, height -2 to 2 mm, nut clockwise makes both smaller (manual 3195).
- Caps are `spare: 'latchCaps'`: the car has none now.

## Check on car
Screwdriver sizes (No. 3 and No. 2), 10 mm nut, 2 bolts per striker (the manual seems to draw one), whether the small cap screws are still on the latches.

## Estimates in the model
All absolute sizes, taken from the latch photos; height, curve and rake of the windshield header; latch position (x = 45 cm each side); striker shape; the linkage and its angles (handle 125, hook 62 degrees); protector shape. The hook is one rigid piece. No numbers for the cap screw torque were found: the step says snug by hand.
The steps show the lowered top by hiding the windshield frame. The folded top itself is not modeled.
