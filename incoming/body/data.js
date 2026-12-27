// parts.js: new and changed entries. crossmember, steeringGear, engineMounts and body keep their ids.
export const parts = {
  crossmember: { name: 'Front crossmember', nodes: ['subframe'] },
  crossmemberBolts: { name: 'Front crossmember bolts and nuts', nodes: ['crossmember_bolts', 'crossmember_nuts'] },
  frontCrossbar: { name: 'Front crossbar', nodes: ['front_crossbar'] },
  steeringGear: { name: 'Steering gear', nodes: ['steering_gear'] },
  steeringGearClamps: { name: 'Steering gear clamps', nodes: ['steering_gear_clamps', 'steering_gear_bolts'] },
  engineMounts: { name: 'Engine mounts', number: 'NC10-39-040', nodes: ['engine_mount_left', 'engine_mount_right'] },
  engineMountBolts: { name: 'Engine mount bolts and nuts', nodes: ['engine_mount_bolts', 'engine_mount_nuts'] },
  frameRailLeft: { name: 'Front frame rail, driver’s side', nodes: ['frame_rail_left'] },
  frameRailRight: { name: 'Front frame rail, passenger’s side', nodes: ['frame_rail_right'] },
  innerFenderLeft: { name: 'Inner fender, driver’s side', nodes: ['inner_fender_left'] },
  innerFenderRight: { name: 'Inner fender, passenger’s side', nodes: ['inner_fender_right'] },
  strutTowerLeft: { name: 'Strut tower, driver’s side', nodes: ['strut_tower_left'] },
  strutTowerRight: { name: 'Strut tower, passenger’s side', nodes: ['strut_tower_right'] },
  strutBrackets: { name: 'Strut tower bar brackets', nodes: ['strut_bracket_left', 'strut_bracket_right'] },
  radiatorSupport: { name: 'Radiator support', nodes: ['radiator_support', 'radiator_lower_support'] },
  radiatorSupportBolts: { name: 'Radiator support bolts', nodes: ['radiator_support_bolts'] },
  body: { name: 'Firewall and floor', nodes: ['body'] },
};
// details.js: new and changed entries
export const details = {
  crossmember: { does: 'Carries the engine, steering gear and front suspension.' },
  crossmemberBolts: { does: 'Fasten the front crossmember and crossbar to the frame rails.' },
  frontCrossbar: { does: 'Ties the rear ends of the front crossmember arms together.' },
  steeringGearClamps: { does: 'Hold the steering gear on the front crossmember.' },
  engineMountBolts: { does: 'Fasten the engine mounts to the engine and the front crossmember.' },
  frameRailLeft: { does: 'Carries the front crossmember, the bumper beam and the undertray.' },
  frameRailRight: { does: 'Carries the front crossmember, the bumper beam and the undertray.' },
  innerFenderLeft: { does: 'Separates the wheel from the engine bay and carries parts on that side.' },
  innerFenderRight: { does: 'Separates the wheel from the engine bay and carries parts on that side.' },
  strutTowerLeft: { does: 'Holds the upper end of the front shock absorber and spring.' },
  strutTowerRight: { does: 'Holds the upper end of the front shock absorber and spring.' },
  strutBrackets: { does: 'Hold the strut tower bar on the strut towers.' },
  radiatorSupport: { does: 'Carries the radiator, A/C condenser, charge air cooler and hood latch.' },
  radiatorSupportBolts: { does: 'Fasten the radiator support.' },
  body: { does: 'Separates the engine bay from the cabin and carries the brake booster and clutch master cylinder.' },
};
// where jobs and procedures list 'body' in seeThrough, faint, clear, open or pump, list all of these
export const bodyPanels = ['body', 'frameRailLeft', 'frameRailRight', 'innerFenderLeft', 'innerFenderRight', 'strutTowerLeft', 'strutTowerRight', 'strutBrackets', 'radiatorSupport', 'radiatorSupportBolts'];
// where they list 'crossmember': this too
export const crossmemberSet = ['crossmember', 'crossmemberBolts', 'frontCrossbar'];
