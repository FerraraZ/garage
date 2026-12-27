# Structure round the engine bay: ready to merge
Firewall and floor, frame rails, inner fenders, strut towers and brackets, radiator support, front crossmember with crossbar, engine mounts, steering gear. 23 objects, about 1.9 MB of the packed file. With the 16 remodeled parts the bay is 19.2 MB (15.3 today), another 2.3 MB for those.

## Merge
`model-src/` holds the changed files of garage-app/model-src, made from its state of 26 Dec 07:43 UTC. Check `diff` first in case yours is newer: only these joints, lines and registers differ.
1. Copy `model-src/` over garage-app/model-src and run `./check_all.sh`. The bay then has this body AND the 16 parts of incoming/parts (`parts/remodel.blend`, loaded at the end of model/solids.py). The parts of the old versions in solids.py can go afterwards.
2. In the same step: undertray (its points are unchanged, its new way for ps_cooler_pipe is in), chassis front corner, bumper of incoming/exterior. All were checked together with this body.
3. App data: `data.js` has names, texts, and the lists for see-through (`bodyPanels` where jobs say 'body', `crossmemberSet` where they say 'crossmember').

`scripts/` made the merge (paths of a work copy, only for reading). `body/*.py` build each part: `./b.sh body/NAME.py` writes body/out/NAME.blend (make the folder first), all numbers of shared edges are in model/body_if.py.

## Update 08:20 UTC: for all 32 remodeled groups
`model-src/parts/body.blend` is new: holes for the brake pipe joint, fresh-air duct bolt, coolant reservoir, purge canister, front, duct and A/C joint brackets. Same outline, so it also fits what you merged before; only inner fenders, passenger's rail and firewall changed. `joints_32_groups.json`: every joint of the 32 groups with its carrier and contact places measured on this body (null = joint goes). Headlamps in it are `headlamps/first_version`; the new ones need mounts that come in the second pass.
Checked: 1048 joints, 2 not perfect. Left: coolant_reservoir .11 into the inner fender at (-71.3, 15.2, -12.3), clutch_release_fork .12 into the firewall at (-16.5, 55.9, -47.3). `remodel.blend` here still has the first 16 groups only.

## Clutch master cylinder and brake booster to the scan's places
The firewall cuts its holes from the joints. Move `body.brake_booster*` (x -8.2) and `body.clutch_master_cylinder*` (x -4.3) in spec/anchors.json, move the two parts, run `./b.sh body/firewall.py` (4 s) and put its `body` into parts/body.blend (`body/pack_blend.py` packs everything in body/out). Tried. Nothing else is moved: the lines at booster and cylinders need new ends.

## Checks, all together
Bay: 3 findings in check.py, 4 in joints.py, none on the crossmember. Left:
- fresh_air_duct: its end sits 3.3 cm off the port of the new air cleaner case (duct path or case, remodel thread).
- brake_master_cylinder: one open tube end at (55.2, 44.6, -10.1) (remodel thread).
- air_hose_5_clamps cut .13 into air_pipe_3.
- body.abs_unit_body_bracket, body.purge_canister, body.air_pipe_3.2: contact .3 to .4 off the middle of the joint.
Chassis: arms, bolts and hose joints list the thickness and place of a stand-in, so they need measuring again on this body. `front_brake_hose.body:r` needs its own joint on inner_fender_right. Passenger spring and shock mount touch the tower by up to .3, wheels still cut the inner fenders by up to 1.7: both end when towers and wheels move to the scan.
Tray cover and stabilizer cross by .6 at (0.9, -8.5, -44.4). Headlamps and bumper cover cross by 2.1 at (57, -40, -23).
Front bracket, pulsation damper and purge canister are the old shapes with legs shortened to the new rail top (z -27.5), until their new models come.

## From the manual, estimates, limits
Bolt counts and way of mounting: pages 4536 (crossmember), 6301 (mounts), 5101 (steering gear). Radiator support bolts: 10, estimate. Shapes from the manual's drawings and the photos; the inside of the rails, spot welds and pressed holes are estimates. Nothing was measured from other cars' models, and no scan is inside.
Positions are today's. The scan puts the strut towers at |x| 49, y 20.7 (here 54, 24.4). Second pass, together with the wheels: towers, brackets, radiator support, ledges, firewall, toe board bend, floor height.

Second pass: `scripts/work-copy.tgz` is the whole work copy (scripts and joints, no .blend files).
