import bpy,pickle,numpy as np
from mathutils.bvhtree import BVHTree
R=pickle.load(open('/tmp/bay.pkl','rb'));T={k:BVHTree.FromPolygons(v.tolist(),t) for k,(v,t,_,_) in R.items()}
with bpy.data.libraries.load('/root/w/b/x_wiring_wires.blend') as(a,b):b.objects=[n for n in a.objects if n in('wire_f_feed','wire_f_room_feed','wire_f_key_feed','wire_loom_front','wire_firewall_grommet')]
for o in b.objects:bpy.context.scene.collection.objects.link(o)
bpy.context.view_layer.update()
for o in b.objects:
    v=np.array([o.matrix_world@q.co for q in o.data.vertices]);o.data.calc_loop_triangles();B=BVHTree.FromPolygons(v.tolist(),[tuple(t.vertices) for t in o.data.loop_triangles])
    e=v[v[:,1]<54];print(o.name,'in the bay',e.min(0).round(1) if len(e) else '',e.max(0).round(1) if len(e) else '')
    for k,t in T.items():
        x=B.overlap(t)
        if x:print('   x',k,len(x),v[[o.data.loop_triangles[i].vertices[0] for i,_ in x]].mean(0).round(1))
