// ---- soft top latch caps. Above `export default`:
// The same work on both latches: written for the driver's side, `side` mirrors ids, places and turns.
const topFront = ['roofHeader', 'roofStriker', 'roofStrikerR', 'roofStrikerBolts', 'roofStrikerBoltsR'];
const latchSide = R => {
  const id = p => R ? p + 'R' : p, x = v => R ? [-v[0], v[1], v[2]] : v, ax = v => R ? [v[0], -v[1], -v[2]] : v, hinge = ax([0.9826, -0.092, -0.161]);
  const off = [-0.1722, -1.4756, -0.2075]; // the latch in the hand, below the bow
  // each group of latch parts has its own turning point. deg 0 is shut
  const groups = (open, away) => [[['roofLatchLock'], [4.4528, 3.7627, -13.2701], 0, [0, 0, 0]], [['roofLatchHandle'], [4.4588, 3.6669, -13.1787], 125, [0, 0, 0]], [['roofLatchHook', 'roofLatchNut', 'roofLatchProtector'], [4.4508, 3.6687, -13.2284], 62, [0.0165, 0.0382, 0.079]], [['roofLatchSpring'], [4.3741, 3.6637, -12.8616], -24.1, [0, 0, 0]], ...(away == null ? [] : [[['roofLatchBase', 'roofLatchPins', 'roofCap', 'roofCapScrew'], [4.5, 3.7, -13], 0, [0, 0, 0]]])]
    .map(([parts, pivot, deg, move]) => ({ parts: parts.map(id), pivot: x(pivot), axis: hinge, deg: open ? deg : 0, move: x(move.map((m, i) => (open ? m : 0) + (away ? off[i] : 0))) }));
  return { id, x, groups, name: R ? 'passenger’s' : 'driver’s', view: (from, at) => ({ from: x(from), at: x(at) }) };
};
const latches = [latchSide(false), latchSide(true)];
const fromSeat = s => s.view([3.5, 2.2, -14.6], [4.45, 3.6, -13.05]), inHand = s => s.view([3.3, 3.75, -11.2], [4.32, 2.2, -13.2]), roofOver = ['roofBow', 'roofFabric', 'roofWeatherstrip'];
const phillips = ['Tool', 'Phillips screwdriver, No. 3', 'check'];
const openLatch = s => ({ part: s.id('roofLatchHandle'), do: `Press the lock button on the ${s.name} latch and pull the handle down. Lift the hook off the striker.`, specs: [['Tool', 'By hand']], stuck: ['The lock button is in the round opening behind the handle.', 'Pull the front of the top down with one hand to take the load off the hook.'], view: fromSeat(s), pose: s.groups(true) });
const shutLatch = s => ({ part: s.id('roofLatchHandle'), do: `Hook the ${s.name} latch on the striker and push the handle up until the lock button clicks.`, specs: [['Tool', 'By hand']], stuck: ['Pull the front of the top down with one hand as you push the handle.', 'Don’t force the handle. Open it and check that the cap points straight into the cup of the striker.'], view: fromSeat(s), pose: s.groups(false) });
const fitCap = s => ({
  name: `Fit the ${s.name} cap`, tools: ['Phillips screwdriver, No. 3', 'Phillips screwdriver, No. 2', 'Torque screwdriver, inch-pounds'], supplies: ['Threadlocker, medium strength'],
  steps: [
    { part: s.id('roofLatchScrews'), do: `Remove the 3 screws of the ${s.name} latch. Hold the latch as the last one comes out.`, specs: [phillips, ['Screws', '3']], stuck: ['The screws are tight from the factory. Push hard on the screwdriver as you turn.', 'A JIS screwdriver fits these screws better and slips less.'], view: fromSeat(s), motion: { kind: 'pull', out: [s.x([-0.06, -0.49, -0.07]), s.x([-0.12, -0.98, -0.14])] }, removes: [s.id('roofLatchScrews')] },
    { part: s.id('roofLatchBase'), do: 'Take the latch off the soft top and turn it so the flat side faces you.', specs: [['Tool', 'By hand']], stuck: ['Two small pins on the latch sit in holes in the soft top. Pull it straight off.'], view: inHand(s), seeThrough: roofOver, pose: s.groups(true, true) },
    { part: s.id('roofCapScrew'), do: 'Remove the screw next to the peg. Take off any pieces of the old cap.', specs: [['Tool', 'Phillips screwdriver, No. 2', 'check'], ['Screws', '1']], stuck: ['Keep the screw. It holds the new cap.', 'If the screw is missing, get a short one with the same thread. A long screw hits the latch parts below.'], view: inHand(s), seeThrough: roofOver, motion: { kind: 'pull', out: [s.x([0.05, 0.39, 0.06]), s.x([0.05, 0.3, 0.05])] }, removes: [s.id('roofCapScrew')] },
    { part: s.id('roofCap'), do: 'Slide the new cap over the peg until its hole lines up with the screw hole.', specs: [['Tab', 'On the flat side of the latch'], ['End', 'Squared off']], stuck: ['The cap fits one way only. The hollow end goes over the peg.', 'If it sticks, clean the peg.'], view: inHand(s), seeThrough: roofOver, motion: { kind: 'fit', out: [s.x([0.1, 0.05, 0.6]), s.x([0.05, 0.1, 0.4])] }, fits: [s.id('roofCap')] },
    { part: s.id('roofCapScrew'), do: 'Fit the screw and tighten it until the cap can’t move.', specs: [['Tool', 'Phillips screwdriver, No. 2', 'check'], ['Torque', 'Snug, by hand']], stuck: ['Stop as soon as the screw is snug. The plastic can crack.', 'The screw head must sit below the surface of the cap.'], view: inHand(s), seeThrough: roofOver, motion: { kind: 'fit', out: [s.x([0.05, 0.39, 0.06]), s.x([0.05, 0.3, 0.05])] }, fits: [s.id('roofCapScrew')] },
    { part: s.id('roofLatchBase'), do: 'Hold the latch in place on the soft top, with the cap toward the front edge.', specs: [['Tool', 'By hand']], stuck: ['The two small pins go into their holes first. Then the latch lies flat.'], view: fromSeat(s), pose: s.groups(true, false) },
    { part: s.id('roofLatchScrews'), do: 'Put a drop of threadlocker on the 3 screws. Start all of them by hand, then tighten them.', specs: [['Torque', '38–54 in-lb'], phillips], stuck: ['If a screw won’t start, move the latch a little until the holes line up.'], view: fromSeat(s), motion: { kind: 'fit', out: [s.x([-0.06, -0.49, -0.07]), s.x([-0.12, -0.98, -0.14])] }, fits: [s.id('roofLatchScrews')] },
  ],
});

// ---- inside `export default { ... }`:
  // soft top latch caps
  lowerTop: {
    name: 'Lower the soft top', tools: [], safety: ['topFingers'],
    steps: [
      ...latches.map(openLatch),
      { part: 'roofFabric', do: 'Lower the soft top all the way.', specs: [['Tool', 'By hand']], stuck: ['Fold it only when it’s dry and not stiff from cold.', 'Open both windows first.'], view: { from: [5, 8.4, -27], at: [0, 3.4, -13], wide: true }, removes: topFront },
    ],
  },
  fitCapDriver: fitCap(latches[0]),
  fitCapPassenger: fitCap(latches[1]),
  closeTop: {
    name: 'Close and check the top', tools: ['Ruler, millimeters'], safety: ['topFingers'],
    steps: [
      { part: 'roofFabric', do: 'Raise the top and set its front edge on the windshield frame.', specs: [['Tool', 'By hand']], stuck: ['Guide both caps into the cups of the strikers.'], view: { from: [5, 8.4, -27], at: [0, 3.4, -13], wide: true }, fits: topFront },
      ...latches.map(shutLatch),
      { part: 'roofHeader', do: 'From outside, measure the gap between the windshield frame and the front edge of the top.', specs: [['Gap', '3–7 mm'], ['Height difference', '2 mm or less']], stuck: ['Measure near both latches.', 'If a value is off, do the job “Soft top latch adjustment”.'], view: { from: [3.2, 6.6, -10.4], at: [2.6, 4.0, -12.9] } },
      { part: 'roofFabric', do: 'Push the front of the top up and down by hand. It must not rattle.', specs: [], stuck: ['If one side still moves, shorten the hook on that side half a turn.'], view: { from: [5, 8.4, -27], at: [0, 3.4, -13], wide: true } },
    ],
  },
  adjustLatch: {
    name: 'Adjust the latch', tools: ['Open-end wrench, 10 mm'], safety: ['topFingers'],
    steps: [
      { part: 'roofHeader', do: 'From outside, measure the gap between the windshield frame and the front edge of the top, near both latches.', specs: [['Gap', '3–7 mm'], ['Height difference', '2 mm or less']], stuck: ['The top must be latched on both sides.'], view: { from: [3.2, 6.6, -10.4], at: [2.6, 4.0, -12.9] } },
      { part: 'roofLatchHandle', do: 'Open the latch on the side that is off.', specs: [['Tool', 'By hand']], stuck: ['The driver’s side is shown. The passenger’s side works the same way.'], view: fromSeat(latches[0]), pose: latches[0].groups(true) },
      { part: 'roofLatchProtector', do: 'Lift the plastic protector off the adjusting nut.', specs: [['Tool', 'Fingernail']], stuck: ['It’s brittle. Lift it at the tab.'], view: latches[0].view([3.7, 2.7, -13.7], [4.45, 3.45, -13.0]), motion: { kind: 'pull', out: [[-0.02, -0.05, -0.14], [-0.03, -0.1, -0.28]] }, removes: ['roofLatchProtector'] },
      { part: 'roofLatchNut', do: 'Turn the adjusting nut half a turn.', specs: [['Tool', 'Open-end wrench, 10 mm', 'check'], ['Clockwise', 'Smaller gap, tighter'], ['Counterclockwise', 'Larger gap, looser']], stuck: ['Turn it only half a turn before you try the latch again.'], view: latches[0].view([3.7, 2.7, -13.7], [4.45, 3.45, -13.0]) },
      { part: 'roofLatchProtector', do: 'Turn a corner of the nut toward the protector and press the protector back on.', specs: [['Tool', 'By hand']], stuck: ['The nut must not turn once the protector is on.'], view: latches[0].view([3.7, 2.7, -13.7], [4.45, 3.45, -13.0]), motion: { kind: 'fit', out: [[-0.02, -0.05, -0.14], [-0.03, -0.1, -0.28]] }, fits: ['roofLatchProtector'] },
      { ...shutLatch(latches[0]), do: 'Close the latch and measure the gap again.', specs: [['Gap', '3–7 mm'], ['Height difference', '2 mm or less']], stuck: ['Repeat until both values are in range and the handle closes firmly without force.'] },
    ],
  },
