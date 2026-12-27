// Add to data/procedures.js. raiseWholeCar and lowerWholeCar have nothing specific to the transmission and can be shared by other jobs.
const frontJack = { from: [3.4, -11.5, 8.4], at: [0, -5.6, 0.4] };
const fillView = { from: [4.3, -6.9, -4.7], at: [0.8, -4.8, -6.2] };
const drainView = { from: [4.1, -7.7, -5.2], at: [0.7, -5.1, -6.6] };
const clear = ['catalyticConverter', 'oxygenSensorFront', 'oxygenSensorRear', 'body'];
const plugTool = ['Tool', '24 mm socket or wrench', 'check'];

export default {
  raiseWholeCar: {
    name: 'Raise the car', tools: ['Floor jack', '4 jack stands', '2 wheel chocks', 'Spirit level'], safety: ['wheels', 'stands'],
    steps: [
      { do: 'Park on hard, level ground. Set the parking brake and block the rear wheels.', specs: [['Tool', '2 wheel chocks']],
        stuck: ['Don’t use stands on gravel, grass or a slope. They can sink or tip.'] },
      { part: 'crossmember', do: 'Jack up the front and put a stand under the side sill on each side, behind the front wheel.', specs: [['Jack at', 'Center of the front crossmember'], ['Stands at', 'Side sills']],
        stuck: ['Put each stand under the reinforced part of the sill.', 'Never jack on the flat floor rails. They crush.'], label: [0.4, -5.9, -0.24], view: frontJack, seeThrough: ['body'] },
      { do: 'Jack up the rear and put a stand under the side sill on each side, in front of the rear wheel.', specs: [['Jack at', 'Center of the differential'], ['Stands at', 'Side sills']],
        stuck: ['Lift slowly and watch the front stands. Stop if one starts to lean.'] },
      { do: 'Check that the car sits level, front to back and side to side.', specs: [['Tool', 'Spirit level']],
        stuck: ['Rest the level on the door sill.', 'Change the height of the stands until the car is level.'] },
      { do: 'Push hard on the car from the side. It must not move on the stands.', specs: [['Check', 'All 4 stands flat on the ground']],
        stuck: ['If the car moves, jack it up and set the stands again.'] },
    ],
  },
  lowerWholeCar: {
    name: 'Lower the car', tools: ['Floor jack'], safety: ['stands'],
    steps: [
      { do: 'Jack up the rear, take out both rear stands and lower the car.', specs: [['Jack at', 'Center of the differential']],
        stuck: ['Check that no tools or people are under the car before you lower it.'] },
      { part: 'crossmember', do: 'Block the rear wheels. Jack up the front, take out both front stands and lower the car.', specs: [['Jack at', 'Center of the front crossmember']],
        stuck: ['Open the jack valve slowly.'], label: [0.4, -5.9, -0.24], view: frontJack, seeThrough: ['body'] },
    ],
  },

  drainTransmission: {
    name: 'Drain the fluid', needs: ['raiseWholeCar'], tools: ['24 mm socket and ratchet, or a 24 mm wrench', 'Drain pan, 3 quarts or more', 'Clean rags'], safety: ['exhaust', 'gearOil'],
    steps: [
      { part: 'transFillPlug', do: 'Remove the fill plug before you touch the drain plug.', specs: [plugTool, ['Where', 'Driver’s side of the transmission']],
        stuck: ['If the fill plug won’t come out, stop. Once the fluid is drained, this is the only way to refill.', 'Use a wrench if the exhaust pipe blocks the ratchet.', 'Remove the under cover if it’s in the way.'],
        view: fillView, seeThrough: clear, motion: { kind: 'turn', deg: 300, lift: 0.5 }, removes: ['transFillPlug'] },
      { part: 'transDrainPlug', do: 'Put the drain pan under the drain plug and remove the plug.', specs: [plugTool, ['Where', 'Lower and behind the fill hole']],
        stuck: ['Loosen it with the tool, then turn it out by hand.', 'Push the plug in as you turn it, then pull it away quickly.'],
        view: drainView, seeThrough: clear, motion: { kind: 'turn', deg: 300, lift: 0.5 }, removes: ['transDrainPlug'] },
      { part: 'gearbox', do: 'Let the fluid drain until it only drips.', specs: [['Amount', 'About 1.8 qt']], label: [0.8, -5.22, -6.72],
        stuck: ['Cold fluid is thick and drains slowly. Give it more time.'], view: drainView, seeThrough: clear },
      { part: 'gearbox', do: 'Wipe the drain plug clean and look at what was stuck to it.', specs: [['Normal', 'Fine gray paste'], ['Not normal', 'Metal chips or flakes']],
        stuck: ['Metal chips can mean gear or bearing damage. Have the transmission checked.'], label: [0.8, -5.22, -6.72], view: drainView, seeThrough: clear },
      { part: 'transDrainPlug', do: 'Put a new gasket on the drain plug and screw it in by hand.', specs: [['Gasket', '18 mm']], fits: ['transDrainPlug'],
        stuck: ['If the plug binds, back it out and start again. Don’t force it with a tool.', 'Check that the old gasket isn’t stuck to the transmission.'], view: drainView, seeThrough: clear, motion: { kind: 'turn', deg: -300, lift: 0.5, fit: true } },
      { part: 'transDrainPlug', do: 'Tighten the drain plug.', specs: [['Torque', '20–35 ft-lb'], plugTool],
        stuck: ['If the torque wrench doesn’t fit, use a crowfoot wrench at a right angle to it.'], view: drainView, seeThrough: clear, motion: { kind: 'turn', deg: -90 } },
    ],
  },
  fillTransmission: {
    name: 'Fill the transmission', needs: ['drainTransmission'], tools: ['Fluid transfer pump with hose', 'Torque wrench, foot-pounds'], supplies: ['Transmission fluid, SAE 75W-90, API GL\u20114, 2 qt', '2 plug gaskets, 18 mm'], safety: ['gearOil'],
    steps: [
      { part: 'gearbox', do: 'Pump new fluid into the fill hole until it starts to run out.', specs: [['Fluid', 'SAE 75W-90, API GL\u20114'], ['Total', '1.8–1.9 qt']], label: [0.87, -4.65, -5.97],
        stuck: ['Keep the drain pan under the hole.', 'If it overflows long before 1.8 qt, wait a few minutes, then check that the car is level.'], view: fillView, seeThrough: clear },
      { part: 'gearbox', do: 'Wait until the fluid stops running out of the hole.', specs: [['Level', 'Bottom edge of the fill hole']], label: [0.87, -4.65, -5.97],
        stuck: ['You should feel the fluid with a fingertip at the bottom of the hole. If you don’t, add more.'], view: fillView, seeThrough: clear },
      { part: 'transFillPlug', do: 'Put a new gasket on the fill plug and screw it in by hand.', specs: [['Gasket', '18 mm']], fits: ['transFillPlug'],
        stuck: ['If the plug binds, back it out and start again. Don’t force it with a tool.'], view: fillView, seeThrough: clear, motion: { kind: 'turn', deg: -300, lift: 0.5, fit: true } },
      { part: 'transFillPlug', do: 'Tighten the fill plug.', specs: [['Torque', '20–35 ft-lb'], plugTool],
        stuck: ['If the torque wrench doesn’t fit, use a crowfoot wrench at a right angle to it.'], view: fillView, seeThrough: clear, motion: { kind: 'turn', deg: -90 } },
      { part: 'gearbox', do: 'Wipe both plugs and the transmission dry.', specs: [['Tool', 'Clean rag']], stuck: ['Leaks are easy to see on dry metal.', 'Wipe the exhaust pipe too. Fluid on it will smoke.'], view: { from: [5.2, -8.6, -5.0], at: [0.7, -5.2, -6.2] }, seeThrough: clear },
    ],
  },
  checkTransmission: {
    name: 'Check for leaks', safety: ['exhaust'],
    steps: [
      { do: 'Drive for about 10\u00a0minutes and use every gear.', specs: [['Check', 'Every gear engages']], stuck: ['Stop driving if you hear grinding or whining that wasn’t there before.'] },
      { do: 'Park on level ground, stop the engine and look for drips under the transmission.', specs: [['Look for', 'Drips and wet spots']],
        stuck: ['Slide a sheet of cardboard under the car for a few minutes. Drips show up on it.', 'If a plug leaks, put the car back on stands and check its gasket and torque.'] },
      { do: 'Take the used fluid to a recycling center or parts store.', specs: [['Container', 'Sealed, labeled bottle']], stuck: ['Don’t mix it with coolant or brake fluid. Mixed fluid may be refused.'] },
    ],
  },
};
