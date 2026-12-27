# Dashboard and console at their final place (file key `dash`), for batch 3
Final car coordinates. **Never run `shift.py` on these files.** Places and moves: `PLACE.md`.

## Merging
On a private copy: `sh run.sh APP SRC` (APP = copy of next/, SRC = copy of model-src). Once per copy, 5 seconds.
It replaces dash (model, .blend, joints, scripts), moves vents and console lid lock, moves only the switch on the dash in mirrors and only the window switch in door, and moves the steps, views, pivots, labels and anchors that belong to them, also the radio views of the speaker job. It works on whatever is in the copy, as long as these parts still stand at the old place (first model + 9 cm). So batch 2 can go in first, but give a newly delivered door or mirrors file its 9 cm first.
Then take the cluster from `incoming/gauge-cluster` (already final) and run `regen_joins.sh`.

## Only together with
- the new gearbox (`incoming/chassis/x_gearbox_new.blend`) and its joint `gearbox.shifter`: a `gearbox`, b `dash_shift_lever`, by `dash_shift_lever_bolts`. The lever's bolts and dust boot are placed on that joint
- gauge cluster, pedals second version, rear body (tunnel hole radius 4.8 at (0, 123.5), pillars for the crossbar), wiring with its new ends
- the parking brake lever, if ready

## New since the first delivery
- `dash_shift_dust_boot`, `dash_shift_lever_bolts` (3): manual p. 2484. Text for parts and details is added by `run.sh`
- `dash_radio_loom` is gone, the wiring replaces it
- The dashboard hangs on its crossbar: the manual (p. 3116) takes it off as one piece with the metal frame. Its 7 bolts (1 at the windshield, 2 at each end, 2 beside the console) are not modeled yet

## Checked in a copy with the new gearbox and cluster
- `check-data.mjs`: all right. Every step of center panel, air vent and console lid looked at, and the switch, fuse and radio steps of mirrors, windows and speakers
- `check_all.sh`, compared with the same check on live: nothing new inside dash, vents, conlock and the switches. What is new hangs on parts still to come: crossbar without pillars, console bracket without the new tunnel, dash wiring at its old place, frame against the new gearbox
- Known: the console brushes the transceiver's big dial by 3 mm on its way up

## Estimates
From photos and scan, 1 to 1.5 cm. Shape of the dust boot, crossbar and its mounts.
