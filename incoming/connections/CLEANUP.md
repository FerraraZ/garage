# Cleanup after the big update
From the app and model-src of 26 Dec, 10:31 UTC. Nothing here changes before the big update is live. Each item is a change of its own and must leave the app the same for the owner.

## Worth doing, in this order
| What | Who | How we know nothing broke |
|---|---|---|
| Views, labels, turning points, measuring lines, motions and poses follow their part (822 of 851 steps have a view of their own, 145 a held position). Built: `incoming/follow/` | layout thread, merged by the rebuild thread | `cams.mjs` before and after: same cameras |
| **Done, goes live with the Hide body button.** Hood: `pivot` in `data/groups.js` is typed in. The hinge axis has no joint of its own, so it gets a stamp (`was: { hoodHinges: ... }`) like the cameras instead | layout thread, with its data | hood open and closed, one picture each |
| **Ready in one-copy/ (12:04 UTC).** `export_area.py` exists 4 times (model, pedals, cluster, undertray), each a little different. Keep the one in `model/`, take over what the others add | connections | exported files have the same nodes and triangle counts |
| **Ready in one-copy/ (12:04 UTC).** `base.py` a second time in jobs/windows, about 14 lines of diff. Use the shared one | connections | same check |
| **Ready in one-copy/ (12:04 UTC).** Files that lie twice in one job: `door_fit.py`, `door_shape.py` (windows), `hardpoints.py` (chassis). Keep the one in the scripts' folder; `wiring/model/join.py` also imports `door_fit` | connections | the job's script still loads |
| `bw.py` and `build_wires.py` (wiring) share about 60 lines. One imports the other | wiring thread | same wires |

## Done: the graph places the parts (the owner said yes, 26 Dec 11:26 UTC; connections thread, right after the cameras)
Today a joint's point is in car coordinates and the graph only checks it. Then: move a part, and everything it carries comes along with its joints.
- First one real chain on a copy: gearbox, shift lever, boot, console. Shown to work before anything wider.
- Carried means the holding joints from `a` to `b` (`by`), the same chain `graph.py off` already follows. Joints and meshes move together, the cameras follow through their stamps.
- A part that is also held by something that stays (the console sits on the tunnel, not on the gearbox) doesn't move along by itself. The tool names it with the size of the misfit, so it is decided, not guessed. Hoses, wires and boots with one end on each side are named as "to be routed again".
- No new file format: same `anchors.json`, one more command in `graph.py`.

## Only when a part is next touched
- Small shape helpers written again in each job's script (`screw` 18 times, `ring` 17, `slab` 14, `slot`, `hole`, `clip` 7 to 9). The meshes are finished, so moving them to `lib.py` now changes nothing for the owner.
- Scripts that type in positions that also stand in their `anchors.json`: conlock reads none, locks, mirrors and windows read them in one script only.

## Leave
- Steps written in several procedures: looked at on 26 Dec, 12:05 UTC. Jacking builds its steps from shared pieces already, and what is left are about 10 one-line steps that are the same in 2 or 3 jobs (unplug the lock actuator, open the storage box). Sharing them saves nothing and ties jobs together.
- `model-src/spec/anchors.json` in car coordinates: it is the one place where positions belong.
- The first `pull` and the matching `fit` written as two steps: they have their own words and pictures.
- Long lines in `viewer.js`: rewrite only what is changed anyway.

## Engine bay parts and hoses
The remodel thread does its files itself, in one pass with the misfits. Found there:
- `sys_oil_ps_ac.py`, `sys_brake_clutch.py`, `sys_air.py`, `exhaust_side.py` and `turbo_side.py` hold 30 to 130 typed points each. Points along a hose are fine. End points and bolt places should come from `anchors.at` / `anchors.axis`; the turbo already works that way.
- Helpers written twice: `clamps` (air, oil_ps_ac, vacuum_fuel), `fit` (4 files), `stub`, `ring`, `oval`, `slab`, `grommet`, `band`. Only worth one shared version where they do the same thing.
