# small_brackets
Objects: `front_bracket`, `duct_bracket`, `ac_joint_bracket`, and new `front_bracket_bolts` (2), `duct_bracket_bolts` (3), `ac_joint_bracket_bolts` (2).
Build: `mkjoints.py` (writes anchors.json), then `build.py`; both use `neigh.py`.

**front_bracket** - photo 0223 and scan: yellow zinc stamping with a round lobe, upright side and a foot bolted to the frame rail; aluminium block with an ear and one bolt on it; red cap above the bolt.
Leg now reaches the rail top at z -27.5.
Estimates: slot and corner gussets, hidden weld nut, bolt sizes, the "H" on the cap.

**duct_bracket** - photo 0223 and scan: upright sheet, S-shaped seen from above, light turned edge, 4.4 wide between the front corners.
Estimates: leg to the inner fender, arm under the duct with a rubber cushion, all bolts, holes and beads. Manual page 6294 shows no such bracket, only the duct's own ear and bolt.

**ac_joint_bracket** - hidden under the coolant reservoir: no photo, scan or manual page shows it. All estimate: stamped channel, two feet with a bolt each, seats and stops for the two pipe joints.

**Joints changed**
- `body.front_bracket`: rest -> face, moved on the rail from (-42.28, -12.6) to (-39.75, -8.5), size 4.4 x 2.6. The rail bolt in the photo meets the rail top at (-39.9, -8.4).
- `body.duct_bracket`: same face, size and direction from the real surface, `sink` gone.
- `body.ac_joint_bracket.1/.2`: feet moved 0.75 and 0.57 outwards and inwards to flat floor with room for bolts.
- `ac_joint_bracket.ac_cooler_pipe_2_fittings`: z -25.40 -> -25.46, the real underside of the pipe joint. The other three pipe entries are only written out with absolute places.

**Joints added**: `duct_bracket.fresh_air_duct` (rest), and `*.bolts.N` (thread) with `.seat` (head) for the bolts.

**New objects for the app**
front_bracket_bolts | Front bracket bolts | Hold the bracket to the frame rail and the aluminium block to the bracket.
duct_bracket_bolts | Duct bracket bolts | Hold the bracket to the inner fender and the fresh-air duct to the bracket.
ac_joint_bracket_bolts | A/C joint bracket bolts | Hold the bracket under the A/C pipe joints to the fender floor.

**Left**
- The cushion is shaped to the duct in base/live.blend. When the new fresh_air_duct is accepted, run mkjoints.py, build.py and fit.py again (they pick the accepted duct).
- The bent aluminium pipe round the red cap (scan) is not modeled: no joint and no known other end.
- Nothing bolts the A/C pipe joints down: they lie on the bracket between stops.
- When all moves to the scan's places, the leg heights must be built again from the new joints; the rail stays.
