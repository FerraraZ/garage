// The tools that the steps use. Common ones come from the list all cars share (data/tools.js): put their ids in `use`. Others go below.
import known from '../../../data/tools.js';

const use = ['torqueFt'];
export default {
  ...Object.fromEntries(use.map(id => [id, known[id]])),
  wheelSocket: { name: 'Socket that fits the wheel nuts' },
};
