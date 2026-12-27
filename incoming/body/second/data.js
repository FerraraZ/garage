// parts.js: new entries on top of the first version
export const parts = {
  cowl: { name: 'Cowl panel', nodes: ['cowl'] },
  frontPillarLeft: { name: 'Front door pillar, driver’s side', nodes: ['front_pillar_left'] },
  frontPillarRight: { name: 'Front door pillar, passenger’s side', nodes: ['front_pillar_right'] },
};
// details.js: new entries
export const details = {
  cowl: { does: 'Joins the firewall to the windshield and carries the cowl grille, wipers and hood hinges.' },
  frontPillarLeft: { does: 'Carries the door hinges and the rear edge of the front fender.' },
  frontPillarRight: { does: 'Carries the door hinges and the rear edge of the front fender.' },
};
// add these to every list that has the body panels
export const bodyPanels = ['cowl', 'frontPillarLeft', 'frontPillarRight'];
