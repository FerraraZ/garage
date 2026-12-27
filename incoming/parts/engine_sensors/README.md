# engine_sensors
Objects: `cam_sensor` (head, barrel with sealing ring, ear with metal sleeve, arm, connector shell with plug and catch, three wires), `cam_sensor_bolt`, `crank_sensor_connector` (steel holder, both connector halves, wire loop, lead wires), `crank_sensor_connector_bolt`.

## NEEDS A DECISION: valve cover
The accepted `valve_cover` has no opening for this sensor. Its front wall and its foot on the head close the whole way between the lead (in front of the cover) and the seat in the cylinder head. No single straight sensor can reach both joints and stay clear of the cover. The photo shows that the real cover has an arch cut out exactly there.
`cover_cutout.blend` holds the solid to subtract from the cover (object `valve_cover_cutout`: arch in the front wall, bore through the foot, 0.12 cm air round the sensor). Until it is subtracted, the barrel runs through the cover. The accepted cover was not changed.
Tested on a copy: with the cutout taken out of the cover, fit.py gives 0 problems. Picture: `car_with_cutout.jpg`.

## From the sources
- Photo 0223: black sensor in front of the lower corner of the cover, head on the left, connector on its right pointing down, ribs on the arm, two light marks on the plug, light seals, white and dark wires, one plated bolt low beside the head, arch in the cover.
- 3794: front edge of the cover and timing covers. 5610: the camshaft sensor is drawn at the rear of the head there (picture of the engine without turbo); the photo of this car and the joints put it at the front, so the photo was followed.
- 0216, 0218, 0224: neither part is visible.

## Estimates
- cam_sensor: length and thickness of the barrel, sealing ring, back, shape of the ear, number of wires (3).
- Place of the bolt: on the photo it sits further out to the right side of the car. The timing cover in the model ends before that, so the ear goes down to its flat front face.
- crank_sensor_connector: everything except the joints. No source shows it.

## Joints
- `cylinder_head.cam_sensor`: same place, `by` added (the barrel rests in its bore, the bolt holds it).
- `cam_sensor.valve_cover.1`, `.2`: removed, the sensor does not touch the cover.
- new `timing_cover_upper.cam_sensor`, `cam_sensor.bolt`, `cam_sensor.bolt.seat`: ear, thread and head of the bolt.
- `timing_cover_upper.crank_sensor_connector`: same place, now held by a bolt.
- new `crank_sensor_connector.bolt`, `crank_sensor_connector.bolt.seat`.
- The two bolts have no holes in `timing_cover_upper`; their threads sit in its solid metal.

## New objects
cam_sensor_bolt | Camshaft position sensor bolt | Holds the camshaft position sensor to the upper timing cover.
crank_sensor_connector_bolt | Crankshaft sensor connector bolt | Holds the holder of the crankshaft sensor connector to the upper timing cover.
