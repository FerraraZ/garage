# Undertray, corrected position (2026-12-26, 07:57 UTC)
Replaces the tray that is live. **Merge together with the new body** (`incoming/body`: rail underside z -37, tabs on the crossmember). With the old body the side bolts end inside the old frame rails.

## Merge
1. `undertray.glb.txt` to `model/` (1.26 MB packed). `anchors.json` and `x_undertray.blend` to the model sources; `removed_joints.json`: the `tray_rail_ends` joints go.
2. checks, details, jobs, parts, procedures, safety .js to `data/undertray/`; joins.js as noted in it.
3. In procedures.js, `const rails = 'body'`: put the frame rails' own part id there, and in the `body` entries of joins.js.
Tested in a copy of the live app: check-data "all right", all 26 steps looked at, with the old body still in.

## What was wrong
The tray was 18 cm too long, 8 cm too far forward, and its side walls 10 cm too low. Now solved from two photos together (loose part from above, fitted on an NB from below; model/photo_cameras.py). A third photo gives the same distances to the steering rack and the bumper's lip.
- `tray_rail_ends` is gone: the tray bolts straight to `frame_rail_left/right`.
- `tray_air_guide` is now the ribbed plastic panel between tray and bumper. `tray_panel_bolts` (3) hold it to `front_bumper_cover`, tabs at x -26.42, 0, 26.42, y -55.85, z -56.23.

## Position, settled
The tray stays on the rails' and crossmember's bolt points (incoming/body/outline.py). The bumper stays where the scan and photos put it (incoming/exterior). Only the ribbed panel spans the gap: 16.7 cm from the tray's front bolts to the tabs, about 11.4 cm on the photographed car. It fits x_exterior.blend: bolts line up, lip clears by 0.6 cm, at most 0.1 cm into the rounded roots of the tabs. If crossmember or rails move, the tray moves with them.

## Bolt points (cm, driver's side)
Front (-30.5 / 0 / 23.5, -39.2, -63.2); corner stud (42.4, -42.0, -43.0); side (43.4, -26.5, -37) and (43.4, -12.8, -37); rear (24.2, 5.4, -59.0).

## Checks (./check_all tools, with stand-ins for rails, crossmember and bumper: model/x_rails_standin.blend)
graph: 0 faults. attach: no tray part loose or poking in. joints: no tray joint fails. What still touches the tray, not the tray's fault:
- `ps_cooler_pipe` goes 0.3 cm through the driver's wing. New path points in lines.json (index: x, y, z): 3: 39.9,-18.0,-58.0; 4: 38.5,-22.0,-57.9; 5: 37.1,-28.0,-57.8; 6: 35.8,-32.2,-58.8; 7: 33.6,-34.3,-60.0; 25: 33.0,-34.1,-57.3; 26: 34.6,-30.4,-56.9; 27: 36.0,-25.0,-56.7.
- `air_pipe_5` runs inside the new passenger's rail from y -44 to -11 and touches a side bolt. It has to pass under the rail; the opening in the tray's wing is cut for that.
- `front_bracket` reaches 0.4 cm below the new passenger's rail.
- Stabilizer bar (incoming/chassis/x_front_corner.blend): the wing has a round notch behind the rear side tab, 0.8 cm clear all round. If the bar moves, the notch moves (side_outline in x_undertray.py).
- `air_pipe_4` clears the opening by 1.2 cm.

## Estimates
Positions are good to about 2 cm across, 3 to 4 cm at the front corners. The scan doesn't show the underside, so it can't confirm the tray itself. The missing 5 cm sit in the ribbed panel's length: tray and crossmember may be off against the nose by about that much. Fastener counts are for the regular tray; for N115-56-111A unconfirmed.
Rebuild: model/x_undertray.py, then `export_area.py -- undertray - 48 0`.
