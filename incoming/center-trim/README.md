# Center panel, airbag switch and lighter
File key `dash`, 39 objects, 144,774 triangles before packing, 1.61 MB packed. Job `centerPanel` with two versions: `factory` (64 steps) and `measure` (46 steps).

## Procedures
`removeConsole`, `refitConsole`, `removeCenterPanel`, `removeTransceiver`, `inspectAirbagPlug`, `fitHeaterCovers`, `buildCenterPanel`, `fitCenterPanel`, `checkAirbagSwitch`, `measureConsoleGap`, `measureCenterPanel`, `refitCutPanel`; for other jobs `removeRadio`, `fitRadio` (battery and connectors stay connected), `removeLowerPanel`, `fitLowerPanel`.

## Counts from the manual
Console 5 screws (4526). Center panel 2 screws, 4 side clips, 2 top clips (4514). Airbag switch connector 8 places, 6 wires, 2 bulbs (3617, 4686, 4689). Lower panel 1 screw (3119). Heater panel end covers 2 (4964).

## Estimates
Place of the whole dash and its 22 degree tilt, depths behind the panel, screw and clip places, transceiver bracket, its cable and screws, radio plugs, loom paths, dashboard ends. Proportions of radio, heater panel, transceiver, vents and console front are fitted to the two photos (about 0.5 cm).

## Open: compared with the cabin scan (car-scans/README.md, 2026-12-26)
Nothing changed yet. Set all of these once, after a tape measurement on the car.
- Place: center vents near y 113 (108 to 118) in the scan, 73.2 here, 82.2 after the 9 cm shift. The 9 cm shift is not final.
- Width: end vents about 61 cm from the middle, here 55.5. The dashboard (`dash_shell.py`) needs widening.
- Steering wheel badge: 37 cm to the driver's side and 18.5 behind the center vents. The model has x 31 and 51 behind.
- Shift boot and window switches against the vents: close to the scan.
- Check again against `incoming/clutch-pedal/x_pedals.blend` once the place is set. Before the shift these cross: `dash_crossbar` x `pedal_column_support` (29.8, 79.6, -15.2), `dash_tunnel` x `pedal_firewall` (-5.8, 109, -38), `dash_console` x `pedal_firewall` (2, 133, -35), and `dash_lower` touches the pedal harness. If one remains and the pedal part is easier to change, tell the clutch pedal thread where it has to go.
- Scan sizes are good to about 3%. Not for a printed insert. The scan is private: no meshes from it in the app.

## Not confirmed on the car
- Whether the airbag switch connector is still there and unchanged. By the wiring diagram an unplugged switch reads the same as ON, so the job treats the passenger airbag as live.
- Whether the ignition key turns a replacement switch. Phillips size. How the transceiver is fastened and where its main unit is. How the radio is held.
- Part number of the heater panel end covers: not found.

## Tests
- `check-data.mjs`: no fault from this job. All steps of both versions looked at, with cluster, door and conlock loaded.
- `x_dash.py`: 0 overlaps between closed parts. Connection check: open are only the joints to the body (`tunnel.body`, `dash.crossbar_l/_r`), which close or need setting after the 9 cm shift.
- Build: `dash_shell.py`, `dash_panel.py`, `dash_console.py`, then `x_dash.py`, then `export_area.py -- dash - 24`.

## Transceiver
It comes out for good, with main unit, power cable, fuse holder and antenna. Only its front panel and one cable are modeled; the places of the rest are not known.
