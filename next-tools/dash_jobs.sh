#!/bin/sh
# dash_jobs.sh APP WORK [--with-dash]   puts the dashboard's jobs into a private copy of the app, moved 9 cm rearward (see incoming/MERGE.md, order 3).
# APP: copy of next/. WORK: folder for the moved .blend and anchors.json files (<key>/). Run once per copy.
set -e
H=/mnt/project-files/garage-app; T=$H/next-tools; I=$H/incoming; A=$1; W=$2; B="$H/model-src/b.sh"
[ -e "$W" ] && { echo "$W exists, use a new folder"; exit 1; }
# textures: python3 next-tools/pack_tex.py on each .blend before baking
one(){ # key folder constants
  mkdir -p "$W/$1"; python3 $T/merge.py "$A" "$1" "$I/$2"; python3 $T/shift.py data "$A/data/$1" "$3"
  cp "$I/$2/x_$1.blend" "$I/$2/anchors.json" "$W/$1/"
  python3 $T/shift.py joints "$W/$1/anchors.json"; python3 $T/shift.py -- blend "$W/$1/x_$1.blend" | tail -1; }
[ "$3" = --with-dash ] && one dash center-trim
one cluster gauge-cluster clusterDisplay,clusterWindow,clusterTrip,clusterSpeedo,clusterTach,clusterRim
one vents air-vents
one conlock console-lock
# the windbreaker stays where it is
mkdir -p "$W/speakers"; python3 $T/merge.py "$A" speakers $I/windbreaker-speakers; cp $I/windbreaker-speakers/x_speakers.blend $I/windbreaker-speakers/anchors.json "$W/speakers/"
python3 - "$A" $3 <<'P'
import sys
p=sys.argv[1]+'/data/areas.js';t=open(p).read()
for k,n in(('dash','dashboard'),('cluster','gauge cluster'),('vents','air vents'),('conlock','console lid'),('speakers','windbreaker')):
    if (k!='dash' or sys.argv[2:]) and f'\n  {k}: ' not in t:t=t.replace('export const files = {\n','export const files = {\n'+f"  {k}: {{ name: '{n}', area: 'cabin', model: 'model/{k}.glb.txt' }},\n",1)
open(p,'w').write(t)
P
