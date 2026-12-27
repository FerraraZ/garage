import bpy,numpy as np,math
from mathutils.bvhtree import BVHTree
def L(f,ok):
    with bpy.data.libraries.load(f) as(a,b):b.objects=[n for n in a.objects if ok(n)]
    for o in b.objects:bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update();return {o.name:(np.array([o.matrix_world@v.co for v in o.data.vertices]),[p.vertices[:] for p in o.data.polygons]) for o in b.objects}
G=L('/root/w/ms4/jobs/windows/x_door.blend',lambda n:n in('door_glass','door_regulator_carrier','door_glass_pad_front','door_glass_pad_rear','door_glass_bolt_1','door_glass_bolt_2','door_glass_bolt_3','door_glass_guide_bushing','door_glass_guide_bushing_bolt','door_grease_carrier'))
W=L('/root/w/add3/x_wiring.blend',lambda n:n.startswith(('wire_d_','wire_loom_door')) and not n.endswith('_r'))
T={k:BVHTree.FromPolygons(v.tolist(),p) for k,(v,p) in W.items()};bad={}
print(len(G),list(W))
for cm in range(0,41):
    t=math.radians(cm*.4584);c,s=math.cos(t),math.sin(t)
    for n,(v,p) in G.items():
        x,z=v[:,0]+46.5,v[:,2]+32.69;q=np.stack([x*c+z*s-46.5,v[:,1]-.214*cm,-x*s+z*c-32.69],1);B=BVHTree.FromPolygons(q.tolist(),p)
        for k,b in T.items():
            h=b.overlap(B)
            if h:bad.setdefault((k,n),[]).append((cm,len(h),W[k][0][W[k][1][h[0][0]][0]].round(1).tolist()))
for k,v in bad.items():print(k,v[0],v[-1],len(v))
print('done')
