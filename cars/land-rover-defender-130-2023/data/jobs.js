// Jobs: id: { name, area, files, part, parts, procedures: ['id', ...], view }. Example: data/battery/jobs.js
export default {
  wheelNutTorque: { name: 'Check the wheel nuts', area: 'car', files: ['base'], part: 'frontNuts', parts: [], procedures: ['checkWheelNuts'], view: { from: [36, 14, 22], at: [4, 6, -8] } },
};
