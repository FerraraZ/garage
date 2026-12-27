# Interior and doors: how the app shows, loads and names them
Same rules for every job outside the engine bay. Replaces earlier advice (`cabin: true`, a viewer patch, a cut in `body`, a group in late.py).
Only the rebuild thread edits shared app files, the engine bay model and the live app.

## 1. What the user sees
**One 3D view of the whole car and one list of all jobs** (the owner, 2026-12-26). There are no separate views for the engine bay, interior or doors. Every part of every file is on show and can be tapped.
Opening a job moves the camera there. What belongs to files the job doesn't list goes see-through when it covers the part of a step. So list every file whose parts must stay solid in `files`.
Finished files, names, coordinates and steps stay valid. `area` stays in the data: it only sets the light and the camera of a step without a view of its own.
Joints: see `connections/RULES.md`. **Everything hangs on a part or joint, not on car coordinates, and shared code is reused, not copied: section 7 there.** It applies to every job.

## 2. Files
Each job outside the engine bay has its own model file. The engine bay loads first, then the others one after another, or at once when a job needs them. Files of parts that aren't on the car yet wait for their job.

| Job folder | File key | Area | Script | Node and part id prefix |
|---|---|---|---|---|
| clutch-pedal | `pedals` | cabin | `model/x_pedals.py` | `pedal_` |
| gauge-cluster | `cluster` | cabin | `model/x_cluster.py` | `cluster_` |
| center-trim | `dash` | cabin | `model/x_dash.py` | `dash_` |
| air-vents | `vents` | cabin | `model/x_vents.py` | `vent_` |
| power-windows | `door` | door | `model/x_door.py` | `door_` |
| windbreaker-speakers | `speakers` | cabin | `model/x_speakers.py` | `speaker_` |
| cupholder | `cupholder` | cabin | `model/x_cupholder.py` | `cup_` |
| roof-latch-clips | `roof` | cabin | `model/x_roof.py` | `roof_` |
| console-lock | `conlock` | cabin | `model/x_conlock.py` | `conlock_` |
| undertray | `undertray` | bay | `model/x_undertray.py` | `tray_` |
| central-locking | `locks` | door | `model/x_locks.py` | `lock_` |
| mirrors | `mirrors` | door | `model/x_mirrors.py` | `mirror_` |

Script names may differ if yours is already written; keys and prefixes may not.
**Size limits (26 Dec, 09:00 UTC, for a computer, replace the phone limits):** up to 8 MB packed .glb per file (about 10.7 MB as base64 text; one published file can't pass 32 MB) and about 700,000 triangles. Textures up to 2048 px where the part is seen up close, shared materials from `base.py` first. The whole car stays under about 10 million triangles; it has 4 million now. Keep the number of separate objects down: what never comes off, moves or gets its own name is one object. Keep the detail you had to cut for the old limit, but nobody rebuilds a finished part just for this.

## 3. Modeling
- Same coordinates as the bay: cm, x = driver's side, y = rearward, z = up, origin unchanged. Rear face of the engine bay firewall is y 57.4. Never re-centre or rescale.
- Work in your own copy of `garage-app/model-src` (start with its README.md). Don't change existing parts. Your script opens `work/solids.blend`, adds objects and saves only its own to `work/x_<key>.blend`.
- Anything that comes off, turns or is adjusted in a step is a separate object, with every fastener. Object origin = its joint or turning axis.
- No cuts in `body`. It is on show together with your parts, so nothing may stick through it. The cabin side of the firewall is its own part (`pedal_firewall`), starting at y 57.4, with its openings.
- Joints: same format as `spec/anchors.json`, in your own `anchors.json`. Either side may be a bay part or another job's part. No part without a joint, nothing floating.
- Shading: bake your file on its own. It is baked again with its neighbours at merge. `model-src/model/export_area.py` does bake, export and packing (`./b.sh model/export_area.py -- KEY`). Objects that come off before others carry `o['late'] = 1, 2, ...` (highest comes off first), so what sits under them isn't baked black.

## 4. Who models what
- **center-trim**: dashboard shell, center panel, console, glovebox, radio, heater panel. Leaves openings for the vents, cluster hood, column and mirror switch.
- **gauge-cluster**: cluster, its hood, steering column, column covers, steering wheel, stalks.
- **clutch-pedal**: pedals, pedal bracket, cabin side of the firewall, toe board, carpet, under-dash parts on the driver's side.
- **air-vents**: vents, rings, their ducts as far as the job needs.
- **mirrors**: both mirrors, their fasteners, the inner garnish over the bolts, and the mirror switch (part `mirror_switch`, `area: 'cabin'`, seated in the dash opening).
- **power-windows**: whole door: shell, trim panel, glass, regulator, motor, handles; and the window switches (area `cabin` if they sit in the console, seated in the center-trim opening).
- **central-locking**: door latches, lock cylinders, lock actuators, rods and knobs, strikers, the lock control unit (area `cabin` if it sits there), and the trunk lock with a plain piece of trunk lid if the job needs it (area `trunk`). Outer and inner door handles stay with power-windows.
- **windbreaker-speakers**: windbreaker, its speakers, mounts and wiring, and only as much of the deck behind the seats as they fasten to.
- **cupholder**: the add-on cupholder and its bracket (both `spare: true`). The console and the screw it shares come from center-trim.
- **roof-latch-clips**: soft top latches and caps, windshield header with its strikers, front bow of the top.
- **console-lock**: storage box lid, hinge, lock and catch. The console body stays with center-trim.
- **undertray**: the tray, its fasteners and the mounting points it needs.
Need a neighbour's part? Name it in `needs-from-others.md`; don't build a second one. For test pictures use a plain block that you don't deliver.

**Shared positions, interior:** center-trim writes `incoming/center-trim/interface.json` first, before detailing: dash surface outline, and for each opening its middle, direction and size (4 vents, cluster hood, column axis, mirror switch, window switches, center panel). Mark each `manual`, `photo` or `estimate`. The others build to those numbers, and tell center-trim if the manual or a photo says otherwise.
**Shared positions, doors:** power-windows writes `incoming/power-windows/interface.json` first: door outline, hinge axis, the mirror mounting face with its bolt holes, and the latch and lock cylinder openings. mirrors and central-locking build to it.

## 5. Data
- parts: usual fields plus `file: '<key>'`. The area follows from the file; add `area` only where it differs.
- jobs: usual fields plus `area: 'cabin' | 'door' | 'trunk'`, `files: ['<key>', ...]` to load, and `shows: [part ids]` for parts of other areas.
- `view` / `seeThrough` as before. Every visible part has details.
- **Tools** belong to the step that uses them: `tools: ['socket14?', 'ratchet', 'torqueFt']`. The ids are in `data/tools.js`, add a missing one there. The app builds the list before the job from the steps, so a procedure has no list of its own. `?` after an id means the size isn't confirmed on the car, and the app shows "Check on car". `[]` means by hand. Leave `tools` out when a step needs none, such as "Wait 5 minutes".
  - Name everything the step really needs: extension, helper, flashlight, jack. A tightening step names the socket and the torque wrench.
  - The manual gives no socket sizes. A size from another source gets a `?`.
- **Torque** is a spec with both units: `['Torque', '28–38 ft-lb (38–51 N·m)']` or `['Torque', '23–30 in-lb (2.5–3.4 N·m)']`. Every step that tightens something has one. If the manual gives none, write `'No value given. Snug, by hand'`, never a guess. `check-data.mjs` checks all of this.
- Views, labels and turning points follow their part. Write them as car coordinates, then run `node next-tools/follow.mjs APP` once (needs `npm i acorn acorn-walk`): it adds `was: { part: [x, y, z] }`, and the view then moves with the part. After changing a view by hand, delete its `was` and run it again. See section 7 of `connections/RULES.md`.
- A model file that belongs to the outer body gets `shell: true` in `data/areas.js`, so Hide body takes it off. A part in it that sits inside the cabin gets `area: 'cabin'`.
- Unconfirmed sizes, torques, locations: "Check on car" tag. No photos, no sources, no chat context in the app.
- `spare: true` on a part that isn't on the car now. It stays out of sight until a step lists it in `fits` or shows it as `part`, and goes again when a step lists it in `removes`.
- **Places** where one of several parts can sit are in `data/fitted.js`, each with its options. The user chooses under "On my car", and a job that fits a part sets it at the end: `installs: 'undertray/regular'` on the job or on one of its `ends`. Resetting a job doesn't take the part off.
- `spare: '<place>'` or `'<place>/<option>'`: the part is on the car while that is chosen. `until`, written the same way, on the part it takes the place of: gone while that is chosen.
- `replaces: ['<old part id>']` on the new part: it sits where the old one was. The old one goes when the new one is on the car, and steps that name it show the new one. The new part keeps its own joints, at the same points, and everything that sat on the old part needs a joint to it. A trim part that gets cut or drilled for a mod is a new part that replaces the uncut one.
- `takesOff: { sport: ['speaker_housing', ...] }` in the place: what comes off the car for good with that option, with nothing in its place. Steps at these parts drop out of other jobs, and a job on such a part is marked as not needed. The mod's own job starts with them on the car and names them in `removes`.
- `poses: { sport: [{ parts: ['seatBack', ...], pivot, axis, deg, move }] }` in the place: stock parts that stay on the car but sit elsewhere with that option, like a seat moved forward for a roll bar. Same form as a step's `pose`, for the driver's side; the passenger's side is mirrored. The mod's own job starts with them in the old place and moves them with a `pose`. A step's own `pose` wins, and is measured from the factory position too, so `deg: 0` puts the part back there. Parts that are joined need one pose for all of them.
- **Mods**: a part that didn't come with the car has one folder, `data/KEY/`, with everything it brings: `index.js` lists its place, model file, parts, details, procedures, jobs, checks, safety texts, and the `group` its jobs have in the list, and one line in `data/mods.js` puts it in the app. No other file in `data/` changes. `data/undertray/` is the example, with two versions. Its 3D sources and joints are in `model-src/jobs/KEY/`.
- What a mod changes, the app works out: the jobs whose steps show the new part (`replaces`), lose a step (`takesOff`) or have a procedure with `ifFitted`. What it can't be together with you write in its place: `clashes: { sport: { 'windbreaker/now': 'The bar sits where its speakers are.' } }`. Once, on one of the two. Most of it follows from the joints of the old part (`graph.py off PART`).
- If the mod is what is on the car today, it is the `now` of its place, and the factory part is the option: the mod has `until: 'place/factory'` and the factory part `spare: 'place/factory'`.
- A procedure that only applies with a certain part on the car: write `{ proc: 'removeUnderCover', ifFitted: 'undertray' }` instead of the plain name in a job's `procedures`.
- **Both sides**: model the driver's side for real. The passenger's side is the same mesh as a mirrored object (scale x -1) with the node name + `_r`. Write parts, views and steps once, for the driver's side, and set `sides: true` on the job. The app then asks "Driver's side / Passenger's side" and mirrors nodes, views, labels and motion. A part that exists once has no `_r`.
- **Held position**: `pose: { parts: [ids], pivot: [x,y,z], axis: [x,y,z], deg: 75, move: [x,y,z] }` on a step, app units, always measured from home (`move` optional). It animates in that step and stays until a later step gives the same parts another pose; `deg: 0` puts them back. For a folded mirror, a lowered window, an open lid.
- Shared procedures, written by the rebuild thread, use them by name: `disconnectBattery`, `connectBattery`. Anything else several jobs need: say so, don't write it twice.
- Cause unknown? The job starts with checks: see `CHECKS.md` beside this file.

## 6. Deliver to `incoming/<job>/`
`x_<key>.blend`, the script, `anchors.json`, snippets (`parts.js`, `details.js`, `jobs.js`, `procedures.js`, `safety.js`), `needs-from-others.md`, `README.md` (counts, estimates, what the manual and the car disagree on), and check pictures. No edits to viewer.js, app.js or shared data files.

## 7. Try it yourself
`garage-app/next/` is the live app with sides, held positions, spare parts and checks built in. Copy it to your own disk (never edit it in place), add your data, put your packed file in `model/<key>.glb.txt` and its line in `data/areas.js`: `<key>: { name: 'dashboard', area: 'cabin', model: 'model/<key>.glb.txt' }` (`name` stands in "Loading ...").
`garage-app/next-tools/`: `node check-data.mjs APP [job]` finds wrong ids, missing nodes, dead ends and loops in the checks. `APP=... node steps-once.mjs JOB OUT [passenger]` takes one picture of every different step and check of your job. `APP=... node see.mjs --job JOB` lists the steps whose highlighted part is hidden, too small or out of the picture; fix those views first. Run all three. Look at the pictures of the steps you changed. Only your own job: don't take or compare pictures of jobs you didn't change, and don't write your own overlap or joint tests, `model-src/check_all.sh` does that.

A step or check takes place where its `part` is: the light follows it. `area` on a step overrides that. A step without a part on a job with sides is mirrored for the passenger's side; if it looks at something that exists once, add `side: 'both'`.
