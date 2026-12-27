// Add to data/jobs.js.
export default {
  transFluid: {
    name: 'Transmission fluid', part: 'gearbox', parts: [], view: { from: [5.2, -8.6, -5.0], at: [0.7, -5.2, -6.2] }, seeThrough: ['catalyticConverter', 'oxygenSensorFront', 'oxygenSensorRear', 'body'],
    procedures: ['raiseWholeCar', 'drainTransmission', 'fillTransmission', 'lowerWholeCar', 'checkTransmission'],
  },
};
