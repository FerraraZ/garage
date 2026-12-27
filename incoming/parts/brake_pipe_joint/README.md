# brake_pipe_joint

## Objects
- `brake_pipe_joint`: cast block with two separate circuits, four tapped ports with flare seats, parting line, two lugs; pressed bracket with shelf, turned edges, ribs and two nuts for the block. One object, as before.
- `brake_pipe_joint_bolts`: four M6 flange bolts, two through the foot into the firewall, two through the lugs of the block into the nuts of the bracket.

## From the manual (5280, 5282)
- "Brake pipe joint and bracket": round barrels joined to one casting, upper inlet C and lower inlet D on the driver's side, two outlets to the ABS unit, two bolts through lugs that lie diagonally, a pressed sheet bracket behind it.

## Not visible
- Photo 0223 and the scan do not show the part. In the photo's view the washer tank hides it.

## Estimates
- All sizes, both materials, thickness of the sheet, bolt size, plugs of the bores, shelf and foot of the bracket.
- The outlets point up, because the pipes in the model come from above. In the manual they leave to the passenger side.
- The manual hangs the bracket on the two studs of the master cylinder and draws a second strap on it. Here it stands on the firewall with a foot and two bolts of its own. The strap is left out.
- The hexagon cap below the valve in the drawing is left out: the drawing shows both versions in one, and the one with ABS is taken as a plain joint.

## Joints changed or added
- `body.brake_pipe_joint`: same wall and plane, 1.1 cm lower (z -21.88, was -20.8), 4.8 x 1.6 instead of 5 x 0.4: the old one was the edge of a placeholder sheet that went into the wall. Held by the bolts.
- The six joints to pipes and nuts: same places, written as absolute positions, because they hung on the wall joint.
- New: `body.brake_pipe_joint_bolts.1-2`, `brake_pipe_joint.bolts.1-4`.

## New objects
brake_pipe_joint_bolts | Brake pipe joint bolts | Two bolts hold the bracket to the firewall and two hold the joint block to the bracket.

## Left
- The second inlet (D) is closed with a screw plug: the second pipe from the master cylinder is missing in the model. When it is added, take the plug out (`plug` in build.py); the port behind it is there, middle at `PL`.
- The firewall needs two 6 mm holes at x 34.15 / 37.35, z -21.67.
- Both barrels are bored to different circuits in the real part; the inside is not modeled.
