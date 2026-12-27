// Goes into data/procedures.js. The three lists below go above `export default`; clampTool and size are already there.
const clampTool = ['Tool', 'Hose clamp pliers'];
const size = ['Size', '', 'check'];
const front = ['radiator', 'radiatorCap', 'fans', 'condenser', 'intercooler', 'reservoir', 'reservoirHose', 'upperRadiatorHose', 'lowerRadiatorHose', 'airHose8', 'airPipe5', 'airPipe3', 'throttleHose', 'throttleElbow'];
const hoses = [...front, 'tee', 'thermostat', 'bypassHose', 'vacuumHose', 'wastegateTee', 'wastegateValve', 'wastegatePressure', 'wastegateActuator'];
const open = [...hoses, 'engineHarness', 'frontHarness', 'headlampHarness', 'psCooler', 'acLow', 'body', 'crossmember'];
const pump = [...hoses, 'waterInlet', 'steeringGear', 'crossmember', 'body'];
const whole = { from: [0.4, -0.4, 6.9], at: [0.07, -2.75, 0.1] }, cams = { from: [0.1, -0.7, 4.0], at: [0.1, -1.5, 0.05] }, marks = { from: [0.1, -1.1, 3.0], at: [0.1, -1.5, 0.05] }, crank = { from: [0.5, -3.7, 3.4], at: [0.07, -4.4, 0.1] }, turning = { from: [0.5, -3.6, 5.2], at: [0.07, -4.3, 0.1] }, middle = { from: [0.3, -2.1, 3.7], at: [0.07, -2.75, 0.1] };
const off = (y = 1.2, z = 1.4) => [[0, 0, 0.45], [0, y, z]];
const pumpPulley = [[0, -0.085, 0.04], [0, -0.1, 1.6]]; // down first: the thermostat housing overhangs the rim

export default {
  removeUnderCover: {
    name: 'Remove under cover', tools: ['Jack and jack stands', 'Socket set, metric'], safety: ['stands'],
    steps: [
      { do: 'Raise the front of the car and set it on jack stands.', specs: [['Tool', 'Jack and jack stands']], stuck: ['Push on the car before you go under it. It must not move.'] },
      { do: 'Remove the under cover from below the engine.', specs: [size], stuck: ['Skip this step if the car doesn’t have one.'] },
    ],
  },
  fitUnderCover: {
    name: 'Fit under cover', safety: ['stands'],
    steps: [
      { do: 'Fit the under cover below the engine.', specs: [size], stuck: ['Skip this step if the car doesn’t have one.'] },
      { do: 'Lower the car.', specs: [['Tool', 'Jack']], stuck: ['Take all tools out from under the car first.'] },
    ],
  },
  checkEngineOil: {
    name: 'Check engine oil',
    steps: [
      { part: 'dipstick', do: 'Check the engine oil level.', specs: [['Level', 'Between L and F']], stuck: ['Wipe the dipstick, push it all the way in, then pull it out and read it.'], label: [1.76, 0, -3.62], view: { from: [3.6, 2.6, 0.6], at: [1.75, -0.2, -3.6] }, seeThrough: ['strutBar', 'ventilationPipe'] },
    ],
  },
  checkFront: {
    name: 'Check front of engine', safety: ['running'],
    steps: [
      { part: 'timingCoverUpper', with: ['timingCoverMiddle', 'timingCoverLower'], do: 'Run the engine and watch the belts and pulleys turn.', specs: [['Look for', 'Wobble or rubbing'], ['Listen for', 'Slapping or scraping']], stuck: ['If you hear slapping or scraping, stop the engine and check the timing belt.'], label: [0.07, -2.5, 0.2], view: whole, seeThrough: open },
      { part: 'valveCover', do: 'Stop the engine and look for oil around the valve cover and below the timing belt covers.', specs: [['Look for', 'Drips and wet spots']], stuck: ['If the valve cover leaks, check the gasket and the bolt torque.'], view: { from: [1.6, 2.0, 4.6], at: [0.05, -0.8, -0.8] } },
    ],
  },

  removeStrutBar: {
    name: 'Remove strut tower bar', tools: ['Hose clamp pliers', 'Socket set, metric'], safety: ['cold'],
    steps: [
      { part: 'coverHose', do: 'Slide the clamp back and pull the ventilation hose off the valve cover.', specs: [clampTool, ['Where', 'Driver’s side of the valve cover']],
        stuck: ['Twist the hose to break it loose before you pull.'], view: { from: [3.4, 2.4, 1.2], at: [1.2, -0.2, -1.6] }, seeThrough: ['airPipe1', 'airHose3'] },
      { part: 'separatorDrain', do: 'Slide the clamp back and pull the oil separator drain hose off the breather pipe.', specs: [clampTool, ['Where', 'Passenger side, under the strut tower bar', 'check']],
        stuck: ['Follow the hose down from the bottom of the oil separator.'], view: { from: [-5.6, 2.0, -0.2], at: [-3.9, -0.7, -2.2] } },
      { part: 'strutBar', with: ['ventilationPipe', 'ventilationHose', 'separatorHose', 'oilSeparator', 'separatorDrain', 'ventBranch', 'coverHose'], do: 'Remove the bolts at both ends and lift the strut tower bar out with its pipe and oil separator.', specs: [['Bolts', '2 at each end'], size],
        stuck: ['Check that no hose is still attached before you lift.'], view: { from: [0, 5.2, 6.0], at: [0, -0.2, -2.0] }, motion: { kind: 'pull', out: [[0, 0.5, 0], [0, 2.4, 0.4]] },
        removes: ['strutBar', 'ventilationPipe', 'ventilationHose', 'separatorHose', 'oilSeparator', 'separatorDrain', 'ventBranch', 'coverHose'] },
    ],
  },
  fitStrutBar: {
    name: 'Fit strut tower bar', tools: ['Torque wrench, foot-pounds'], supplies: ['New clamps for the strut tower bar hoses'],
    steps: [
      { part: 'strutBar', with: ['ventilationPipe', 'ventilationHose', 'separatorHose', 'oilSeparator', 'separatorDrain', 'ventBranch', 'coverHose'], do: 'Set the strut tower bar in place and tighten the bolts at both ends.', specs: [['Torque', '12–16 ft-lb'], ['Bolts', '2 at each end']],
        stuck: ['Start all the bolts by hand before you tighten any of them.'], view: { from: [0, 5.2, 6.0], at: [0, -0.2, -2.0] }, motion: { kind: 'fit', out: [[0, 0.5, 0], [0, 2.4, 0.4]] },
        fits: ['strutBar', 'ventilationPipe', 'ventilationHose', 'separatorHose', 'oilSeparator', 'separatorDrain', 'ventBranch', 'coverHose'] },
      { part: 'separatorDrain', do: 'Push the drain hose onto the breather pipe and fit a new clamp.', specs: [clampTool, ['Where', 'Passenger side, under the strut tower bar', 'check']],
        stuck: ['Push the hose on until it stops.'], view: { from: [-5.6, 2.0, -0.2], at: [-3.9, -0.7, -2.2] } },
      { part: 'coverHose', do: 'Push the ventilation hose onto the valve cover and fit a new clamp.', specs: [clampTool, ['Where', 'Driver’s side of the valve cover']],
        stuck: ['Check that the hose isn’t kinked.'], view: { from: [3.4, 2.4, 1.2], at: [1.2, -0.2, -1.6] }, seeThrough: ['airPipe1', 'airHose3'] },
    ],
  },

  removeAirPipe1: {
    name: 'Remove air pipe No. 1', needs: ['removeAirHose1'], tools: ['Hose clamp pliers', 'Flat-blade screwdriver', 'Socket set, metric', 'Clean rags'], safety: ['cold'],
    steps: [
      { part: 'airHose2', do: 'Slide both clamps back and pull air hose No. 2 off.', specs: [clampTool], stuck: ['Twist each end loose before you pull.'],
        view: { from: [3.4, 1.8, 4.4], at: [2.5, -0.9, 0.9] }, motion: { kind: 'pull', out: [[0, 0.1, 0.35], [0.3, 1.6, 1.0]] }, removes: ['airHose2'] },
      { part: 'airHose3', do: 'Slide the front clamp back and twist air hose No. 3 loose on air pipe No. 1.', specs: [clampTool, ['Where', 'Rear end of air pipe No. 1']], stuck: ['The hose can stay on air pipe No. 2.'],
        view: { from: [4.2, 2.0, 0.6], at: [2.2, -0.5, -1.7] }, seeThrough: ['airBox', 'maf'] },
      { part: 'airHose4', do: 'Loosen the upper clamp of air hose No. 4.', specs: [['Tool', 'Screwdriver', 'check'], ['Where', 'Lower end of air pipe No. 1', 'check']], stuck: ['Turn the clamp until you can reach the screw.'],
        view: { from: [4.0, 1.6, 1.6], at: [2.0, -1.4, -1.8] }, seeThrough: ['airBox', 'maf', 'airPipe1'] },
      { part: 'wastegateVent', do: 'Pull the wastegate vent hose off air pipe No. 1.', specs: [clampTool], stuck: ['Hold the thin pipe with one hand so it doesn’t bend.'], view: { from: [1.6, 1.4, 3.4], at: [0.7, -0.5, 0.35] } },
      { part: 'vacuumHose', label: [-0.13, -1.2, 1.75], do: 'Slide the clamp back and pull the vacuum hose off the air bypass valve.', specs: [clampTool, ['Where', 'Front of the air bypass valve']], stuck: ['Twist the hose, don’t pry on the valve.'], view: { from: [-0.4, 0.6, 5.0], at: [-0.1, -1.2, 1.5] } },
      { part: 'airBypassHose', do: 'Slide the clamp back and pull the air bypass hose off air pipe No. 6.', specs: [clampTool, ['Where', 'Passenger side end']], stuck: ['Leave the other end on the air bypass valve.'], view: { from: [-2.4, 1.0, 4.4], at: [-1.6, -1.1, 0.9] } },
      { part: 'airPipe1', do: 'Remove the 2 bolts that hold air pipe No. 1.', specs: [['Bolts', '2'], ['Where', 'Top and side of the pipe', 'check'], size], stuck: ['Feel along the bottom of the pipe to find the brackets.'], view: { from: [3.0, 2.2, 3.4], at: [1.5, -0.7, -0.4] } },
      { part: 'airPipe1', with: ['airBypassValve', 'airBypassHose'], do: 'Lift out air pipe No. 1 with the air bypass valve and its hose.', specs: [['Tool', 'By hand']], stuck: ['Look for a hose clip that still holds the pipe.'],
        view: { from: [2.2, 3.4, 6.0], at: [0.7, -0.6, 0.0] }, motion: { kind: 'pull', out: [[0.25, 0.3, 0.15], [0.1, 2.0, 0.7]] }, removes: ['airPipe1', 'airBypassValve', 'airBypassHose'] },
      { part: 'airHose4', do: 'Cover every open pipe and hose end with clean rags.', specs: [['Air hoses', 'No. 3 and No. 4'], ['Air pipes', 'No. 3 and No. 6']], stuck: ['Anything that drops in can damage the turbocharger or the engine.', 'Count the rags so none is left inside.'], view: { from: [4.0, 1.6, 1.6], at: [2.0, -1.4, -1.8] }, seeThrough: ['airBox', 'maf'] },
    ],
  },
  fitAirPipe1: {
    name: 'Fit air pipe No. 1', tools: ['Torque wrench, inch-pounds'],
    steps: [
      { part: 'airPipe1', with: ['airBypassValve', 'airBypassHose'], do: 'Take out all the rags and set air pipe No. 1 into air hoses No. 3 and No. 4.', specs: [['Tool', 'By hand']], stuck: ['Guide the lower end into air hose No. 4 first.'],
        view: { from: [2.2, 3.4, 6.0], at: [0.7, -0.6, 0.0] }, motion: { kind: 'fit', out: [[0.25, 0.3, 0.15], [0.1, 2.0, 0.7]] }, fits: ['airPipe1', 'airBypassValve', 'airBypassHose'] },
      { part: 'airPipe1', do: 'Tighten the 2 bolts that hold air pipe No. 1.', specs: [['Torque', '70–95 in-lb'], ['Bolts', '2'], ['Where', 'Top and side of the pipe', 'check']], stuck: ['Start both bolts by hand first.'], view: { from: [3.0, 2.2, 3.4], at: [1.5, -0.7, -0.4] } },
      { part: 'airHose4', do: 'Tighten the upper clamp of air hose No. 4.', specs: [['Torque', 'About 43 in-lb'], ['Where', 'Lower end of air pipe No. 1', 'check']], stuck: ['Check that the hose sits square on the pipe.'],
        view: { from: [4.0, 1.6, 1.6], at: [2.0, -1.4, -1.8] }, seeThrough: ['airBox', 'maf', 'airPipe1'] },
      { part: 'airHose3', do: 'Push air hose No. 3 onto air pipe No. 1 and set its clamp.', specs: [clampTool, ['Where', 'Rear end of air pipe No. 1']], stuck: ['Set the clamp where the old mark is on the hose.'], view: { from: [4.2, 2.0, 0.6], at: [2.2, -0.5, -1.7] }, seeThrough: ['airBox', 'maf'] },
      { part: 'wastegateVent', do: 'Push the wastegate vent hose onto air pipe No. 1.', specs: [clampTool], stuck: ['Push it on until it stops.'], view: { from: [1.6, 1.4, 3.4], at: [0.7, -0.5, 0.35] } },
      { part: 'airBypassHose', do: 'Push the air bypass hose onto air pipe No. 6 and set its clamp.', specs: [clampTool, ['Where', 'Passenger side end']], stuck: ['Check that the hose isn’t twisted.'], view: { from: [-2.4, 1.0, 4.4], at: [-1.6, -1.1, 0.9] } },
      { part: 'vacuumHose', label: [-0.13, -1.2, 1.75], do: 'Push the vacuum hose onto the air bypass valve and set its clamp.', specs: [clampTool, ['Where', 'Front of the air bypass valve']], stuck: ['Push it on until it stops.'], view: { from: [-0.4, 0.6, 5.0], at: [-0.1, -1.2, 1.5] } },
      { part: 'airHose2', do: 'Push air hose No. 2 onto both pipes and set its clamps.', specs: [clampTool], stuck: ['Fit the air pipe No. 1 end first.'], view: { from: [3.4, 1.8, 4.4], at: [2.5, -0.9, 0.9] }, motion: { kind: 'fit', out: [[0, 0.1, 0.35], [0.3, 1.6, 1.0]] }, fits: ['airHose2'] },
    ],
  },

  loosenPumpPulley: {
    name: 'Loosen water pump pulley', needs: ['removePsBelt'], tools: ['Socket set, metric'],
    steps: [
      { part: 'waterPumpPulleyBolts', do: 'Loosen the 3 water pump pulley bolts half a turn.', specs: [size, ['Bolts', '3']], stuck: ['Do this while the alternator belt is still tight. The belt keeps the pulley from turning.'], view: middle, seeThrough: hoses },
    ],
  },
  disconnectRadiatorHoses: {
    name: 'Disconnect coolant hoses', needs: ['drainCoolant'], tools: ['Flat-blade screwdriver', 'Hose clamp pliers', 'Rags'], safety: ['coolant'],
    steps: [
      { part: 'upperRadiatorHose', do: 'Loosen both clamps and take off the upper radiator hose.', specs: [['Tool', 'Screwdriver'], ['Catch', 'Rag under each end']], stuck: ['Twist the hose to break it loose before you pull.'], view: { from: [-1.2, 1.2, 5.8], at: [-1.5, -1.7, 1.6] }, motion: { kind: 'pull', out: [[0, 0.2, 0.1], [-0.2, 1.8, 0.6]] }, removes: ['upperRadiatorHose'] },
      { part: 'bypassHose', with: ['upperClamp'], do: 'Slide the upper clamp back and pull the bypass hose off the coolant tee.', specs: [clampTool, ['Where', 'Driver’s side of the coolant tee']], stuck: ['Leave the lower end on.'], view: { from: [1.15, 0.55, 3.7], at: [0.72, -2.25, 0.55] } },
      { part: 'throttleHose', with: ['throttleClampFront'], do: 'Slide the front clamp back and pull the throttle body coolant hose off the coolant tee.', specs: [clampTool, ['Where', 'Under the coolant tee']], stuck: ['Leave the end at the throttle body on.'], view: { from: [0.7, 0.4, 3.9], at: [0.3, -2.4, 0.75] } },
    ],
  },
  connectRadiatorHoses: {
    name: 'Connect coolant hoses',
    steps: [
      { part: 'throttleHose', with: ['throttleClampFront'], do: 'Push the throttle body coolant hose onto the coolant tee and set its clamp.', specs: [clampTool, ['Where', 'Under the coolant tee']], stuck: ['Turn the clamp so the tabs clear the water pump pulley.'], view: { from: [0.7, 0.4, 3.9], at: [0.3, -2.4, 0.75] } },
      { part: 'bypassHose', with: ['upperClamp'], do: 'Push the bypass hose onto the coolant tee and set its clamp.', specs: [clampTool, ['Where', 'Driver’s side of the coolant tee']], stuck: ['Push the hose on until it stops.'], view: { from: [1.15, 0.55, 3.7], at: [0.72, -2.25, 0.55] } },
      { part: 'upperRadiatorHose', do: 'Fit the upper radiator hose and tighten both clamps.', specs: [['Tool', 'Screwdriver']], stuck: ['Tighten until the hose just starts to bulge beside the clamp.'], view: { from: [-1.2, 1.2, 5.8], at: [-1.5, -1.7, 1.6] }, motion: { kind: 'fit', out: [[0, 0.2, 0.1], [-0.2, 1.8, 0.6]] }, fits: ['upperRadiatorHose'] },
    ],
  },

  removeCoilsPlugs: {
    name: 'Remove coils and spark plugs', tools: ['Spark plug socket', 'Socket set, metric', 'Socket extension'], safety: ['battery', 'cold', 'openEngine', 'stands'],
    steps: [
      { part: 'coils', do: 'Unplug both ignition coils.', specs: [['Connectors', '2']], stuck: ['Press the tab on the connector, then pull on the connector and not on the wires.'], view: { from: [0.6, 3.0, 1.6], at: [0.1, -0.1, -2.6] } },
      { part: 'coils', do: 'Remove the coil bolts and pull the coils and leads straight up.', specs: [size, ['Leads', '4 spark plugs']], stuck: ['Twist each plug cap half a turn before you pull.', 'Number the leads so they go back in the same places.'], view: { from: [0.6, 3.6, 2.2], at: [0.1, 0.1, -2.6] }, motion: { kind: 'pull', out: [[0, 0.4, 0], [0, 1.5, 0.2]] }, removes: ['coils'] },
      { part: 'valveCover', do: 'Blow the dirt out of the four spark plug holes, then remove the spark plugs.', specs: [['Tool', 'Spark plug socket'], ['Plugs', '4']], label: [0.1, -0.2, -2.6], stuck: ['Keep the socket square on the plug so the plug doesn’t crack.', 'With the plugs out, the engine turns easily by hand.'], view: { from: [0.6, 3.4, 1.6], at: [0.1, -0.2, -2.6] } },
      { part: 'crankSensor', do: 'Unplug the crankshaft position sensor.', specs: [['Where', 'Driver’s side of the timing belt cover']], stuck: ['Don’t pull hard on the sensor wire.'], view: { from: [2.0, -0.6, 3.2], at: [1.0, -1.9, 0.3] }, seeThrough: ['airHose2'] },
      { part: 'crankSensorBody', with: ['crankSensorBolt'], do: 'Remove the sensor bolt and take the sensor off.', specs: [size, ['Where', 'Beside the crankshaft pulley', 'check']], stuck: ['Reach it from under the car.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: [[0, 0, 0.45], [0.1, 0.5, 1.0]] }, removes: ['crankSensorBody', 'crankSensorBolt'] },
    ],
  },
  fitCoilsPlugs: {
    name: 'Fit coils and spark plugs', safety: ['stands'], tools: ['Torque wrench, foot-pounds', 'Torque wrench, inch-pounds', 'Feeler gauge'],
    steps: [
      { part: 'crankSensorBody', with: ['crankSensorBolt'], do: 'Fit the crankshaft position sensor and leave its bolt loose.', specs: [['Where', 'Beside the crankshaft pulley', 'check']], stuck: ['The sensor must still slide so you can set the gap.'], view: crank, seeThrough: pump, motion: { kind: 'fit', out: [[0, 0, 0.45], [0.1, 0.5, 1.0]] }, fits: ['crankSensorBody', 'crankSensorBolt'] },
      { part: 'crankSensorPlate', do: 'Set the gap between the sensor and a projection on the sensor plate.', specs: [['Gap', '0.020–0.059 in (0.5–1.5 mm)'], ['Tool', 'Feeler gauge']], stuck: ['Turn the crankshaft clockwise until a projection faces the sensor.'], view: crank, seeThrough: [...pump, 'crankPulley', 'crankPulleyBolts'] },
      { part: 'crankSensorBolt', do: 'Tighten the sensor bolt.', specs: [['Torque', '70–95 in-lb']], stuck: ['Hold the sensor still while you tighten.'], view: crank, seeThrough: pump },
      { part: 'crankSensorPlate', do: 'Turn the crankshaft clockwise and check the gap at all four projections.', specs: [['Gap', '0.020–0.059 in (0.5–1.5 mm)'], ['Projections', '4']], stuck: ['If one gap is wrong, set the sensor again.', 'If the gaps can’t all be right, the plate or the sensor has to be replaced.'], view: crank, seeThrough: [...pump, 'crankPulley', 'crankPulleyBolts'] },
      { part: 'crankSensor', do: 'Plug in the crankshaft position sensor.', specs: [['Where', 'Driver’s side of the timing belt cover']], stuck: ['Push until the connector clicks.'], view: { from: [2.0, -0.6, 3.2], at: [1.0, -1.9, 0.3] }, seeThrough: ['airHose2'] },
      { part: 'valveCover', do: 'Screw in the four spark plugs by hand, then tighten them.', specs: [['Torque', '11–16 ft-lb'], ['Gap', '0.028–0.031 in']], label: [0.1, -0.2, -2.6], stuck: ['Stop if a plug turns hard at the start. Back it out and try again.'], view: { from: [0.6, 3.4, 1.6], at: [0.1, -0.2, -2.6] } },
      { part: 'coils', do: 'Push the coils and leads onto the spark plugs and tighten the coil bolts.', specs: [['Torque', '70–95 in-lb']], stuck: ['Push each plug cap down until it seats.'], view: { from: [0.6, 3.6, 2.2], at: [0.1, 0.1, -2.6] }, motion: { kind: 'fit', out: [[0, 0.4, 0], [0, 1.5, 0.2]] }, fits: ['coils'] },
      { part: 'coils', do: 'Plug in both ignition coils.', specs: [['Connectors', '2']], stuck: ['Push until each connector clicks.'], view: { from: [0.6, 3.0, 1.6], at: [0.1, -0.1, -2.6] } },
    ],
  },

  removeValveCover: {
    name: 'Remove valve cover', needs: ['removeStrutBar', 'removeAirPipe1', 'removeCoilsPlugs'], tools: ['Hose clamp pliers', 'Socket set, metric'], safety: ['cold', 'openEngine'],
    steps: [
      { part: 'pcvValve', with: ['pcvHose'], do: 'Pull the PCV valve out of the valve cover with its hose attached.', specs: [['Where', 'Passenger side of the valve cover']], stuck: ['Twist the valve while you pull it out of its rubber seal.'], view: { from: [-2.6, 2.6, 0.6], at: [-1.1, -0.3, -2.4] } },
      { part: 'wastegateTee', with: ['wastegatePressure', 'wastegateActuator', 'wastegateValve'], do: 'Pull the wastegate hoses off air pipe No. 6 and the wastegate actuator.', specs: [clampTool, ['Tag', 'Each hose, so it goes back in place']], stuck: ['Leave the third hose on the solenoid valve.'], view: { from: [0.8, 1.8, 5.2], at: [0.3, -0.8, 0.0] } },
      { part: 'wastegateSolenoid', do: 'Unplug the wastegate solenoid valve and move the wiring off the valve cover.', specs: [['Where', 'Front of the valve cover']], stuck: ['Press the tab on the connector, then pull on the connector and not on the wires.'], view: { from: [0.8, 1.4, 3.2], at: [0.2, -0.3, 0.2] } },
      { part: 'valveCover', do: 'Loosen the 11 valve cover bolts a little at a time, then take them out.', specs: [size, ['Bolts', '11']], stuck: ['Start at the ends and work toward the middle.', '4 bolts are on each side and 3 are down the middle.'], view: { from: [0.4, 3.8, 2.6], at: [0.05, -0.3, -2.0] } },
      { part: 'valveCover', with: ['valveCoverGasket', 'wastegateSolenoid', 'oilCap', 'wastegateTee', 'wastegatePressure', 'wastegateActuator', 'wastegateValve', 'wastegateVent'], do: 'Lift the valve cover off with its gasket.', specs: [['Tool', 'By hand']], stuck: ['Tap the side of the cover with a rubber mallet to break it loose.', 'Don’t pry between the cover and the head.'], view: { from: [0.8, 3.6, 5.2], at: [0.05, -0.3, -1.4] }, motion: { kind: 'pull', out: [[0, 0.5, 0], [0, 2.4, 0.3]] },
        removes: ['valveCover', 'valveCoverGasket', 'wastegateSolenoid', 'oilCap', 'wastegateTee', 'wastegatePressure', 'wastegateActuator', 'wastegateValve', 'wastegateVent'] },
      { part: 'cylinderHead', do: 'Cover the open cylinder head with a clean, lint-free cloth.', specs: [['Tool', 'Clean cloth']], stuck: ['Keep the cloth away from the camshaft sprockets.'], view: { from: [0.8, 3.0, 3.6], at: [0.05, -0.8, -1.8] } },
    ],
  },
  fitValveCover: {
    name: 'Fit valve cover', tools: ['Torque wrench, inch-pounds', 'Plastic scraper'], supplies: ['Silicone sealant for engines'],
    steps: [
      { part: 'cylinderHead', do: 'Take off the cloth. Wipe the old sealant and oil off the cylinder head and the valve cover.', specs: [['Tool', 'Plastic scraper and rag']], stuck: ['The groove in the valve cover must be clean and dry too.'], view: { from: [0.8, 3.0, 3.6], at: [0.05, -0.8, -1.8] } },
      { part: 'valveCoverGasket', do: 'Press the new gasket into the groove in the valve cover.', specs: [['Part number', 'BP8J-10-235']], stuck: ['Go all the way around and check that no part of the gasket stands up.'], fits: ['valveCoverGasket'], view: { from: [0.8, 3.0, 3.6], at: [0.05, -0.8, -1.8] } },
      { part: 'cylinderHead', do: 'Put silicone sealant on the cylinder head beside both front camshaft caps and the rear cap on the driver’s side.', specs: [['Where', 'Where the caps meet the head']], stuck: ['A small dab in each corner is enough.'], view: { from: [0.8, 3.0, 3.6], at: [0.05, -0.8, -1.8] } },
      { part: 'valveCover', with: ['valveCoverGasket', 'wastegateSolenoid', 'oilCap', 'wastegateTee', 'wastegatePressure', 'wastegateActuator', 'wastegateValve', 'wastegateVent'], do: 'Set the valve cover on and start all 11 bolts by hand.', specs: [['Bolts', '11']], stuck: ['Check that no hose or wire is caught under the cover.'], view: { from: [0.8, 3.6, 5.2], at: [0.05, -0.3, -1.4] }, motion: { kind: 'fit', out: [[0, 0.5, 0], [0, 2.4, 0.3]] },
        fits: ['valveCover', 'wastegateSolenoid', 'oilCap', 'wastegateTee', 'wastegatePressure', 'wastegateActuator', 'wastegateValve', 'wastegateVent'] },
      { part: 'valveCover', do: 'Tighten the bolts in two or three rounds.', specs: [['Torque', '44–78 in-lb'], ['1st', 'Middle row: center, then front'], ['2nd', 'Driver’s side: front to rear'], ['3rd', 'Middle row: rear'], ['4th', 'Passenger side: rear to front'], ['5th', 'Middle row again: front, center, rear']], stuck: ['Overtightening makes the cover leak.'], view: { from: [0.4, 3.8, 2.6], at: [0.05, -0.3, -2.0] } },
      { part: 'wastegateSolenoid', do: 'Plug in the wastegate solenoid valve and put the wiring back.', specs: [['Where', 'Front of the valve cover']], stuck: ['Push until the connector clicks.'], view: { from: [0.8, 1.4, 3.2], at: [0.2, -0.3, 0.2] } },
      { part: 'wastegateTee', with: ['wastegatePressure', 'wastegateActuator', 'wastegateValve'], do: 'Push the wastegate hoses onto air pipe No. 6 and the wastegate actuator.', specs: [clampTool], stuck: ['A hose left off lets boost rise too high.'], view: { from: [0.8, 1.8, 5.2], at: [0.3, -0.8, 0.0] } },
      { part: 'pcvValve', with: ['pcvHose'], do: 'Push the PCV valve back into the valve cover.', specs: [['Where', 'Passenger side of the valve cover']], stuck: ['Wet the rubber seal with a little oil if the valve won’t go in.'], view: { from: [-2.6, 2.6, 0.6], at: [-1.1, -0.3, -2.4] } },
    ],
  },

  removeFrontPulleys: {
    name: 'Remove pulleys', needs: ['removeAltBelt', 'loosenPumpPulley'], tools: ['Socket set, metric', 'Breaker bar', 'Pulley boss holding tool, Mazda 49 D011 102', 'Jack and jack stands'], safety: ['battery', 'stands'],
    steps: [
      { part: 'waterPumpPulley', with: ['waterPumpPulleyBolts'], do: 'Remove the 3 bolts and take off the water pump pulley.', specs: [size, ['Bolts', '3']], stuck: ['Hold the pulley with a strap wrench if it turns.'], view: middle, seeThrough: hoses, motion: { kind: 'pull', out: pumpPulley }, removes: ['waterPumpPulley', 'waterPumpPulleyBolts'] },
      { part: 'crankPulleyBolts', do: 'Remove the 4 small bolts from the crankshaft pulley.', specs: [size, ['Bolts', '4']], stuck: ['Leave the large center bolt in for now.', 'Hold the center bolt with a wrench if the pulley turns.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: [[0, 0, 0.4], [0, 0.3, 1.3]] }, removes: ['crankPulleyBolts'] },
      { part: 'crankPulley', do: 'Pull the crankshaft pulley off.', specs: [['Tool', 'By hand']], stuck: ['Tap the back of the pulley with a rubber mallet if it’s stuck.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: off(0.4, 1.6) }, removes: ['crankPulley'] },
      { part: 'crankSensorPlate', do: 'Mark the front of the sensor plate and take it off.', specs: [['Tool', 'Paint marker']], stuck: ['Don’t bend the plate. The crankshaft position sensor reads its rim.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: off(0.4, 1.4) }, removes: ['crankSensorPlate'] },
      { part: 'crankLockBolt', do: 'Hold the pulley boss and remove the center bolt.', specs: [['Tool', '21 mm socket', 'check'], ['Hold with', 'Mazda tool 49 D011 102']], stuck: ['Bolt the tool to the threaded holes in the boss.', 'This bolt is very tight. Use a long breaker bar.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: [[0, 0, 1.25], [0, 0.3, 0.6]] }, removes: ['crankLockBolt'] },
      { part: 'crankBoss', do: 'Pull the pulley boss straight off the crankshaft.', specs: [['Tool', 'By hand']], stuck: ['Work it off evenly from side to side.', 'Use a puller if it’s stuck. Don’t pry against the engine.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: off(0.3, 1.4) }, removes: ['crankBoss'] },
    ],
  },
  fitFrontPulleys: {
    name: 'Fit pulleys', safety: ['stands'], tools: ['Torque wrench, foot-pounds', 'Torque wrench, inch-pounds', 'Pulley boss holding tool, Mazda 49 D011 102'],
    steps: [
      { part: 'crankBoss', with: ['crankLockBolt'], do: 'Fit the pulley boss with its pin straight up. Fit the center bolt by hand.', specs: [['Pin', 'Straight up']], stuck: ['Line up the slot in the boss with the key on the crankshaft.'], view: crank, seeThrough: pump, motion: { kind: 'fit', out: off(0.3, 1.4) }, fits: ['crankBoss', 'crankLockBolt'] },
      { part: 'crankLockBolt', do: 'Hold the pulley boss and tighten the center bolt.', specs: [['Torque', '116–122 ft-lb'], ['Hold with', 'Mazda tool 49 D011 102']], stuck: ['Don’t hold the engine by the timing belt or the camshafts.'], view: turning, seeThrough: pump, motion: { kind: 'turn', deg: -60 } },
      { part: 'crankSensorPlate', do: 'Fit the sensor plate over the pin on the pulley boss, marked side out.', specs: [['Tool', 'By hand']], stuck: ['The plate only lies flat when the pin is in its hole.'], view: crank, seeThrough: pump, motion: { kind: 'fit', out: off(0.4, 1.4) }, fits: ['crankSensorPlate'] },
      { part: 'crankPulley', do: 'Fit the crankshaft pulley over the pin.', specs: [['Tool', 'By hand']], stuck: ['Turn the pulley until the pin and all four bolt holes line up.'], view: crank, seeThrough: pump, motion: { kind: 'fit', out: off(0.4, 1.6) }, fits: ['crankPulley'] },
      { part: 'crankPulleyBolts', do: 'Fit the 4 pulley bolts and tighten them crosswise.', specs: [['Torque', '9.1–12.6 ft-lb'], ['Bolts', '4']], stuck: ['Hold the large center bolt with a wrench so the pulley can’t turn.'], view: crank, seeThrough: pump, motion: { kind: 'fit', out: [[0, 0, 0.4], [0, 0.3, 1.3]] }, fits: ['crankPulleyBolts'] },
      { part: 'waterPumpPulley', with: ['waterPumpPulleyBolts'], do: 'Fit the water pump pulley and tighten its 3 bolts.', specs: [['Torque', '70–95 in-lb'], ['Bolts', '3']], stuck: ['Hold the pulley with a strap wrench.'], view: middle, seeThrough: hoses, motion: { kind: 'fit', out: pumpPulley }, fits: ['waterPumpPulley', 'waterPumpPulleyBolts'] },
    ],
  },

  removeTimingCovers: {
    name: 'Remove timing belt covers', needs: ['removeValveCover', 'removeFrontPulleys'], tools: ['Socket set, metric'], safety: ['openEngine', 'stands'],
    steps: [
      { part: 'timingCoverUpper', with: ['timingCoverUpperBolts'], do: 'Remove the bolts and lift off the upper cover.', specs: [size, ['Bolts', '4', 'check']], stuck: ['Keep the bolts of each cover together. They may differ in length.'], view: cams, seeThrough: [...hoses, 'engineHarness'], motion: { kind: 'pull', out: off(1.4, 1.2) }, removes: ['timingCoverUpper', 'timingCoverUpperBolts'] },
      { part: 'timingCoverMiddle', with: ['timingCoverMiddleBolts'], do: 'Remove the bolts and take off the middle cover.', specs: [size, ['Bolts', '2', 'check']], stuck: ['Look for a bolt behind the coolant hoses if it won’t come off.'], view: middle, seeThrough: hoses, motion: { kind: 'pull', out: [[0, 0, 0.7], [0, 1.2, 1.4]] }, removes: ['timingCoverMiddle', 'timingCoverMiddleBolts'] },
      { part: 'timingCoverLower', with: ['timingCoverLowerBolts'], do: 'Remove the bolts and take off the lower cover.', specs: [size, ['Bolts', '2', 'check']], stuck: ['Take the pulley boss off first if it’s still on the crankshaft.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: off(0.4, 1.5) }, removes: ['timingCoverLower', 'timingCoverLowerBolts'] },
    ],
  },
  fitTimingCovers: {
    name: 'Fit timing belt covers', tools: ['Torque wrench, inch-pounds'],
    steps: [
      { part: 'timingCoverLower', with: ['timingCoverLowerBolts'], do: 'Fit the lower cover and start its bolts by hand.', specs: [['Bolts', '2', 'check']], stuck: ['Check that the rubber strip sits in the edge of the cover.'], view: crank, seeThrough: pump, motion: { kind: 'fit', out: off(0.4, 1.5) }, fits: ['timingCoverLower', 'timingCoverLowerBolts'] },
      { part: 'timingCoverMiddle', with: ['timingCoverMiddleBolts'], do: 'Fit the middle cover and start its bolts by hand.', specs: [['Bolts', '2', 'check']], stuck: ['Its lower edge sits against the lower cover.'], view: middle, seeThrough: hoses, motion: { kind: 'fit', out: [[0, 0, 0.7], [0, 1.2, 1.4]] }, fits: ['timingCoverMiddle', 'timingCoverMiddleBolts'] },
      { part: 'timingCoverUpper', with: ['timingCoverUpperBolts'], do: 'Fit the upper cover and start its bolts by hand.', specs: [['Bolts', '4', 'check']], stuck: ['The cover must not touch the belt or the sprockets.'], view: cams, seeThrough: [...hoses, 'engineHarness'], motion: { kind: 'fit', out: off(1.4, 1.2) }, fits: ['timingCoverUpper', 'timingCoverUpperBolts'] },
      { part: 'timingCoverUpperBolts', with: ['timingCoverMiddleBolts', 'timingCoverLowerBolts'], do: 'Tighten the cover bolts in order.', specs: [['Torque', '70–95 in-lb'], ['1st', 'Right of the water pump', 'check'], ['2nd, 3rd', 'Lower cover: left, right', 'check'], ['4th', 'Middle cover: lower left', 'check'], ['5th to 8th', 'Upper cover: top left, bottom right, top right, bottom left', 'check']], stuck: ['Left and right are as you see them from the front of the car.'], label: [0.07, -2.5, 0.2], view: whole, seeThrough: open },
    ],
  },

  removeTimingBelt: {
    name: 'Remove timing belt', needs: ['removeTimingCovers'], tools: ['Socket set, metric', 'Pulley boss holding tool, Mazda 49 D011 102', 'Paint marker'], safety: ['timing', 'stands'],
    steps: [
      { part: 'crankBoss', with: ['crankLockBolt'], do: 'Fit the pulley boss back on the crankshaft and snug the center bolt.', specs: [['Tool', '21 mm socket', 'check']], stuck: ['It’s only for turning the crankshaft now. It comes off again before the belt.', 'Line up the slot in the boss with the key on the crankshaft.'], view: crank, seeThrough: pump, motion: { kind: 'fit', out: off(0.3, 1.4) }, fits: ['crankBoss', 'crankLockBolt'] },
      { part: 'crankLockBolt', do: 'Turn the crankshaft clockwise until the pin on the pulley boss points straight up.', specs: [['Tool', 'Socket on the center bolt', 'check'], ['Direction', 'Clockwise, seen from the front']], stuck: ['Turn slowly and only clockwise.', 'If you go past the mark, keep going around to it.'], view: turning, seeThrough: pump, motion: { kind: 'turn', deg: -120 } },
      { part: 'camSprocketIntake', with: ['camSprocketExhaust'], do: 'Check that the marks on both camshaft sprockets line up with the slanted ribs on the plate between them.', specs: [['Where', 'Tip of each slanted rib'], ['Letters', 'E on the left, I on the right', 'check'], ['Pin', 'Straight up']], stuck: ['The right sprocket has a second mark lower down. Ignore it.', 'If the marks are nowhere near the ribs, turn the crankshaft one more full turn clockwise.', 'Take a photo of the marks.'], label: [-0.15, -1.56, 0.05], view: marks, seeThrough: [...hoses, 'engineHarness'] },
      { part: 'crankLockBolt', do: 'Hold the pulley boss and remove the center bolt.', specs: [['Tool', '21 mm socket', 'check'], ['Hold with', 'Mazda tool 49 D011 102']], stuck: ['Check afterward that the camshaft marks still line up.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: [[0, 0, 1.25], [0, 0.3, 0.6]] }, removes: ['crankLockBolt'] },
      { part: 'crankBoss', do: 'Pull the pulley boss straight off the crankshaft.', specs: [['Tool', 'By hand']], stuck: ['Work it off evenly from side to side.', 'Use a puller if it’s stuck. Don’t pry against the engine.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: off(0.3, 1.4) }, removes: ['crankBoss'] },
      { part: 'timingBelt', do: 'If you will use the belt again, draw an arrow on it to show which way it turns.', specs: [['Tool', 'Paint marker'], ['Direction', 'Clockwise, seen from the front']], stuck: ['Replace the belt if it’s cracked, shiny, or has oil or coolant on it.'], view: whole, seeThrough: open },
      { part: 'tensionerBolt', do: 'Loosen the tensioner lock bolt.', specs: [size, ['Where', 'Passenger side, below the cylinder head']], stuck: ['Loosen it only until the tensioner moves.'], view: middle, seeThrough: hoses, motion: { kind: 'turn', deg: 180 } },
      { part: 'tensioner', with: ['tensionerBolt'], do: 'Push the tensioner away from the belt and tighten its lock bolt by hand.', specs: [['Direction', 'Toward the passenger side']], stuck: ['The spring pulls against you. Hold the tensioner while you tighten the bolt.'], view: middle, seeThrough: hoses, motion: { kind: 'pull', out: [[-0.05, 0, 0], [0, 0, 0]] } },
      { part: 'timingBelt', do: 'Slide the belt off the sprockets toward the front.', specs: [['Tool', 'By hand']], stuck: ['Start at the camshaft sprockets.', 'Don’t twist the belt, turn it inside out or fold it tighter than 1 inch.'], view: whole, seeThrough: open, motion: { kind: 'pull', out: [[0, 0, 0.25], [0, 0, 1.6]] }, removes: ['timingBelt'] },
    ],
  },
  removeTensioner: {
    name: 'Remove tensioner', needs: ['removeTimingBelt'], tools: ['Socket set, metric', 'Pliers'], safety: ['timing'],
    steps: [
      { part: 'tensionerSpring', do: 'Unhook the tensioner spring.', specs: [['Tool', 'Pliers']], stuck: ['Hold the spring with a rag so it can’t fly off.'], view: middle, seeThrough: hoses, motion: { kind: 'pull', out: [[0, 0, 0.3], [0.2, 0.6, 1.2]] }, removes: ['tensionerSpring'] },
      { part: 'tensioner', with: ['tensionerBolt'], do: 'Remove the lock bolt and take the tensioner off.', specs: [size], stuck: ['Spin the pulley by hand. Replace the tensioner if it feels rough or loose.'], view: middle, seeThrough: hoses, motion: { kind: 'pull', out: off() }, removes: ['tensioner', 'tensionerBolt'] },
    ],
  },
  fitTensioner: {
    name: 'Fit tensioner', tools: ['Ruler', 'Pliers'],
    steps: [
      { part: 'tensionerSpring', do: 'Measure the length of the tensioner spring while it’s off the engine.', specs: [['Free length', '2.33 in (59.2 mm)']], stuck: ['Measure from the outside of one hook to the outside of the other.', 'Replace the spring if the length is different.'], fits: ['tensionerSpring'], view: middle, seeThrough: hoses },
      { part: 'tensioner', with: ['tensionerBolt'], do: 'Fit the tensioner and start its lock bolt by hand.', specs: [['Where', 'Passenger side, below the cylinder head']], stuck: ['Leave the bolt loose enough that the tensioner still moves.'], view: middle, seeThrough: hoses, motion: { kind: 'fit', out: off() }, fits: ['tensioner', 'tensionerBolt'] },
      { part: 'tensionerSpring', do: 'Hook on the spring with the beveled end of its rubber sleeve on the right.', specs: [['Tool', 'Pliers'], ['Right', 'Driver’s side, seen from the front']], stuck: ['Hook one end on the tensioner arm and the other on the pin above the water pump.'], view: middle, seeThrough: hoses },
      { part: 'tensioner', do: 'Push the tensioner all the way toward the passenger side and tighten its lock bolt by hand.', specs: [['Spring', 'Stretched as far as it goes']], stuck: ['This leaves room to put the belt on.'], view: middle, seeThrough: hoses },
    ],
  },
  removeIdler: {
    name: 'Remove idler', needs: ['removeTimingBelt'], tools: ['Socket set, metric'], safety: ['timing'],
    steps: [
      { part: 'idler', with: ['idlerBolt'], do: 'Remove the bolt and take the idler off.', specs: [size, ['Where', 'Driver’s side, below the cylinder head']], stuck: ['Spin the pulley by hand. Replace the idler if it feels rough or loose.'], view: middle, seeThrough: hoses, motion: { kind: 'pull', out: [[0, 0, 0.25], [-0.8, 0.2, 1.6]] }, removes: ['idler', 'idlerBolt'] },
    ],
  },
  fitIdler: {
    name: 'Fit idler', tools: ['Torque wrench, foot-pounds'],
    steps: [
      { part: 'idler', with: ['idlerBolt'], do: 'Fit the idler and tighten its bolt.', specs: [['Torque', '28–38 ft-lb'], ['Where', 'Driver’s side, below the cylinder head']], stuck: ['The pulley must spin freely after you tighten the bolt.'], view: middle, seeThrough: hoses, motion: { kind: 'fit', out: [[0, 0, 0.25], [-0.8, 0.2, 1.6]] }, fits: ['idler', 'idlerBolt'] },
    ],
  },
  fitTimingBelt: {
    name: 'Fit timing belt', tools: ['Rag'], safety: ['timing'],
    steps: [
      { part: 'crankSprocket', do: 'Check that the mark on the crankshaft sprocket lines up with the mark on the engine at the top.', specs: [['Mark', 'Straight up']], stuck: ['If it’s off by a few degrees, fit the pulley boss and center bolt and turn the crankshaft back to the mark.', 'Wipe the sprockets clean. Oil shortens the life of the belt.'], view: crank, seeThrough: pump },
      { part: 'camSprocketIntake', with: ['camSprocketExhaust'], do: 'Check that both camshaft sprocket marks still line up with the slanted ribs.', specs: [['Where', 'Tip of each slanted rib'], ['Letters', 'E on the left, I on the right', 'check']], stuck: ['The right sprocket has a second mark lower down. Ignore it.', 'If a sprocket moved a few degrees, turn it back with a wrench. Never turn it farther.'], label: [-0.15, -1.56, 0.05], view: marks, seeThrough: [...hoses, 'engineHarness'] },
      { part: 'timingBelt', do: 'Fit the belt onto the crankshaft sprocket, past the idler, over both camshaft sprockets and down past the tensioner.', specs: [['Order', 'Crankshaft, idler, exhaust, intake, tensioner'], ['Keep tight', 'Idler side and between the camshafts']], stuck: ['If you use the old belt, point its arrow clockwise.', 'All the slack belongs on the tensioner side.'], view: whole, seeThrough: open, motion: { kind: 'fit', out: [[0, 0, 0.25], [0, 0, 1.6]] }, fits: ['timingBelt'] },
      { part: 'camSprocketExhaust', with: ['camSprocketIntake', 'crankSprocket'], do: 'Check all three marks again.', specs: [['Camshafts', 'Marks on the slanted ribs'], ['Crankshaft', 'Mark straight up']], stuck: ['If one mark is off by a tooth, take the belt off and fit it again.'], label: [0.39, -1.56, 0.05], view: whole, seeThrough: open },
    ],
  },
  setBeltTension: {
    name: 'Set timing belt tension', needs: ['fitTimingBelt'], safety: ['stands'], tools: ['Torque wrench, foot-pounds', 'Pulley boss holding tool, Mazda 49 D011 102', 'Socket set, metric', 'Ruler'],
    steps: [
      { part: 'crankBoss', with: ['crankLockBolt'], do: 'Fit the pulley boss with its pin straight up. Fit the center bolt and snug it.', specs: [['Pin', 'Straight up']], stuck: ['Line up the slot in the boss with the key on the crankshaft.'], view: crank, seeThrough: pump, motion: { kind: 'fit', out: off(0.3, 1.4) }, fits: ['crankBoss', 'crankLockBolt'] },
      { part: 'crankLockBolt', do: 'Turn the crankshaft clockwise 1 and 5/6 turns.', specs: [['Line up', 'Mark on the crankshaft sprocket'], ['With', 'Tension mark on the engine'], ['Where', 'Left of the crankshaft, about 60° from the top']], stuck: ['Turn slowly. Stop if you feel hard resistance and check the marks.', 'If the boss hides the sprocket mark, take it off to look. Then fit it and snug the center bolt again before you turn.', 'If you go past the mark, turn two more full turns clockwise and stop at it. One turn isn’t enough.'], view: turning, seeThrough: pump, motion: { kind: 'turn', deg: -300 } },
      { part: 'tensionerBolt', do: 'Loosen the tensioner lock bolt and let the spring pull the tensioner against the belt.', specs: [['Tension', 'Spring only']], stuck: ['Don’t push or pry on the tensioner.'], view: middle, seeThrough: hoses, motion: { kind: 'turn', deg: 180 } },
      { part: 'tensionerBolt', do: 'Tighten the tensioner lock bolt.', specs: [['Torque', '28–38 ft-lb']], stuck: ['The tensioner must not move with the bolt. If it does, loosen the bolt and start again.'], view: middle, seeThrough: hoses, motion: { kind: 'turn', deg: -180 } },
      { part: 'crankLockBolt', do: 'Turn the crankshaft clockwise 2 and 1/6 turns.', specs: [['Stop at', 'Pin on the pulley boss straight up']], stuck: ['Stop if you feel hard resistance. The belt may be a tooth off.', 'If you go past the pin position, turn two more full turns clockwise and stop at it.'], view: turning, seeThrough: pump, motion: { kind: 'turn', deg: -300 } },
      { part: 'camSprocketIntake', with: ['camSprocketExhaust'], do: 'Check that both camshaft sprocket marks line up with the slanted ribs.', specs: [['Where', 'Tip of each slanted rib'], ['Letters', 'E on the left, I on the right', 'check'], ['Pin', 'Straight up']], stuck: ['The right sprocket has a second mark lower down. Ignore it.', 'If a mark is off, don’t go on. Take the belt off and fit it again.'], label: [-0.15, -1.56, 0.05], view: marks, seeThrough: [...hoses, 'engineHarness'] },
      { part: 'timingBelt', do: 'Press the belt down halfway between the camshaft sprockets. Measure how far it moves.', specs: [['Deflection', '0.34–0.45 in (8.5–11.5 mm)'], ['Force', '22\u00a0lb']], stuck: ['Lay a straightedge across both sprockets and measure from it.', 'If it’s out of range, take the belt off. Fit it again and repeat every step from there.'], view: cams, seeThrough: [...hoses, 'engineHarness'] },
      { part: 'crankLockBolt', do: 'Hold the pulley boss and remove the center bolt.', specs: [['Tool', '21 mm socket', 'check'], ['Hold with', 'Mazda tool 49 D011 102']], stuck: ['Don’t let the crankshaft turn.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: [[0, 0, 1.25], [0, 0.3, 0.6]] }, removes: ['crankLockBolt'] },
      { part: 'crankBoss', do: 'Pull the pulley boss straight off the crankshaft.', specs: [['Tool', 'By hand']], stuck: ['The lower timing belt cover doesn’t fit over the boss.', 'Work it off evenly from side to side.', 'Use a puller if it’s stuck. Don’t pry against the engine.'], view: crank, seeThrough: pump, motion: { kind: 'pull', out: off(0.3, 1.4) }, removes: ['crankBoss'] },
    ],
  },

  removeAirCleaner: {
    name: 'Remove air cleaner', needs: ['removeAirHose1'], tools: ['Socket set, metric'],
    steps: [
      { part: 'maf', do: 'Unplug the MAF sensor and the intake air temperature sensor on the air cleaner.', specs: [['Connectors', '2']], stuck: ['Press the tab on the connector, then pull on the connector and not on the wires.'], view: { from: [4.4, 2.0, 3.0], at: [3.5, -0.6, -0.4] } },
      { part: 'airBox', with: ['maf'], do: 'Remove the mounting bolts and nut and lift the air cleaner out with the MAF sensor.', specs: [size, ['Where', 'Base of the air cleaner', 'check']], stuck: ['Pull it off the fresh-air duct before you lift.'], view: { from: [4.8, 3.2, 3.8], at: [3.6, -0.8, -1.0] }, motion: { kind: 'pull', out: [[-0.2, 0.3, 0], [0, 2.2, 0.4]] }, removes: ['airBox', 'maf'] },
    ],
  },
  fitAirCleaner: {
    name: 'Fit air cleaner', tools: ['Torque wrench, foot-pounds'],
    steps: [
      { part: 'airBox', with: ['maf'], do: 'Set the air cleaner in place and tighten its mounting bolts and nut.', specs: [['Torque', '14–16 ft-lb'], ['Where', 'Base of the air cleaner', 'check']], stuck: ['Push it onto the fresh-air duct first.'], view: { from: [4.8, 3.2, 3.8], at: [3.6, -0.8, -1.0] }, motion: { kind: 'fit', out: [[-0.2, 0.3, 0], [0, 2.2, 0.4]] }, fits: ['airBox', 'maf'] },
      { part: 'maf', do: 'Plug in the MAF sensor and the intake air temperature sensor.', specs: [['Connectors', '2']], stuck: ['Push until each connector clicks.'], view: { from: [4.4, 2.0, 3.0], at: [3.5, -0.6, -0.4] } },
    ],
  },
  removeHeatShield: {
    name: 'Remove exhaust heat shield', needs: ['removeAirCleaner', 'removeAirPipe1'], tools: ['Socket set, metric', 'Penetrating oil'], safety: ['cold'],
    steps: [
      { part: 'airHose3', do: 'Slide the lower clamp back and pull air hose No. 3 off air pipe No. 2.', specs: [clampTool, ['Where', 'Above the turbocharger']], stuck: ['Move the windshield washer tank aside if you need more room.'], view: { from: [4.8, 1.8, 0.4], at: [2.1, -1.4, -2.3] }, motion: { kind: 'pull', out: [[0, 0.4, 0], [0.4, 1.9, 0.2]] }, removes: ['airHose3'] },
      { part: 'airPipe2', do: 'Remove the bolts and take off air pipe No. 2 with its gasket.', specs: [size, ['Where', 'Turbocharger outlet']], stuck: ['Spray the bolts with penetrating oil and wait 10 minutes.', 'Cover the open turbocharger outlet with a clean rag.'], view: { from: [4.8, 1.8, 0.4], at: [2.1, -1.4, -2.3] }, motion: { kind: 'pull', out: [[0.3, 0.2, 0], [0.9, 1.9, 0.2]] }, removes: ['airPipe2'] },
      { part: 'airHose4', do: 'Loosen the lower clamp and pull air hose No. 4 off the turbocharger.', specs: [['Tool', 'Screwdriver', 'check'], ['Where', 'Turbocharger inlet']], stuck: ['Cover the open turbocharger inlet with a clean rag.'], view: { from: [4.8, 1.8, 0.4], at: [2.1, -1.4, -2.3] }, motion: { kind: 'pull', out: [[0.1, 0.4, 0.1], [0.5, 1.9, 0.3]] }, removes: ['airHose4'] },
      { part: 'heatShield', label: [1.6, -1.1, -2.2], do: 'Remove the bolts and lift the exhaust heat shield off.', specs: [size, ['Where', 'Top and side of the exhaust manifold']], stuck: ['Spray the bolts with penetrating oil and wait 10 minutes.', 'Wear gloves. The edges are sharp.'], view: { from: [4.8, 1.8, 1.0], at: [1.9, -1.8, -2.6] }, motion: { kind: 'pull', out: [[0.4, 0.2, 0], [0.8, 1.9, 0.2]] }, removes: ['heatShield'] },
    ],
  },
  fitHeatShield: {
    name: 'Fit exhaust heat shield', tools: ['Torque wrench, inch-pounds', 'Torque wrench, foot-pounds'], supplies: ['New gasket for air pipe No. 2'],
    steps: [
      { part: 'heatShield', label: [1.6, -1.1, -2.2], do: 'Set the exhaust heat shield in place and tighten its bolts.', specs: [['Torque', '70–95 in-lb']], stuck: ['Start all the bolts by hand first.'], view: { from: [4.8, 1.8, 1.0], at: [1.9, -1.8, -2.6] }, motion: { kind: 'fit', out: [[0.4, 0.2, 0], [0.8, 1.9, 0.2]] }, fits: ['heatShield'] },
      { part: 'airHose4', do: 'Take out the rag. Push air hose No. 4 onto the turbocharger and tighten its lower clamp.', specs: [['Torque', 'About 43 in-lb'], ['Where', 'Turbocharger inlet']], stuck: ['Look inside the inlet with a flashlight first. It must be empty.'], view: { from: [4.8, 1.8, 0.4], at: [2.1, -1.4, -2.3] }, motion: { kind: 'fit', out: [[0.1, 0.4, 0.1], [0.5, 1.9, 0.3]] }, fits: ['airHose4'] },
      { part: 'airPipe2', do: 'Take out the rag. Bolt air pipe No. 2 to the turbocharger with a new gasket.', specs: [['Torque', '14–19 ft-lb'], ['Where', 'Turbocharger outlet']], stuck: ['Scrape the old gasket off both faces first.'], view: { from: [4.8, 1.8, 0.4], at: [2.1, -1.4, -2.3] }, motion: { kind: 'fit', out: [[0.3, 0.2, 0], [0.9, 1.9, 0.2]] }, fits: ['airPipe2'] },
      { part: 'airHose3', do: 'Push air hose No. 3 onto air pipe No. 2 and set its lower clamp.', specs: [clampTool, ['Where', 'Above the turbocharger']], stuck: ['Push the hose on until it stops.'], view: { from: [4.8, 1.8, 0.4], at: [2.1, -1.4, -2.3] }, motion: { kind: 'fit', out: [[0, 0.4, 0], [0.4, 1.9, 0.2]] }, fits: ['airHose3'] },
    ],
  },
  movePsPump: {
    name: 'Move power steering pump', needs: ['removePsBelt'], tools: ['Socket set, metric', 'Strong wire'],
    steps: [
      { part: 'psPump', do: 'Unplug the power steering pressure switch.', specs: [['Where', 'On the pump']], stuck: ['Leave both fluid hoses connected.'], view: { from: [3.2, -0.4, 4.4], at: [1.8, -2.7, 0.2] }, seeThrough: front },
      { part: 'psPump', with: ['psAdjuster', 'psBoltA', 'psBoltB', 'psNutC', 'psAdjust'], do: 'Remove the 2 bolts that hold the pump bracket to the engine. Lift the pump away and tie it up.', specs: [size, ['Bolts', '2'], ['Hoses', 'Stay connected']], stuck: ['Don’t let the pump hang by its hoses.', 'Keep the pump upright so it doesn’t leak.', 'Remove the cooling fan if you need more room.'], view: { from: [3.2, -0.4, 4.4], at: [1.8, -2.7, 0.2] }, seeThrough: front, motion: { kind: 'pull', out: [[0.3, 0, 0.2], [1.2, 0.7, 0.3]] }, removes: ['psPump', 'psAdjuster', 'psBoltA', 'psBoltB', 'psNutC', 'psAdjust'] },
    ],
  },
  returnPsPump: {
    name: 'Fit power steering pump', tools: ['Torque wrench, foot-pounds'],
    steps: [
      { part: 'psPump', with: ['psAdjuster', 'psBoltA', 'psBoltB', 'psNutC', 'psAdjust'], do: 'Set the pump and its bracket on the engine and tighten the 2 bolts.', specs: [['Torque', '28–38 ft-lb'], ['Bolts', '2']], stuck: ['Start both bolts by hand first.'], view: { from: [3.2, -0.4, 4.4], at: [1.8, -2.7, 0.2] }, seeThrough: front, motion: { kind: 'fit', out: [[0.3, 0, 0.2], [1.2, 0.7, 0.3]] }, fits: ['psPump', 'psAdjuster', 'psBoltA', 'psBoltB', 'psNutC', 'psAdjust'] },
      { part: 'psPump', do: 'Plug in the power steering pressure switch.', specs: [['Where', 'On the pump']], stuck: ['Push until the connector clicks.'], view: { from: [3.2, -0.4, 4.4], at: [1.8, -2.7, 0.2] }, seeThrough: front },
    ],
  },
  moveAcCompressor: {
    name: 'Move A/C compressor', needs: ['removePsBelt'], tools: ['Socket set, metric', 'Strong wire', 'Jack and jack stands'], safety: ['refrigerant', 'stands'],
    steps: [
      { part: 'acCompressor', do: 'Unplug the A/C compressor.', specs: [['Connectors', '1']], stuck: ['Follow the wire from the pulley end of the compressor.'], view: { from: [3.4, -3.4, 3.6], at: [1.7, -4.5, 0.1] }, seeThrough: pump },
      { part: 'acCompressor', do: 'Remove the 4 mounting bolts. Move the compressor aside and tie it to the car.', specs: [size, ['Bolts', '4'], ['Hoses', 'Stay connected']], stuck: ['Hold the compressor up while you take out the last bolt.', 'Don’t let it hang by its hoses, and don’t kink them.'], view: { from: [3.4, -3.4, 3.6], at: [1.7, -4.5, 0.1] }, seeThrough: pump, motion: { kind: 'pull', out: [[0.15, 0, 0.1], [0, -0.7, 0.07]] }, removes: ['acCompressor'] },
    ],
  },
  returnAcCompressor: {
    name: 'Fit A/C compressor', tools: ['Torque wrench, foot-pounds'], safety: ['stands'],
    steps: [
      { part: 'acCompressor', do: 'Set the compressor on its bracket and tighten the 4 mounting bolts.', specs: [['Torque', '15–22 ft-lb'], ['Bolts', '4']], stuck: ['Start all four bolts by hand first.'], view: { from: [3.4, -3.4, 3.6], at: [1.7, -4.5, 0.1] }, seeThrough: pump, motion: { kind: 'fit', out: [[0.15, 0, 0.1], [0, -0.7, 0.07]] }, fits: ['acCompressor'] },
      { part: 'acCompressor', do: 'Plug in the A/C compressor.', specs: [['Connectors', '1']], stuck: ['Keep the wire away from the belt.'], view: { from: [3.4, -3.4, 3.6], at: [1.7, -4.5, 0.1] }, seeThrough: pump },
    ],
  },
  removeWaterPump: {
    name: 'Remove water pump', needs: ['drainCoolant', 'removeTimingBelt', 'removeTensioner', 'removeIdler', 'movePsPump', 'moveAcCompressor'], tools: ['Drain pan, 2 gallons or more', 'Hose clamp pliers', 'Socket set, metric', 'Rags'], safety: ['coolant', 'timing', 'stands'],
    steps: [
      { part: 'bypassHose', with: ['upperClamp', 'lowerClamp'], do: 'Slide the lower clamp back and pull the bypass hose off the water inlet pipe.', specs: [clampTool, ['Where', 'Driver’s side of the water pump', 'check']], stuck: ['Twist the hose to break it loose before you pull.'], view: { from: [2.2, -1.2, 3.6], at: [1.1, -2.9, 0.3] }, seeThrough: front, motion: { kind: 'pull', out: [[0, 0.35, 0.03], [0.5, 1.3, 0.9]] }, removes: ['bypassHose', 'upperClamp', 'lowerClamp'] },
      { part: 'lowerRadiatorHose', do: 'Put the drain pan under the engine. Pull the lower radiator hose off the water inlet pipe.', specs: [clampTool, ['Where', 'Driver’s side, below the power steering pump']], stuck: ['More coolant runs out here.'], label: [2.2, -3.6, -0.9], view: { from: [3.4, -1.4, 3.7], at: [2.2, -3.7, 0.2] }, seeThrough: [...front.filter(p => p !== 'lowerRadiatorHose'), 'body'] },
      { part: 'waterPumpBolts', do: 'Remove the water pump bolts.', specs: [size, ['Bolts', '4', 'check']], stuck: ['Note where each bolt goes. They may differ in length.'], view: middle, seeThrough: hoses, motion: { kind: 'pull', out: [[0, 0, 0.45], [0, 0, 1.4]] }, removes: ['waterPumpBolts'] },
      { part: 'waterPump', with: ['waterInlet', 'waterInletBolts', 'waterInletGasket', 'waterPumpSeal', 'waterInletRing'], do: 'Work the pump loose and pull it forward with the water inlet pipe attached.', specs: [['Tool', 'By hand'], ['Pulls off', 'The water bypass pipe']], stuck: ['Tap the pump with a rubber mallet to break the gasket loose.', 'The water bypass pipe sits in the inlet pipe with an O-ring. Pull straight.'], view: { from: [1.7, -1.9, 3.8], at: [0.6, -3.1, 0.0] }, seeThrough: pump, motion: { kind: 'pull', out: [[0, 0, 0.35], [0, -1.2, 1.0]] }, removes: ['waterPump', 'waterInlet', 'waterInletBolts', 'waterInletGasket', 'waterPumpSeal', 'waterInletRing'] },
      { part: 'waterPumpGasket', do: 'Take off the old gasket and scrape the engine block clean.', specs: [['Tool', 'Plastic scraper']], stuck: ['Stuff a rag in the opening first so nothing falls in.', 'Old gasket left behind causes leaks.'], view: middle, seeThrough: hoses, motion: { kind: 'pull', out: off(0.6, 1.2) }, removes: ['waterPumpGasket'] },
    ],
  },
  fitWaterPump: {
    name: 'Fit new water pump', safety: ['stands'], tools: ['Plastic scraper', 'Torque wrench, foot-pounds'], supplies: ['Rubber adhesive for the water pump seal'],
    steps: [
      { part: 'waterInlet', do: 'Unbolt the water inlet pipe from the old pump and scrape its flange clean.', specs: [size, ['Bolts', '2']], stuck: ['Keep the two bolts for the new pump.'], fits: ['waterInlet'], view: { from: [2.6, -2.0, 3.6], at: [1.4, -3.4, -0.3] }, seeThrough: pump.filter(p => p !== 'waterInlet') },
      { part: 'waterInlet', with: ['waterPump', 'waterInletGasket', 'waterInletBolts'], do: 'Bolt the water inlet pipe to the new pump with a new gasket.', specs: [['Torque', '14–18 ft-lb'], ['Bolts', '2']], stuck: ['Start both bolts by hand before you tighten.'], fits: ['waterPump', 'waterInletGasket', 'waterInletBolts'], view: { from: [2.4, -2.0, 4.0], at: [0.9, -3.2, 0.0] }, seeThrough: pump.filter(p => p !== 'waterInlet') },
      { part: 'waterPumpSeal', do: 'Glue the new rubber seal to the top edge of the new pump.', specs: [['Glue', 'Rubber adhesive']], stuck: ['Clean the edge first and let the glue set.', 'Skip this if the new pump came with the seal on it.'], fits: ['waterPumpSeal'], view: { from: [0.8, -1.4, 3.4], at: [0.1, -2.6, 0.1] }, seeThrough: hoses },
      { part: 'waterInletRing', do: 'Fit a new O-ring on the end of the water bypass pipe and wet it with coolant.', specs: [['Where', 'Behind the water inlet pipe']], stuck: ['Clean the end of the pipe before you fit the O-ring.'], fits: ['waterInletRing'], removes: ['waterPump', 'waterInlet', 'waterInletBolts', 'waterInletGasket', 'waterPumpSeal'], view: { from: [2.8, -2.0, 2.2], at: [1.5, -3.6, -0.9] }, seeThrough: [...pump, 'waterPump', 'waterInletBolts', 'waterInletGasket', 'waterPumpSeal'] },
      { part: 'waterPumpGasket', do: 'Hold the new pump gasket in place on the engine block.', specs: [['Surfaces', 'Clean and dry']], stuck: ['Check that every hole in the gasket lines up with a hole in the block.'], view: middle, seeThrough: hoses, motion: { kind: 'fit', out: off(0.6, 1.2) }, fits: ['waterPumpGasket'] },
      { part: 'waterPump', with: ['waterInlet', 'waterInletBolts', 'waterInletGasket', 'waterPumpSeal'], do: 'Take the rag out. Push the inlet pipe onto the water bypass pipe and seat the pump on the gasket.', specs: [['Tool', 'By hand']], stuck: ['If the pump doesn’t sit flat, the O-ring may be pinched. Pull it off and look.'], view: { from: [1.7, -1.9, 3.8], at: [0.6, -3.1, 0.0] }, seeThrough: pump, motion: { kind: 'fit', out: [[0, 0, 0.35], [0, -1.2, 1.0]] }, fits: ['waterPump', 'waterInlet', 'waterInletBolts', 'waterInletGasket', 'waterPumpSeal'] },
      { part: 'waterPumpBolts', do: 'Start all the pump bolts by hand, then tighten them evenly.', specs: [['Torque', '14–18 ft-lb'], ['Bolts', '4', 'check']], stuck: ['Turn the pump shaft by hand. It must spin freely.'], view: middle, seeThrough: hoses, motion: { kind: 'fit', out: [[0, 0, 0.45], [0, 0, 1.4]] }, fits: ['waterPumpBolts'] },
      { part: 'lowerRadiatorHose', do: 'Push the lower radiator hose onto the water inlet pipe and set its clamp.', specs: [clampTool, ['Where', 'Driver’s side, below the power steering pump']], stuck: ['Push the hose on until it stops.'], label: [2.2, -3.6, -0.9], view: { from: [3.4, -1.4, 3.7], at: [2.2, -3.7, 0.2] }, seeThrough: [...front.filter(p => p !== 'lowerRadiatorHose'), 'body'] },
      { part: 'bypassHose', with: ['upperClamp', 'lowerClamp'], do: 'Push the bypass hose onto the water inlet pipe and set its lower clamp.', specs: [clampTool, ['Where', 'Driver’s side of the water pump', 'check']], stuck: ['Turn the clamp so the tabs can’t touch the belts.'], view: { from: [2.2, -1.2, 3.6], at: [1.1, -2.9, 0.3] }, seeThrough: front, motion: { kind: 'fit', out: [[0, 0.35, 0.03], [0.5, 1.3, 0.9]] }, fits: ['bypassHose', 'upperClamp', 'lowerClamp'] },
    ],
  },
};
