# Step cameras that follow their part
Views, labels, turning points and measuring lines stay written as car coordinates. Beside them stands where the part was when they were made: `was: { oilFilter: [-1.9, -3.85, -1.4] }` (middle of its box, driver's side, app units). The viewer moves all of them by how far the part is from there now. `wide` views and steps without a part stay fixed.

## Merge, right after the big update
1. `js/app.js`, `js/viewer.js` and the new `js/places.js` into the app, before running the script (it reads places.js from APP). They are next/ of 10:40 UTC plus this change. If yours changed since, tell the computer layout thread.
2. `npm i acorn acorn-walk`, then `node follow.mjs APP BASE`. BASE is the last app whose views fitted (next/ of 10:40 UTC). It stamps the data of APP. What is the same in both is measured in BASE and so follows the parts. What was changed or added is measured in APP. `--dry` only prints.
3. It prints a short list of steps to look at: parts with a new shape, views that were moved differently from their part.

Later: run `node follow.mjs APP` after adding a job. What has a `was` is left alone. After changing a view by hand, delete its `was` first.

## Checked, on next/ of 10:40 UTC
- 1218 stamps, 42 entries without a part stay fixed. With nothing moved, the camera of all 862 steps is exactly where it was.
- Doors, locks and 15 engine parts moved by 10 to 20 cm in x, y and z with shift-glb.mjs: all 349 steps on them follow, the others didn't change.
- `cams.mjs OUT.json 0 1` writes every step's camera, for comparing two copies.
Not covered: something that wasn't moved along can now stand in front of the part, and a part with a new shape has a new middle.

`base-1040.tgz`: data and models of next/ of 10:40 UTC, the BASE for the big update. Delete it once that is done.

## For reuse: js/places.js
Plain functions without the 3D library, used by the viewer and by follow.mjs.
- `FIELDS`: the one list of data fields that hold car coordinates. A new field with coordinates is added here once, then the viewer and the script both know it.
- `mapPlaces(o, f)`: a copy of a step, job, cause or part with every point passed through f. `pointsIn(o, field)`: the points of one field.
- `offset(was, stand, id)`: how far a part is from where it was. `follow(o, stand, id)`: the same object at the part's place now.
- `garage.stand` in the page: where every part is now, by part id. In Node, `boxes()` in follow.mjs reads the same from the model files.
