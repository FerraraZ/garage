// The places on the car: where the camera stands when a step has no view of its own, and the light. App units: 1 = 10 cm, [to the car's left, up, forward], from the middle of the front axle, on the ground.
export const areas = {
  car: { name: 'Car', view: { from: [42.9, 32.1, 40], at: [0, 7.9, -16.3], wide: true }, light: { at: [0, 7.9, -16.3], turn: 0, reach: 26.8 } },
  bay: { name: 'Engine bay', view: { from: [0, 27.7, 14.5], at: [0, 8.9, 0], wide: true }, light: { at: [0, 8.9, 0], turn: 0, reach: 9 } },
  cabin: { name: 'Interior', view: { from: [1.2, 18.7, -27], at: [0, 9.8, -12.3], wide: true }, light: { at: [0, 9.8, -12.3], turn: 180, reach: 9 } },
  trunk: { name: 'Trunk', view: { from: [0, 25.7, -49.1], at: [0, 8.9, -37.1], wide: true }, light: { at: [0, 8.9, -37.1], turn: 180, reach: 9 } },
};
// key: { name, area, model }. `base` has to be there: parts without a `file` are in it. `shell: true` marks the body around the car, which Hide body takes off.
export const files = {
  base: { name: 'car', area: 'bay', model: 'model/base.glb.txt' },
};
// what loads first
export const first = ['base'];
