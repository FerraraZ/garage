// lower panel under the dash, driver's side: add inside the object in data/procedures.js only if center-trim does not deliver removeLowerPanel and fitLowerPanel
  removeLowerPanel: {
    name: 'Remove the lower panel', tools: ['Phillips screwdriver'], safety: [],
    steps: [
      { do: 'Remove the panel screw.', specs: [['Tool', 'Phillips screwdriver'], ['Location', 'Under the dashboard, driver’s side']], stuck: ['Move the seat all the way back for more room.'] },
      { do: 'Pull the panel toward you to free its pins, then pull it down.', specs: [['Tool', 'By hand']], stuck: ['Pull close to the pins, not at one corner.', 'Unplug any connector on the panel before you take it away.'] },
    ],
  },
  fitLowerPanel: {
    name: 'Fit the lower panel', tools: ['Phillips screwdriver'], safety: [],
    steps: [
      { do: 'Hook in the upper tabs and press the panel until its pins snap in.', specs: [['Tool', 'By hand']], stuck: ['Plug in any connector you unplugged first.', 'Check that no wires are pinched.'] },
      { do: 'Fit the panel screw.', specs: [['Tool', 'Phillips screwdriver']], stuck: ['Start the screw by hand.'] },
    ],
  },
