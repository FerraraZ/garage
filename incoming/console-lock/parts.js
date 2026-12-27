// Console lid lock job. Goes into data/parts.js
export default {
  conlock_lid_outer: { name: 'Console lid', file: 'conlock', nodes: ['conlock_lid_outer'], number: 'NC72-64-450E-02', specs: [['Sold as', 'Whole lid'], ['Color code', '02, black']], anchor: [0.2, -2.04, -13.7] },
  conlock_lid_inner: { name: 'Lid inner panel', file: 'conlock', nodes: ['conlock_lid_inner'], specs: [['Held by', '9 clips', 'check']], anchor: [-0.2, -2.3, -13.9] },
  conlock_cushions: { name: 'Lid cushions', file: 'conlock', nodes: ['conlock_cushions'], number: 'B092-64-046', specs: [['Count', '2']] },
  conlock_hinge_pin: { name: 'Lid hinge pin', file: 'conlock', nodes: ['conlock_hinge_pin'], specs: [['Location', 'Rear end of the lid', 'check']], axis: [0, 0, -1] },
  conlock_latch: { name: 'Finger latch', file: 'conlock', nodes: ['conlock_latch'], number: 'NC72-64-453B-02', specs: [['From Mazda', 'Discontinued', 'check'], ['Print material', 'ABS'], ['Location', 'Driver’s side edge of the lid', 'check']] },
  conlock_latch_base: { name: 'Finger latch plate', file: 'conlock', nodes: ['conlock_latch_base'], specs: [['Fastened by', '1 screw']] },
  conlock_latch_spring: { name: 'Finger latch spring', file: 'conlock', nodes: ['conlock_latch_spring'], specs: [['Count', '1', 'check']] },
  conlock_latch_screw: { name: 'Finger latch screw', file: 'conlock', nodes: ['conlock_latch_screw'], specs: [['Screws', '1'], ['Tool', 'Phillips screwdriver']], axis: [0, -1, 0] },
  conlock_stay: { name: 'Lid catch', file: 'conlock', nodes: ['conlock_stay'], number: 'N066-64-452-02', specs: [['Also called', 'Console lid stopper'], ['From Mazda', 'Discontinued', 'check'], ['Print material', 'ABS'], ['Pocket', 'Opens to the rear', 'check']], anchor: [-0.07, -2.5, -15.15] },
  conlock_stay_screws: { name: 'Lid catch screws', file: 'conlock', nodes: ['conlock_stay_screws'], specs: [['Screws', '2'], ['Tool', 'Phillips screwdriver']], anchor: [0.13, -2.38, -15.17], axis: [0, -1, 0] },
  conlock_lock_body: { name: 'Lid lock', file: 'conlock', nodes: ['conlock_lock_body'], number: 'N1Y1-76-2B0', specs: [['Sold as', 'Lock with key'], ['Fastened by', '2 screws from below']], anchor: [-0.13, -2.45, -15.55] },
  conlock_lock_barrel: { name: 'Key cylinder', file: 'conlock', nodes: ['conlock_lock_barrel'], specs: [['Turn to lock', 'A quarter turn', 'check']], anchor: [-0.13, -2.08, -15.54], axis: [0, 1, 0] },
  conlock_lock_pin: { name: 'Lock pin', file: 'conlock', nodes: ['conlock_lock_pin'], specs: [['Moves', 'About 1 cm', 'check']], anchor: [-0.06, -2.47, -15.33] },
  conlock_lock_screws: { name: 'Lid lock screws', file: 'conlock', nodes: ['conlock_lock_screws'], specs: [['Screws', '2'], ['Tool', 'Phillips screwdriver']], anchor: [0.07, -2.3, -15.5], axis: [0, -1, 0] },
  conlock_key: { name: 'Key', file: 'conlock', nodes: ['conlock_key'], spare: true, anchor: [-0.13, -1.9, -15.54], axis: [0, 1, 0] },
};
