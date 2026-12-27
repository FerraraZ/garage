  // ---- data/parts.js: new parts
  oilDrainPlug: { name: 'Oil drain plug', nodes: ['oil_drain_plug'], axis: [-1, 0, 0], specs: [['Torque', '22–30 ft-lb'], ['Thread', '14 mm'], ['Location', 'Passenger side of the oil pan', 'check']] },
  oilDrainWasher: { name: 'Oil drain plug washer', number: '9956-41-400', nodes: ['oil_drain_washer'], axis: [-1, 0, 0], specs: [['Size', '14 mm'], ['Replace', 'At every oil change']] },
  oilFilterStud: { name: 'Oil filter stud', nodes: ['oil_filter_stud'] },
  dipstickTube: { name: 'Dipstick tube', nodes: ['dipstick_tube', 'dipstick_tube_fittings'], specs: [['Bracket nut', '1, 70–95 in-lb']] },
  // ---- data/parts.js: replace these four lines
  oilFilter: { name: 'Oil filter', number: 'B6Y1-14-3029A', nodes: ['oil_filter'], axis: [-1, 0, 0], specs: [['Turn', '1\u00a01/6\u00a0turns after contact'], ['Torque', '8.7–11.5 ft-lb'], ['Replace', 'Every 5,000 miles']] },
  oilPan: { name: 'Oil pan', number: 'BP6D-10-400A', nodes: ['oil_pan'], specs: [['Drain plug', '22–30 ft-lb'], ['Pan bolts', '18, 70–95 in-lb']] },
  oilCap: { name: 'Oil filler cap', nodes: ['oil_cap'], axis: [0, 1, 0], anchor: [0.65, 0.2, -0.91], specs: [['Oil', '5W-20', 'check'], ['With filter', '4.0 qt'], ['Without filter', '3.8 qt']] },
  dipstick: { name: 'Engine oil dipstick', nodes: ['dipstick'], specs: [['Level', 'Between L and F']] },
