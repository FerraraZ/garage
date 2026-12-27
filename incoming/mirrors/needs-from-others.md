# What the power mirror job needs from other jobs

- **power-windows**: `door` model, parts, and `removeDoorTrim`, `fitDoorTrim`, `removeDoorSpeaker`, `fitDoorSpeaker`. Delivered and tested together.
- **central-locking**: `locks` model and parts, because the door trim steps use `lock_switch`. Delivered and tested together.
- `related` in `jobs.js` names `powerWindows`. Take it out if that job isn't merged yet.
- **center-trim**: `dash_shell` with the switch opening (middle 18.5, 75.4, -13.05, facing 0, 0.94, 0.34, 4.4 x 4.4 cm), at most 0.35 cm thick there. Add its file key to `files` as well.
- **center-trim** procedures `removeLowerPanel` and `fitLowerPanel` (parts `dash_lower_panel` and `dash_lower_panel_screw`, manual page 3119). center-trim delivers both. `procedures-fallback.js` holds plain versions, only for tests until then.
- Shared procedures already in the app: `disconnectBattery`, `connectBattery`.
- After the dashboard is merged, take the pictures of the switch steps again (`SWITCH`, `SWITCHSIDE`, `SWITCHBACK`). The mirror and connector steps are already set with the real door.
