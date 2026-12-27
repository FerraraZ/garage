# Second version of the body (for batch 2)
Made for the final positions: front wheels y 17.7, rear y 244.2, z -45.3. Only fits together with the bay parts at the scan places, wheels, outside, doors version 5 and undertray/second.
- `body.blend`: 26 objects, 372,160 triangles. Replaces `parts/body.blend`. New objects: `cowl`, `front_pillar_left`, `front_pillar_right`.
- `anchors.json`: 356 joints that are new or moved, in car axes (`on` is empty). Same ids as before. Joints that also stand in `jobs/exterior`, `windows`, `undertray`, `chassis`, `wiring` or `pedals`: the newer place wins, they are the same bolts. `removed_joints.json`: ids that are gone.
- `outline.py`: replaces `model/body_if.py`. `scripts/`: replaces `body/*.py`.
- `data.js`: entries for the three new parts, and the panel list to extend.
- `line_paths.json`: paths of the two power steering hoses on the moved steering gear, `air_pipe_5` and `ps_cooler_pipe` round the moved undertray. For whoever refits the lines; the last two were only checked against the undertray.

Limits
- `ac_flexible_hose_lo` has to stay out of x 23.8..33, y -2.6..7.2, z -55..-45.5 (steering gear's valve housing).
- Brake booster shell within radius 9.7 round x 41.9, z -12.4 at the wall. Oil separator inside |x| 41.5 at y 17.6..20.6.
- Shock absorber top nuts sit on z -13.3. The tire clears by 1 cm straight ahead, not steered.
- Pedals of the first version don't fit the moved wall: they need the second pedals (`clutch-pedal/second`).
- Joints `power.*` wait for the wiring. The welds to the rear body are in `rear-body/anchors.json`. At the sill seam (y 84) the pillar foot is up to 1 cm wider than the sill, under the fender.

Checked: `check_all.sh --no-build --with` on a copy of model-src, with these joints: no body part floats, every joint between two body parts holds. Sheets overlap by up to 1.8 mm at the pillar foot. Every other failure belongs to a bay part that is still at its first place.
Estimates: inside of rails, spot welds, pressed holes, clips and small brackets, passenger strut cup.
Checked with `rear-body/` too: floor and rails meet at y 80 within 1 mm, on both sides. `check_all.sh` still calls the welds at the rails and sills open, because it samples a ring there and the ends only butt together.
10:00 UTC: fitted to the second pedals. Steering shaft opening at (35.5, 54.0, -25.75), lock module nut at (49.9, 58.9, -12.4), cowl beam raised on the driver's side, holes `footwell.harness.clip.1` to `.6` and `grommet_kick` closed.
10:06 UTC: underside of both frame rails stays flat 2.4 cm further back, so the upper suspension arm clears it by about 1 cm. The pivot joints of the front arms are out: `chassis/anchors.json` has them.
10:09 UTC: front pillars flat where the dashboard's crossbar is bolted on, two M8 threads there on each side (`dash.crossbar_thread_*`).
10:23 UTC: fitted to exterior/ of 10:19. Ledge of both inner fenders on the underside of the fender's flange, passenger's ledge ends at |x| 66.6. Clip holes for the front splash shields in radiator support and frame rails (`front_splash_shield*.inner.1` to `.3`). Body wall behind the fuse box, passenger's side: x -64.3 to -64.6.
10:30 UTC: splash shield clip hole `.inner.2` moved, `.inner.4` and `.inner.5` added, on both sides, for exterior/ of 10:30.
10:57 UTC: the two tape strips on the radiator support's top panel have clean edges. Only the object `radiator_support` changed, no joints.
