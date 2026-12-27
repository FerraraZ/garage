"""Parts of a .glb (uncompressed) that fall into separate pieces.  python3 check_one_piece.py FILE.glb"""
import sys,os
import bpy,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=sys.argv[1])
os_={}
for x in bpy.data.objects:
    if x.type=='MESH':os_[x.name.split('.')[0]]=x
def pcs(o):
    v=np.array([o.matrix_world@q.co for q in o.data.vertices])*10;_,w=np.unique(np.round(v,2),axis=0,return_inverse=True);w=w.reshape(-1)
    f=[tuple(p.vertices) for p in o.data.polygons];e=np.array([(w[a],w[b]) for t in f for a,b in zip(t,t[1:])]);n=w.max()+1
    k,l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)),False);l=l[w];R=[]
    for i in range(k):
        ix=np.flatnonzero(l==i);mp={a:b for b,a in enumerate(ix)};R.append((v[ix],[tuple(mp[q] for q in t) for t in f if l[t[0]]==i]))
    return R
for n,o in sorted(os_.items()):
    R=[(v,f) for v,f in pcs(o) if len(f)];
    if len(R)<2:continue
    T=[BVHTree.FromPolygons([V(q) for q in v],f) for v,f in R];par=list(range(len(R)))
    def fd(i):
        while par[i]!=i:i=par[i]
        return i
    for i in range(len(R)):
        for j in range(i):
            if fd(i)==fd(j):continue
            a,b=R[i][0],R[j][0]
            if (a.min(0)>b.max(0)+.15).any() or (b.min(0)>a.max(0)+.15).any():continue
            if T[i].overlap(T[j]) or any(T[j].find_nearest(V(q),.15)[0] is not None for q in a[::max(1,len(a)//400)]) or any(T[i].find_nearest(V(q),.15)[0] is not None for q in b[::max(1,len(b)//400)]):par[fd(i)]=fd(j)
    G={}
    for i in range(len(R)):G.setdefault(fd(i),[]).append(R[i][0])
    G=[np.concatenate(g) for g in G.values()];G=[(g.min(0),g.max(0)) for g in G];G=sorted([g for g in G if (g[1]-g[0]).max()>1.5],key=lambda g:-np.prod(g[1]-g[0]+.1))
    if len(G)>1:print('SPLIT',n,len(G),[(a.round(0).astype(int).tolist(),b.round(0).astype(int).tolist()) for a,b in G[:5]])
