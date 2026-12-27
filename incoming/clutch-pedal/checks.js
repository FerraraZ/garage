// Goes into data/checks.js. Clutch pedal job.
const pedalSwing = ['pedalPad', 'pedalStopper', 'pedalBushings', 'pedalClevisPin'], pedalSlide = ['pedalClevis', 'pedalPushRod', 'pedalLocknutC', 'pedalMasterPiston'];
const pedalPivot = { pivot: [5.74, -1.051, -6.745], axis: [1, 0, 0] }, pedalAtRest = [5.2, -3.445, -7.603];
const pedalSide = { from: [0.9, -3.3, -7.3], at: [5.2, -3.35, -6.8] }, pedalFaint = ['pedalBrake', 'pedalBrakeBracket', 'pedalBrakeSwitch', 'pedalAccelerator', 'pedalAcceleratorBracket', 'pedalColumnSupport', 'pedalFootrest'];
const pedalGap = { from: [4.93, -3.445, -7.603], to: [4.93, -3.445, -7.603], follow: true }, pedalArm = [5.27, -3.0, -7.1];
const pedalNear = { from: [3.28, -3.2, -8.2], at: [5.13, -3.4, -7.4] };
const pedalFull = { kind: 'swing', ...pedalPivot, deg: -23.5, also: [{ parts: pedalSlide, out: [0, 0, 0.162] }] };

export default {
  clutchPedal: {
    start: 'prepare',
    tools: ['Ruler'], safety: ['pedalPark', 'pedalRunning'],
    steps: {
      prepare: { run: 'preparePedalCheck', to: 'height' },
      height: { part: 'pedalPad', do: 'Measure from the middle of the pad straight across to the carpet on the firewall.', specs: [['Pedal height', '6.89–7.08\u00a0in (175\u2060–\u2060180\u00a0mm)'], ['Floor mat', 'Out'], ['Pedal', 'Not pressed']],
        stuck: ['Hold the ruler level and push its end against the carpet.', 'Measure from the upper surface of the pad, not from its edge.'], view: pedalSide, seeThrough: pedalFaint, measure: { from: [5.2, -3.445, -5.828], to: pedalAtRest },
        ask: 'What is the pedal height?', answers: [['6.89–7.08\u00a0in', 'freePlay'], ['More than 7.08\u00a0in', 'heightOff'], ['Less than 6.89\u00a0in', 'heightOff'], ['Can’t measure it', 'none']] },
      freePlay: { part: 'pedalClutch', with: pedalSwing, do: 'Press the pedal by hand until the push rod touches and measure how far the pad moved.', specs: [['Free play', '0.03–0.12\u00a0in (0.6\u2060–\u20603.1\u00a0mm)'], ['Press', 'Until the push rod touches the piston', 'check']],
        stuck: ['Press with one finger. The pedal moves easily at first, then you feel the push rod touch.', 'Hold the ruler still next to the pad.'], view: pedalNear, seeThrough: pedalFaint,
        motion: { kind: 'swing', ...pedalPivot, deg: -1.8, also: [{ parts: pedalSlide.slice(0, 3), out: [0, 0, 0.012] }] }, measure: pedalGap, label: pedalArm,
        ask: 'How much free play is there?', answers: [['0.03–0.12\u00a0in', 'totalPlay'], ['More than 0.12\u00a0in', 'playOff'], ['Less than 0.03\u00a0in', 'playOff'], ['Can’t feel it', 'none']] },
      totalPlay: { part: 'pedalClutch', with: pedalSwing, do: 'Press the pedal by hand until the clutch resists and measure how far the pad moved.', specs: [['Total free play', '0.20–0.51\u00a0in (5\u2060–\u206013\u00a0mm)']],
        stuck: ['Hold the ruler still next to the pad.', 'Use your hand. Your foot is too strong to feel the change.'], view: pedalNear, seeThrough: pedalFaint,
        motion: { kind: 'swing', ...pedalPivot, deg: -3.2, also: [{ parts: pedalSlide, out: [0, 0, 0.022] }] }, measure: pedalGap, label: pedalArm,
        ask: 'How much total free play is there?', answers: [['0.20–0.51\u00a0in', 'pressed'], ['More than 0.51\u00a0in', 'hydraulics'], ['Less than 0.20\u00a0in', 'hydraulics'], ['Can’t feel it', 'none']] },
      pressed: { part: 'pedalClutch', with: pedalSwing, do: 'Press the pedal all the way down and measure from the pad to the carpet.', specs: [['Distance', '2.68\u00a0in (68\u00a0mm) or more'], ['Measure to', 'Sloped part of the carpet, at a right angle']],
        stuck: ['Have a helper hold the pedal down.'], view: pedalSide, seeThrough: pedalFaint, motion: { ...pedalFull, stay: true }, measure: { from: [5.2, -3.947, -5.983], to: pedalAtRest, follow: true },
        ask: 'How far is the pad from the carpet?', answers: [['2.68\u00a0in or more', 'release'], ['Less than 2.68\u00a0in', 'hydraulics'], ['Can’t measure it', 'none']] },
      release: { part: 'pedalClutch', with: pedalSwing, do: 'Start the engine with the clutch pedal all the way down.', specs: [['Shifter', 'Neutral'], ['Clutch', 'Releases fully'], ['Pedal', 'Returns by itself']],
        stuck: ['The starter only runs with the pedal fully pressed.'], view: pedalSide, seeThrough: pedalFaint, motion: pedalFull,
        ask: 'What happens?', answers: [['Clutch releases, pedal returns', 'fine'], ['Clutch doesn’t release fully', 'hydraulics'], ['Pedal stays down or returns slowly', 'hydraulics'], ['None of these', 'none']] },
    },
    ends: {
      heightOff: { name: 'Pedal height out of spec', why: 'The pad is too close to the carpet or too far from it.', part: 'pedalClutchSwitch', parts: [], view: { from: [4.57, -2.4, -9.6], at: [5.55, -1.2, -7.55] }, seeThrough: ['pedalBrake', 'pedalBrakeBracket', 'pedalBrakeSwitch'],
        procedures: ['preparePedalCheck', 'adjustPedalHeight'], then: 'freePlay' },
      playOff: { name: 'Free play out of spec', why: 'The pedal moves too far or not far enough before the push rod touches.', part: 'pedalPushRod', parts: [], view: { from: [4.57, -2.9, -7.9], at: [5.72, -1.45, -6.5] }, seeThrough: ['pedalBrake', 'pedalBrakeBracket', 'pedalBrakeSwitch', 'pedalBracket', 'pedalClutch'],
        procedures: ['preparePedalCheck', 'adjustFreePlay', 'testClutchPedal', 'fitFloorMat'], after: { ask: 'Are pedal height, free play and total free play all in spec now?', no: 'height' } },
      hydraulics: { name: 'Clutch hydraulics need a check', why: 'Pedal height and free play are in spec, but the pedal or the clutch doesn’t work as it should.', part: 'clutchMaster', parts: [], area: 'bay', view: { from: [5.0, 2.2, -2.2], at: [5.6, -0.7, -5.2] }, seeThrough: [],
        advice: ['Check the clutch fluid level in the engine bay. It must be between MIN and MAX.', 'Have the clutch hydraulics checked for air and leaks.', 'Leave the pedal height and free play as they are.'] },
      fine: { ok: true, name: 'Pedal in spec', why: 'Pedal height, free play and pressed height are in spec. Leave the pedal alone.', advice: ['A gear that grinds has another cause.'] },
      none: { name: 'Cause not found', advice: ['Write down what each check showed.', 'Measure again with a helper and a flashlight.', 'If the starter doesn’t run with the pedal fully pressed, have the starter interlock switch checked.', 'Have the clutch pedal and the clutch hydraulics checked.'] },
    },
    undo: { preparePedalCheck: 'fitFloorMat' },
  },
};
