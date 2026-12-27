# throttle_body

Objects: `throttle_body` (casting, butterfly with shaft, cable side, throttle position sensor, idle air valve, water pipes), `elbow_fitting` (intake air temperature sensor No. 2 with its adapter, band and plug). Both keep their names. No new objects.

`plug.json` holds the measured front face of the neighbour's plug (`throttle_sensor_branch_fittings`); `plugface.py` measures it, `build.py` reads it.

## Sources
- Manual 6294, step 3 item 2: flange with 4 fasteners, round spigot, cable drum and spring on one side, throttle position sensor on the other, idle air valve below, two water pipes at the bottom (thermostat case, oil cooler). The accelerator cable with its bracket is item 1 and bolts to the intake manifold, so that bracket stays in `accelerator_cable_fittings`.
- Manual 6294 step 2 item 9, 5610 item 16, 5911: sensor No. 2 sits in the side port of the elbow; plug with 2 poles.
- Photo 0223: air passage across the top with its pale end cap, slanted boss, flat block with casting marks, ledge above the upper fasteners, "7" on the neck, stop lug over the spring, wound spring, two zinc plates with the rolled tab, stop screw with nut in a sheet bracket; on the elbow the bright band, the large black hexagon and the small plug.

## Estimates
- Place and shape of the idle air valve: the manual shows it beside the pipes facing front; the model has no room there, so it lies below the bore towards the passenger side, with a short cable end.
- Shape of the throttle position sensor (hidden in the photo). Its socket is turned to meet the plug as it lies in the model.
- Underside of the casting, butterfly and its screws, ends of the spring, the screw in the slanted boss, wording of the casting marks (not readable in the photo).
- The spigot is 8.7 cm wide because the elbow in the model is; the bore narrows from there to 5.6 cm.

## Joints changed
- `manifold.throttle`: `by` intake_bolts added.
- `throttle_elbow.elbow_fitting`: `sink` removed, the shoulder lies flat on the mouth of the port; `by` itself.
- `throttle_body.accelerator_cable_fittings`: `sink` removed, the outer plate lies flat on the drum and the shaft runs through its bore; `by` itself.
No position, direction or size changed.

## Left
- fit.py: NOT HELD elbow_fitting. The elbow that carries it counts as a hose line in the check, and the check follows only solid parts. The contact itself passes.
- Photo: the upper two fasteners are nuts on studs. The model has four bolts (`intake_bolts`, not part of this group).
- The two lower bolt heads have little room to the front, because the elbow in the model is wide.
