// Add inside the object in data/jobs.js. `locks` fills the latch and lock switch openings of the door.
export default {
  powerWindows: {
    name: 'Slow or jerky power window', area: 'door', files: ['door', 'locks'], sides: true, part: 'door_regulator', parts: [], view: { from: [-1.2, 1.016, -13.549], at: [7.2, -0.784, -13.349] },
    seeThrough: ['door_trim', 'door_trim_clips', 'door_screen', 'door_pads', 'door_shell'], procedures: [],
    related: [['mirrors', 'The same door trim comes off.'], ['centralLocking', 'The same door trim comes off.']],
  },
};
