// power mirror job: add inside the object in data/procedures.js
// removeDoorTrim, fitDoorTrim, removeDoorSpeaker, fitDoorSpeaker come from the power window job, disconnectBattery and connectBattery are shared.
  removeMirrorGlass: {
    name: 'Remove the mirror glass', tools: ['Work gloves', 'Safety glasses'], safety: ['mirrorGlass'],
    steps: [
      { part: 'mirror_glass', with: ['mirror_glass_holder'], do: 'Push the top edge of the glass in.', specs: [['Tool', 'By hand']],
        stuck: ['Push until the glass stops. The bottom edge comes toward you.', 'Warm the mirror first in cold weather. Cold plastic breaks easily.'], pose: { parts: ['mirror_glass', 'mirror_glass_holder', 'mirror_pivot_plate'], pivot: [8.997, 0.789, -12.221], axis: [0.995, 0, -0.1], deg: -7 }, view: { from: [8.0, 0.2, -15.4], at: [8.95, 0.72, -12.35] } },
      { part: 'mirror_glass', with: ['mirror_glass_holder'], do: 'Pull the bottom edge out until the clips let go, then take the glass off.', specs: [['Clips', '4']],
        stuck: ['Put your fingers behind the bottom edge and pull evenly.', 'If wires go to the glass, unplug them before you take it away.'], pose: { parts: ['mirror_glass', 'mirror_glass_holder', 'mirror_pivot_plate'], pivot: [8.997, 0.789, -12.221], axis: [0.995, 0, -0.1], deg: 0 }, motion: { kind: 'pull', out: [[-0.03, 0.015, -0.3], [-0.15, 0.25, -1.5]] }, removes: ['mirror_glass', 'mirror_glass_holder'], view: { from: [8.0, 0.2, -15.4], at: [8.95, 0.72, -12.35] } },
    ],
  },
  fitMirrorGlass: {
    name: 'Fit the mirror glass', tools: ['Work gloves', 'Safety glasses', 'Clean cloth'], safety: ['mirrorGlass'],
    steps: [
      { part: 'mirror_glass_holder', with: ['mirror_glass'], do: 'Set the glass on the frame and press the bottom until the lower clips snap in.', specs: [['Clips', '2 lower']],
        stuck: ['Line up all four clips with the openings in the frame first.', 'Press through a cloth, with your palm.'], motion: { kind: 'fit', out: [[-0.03, 0.015, -0.3], [-0.15, 0.25, -1.5]] }, fits: ['mirror_glass', 'mirror_glass_holder'], view: { from: [8.0, 0.2, -15.4], at: [8.95, 0.72, -12.35] } },
      { part: 'mirror_glass_holder', with: ['mirror_glass'], do: 'Press the top until the upper clips snap in.', specs: [['Clips', '2 upper']],
        stuck: ['The gap around the glass should be even.', 'Pull lightly on each corner. No corner should come off.'], view: { from: [8.1, 1.35, -15.6], at: [8.95, 0.72, -12.35] } },
    ],
  },
  seatMirrorFrame: {
    name: 'Seat the mirror frame', tools: [], safety: [],
    steps: [
      { part: 'mirror_pivot_plate', do: 'Press the frame in at the bottom until it snaps onto the lower drive pin.', specs: [['Tool', 'By hand'], ['Location', 'Below the middle screw']],
        stuck: ['Look in from the side to line up the ball on the pin with the frame.', 'If the ball or its socket is broken, the frame won’t stay on. The mirror needs replacing.'], view: { from: [8.4, -0.5, -14.9], at: [8.98, 0.7, -12.3] } },
      { part: 'mirror_pivot_plate', do: 'Press the frame in at the outer side until it snaps onto the outer drive pin.', specs: [['Tool', 'By hand'], ['Location', 'On the side away from the door']],
        stuck: ['Tilt the frame toward the outer side while you press.'], view: { from: [8.1, 1.35, -15.6], at: [8.95, 0.72, -12.35] } },
      { part: 'mirror_pivot_plate', do: 'Rock the frame and check that it stays on both pins.', specs: [['Tool', 'By hand']], stuck: ['If it lifts off again, the ball or its socket is worn.'], view: { from: [8.1, 1.35, -15.6], at: [8.95, 0.72, -12.35] } },
    ],
  },
  tightenMirrorFrame: {
    name: 'Tighten the pivot screw', tools: ['Phillips screwdriver'], safety: [],
    steps: [
      { part: 'mirror_pivot_screw', do: 'Tighten the middle screw a little until the frame stops wobbling.', specs: [['Tool', 'Phillips screwdriver'], ['Turn', 'A quarter turn at a time', 'check']],
        stuck: ['The screw works against a spring. Don’t tighten it all the way down.', 'If it keeps turning without getting tight, the thread is stripped and the mirror needs replacing.'], motion: { kind: 'turn', deg: -90 }, view: { from: [8.1, 1.35, -15.6], at: [8.95, 0.72, -12.35] } },
      { part: 'mirror_pivot_plate', do: 'Tilt the frame by hand in all four directions.', specs: [['Tool', 'By hand']], stuck: ['It should tilt with light resistance. If it sticks, loosen the screw a little.'], view: { from: [8.1, 1.35, -15.6], at: [8.95, 0.72, -12.35] } },
    ],
  },
  unplugMirror: {
    name: 'Unplug the mirror', tools: [], safety: [],
    steps: [
      { part: 'mirror_door_connector', do: 'Squeeze the lock clip and pull the two connectors apart.', specs: [['Tool', 'By hand'], ['Location', 'Behind the door speaker']],
        stuck: ['Pull on the connectors, not on the wires.', 'The connector may be taped or clipped inside the door.'], pose: { parts: ['mirror_door_connector'], pivot: [7.397, -1.44, -9.52], axis: [1, 0, 0], deg: -9 }, view: { from: [4.7, -2.7, -10.3], at: [7.8, -3.2, -9.85] }, seeThrough: [] },
    ],
  },
  plugInMirror: {
    name: 'Plug in the mirror', tools: [], safety: [],
    steps: [
      { part: 'mirror_door_connector', do: 'Push the two connectors together until they click.', specs: [['Tool', 'By hand'], ['Location', 'Behind the door speaker']],
        stuck: ['Pull lightly on the connectors. They should stay together.'], pose: { parts: ['mirror_door_connector'], pivot: [7.397, -1.44, -9.52], axis: [1, 0, 0], deg: 0 }, view: { from: [4.7, -2.7, -10.3], at: [7.8, -3.2, -9.85] } },
    ],
  },
  removeMirror: {
    name: 'Remove the mirror', tools: ['Phillips screwdriver'], safety: [],
    steps: [
      { part: 'mirror_housing', do: 'Fold the mirror forward.', specs: [['Tool', 'By hand']], stuck: ['Push the outer end toward the front of the car. The two screws come into view in the base.'], pose: { parts: ['mirror_housing', 'mirror_arm', 'mirror_actuator', 'mirror_actuator_screws', 'mirror_pin_outer', 'mirror_pin_lower', 'mirror_pivot_plate', 'mirror_pivot_screw', 'mirror_glass_holder', 'mirror_glass', 'mirror_head_wires'], pivot: [7.855, 0.278, -12.1], axis: [0.24, 0.971, 0], deg: -75 }, view: { from: [10.4, 1.7, -14.6], at: [8.0, 0.3, -12.0] } },
      { part: 'mirror_screw_rear', do: 'Remove the rear screw.', specs: [['Tool', 'Phillips screwdriver', 'check']], stuck: ['Hold the mirror so it doesn’t fold back.', 'Cover the paint around the base with a cloth.'], motion: { kind: 'turn', deg: 300, lift: 0.34 }, removes: ['mirror_screw_rear'], view: { from: [7.3, 2.9, -13.9], at: [7.87, 0.25, -12.35] } },
      { part: 'mirror_screw_front', do: 'Hold the mirror and remove the front screw.', specs: [['Tool', 'Phillips screwdriver', 'check']], stuck: ['The mirror can tip once this screw is out.'], motion: { kind: 'turn', deg: 300, lift: 0.34 }, removes: ['mirror_screw_front'], view: { from: [9.9, 2.3, -13.4], at: [7.87, 0.25, -11.85] }, seeThrough: ['mirror_housing', 'mirror_arm', 'mirror_base'] },
      { part: 'mirror_base', with: ['mirror_housing', 'mirror_arm', 'mirror_actuator', 'mirror_actuator_screws', 'mirror_pin_outer', 'mirror_pin_lower', 'mirror_pivot_plate', 'mirror_pivot_screw', 'mirror_glass_holder', 'mirror_glass', 'mirror_head_wires', 'mirror_base_gasket', 'mirror_cable', 'mirror_connector'], do: 'Lift the mirror off and pull its cable up out of the door.', specs: [['Tool', 'By hand']], stuck: ['Turn the connector lengthwise to get it through the hole.', 'Guide the cable from inside the door.'],
        motion: { kind: 'pull', out: [[0.1, 0.4, 0], [0.5, 1.8, 0]] }, removes: ['mirror_base', 'mirror_housing', 'mirror_arm', 'mirror_actuator', 'mirror_actuator_screws', 'mirror_pin_outer', 'mirror_pin_lower', 'mirror_pivot_plate', 'mirror_pivot_screw', 'mirror_glass_holder', 'mirror_glass', 'mirror_head_wires', 'mirror_base_gasket', 'mirror_cable', 'mirror_connector'], view: { from: [11.4, 2.4, -15.4], at: [8.2, 0.55, -11.7] } },
    ],
  },
  fitMirror: {
    name: 'Fit the mirror', tools: ['Phillips screwdriver'], safety: [],
    steps: [
      { part: 'mirror_base', with: ['mirror_housing', 'mirror_arm', 'mirror_actuator', 'mirror_actuator_screws', 'mirror_pin_outer', 'mirror_pin_lower', 'mirror_pivot_plate', 'mirror_pivot_screw', 'mirror_glass_holder', 'mirror_glass', 'mirror_head_wires', 'mirror_base_gasket', 'mirror_cable', 'mirror_connector'], do: 'Feed the cable into the door and set the mirror on its base.', specs: [['Gasket', 'Between the base and the door']], stuck: ['Put the connector through the hole first.', 'Check that the gasket lies flat and the cable isn’t pinched.'],
        motion: { kind: 'fit', out: [[0.1, 0.4, 0], [0.5, 1.8, 0]] }, fits: ['mirror_base', 'mirror_housing', 'mirror_arm', 'mirror_actuator', 'mirror_actuator_screws', 'mirror_pin_outer', 'mirror_pin_lower', 'mirror_pivot_plate', 'mirror_pivot_screw', 'mirror_glass_holder', 'mirror_glass', 'mirror_head_wires', 'mirror_base_gasket', 'mirror_cable', 'mirror_connector'], view: { from: [11.4, 2.4, -15.4], at: [8.2, 0.55, -11.7] } },
      { part: 'mirror_screw_front', do: 'Fit the front screw and turn it in a few turns.', specs: [['Tool', 'Phillips screwdriver', 'check']], stuck: ['Start it by hand so it doesn’t go in crooked.'], motion: { kind: 'turn', deg: -300, lift: 0.34, fit: true }, fits: ['mirror_screw_front'], view: { from: [9.9, 2.3, -13.4], at: [7.87, 0.25, -11.85] }, seeThrough: ['mirror_housing', 'mirror_arm', 'mirror_base'] },
      { part: 'mirror_screw_rear', do: 'Fit the rear screw, then tighten both screws.', specs: [['Tool', 'Phillips screwdriver', 'check']], stuck: ['Tighten them until the base sits firmly. More force can strip the thread.'], motion: { kind: 'turn', deg: -300, lift: 0.34, fit: true }, fits: ['mirror_screw_rear'], view: { from: [7.3, 2.9, -13.9], at: [7.87, 0.25, -12.35] } },
      { part: 'mirror_housing', do: 'Fold the mirror back until it clicks into place.', specs: [['Tool', 'By hand']], stuck: ['The mirror should cover both screws.'], pose: { parts: ['mirror_housing', 'mirror_arm', 'mirror_actuator', 'mirror_actuator_screws', 'mirror_pin_outer', 'mirror_pin_lower', 'mirror_pivot_plate', 'mirror_pivot_screw', 'mirror_glass_holder', 'mirror_glass', 'mirror_head_wires'], pivot: [7.855, 0.278, -12.1], axis: [0.24, 0.971, 0], deg: 0 }, view: { from: [10.4, 1.7, -14.6], at: [8.0, 0.3, -12.0] } },
    ],
  },
  removeMirrorSwitch: {
    name: 'Remove the mirror switch', tools: [], safety: [],
    steps: [
      { part: 'mirror_switch', with: ['mirror_switch_knob', 'mirror_switch_connector'], do: 'Reach behind the switch, squeeze its left and right sides and push it out.', specs: [['Tool', 'By hand'], ['Location', 'Left of the center panel']],
        stuck: ['Squeeze both sides at the same time to free the clips.'], pose: { parts: ['mirror_switch', 'mirror_switch_knob', 'mirror_switch_connector'], pivot: [1.85, -1.305, -7.54], axis: [1, 0, 0], deg: 0, move: [0, 0.17, -0.47] }, view: { from: [0.59, -0.315, -9.04], at: [1.85, -1.265, -7.59] } },
      { part: 'mirror_switch_connector', do: 'Press the lock tab and pull the connector off the switch.', specs: [['Tool', 'By hand']], stuck: ['Pull on the connector, not on the wires.'], pose: { parts: ['mirror_switch_connector'], pivot: [1.85, -1.305, -7.54], axis: [1, 0, 0], deg: 0, move: [0, 0.04, -0.12] }, view: { from: [0.59, -0.315, -9.04], at: [1.85, -1.265, -7.59] } },
    ],
  },
  fitMirrorSwitch: {
    name: 'Fit the mirror switch', tools: [], safety: [],
    steps: [
      { part: 'mirror_switch_connector', do: 'Push the connector onto the switch until it clicks.', specs: [['Tool', 'By hand']], stuck: ['The connector only fits one way.'], pose: { parts: ['mirror_switch_connector'], pivot: [1.85, -1.305, -7.54], axis: [1, 0, 0], deg: 0, move: [0, 0.17, -0.47] }, view: { from: [0.59, -0.315, -9.04], at: [1.85, -1.265, -7.59] } },
      { part: 'mirror_switch', with: ['mirror_switch_knob', 'mirror_switch_connector'], do: 'Push the switch into the dashboard until its clips snap in.', specs: [['Tool', 'By hand']], stuck: ['Tuck the wires in first so they don’t get pinched.'], pose: { parts: ['mirror_switch', 'mirror_switch_knob', 'mirror_switch_connector'], pivot: [1.85, -1.305, -7.54], axis: [1, 0, 0], deg: 0 }, view: { from: [1.54, -0.565, -9.64], at: [1.85, -1.295, -7.54] } },
    ],
  },
  fitMirrorFuse: {
    name: 'Replace the fuse', tools: ['Fuse puller'], supplies: ['Blade fuse, 10 A'], safety: [],
    steps: [
      { do: 'Push a new 10 amp fuse into the RADIO slot.', specs: [['Location', 'Fuse panel under the dashboard, driver’s side'], ['Fuse', 'No. 8, RADIO, 10 A']], stuck: ['Never fit a stronger fuse.', 'If the new fuse blows too, there is a short in the circuit. Have the wiring checked.'], view: { from: [1.54, -0.565, -9.64], at: [1.85, -1.295, -7.54] } },
    ],
  },
  testMirror: {
    name: 'Test the mirror', tools: [], safety: [],
    steps: [
      { part: 'mirror_glass', do: 'Turn the ignition to ACC and move the mirror in all four directions.', specs: [['Switch', 'Left of the center panel'], ['Selector', 'Slide it to the side you’re testing']], stuck: ['Hold each direction for about 3 seconds.'], view: { from: [8.1, 1.35, -15.6], at: [8.95, 0.72, -12.35] } },
      { part: 'mirror_glass', do: 'Sit in the driver’s seat and adjust the mirror to your view.', specs: [], stuck: ['You should just see the side of the car at the inner edge of the glass.'], view: { from: [8.1, 1.35, -15.6], at: [8.95, 0.72, -12.35] } },
    ],
  },
