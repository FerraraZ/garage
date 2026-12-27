#!/bin/sh
# whole car with the new body, remodeled parts, undertray, front suspension and bumper: build and check in ~/w
cd /root/m && ./b.sh body/pack_blend.py -- /root/w/parts/body.blend | tail -2
python3 - <<'P'
# the body's own delta: without the remodeled parts' joints, which stay in their folder
import json
J=json.load(open('/root/m/spec/anchors.json'));D=json.load(open('/root/m/body/parts_add/anchors.json'));B=json.load(open('/root/m/body/spec_before_parts.json'));G=json.load(open('/root/m/body/parts_add/removed_joints.json'))
O={k:(B[k] if k in D or k in G else j) for k,j in J.items() if not(k in D and k not in B)}
for k in G:
    if k in B:O[k]=B[k]
D={k:(J[k] if k in J else j) for k,j in D.items()}
json.dump(D,open('/root/m/body/parts_add/anchors.json','w'),indent=1);json.dump(O,open('/root/m/body/spec_body_only.json','w'),indent=1)
P
sed -i "s#L('/root/m/spec/anchors.json')#L('/root/m/body/spec_body_only.json')#" body/merge3.py
python3 body/integrate.py /root/w | grep -v del,
./b.sh body/parts_in.py -- /root/w | tail -1
cd /root/w
./b.sh model/solids.py > work/b_solids.log 2>&1 || tail -5 work/b_solids.log
for f in model/sys_*.py; do n=$(basename $f .py); (./b.sh $f > work/b_$n.log 2>&1 || { echo FAILED $n; tail -4 work/b_$n.log; }) & done; wait
