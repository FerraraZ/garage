// Parts that belong together in the view.
// the hood and what swings up with it. `pivot` and `axis`: its hinges, in app units; `deg`: how far it opens
export const hood = { file: 'exterior', parts: ['hood', 'hoodHinges', 'hoodHingeBolts', 'hoodStriker', 'hoodStrikerBolts', 'hoodStops', 'washerNozzles'], pivot: [0, 0.2, -7.28], axis: [1, 0, 0], deg: -52 };
// if one of these is in the way of a job on something else, all of them go see-through
export const together = [['clusterSteeringWheel', 'clusterColumn', 'clusterCoverUpper', 'clusterCoverLower', 'clusterStalkLights', 'clusterStalkWiper']];
