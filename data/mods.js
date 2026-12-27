// Mods of the car, one folder each. To add one: write its folder (data/undertray/ is the example, rules in incoming/AREAS.md, "Mods") and add it here. To drop it, take it out here.
import rollbar from './rollbar/index.js';
import undertray from './undertray/index.js';

export const list = [rollbar, undertray];
// one kind of thing from all of them: places, files, parts, details, procedures, jobs, checks or safety
export default kind => Object.assign({}, ...list.map(m => m[kind]));
