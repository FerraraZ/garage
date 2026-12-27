# Engine bay, second version (for batch 2)
All bay parts, hoses, pipes and wires at the places measured in the scan, fitted to the second body (body.blend of 10:30 UTC). Made on the live model-src of 26 Dec 10:21 UTC. Only fits together with `incoming/body/second/` and `incoming/clutch-pedal/second/`.

| File | Goes to |
|---|---|
| `remodel.blend` | `model-src/parts/remodel.blend` (115 objects). `remodel_src.blend` and `move_brakes.py` are not needed any more |
| `sys_*.py` | `model-src/model/` |
| `spec/*.json` | `model-src/spec/`. Whole files: live state plus these changes |
| `changes.txt` | What changes in the app: new parts with texts, removed parts, new joints |
| `outside_joints.json` | Joints of the second body to parts outside the bay that no job file has yet |
| `open_points.txt` | What the check still reports for these parts |

Watch out
- `spec/anchors.json` already holds the second body's joints in the bay. Don't put the body's file on top.
- `brake_booster_nuts` and `clutch_master_cylinder_nuts` are in `remodel.blend`: the second pedals have none, their joints name these.
- In the pedals' file `footwell.booster_nut.1` to `.4` need `"open": false`.
- The clamp `air_hose_1_clamp_maf` (`airClampMaf`) is gone, the sensor has its own white ring there. The steps that loosen and tighten it have to become "pull the hose off the sensor" and "push it on".
- Tried without the new gearbox.

Checked with `check_all.sh` (with build) on a copy with the second body: 18 lines of these parts are left, none of them floating, none ending in the air. Every hose meets both its ends and crosses nothing.

Estimates: hidden runs of hoses and pipes, second foot of the fuse box, leg of the valve bracket, second ear of the washer tank, underside of the intake manifold, way of the second brake pipe between master cylinder and pipe joint. The A/C pipe joint: the photo shows it on the front bracket with a pressure switch, the model still has it under the coolant reservoir.
