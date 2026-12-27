# valve_bracket
Objects: `valve_bracket`, `boost_sensor`, `egr_boost_solenoid`, `purge_solenoid`, `vtcs_switch`, `boost_sensor_hose`, `boost_sensor_hose_clamps` (2), `boost_sensor_bolts` (2), `purge_solenoid_bolt` (1), `vtcs_switch_nut` (1), `valve_bracket_bolts` (2).

## From the manual
- Page 5816: names of the parts, all on one bracket, the solenoid valve of the sensor on the outside, purge valve in front, vacuum switch towards the engine.
- Page 5807: solenoid valve: square coil housing, foot that slides on the bracket, plug housing across the body, filter cap at one end, two hose ends at right angles at the other.
- Page 5610: place of the BARO/MAP sensor (no. 10).
## From photo 0223
- Shelf with rolled front edge, tab with rivet, ramp, low tab with bolt, arm behind the sensor, plate under the switch.
- Sensor on an upright plate, both bolts facing the driver's side, stud ends behind, yellow and white label, socket, grey connector with round rear cap. The printing on the label cannot be read, lines stand for it.
- Round vacuum switch, folded metal cover and black connector of the purge valve, white mark, spring clamp on the second hose end of the solenoid valve.
## Estimates
- Heights: one photo gives only the line of sight. They follow the hose joints.
- Leg of the bracket, its foot and the two body bolts; plug housings, underside of all valves, block with the two hose ends of the purge valve, plug of the vacuum switch, way of the short hose.
- What the bolt on the low tab holds: here the frame of the purge valve.

## Joints
- `body.valve_bracket`: same place and plane, size 4.0 x 2.0 instead of 3.0 x 0.7 (a foot with two bolts). New: its two bolts.
- `valve_bracket.boost_sensor`, `.egr_boost_solenoid`, `.purge_solenoid`, `.vtcs_switch`: moved to the real seats (photo): upright plate, underside of the shelf, underside of the low tab, plate on the hanger. No sink any more.
- New: bolts and nut of these parts, short hose with two ends and two clamps.
- Joints to the four hoses: same place, direction and size, only written as absolute positions because the seats they hung on moved.

## New objects for the app
boost_sensor_hose | Boost sensor hose | Brings the pressure from the solenoid valve to the BARO/MAP sensor.
boost_sensor_hose_clamps | Boost sensor hose clamps | Two spring clamps hold the short hose on the solenoid valve and the sensor.
boost_sensor_bolts | Boost sensor bolts | Two bolts hold the BARO/MAP sensor on the bracket.
purge_solenoid_bolt | Purge solenoid valve bolt | Holds the purge solenoid valve on the bracket.
vtcs_switch_nut | VTCS vacuum switch nut | Holds the vacuum switch on its plate from below.
valve_bracket_bolts | Valve bracket bolts | Two bolts hold the bracket on the body.

## Left
- The plate of the strut tower in the present body (x from -60, y 19 to 31) is wider than in the photo. It hides half of the vacuum switch and the cover and connector of the purge valve from above. They sit where the photo shows them, just below that plate; a narrower tower in the new body shows them.
- Cable of the sensor connector and wires of the purge connector end after 1 cm: the model has no harness there.
- The large black ring round the vacuum switch and two small loose wire ends in the photo are not modeled: not identified.
- In the photo the hose to the solenoid valve passes in front of the low tab, in the model behind it. The hose was not to be moved.
