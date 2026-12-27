# Final place of the dashboard, console and what hangs on them (version 3, 2026-12-26)
Version 3: the model is built, `x_dash.blend`, `anchors.json` and `interface.json` here are final. Against version 2 only the lid row, the rear end, the switch height and the harness clips changed. Vents, lid, mirror switch and window switch at their final place: `n_*.blend` with `anchors_*.json`.
Version 2 replaced version 1: the owner's 150 photos gave the final values (car-scans/photo_layout.md, error 1 to 1.5). Against version 1 the dash face, panel and vents move (0, -4.6, +2.4), the console about -7. The shape of version 1 stays.
cm, x driver's side, y rearward, z up. These are FINAL car coordinates: no shift is added at merge. "First model" = the delivered files before the old 9 cm shift.
Measured on `car-scans/cabin.glb` (version 2) and photo_layout.md: private, no scan mesh in the app. Pictures: `scan_from_the_side.png` (cuts at x), `scan_from_above.png` (cuts at z).

| What | First model | Final | Move from the first model |
|---|---|---|---|
| Center vents, middle | (0, 73.22, .48) | (0, 108.4, 5.4), 6.5 to each side | (0, +35.18, +4.92), direction stays |
| End vents, middle | (+-55.5, 75.0, -1.0) | (+-58.8, 105.3, 2.4) | (+-3.3, +30.3, +3.4), direction stays |
| Center panel plane: origin (top middle of the radio face) | (0, 76.0, -8.0), 22 degrees | (0, 110.9, -3.1), 10 degrees | turned -12 degrees about x, then moved |
| Hazard switch | (0, 74.55, -2.01) | (0, 109.7, 2.9) | as the center vents |
| Gauge cluster frame (cluster.origin) | (31, 88, 4) | (36.0, 97.5, 5.0) | (+5, +9.5, +1) |
| Steering wheel hub (column.hub) | (31, 124, 1), 23 degrees | (35.5, 126.2, 1.2), 22 degrees | |
| Column at y 70 / at y 86 | | (35.5, 70, -21.5) / (35.5, 86, -15.0) | |
| Shift boot | y 88 to 102 | y 120 to 134 | (0, +32, +2.9) |
| Window switch | y 107, z -27 | y 139, z -23.9 | (0, +32, +3.1) |
| Console front edge, side screws | y 84 / 86.5 | y 114 / 116.5 | (0, +30, +2.9) |
| Console lid with its lock (`conlock`) | y 131 to 153 | y 166 to 188 | (0, +35, +.5) |
| Console rear end | y 160 | y 195 | |
| Shift lever on the gearbox: joint `gearbox.shifter` | y 93, z -39 | (0, 123.5, -39), rim radius 3.93 | |
| Shift knob, top | | (-.2, 120.5, -15.1) | |

Crossbar: tube at y 86, z -9, |x| up to 66 (unchanged from version 1). Tab for the pedal thread's column support: face y 84.0, two M8 threads at (31.3, 84.0, -9.5) and (39.7, 84.0, -9.5), unchanged.
Dash top: front edge under the windshield as in version 1 (y 69 in the middle, 84 at the ends), then up to the new height: x -38: y 80, z 10.7; 90, 8.8; 100, 6.5; 105, 3; 106.5, 0; 106.5, -8; 102, -15. x +-58: 80, 11.5; 90, 9; 100, 7.5; 104.5, 4; 107, -3; 107, -9; 103, -13. x 0: 104, 10; 107, 8.5; 109.5, 5; 111, 2, then the center panel.
Instrument hood: upper surface level at z 12 to 13 from y 77 to its lip at y 107; dial faces y 98 to 100; lower edge of the opening z 0.
Ends of the dash |x| 64 to 65. Lower edge of the lower dash about z -18 left and right of the center.
Column mounts on the crossbar: (40.8, 87.97, -10.96) and (30.2, 87.97, -10.96), direction (0, .375, -.928).

Harness clips on the crossbar: (47, 91.0, -8.0) and (25, 91.0, -8.0), behind the tube.
Instrument hood, front edge under the glass: y 77.6 to 78.8, z 7.2 to 8.1 (`cluster_hood.seam_on_pad` in interface.json).
Mirror switch: turned with the new surface, matrix `mirror_switch.move_from_first`. Hole at (18.5, 108.31, -10.2), plug at (17.61, 105.91, -10.30), cable leaves along (-.35, -.93, .06).
Console bracket on the tunnel top: y 134 to 176, x up to 6.3.
