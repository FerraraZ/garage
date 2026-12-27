  // ---- cupholder. Add to data/joins.js if the joints tool doesn't write them from anchors.json
  cup_holder: { on: ['cup_bracket'] },
  cup_bracket: { on: ['dash_console'] },
  cup_screw: { holds: ['cup_bracket'] },
