# Radiator
Objects: `radiator` (one piece), `radiator_mounts` (two brackets with rubber insulator, two pieces), `radiator_mounts_nuts`, `radiator_drain_plug`.

## From the sources
- Photo 0223: this car has an all-aluminium Mishimoto radiator with welded tanks, not the plastic tanks with crimped header plates of the manual. So there are no crimp tabs and no tank ribs. From the photo: raised MISHIMOTO lettering with the long bar, cross seam, folded strip behind the top with the black label, frame of weld where the upper hose neck shows through the top, four welded posts on the rear edge, swage beside the passenger's side bracket.
- Photo 0223, brackets: raised round rim, round recess with the insulator and the aluminium pin in it, square hole, yellow holder on the passenger's side one, flange nut on a stud.
- Manual 6219 and 4992: two brackets over insulators on pins of the top tank, one nut each (21.6-30.4 N m), hose necks top passenger's side and bottom driver's side, two lower pins.
- Manual 6238: drain plug on the bottom tank. Its place stays on the joint.

## Estimates
Everything below the top tank (core, tube count 2 x 70, side plates, bottom tank, lower pins), drain plug shape (hexagon with inner hexagon and seal), filler neck under the cap, elbow at the overflow nipple, all fan pads, stud size M8. The first word on the label reads LIFETIME; the word WARRANTY under it is taken from the existing texture, it cannot be read in the photo.

## Forced by neighbours
- The folded strip has a gap at the upper hose, and the overflow nipple leaves through a flat elbow beside the cap, because of where hose and cap are.
- In the photo the two outer posts carry small bracket plates of the fan frame. They are left out: in the model the fans sit on the eight pads. The posts have nothing on them.
- The two lower pins hang free, there is no part for them to sit in.

## Joints
- `body.radiator_mounts.1`: same place, size 2.0, held by the nuts.
- `body.radiator_mounts.2`: moved 0.95 cm forward on the same face (y -35.1 to -36.05). At the old place the nut flange ran into the step of the bracket over the body edge.
- `radiator_mounts.radiator.1`, `.2`: same place, `by` added. `radiator_mounts.radiator.3`: removed, it was only the bracket poking into a block on the tank.
- `radiator.drain_plug`: same place, `by` added.
- New: `body.radiator_mounts_nuts.1/.2`, `radiator_mounts.radiator_mounts_nuts.1/.2`.
- `radiator.cooling_fans.1-8`: unchanged. Flat pad exactly on each joint plane, threaded hole 0.6 cm in the middle, 1.3 cm deep. Pads 3 and 7 stay even where the new fans do not use them.

## New objects
radiator_mounts_nuts | Radiator bracket nuts | Hold the two upper radiator brackets on their studs on the front body panel.

## Left
- fit.py against the old fans reports only `radiator.cooling_fans.*` lines: the old fans reach through the pad planes. Checked against the fans now in `groups/cooling_fans`.
