import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
import time
from scipy.ndimage import map_coordinates
start('valve_cover');T0=time.time()
STEP=.1 if 'fine' not in sys.argv else .08;TRIS=30000
B={k:at(f'valve_cover.bolts.{k}') for k in range(1,12)};SIDE=[k for k in B if abs(B[k][0]-1)>5];MID=[k for k in B if k not in SIDE]
C=[at(f'valve_cover.ignition_coils.{k}') for k in range(1,5)];FLOOR=float(C[0][2]);WX=float(C[0][0])
CAP=at('valve_cover.oil_cap');BR=at('valve_cover.cover_breather_hose_fittings');PV=at('valve_cover.pcv_valve');SO=at('valve_cover.solenoid_bracket');SN=axis('valve_cover.solenoid_bracket')
CROWN=float(at('valve_cover.lettering.1')[2]);DECK=-7.1                       # deck = top of the cylinder head
PA=np.array((-.925,0,.38));PA/=np.linalg.norm(PA)                             # the PCV valve leans up out of the cover
REAR=41.35;XL,XR=-10.95,12.95
# ------------------------------------------------ smooth cast skin, one field on a grid
lo=np.array((-14.0,-3.2,-11.4));hi=np.array((14.4,42.4,1.3));n=np.ceil((hi-lo)/STEP).astype(int)+1
ax_=[(lo[i]+np.arange(n[i])*STEP).astype('f') for i in range(3)];x=ax_[0][:,None,None];y=ax_[1][None,:,None];z=ax_[2][None,None,:]
def rmax(a,b,r):return np.minimum(np.maximum(a,b)+r,0)+np.hypot(np.maximum(a+r,0),np.maximum(b+r,0))-r     # intersection with a rounded edge
def poly(a,b,P,grow=0):
    """distance to an outline in two axes, given as broadcastable arrays"""
    s=np.broadcast_shapes(a.shape,b.shape);u=np.stack([np.broadcast_to(a,s).ravel(),np.broadcast_to(b,s).ravel()],1).astype('d')
    return (poly2(u,np.array(P,float)).reshape(s)-grow).astype('f')
def dome_(c,half_top,half_bot,top,R,r,zb,k=17):
    """arched outline: crown of radius R, shoulders of radius r, leaning sides. Give it back shrunk by r"""
    ht,hb=half_top-r,half_bot-r;t=np.linspace(-1,1,k)*ht
    return [(c-hb,zb),(c+hb,zb)]+[(c+q,top-r-((R-r)-math.sqrt((R-r)**2-q*q))) for q in t[::-1]]
def add_(d,f,k,a,b):
    """blend f(x,y,z) into d, only inside the box a..b"""
    i=[slice(max(0,int((a[j]-lo[j])/STEP)),min(n[j],int((b[j]-lo[j])/STEP)+2)) for j in range(3)]
    q=f(x[i[0]],y[:,i[1]],z[:,:,i[2]]);s=tuple(i);d[s]=smin(d[s],q,k) if k>0 else -smin(-d[s],q,-k)
def circ(u,v,cu,cv,r):return np.hypot(u-cu,v-cv)-r
# cam lobes
L1=poly(x,z,dome_(-5.55,3.85,4.42,CROWN,11,2.6,-12),2.6);L2=poly(x,z,dome_(7.42,4.0,4.5,CROWN,12,2.6,-12),2.6)
L0=np.maximum(2-y,-7.6-z);d=np.minimum(np.maximum(rmax(L1,y-REAR,1.9),L0),np.maximum(rmax(L2,y-REAR,1.9),L0));d=np.ascontiguousarray(np.broadcast_to(d,n)).copy()
# valley floor between them
d=smin(d,rmax(rmax(z-FLOOR,np.maximum(np.maximum(-2.6-x,x-4.6),L0),.1),y-(REAR+.05),.3),.75)
# rim flange with a tab at every bolt
def rrect(u,v,a0,a1,b0,b1,r):
    p=np.abs(u-(a0+a1)/2)-(a1-a0)/2+r;q=np.abs(v-(b0+b1)/2)-(b1-b0)/2+r;return np.minimum(np.maximum(p,q),0)+np.hypot(np.maximum(p,0),np.maximum(q,0))-r
fl=rrect(x,y,XL,XR,2.0,REAR+.12,1.0)
for k in SIDE:fl=smin(fl,circ(x,y,B[k][0],B[k][1],.98),.9)
d=smin(d,np.maximum(rmax(fl,z+6.12,.22),-7.6-z),.55)
# bolt towers: they lean against the wall of the lobe
for k in SIDE:
    bx,by,bz=B[k];s=1 if bx<0 else -1;wall_=bx+s*3.0
    def f(X,Y,Z):
        t=np.clip((X-bx)/(wall_-bx),0,1);return np.maximum(rmax(np.hypot(X-(bx+t*(wall_-bx)),Y-by)-.98,Z-(bz-.08),.16),-7.6-Z)
    add_(d,f,.55,(min(bx,wall_)-1.8,by-1.8,-8),(max(bx,wall_)+1.8,by+1.8,bz+1.5))
for k in MID:
    bx,by,bz=B[k];add_(d,lambda X,Y,Z:rmax(circ(X,Y,bx,by,.92),Z-(bz-.03),.12),.25,(bx-2,by-2,-5),(bx+2,by+2,bz+1))
# posts for the coils along the exhaust side of the valley
POST=[(2.98,q) for q in(10.9,21.9,24.7,30.2,40.75)];PZ=FLOOR+.85
for bx,by in POST:
    def f(X,Y,Z):
        t=np.clip(X-bx,0,1.2);return rmax(np.hypot(X-bx-t,Y-by)-.62,Z-PZ,.14)
    add_(d,f,.4,(bx-1.6,by-1.6,-5),(bx+2.2,by+1.6,PZ+1))
# cover of the cam wheels: a wide arched hood across the front
HX=(-13.3,13.25);HC=(HX[0]+HX[1])/2;HW=(HX[1]-HX[0])/2                     # widest at mid height, drawn in again below
H=poly(x,z,dome_(HC,HW-.35,HW,.5,52,3.9,-6.2,33)[2:]+[(HC-HW+3.9,-5.2),(HC-HW+4.8,-14),(HC+HW-4.8,-14),(HC+HW-3.9,-5.2)],3.9)
front=-(y+1.28+(-1.5-z)*.026)
h=rmax(rmax(H,front,1.7),y-2.62+(z*.13),.55);h=rmax(h,(x-12.0)*.908-(y+1.0)*.419,1.2)       # drawn in on the left for the air pipe
h=np.minimum(h,9);h=rmax(h,-8.95-z,.15)
d=smin(d,h,.2)
# its two bulges over the cam wheels
for c0,c1 in((-10.85,-2.0),(2.35,10.55)):
    c=(c0+c1)/2;w=(c1-c0)/2;D=poly(x,z,dome_(c,w-.15,w,-1.8,7.5,3.3,-14,25),3.3)
    e=rmax(rmax(D,-(y+1.83+(-2.4-z)*.042),.5),y+.2,.1);e=rmax(e,-10.75-z,.25)
    if c0<0:e=rmax(e,((-8.75-x)*.7+(-9.6-z)*.714),.3)                     # corner cut away for the bolt of the timing cover
    d=smin(d,e,.4)
# foot of the hood on the cylinder head
d=smin(d,rmax(rmax(np.maximum(y-4.86,1.8-y),np.maximum(XL+.2-x,x-XR+.2),.1),np.maximum(z+5.95,-8.7-z),.2),.5)
# seat of the solenoid bracket
a_,b_=np.array((SO[0]-.35,SO[2])),np.array((SO[0]+.35,SO[2]+.1))
def cap2(X,Z,r):t=np.clip(((X-a_[0])*(b_-a_)[0]+(Z-a_[1])*(b_-a_)[1])/((b_-a_)@(b_-a_)),0,1);return np.hypot(X-a_[0]-t*(b_-a_)[0],Z-a_[1]-t*(b_-a_)[1])-r
pl=lambda X,Y,Z:(X-SO[0])*SN[0]+(Y-SO[1])*SN[1]+(Z-SO[2])*SN[2]
bx_=((SO[0]-3,-3.2,SO[2]-2.6),(SO[0]+3,.6,SO[2]+3))
add_(d,lambda X,Y,Z:np.maximum(cap2(X,Z,1.0),-.02-pl(X,Y,Z)),-.35,*bx_)
add_(d,lambda X,Y,Z:rmax(rmax(cap2(X,Z,.88),pl(X,Y,Z),.08),Y+.4,.1),.03,*bx_)
# neck of the oil filler
def neck(X,Y,Z):
    r=np.hypot(X-CAP[0],Y-CAP[1]);return rmax(r-3.12-np.clip(CAP[2]-Z,0,2)*.12,Z-(CAP[2]+.02),.14)
add_(d,neck,.9,(CAP[0]-5,CAP[1]-5,-3),(CAP[0]+5,CAP[1]+5,1.3))
# socket of the PCV valve, flared into the lobe
def pcv(X,Y,Z):
    v=(X-PV[0])*PA[0]+(Z-PV[2])*PA[2];r=np.sqrt(np.maximum((X-PV[0])**2+(Y-PV[1])**2+(Z-PV[2])**2-v*v,0));return np.maximum(rmax(r-1.58-np.clip(-v,0,3)*.32,v-.02,.12),-4-v)
add_(d,pcv,1.1,(-14,PV[1]-4.2,-7),(-5.5,PV[1]+4.2,0))
# boss of the breather elbow
add_(d,lambda X,Y,Z:rmax(np.hypot(Y-BR[1],Z-BR[2])-.98-np.clip(BR[0]-X,0,2)*.15,X-(BR[0]+.02),.12),.45,(9,BR[1]-2.5,BR[2]-2.4),(14,BR[1]+2.5,BR[2]+2.5))
def skin(d):
    from skimage.measure import marching_cubes
    d=d.copy();d[np.abs(d)<1e-5]=1e-5
    for a in range(3):
        for e in(0,-1):i=[slice(None)]*3;i[a]=e;d[tuple(i)]=np.maximum(d[tuple(i)],.01)
    v,t,_,_=marching_cubes(d,0);print('skin',len(t),round(time.time()-T0),'s')
    me=bpy.data.meshes.new('s');me.from_pydata(v.tolist(),[],t.tolist());o=bpy.data.objects.new('s',me);bpy.context.scene.collection.objects.link(o)
    m_=o.modifiers.new('d','DECIMATE');m_.ratio=TRIS/len(t);m_.use_collapse_triangulate=True
    q=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    q.calc_loop_triangles();v=np.array([w.co[:] for w in q.vertices]);t=np.array([w.vertices[:] for w in q.loop_triangles])
    for _ in range(3):                                                         # back onto the true surface
        f=map_coordinates(d,v.T,order=1);g=np.stack([map_coordinates(d,(v+e).T,order=1)-map_coordinates(d,(v-e).T,order=1) for e in np.eye(3)*.7],1)/1.4;k=(g*g).sum(1);v=v-np.clip((f/np.maximum(k,1e-4)),-1.,1.)[:,None]*g*(k>STEP*STEP*.3)[:,None]
    v=v*STEP+lo
    if (np.cross(v[t[:,1]],v[t[:,2]])*v[t[:,0]]).sum()<0:t=t[:,::-1]
    w=csg.m.Mesh64(v.astype('d'),t.astype('uint64'));w.merge();g=M(w);assert not g.is_empty(),g.status()
    g=max(g.decompose(),key=lambda s:s.volume());print('reduced',g.num_tri(),round(time.time()-T0),'s');return g
g=skin(d);del d
# ------------------------------------------------ machined faces, holes, hollow underside
box=lambda a,b:M.cube([float(q-p) for p,q in zip(a,b)]).translate([float(p) for p in a])
def ybar(P,y0,y1):return prism([(q[0],q[1]) for q in P],y1-y0,(0,y1,0),(0,-1,0),(1,0,0))     # outline (x,z) along y
cuts=[box((-20,4.86,-14),(20,50,DECK)),Z(CAP[2],CAP[2]+2,CAP[0],CAP[1],4,48),rod(BR,BR+np.array((1.5,0,0)),1.6,24),rod(PV,PV+PA*2,2.4,32)]
add2=[]
g=cut(g,cuts);cuts=[]
# hollow under the lobes and the hood
for c,ht,hb,R,k0 in((-5.55,3.85,4.42,11,0),(7.24,3.85,4.3,12,0)):
    P=dome_(c,ht-.45,hb-.5,CROWN-.45,R,2.2,-9.2);P=cs(P).offset(2.2,csg.m.JoinType.Round,2,24)
    q=P.extrude(REAR-.9-5.6);q=place(q,(0,REAR-.9,0),(0,-1,0),(1,0,0));cuts.append(q^box((-20,0,DECK-.5),(20,50,5)))
cav=lambda dz,y0,y1:place(cs(dome_(HC,HW-.9-dz*.25,HW-1.0,-.05-dz,50,3.3,-6.2,33)[2:]+[(HC-HW+4.3,-5.2),(HC-HW+5.2,-14),(HC+HW-5.2,-14),(HC+HW-4.3,-5.2)]).offset(3.3,csg.m.JoinType.Round,2,24).extrude(y1-y0),(0,y1,0),(0,-1,0),(1,0,0))
inner=[q.trim_by_plane((-.908,.419,0),-10.815) for q in [cav(0,.55,2.2),cav(.55,-.35,1),cav(1.3,-.85,0),box((-20,-1.12,-14),(20,2.62,-8.92)),box((-10.6,-.74,-14),(12.8,3.06,-8.5))]];cuts+=inner       # the wall keeps its thickness behind the drawn-in corner
for a,b in((10.6,12.5),(28.6,31.5)):cuts.append(box((-1.2,a,DECK-1),(2.9,b,FLOOR-.5)))
# spark plug wells: wide at the top, on the head's own wells below
for p,yh in zip(C,(8.15,17.15,26.1,35.1)):
    cuts+=[Z(DECK-1,FLOOR-1.2,.78,yh,1.28,32),Z(FLOOR-1.3,FLOOR+1,WX,(p[1]+yh)/2+(.12 if p[1]-yh>.5 else 0),1.16,32),Z(FLOOR-.12,FLOOR+.03,WX,(p[1]+yh)/2+(.12 if p[1]-yh>.5 else 0),1.16,32,1.31)]
# oil filler hole down into the lobe
cuts+=[Z(-2.2,CAP[2]+1,CAP[0],CAP[1],2.61,48)]
c_,l_=bore(BR,(1,0,0),.56,.9);cuts.append(c_)
cuts+=[rod(PV-PA*1.5,PV+PA,1.2,32)]
for bx,by in POST:c_,l2=bore((bx,by,PZ),(0,0,1),.21,.7);cuts.append(c_);add2.append(l2)
for c in(C[1],C[3]):
    for u,v in((1.68,-3.5),(1.75,2.28)):c_,l2=bore((u,c[1]+v,FLOOR),(0,0,1),.3,1.15);cuts.append(c_);add2.append(l2)      # threads for the coil bolts
# neighbours: the cover lies on them
import pickle
with bpy.data.libraries.load('/home/user/w/base/live.blend') as(a,b):b.objects=[q for q in a.objects if q in('cylinder_head','valve_cover_gasket','timing_cover_upper','timing_cover_upper_bolts','timing_belt','cam_sprocket_intake','cam_sprocket_exhaust')]
N={o.name:o for o in b.objects if o};N={k:solid(o) for k,o in N.items() if k in('cylinder_head','valve_cover_gasket','timing_cover_upper')}
cuts+=list(N.values())
for bx,bz in((-10.0,-11.0),(12.1,-11.5)):cuts.append(Y(-3,-1.0,bx,bz,1.16,32))      # room for the two bolts of the timing cover
g=cut(g,cuts);P_=sorted(g.decompose(),key=lambda s:-s.volume());print('parts',[round(q.volume(),3) for q in P_][:6]);g=P_[0]
g=union([g]+add2)
# way for the camshaft sensor: arch in the front wall, bore through the foot (solid made by engine_sensors/build.py)
with bpy.data.libraries.load('/home/user/w/groups/engine_sensors/cover_cutout.blend') as(a,b):b.objects=['valve_cover_cutout']
g=max(cut(g,[solid(b.objects[0])]).decompose(),key=lambda s:s.volume())
add('valve_cover',g,'red',40,.003)
finish();print(round(time.time()-T0),'s')
# ------------------------------------------------ joints: only what holds the cover is new
import json
from anchors import JOINTS as J_
A={}
def again(i,by,**k):
    j={q:v for q,v in J_[i].items() if q not in('pads','sink')};j.update(on='',at=[round(float(v),3) for v in at(i)],by=by,**k);A[i]=j
again('cylinder_head.valve_cover',['valve_cover_bolts']);A['cylinder_head.valve_cover']['open']=False
for k in(1,2):again(f'timing_cover_upper.valve_cover.{k}','rests')
for k,(px_,py_,w,h) in enumerate(((-9.75,22.7,.7,33.),(11.36,22.7,.45,33.)),1):
    A[f'cylinder_head.valve_cover.{k}']=dict(a='cylinder_head',b='valve_cover',type='face',on='',at=[px_,py_,DECK],dir=[0,0,1],size=[w,h],open=False,src='estimate',by=['valve_cover_bolts'])
# contact places measured on the finished parts
J0={'valve_cover.gasket':dict(a='valve_cover',b='valve_cover_gasket',type='face',src='manual 1861',dir=[0,0,-1],by=['valve_cover_bolts']),'valve_cover.oil_cap':dict(a='valve_cover',b='oil_cap',type='face',src='estimate',dir=[0,0,1],sink=1.0,by=['itself'])}
for i,(p,s,q) in json.load(open('/home/user/w/groups/valve_cover/pads.json')).items():
    j=A.setdefault(i,J0.get(i,{}));j.update(on='',at=p,size=s,pads=q)
json.dump(A,open('/home/user/w/groups/valve_cover/anchors.json','w'),indent=1)
