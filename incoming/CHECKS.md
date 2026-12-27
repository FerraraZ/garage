# Jobs that start with checks
For jobs where the cause isn't known. The user answers one check at a time. Each answer leads to the next check or to a cause, and the cause opens its fix.
The app remembers the place in the checks, as it does for steps, and Back returns to the check before. Only the rebuild thread writes the app code; deliver the data below as `incoming/<job>/checks.js`.

## Data: one entry per job in `data/checks.js`
```js
mirrors: {                                  // same key as in jobs.js
  start: 'listen',
  safety: ['ignitionOff'],   // for the checks only. Tools belong to each check, see AREAS.md
  steps: {
    // a check: one thing to do, one question, 2 to 4 answers
    listen: { part: 'mirrorSwitch', do: 'Switch the ignition on. Move the mirror switch in all four directions.',
      tools: ['helper'], specs: [['Location', 'Left of the center panel']], stuck: ['...'], view: { from: [], at: [] }, seeThrough: [],
      ask: 'What does the mirror do?',
      answers: [['Motor runs, glass jerks or stays still', 'garnishOff'], ['Nothing on either side', 'fuse'], ['Nothing on one side', 'garnishOff2'], ['Moves smoothly', 'fine']] },
    // work needed to reach the next check: runs a normal procedure from procedures.js, then goes on
    garnishOff: { run: 'removeMirrorGlass', to: 'gears' },
  },
  ends: {
    // a cause with its fix: works like a job of its own
    wornActuator: { name: 'Worn mirror actuator', why: 'The motor runs, but the gears slip.', part: 'mirrorActuator', parts: ['mirrorActuator'],
      procedures: ['removeMirrorGlass', 'replaceActuator', 'fitMirrorGlass'],
      after: { ask: 'Does the glass move smoothly in all directions?', no: 'listen2' } },
    fine: { ok: true, name: 'Mirror works', why: 'It moves smoothly in all directions.' },
    none: { name: 'Cause not found', advice: ['Write down what each check showed.', 'Have the wiring to the mirror tested.'] },
  },
  undo: { removeMirrorGlass: 'fitMirrorGlass' },
}
```

## Rules
- Ids in `steps` and `ends` share one namespace. Every answer, `to`, `then` and `no` must name one of them. Every path must end; no loops, except that `no` may go back to a later or repeated check.
- **`none` is required**, and at least one answer must lead to it. Add it as "None of these" wherever the listed answers don't cover everything.
- `procedures` of a fix is the full list, as if nothing was done yet: the app leaves out the ones the checks already ran, and shows those parts as off. So use the same procedure names in `run` and in the fix.
- `undo` names, for each procedure run in the checks, the one that puts it back. If the checks end in `fine` or `none` with parts still off, the app offers those steps.
- After a fix: `after` asks if it's cured (`no` = where to go on). Or `then: 'nextCheck'` goes straight on. Use `then` for measure-and-adjust jobs: measure pedal height; in spec, go to the next measurement; out of spec, adjust, then the next measurement.
- Fixes are also listed on the job page under "Causes", so they can be opened directly.
- Order: quick checks without tools first, then ones that need parts off, most likely cause first.
- Ask what the user can see, hear, feel or measure. Answers are short facts ("Motor silent"), not causes. One action per check.
- Never say a cause is certain when the check only makes it likely: `why` states what was found. "Check on car" on every value or location that isn't confirmed.
- In `jobs.js` such a job keeps `name, area, files, shows, part, parts, view`; `procedures: []`.
- Test every path: draw the tree in your README and list which answers reach each end.
- With `sides: true` on the job the side is chosen before the first check, so the checks don't ask for it.
- When an answer decides the side or the place, put `side: 'driver' | 'passenger' | 'both'` and/or `area` on a check, a `run` step or an end. They override the job for that screen, its procedures and its fix. Without a side, both doors are shown.

## Different versions of the part (factory, aftermarket, printed)
When the same job has other steps for another version, list the versions in `checks.js` as `ends`, without `start` and `steps`. The job page then lists them under your question. The one the user opens has its own parts, tools and steps, and the job continues there next time.
```js
undertray: {
  ask: 'Which undertray do you have?',
  ends: {
    mazdaspeed: { name: 'Mazdaspeed undertray', installs: 'undertray/mazdaspeed', part: 'underTray', parts: ['underTray'], procedures: ['raiseFront', 'prepareUndertray', 'fitUnderCover', 'lowerFront'] },
    regular: { name: 'Regular Miata undertray, trimmed', installs: 'undertray/regular', part: 'trayRegular', parts: ['trayRegular'], procedures: ['raiseFront', 'prepareUndertray', 'markUndertray', 'cutUndertray', 'fitUnderCover', 'lowerFront'] },
  },
},
```
- Put shared steps in shared procedures, so they are written once. `procedures: []` in jobs.js.
- 3D parts that only one version has: `spare: 'undertray/regular'`. Shared ones: `spare: 'undertray'`. After the job only the fitted version is on the car. `until` and `ifFitted` can name a version too. The names are places and options of `data/fitted.js`, see `AREAS.md`.
- A version is only worth it if steps, parts or tools differ. If just the part number differs, give it as a spec. With one version, write a normal job.
- If the choice comes after checks (a broken vent: factory or printed one), make it a normal check: `ask: 'Which vent do you have?'`, one answer per fix.
