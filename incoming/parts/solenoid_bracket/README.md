# solenoid_bracket
Objects: `solenoid_bracket` (solenoid valve on its bracket), `solenoid_bracket_bolts` (one bolt).

**From the sources**
- Photo 0223 (the only one that shows it): stamped black bracket with rounded tab, one flange bolt, tapering plate over the coil, turned-down front edge cut out in an arc; round coil can lying across with a white paint dot; plug housing at the right-hand end of the car (x-) pointing forward; valve head at the other end standing above the plate, with one hose port to the front and one along the coil.
- 5807: same kind of solenoid: coil can, plug housing on one end, head with one port along and one across the coil. 5676: two terminals, two ports. 5816: place and hose layout.

**Estimates**
- Size of coil, head and housing under the plate; closed rear side; sheet 1.6 mm; M6 bolt; ribs and snap legs of the head.

**Joints**
- `valve_cover.solenoid_bracket`: `open: false` and `by` added. Position, direction and size are unchanged.
- new `solenoid_bracket.bolts.1` (thread in the valve cover) and `solenoid_bracket.bolts.1.seat` (head on the tab).

**New object for the app**
solenoid_bracket_bolts | Wastegate solenoid bolt | Holds the bracket of the wastegate solenoid valve to the front of the valve cover.

**Left**
- On photo 0223 the bolt stands more upright and sits about 1.5 to 2 cm further to the driver's side and 1 cm higher. Joint and flat seat on the finished valve cover face the front at x -2, so tab and bolt are there. To follow the photo, the seat of the valve cover has to move first.
- The valve cover has a flat seat but no drilled hole; the shank stands 0.55 cm deep in it.
- The plug of the wire is modeled slightly tilted in the housing (part of the wire, not changed).
