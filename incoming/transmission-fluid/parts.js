// Add to data/parts.js, next to gearbox.
export default {
  transFillPlug: { name: 'Transmission fill plug', nodes: ['gearbox_fill_plug'], axis: [1, 0, 0], specs: [['Torque', '20–35 ft-lb'], ['Size', '24 mm', 'check'], ['Gasket', 'New, 18 mm'], ['Fluid level', 'Bottom edge of this hole'], ['Location', 'Driver’s side, toward the front']] },
  transDrainPlug: { name: 'Transmission drain plug', nodes: ['gearbox_drain_plug'], axis: [1, 0, 0], specs: [['Torque', '20–35 ft-lb'], ['Size', '24 mm', 'check'], ['Gasket', 'New, 18 mm'], ['Location', 'Driver’s side, lower and behind the fill plug']] },
};
// Replaces the gearbox line in data/parts.js: only `specs` is new.
export const changed = {
  gearbox: { name: 'Manual transmission', nodes: ['gearbox'], specs: [['Type', '6-speed manual, Y16M-D'], ['Fluid', 'SAE 75W-90, API GL\u20114'], ['Capacity', '1.8–1.9 qt']] },
};
