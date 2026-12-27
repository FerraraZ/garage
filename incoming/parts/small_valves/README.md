# small_valves

## Objects
- `pcv_valve`: steel valve in its black rubber grommet, with retaining plate and hose nipple.
- `evap_check_valve`: one-way valve, black half and milky half, a nipple on each side.
- No new objects.

## From the sources
- 5798: barrel on the cover side, stepped round body, nipple with a barb.
- Photo 0223: black grommet standing out of the socket, thin round plate with a wide tab at the rear and a smaller one at the front, metal collar before the hose.
- 5816: place of the EVAP check valve in the hose between purge solenoid and manifold.

## Estimates
- All sizes. The part of the PCV valve inside the cover.
- Shape and colours of the EVAP check valve: neither manual nor photo shows more than its place. The hose mouths are 0.65 cm apart and about 45 degrees to each other, so its body is thinner on one side.

## Joints changed
- `valve_cover.pcv_valve`: same place. Direction is now that of the socket in the new cover (it was straight sideways), size 2.4 is the socket bore (was 2.6). Held by its own press fit.

## Left
- fit.py: NOT HELD for `evap_check_valve`. Its two hoses hold it, as on the car.
- In the photo the grommet stands about 0.5 cm further out. The hose end is fixed, so there is no room for that here.
