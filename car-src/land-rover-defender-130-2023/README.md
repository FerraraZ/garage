# 2023 Land Rover Defender 130 X-Dynamic SE

L663, five doors, long body, left-hand drive, all black. So far only the outer body and the wheels. There are no jobs yet.

**There is no scan of this car.** The model rests on published sizes and three photos: one of a black Defender 130 from the side, and two of the owner's car from the front left. Its shape is an estimate.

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
| Tires | 255/60R20 | goodyear.com lists it among the sizes for the 2023 Defender 130 X-Dynamic SE, with 255/65R19 and 275/45R22. The rims in the owner's photos measure about 0.65 of the tire's height, which fits 20 in. Not read off the tire |
| Shape of the nose, bumper, lamps, grilles, hood lettering, wheels with five pairs of spokes and five nuts, arch trims, side markers, mud flaps, fender vents and wipers | | The owner's photos, not in this repo |
| Split of the length in front of and behind the wheels; places of the doors, windows, hood, arches, lamps, handles and spare wheel | | A side photo of a black Defender 130, not in this repo, scaled by the wheelbase |

These are other sites' figures, not Land Rover's own, and they are partly for other markets and engines.

## Estimates

- Everything that the photos don't show: the tail, taillights, rear bumper and tailgate, the roof seen from above, the right side, and all exact depths and curves across the car.
- The exact pattern and count of the bars in the grilles and fender vents. The holes around the fog lights, the parking sensors and the lower air intake are left out.
- How far the bumper stands out from the nose.
- The spare wheel is drawn like the other four. Its place across the car is a guess.
- The side of the tailgate's hinge and handle, and the shape of both.
- The profile of the roof rails, and the antenna.
- The doors and the tailgate are grooves in the body, not parts that open. The hood is a part of its own, but there is nothing under it, so the app doesn't open it.
- The underbody is only an outline. There is no interior.
- The badge in the grille is a plain oval. The hood lettering is a plain font, not Land Rover's. Other badges are left out.
- Land Rover's names and marks belong to their owner and are shown only to name the car.
- Nothing was measured or tried on the car.
