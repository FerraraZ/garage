# power_steering_reservoir
Objects: `power_steering_reservoir` (bottle, neck, dipstick cap, ribbed arm and foot with two steel sleeves, one piece), `power_steering_reservoir_bolts` (2), and the two hoses with their clamps and stubs: `ps_suction_hose`, `ps_reservoir_return_hose`, each with `_clamps` and `_fittings` (names and properties sys, line, role unchanged).

## From the sources
- Manual 5111: bottle with upright wall, round shoulder, slim neck with thick lip; cap with grip on a stem and a disc below.
- Photo 0223: width of the bottle (about 9 cm), place, black molding, neck with ring at its root, cap disc with raised rim and flat tab at the front, waisted grip with raised letters on both ends.
- Manual 5108 shows only the pump end of the hose, nothing of the reservoir.

## Moved clear of the frame rail
| | old | new |
|---|---|---|
| Middle of the bottle, x / y | 42.75 / -8.85 | 39.7 / -11.9 |
| Bottom of the bottle, z | -33.25 | -26.75 |
| Underside of the cap disc, z | -21.9 | -15.4 |

Shift: 3.05 cm to the middle, 3.05 forward, 6.5 up, along the line of sight of photo 0223. With 4.4 / 2.6 / 7 the cap stood 17 px too far left in the photo; now cap, neck and shoulder lie on the photo. Height and width of the bottle are unchanged.
Lowest points: reservoir -27.17 (ends of the foot, outboard of the rail), bottle -26.75, stubs -26.88 and -27.00. The hoses go down on the inboard side of the rail.

## Estimates
- The mounting: foot flat on the inboard face of the raised step, ribbed arm of 4 cm over the rail, two M6 bolts through sleeves. No separate bracket was needed. Neither manual nor photo shows the mounting.
- Everything below the shoulder: height, hollow bottom, parting line, sockets of the two pipe stubs, directions of the hoses.
- Letters on the grip: FLUID at the rear is a likely reading of the blurred photo, ATF at the front is a guess.
- The dipstick itself is hidden and not modeled (cap and bottle are one object, the bottle is solid inside).

## Joints
All in `anchors.json`, absolute (`on` empty). Old and new place:

| joint | old | new | new direction |
|---|---|---|---|
| body.power_steering_reservoir | [47.971, -9.305, -26.613] | [48.019, -10.0, -26.38] | [-0.9792, 0.0, 0.203] |
| body.power_steering_reservoir_bolts.1 | [47.971, -14.055, -26.613] | [48.019, -14.75, -26.38] | [-0.9792, 0.0, 0.203] |
| power_steering_reservoir.bolts.1 | [47.031, -14.055, -26.418] | [47.079, -14.75, -26.185] | [-0.9792, 0.0, 0.203] |
| body.power_steering_reservoir_bolts.2 | [47.971, -4.555, -26.613] | [48.019, -5.25, -26.38] | [-0.9792, 0.0, 0.203] |
| power_steering_reservoir.bolts.2 | [47.031, -4.555, -26.418] | [47.079, -5.25, -26.185] | [-0.9792, 0.0, 0.203] |
| power_steering_reservoir.ps_suction_hose | [38.748, -5.159, -32.263] | [35.5, -8.55, -25.2] | [-0.6217, 0.5014, -0.6017] |
| ps_suction_hose_fittings.hose | [38.748, -5.159, -32.263] | [35.5, -8.55, -25.2] | [-0.6217, 0.5014, -0.6017] |
| power_steering_reservoir.ps_suction_hose_fittings | [39.094, -5.596, -32.02] | [35.997, -8.951, -24.719] | [-0.6217, 0.5014, -0.6017] |
| ps_reservoir_return_hose_fittings.hose | [38.631, -10.337, -33.81] | [34.95, -13.8, -25.2] | [-0.5218, 0.0201, -0.8529] |
| power_steering_reservoir.ps_reservoir_return_hose_fittings | [39.803, -10.002, -32.93] | [35.72, -13.83, -23.942] | [-0.5218, 0.0201, -0.8529] |
| ps_suction_hose.clamps.1 | [38.104, -4.372, -32.764] | [34.816, -7.998, -25.862] | [-0.6217, 0.5014, -0.6017] |
| ps_reservoir_return_hose.clamps.2 | [37.798, -10.564, -34.491] | [34.376, -13.778, -26.138] | [0.5218, -0.0201, 0.8529] |
| ps_suction_hose.clamps.2 | [22.251, 3.094, -29.712] | [22.251, 3.094, -29.712] | [-0.962, -0.259, 0.084] |
| ps_reservoir_return_hose.clamps.1 | [38.236, -18.815, -56.053] | [38.236, -18.815, -56.053] | [-0.096, 0.995, 0.038] |

- `body.power_steering_reservoir`: same plane and direction, moved along the face; contact 10.6 x 1.1 cm, held by the bolts.
- `ps_suction_hose.clamps.2` and `ps_reservoir_return_hose.clamps.1` have not moved. They were measured from a moved joint, so they are written out here.
- `power_steering_reservoir.ps_suction_hose` has `a` = `ps_suction_hose_fittings`: the stub in the hose belongs to that object.
- The far ends of both hoses (pump, cooler pipe) are unchanged.

## Hoses
- `lines.json`: the two changed entries of src2/spec/lines.json, only `path` differs. The way of both is an estimate as before. Tightest bend: suction hose 4.7 cm, return hose 2.3 cm.
- `src/` is a copy of model, spec, work and ref of src2 with these joints and ways.
- `sh make.sh` builds all: `joints.py` (all places) -> `src/model/sys_oil_ps_ac.py` -> `build.py`. The middle of the bottle is in joints.py and in build.py: change both.
- `fit.py` here is kit/fit.py, but takes the ends of these two hoses from src/work/sys_oil_ps_ac.json. The kit's own version reads the old src2/work and reports 3 MISALIGNED lines (8.48, 8.48 and 9.98 cm) until lines and joints are merged into src2 and that system is built again.

## New object
power_steering_reservoir_bolts | Power steering reservoir bolts | Two bolts hold the reservoir on the raised step beside the frame rail.

## Pictures
`close.jpg` reservoir alone, `close_with_hoses.jpg`, `beside.jpg` photo and model, `car.jpg` and `car_front.jpg` in the car with air pipes and hoses hidden (car_front also without radiator and fans).

## Left
- The step needs two M6 threads at the bolt joints.
