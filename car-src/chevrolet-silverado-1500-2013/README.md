# 2013 Chevrolet Silverado 1500 LT Crew Cab

Rear-wheel drive, short box, US market. So far the outer body and the wheels, no jobs.

## Build the 3D files

    pip install bpy
    python3 car-src/chevrolet-silverado-1500-2013/build.py /tmp/silverado
    node scripts/put-model.mjs chevrolet-silverado-1500-2013 base /tmp/silverado/base.glb

With a scan lined up by `car-src/tools/scan.py fit` as the last argument of `build.py`, it also draws the scan from the same places, to compare.

## Where the sizes come from

| Size | Value | Source |
|---|---|---|
| Length, width without mirrors, height, wheelbase | 584.2, 203.2, 187.5, 364.5 cm | velocityjournal.com, 2013 Silverado 1500 Crew Cab LTZ, rear-wheel drive. The LT has the same body |
| Track, front and rear | 68.1 and 67.0 in | The same page. The scan agrees to within 1 cm |
| Tires | 275/55R20 | Read off the scanned truck by its owner. They may not be the size it was sold with: go by the label in the driver's door frame |
| Shape of the body, lights, bumpers and wheels | | A photo scan of the owner's truck, scaled by the wheelbase |

## Estimates

- The hood, roof and glass are smoothed: shiny paint and glass left dents and holes in the scan.
- The inside of the bed: its floor, its walls and the wheel housings. The scan didn't show them clearly.
- The frame and underbody are only an outline.
- Badges, lettering and the pattern of the grille are left out.
- Nothing was measured by hand on the truck.
