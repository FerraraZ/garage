  // ---- inside `export default { ... }`
  latchCaps: {
    name: 'Soft top latch caps', area: 'cabin', files: ['roof'], part: 'roofCap', parts: ['roofCap', 'roofCapR'], view: { from: [3.5, 4.7, -11.6], at: [4.42, 3.72, -13.0] }, seeThrough: ['roofHeader', 'roofBow', 'roofFabric', 'roofWeatherstrip', 'roofStriker'],
    procedures: ['lowerTop', 'fitCapDriver', 'fitCapPassenger', 'closeTop'],
    related: [['latchAdjust', 'If a gap is still off.']],
  },
  latchAdjust: {
    name: 'Soft top latch adjustment', area: 'cabin', files: ['roof'], part: 'roofLatchNut', parts: [], view: { from: [3.5, 2.2, -14.6], at: [4.45, 3.6, -13.05] },
    procedures: ['adjustLatch'],
    related: [['latchCaps', 'Fit missing caps first.']],
  },
