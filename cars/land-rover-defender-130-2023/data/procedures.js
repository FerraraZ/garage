// Reusable blocks of steps: id: { name, safety: ['id'], supplies: ['...'], steps: [{ part, do, tools, specs, stuck, view, motion, removes, fits }] }. Example: data/battery/procedures.js
export default {
  checkWheelNuts: {
    name: 'Check the wheel nuts',
    steps: [
      { part: 'frontWheels', do: 'Park on level ground with all four tires down. Set the parking brake and switch the engine off.', stuck: ['Don’t do this with the car on a jack. The wheel would turn with the wrench.'], view: { from: [34, 12, 16], at: [7, 4, -4] } },
      { part: 'frontNuts', do: 'Tighten the nuts of both front wheels crosswise until the wrench clicks.', tools: ['wheelSocket', 'torqueFt'], specs: [['Torque', '103 ft-lb (140 N·m)', 'check'], ['Order', 'Every second nut, twice around']], stuck: ['If a nut turns before the click, it was loose. Go around that wheel again.', 'Stop at the first click. The wrench can’t show a nut that is already too tight.', 'If one nut needs a key, it is a wheel lock. Push the key on squarely.'], view: { from: [26, 9, 9], at: [9, 4.07, 0] } },
      { part: 'rearNuts', do: 'Tighten the nuts of both rear wheels crosswise until the wrench clicks.', tools: ['wheelSocket', 'torqueFt'], specs: [['Torque', '103 ft-lb (140 N·m)', 'check'], ['Order', 'Every second nut, twice around']], stuck: ['If a nut turns before the click, it was loose. Go around that wheel again.', 'Stop at the first click. The wrench can’t show a nut that is already too tight.', 'If one nut needs a key, it is a wheel lock. Push the key on squarely.'], view: { from: [26, 9, -21.22], at: [9, 4.07, -30.22] } },
    ],
  },
};
