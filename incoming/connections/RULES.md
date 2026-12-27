# Connections: one graph for the whole car
Parts are the nodes, joints are the links. This is the `anchors.json` system already in use, made to work across files. Finished work stays as it is; section 6 says what happens to it.
All commands run in `garage-app/model-src` (copy the folder to your own disk first, it is slow over the network).

## 1. Every joint
Same entry as in `model-src/spec/anchors.json`, in your job's own `anchors.json`:
`"door.hinge.upper": {"a": "body", "b": "door_shell", "type": "face", "at": [x,y,z], "dir": [x,y,z], "size": 3, "src": "manual 4565", "by": ["door_hinge_bolts"]}`
- `a` carries `b`. `at` is one point shared by both, in car axes (cm).
- `src` starts with `manual`, `photo` or `estimate`.
- **`by`** says what holds the joint. One of:
  - a list of fastener parts: `["subframe_bolts"]`. Each needs a joint of its own (thread, clamp or plug) to what it goes into. A part that grips without being a fastener (a bearing's snap ring, a shaft) may stand there too, that one is not checked.
  - `"itself"`: b clips, screws, plugs or presses in, is squeezed in like a gasket, or runs round like a belt.
  - `"weld"`: never comes apart.
  - `"rests"`: only touches. Never enough to hold a part.
- `type` is one of face, bore, nipple, plug, thread, clamp, weld, rest. Use bore for a ball or pin, plug for a clip.
- `size` of a mount is the rough width of the contact. Only with `pads` or `"open": true` is it compared exactly.

## 2. Joints between two files
- Each joint is written once, by the job whose part is mounted (`b`). Use the neighbour's real object name for `a`.
- Neighbour not built yet? Write the joint anyway. It is listed as waiting, not as a failure.
- Own a big part (body, `door_shell`, `dash_shell`, `pedal_firewall`)? Ask what others expect on it and build to that: `python3 model/graph.py port dash_shell --add FOLDER`
- Joint ids are unique in the whole car. A joint with an id the engine bay already has replaces that one. Ids that should go: `removed_joints.json`, a list.
- Passenger's side: write the driver's side only. `_r` parts get mirrored joints by themselves.

## 3. What counts as attached
The floating crossmember passed because it was four loose pieces that each poked a little into a frame rail. So:
- **One part is one connected piece.** Only a `set`, fasteners or something soft may be several (section 9). One joint is enough for the set, but every piece has to touch a part the set is joined to.
- **Mounted faces lie flat on each other.** Poking into the neighbour (more than 0.15 cm) is a failure.
- **A mount needs something that holds it.** Touching isn't enough.
- **A lever, switch, plug or pin sits in the middle of its opening.** More than 0.3 cm beside it is a failure (NO SEAT), and so is a gap between two parts that should be mounted on each other. `check_all.sh` lists these first, largest gap first.
- **`at`, `dir` and `size` come first, the mesh second.** Don't measure them off your finished part, or the check only confirms what you built.
- Every part has a chain of holding joints to the body. Hoses and wires hold only other hoses, wires and clamps.

## 4. Swapping a part, versions of a part, wires
- **Better model of the same part:** keep the object name and origin and fit every joint in `python3 model/graph.py port PART`. `pads` belong to the old shape, so leave them out or measure them again. Neighbours don't change. If a joint itself is wrong, tell the thread that owns the neighbour and change that one entry.
- **A place takes any part made for it** (the owner likes this idea from BeamNG). The place is the set of points the car already has, for example the undertray's: corner studs and side holes in the frame rails, rear nuts on the subframe, front holes in the air guide. They belong to the car, not to the tray.
- **Another version** (undertrays, cupholders, later a roll bar) is mounted on those same points: same `a`, `at`, `dir` and `size`, joint ids with its own part name. It is a separate part if its shape differs. Both undertrays share one shape, so there only the parts to be cut off are extra. A version that needs a new hole gets a joint for it and a step that drills it.
- Which version is on the car is chosen in the app (`CHECKS.md`, "Different versions of the part"). No new field and no list of mods for now.
- **Loose copy shown in the hand:** name ends in `_off`. It needs no joints.
- **Wires** are parts too: a `plug` joint at each connector, `thread` at a ground. Names start with `wire_`; wires of one bundle may lie against each other. `circuits.json` gives the order of parts in a circuit, and each has to be joined to the next.
- The same joint may stand in the files of both parts if it is identical.

## 5. Before you hand over
Run these once, at the end. While you work, run only the first or second line.
- A new job: `./check_all.sh --no-build --add YOUR_FOLDER` (25 seconds; your folder has `anchors.json` and `x_<key>.blend`). It checks your joints, what your parts touch, and that everything hangs together. First time: `mkdir -p work && cp built/* work/`.
- A remodeled part: `./check_all.sh --no-build --with FILE.blend` (10 seconds).
- Job steps: `node next-tools/check-data.mjs APP JOB`, and one look at the pictures from `next-tools/steps-once.mjs`.
- It must end without NEW lines about your parts. Lines about parts you didn't touch aren't yours.
Not needed: pictures of other jobs, before-and-after comparisons of pictures, overlap or joint tests of your own, the whole engine bay when you didn't change it.

## 6. Parts that are already built
Nobody stops or redoes anything. `python3 model/graph.py fill FILE` adds `by` where the joints already show it and lists what's left. What the new checks found in built parts is in `model-src/spec/known_failures.json` and gets fixed when a part is next remodeled or merged. Known faults may not get worse.

## 7. Everything hangs on a part, code is shared
The owner's standing rule for the whole app, 26 Dec. When a part moves, whatever belongs to it moves along, and nobody edits numbers a second time.
- **Position of a part:** a joint in `anchors.json`. A script reads it from there (`import anchors`: `anchors.at('joint.id')` and `anchors.axis('joint.id')`; a job reads its own file the same way) and doesn't write the same number again. Draw a part in its own frame and put it on its joint, like `model/turbo_side.py`. Bolts, clips and brackets are placed from the joint they sit in, a wire or hose from the joints at its ends.
- **Cameras, labels, turning points, measuring lines and motions:** belong to the part the step is about. Write them in app units as before, and a stamp (`was`) says where the part stood then. The viewer moves them by how far the part is from there now. A script writes the stamps: `incoming/follow/README.md` (goes live after the big update). Never shift views by hand because a part moved.
- **May stay fixed to the car:** views of a whole area, the ground, and the few joints on `body` that everything else starts from.
- **Code:** look in `model-src/model/base.py` and `lib.py` first (screws, bolts, clamps, hoses, lathe and slab shapes, joints). Import them, don't copy the file into your job. Missing something a second job needs too? Put it there with one line on what it does, and tell the connections thread.
- **App:** one component for one thing. No job has code of its own in `app.js` or `viewer.js`; it only has data. Steps that several jobs share are one procedure, used by name.
- **Keep it simple.** No new framework, and nothing gets rebuilt only to be tidier. Finished meshes stay as they are; their scripts change when the part is next touched.

## 8. Moving a part: the graph brings along what hangs on it
Don't shift parts, bolts and joints one by one. On a copy of model-src (cm, x driver's side, y rearward, z up):
- `python3 model/graph.py move gearbox 0,2,0.5` says what comes along, and what stays but touches it and so has to fit again. Changes nothing.
- `python3 model/move.py gearbox 0,2,0.5` does it: joints and meshes, the passenger's side mirrored. Then `./check_all.sh` (with the build when bay parts moved; hoses are routed again there).
- What comes along: every part that nothing else holds to the body. Name more parts to take them too (`gearbox,dash_tunnel` brings the console), `--stay PART` keeps one where it is.
- It is only as good as the joints. A part on two joints, one of them wrong, stays behind. Something that grips but isn't a mount (a latch on its striker) is `"by": "rests"`.

## 9. What kind of part it is
`kinds.json` beside each `anchors.json` says it for every part: `{"solid": ["door_shell", ...], "fastener": [...]}`. The checks read it there and never guess from a name.
- `solid`: one stiff piece. `set`: several loose pieces under one name. `fastener`: bolts, nuts, screws, clips, pins, one or several.
- `soft`: hoses, wires, cables, their connectors and grommets. They bend out of the way and hold nothing stiff. `soft set`: the same in several pieces, also the fittings of a hose. The fittings and clips of a metal pipe are a `set`: they hold it.
- One name still counts: `X_fittings` belong to the line `X`.
- `clamp`: fasteners that sit on something soft and hold only that.
- New job: `python3 model/graph.py kinds FOLDER` writes the list, guessed from the names. **Read it through**: a screw cover is no screw, and a fuse box named `wire_fuse_block` is no wire.
- `graph.py check` names every part that has no kind. Until then it counts as solid.
- The passenger's part is the driver's name with `_r` and needs no entry of its own.
