// Jack, stands and chocks. They show only while a step uses them.
export default {
  jackFront: { name: 'Floor jack', file: 'jacking', nodes: ['jack_front_frame'], spare: true },
  jackFrontArm: { name: 'Floor jack arm', file: 'jacking', nodes: ['jack_front_arm'], spare: true },
  jackFrontSaddle: { name: 'Floor jack saddle', file: 'jacking', nodes: ['jack_front_saddle'], spare: true },
  jackFrontHandle: { name: 'Floor jack handle', file: 'jacking', nodes: ['jack_front_handle'], spare: true },
  jackRear: { name: 'Floor jack', file: 'jacking', nodes: ['jack_rear_frame'], spare: true },
  jackRearArm: { name: 'Floor jack arm', file: 'jacking', nodes: ['jack_rear_arm'], spare: true },
  jackRearSaddle: { name: 'Floor jack saddle', file: 'jacking', nodes: ['jack_rear_saddle'], spare: true },
  jackRearHandle: { name: 'Floor jack handle', file: 'jacking', nodes: ['jack_rear_handle'], spare: true },
  standFront: { name: 'Front jack stands', file: 'jacking', nodes: ['stand_front', 'stand_front_r'], spare: true, specs: [['Quantity', '2'], ['Rating', '2 tons or more', 'check'], ['Place', 'Seam under the side sill, between the two notches']] },
  standRear: { name: 'Rear jack stands', file: 'jacking', nodes: ['stand_rear', 'stand_rear_r'], spare: true, specs: [['Quantity', '2'], ['Rating', '2 tons or more', 'check'], ['Place', 'Seam under the side sill, between the two notches']] },
  chocksFront: { name: 'Front wheel chocks', file: 'jacking', nodes: ['chocks_front', 'chocks_front_r'], spare: true, specs: [['Quantity', '2 per wheel']] },
  chocksRear: { name: 'Rear wheel chocks', file: 'jacking', nodes: ['chocks_rear', 'chocks_rear_r'], spare: true, specs: [['Quantity', '2 per wheel']] },
};
