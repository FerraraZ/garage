import bpy,json,numpy as np,glob,pickle
from mathutils.bvhtree import BVHTree
d=json.load(open('/mnt/project-files/garage-app/incoming/parts/scan_places.json'));q=d.get('parts',d);S={k:v for k,v in q.items() if isinstance(v,dict) and 'dx' in v}
def sh(n):
    k=next((k for k in sorted(S,key=len,reverse=True) if n.startswith(k.split('.')[0])),None)
    if k is None:return np.zeros(3)
    v=S[k]
    if v['dx'] is None:v=S.get(v['follows']) or v
    return np.array([v['dx'] or 0,v['dy'] or 0,v['dz'] or 0],float)
bpy.ops.wm.read_factory_settings(use_empty=True);R={}
fs=glob.glob('/root/w/ms5/parts/*.blend')+glob.glob('/root/w/ms5/work/sys_*.blend')
fs=[f for f in fs if not f.endswith(('remodel_src.blend','parts/body.blend'))]+['/mnt/project-files/garage-app/incoming/body/second/body.blend']
for f in fs:
    with bpy.data.libraries.load(f) as(a,b):b.objects=list(a.objects)
    for o in b.objects:
        if o:bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update()
    for o in b.objects:
        if not o or o.type!='MESH' or not len(o.data.polygons):continue
        v=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);M=np.array(o.matrix_world);v=v@M[:3,:3].T+M[:3,3]
        s=np.zeros(3) if 'second' in f else sh(o.name);v=v+s;lo,hi=v.min(0),v.max(0)
        if (hi>[-74,25,-30]).all() and (lo<[-40,60,8]).all():R[o.name]=(v,[tuple(p.vertices) for p in o.data.polygons],f.split('/')[-1],s.tolist())
pickle.dump(R,open('/tmp/bay.pkl','wb'))
for k,(v,_,f,s) in sorted(R.items()):print(k,f,s,v.min(0).round(1).tolist(),v.max(0).round(1).tolist())
