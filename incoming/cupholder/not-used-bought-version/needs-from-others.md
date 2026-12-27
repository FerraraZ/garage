From center-trim (file `dash`):
- `dash_console`, `dash_console_screw_side_r`, `dash_console_screw_cover_r` as parts with those ids, screw and cover with `axis: [-1, 0, 0]`.
- Screw at (-12.1, 86.5, -35.5) cm, recess 1.8 across, 0.2 deep. Lower edge of the console side at z -38.3 below the screw, rising to the rear by 0.32 cm per cm.
If the screw moves: change `console.side_screw_p` in anchors.json, run model/x_cupholder.py again, export, and move the step views by the same amount.
