// Goes into data/parts.js. Center panel job and everything on the dashboard and console. Ids are the names of the model objects.
const dashDriver = ['Tool', 'Phillips screwdriver, No.\u00a02', 'check'], dashOut = [0, 0.375, -0.927];
const dash = (id, name, more = {}) => ({ [id]: { name, file: 'dash', nodes: [id], ...more } });
const dashNow = { until: 'centerPanel/factory' }, dashNew = { spare: 'centerPanel/factory' };

export default {
  // dashboard
  ...dash('dash_upper', 'Dashboard, upper', { anchor: [-1.4, 0.75, -7.2] }),
  ...dash('dash_lower', 'Dashboard, lower', { anchor: [-1.4, -1.6, -7.7] }),
  ...dash('dash_crossbar', 'Dashboard crossbar'),
  ...dash('dash_glovebox', 'Glovebox', { anchor: [-3.3, -1.5, -7.75], specs: [['Hinge pins', '2']] }),
  ...dash('dash_airbag_door', 'Passenger airbag cover', { anchor: [-3.4, 0.1, -7.6], specs: [['Behind it', 'Passenger airbag']] }),
  ...dash('dash_lower_panel', 'Lower panel', { anchor: [3.1, -2.1, -7.75], specs: [['Location', 'Under the steering column'], ['Screws', '1', 'check'], ['Also held by', 'Tabs and pins']] }),
  ...dash('dash_lower_panel_screw', 'Lower panel screw', { axis: [0, -0.95, -0.3], specs: [dashDriver, ['Quantity', '1', 'check']] }),
  ...dash('dash_hazard_switch', 'Hazard warning switch', { axis: dashOut }),
  ...dash('dash_center_frame', 'Center panel frame', { anchor: [0.95, -1.7, -7.7] }),
  // center panel
  ...dash('dash_center_panel_cut', 'Center panel, cut', { ...dashNow, anchor: [1.05, -1.3, -7.75], specs: [['Lower opening', 'Cut out for the transceiver'], ['Clips', '4 at the sides, 2 at the top'], ['Screws', '2, at the bottom']] }),
  ...dash('dash_center_panel', 'Center panel', { ...dashNew, number: 'NE45-55-210', anchor: [1.05, -1.3, -7.75], specs: [['Fits', '2004–2005 with turbo'], ['Clips', '4 at the sides, 2 at the top'], ['Clip number', 'J001-64-345', 'check'], ['Screws', '2, at the bottom']] }),
  ...dash('dash_center_panel_screws', 'Center panel screws', { axis: dashOut, anchor: [0.72, -3.04, -8.5], specs: [dashDriver, ['Quantity', '2'], ['Location', 'Bottom edge, behind the console']] }),
  ...dash('dash_radio', 'Radio', { anchor: [0, -1.25, -7.85], specs: [['Make', 'Dual DCPA724W'], ['Size', 'Double DIN']] }),
  ...dash('dash_radio_trim', 'Radio trim ring', { anchor: [0.93, -1.2, -7.85], specs: [['Held by', 'Clips', 'check']] }),
  ...dash('dash_radio_plug', 'Radio connectors', { specs: [['Quantity', '2', 'check'], ['Location', 'Behind the radio']] }),
  ...dash('dash_radio_loom', 'Radio harness', {}),
  ...dash('dash_heater_panel', 'Heater control panel', { anchor: [0.3, -2.0, -8.15], specs: [['Location', 'Below the radio']] }),
  ...dash('dash_heater_covers', 'Heater panel end covers', { ...dashNew, anchor: [0.88, -2.07, -8.15], specs: [['Quantity', '2'], ['Location', 'Left and right end of the heater control panel'], ['Print material', 'ABS']] }),
  // passenger airbag switch and lighter
  ...dash('dash_airbag_switch', 'Passenger airbag switch', { ...dashNew, number: 'NC72-66-6H0', anchor: [0, -2.62, -8.42], specs: [['Fits', '2001–2005'], ['Also switches off', 'Passenger’s seat belt pretensioner'], ['Bulbs', '2'], ['Held by', 'Tabs']] }),
  ...dash('dash_airbag_switch_key', 'Airbag switch key cylinder', { ...dashNew, axis: dashOut, specs: [['Turned with', 'Ignition key', 'check'], ['Positions', 'ON and OFF']] }),
  ...dash('dash_airbag_switch_plug', 'Airbag switch connector', { anchor: [0.12, -2.97, -7.65], specs: [['Places', '8'], ['Wires', '6'], ['Location', 'Behind the lower opening of the center panel', 'check']] }),
  ...dash('dash_lighter_socket', 'Cigarette lighter socket', { ...dashNew, number: 'F146-66-250', axis: dashOut, specs: [['Fuse', 'CIGAR, 20\u00a0A'], ['Light ring', 'N066-66-251', 'check']] }),
  ...dash('dash_lighter_plug', 'Cigarette lighter', { ...dashNew, axis: dashOut, specs: [['Sold with', 'The socket, F146-66-250']] }),
  ...dash('dash_lighter_connector', 'Cigarette lighter connector', { anchor: [-0.66, -2.83, -7.85], specs: [['Wires', '2, yellow and black'], ['Location', 'Behind the lower opening of the center panel', 'check']] }),
  // transceiver
  ...dash('dash_transceiver', 'Transceiver front panel', { ...dashNow, anchor: [0.02, -2.55, -8.5], specs: [['Make', 'Icom IC-706MKIIG'], ['Main unit', 'Somewhere else in the car', 'check']] }),
  ...dash('dash_transceiver_bracket', 'Transceiver bracket', { ...dashNow, specs: [['Screws', '2', 'check']] }),
  ...dash('dash_transceiver_screws', 'Transceiver bracket screws', { ...dashNow, axis: dashOut, anchor: [0.33, -2.98, -8.4], specs: [['Tool', 'Phillips screwdriver', 'check'], ['Quantity', '2', 'check']] }),
  ...dash('dash_transceiver_cable', 'Transceiver cable', { ...dashNow, specs: [['Runs to', 'Main unit of the transceiver', 'check']] }),
  // console
  ...dash('dash_console', 'Console', { anchor: [0.8, -2.8, -11.6], specs: [['Screws', '5']] }),
  ...dash('dash_tunnel', 'Transmission tunnel'),
  ...dash('dash_shift_boot', 'Shift lever boot', { anchor: [0.3, -2.5, -9.7] }),
  ...dash('dash_shift_knob', 'Shift knob', { axis: [0.053, 1, -0.1], specs: [['Fits on', 'Thread of the shift lever']] }),
  ...dash('dash_shift_lever', 'Shift lever', { anchor: [0.15, -2.1, -9.68] }),
  ...dash('dash_console_screws_bin', 'Console screws, storage box', { axis: [0, 1, 0], anchor: [0.36, -3.7, -13.8], specs: [dashDriver, ['Quantity', '2'], ['Location', 'Bottom of the storage box']] }),
  ...dash('dash_console_screw_switch', 'Console screw, window switch', { axis: [0, 1, 0], specs: [dashDriver, ['Location', 'Under the power window switch']] }),
  ...dash('dash_console_screw_side_l', 'Console screw, driver’s side', { axis: [1, 0, 0], specs: [dashDriver, ['Location', 'Front of the console']] }),
  ...dash('dash_console_screw_side_r', 'Console screw, passenger’s side', { axis: [-1, 0, 0], specs: [dashDriver, ['Location', 'Front of the console']] }),
  ...dash('dash_console_screw_cover_l', 'Screw cover, driver’s side', { axis: [1, 0, 0] }),
  ...dash('dash_console_screw_cover_r', 'Screw cover, passenger’s side', { axis: [-1, 0, 0] }),
};
