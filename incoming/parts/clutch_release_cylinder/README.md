# clutch_release_cylinder

## Objects
- `clutch_release_cylinder`: cast cylinder with two-ear flange, inlet, bleeder screw with cap and strap, ribbed boot, push rod.
- `clutch_release_cylinder_bolts`, `clutch_release_lugs`, `clutch_release_fork`: new, see below.

## From the manual
- 5432, 5431: layout of cylinder, ears, inlet and bleeder; four boot folds with a wide cuff; push rod end; two bolts from the front (16-22 N m); two lugs on the bell housing; end of the fork coming out of a stepped rubber boot.
- The photos do not show this part.

## Estimates
- All sizes, spacing of the ears (6.4 cm), M8 thread, length and shape of the lugs, crank of the fork.

## Why there are lugs and a fork
The gearbox in the model has a plain round pad here, no bolt lugs and no fork opening. The bolts had nothing to screw into and the push rod nothing to push on. The lugs are fitted to the surface of the bell housing and belong to its casting; if the gearbox gets rebuilt, merge or drop them. The fork boot sits on the housing where the opening should be; there is no hole behind it. The old round pad stays visible, unused.

## Joints
- Removed `gearbox.clutch_release_cylinder`: pad 9 cm from the cylinder, bridged by a sunk box.
- `clutch_release_cylinder.clutch_hose_fittings`: same place, written as absolute position because it was measured from the removed joint.
- New: `gearbox.clutch_release_lugs`, `gearbox.clutch_release_fork`, `clutch_release_lugs.clutch_release_cylinder` and `.2`, `clutch_release_lugs.clutch_release_cylinder_bolts.1-2`, `clutch_release_cylinder.bolts.1-2`, `clutch_release_cylinder.clutch_release_fork`.

## New objects
clutch_release_cylinder_bolts | Clutch release cylinder bolts | Two bolts that hold the clutch release cylinder to the bell housing.
clutch_release_lugs | Release cylinder lugs | Part of the bell housing casting that carries the clutch release cylinder.
clutch_release_fork | Clutch release fork | Lever that the release cylinder pushes to open the clutch, with its rubber boot.

## Left
- Nothing in fit.py.
