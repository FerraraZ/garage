  // ---- oil change. Add inside `export default { ... }` in data/procedures.js
  raiseFront: {
    name: 'Raise the front', tools: ['Floor jack', '2 jack stands', '2 wheel chocks'], safety: ['stands'],
    steps: [
      { do: 'Park on level ground, set the parking brake and block both rear wheels.', specs: [['Tool', 'Wheel chocks']], stuck: ['Put one chock in front of a rear wheel and one behind the other.'] },
      { part: 'crossmember', do: 'Put the jack under the center of the front crossmember and raise the car.', specs: [['Tool', 'Floor jack'], ['Where', 'Center of the front crossmember']],
        stuck: ['Never jack on the floor frame rails. They crush.', 'If the jack doesn’t fit under the car, drive the front wheels onto boards first.'], view: { from: [3.4, -15.5, 8.6], at: [0, -5.6, -0.6] }, seeThrough: ['body'] },
      { do: 'Put a jack stand under each side sill, behind the front wheels. Lower the car onto the stands.', specs: [['Tool', '2 jack stands'], ['Where', 'Reinforced part of each side sill']],
        stuck: ['Push the car sideways by hand. If it moves on the stands, raise it and set them again.'] },
    ],
  },
  drainOil: {
    name: 'Drain engine oil', tools: ['Drain pan, 5 quarts or more', 'Socket for the drain plug, 17 or 19\u00a0mm', 'Rags', 'Gloves'], safety: ['coldOil', 'stands', 'usedOil', 'oilSpill'],
    steps: [
      { part: 'oilCap', do: 'Turn the oil filler cap counterclockwise and take it off.', specs: [['Tool', 'By hand']], stuck: ['Put a clean rag over the opening so nothing falls in.', 'Grip the cap with a rubber glove if it’s tight.'],
        view: { from: [1.6, 3.4, 2.6], at: [0.65, 0.05, -0.91] }, motion: { kind: 'turn', deg: 110, lift: 0.5 }, removes: ['oilCap'] },
      { part: 'oilDrainPlug', do: 'Put the drain pan under the oil pan. Loosen the drain plug with a socket.', specs: [['Tool', 'Socket, 17\u00a0mm', 'check'], ['Where', 'Passenger side of the oil pan', 'check']],
        stuck: ['Try a 19\u00a0mm socket if 17\u00a0mm is too small.', 'Turn it counterclockwise as you face the plug.', 'Use a six-point socket and a longer handle if it’s tight.'], view: { from: [-4.6, -8.2, -1.6], at: [-0.8, -5.75, -3.3] }, motion: { kind: 'turn', deg: 120 } },
      { part: 'oilDrainPlug', with: ['oilDrainWasher'], do: 'Unscrew the plug by hand and let the oil drain until it only drips.', specs: [['Tool', 'By hand'], ['Catch', 'Drain pan']],
        stuck: ['Oil shoots out sideways at first. Keep the drain pan toward the passenger side.', 'Push the plug in as you unscrew it, then pull it away quickly.'], view: { from: [-4.6, -8.2, -1.6], at: [-0.8, -5.75, -3.3] }, motion: { kind: 'pull', out: [[-0.35, 0, 0], [-0.5, -0.35, 0]] }, removes: ['oilDrainPlug', 'oilDrainWasher'] },
      { part: 'oilPan', do: 'Wipe the area around the drain hole clean. Check that the old washer isn’t stuck to the oil pan.', specs: [['Tool', 'Rag']], label: [-0.8, -5.82, -3.4], stuck: ['Pry a stuck washer off with a fingernail or a plastic tool. Metal scratches the seat.'], view: { from: [-4.6, -8.2, -1.6], at: [-0.8, -5.75, -3.3] } },
      { part: 'oilDrainPlug', with: ['oilDrainWasher'], do: 'Put a new washer on the drain plug and screw the plug in by hand.', specs: [['Tool', 'By hand'], ['Washer', 'New, 14\u00a0mm']],
        stuck: ['If the plug binds, back it out and start again. Forcing it damages the threads in the oil pan.'], fits: ['oilDrainPlug', 'oilDrainWasher'], view: { from: [-4.6, -8.2, -1.6], at: [-0.8, -5.75, -3.3] }, motion: { kind: 'fit', out: [[-0.35, 0, 0], [-0.5, -0.35, 0]] } },
      { part: 'oilDrainPlug', do: 'Tighten the drain plug.', specs: [['Torque', '22–30 ft-lb'], ['Tool', 'Torque wrench']], stuck: ['The oil pan is aluminum. Stop at the torque, even if the plug feels loose.'], view: { from: [-4.6, -8.2, -1.6], at: [-0.8, -5.75, -3.3] }, motion: { kind: 'turn', deg: -120 } },
    ],
  },
  removeOilFilter: {
    name: 'Remove oil filter', tools: ['Oil filter wrench, cap style', 'Drain pan', 'Rags'], safety: ['coldOil', 'stands', 'usedOil', 'oilSpill'],
    steps: [
      { part: 'oilFilter', do: 'Put the drain pan under the oil filter. Loosen the filter with the wrench.', specs: [['Tool', 'Oil filter wrench'], ['Where', 'Passenger side, under the intake manifold']],
        stuck: ['Reach it through the right front wheel opening with the steering turned all the way left, or from below.', 'Turn it counterclockwise as you face the end of the filter.'], view: { from: [-5.6, -7.6, -1.9], at: [-1.9, -3.85, -1.4] }, seeThrough: ['crossmember', 'engineMounts', 'steeringGear'], motion: { kind: 'turn', deg: 120 } },
      { part: 'oilFilter', do: 'Unscrew the filter by hand and take it out with the open end up.', specs: [['Tool', 'By hand'], ['Catch', 'Rag under the filter']],
        stuck: ['The filter is full of oil. Keep a rag around it as you take it out.'], view: { from: [-5.6, -7.6, -1.9], at: [-1.9, -3.85, -1.4] }, seeThrough: ['crossmember', 'engineMounts', 'steeringGear'], motion: { kind: 'pull', out: [[-0.45, 0, 0], [-0.5, -0.6, 0.2]] }, removes: ['oilFilter'] },
      { part: 'oilCooler', do: 'Check that the old O-ring came off with the filter. Wipe the mounting surface clean.', specs: [['Tool', 'Clean rag'], ['Where', 'Face of the oil cooler']], label: [-1.47, -3.6, -1.3],
        stuck: ['If the old O-ring is stuck to the surface, peel it off. Two O-rings leak badly.'], view: { from: [-5.6, -7.6, -1.9], at: [-1.9, -3.85, -1.4] }, seeThrough: ['crossmember', 'engineMounts', 'steeringGear'] },
    ],
  },
  fitOilFilter: {
    name: 'Fit new oil filter', tools: ['Oil filter wrench, cap style', 'Torque wrench, foot-pounds'],
    steps: [
      { part: 'oilFilter', do: 'Spread clean engine oil on the O-ring of the new filter.', specs: [['Tool', 'By finger']], stuck: ['A thin film all the way around is enough.', 'Hold the old and new filters side by side. The O-rings must be the same size.'], view: { from: [-5.6, -7.6, -1.9], at: [-1.9, -3.85, -1.4] }, seeThrough: ['crossmember', 'engineMounts', 'steeringGear'], motion: { kind: 'fit', out: [[-0.45, 0, 0], [-0.5, -0.6, 0.2]] }, fits: ['oilFilter'] },
      { part: 'oilFilter', do: 'Screw the filter on by hand until the O-ring touches.', specs: [['Tool', 'By hand']], stuck: ['If the filter binds, take it off and start again.', 'Mark the filter with a pen so you can count the turns that follow.'], view: { from: [-5.6, -7.6, -1.9], at: [-1.9, -3.85, -1.4] }, seeThrough: ['crossmember', 'engineMounts', 'steeringGear'], motion: { kind: 'turn', deg: -120 } },
      { part: 'oilFilter', do: 'Tighten the filter another 1\u00a01/6\u00a0turns.', specs: [['Turn', '1\u00a01/6\u00a0turns after contact'], ['Torque', '8.7–11.5 ft-lb']], stuck: ['1/6 turn is one flat of a hex nut.', 'Wipe off spilled oil now, so a new leak is easy to see.'], view: { from: [-5.6, -7.6, -1.9], at: [-1.9, -3.85, -1.4] }, seeThrough: ['crossmember', 'engineMounts', 'steeringGear'], motion: { kind: 'turn', deg: -300 } },
    ],
  },
  refillOil: {
    name: 'Refill engine oil', tools: ['Funnel', 'Rags'], supplies: ['Engine oil, 4.0 qt'], safety: ['running', 'stands'],
    steps: [
      { part: 'valveCover', do: 'Pour the new oil into the filler opening with a funnel.', specs: [['Amount', '4.0 qt'], ['Oil', '5W-20', 'check']], label: [0.65, 0.05, -0.91], stuck: ['Check that the drain plug and the oil filter are tight before you pour.', 'A high-capacity filter can take a little more. The dipstick shows it later.'], view: { from: [1.6, 3.4, 2.6], at: [0.65, 0.05, -0.91] } },
      { part: 'oilCap', do: 'Fit the oil filler cap and turn it clockwise until it stops.', specs: [['Tool', 'By hand']], stuck: ['Wipe the rim of the opening first so the cap seals.'], fits: ['oilCap'], view: { from: [1.6, 3.4, 2.6], at: [0.65, 0.05, -0.91] }, motion: { kind: 'turn', deg: -110, lift: 0.5, fit: true } },
      { do: 'Start the engine and let it idle. Watch the oil pressure gauge.', specs: [['Watch', 'Oil pressure gauge']], stuck: ['Stop the engine if the pressure doesn’t rise within a few seconds.', 'Don’t rev the engine until the pressure is up.'] },
      { part: 'oilDrainPlug', do: 'Stop the engine and look for oil around the drain plug.', specs: [['Look for', 'Drips and wet spots']], stuck: ['Keep away from the exhaust. It’s hot after a short run.', 'If it’s wet, wipe it dry and check the torque. If it still leaks, drain the oil and fit another new washer.'], view: { from: [-4.6, -8.2, -1.6], at: [-0.8, -5.75, -3.3] } },
      { part: 'oilFilter', do: 'Look for oil around the oil filter.', specs: [['Look for', 'Drips and wet spots']], stuck: ['If it leaks, take the filter off and look for a second O-ring.'], view: { from: [-5.6, -7.6, -1.9], at: [-1.9, -3.85, -1.4] }, seeThrough: ['crossmember', 'engineMounts', 'steeringGear'] },
    ],
  },
  lowerFront: {
    name: 'Lower the car', steps: [
      { part: 'crossmember', do: 'Raise the car off the stands, take the stands out and lower the car.', specs: [['Tool', 'Floor jack'], ['Where', 'Center of the front crossmember']], stuck: ['Check that no tools, rags or drain pan are left under the car.'], view: { from: [3.4, -15.5, 8.6], at: [0, -5.6, -0.6] }, seeThrough: ['body'] },
    ],
  },
  checkOilLevel: {
    name: 'Check the oil level', tools: ['Clean rag'], safety: ['running'],
    steps: [
      { do: 'On level ground, warm the engine up to normal temperature. Stop it and wait 5\u00a0minutes.', specs: [['Time', '5 minutes'], ['Watch', 'Temperature gauge']], stuck: ['The oil needs the 5\u00a0minutes to run back down into the oil pan.'] },
      { part: 'dipstick', label: [1.76, 0, -3.62], do: 'Pull the dipstick out and wipe it clean.', specs: [['Tool', 'Clean rag']], stuck: ['The heat shield beside it is hot. Don’t touch it.'], view: { from: [3.6, 2.6, 0.6], at: [1.75, -0.2, -3.6] }, seeThrough: ['strutBar', 'ventilationPipe'], motion: { kind: 'pull', out: [[0.02, 0.09, 0.05], [0.08, 0.45, 0.26]] } },
      { part: 'dipstick', label: [1.76, 0, -3.62], do: 'Push the dipstick all the way in, pull it out again and read the level.', specs: [['Level', 'Between L and F']], stuck: ['Read both sides. The lower reading is the right one.'], view: { from: [3.6, 2.6, 0.6], at: [1.75, -0.2, -3.6] }, seeThrough: ['strutBar', 'ventilationPipe'], motion: { kind: 'fit', out: [[0.02, 0.09, 0.05], [0.08, 0.45, 0.26]] } },
      { part: 'dipstick', label: [1.76, 0, -3.62], do: 'If the level is low, add a little oil and check again. Then push the dipstick all the way in.', specs: [['Level', 'Between L and F']], stuck: ['Wait a minute after adding oil before you check.', 'Don’t fill above F.'], view: { from: [3.6, 2.6, 0.6], at: [1.75, -0.2, -3.6] }, seeThrough: ['strutBar', 'ventilationPipe'] },
      { do: 'Pour the used oil into a sealed container. Take it and the old filter to a recycling point.', specs: [['Next change', '5,000 miles']], stuck: ['Many auto parts stores take used oil and filters.', 'Change the oil every 3,000 miles in severe use.'] },
    ],
  },
