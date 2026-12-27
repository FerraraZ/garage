// Goes into data/parts.js.
// Replaces: timingCover (split in three), waterPump, crankPulley, acCompressor.
export default {
  // timing drive
  timingBelt: { name: 'Timing belt', number: 'B6S7-12-205D9U', nodes: ['timing_belt'], anchor: [0.1, -0.83, 0.02], specs: [['Replace', 'Every 60,000 mi'], ['Deflection', '0.34–0.45 in (8.5–11.5 mm) at 22\u00a0lb']] },
  camSprocketIntake: { name: 'Intake camshaft sprocket', nodes: ['cam_sprocket_intake'], anchor: [-0.54, -1.36, 0.05], specs: [['Side', 'Passenger side']] },
  camSprocketExhaust: { name: 'Exhaust camshaft sprocket', nodes: ['cam_sprocket_exhaust'], anchor: [0.74, -1.36, 0.05], specs: [['Side', 'Driver’s side']] },
  crankSprocket: { name: 'Crankshaft sprocket', nodes: ['crank_sprocket', 'crank_sprocket_key'], anchor: [0.07, -4.45, 0.1] },
  tensioner: { name: 'Timing belt tensioner', number: 'B660-12-700F', nodes: ['timing_tensioner'], specs: [['Lock bolt', '28–38 ft-lb'], ['Side', 'Passenger side']] },
  tensionerBolt: { name: 'Tensioner lock bolt', nodes: ['timing_tensioner_bolt'], axis: [0, 0, 1], specs: [['Torque', '28–38 ft-lb']] },
  tensionerSpring: { name: 'Tensioner spring', nodes: ['timing_tensioner_spring'], specs: [['Free length', '2.33 in (59.2 mm)']] },
  idler: { name: 'Timing belt idler', number: 'B660-12-730C', nodes: ['timing_idler'], specs: [['Bolt', '28–38 ft-lb'], ['Side', 'Driver’s side']] },
  idlerBolt: { name: 'Idler bolt', nodes: ['timing_idler_bolt'], axis: [0, 0, 1], specs: [['Torque', '28–38 ft-lb']] },
  timingCoverUpper: { name: 'Upper timing belt cover', nodes: ['timing_cover_upper'], specs: [['Bolts', '4', 'check'], ['Torque', '70–95 in-lb']] },
  timingCoverUpperBolts: { name: 'Upper cover bolts', nodes: ['timing_cover_upper_bolts'], specs: [['Bolts', '4', 'check'], ['Torque', '70–95 in-lb']] },
  timingCoverMiddle: { name: 'Middle timing belt cover', nodes: ['timing_cover_middle'], specs: [['Bolts', '2', 'check'], ['Torque', '70–95 in-lb']] },
  timingCoverMiddleBolts: { name: 'Middle cover bolts', nodes: ['timing_cover_middle_bolts'], specs: [['Bolts', '2', 'check'], ['Torque', '70–95 in-lb']] },
  timingCoverLower: { name: 'Lower timing belt cover', nodes: ['timing_cover_lower'], specs: [['Bolts', '2', 'check'], ['Torque', '70–95 in-lb']] },
  timingCoverLowerBolts: { name: 'Lower cover bolts', nodes: ['timing_cover_lower_bolts'], specs: [['Bolts', '2', 'check'], ['Torque', '70–95 in-lb']] },
  timingBackplate: { name: 'Timing mark plate', nodes: ['timing_backplate'] },
  // crankshaft pulley, front to back
  crankPulley: { name: 'Crankshaft pulley', number: 'BPD4-11-401', nodes: ['crank_pulley'], anchor: [0.07, -4.45, 0.8], specs: [['Pulley bolts', '4, 9.1–12.6 ft-lb'], ['Center bolt', '116–122 ft-lb']] },
  crankPulleyBolts: { name: 'Crankshaft pulley bolts', nodes: ['crank_pulley_bolts'], specs: [['Bolts', '4'], ['Torque', '9.1–12.6 ft-lb']] },
  crankSensorPlate: { name: 'Crankshaft sensor plate', nodes: ['crank_sensor_plate'], specs: [['Gap to sensor', '0.020–0.059 in (0.5–1.5 mm)']] },
  crankBoss: { name: 'Crankshaft pulley boss', nodes: ['crank_pulley_boss'], specs: [['Center bolt', '116–122 ft-lb']] },
  crankLockBolt: { name: 'Crankshaft center bolt', nodes: ['crank_pulley_lock_bolt'], axis: [0, 0, 1], specs: [['Torque', '116–122 ft-lb']] },
  crankSensorBody: { name: 'Crankshaft position sensor', nodes: ['crank_sensor'], specs: [['Bolt', '70–95 in-lb'], ['Gap', '0.020–0.059 in (0.5–1.5 mm)']] },
  crankSensorBolt: { name: 'Crankshaft position sensor bolt', nodes: ['crank_sensor_bolt'], specs: [['Torque', '70–95 in-lb']] },
  // water pump
  waterPump: { name: 'Water pump', number: '8ABB-15-010A', nodes: ['water_pump'], anchor: [0.07, -2.94, 0.3], specs: [['Driven by', 'Alternator belt'], ['Bolts', '4', 'check'], ['Torque', '14–18 ft-lb']] },
  waterPumpBolts: { name: 'Water pump bolts', nodes: ['water_pump_bolts'], specs: [['Bolts', '4', 'check'], ['Torque', '14–18 ft-lb']] },
  waterPumpGasket: { name: 'Water pump gasket', nodes: ['water_pump_gasket'] },
  waterPumpSeal: { name: 'Water pump rubber seal', nodes: ['water_pump_seal'], specs: [['Location', 'Top edge of the pump']] },
  waterPumpPulley: { name: 'Water pump pulley', nodes: ['water_pump_pulley'], anchor: [0.07, -2.94, 0.55], specs: [['Driven by', 'Alternator belt'], ['Bolts', '3, 70–95 in-lb']] },
  waterPumpPulleyBolts: { name: 'Water pump pulley bolts', nodes: ['water_pump_pulley_bolts'], specs: [['Bolts', '3'], ['Torque', '70–95 in-lb']] },
  waterInletBolts: { name: 'Water inlet pipe bolts', nodes: ['water_inlet_pipe_bolts'], specs: [['Bolts', '2'], ['Torque', '14–18 ft-lb']] },
  waterInletGasket: { name: 'Water inlet pipe gasket', nodes: ['water_inlet_gasket'] },
  waterInletRing: { name: 'Water bypass pipe O-ring', nodes: ['water_inlet_o_ring'] },
  // other
  valveCoverGasket: { name: 'Valve cover gasket', number: 'BP8J-10-235', nodes: ['valve_cover_gasket'], specs: [['Alternative', 'Flyin’ Miata 04-26005, needs a slight trim']] },
  acCompressor: { name: 'A/C compressor', number: 'NC72-61-K00', nodes: ['ac_compressor', 'ac_pulley'], anchor: [1.7, -4.6, 0.78], specs: [['Driven by', 'Power steering belt'], ['Mounting bolts', '4, 15–22 ft-lb'], ['Refrigerant', 'R-134a, 14.1 oz']] },
  acBracket: { name: 'A/C compressor bracket', nodes: ['ac_compressor_bracket'] },
};
