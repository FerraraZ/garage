  // ---- cupholder. Add inside `export default { ... }` in data/procedures.js
  fitCupholderBracket: {
    name: 'Fit the bracket', tools: ['Phillips screwdriver', 'Small flathead screwdriver', 'Masking tape'], safety: [],
    steps: [
      { part: 'dash_console_screw_cover_r', do: 'Pry the round screw cover off the passenger side of the center console.', specs: [['Tool', 'Small flathead screwdriver'], ['Where', 'Front lower corner of the console']],
        stuck: ['Slide the passenger seat all the way back for more room.', 'Wrap the screwdriver tip in tape so it doesn’t mark the console.', 'If the cover is missing, go to the next step.'],
        view: { from: [-3.6, -2.7, -10.3], at: [-1.2, -3.5, -8.65] }, motion: { kind: 'pull', out: [[-0.25, 0, 0], [-0.7, -0.15, -0.3]] }, removes: ['dash_console_screw_cover_r'] },
      { part: 'dash_console_screw_side_r', do: 'Unscrew the console side screw and take it out.', specs: [['Tool', 'Phillips screwdriver']],
        stuck: ['Push hard as you turn so the screwdriver doesn’t slip out of the head.', 'Keep the screw and its cover. They go back in if you remove the bracket.'],
        view: { from: [-3.6, -2.7, -10.3], at: [-1.2, -3.5, -8.65] }, motion: { kind: 'turn', deg: 340, lift: 0.5 }, removes: ['dash_console_screw_side_r'] },
      { part: 'cup_bracket', do: 'Hold the bracket over the screw hole and hook its ledge under the lower edge of the console.', specs: [['Tool', 'By hand'], ['Position', 'Rounded end up, LHD\u00a0P toward the console']],
        stuck: ['The round boss on the back sits in the screw recess.', 'The kit has two identical brackets. Use one and keep the other as a spare.'],
        view: { from: [-4.0, -3.0, -10.6], at: [-1.3, -3.6, -8.65] }, motion: { kind: 'fit', out: [[-0.35, -0.12, 0], [-1.1, -0.4, -0.4]] }, fits: ['cup_bracket'] },
      { part: 'cup_screw', do: 'Fit the screw from the kit and tighten it until the bracket doesn’t move.', specs: [['Tool', 'Phillips screwdriver'], ['Torque', 'Snug, by hand']],
        stuck: ['Stop as soon as the screw is snug. The hole strips easily.', 'Start the screw with your fingers so it goes in straight.'],
        view: { from: [-3.8, -2.8, -10.4], at: [-1.3, -3.55, -8.65] }, motion: { kind: 'turn', deg: -340, lift: 0.6, fit: true }, fits: ['cup_screw'] },
    ],
  },
  fitCupholder: {
    name: 'Fit the cupholder', tools: [], safety: [],
    steps: [
      { part: 'cup_holder', do: 'Slide the cupholder straight down over the bracket until it stops.', specs: [['Tool', 'By hand']],
        stuck: ['Line up the slot on the back of the cupholder with the rounded top of the bracket.', 'Lift the cupholder straight up to take it off when a passenger needs the legroom.'],
        view: { from: [-5.4, -1.2, -11.6], at: [-1.6, -3.5, -8.65] }, motion: { kind: 'fit', out: [[0, 0.75, 0], [-0.6, 0.9, -0.3]] }, fits: ['cup_holder'] },
      { part: 'cup_holder', do: 'Pull the cupholder gently from side to side. It must not come loose.', specs: [['Tool', 'By hand']],
        stuck: ['If it moves with the bracket, lift the cupholder off and tighten the screw a little.'],
        view: { from: [-5.2, -1.9, -11.2], at: [-1.6, -3.5, -8.65] } },
    ],
  },
