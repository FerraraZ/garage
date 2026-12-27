# Footwell cupholder: ON HOLD, do not merge
The owner, 2026-12-26: not doing this yet. Not buying one. It will be a printed one in ABS: someone else's model or our own design. The owner picks later; don't ask again.

## Same for both printed routes
- **Place**: passenger side of the center console, front lower corner, just behind the seam to the side wall. The bracket sits over the console's front side screw (manual page 4526).
- **Screw cover**: a round plastic cover sits over the screw and is pried out. Two sellers mention it; the manual drawing doesn't show it. Check on car.
- **Screw**: Phillips. The original is reused where it is long enough; one person who printed such a bracket needed another screw. The hole strips easily, so only snug.
- **Position in the model**: screw at (-12.1, 86.5, -35.5) cm, facing (-1, 0, 0), from center-trim's interface.json (estimate). Parts there: `dash_console_screw_side_r`, `dash_console_screw_cover_r`.
- **Against turning**: a ledge on the back of the bracket hooks under the lower edge of the console side.
- **Holder**: slides down onto the bracket and lifts off for legroom.
- **Material**: ABS, 4 walls, 0.2 mm layers. PETG is the backup. No PLA: it softens in a hot car.
- `procedures.js`: draft of the steps, needs new views and motion for the chosen model.

## Someone else's model
https://makerworld.com/en/models/754677-wide-cupholder-na-nb-nbfl-mazda-mx-5-miata : use the NB bracket file, change the profile from PLA to ABS. Narrow version: 754646. Both use this screw.

## Our own design: measure on the car first
| What | Known so far |
|---|---|
| Recess around the screw: width and depth | about 1.7 cm wide, from a photo; depth unknown |
| Screw: length, thickness, head width | unknown |
| Screw middle to the lower edge of the console side | about 2.8 cm, from a photo |
| Slope of that lower edge near the screw | rises to the rear, about 18 degrees, from a photo |
| Thickness of the console side at that edge | unknown |
| Gap between that edge and the carpet | unknown |
| Is the console side flat for 3.5 x 8 cm around the screw? | nearly, from a photo |
| Screw to the floor, straight down | unknown |
| Room toward the seat with the seat fully forward | unknown |
| Widest cup or bottle, at the height it is held | the owner's choice |

`not-used-bought-version/`: 3D model and data of a bought cupholder on this screw. Not part of the job. Only useful as an example of the bracket and for a test of the steps.
