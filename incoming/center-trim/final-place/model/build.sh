#!/bin/sh
# console with the lever on the gearbox, joined, baked. Run after spec/gearbox_shifter.json changed
cd "$(dirname "$0")/.." && python3 model/fix_anchors.py >/dev/null && python3 model/dash_console.py | grep -E "CHECK|rror" && python3 model/x_dash.py > work/x.log || { tail -5 work/x.log; exit 1; }
grep -E "CHECK|OVERLAP" work/x.log
python3 - <<'P'
import bpy
bpy.ops.wm.open_mainfile(filepath='work/x_dash.blend');o=bpy.data.objects.get('dash_radio_loom')
if o:bpy.data.objects.remove(o)
bpy.data.orphans_purge(do_recursive=True);bpy.ops.wm.save_mainfile(compress=True)
P
python3 model/export_area.py -- dash - 24 | tail -2
