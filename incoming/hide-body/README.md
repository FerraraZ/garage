# Hide body, instead of See-through
One button (key B) takes off the outer panels, doors, mirrors, soft top and glass, and puts them back.
- Replace js/app.js, js/viewer.js, index.html, app.css and data/areas.js. Delete data/outer.js. Same base as ../follow/stamped/, so take these files instead of the ones there.
- What counts as body: every model file marked `shell: true` in data/areas.js, plus parts held only by those (sun visors, inside mirror, wiring in the doors), found through the joints. New outside parts need nothing extra.
- A part of such a file that sits inside the cabin has `area: 'cabin'` in parts.js, like the mirror switch, and stays.
- A step on the body itself keeps the body on, and the button is away there. A shown circuit always keeps its own parts.
- Parts that go faint by themselves because they block a step work as before (`seeThrough` in the data).
- `next-tools/mouse-keys.mjs` tests the button and needs these files.
