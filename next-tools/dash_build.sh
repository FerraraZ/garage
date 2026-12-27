# whole test copy from the deliveries
G=/mnt/project-files/garage-app; T=$G/next-tools
rm -rf /tmp/next_n /tmp/dashw; cp -r $G/next /tmp/next_n; sh $T/dash_jobs.sh /tmp/next_n /tmp/dashw --with-dash 2>&1 | grep -E "LOOK|empty|Error" | cut -c1-150
sed 's#/tmp/next_d#/tmp/next_n#' /tmp/fixdash.py > /tmp/fixn.py; python3 /tmp/fixn.py
sed -i "s/files: \['mirrors', 'door', 'locks'\]/files: ['mirrors', 'door', 'locks', 'dash']/" /tmp/next_n/data/mirrors/jobs.js
cp /tmp/next_d/data/outer.js /tmp/next_n/data/; cp /tmp/m.txt /tmp/next_n/model/mirrors.glb.txt; cp /tmp/d.txt /tmp/next_n/model/door.glb.txt; cp $G/incoming/windbreaker-speakers/speakers.glb.txt /tmp/next_n/model/
cd /home/user/one; for k in dash:center-trim cluster:gauge-cluster vents:air-vents conlock:console-lock speakers:windbreaker-speakers; do a=${k%%:*}; d=$G/incoming/${k##*:}; [ -d $d/model ] && cp -r $d/model jobs/$a/; for f in README.md interface.json needs-from-others.md; do [ -e $d/$f ] && cp $d/$f jobs/$a/; done; cp /tmp/dashw/$a/* jobs/$a/; done
sed -i 's/"dash_shell"/"dash_upper"/' jobs/vents/anchors.json
python3 $T/pack_tex.py jobs/{dash,vents,conlock,cluster}/x_*.blend 2>&1 | grep -E "MISSING"; rm -f jobs/*/*.blend1; cp jobs/*/x_*.blend work/; sh /tmp/bake.sh; tail -qn1 /tmp/b_*.log; cp out/{dash,cluster,vents,conlock}.glb.txt /tmp/next_n/model/
sh model/regen_joins.sh /tmp/next_n 2>&1 | tail -2; node $T/check-data.mjs /tmp/next_n 2>&1 | grep -E "WRONG|rror|all right" | cut -c1-200
rm -f /tmp/next_n/data/*/.shifted; rm -rf /tmp/next_d; mv /tmp/next_n /tmp/next_d
