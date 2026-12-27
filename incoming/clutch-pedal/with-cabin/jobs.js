// Goes into data/jobs.js. Starts with checks: see checks.js.
export default {
  clutchPedal: {
    name: 'Clutch pedal adjustment', area: 'cabin', files: ['pedals', 'interior'], shows: ['clutchMaster', 'body'], part: 'pedalClutch', parts: [],
    view: { from: [4.4, -2.08, -11.045], at: [4.9, -2.48, -6.445] }, seeThrough: [],
    procedures: [],
  },
};
