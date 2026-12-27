"""Footwell checks: joints (both surfaces present at the joint), overlaps of the footwell parts with each other, the clutch assembly and the steering column, sweep of the clutch pedal.
python3 model/pd_floor_check.py [--sweep] [--bay] [--joined]"""
import bpy,sys,json,os,itertools,math,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import manifold3d as m
from mathutils import Vector as V;from mathutils.bvhtree import BVHTree
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
fs=[R+'/work/x_pedals.blend'] if '--joined' in sys.argv else [R+'/work/pd_floor.blend',R+'/work/pd_clutch.blend'];O={}
with bpy.data.libraries.load(R+'/work/pd_floor.blend') as(a,b):MY=set(a.objects)
for f in fs+['/mnt/project-files/garage-app/incoming/gauge-cluster/x_cluster.blend']:
    if not os.path.exists(f):print('missing',f);continue
    with bpy.data.libraries.load(f) as(a,b):b.objects=[n for n in a.objects if 'x_cluster' not in f or n=='cluster_column']
    for o in b.objects:
        if o.type=='MESH':
            bpy.context.scene.collection.objects.link(o);O[o.name]=o
            if o.name=='cluster_column':o.location.y+=9                      # the column data is still from before the shift of the cabin
LK=json.load(open(R+'/model/place_pedals.json'))['lock_module_nut']['xz'];LF='/mnt/project-files/garage-app/incoming/central-locking/x_locks.blend'
with bpy.data.libraries.load(LF) as(a,b):b.objects=[n for n in a.objects if n.startswith('lock_module')]
for o in b.objects:bpy.context.scene.collection.objects.link(o);O[o.name]=o;o.location.x+=LK[0]-40.5;o.location.z+=LK[1]+16.7      # lock module on the nut's new place
bpy.context.view_layer.update();S={};T={};BB={}
def tree(o):
    me=o.data;me.calc_loop_triangles();v=np.array([o.matrix_world@q.co for q in me.vertices]);t=np.array([q.vertices for q in me.loop_triangles]);return v,t,BVHTree.FromPolygons([V(x) for x in v],t.tolist())
for n,o in O.items():
    v,t,T[n]=tree(o);q=m.Mesh64(v,t.astype('uint64'));q.merge();g=m.Manifold(q);S[n]=g if g.status()==m.Error.NoError and not g.is_empty() else None;BB[n]=(v.min(0),v.max(0))
print('objects',len(O),'not closed:',[n for n in S if S[n] is None])
def pairs(names,say=.004):
    k=0
    for a,b in names:
        if any(BB[a][0][i]>BB[b][1][i]+.01 or BB[b][0][i]>BB[a][1][i]+.01 for i in range(3)):continue
        if S[a] is not None and S[b] is not None:
            x=S[a]^S[b]
            if x.volume()>say:
                k+=1;p=sorted(x.decompose(),key=lambda q:-q.volume());print('OVERLAP',a,b,round(x.volume(),4),'cm3',[(round(q.volume(),4),[round((q.bounding_box()[i]+q.bounding_box()[i+3])/2,2) for i in range(3)],[round(q.bounding_box()[i+3]-q.bounding_box()[i],2) for i in range(3)]) for q in p[:5] if q.volume()>say/4])
        else:
            x=T[a].overlap(T[b])
            if x:k+=1;print('CROSSING',a,b,len(x))
    return k
n=len(O);print('OVERLAPS over .004 cm3:',pairs([(a,b) for a,b in itertools.combinations(sorted(O),2) if a in MY or b in MY or a[:4]=='lock' and b[:4]!='lock' or b[:4]=='lock' and a[:4]!='lock']))
for n in O:
    if n[:4]=='lock':print('LOCK MODULE',n,'closest',sorted((round(S[n].min_gap(S[k],4.),2),k) for k in O if k[:4]!='lock' and S[n] is not None and S[k] is not None)[:4] if S[n] is not None else 'open mesh')
if '--bay' in sys.argv:
    with bpy.data.libraries.load(R+'/work/solids.blend') as(a,b):b.objects=[n for n in a.objects if n in('catalytic_converter','gearbox','clutch_master_cylinder','brake_booster','joint_pipe')]
    for o in b.objects:
        t=tree(o)[2]
        for n in O:
            x=T[n].overlap(t)
            if x:print('BAY',o.name,n,len(x))
J={}
for f in('pd_floor_joints','pd_clutch_joints'):
    if os.path.exists(f'{R}/work/{f}.json'):J.update(json.load(open(f'{R}/work/{f}.json')))
ok=bad=skip=0;linked={}
for k,j in J.items():
    a,b=j.get('a'),j.get('b')
    if a not in T or b not in T:skip+=1;print('other file:',k,a,b);continue
    p=V(j['at']);s=j['size'];w=max(s) if isinstance(s,list) else s;best=9;rad=w/2+.45;d=V(j['dir']);u=d.orthogonal().normalized();v=d.cross(u)
    for q in [p+(u*math.cos(t)+v*math.sin(t))*w/2*r+d*h for r in(0,.5,1) for t in np.linspace(0,2*math.pi,16,False) for h in(-.4,-.15,0,.15,.4)]:
        for X,Y in((a,b),(b,a)):
            c=T[X].find_nearest(q,rad)
            if c[0] is None or (c[0]-p).length>rad*1.5:continue
            e=T[Y].find_nearest(c[0],1)
            if e[0] is not None:best=min(best,e[3])
    if best>.05:bad+=1;print('APART',k,a,b,round(best,3))
    else:ok+=1;linked.setdefault(a,set()).add(b);linked.setdefault(b,set()).add(a)
print('JOINTS ok',ok,'apart',bad,'other file',skip)
seen={'pedal_firewall'};q=['pedal_firewall']
while q:
    for n in linked.get(q.pop(),()):
        if n not in seen:seen.add(n);q.append(n)
print('NO CHAIN TO pedal_firewall:',[n for n in O if n not in seen and n.startswith('pedal')])
def swept(mv,ax,degs,title):
    keep=dict(S);kb=dict(BB);st=[n for n in S if n not in mv and S[n] is not None]
    for deg in degs:
        c_,s_=math.cos(math.radians(deg)),math.sin(math.radians(deg));M_=np.array([[1,0,0,0],[0,c_,s_,ax[0]-c_*ax[0]-s_*ax[1]],[0,-s_,c_,ax[1]+s_*ax[0]-c_*ax[1]]])
        for n in mv:S[n]=keep[n].transform(M_);b=S[n].bounding_box();BB[n]=(np.array(b[:3]),np.array(b[3:]))
        print(title,deg,'overlaps',pairs([(x,y) for x in mv for y in st]),'closest',sorted((round(S[x].min_gap(S[y],3.),2),x,y) for x in mv for y in st)[:4])
    S.update(keep);BB.update(kb)
if '--sweep' in sys.argv:
    swept(['pedal_brake','pedal_brake_pad'],(67.67,-13.35),(0,6,12,18),'brake at')
    swept(['pedal_accelerator'],(63.0,-20.0),(0,5,10,15),'accelerator at')
    P=json.load(open(R+'/model/place_pedals.json'))['clutch']['pivot'];keep=dict(S);LL=[n for n in S if n[:4]=='lock' and S[n] is not None]
    mv=[n for n in O if n in('pedal_clutch','pedal_pad','pedal_pad_nuts','pedal_stopper','pedal_clevis_pin','pedal_clevis_spacer','pedal_clevis_washer','pedal_clevis_clip')]
    for deg in(0,6,12,18,23.5):
        c_,s_=math.cos(math.radians(deg)),math.sin(math.radians(deg))
        M_=np.array([[1,0,0,0],[0,c_,s_,P[0]-c_*P[0]-s_*P[1]],[0,-s_,c_,P[1]+s_*P[0]-c_*P[1]]])
        for n in mv:S[n]=keep[n].transform(M_);b=S[n].bounding_box();BB[n]=(np.array(b[:3]),np.array(b[3:]))
        gap=min((S[x].min_gap(S[y],3.),x,y) for x in mv for y in list(MY)+LL);print('clutch at',deg,'overlaps with the footwell:',pairs([(x,y) for x in mv for y in list(MY)+LL]),'closest',gap)
