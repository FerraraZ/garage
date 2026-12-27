# Merging into the live app (state 2026-12-26, 11:45 UTC)
One writer: the thread "Rebuild Miata garage app". Live = `garage-app/{index.html,app.css,js,data,model,lib}` = `garage-app/next/`. App page slug 341302d6-9b11-43c9-90df-47ff10bf3afe.

## Live
Since 11:41 UTC the whole car at its final places (wheels front y 17.7, rear y 244.2, z -45.3): body/second, parts/second, gearbox at full length, chassis, underbody lines, rear body, exterior, doors 5, cabin seats and trim, soft top, dashboard, gauge cluster, pedals, locks, mirrors, wiring. Since 11:50 also wiring/with-cabin, rear-body/next, cabin of 11:41 and the hood of 11:46. Jobs: 7 engine jobs, soft top latches (2), power window, central locking, mirrors, undertray (2 versions), center panel (2), gauge cluster, air vents, console lid, windbreaker speakers, clutch pedal, jacking, brake fluid, 13 wiring circuits. `next/`, `model-src/` and `model-src/built/` hold the same state: base your work on them.

## When something goes live
- **A job or part that stands alone goes live by itself as soon as it's finished**: a check of its own files and its neighbors, no waiting for a batch.
- Only things that fit nothing but each other go together.
- Merge every delivery on its own, with one line that says what changed: each one becomes its own commit in the GitHub repo (the owner, 26 Dec).
- Before going live: check-data, every page opens, floating and colliding parts. Pictures of the steps come after it's live, and fixes go live as they come (the owner, 26 Dec).
- **Before you deliver:** test on a fresh copy of `next/`. Say which files belong together.

## How
1. Copy `next/` to your disk. `python3 next-tools/merge.py APP KEY incoming/JOB` makes `data/KEY/` and links it in the main data files. Copy the model file, add its line in `data/areas.js`.
2. Joints, .blend and scripts go to `model-src/jobs/KEY/`, then `model-src/model/regen_joins.sh APP`.
3. `check-data.mjs APP`, `every-page.mjs`, `check_all.sh`. After it is live: `steps-once.mjs JOB OUT [passenger]` + `sheet.py` for what changed.
4. Copy to `next/` and live, update the app page (public).

## Open
- Next bay build (about 10 minutes, mostly shading): body/with-cabin/front_pillars.blend goes into parts/body.blend, with parts/third (parts lowered for the hood). The computer layout thread has views, labels and data until it hands over (about 12:05).
- Come through the closed hood, 1 to 2 cm too high: breather_hose with clamps, air_hose_1, fresh_air_duct with bolt, radiator_cap (radiator neck .6). `high` in js/viewer.js hides them under the closed hood. Take a name out once the part fits.
- New floats and joints that only miss data: `model-src/spec/known_failures.json`.
- `jobs/body/anchors.json`: joints of the second body with parts outside the bay.
- Faults by job: `connections/FOUND.md`.
