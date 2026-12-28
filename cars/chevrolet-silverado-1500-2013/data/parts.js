// Every part the app can name: { name, number, nodes: [object names in the 3D file], file, specs: [[label, value]], axis }. All fields: docs/jobs.md
import details from './details.js';
import joins from './joins.js';

const parts = {
  body: { name: 'Hood, fenders and doors', nodes: ['body', 'nose'] },
  cab: { name: 'Cab', nodes: ['cab'] },
  windshield: { name: 'Windshield', nodes: ['windshield'] },
  rearWindow: { name: 'Rear window', nodes: ['rear_window'] },
  frontDoorGlass: { name: 'Front door glass', nodes: ['front_door_glass', 'front_door_glass_r'] },
  rearDoorGlass: { name: 'Rear door glass', nodes: ['rear_door_glass', 'rear_door_glass_r'] },
  mirrors: { name: 'Outside mirrors', nodes: ['mirror', 'mirror_r'] },
  doorHandles: { name: 'Door handles', nodes: ['door_handles', 'door_handles_r'] },
  sideMoldings: { name: 'Side moldings', nodes: ['side_molding', 'side_molding_r'] },
  runningBoards: { name: 'Side steps', nodes: ['running_board', 'running_board_r'] },
  grille: { name: 'Grille', nodes: ['grille'] },
  headlights: { name: 'Headlights', nodes: ['headlight', 'headlight_r'] },
  frontBumper: { name: 'Front bumper', nodes: ['front_bumper'] },
  bed: { name: 'Bed', nodes: ['bed', 'bed_front', 'wheel_housing', 'wheel_housing_r'] },
  tailgate: { name: 'Tailgate', nodes: ['tailgate'] },
  taillights: { name: 'Taillights', nodes: ['taillight', 'taillight_r'] },
  rearBumper: { name: 'Rear bumper', nodes: ['rear_bumper'] },
  underbody: { name: 'Frame and underbody', nodes: ['underbody'] },
  frontWheels: { name: 'Front wheels', nodes: ['wheel_front', 'wheel_front_r', 'wheel_front_rim', 'wheel_front_rim_r'], specs: [['Tires on this truck', '275/55R20']] },
  rearWheels: { name: 'Rear wheels', nodes: ['wheel_rear', 'wheel_rear_r', 'wheel_rear_rim', 'wheel_rear_rim_r'], specs: [['Tires on this truck', '275/55R20', 'check']] },
};
for (const id in parts) Object.assign(parts[id], details[id], joins[id]);
export default parts;
