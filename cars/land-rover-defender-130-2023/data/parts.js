// Every part the app can name: { name, number, nodes: [object names in the 3D file], file, specs: [[label, value]], axis }. All fields: docs/jobs.md
import details from './details.js';
import joins from './joins.js';

const parts = {
  hood: { name: 'Hood', nodes: ['hood'] },
  body: { name: 'Fenders, doors and tailgate', nodes: ['body'] },
  cab: { name: 'Roof and pillars', nodes: ['cab'] },
  windshield: { name: 'Windshield', nodes: ['windshield'] },
  frontDoorGlass: { name: 'Front door glass', nodes: ['front_door_glass', 'front_door_glass_r'] },
  rearDoorGlass: { name: 'Rear door glass', nodes: ['rear_door_glass', 'rear_door_glass_r'] },
  rearSideGlass: { name: 'Rear side glass', nodes: ['rear_side_glass', 'rear_side_glass_r'] },
  rearWindow: { name: 'Rear window', nodes: ['rear_window'] },
  mirrors: { name: 'Outside mirrors', nodes: ['mirror', 'mirror_r'], head: { at: [10, 13.4, -10.5], size: 4 } },
  doorHandles: { name: 'Door handles', nodes: ['door_handles', 'door_handles_r'] },
  sideVents: { name: 'Fender vents', nodes: ['side_vent', 'side_vent_r'] },
  archTrims: { name: 'Wheel arch trims', nodes: ['arch_front', 'arch_front_r', 'arch_rear', 'arch_rear_r'] },
  sills: { name: 'Sill trims', nodes: ['sill', 'sill_r'] },
  sideMoldings: { name: 'Side moldings', nodes: ['side_molding', 'side_molding_r'], head: { at: [9.7, 4.8, -15.3], size: 9 } },
  roofRails: { name: 'Roof rails', nodes: ['roof_rail', 'roof_rail_r'] },
  antenna: { name: 'Roof antenna', nodes: ['antenna'] },
  grille: { name: 'Grille', nodes: ['grille'] },
  headlights: { name: 'Headlights', nodes: ['headlight', 'headlight_r'] },
  frontVents: { name: 'Fog lights and vents', nodes: ['front_vent', 'front_vent_r'] },
  frontBumper: { name: 'Front bumper', nodes: ['front_bumper'] },
  lowerGrille: { name: 'Lower grille', nodes: ['lower_grille'] },
  hoodLettering: { name: 'Hood lettering', nodes: ['hood_lettering'] },
  wipers: { name: 'Windshield wipers', nodes: ['wipers'] },
  sideMarkers: { name: 'Front side markers', nodes: ['side_marker', 'side_marker_r'], head: { at: [9.9, 6.2, 4.4], size: 3 } },
  mudFlaps: { name: 'Mud flaps', nodes: ['mud_flap_front', 'mud_flap_front_r', 'mud_flap_rear', 'mud_flap_rear_r'], head: { at: [8.6, 3.2, -4.7], size: 4 } },
  wheelNuts: { name: 'Wheel nuts', nodes: ['wheel_front_nuts', 'wheel_front_nuts_r', 'wheel_rear_nuts', 'wheel_rear_nuts_r'], axis: [1, 0, 0], specs: [['Count', '5 on each wheel']], head: { at: [9.6, 4.07, 0], size: 3 } },
  taillights: { name: 'Taillights', nodes: ['taillight', 'taillight_r'] },
  rearBumper: { name: 'Rear bumper', nodes: ['rear_bumper'] },
  tailgateHandle: { name: 'Tailgate handle', nodes: ['tailgate_handle'] },
  tailgateHinges: { name: 'Tailgate hinge', nodes: ['tailgate_hinges'] },
  spareCarrier: { name: 'Spare wheel carrier', nodes: ['spare_carrier'] },
  spareWheel: { name: 'Spare wheel', nodes: ['spare_wheel', 'spare_wheel_rim', 'spare_wheel_nuts'], specs: [['Tires', '255/60R20', 'check']] },
  underbody: { name: 'Underbody', nodes: ['underbody'] },
  frontWheels: { name: 'Front wheels', nodes: ['wheel_front', 'wheel_front_r', 'wheel_front_rim', 'wheel_front_rim_r'], specs: [['Tires', '255/60R20', 'check']] },
  rearWheels: { name: 'Rear wheels', nodes: ['wheel_rear', 'wheel_rear_r', 'wheel_rear_rim', 'wheel_rear_rim_r'], specs: [['Tires', '255/60R20', 'check']] },
};
for (const id in parts) Object.assign(parts[id], details[id], joins[id]);
export default parts;
