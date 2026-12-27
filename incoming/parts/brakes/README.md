# brakes: booster and master cylinder

## Objects
- `brake_booster`: two steel shells with a rolled seam and 16 lances, stepped front dish, gasket and four studs to the firewall, two studs for the cylinder, vacuum elbow in a rubber grommet.
- `brake_booster_nuts`: four nuts on the cabin side of the firewall.
- `brake_master_cylinder`: cast cylinder with flange, two inlets, two outlets, front plug, screw plug; reservoir, cap, level sensor with lead and plug.
- `brake_master_cylinder_nuts`: two nuts with spring washers.

## From the manual
- 5272: gasket with four corner holes, nuts on the cabin side, dish shape, two studs level with each other, elbow on the front shell. The drawing labels one firewall nut and shows the four-hole gasket; four nuts follow from that.
- 5280, 5282: two-stud flange with nut and washer, O-ring on the spigot, two inlets, outlets at the front inlet and at the front end, lances in the seam, slotted collar of the cap, sensor lead with plug.

## From photo 0223
- Milky, smooth tapered tank, wide front neck with a rib, black seal ring, flat black cap with a slotted collar and raised print, dark sensor plug on the driver's side. The skirt of the cap is smooth, so it has slots and no ribs. The seam of the booster shows behind the hose.
- The tank sits 0.7 cm to the middle of the car from the cylinder; it still sits about 1 to 2 cm off the photo.

## Estimates
- All sizes of booster and cylinder, stud spacing, inside of the plug, position of MIN and MAX, plug and screw at the cylinder, back of the tank, wording on the cap (the photo shows print but it cannot be read).
- Booster: 19.4 cm across, 7.7 cm from firewall to cylinder (was 5.2). The photo hints at a larger one that sits higher. The brake pipe joint block beside it, the pipes and the hose leave no more room.
- The four firewall studs sit round the old joint, 2.9 cm off the middle of the shells, because the wall joint stays and the cylinder must meet its pipe. Hidden behind the booster.
- The front shell is pressed in under the vacuum hose to clear it. Not seen in a source.

## Joints changed or added
- `body.brake_booster`: same place and plane; size is now the gasket (was the whole shell), held by `brake_booster_nuts`.
- `brake_booster.brake_master_cylinder`: 2.55 cm further forward (y 47.7, was 50.25), because the booster is deeper. Held by `brake_master_cylinder_nuts`.
- `brake_booster.brake_vacuum_hose_booster`, `brake_master_cylinder.brake_pipe_mc_a_fittings`: unchanged places, written as absolute positions.
- New: `brake_booster.brake_booster_nuts.1-4`, `body.brake_booster_nuts.1-4`, `brake_booster.brake_master_cylinder_nuts.1-2`, `brake_master_cylinder.nuts.1-2`.

## New objects
brake_booster_nuts | Brake booster nuts | Four nuts in the cabin that hold the brake booster to the firewall.
brake_master_cylinder_nuts | Master cylinder nuts | Two nuts that hold the master cylinder to the brake booster.

## Left
- The firewall needs four 9 mm holes at x 46.55 / 53.45, z -17.15 / -22.85, and a hole for the push rod. The studs now pass through a wall without holes. Push rod and clevis are not modeled.
- The second outlet (front end, driver's side) is open: the manual shows a second pipe to the joint block, the model has only `brake_pipe_mc_a`.
- The level sensor plug has its harness half, with a short taped tail that ends free (the body harness is not modeled).
- The bracket that the manual puts on the cylinder studs is on the firewall in the model (`brake_pipe_joint`).
- The fluid level seen in the photo is not shown: there is no material for it.
