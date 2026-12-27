# Timing belt and water pump: how to merge

Two separate jobs, linked with `related`. Files in `snippets/` are additions. Each one is an object to spread into the file of the same name.

## Data
- parts.js: add all. Remove `timingCover`. `waterPump`, `crankPulley` and `acCompressor` are replaced (each was split). Add the new parts before the loop that merges in details and joins.
- details.js: add all. Remove `timingCover`.
- procedures.js: the lists above `export default` go to the top of the file. `clampTool` and `size` are there already.
- safety.js, jobs.js: add all. In jobs.js the `before`, `after`, `last` and `faint` lists go above `export default`.
- joins.js: run regen_joins.sh once the new objects have joints. `airBypassValve` and `crankSensor` still point to `timingCover`; use `timingCoverUpper`.
- versions.js: drop `timing_cover` and `timing_cover_bolts`. Also drop `water_pump`, `water_pump_pulley` and `thermostat_housing` if Codex's versions go into both models.

## Model
Codex's groups 5 and 6 work with these steps as they are. Remove `timing_cover` and `timing_cover_bolts` from both sets, use group 6's `timing_cover_middle`, and use group 5's `thermostat_housing`. `ac_compressor_bracket` must be its own object in Opus.

## Tested
- 141 steps in Timing belt (149 with every option), 183 in Water pump.
- Data check: every part, procedure and safety line exists, every removed part is fitted again, no step points at a part that is off the car.
- Rendered at 390x844 in Opus and Astra. No text overflow. Steps that show timing or water pump parts were rendered with Codex's groups 5 and 6 in both sets.
- Not tested: a real phone, and the merged app itself.

## Tagged "Check on car"
Socket sizes, bolt counts of the three timing covers and the pump body, the order for the cover bolts (the drawing shows the VVT engine), letters E and I beside the camshaft marks, a few clamp and connector positions.

## Seen in the existing data
- refillCoolant ends with the radiator cap open. It needs a last step that fits the cap.
- fitAltBelt and fitPsBelt say "Fit the new belt". In these two jobs the old belt may go back on. "Fit the belt" covers both.
