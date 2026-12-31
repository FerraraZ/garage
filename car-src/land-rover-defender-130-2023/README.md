# 2023 Land Rover Defender 130 X-Dynamic SE

L663, P400 engine as told by the owner, five doors, long body, left-hand drive, all black. So far the outer body, the wheels and one job: checking the wheel nuts.

**There is no scan of this car.** The model rests on published sizes and photos: two of the owner's car from the front left, and five of other black Defender 130s that the owner picked, for the sides and the rear. Its shape is an estimate.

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
| Tail, taillights, rear bumper, reflectors, fuel flap, side panels, hood pads and lower bumper openings | | Photos of other Defender 130s, not in this repo. Their wheels and roof rack are not the owner's and are left out |
| Split of the length in front of and behind the wheels; places of the doors, windows, hood, arches, lamps, handles and spare wheel | | A side photo of a black Defender 130, not in this repo, scaled by the wheelbase |

These are other sites' figures, not Land Rover's own, and they are partly for other markets and engines.

## Service manual

[2023 Defender 130 X-Dynamic SE](https://lemon-manuals.la/Land%20Rover/2023/Defender%20130%20X-Dynamic%20SE/) on lemon-manuals.la. It says it is the same manual as for the Defender 110, apart from the pages on labor times, fluids and tire fitment. It has wiring diagrams, fluids and wheel alignment, but no step-by-step repairs for this car.

| Value | From |
|---|---|
| Wheel nut torque, 103 ft-lb | "Tire Fitment" page of the [2023 Defender 110](https://lemon-manuals.la/Land%20Rover/2023/Defender%20110/), the same for every wheel listed. The 130 has no such page, so it is marked `'check'` |

Not found yet: the size of the wheel nuts, the jacking points, and how the wiper blades come off and how long they are. The owner's handbook should have them.

## Estimates

- The rear, the right side and the hood pads come from other cars, so details may differ on this one. The spare wheel's hard cover follows a photo of another car; its depth and lettering are estimates. The tail behind it, a second exhaust tip and the tow eye weren't clear and are left out.
- All exact depths and curves across the car, and the roof seen from above.
- The exact pattern and count of the bars in the grilles and fender vents. The holes around the fog lights and the parking sensors are left out.
- How far the bumper stands out from the nose.
- The spare wheel is drawn like the other four. Its place across the car is a guess.
- The side of the tailgate's hinge and handle, and the shape of both.
- The profile of the roof rails, and the antenna. The car has low rails and no roof rack.
- The doors and the tailgate are grooves in the body, not parts that open. The hood is a part of its own, but there is nothing under it, so the app doesn't open it.
- The underbody is only an outline. There is no interior.
- The badge in the grille is a plain oval. The hood lettering is a plain font, not Land Rover's. Other badges are left out.
- Land Rover's names and marks belong to their owner and are shown only to name the car.
- Nothing was measured or tried on the car.
