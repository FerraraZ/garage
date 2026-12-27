// ---- soft top latches. Above `const parts`:
const latch = (id, name, node, more = {}) => ({
  [id]: { name: `${name}, driver’s side`, nodes: [`roof_${node}`], file: 'roof', ...more },
  [id + 'R']: { name: `${name}, passenger’s side`, nodes: [`roof_${node}_r`], file: 'roof', ...more, ...(more.anchor && { anchor: [-more.anchor[0], more.anchor[1], more.anchor[2]] }), ...(more.axis && { axis: [-more.axis[0], more.axis[1], more.axis[2]] }) },
});

// ---- inside `const parts = { ... }`:
  // soft top and windshield frame
  roofHeader: { name: 'Windshield frame', nodes: ['roof_header'], file: 'roof', specs: [['Gap to the top', '3–7 mm'], ['Height difference', '2 mm or less']] },
  roofBow: { name: 'Front bow of the soft top', nodes: ['roof_bow'], file: 'roof' },
  roofFabric: { name: 'Soft top', nodes: ['roof_fabric'], file: 'roof' },
  roofWeatherstrip: { name: 'Front weatherstrip', nodes: ['roof_weatherstrip'], file: 'roof' },
  ...latch('roofStriker', 'Latch striker', 'striker'),
  ...latch('roofStrikerBolts', 'Striker bolts', 'striker_bolts', { specs: [['Torque', '87–130 in-lb'], ['Bolts', '2', 'check']], axis: [-0.115, -0.984, -0.138] }),
  ...latch('roofLatchBase', 'Soft top latch', 'latch_base'),
  ...latch('roofLatchScrews', 'Latch screws', 'latch_screws', { specs: [['Torque', '38–54 in-lb'], ['Screws', '3']], anchor: [4.73, 3.65, -13.03], axis: [-0.115, -0.984, -0.138] }),
  ...latch('roofLatchHandle', 'Latch handle', 'latch_handle'),
  ...latch('roofLatchHook', 'Latch hook', 'latch_hook'),
  ...latch('roofLatchNut', 'Latch adjusting nut', 'latch_nut', { specs: [['Clockwise', 'Top sits tighter'], ['Size', '10 mm', 'check']], axis: [-0.146, 0.154, -0.977] }),
  ...latch('roofLatchProtector', 'Nut protector', 'latch_protector'),
  ...latch('roofLatchLock', 'Lock button', 'latch_lock'),
  ...latch('roofLatchPins', 'Latch pins', 'latch_pins'),
  ...latch('roofLatchSpring', 'Hook spring', 'latch_spring'),
  ...latch('roofCap', 'Latch cap', 'cap', { number: '29-19000', spare: 'latchCaps', specs: [['Replaces', 'ND30-R1-311'], ['End', 'Squared off'], ['Per latch', '1']] }),
  ...latch('roofCapScrew', 'Cap screw', 'cap_screw', { specs: [['Screws', '1 per cap']], axis: [0.115, 0.984, 0.138] }),
