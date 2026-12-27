// Goes into data/jobs.js, as two separate jobs.
const before = ['drainCoolant', 'removeUnderCover', 'removeAirHose1', 'removeStrutBar', 'removeAirPipe1', 'removePsBelt', 'loosenPumpPulley', 'removeAltBelt', 'disconnectRadiatorHoses', 'removeCoilsPlugs', 'removeValveCover', 'removeFrontPulleys', 'removeTimingCovers', 'removeTimingBelt'];
const after = ['fitTimingBelt', 'setBeltTension', 'fitTimingCovers', 'fitFrontPulleys', 'fitValveCover', 'fitCoilsPlugs', 'connectRadiatorHoses'];
const last = ['fitStrutBar', 'fitAirHose1', 'checkEngineOil', 'refillCoolant', 'checkFront', 'checkAltBelt', 'checkPsBelt', 'fitUnderCover'];
const faint = ['radiator', 'radiatorCap', 'fans', 'condenser', 'intercooler', 'reservoir', 'reservoirHose', 'upperRadiatorHose', 'throttleHose', 'bypassHose', 'tee', 'thermostat', 'airHose1', 'airHose2', 'airHose8', 'airPipe1', 'airPipe5', 'airBypassValve', 'airBypassHose', 'vacuumHose', 'wastegateTee', 'wastegatePressure', 'wastegateActuator', 'wastegateValve', 'throttleElbow', 'psBelt', 'altBelt', 'waterPumpPulley', 'waterPumpPulleyBolts', 'crankPulley', 'crankPulleyBolts', 'crankSensorPlate', 'timingCoverUpper', 'timingCoverUpperBolts', 'timingCoverMiddle', 'timingCoverMiddleBolts', 'timingCoverLower', 'timingCoverLowerBolts', 'valveCover'];
export default {
  timingBelt: {
    name: 'Timing belt', part: 'timingBelt', parts: ['timingBelt', 'valveCoverGasket'], view: { from: [-0.6, -0.9, 6.6], at: [0.07, -2.7, 0.1] }, seeThrough: faint,
    procedures: [...before, ...after, 'fitAltBelt', 'fitPsBelt', 'fitAirPipe1', ...last],
    also: [
      { id: 'tensioner', part: 'tensioner', why: 'It only comes off with the timing belt off.', insert: [['removeTimingBelt', ['removeTensioner', 'fitTensioner']]] },
      { id: 'idler', part: 'idler', why: 'It only comes off with the timing belt off.', insert: [['removeTimingBelt', ['removeIdler', 'fitIdler']]] },
      { id: 'altBelt', part: 'altBelt', why: 'It comes off for this job. Put a new one on instead of the old one.' },
      { id: 'psBelt', part: 'psBelt', why: 'It comes off for this job. Put a new one on instead of the old one.' },
    ],
    related: [['waterPump', 'It sits behind this belt and needs the same parts removed.']],
  },
  waterPump: {
    name: 'Water pump', part: 'waterPump', parts: ['waterPump', 'waterPumpGasket', 'waterPumpSeal', 'waterInletGasket', 'waterInletRing', 'valveCoverGasket'], view: { from: [1.0, -1.9, 5.4], at: [0.2, -3.0, 0.1] }, seeThrough: [...faint, 'timingBelt', 'psPump', 'psAdjuster'],
    procedures: [...before, 'removeTensioner', 'removeIdler', 'removeAirCleaner', 'removeHeatShield', 'movePsPump', 'moveAcCompressor', 'removeWaterPump', 'fitWaterPump', 'returnAcCompressor', 'returnPsPump', 'fitHeatShield', 'fitTensioner', 'fitIdler', ...after, 'fitAltBelt', 'fitPsBelt', 'fitAirPipe1', 'fitAirCleaner', ...last],
    also: [
      { id: 'timingBelt', part: 'timingBelt', why: 'It comes off for this job. Put a new one on instead of the old one.' },
      { id: 'tensioner', part: 'tensioner', why: 'It comes off for this job.' },
      { id: 'idler', part: 'idler', why: 'It comes off for this job.' },
      { id: 'altBelt', part: 'altBelt', why: 'It comes off for this job. Put a new one on instead of the old one.' },
      { id: 'psBelt', part: 'psBelt', why: 'It comes off for this job. Put a new one on instead of the old one.' },
    ],
    related: [['timingBelt', 'It comes off for this job.']],
  },
};
