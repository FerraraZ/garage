# Computer layout
Built on from-rebuild/ (08:26 UTC). Replaces the phone layout: there is no phone or touch code left in these files.

## Merge
Copy over the app: `index.html`, `app.css`, `js/app.js`, `js/viewer.js`. New files: `data/groups.js`, `lib/three-mesh-bvh.module.js` with its license (MIT, 0.9.1). `data/sets.js` stays yours. No change to the data format.
`data/groups.js`: the hood with its hinge line and what swings with it, and lists of parts that go see-through together (steering wheel, column, covers, stalks). It works before the `exterior` file is in: the hood button only shows once the hood has loaded. In data/areas.js give it `area: 'car'`.

## What is new
- Left: job list with search (jobs, parts, part numbers, wiring), job page, or the current step with the list of all steps under it. Checks list the answers so far.
- Right: part details, over the 3D view. The car doesn't move when a part is clicked, and the step stays.
- Hover shows a part's name. Double-click or F zooms. Right, middle or Shift drag moves the view. All keys: button "Controls".
- "Open hood" (O). In engine bay jobs the hood is off the car.
- The home view always fits everything that has loaded.
- Search trees per mesh (three-mesh-bvh): opening a part from a list took 0.7 to 1.4 s, now 0.1 s; a look under the pointer about 2 ms.
- `side: 'driver'` parts (lock_switch) count as the other side when the passenger's side is worked on, so they fade when in the way.
- Fixed from your copy: `let how = null` in joined() had ended up behind a `//` comment, so opening any part would have failed.

## Tools (next-tools/, already changed)
shoot, steps-once and car now use 1280 x 720; the touch option is gone from serve.mjs. New: `mouse-keys.mjs` (real mouse and keys), `every-page.mjs PART OF` (every page, check, step, circuit and part without drawing: errors, cut-off text), `pic.mjs OUT 'code' ...`.

## Checked
Whole pass at 1280 x 680 with the outer body added: 2135 pages, no errors, nothing cut off. The longest check (centralLocking moduleOut) scrolls inside its step by 33 px. One screw pair of the front bumper gets its label just behind the details. Data is next/ of 07:46 UTC, so run every-page.mjs again on the merged app.
