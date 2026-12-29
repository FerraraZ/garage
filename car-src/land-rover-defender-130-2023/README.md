# 2023 Land Rover Defender 130 X-Dynamic SE

L663, five doors, long body, left-hand drive, all black. So far only the outer body and the wheels. There are no jobs yet.

**There is no scan of this car.** The model rests on published sizes and one photo from the side, so its shape is an estimate.

## Build the 3D files

    pip install bpy
    python3 car-src/land-rover-defender-130-2023/build.py /tmp/defender
    node scripts/put-model.mjs land-rover-defender-130-2023 base /tmp/defender/base.glb

## Where the sizes come from

| Size | Value | Source |
|---|---|---|
| Length with the spare wheel | 535.8 cm | carwow.co.uk and parkers.co.uk, Defender 130 |
| Width without mirrors, height | 199.6, 197 cm | automobile-catalog.com, 2023 Defender 130 P300 |
| Width with the mirrors out | 210.5 cm | vehiclesizes.com, 2023 Defender 130 |
| Wheelbase | 302.2 cm | vehiclesizes.com, the same page |
| Track, front and rear | 170.7, 170.2 cm | fichacompleta.com.br, Defender 130 X. whichcar.com.au gives 170.6 cm for the front |
| Split of the length in front of and behind the wheels; places of the doors, windows, hood, arches, lamps, handles and spare wheel | | A side photo of a black Defender 130, not in this repo, scaled by the wheelbase |

These are other sites' figures, not Land Rover's own, and they are partly for other markets and engines.

## Estimates

- Everything that a photo from the side doesn't show: the nose, grille, headlights and front bumper seen from the front, the tail, taillights and rear bumper, the roof, and all curves across the car.
- The wheels: the photo shows a seven-spoke wheel that measures like 275/45R22. The size wasn't read off a tire, and this trim may have come with other wheels. The app says "Check on car".
- The spare wheel is drawn like the other four. Its place across the car is a guess.
- The side of the tailgate's hinge and handle, and the shape of both.
- The roof rails and the antenna. Not every car has the rails.
- The doors and the tailgate are grooves in the body, not parts that open. The hood is a part of its own, but there is nothing under it, so the app doesn't open it.
- The underbody is only an outline. There is no interior.
- Badges and lettering are left out.
- Nothing was measured or tried on the car.
