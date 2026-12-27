#!/bin/sh
# run.sh APP SRC   puts the dashboard at its final place into a private copy of the app (APP) and of model-src (SRC). Once per copy.
# Moves the data, joints, .blend and model files of dash, vents, conlock and the radio views of speakers, and only the switch on the dash of mirrors and windows (door).
# It works on whatever is in the copies, as long as these parts still stand at the old place (first model + 9 cm).
set -e
H=$(cd "$(dirname "$0")" && pwd); A=$(cd "$1" && pwd); S=$(cd "$2" && pwd); T=$(mktemp -d)
python3 "$H/make_jobs.py" "$S" "$A" "$T" | grep nodes
python3 "$H/move_data.py" "$A/data"; rm "$A/data/.moved"
cp "$T"/*/*.glb.txt "$H/dash.glb.txt" "$A/model/"
for k in vents conlock mirrors windows; do cp "$T/$k"/*.blend "$T/$k/anchors.json" "$S/jobs/$k/"; done
cp "$H/x_dash.blend" "$H/anchors.json" "$H/interface.json" "$S/jobs/dash/"; cp "$H"/model/*.py "$S/jobs/dash/model/"; rm -r "$T"
