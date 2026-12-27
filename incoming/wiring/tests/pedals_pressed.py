import bpy,numpy as np,math,sys
sys.argv=['x'];src=open('/tmp/sup.py').read().split("P=ld(")[0];exec(src)
P=ld(I+'clutch-pedal/second/x_pedals.blend','pedal_');W=ld('/root/w/ms5/jobs/wiring/x_wiring.blend','wire_');
import json;A=json.load(open(I+'clutch-pedal/second/anchors.json'))
def pivot(n):
    c=[j['at'] for j in A.values() if n in(j['a'],j['b']) and ('pivot' in j['a']+j['b'] or 'bush' in j['a']+j['b'])];return np.mean(c,0)
WT={k:(BVHTree.FromPolygons(v.tolist(),t),v.min(0),v.max(0)) for k,(v,t) in W.items()}
for n in('pedal_brake','pedal_brake_pad','pedal_clutch'):
    p=np.array(A['footwell.brake_pivot' if 'brake' in n else 'pedal.bushing_hub.1']['at']);print(n,'pivot',p.round(2));lo=9e9
    for s in(1,-1):
      hits=set()
      for q in range(0,9):
        a=s*math.radians(23.5)*q/8;v,t=P[n];d=v-p;u=np.c_[d[:,0],d[:,1]*math.cos(a)-d[:,2]*math.sin(a),d[:,1]*math.sin(a)+d[:,2]*math.cos(a)]+p
        T=BVHTree.FromPolygons(u.tolist(),t);hits|={k for k,(b,_,_) in WT.items() if T.overlap(b)}
      print('  direction',s,'pad end y',u[u[:,2].argmin()].round(1),'hits',hits)
