// Goes into data/joins.js (or let model/joins_app.py write it from anchors.json).
export default {
  clusterHood: { on: ['clusterHoodClips'] },
  clusterOldLens: { on: ['clusterOld'] }, clusterNewLens: { on: ['clusterNew'] },
  clusterScrew1: { holds: ['clusterOld'] }, clusterScrew2: { holds: ['clusterOld'] }, clusterScrew3: { holds: ['clusterOld'] }, clusterScrew4: { holds: ['clusterOld'] },
  clusterPlug1: { on: ['clusterOld', 'clusterHarness'] }, clusterPlug2: { on: ['clusterOld', 'clusterHarness'] }, clusterPlug3: { on: ['clusterOld', 'clusterHarness'] },
  clusterSwitch: { on: ['clusterColumn'] }, clusterStalkLights: { on: ['clusterSwitch'] }, clusterStalkWiper: { on: ['clusterSwitch'] },
  clusterSteeringWheel: { on: ['clusterColumn'] }, clusterCoverUpper: { on: ['clusterCoverLower'] }, clusterCoverLower: { on: ['clusterColumn'] },
  clusterCoverScrew1: { holds: ['clusterCoverLower', 'clusterCoverUpper'] }, clusterCoverScrew2: { holds: ['clusterCoverLower', 'clusterCoverUpper'] }, clusterCoverScrew3: { holds: ['clusterCoverLower', 'clusterColumn'] },
};
