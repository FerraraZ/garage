# Wiring: audio, windows, central locking, mirrors
File key `wiring`, 94 objects, 2.77 MB packed. 51 wires, their plugs, fuses, relay, grounds, the interior fuse box, the door speaker amplifier, five taped harnesses with clips. Final car coordinates: never shift these files.

## This version (26 Dec 10:54 UTC, replaces 10:44): for the final places, batch 2
Goes in only together with
- `center-trim/final-place` (10:21), `gauge-cluster` (10:23), `clutch-pedal/second` (10:16, with `lock_module_moved.blend`)
- `body/second`, `rear-body` (10:22: holes for X-07 and in the package shelf wall)
- doors version 5 with mirrors and locks, windbreaker moved by (0, -1.9, +0.7)
- the engine bay fuse box at its scan place, moved by (+7.3, -10.8, +7.9). The three supply wires end in the round outlet under the box at (-58, 36, -7.1). If the box ends up elsewhere, tell this thread.

Steps
1. `wiring.glb.txt` to `model/`.
2. `parts.js` and `details.js` to `data/wiring/`. New part: `wireDashBracket`. New bolt directions and texts. `circuits.js` and `wires.json` are unchanged.
3. `anchors.json` and `x_wiring.blend` to `model-src/jobs/wiring/`, then `regen_joins.sh`.

If a plug, switch or box moves again: x_wiring_parts.py, x_wiring_wires.py, join.py, then `export_area.py -- wiring - 24 0.0001` (`rebuild.sh` runs the last ones). The scripts in `model/` use the paths of the work machine (/root/w).

## From the manual
Pages 3607-3609 (audio with Bose), 3612 (windows), 3613 (locks), 3614 (mirrors), 3606 (keyless), 3576-3578 (power), 3623 and 3625 (grounds), 4628 (amplifier), 6838, 3036, 4101, 4414, 4457 (places): wire colors, pins, fuses, what each wire joins. All 51 wires were compared with the diagrams again by a second script.

## Estimates
Routes, wire lengths, depths, clip places, splice places, which cavity of the radio plug and of the ground connector a wire takes, relay and amplifier brackets, exact ground bolt places.

## In the list without a 3D shape
- Adapter and crimped wires between the radio plug and the Dual radio: "Check on car".
- Keyless control module (behind the glove box) and its two wires to the lock module.
- Two ground wires that run to the front of the engine bay (lock module black/yellow, driver's door black) and their ground points. They can follow once the new body is in.

## Tests, in a private copy with the files above
- verify.py: 51 of 51 wires as in the manual, same colors.
- check-data.mjs: nothing wrong in wiring.
- tap.mjs: all stops of the 13 circuits open and every cabin and rear wire can be clicked, in a 1440 x 900 window. (Its first version assumed a phone screen and reported misses.)
- joints.py with the fuse box at its new place: nothing apart, misaligned or of the wrong size, 1 cut: `wire_i_amp_power` x `wire_i_rear_power`, 0.12 cm, at the taped splice where the two wires join. That is on purpose.
- attach.py with the final dash, pedals, cluster and both bodies: no wiring part floats. The 10:44 files had four loose spots (console ground 0.6 cm off the tunnel, grommet flange no wider than its hole, tape at the branch ends, one mirror wire at its plug), all fixed.
- Contacts: no wire goes through the column support, the pedals, their brackets or the clutch switch cable, at rest or with the clutch or brake pressed. None of the eight wires that crossed the steering column does any more. Only the ignition switch plug touches the column, where it plugs in.
- Lock module: comes out without touching a wire. Closest is the front harness, with less than 0.5 cm for one moment.
- `wire_loom_front` touches the edge of the passenger's kick panel hole.
- Not tested: the other bay parts at their scan places as finally delivered. The engine bay end was checked against today's parts moved by scan_places.json.
