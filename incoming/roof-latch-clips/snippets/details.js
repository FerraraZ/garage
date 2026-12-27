// ---- soft top latches. Above `export default`:
const twice = o => Object.fromEntries(Object.entries(o).flatMap(([k, v]) => [[k, v], [k + 'R', v]]));

// ---- inside `export default { ... }`:
  // soft top and windshield frame
  roofHeader: { does: 'Top edge of the windshield. The front of the soft top closes against it.' },
  roofBow: { does: 'Stiff front edge of the soft top. Both latches are screwed to it.' },
  roofFabric: { does: 'Covers the cabin. Folds down behind the seats.' },
  roofWeatherstrip: { does: 'Seals the front of the soft top against the windshield frame.' },
  ...twice({
    roofStriker: { does: 'Catches the latch hook. Its cup holds the latch cap.' },
    roofStrikerBolts: { does: 'Hold the striker on the windshield frame.' },
    roofLatchBase: { does: 'Carries the handle and the hook. The peg at its front lines the top up with the windshield frame.' },
    roofLatchScrews: { does: 'Hold the latch on the front bow of the soft top.' },
    roofLatchHandle: { does: 'Pulls the hook tight on the striker as it closes.' },
    roofLatchHook: { does: 'Grips the striker and pulls the top down onto the windshield frame.' },
    roofLatchNut: { does: 'Sets the length of the hook, and so how tight the top sits.' },
    roofLatchProtector: { does: 'Keeps the adjusting nut from turning.' },
    roofLatchLock: { does: 'Keeps the handle shut until it is pressed.' },
    roofLatchPins: { does: 'Let the handle, the hook and the lock button turn.' },
    roofLatchSpring: { does: 'Holds the hook in place while the latch is open.' },
    roofCap: { does: 'Fills the space between the latch peg and the cup in the striker. Without it the top rattles and both wear.' },
    roofCapScrew: { does: 'Holds the cap on the latch.' },
  }),
