"""Center console with its open storage box, boot, knob, lever, tunnel, 5 screws and 2 screw covers -> work/dash_console.blend
Joints come from spec/dash_anchors.json. The storage box follows ref/others/console_lock_interface.json; the lid, hinge, latch and lock are another job's."""
from dashlib import *
import json
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from mathutils import noise
M=csg.M;union=csg.union;cut=csg.cut;rod=csg.rod;m3=csg.m
BX=json.load(open(ROOT+'/ref/others/console_lock_interface.json'));BL=BX['local'];BO_=V(BX['origin'])
def B(x,y,z):return BO_+V((x,y,z))          # point given in the storage box file
begin();mat('stitchgrey',(92,93,96),.7);mat('carpet',(33,33,35),.95,0,'cast',1.0,uvs=.9)
TH=.3;COLL=lib.col
def make(n,g,m,ang=34):
    print('   raw',n,g.num_tri());return csg.make(n,g,m,COLL,MATS,ang)
KEEP=[(at('console.screw_side_'+e),1.15) for e in 'lr']                # round edges that are handled: no thinning there
kept=lambda p:any((V(p)-c).length<r for c,r in KEEP)
def thin(P,F,LM,co=.9988):
    """takes out points that lie in a (nearly) flat place, as long as no edge gets over the limit"""
    F=dict(enumerate(F));st={}
    for n,f in F.items():
        for v in f[:3]:st.setdefault(v,set()).add(n)
    def nq(a,b,c):
        A,B,C=P[a],P[b],P[c];u=B-A;w=C-A;x=np.array((u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]));l=math.sqrt(x@x);d=C-B;m=max(u@u,w@w,d@d)
        return (x/l if l>1e-12 else x),l/m,m
    for turn_ in range(5):
        k=0
        for v in sorted(st,key=lambda v:-len(st[v])):
            fs=st.get(v)
            if not fs or kept(P[v]):continue
            I=[(n,nq(*F[n][:3])) for n in fs];big=max(I,key=lambda i:i[1][1]);N0=big[1][0]
            if any(i[1][0]@N0<co for i in I if i[1][1]>.002) or len({F[n][3] for n in fs})>1:continue
            nb={}
            for n in fs:
                for u in F[n][:3]:
                    if u!=v:nb[u]=nb.get(u,0)+1
            if any(c!=2 for c in nb.values()):continue
            q0=min(i[1][1] for i in I);best=None
            for u in nb:
                if len({w for n in st[u] for w in F[n][:3]}&(set(nb)-{u}))!=2:continue
                new=[];q=9
                for n in fs:
                    f=F[n]
                    if u in f[:3]:continue
                    g_=tuple(u if x==v else x for x in f[:3]);N,a,m=nq(*g_)
                    if m>LM or N@N0<co or a<min(.2,q0*1.01):q=-1;break
                    q=min(q,a);new.append((*g_,f[3]))
                if q>0 and new and(best is None or q>best[0]):best=(q,u,new)
            if not best:continue
            for n in list(fs):
                for x in F[n][:3]:st[x].discard(n)
                del F[n]
            for f in best[2]:
                n=nq.__dict__['n']=nq.__dict__.get('n',10**7)+1;F[n]=f
                for x in f[:3]:st[x].add(n)
            k+=1
        if k<20:break
    use=sorted({v for f in F.values() for v in f[:3]});ix={v:i for i,v in enumerate(use)};P[:]=[P[v] for v in use]
    return [(ix[f[0]],ix[f[1]],ix[f[2]],f[3]) for f in F.values()]
def lighter(o,ratio=1,ang=34,edge=2.98,co=.9988):
    """few, well shaped faces with no edge over 3 cm: always halves the longest edge, together with the face on its other side"""
    if ratio<1:g_=o.vertex_groups.new(name='k');g_.add([v.index for v in o.data.vertices if not kept(v.co)],1,'REPLACE');d=o.modifiers.new('d','DECIMATE');d.ratio=ratio;d.vertex_group='k';app(o)
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=3e-4)
    bmesh.ops.beautify_fill(bm,faces=bm.faces,edges=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(9)<.02 and e.link_faces[0].material_index==e.link_faces[1].material_index])
    bm.to_mesh(o.data);bm.free();o.data.update();print('   split',o.name,len(o.data.polygons))
    me=o.data;me.calc_loop_triangles();q={};ix=[];P=[]
    for v in me.vertices:
        k=tuple(round(c*4000) for c in v.co)
        if k not in q:q[k]=len(P);P.append(np.array(v.co))
        ix.append(q[k])
    F=[(*(ix[v] for v in t.vertices),me.polygons[t.polygon_index].material_index) for t in me.loop_triangles];F=[f for f in F if len(set(f[:3]))==3]
    ln=lambda a,b:float(((P[a]-P[b])**2).sum());LM=edge**2
    for _ in range(400):
        E={}
        for n,f in enumerate(F):
            for a,b in((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):
                if ln(a,b)>LM:E.setdefault((min(a,b),max(a,b)),[]).append(n)
        if not E:break
        used=set();new=[];dead=set()
        for (a,b),fs in sorted(E.items(),key=lambda e:-ln(*e[0])):
            if used&set(fs):continue
            used|=set(fs);m_=len(P);P.append((P[a]+P[b])/2)
            for n in fs:
                f=F[n];k=[i for i in range(3) if f[i] in(a,b) and f[(i+1)%3] in(a,b)][0];x,y,z=f[k],f[(k+1)%3],f[(k+2)%3];dead.add(n);new+=[(x,m_,z,f[3]),(m_,y,z,f[3])]
        F=[f for n,f in enumerate(F) if n not in dead]+new
    n0=len(F);F=thin(P,F,LM,co);print('   thin',n0,len(F))
    nm=bpy.data.meshes.new(me.name);nm.from_pydata([tuple(p) for p in P],[],[f[:3] for f in F]);nm.update()
    for x in me.materials:nm.materials.append(x)
    nm.polygons.foreach_set('material_index',[f[3] for f in F]);o.data=nm;sm(o,ang);return o
def curve(knots,sig=.9):
    k=np.array(knots,float);p=PchipInterpolator(k[:,0],k[:,1]);y=np.arange(k[0,0],k[-1,0]+.01,.1);z=gaussian_filter1d(p(y),sig/.1,mode='nearest')
    return lambda q:float(np.interp(q,y,z))
def S(t):t=min(1,max(0,t));return t*t*(3-2*t)
def boxm(x0,x1,y0,y1,z0,z1):return M.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
# ------------------------------------------------ shape of the console: height of the middle line, half widths, lower edge
b_=at('console.boot');sw=at('console.window_switch')
CZ=BL['console_top_beside_lid']['crown_z'];BF=BO_.y+BL['opening']['y'][0];BR=BO_.y+BL['opening']['y'][1];KH_=B(*BL['key_hole']['center']);KEEP.append((KH_,1.3));KEEP.append((B(*BL['strap_slot']['center']),1.0))
YR=float(IF['console']['rear_y']);ZE=BO_.z+1.0                       # height of the deck where it turns into the rear face
zc=curve([(60,b_.z-3.3),(85,b_.z-.89),(90,b_.z-.38),(95,b_.z),(99.5,b_.z+.45),(103.4,sw.z-.18),(107,sw.z),(110.6,sw.z+.18),(114,-25.75),(118,-24.0),(123,-21.9),(127,-20.62),(129.6,BO_.z+CZ),(152.6,BO_.z+CZ),(155.4,KH_.z+.03),(158,ZE+1.05),(160,ZE+.8),(170,ZE+.8)])
XS=at('console.screw_side_l').x
Wt=curve([(60,XS),(90.5,XS),(98,11.6),(105,10.6),(115,9.6),(124,9.08),(129,8.98),(170,8.98)],1.3)
Wb=curve([(60,XS),(90.5,XS),(98,11.95),(105,11.3),(115,10.5),(127,9.8),(140,9.5),(170,9.4)],1.3)
zb=curve([(60,-39.7),(89.5,-39.7),(95,-39.2),(103,-38.4),(115,-38.0),(130,-38.1),(145,-38.3),(170,-38.4)],1.4)
FL_=8.38                                                             # the arch over the box runs from the middle to the side in one curve
RX=curve([(60,2.4),(92,2.4),(110,2.6),(116,3.6),(122,5.8),(127,7.9),(129.5,FL_),(170,FL_)]);RZ=curve([(60,2.2),(92,2.2),(110,2.4),(118,2.9),(127,3.7),(129.5,CZ+.6),(170,CZ+.6)])
EXf=curve([(60,2.25),(112,2.25),(128,2.1),(170,2.1)])
CR=lambda y:(.04+.12*S((y-85.5)/9))*(1-S((y-112)/14))
def crown(x,w,y):return CR(y)*(min(1,abs(x)/w))**2
def ztop(x,y):
    """height of the outer skin"""
    w=Wt(y);rx=RX(y);a=abs(x);z=zc(y)-crown(a,w-rx,y)
    EX=EXf(y)
    if a>w-rx:u=min(1,(a-w+rx)/rx);z-=(RZ(y)-CR(y))*(1-(1-u**EX)**(1/EX))
    return z
def section(y,t=0,q=0,zlow=None,qz=None):
    """ring of points of the outside (t = inwards by the wall), q, qz = rounding of the sides and of the top towards the rear end"""
    qz=q if qz is None else qz;EX=EXf(y)
    w=Wt(y)-t-q;wb=Wb(y)-t-q;rx=min(RX(y)-t*.6,w-.5);rz=RZ(y)-t*.6;z0=zc(y)-t-qz;zl=zb(y) if zlow is None else zlow;h=[]
    for u in((0,.2,.4,.6,.8,1) if not t else (0,.5,1)):h.append((u*(w-rx),z0-crown(u*(w-rx),w-rx,y)))
    ns=12 if not t else 7
    for i in range(1,ns+1):
        a=math.pi/2*i/ns;c,s=math.sin(a)**(2/EX),math.cos(a)**(2/EX);h.append((w-rx+rx*c,z0-CR(y)-(rz-CR(y))*(1-s)))
    zs=z0-rz;ze=zb(y)
    for i in range(1,4 if not t else 2):f=i/(3 if not t else 1);h.append((w+(wb-w)*f,zs+(ze-zs)*f))
    if zlow is not None:h.append((wb,zlow))
    sh=.17*S((y-153.5)/5)                                             # the rear face leans, the deck does not
    f=lambda x,z:(x,y-sh*max(0,ZE-z),z)
    return [f(-x,z) for x,z in h[:0:-1]]+[f(x,z) for x,z in h]
def body(t,y0,zlow=None):
    R=2.0;ye=YR-t;ys=list(np.arange(y0,ye-R,1.5 if not t else 2.2))+[ye-R];r=[section(y,t,0,zlow) for y in ys]
    ne=8 if not t else 5
    for i in range(1,ne+1):a=math.pi/2*i/ne;q=1-math.cos(a);r.append(section(ye-R+R*math.sin(a),t,q*(1.9-t*.4),zlow,q*(.85-t*.3)))
    return csg.loft(r)
OUT=body(0,float(IF['console']['front_y']));INN=body(TH,81.,-60.)
shell=OUT-INN
# ------------------------------------------------ outlines laid on the skin
def outline(cor,n=7):
    """[(x,y,corner radius)] in order -> points and outward normals, so that an outline can be widened or narrowed"""
    P=[];N=[];k=len(cor);ar=sum(cor[i][0]*cor[(i+1)%k][1]-cor[(i+1)%k][0]*cor[i][1] for i in range(k))
    if ar<0:cor=cor[::-1]
    for i in range(k):
        a,b,c=[np.array(cor[(i+d)%k][:2],float) for d in(-1,0,1)];r=cor[i][2];e=(b-a)/np.linalg.norm(b-a);f=(c-b)/np.linalg.norm(c-b)
        n0=np.array((e[1],-e[0]));n1=np.array((f[1],-f[0]));th=math.acos(max(-1,min(1,e@f)));m=b-e*r*math.tan(th/2)-n0*r
        for j in range(n+1):
            w=j/n;v=(n0*math.sin((1-w)*th)+n1*math.sin(w*th))/math.sin(th);P.append(m+v*r);N.append(v)
    P2=[];N2=[]
    for i in range(len(P)):                                      # long straight sides follow the curved skin
        a,b=P[i],P[(i+1)%len(P)];d=np.linalg.norm(b-a);c=max(1,round(d/1.6))
        for j in range(c):P2.append(a+(b-a)*j/c);N2.append(N[i] if np.linalg.norm(N[i]-N[(i+1)%len(P)])<.01 else N[i])
    return np.array(P2),np.array(N2)
def ringat(o,off,z):
    P,N=o;q=P+N*off;return [(x,y,z(x,y)) for x,y in q]
def pocket(o,rows):return csg.loft([ringat(o,a,z) for a,z in rows])
D=lambda d:(lambda x,y:ztop(x,y)+d)
F=lambda z:(lambda x,y:z)
LIP=[(0,D(-.5)),(.03,D(-.24)),(.11,D(-.09)),(.24,D(-.015)),(.42,D(.04)),(.42,D(2))]      # rounded upper edge of an opening
def torus(o,prof):
    """closed profile [(offset, height above the skin)] run round an outline"""
    R=[ringat(o,a,D(d)) for a,d in prof];K=len(R[0]);n=len(R);v=np.array(R).reshape(-1,3);f=[]
    for i in range(n):
        for j in range(K):a,b=i*K+j,i*K+(j+1)%K;c,d=(i+1)%n*K+(j+1)%K,(i+1)%n*K+j;f+=[(a,b,c),(a,c,d)]
    f=np.array(f)
    if (np.cross(v[f[:,1]],v[f[:,2]])*v[f[:,0]]).sum()<0:f=f[:,::-1]
    g=M(m3.Mesh64(v,f.astype('uint64')));assert not g.is_empty(),g.status();return g
adds=[];cuts=[]
# shift opening with a raised rim
sx,sy=J['console.boot']['size'];BO=outline([(-sx/2,b_.y-sy/2,1.7),(sx/2,b_.y-sy/2,1.7),(sx/2-.8,b_.y+sy/2,1.5),(-sx/2+.8,b_.y+sy/2,1.5)],6)
adds.append(torus(BO,[(0,-.75),(0,.2),(.06,.31),(.2,.37),(.42,.35),(.6,.25),(.72,.1),(.78,-.12),(.3,-.2),(.3,-.75)]))
cuts.append(pocket(BO,[(0,D(-3)),(0,D(2))]))
# opening for the window switch, on the plane of its joint
wx,wy=J['console.window_switch']['size'];SO=outline([(-wx/2,sw.y-wy/2,.5),(wx/2,sw.y-wy/2,.5),(wx/2,sw.y+wy/2,.5),(-wx/2,sw.y+wy/2,.5)],4)
cuts.append(pocket(SO,[(0,D(-2)),(0,D(-.07)),(.07,D(.01)),(.07,D(1))]))
# bracket below it
ss=at('console.screw_switch');bz=ss.z
arm=lambda s:csg.prism([(ss.y-1.6,bz-.25),(ss.y+1.6,bz-.25),(ss.y+2.6,zc(ss.y+2.6)-.2),(ss.y-1.6,zc(ss.y-1.6)-.2)],.3,(0,0,0),(1,0,0),(0,1,0)).translate((3.4 if s>0 else -3.7,0,0))
adds+=[arm(1),arm(-1),boxm(-3.7,3.7,ss.y-1.6,ss.y+1.12,bz-.25,bz),rod(ss-V((0,0,.25)),ss,.95,24)]
cuts.append(rod(ss-V((0,0,1)),ss+V((0,0,.1)),.29,18))
# two trays: walls below the skin, then the hollow with a round lip
def tray(cor,fl):
    o=outline(cor,6);adds.append(pocket(o,[(-.7,F(fl-TH)),(-.1,F(fl+.15)),(.28,F(fl+.8)),(.3,D(-.55)),(.3,D(-.15))]))
    cuts.append(pocket(o,[(-1.0,F(fl)),(-.62,F(fl+.07)),(-.34,F(fl+.25)),(-.16,F(fl+.52)),(-.08,F(fl+1.0))]+LIP));return fl
C1=tray([(-3.85,111.7,1.7),(3.85,111.7,1.7),(4.25,119.2,2.0),(-4.25,119.2,2.0)],-30.4)
C2=tray([(-4.45,121.0,2.0),(4.45,121.0,2.0),(4.9,129.4,2.3),(-4.9,129.4,2.3)],-28.4)
zt=curve([(60,-39.3),(80,-38.6),(88,-37.6),(95,-37.0),(103,-36.9),(112,-37.0),(122,-37.2),(129,-37.33),(170,-37.33)],1.0)      # top of the tunnel; the floor of the storage box stands on it
r_=at('tunnel.console')
# foot that rests on the tunnel
ZF=zt(r_.y)+.02
adds.append(boxm(-5.4,5.4,r_.y-.15,r_.y+.15,ZF,C2-.1)-union([rod((x,r_.y-1,ZF-.2),(x,r_.y+1,ZF-.2),1.5,20) for x in(-2.9,2.9)]))
# storage bin: ledge for the lid, tub, floor
bl,br=at('console.screw_bin_l'),at('console.screw_bin_r');FL=B(0,0,BL['bin']['floor_z']).z;assert abs(FL-bl.z)<.01
ZR=BO_.z;LE=ZR-2.4;oy0,oy1=BF,BR;ox=BL['opening']['x'][1];WY=BO_.y+BL['rear_wall']['y'];TB=.3
box_=lambda x0,x1,y0,y1,z0,z1:boxm(x0,x1,BO_.y+y0,BO_.y+y1,BO_.z+z0,BO_.z+z1)          # box given in the numbers of the storage box file
ro=BL['opening']['corner_r'];RO=outline([(-ox,oy0,ro),(ox,oy0,ro),(ox,oy1,ro),(-ox,oy1,ro)],5);RI=outline([(-ox,oy0,ro),(ox,oy0,ro),(ox,WY,ro),(-ox,WY,ro)],5)
bx,by=BL['bin']['x'],BL['bin']['y'];TO=outline([(bx[0],BO_.y+by[0],.9),(bx[1],BO_.y+by[0],.9),(bx[1],BO_.y+by[1],.6),(bx[0],BO_.y+by[1],.6)],5)
# rear third: tower with the strap slot (passenger), low block (driver), room for the opener lever between them
def step(x0,x1,y0,y1,z1,k,fr=.35):
    """block with rounded upright edges and a rounded upper edge, k = inwards"""
    o=outline([(x0+k,BO_.y+y0+k,max(.08,fr-k)),(x1-k,BO_.y+y0+k,max(.08,fr-k)),(x1-k,BO_.y+y1,.05),(x0+k,BO_.y+y1,.05)],4);z=BO_.z+z1-k
    return pocket(o,[(0,F(FL-1.5)),(0,F(z-.16)),(-.05,F(z-.05)),(-.16,F(z))])
SS=B(*BL['strap_slot']['center']);sw_,sl_=BL['strap_slot']['size'];TW=(-7.95,-2.15,4.7,11.4,BL['strap_slot']['center'][2]);LB=(2.3,6.9,4.7,11.4,-8.6)
hx,hz_=BO_.x+BL['hinge_axis']['x'],BO_.z+BL['hinge_axis']['z'];HR=BL['hinge_clearance']['radius']+.02;hrod=lambda r,e=0,n=40:rod((hx,oy0-e,hz_),(hx,WY+e,hz_),r,n)       # room of the lid's edge when it turns
adds.append(pocket(TO,[(-.1,F(FL-TH)),(.15,F(FL+.1)),(.3,F(FL+.5)),(.3,F(LE-.1))]))
adds+=[boxm(-7.95,-6.0,BO_.y+4.4,WY+.3,FL-TH,LE-.05),boxm(6.0,6.9,BO_.y+4.4,WY+.3,FL-TH,BO_.z+LB[4]-.3)]                             # the tower stands out of the side of the bin
adds.append(boxm(-9.6,9.6,oy0-TB,WY+TB,LE-.3,LE)^OUT)                                  # ledge
adds.append(pocket(RO,[(.3,F(LE-.3)),(.3,F(ZR))])^OUT)                                 # wall round the opening
adds+=[(boxm(-9.6,9.6,oy0-.3,oy0+.9,LE-.3,-10)^OUT),(boxm(-9.6,9.6,WY-.9,WY+TB,LE-.3,-10)^OUT)]
for q in(-1,1):adds.append(boxm(min(q*7.95,q*9.6),max(q*7.95,q*9.6),oy0-.1,WY+.1,ZR-.35,ZR+.01)^OUT)      # rim the lid lies on
adds.append(hrod(HR+.3,.1)^boxm(-9.6,-7.95,oy0-.1,WY+.1,LE-.1,ZR)^OUT)              # cove below the passenger rim
adds.append(rod((KH_.x,KH_.y,KH_.z-.8),(KH_.x,KH_.y,KH_.z-.05),1.15,32))               # collar of the key hole
PST=[B(*q['at']) for q in BL['lock_screw_posts']]
for q in PST:
    adds.append(rod(q,(q.x,q.y,ztop(q.x,q.y)-.2),.45,20))
    for a in(20,110,200,290):v=V((math.cos(math.radians(a)),math.sin(math.radians(a)),0));zt_=min(ztop(q.x+v.x*.75,q.y+v.y*.75),ztop(q.x,q.y));adds.append(csg.hull(*[boxm(q.x+v.x*k-.05,q.x+v.x*k+.05,q.y+v.y*k-.05,q.y+v.y*k+.05,z0_,zt_-.22) for k,z0_ in((.3,q.z+.35),(.72,zt_-.4))]))
liddrop=[boxm(-12,12,oy0,oy1,ZR,-10),pocket(RO,[(0,F(ZR-.6)),(0,F(ZR-.1)),(.1,F(ZR+.01)),(.1,F(ZR+.3))]),pocket(RI,[(0,F(LE)),(0,F(ZR-.5))]),
    pocket(TO,[(-.55,F(FL)),(-.25,F(FL+.12)),(-.08,F(FL+.4)),(-.04,F(FL+2)),(0,F(LE-.12)),(.1,F(LE+.01)),(.1,F(LE+.2))])]
slotc=lambda p:csg.hull(rod((p.x,p.y-.22,p.z-1),(p.x,p.y-.22,p.z+.1),.29,18),rod((p.x,p.y+.22,p.z-1),(p.x,p.y+.22,p.z+.1),.29,18))
ph=B(*BL['pin_hole']['center']);pw,pz_=BL['pin_hole']['size']
cuts+=liddrop+[slotc(p) for p in(bl,br)]
cuts+=[boxm(ph.x-pw/2,ph.x+pw/2,WY-.2,WY+.6,ph.z-pz_/2,ph.z+pz_/2),rod((hx,oy0-.6,hz_),(hx,oy0+.2,hz_),.325,24),rod((hx,WY-.2,hz_),(hx,WY+.6,hz_),.325,24),rod((hx,WY+.27,hz_),(hx,WY+1.2,hz_),.56,24)]
cuts.append(rod((KH_.x,KH_.y,KH_.z-1.5),(KH_.x,KH_.y,KH_.z-TH),.95,32))                 # bore of the collar
cuts+=[rod((KH_.x,KH_.y,KH_.z-1.5),(KH_.x,KH_.y,KH_.z+.5),BL['key_hole']['d']/2,32),rod((KH_.x,KH_.y,KH_.z-.12),(KH_.x,KH_.y,KH_.z+.5),1.0,40)]
cuts+=[rod(q-V((0,0,.2)),q+V((0,0,1.15)),.125,12) for q in PST]
# steps in the bin, hollow from below; slot tabs in both rims, the passenger one with its cover
TWS=lambda k:step(*TW,k);strap=boxm(SS.x-sw_/2,SS.x+sw_/2,SS.y-sl_/2,SS.y+sl_/2,SS.z-.8,SS.z+.3)
steps=union([TWS(0),step(*LB,0)])^boxm(-20,20,100,WY+.05,FL-.05,0);hollow=union([(TWS(.3)^boxm(-20,20,0,WY-.0,-60,0))-hrod(HR+.3,1),step(*LB,.3)^boxm(-20,20,0,WY,-60,0),strap])
# way of the strap: an arc round the hinge axis from the slot, down through the tower and out behind the side of the bin; below the roof of the tower, inside the skin
arcw=[(3.25,BO_.y+9.15),(4.75,BO_.y+10.65)];sect=[(hx,hz_)]+[(hx+9*math.cos(a),hz_+9*math.sin(a)) for a in np.linspace(0,-2.05,12)]
way=(rod((hx,arcw[0][1],hz_),(hx,arcw[1][1],hz_),arcw[1][0],64)-rod((hx,100,hz_),(hx,180,hz_),arcw[0][0],64))^csg.prism(sect,30,(0,165,0),(0,-1,0),(1,0,0))
way=way^boxm(-20,20,100,180,-60,SS.z-.24)^INN
swing=union([hrod(HR,.0,40),boxm(-13,hx,oy0,oy1,BO_.z-.9,-10),csg.prism([(-9.4,BO_.z-.88),(-9.4,BO_.z-1.25),(-8.84,BO_.z-.88)],oy1-oy0,(0,oy1,0),(0,-1,0),(1,0,0))])
def latchtab(q):
    c=BO_+V((q*BL['latch_slot']['center'][0],BL['latch_slot']['center'][1],BL['latch_slot']['center'][2]));a,b=BL['latch_slot']['size']
    t=boxm(min(q*7.12,q*8.1),max(q*7.12,q*8.1),c.y-1.15,c.y+1.15,c.z-.14,c.z+.14);w=union([csg.prism([(7.2,c.z-.1),(8.1,c.z-.1),(8.1,c.z-1.0)],.2,(0,y,0),(0,1,0),(1,0,0)) for y in(c.y-1.15,c.y+.95)])
    if q<0:w=w.mirror((1,0,0))
    return union([t,w])-boxm(c.x-a/2,c.x+a/2,c.y-b/2,c.y+b/2,c.z-1.0,c.z+1),csg.paint(union([boxm(c.x-a/2-.0,c.x+a/2+.0,c.y-b/2,c.y+b/2,c.z-.1,c.z+.05),boxm(c.x-a/2+.06,c.x+a/2-.06,c.y-b/2-.1,c.y+b/2+.1,c.z-.24,c.z-.14)]),'panelblk')
tab=latchtab(1)[0]              # the slot with the cover on the passenger side would stand in the way of the hinge
# front edge: cut on the plane of the center panel, legs run on beside it
fl=at('console.front_lip');w0=(fl-PO).dot(PN);v0=(fl-PO).dot(PD)
def panelbox(u0,u1,va,vb,wa,wb):
    """box in panel coordinates"""
    A=np.c_[(-1,0,0),tuple(PD),tuple(PN)];g=M.cube((u1-u0,vb-va,wb-wa)).translate((u0,va,wa));return g.transform(np.c_[A,np.array(PO)])
xs=[9.7+1.5*i/8 for i in range(9)];ye=lambda x:PO.y+(w0-(-29.92-PO.z)*PN.z)/PN.y-1.3*S((x-9.7)/1.5)
pl=[(9.7,82),(9.7,ye(9.7))]+[(x,ye(x)) for x in xs[1:]]+[(11.2,82)]
side=csg.cs(pl).extrude(5).translate((0,0,-33))
cuts+=[panelbox(-9.72,9.72,10,28,-6,w0),side,csg.cs([(-x,y) for x,y in pl]).extrude(5).translate((0,0,-33))]
cuts.append(csg.hull(panelbox(-9.72,9.72,v0-1.4,v0-1.05,w0-.05,w0-.04),panelbox(-9.72,9.72,v0-1.4,v0-1.39,w0-.05,w0+.4)))   # broken front edge
lw,lh=J['console.front_lip']['size'];edge=(PP(0,0,0));vt=v0-1.22
lip=[csg.hull(panelbox(-9.72,9.72,vt+.17,vt+.6,w0,w0+.25),panelbox(-9.6,9.6,vt+.6,vt+.65,w0,w0+.2))]
for c in(-7.0,0,7.0):
    lip.append(csg.hull(panelbox(c-2.2,c+2.2,vt+.3,vt+1.3,w0,w0+.22),panelbox(c-2.0,c+2.0,vt+1.3,v0+lh/2,w0+.0,w0+.12)))
# side screws: round recess for the cover, pad behind it, hole, small nick to pry the cover out
CV=J['console.screw_cover_l']['size'];rc=IF['console_side_screw_passenger']['recess']['depth']
for i in('console.screw_side_l','console.screw_side_r'):
    p=at(i);d=axis(i);adds.append(rod(p-d*.35,p-d*.15,1.35,32));cuts+=[rod(p-d,p+d*.2,.29,18),rod(p-d*rc,p+d*.3,CV/2,28)]
ribs=[]
for y in(103.,111.,120.):
    for s in(-1,1):
        X1=Wt(y);ribs.append(boxm(min(s*(X1-1.0),s*(X1-.1)),max(s*(X1-1.0),s*(X1-.1)),y-.1,y+.1,zb(y)+3.2,zc(y)-1.0)^OUT)
g=cut(union([shell]+[a for a in adds]+ribs),cuts)
g=union([g,union(lip)^body(.03,82.)])
g=cut(union([g,steps]),[hollow,way,swing]);g=union([g,tab])
g=cut(g,[pocket(BO,[(0,D(-3)),(0,D(.1))])])
# ------------------------------------------------ tunnel
ZFL=float(IF['floor']['z'])
def tsec(y,t):
    xt=min(Wt(y)-TH-.1,10.6)-t;z0=zt(y)-t;ze=min(zb(y)+.1,zt(y)-.9)-t*.4;h=[(0,z0),(xt*.35,z0),(xt*.62,z0-.03),(xt*.8,z0-(z0-ze)*.12),(xt*.9,z0-(z0-ze)*.36),(xt*.965,z0-(z0-ze)*.68),(xt,ze),(xt+.25,ze-2.0),(xt+.7,ze+(ZFL-ze)*.55),(xt+1.2,ZFL-(1 if t else 0))]
    return [(-x,y,z) for x,z in h[:0:-1]]+[(x,y,z) for x,z in h]
TY=164.;ys=np.linspace(78,TY,24);tl=lambda y0,y1,t:csg.loft([tsec(y,t) for y in np.r_[y0,ys[1:-1],y1]])
fit=tl(77,TY+1,-.03);g=g-(fit^boxm(-20,20,100,TY,-60,0))
g=max(g.decompose(),key=lambda s:s.volume());CON=g.simplify(.009)
o=make('dash_console',CON,'dashhard');lighter(o,.52,co=.9976);origin(o,fl)
# ------------------------------------------------ screws
def screw(p,d,L=1.5,low=0):
    p=np.array(p);d=np.array(d);q=lambda h:p+d*h
    head=csg.rev([(0,0),(.72,0),(.74,.06),(.68,.1),(.5,.12),(.47,.27),(.36,.38),(.18,.43),(0,.44)],p,d,14)
    if low:head=csg.rev([(0,0),(.68,0),(.7,.04),(.64,.08),(.5,.1),(.46,.15),(.34,.2),(.18,.22),(0,.22)],p,d,16)
    k=csg.basis(d);sl=[csg.place(M.hull(M.cube((.52,.1,.01),True).translate((0,0,.3 if low else .5))+M.cube((.2,.07,.01),True).translate((0,0,.07 if low else .16))),p,d,k[:,i]) for i in(0,1)]
    pr=[(0,.05),(.19,.05)];n=4
    for i in range(n):y=-.12-(L-.45)*i/n;s=(L-.45)/n;pr+=[(.19,y),(.25,y-.5*s)]
    pr+=[(.19,-L+.33),(.05,-L),(0,-L)]
    return csg.paint(union([cut(head,sl),csg.rev(pr[::-1],p,d,8)]),'zinc')
def screws(n,ids):
    o=make(n,union([screw(at(i),axis(i)) for i in ids]),'zinc');origin(o,sum((at(i) for i in ids),V((0,0,0)))/len(ids))

for e in 'lr':
    p,d=at('console.screw_side_'+e),axis('console.screw_side_'+e);o=make('dash_console_screw_side_'+e,screw(p-d*rc,d,1.5,1),'zinc');origin(o,p)
    p,d=at('console.screw_cover_'+e),axis('console.screw_cover_'+e);R_=CV/2-.025
    c=csg.rev([(R_-.13,-rc+.01),(R_-.02,-rc+.01),(R_,-rc+.04),(R_,-.03),(R_-.03,0),(R_-.12,.025),(.55,.08),(.25,.112),(0,.12),(0,.04),(.45,.015),(R_-.13,-.06)],p,d,28)
    dn=V((0,0,-1));c=c-rod(p+dn*(R_+.12)-d*.12,p+dn*(R_+.12)+d*.3,.24,16)                # nick for a small screwdriver
    o=make('dash_console_screw_cover_'+e,csg.paint(c,'panelblk'),'panelblk');origin(o,p)
screws('dash_console_screw_switch',['console.screw_switch']);screws('dash_console_screws_bin',['console.screw_bin_l','console.screw_bin_r'])
# ------------------------------------------------ lever
sl,sk=at('shift.lever'),at('shift.knob');kd=axis('shift.knob');sb=sk-kd*8;ld=(sb-sl).normalized();LL=(sb-sl).length      # bent under the boot: from the turret of the gearbox up to sb, then in line with the knob
lev=[csg.rev([(0,-.6),(1.1,-.6),(1.1,0),(1.35,.05),(1.35,.55),(1.1,.75),(.85,1.4),(.72,2.2),(.66,4),(.65,6.8),(.65,9.6),(.65,LL),(0,LL)],sl,ld,16),csg.rev([(0,0),(.65,0),(.64,2.6),(.62,5.2),(.6,7.75),(.52,7.98),(.4,8),(0,8)],sb,kd,16),csg.ball(sb,.65,16),
     csg.rod(sl,sl+V((0,0,.28)),J['shift.lever']['size']/2+.3,28)]              # the plate closes the turret
lev=[union(lev)]
thr=csg.thread(sk-kd*.1,sk+kd*2.6,.47,.36,'steel',8)
o=make('dash_shift_lever',union([csg.paint(lev[0],'steelblk'),thr]),'steelblk');origin(o,sl)
# ------------------------------------------------ knob
KT=V(IF['console']['shift_lever']['knob_top']);KH=(KT.z-sk.z)/kd.z;kx=V((-1,0,0));kx=(kx-kd*kx.dot(kd)).normalized();ky=kd.cross(kx)   # kx = right as seen from the driver, ky = forward
if ky.y>0:ky=-ky
kp=[(0,1.08),(.06,1.12),(.5,1.14),(1.5,1.2),(2.6,1.3),(3.7,1.41),(4.7,1.49),(5.6,1.525),(6.2,1.5),(6.8,1.4),(7.25,1.24),(7.6,1.02),(7.82,.77),(7.95,.5),(8.0,.0)]
KR=1.;pk=PchipInterpolator([a for a,b in kp],[b for a,b in kp]);sc=KH/8.0    # both photos: 2.6 and 3.4 cm at the widest, taken as 3.05
SE=(math.pi+.3,-.3)                                                 # a red seam on each side
def krad(h,a):
    r=float(pk(min(8,max(0,h/sc))));k=min(1,max(0,h/.3))
    for s in SE:
        d=abs((a-s+math.pi)%(2*math.pi)-math.pi)*max(r,.3)
        r-=.04*math.exp(-(d/.045)**2)*k*S((8-h/sc)/.35)
    return r
def kpt(h,a,o=0):r=krad(h,a)+o;return sk+kd*h+kx*(r*math.cos(a))+ky*(r*.96*math.sin(a))
ang=sorted({round((s+x)%(2*math.pi),5) for s in SE for x in(-.1,-.05,-.022,0,.022,.05,.1)}|{round((SE[0]+.24+(2*math.pi-.48)*i/26)%(2*math.pi),5) for i in range(27) if abs((SE[0]+.24+(2*math.pi-.48)*i/26-SE[1]+math.pi)%(2*math.pi)-math.pi)>.16})
hs=[0,.06*sc,.3,.8,1.5,2.2,2.9,3.6,4.2,4.8,5.3,5.8,6.2,6.6,6.9,7.15,7.36,7.54,7.68,7.8,7.88,7.94,7.98];hs=[h*(sc if h<8 else 1) for h in hs]
K=csg.loft([[tuple(kpt(h,a)) for a in ang] for h in hs]+[[tuple(sk+kd*(8.0*sc)+(kx*math.cos(a)+ky*math.sin(a))*.12) for a in ang]])
K=K-csg.rod(sk-kd,sk+kd*3.0,.485,18)-csg.rod(sk-kd*.1,sk+kd*.35,.62,18,.5)
K=csg.paint(K,'leather')
nut_=csg.paint(csg.rod(sk+kd*.3,sk+kd*3.0,.75,18)-csg.rod(sk,sk+kd*4,.475,18),'brass')
kob=make('kb',union([K-csg.rod(sk+kd*.3,sk+kd*3.0,.75,18),nut_]),'leather',40);kparts=[kob]
def stitch(a,b,r=.021,m='stitch'):
    """one stitch: a thread that dives into the leather at both ends"""
    a,b,out=V(a[0]),V(b[0]),(V(a[1])+V(b[1])).normalized();mid=(a+b)/2+out*.03
    return tube('s',[a-out*.03,a.lerp(mid,.6)+out*.012,b.lerp(mid,.6)+out*.012,b-out*.03],r,m,5,raw=True,cap=False)
def kn(h,a):return (kx*math.cos(a)+ky*math.sin(a))
for s,sg in[(s,-1 if s>1 else 1) for s in SE]:
    for i in range(28):
        h=.52+i*.235
        if h>6.5:break
        r=krad(h,s+.2);w=.115/r
        kparts.append(stitch((kpt(h*sc,s-w*sg,.012),kn(h,s-w)),(kpt((h+.13)*sc,s+w*sg,.012),kn(h,s+w))))
# 6-speed pattern, laid on the top as seen by the driver
vd=kd.copy();vx=kx;vy=vd.cross(vx).normalized()
if vy.z<0:vy=-vy
cen=sk+kd*KH+ky*.22
from mathutils.bvhtree import BVHTree
bv=BVHTree.FromObject(kob,bpy.context.evaluated_depsgraph_get())
def lay(o):
    for v in o.data.vertices:
        a,b,c=v.co;a*=.82;b*=.82;p=cen+vx*a+vy*b;h=bv.ray_cast(p+vd*3,-vd);v.co=(h[0] if h[0] else p)+(h[1] if h[0] else vd)*(.004+c)
    return o
def flatbox(x0,x1,y0,y1,n=4):
    L=max(x1-x0,y1-y0);hor=x1-x0>y1-y0;vs=[];fs=[]
    for i in range(n+1):
        f=i/n;q=[(x0+(x1-x0)*f,y0),(x0+(x1-x0)*f,y1)] if hor else [(x1,y0+(y1-y0)*f),(x0,y0+(y1-y0)*f)]
        for z in(0,.02):vs+=[V((a,b,z)) for a,b in q]
    for i in range(n):b=4*i;fs+=[(b+2,b+6,b+7,b+3),(b,b+4,b+6,b+2),(b+3,b+7,b+5,b+1)]
    fs+=[(0,2,3,1),(4*n,4*n+1,4*n+3,4*n+2)];o=obj('l',vs,fs,'printw');return o
I3=Matrix.Identity(3);cx=[-.84,-.28,.28,.84];lt=.016
for x in cx[:3]:kparts.append(lay(flatbox(x-lt,x+lt,-.26,.26)))
kparts.append(lay(flatbox(cx[3]-lt,cx[3]+lt,-.26,0,3)));kparts.append(lay(flatbox(cx[0],cx[3]+lt,-lt,lt,8)))
from dashlib import text as dtext
for s,x,y in(('1',cx[0],.46),('3',cx[1],.46),('5',cx[2],.46),('2',cx[0],-.46),('4',cx[1],-.46),('6',cx[2],-.46),('R',cx[3],-.46)):
    t=dtext('t',s,(x,y,.01),.36,'printw',I3,.02);d=t.modifiers.new('d','DECIMATE');d.decimate_type='DISSOLVE';d.angle_limit=.12;app(t);kparts.append(lay(t))
o=join('dash_shift_knob',kparts);origin(o,sk)
# ------------------------------------------------ boot
bc=sk-kd*.25;NA=62;P,N=BO;Pc=[];nose=[]
per=np.vstack([P,P[:1]]);Ls=np.r_[0,np.cumsum(np.linalg.norm(np.diff(per,axis=0),axis=1))]
def base(u,off):
    """point of the outline seen from the lever at angle u"""
    c=np.array((b_.x,b_.y));q=P+N*off-c;an=np.unwrap(np.arctan2(q[:,1],q[:,0]));t=an[0]+((u-an[0])%(2*math.pi));an2=np.r_[an,an[0]+2*math.pi];r=np.hypot(q[:,0],q[:,1]);r=np.r_[r,r[0]];R=np.interp(t,an2,r);return c[0]+R*math.cos(u),c[1]+R*math.sin(u)
corners=[math.atan2(y-b_.y,x-b_.x) for x,y in((-sx/2+.6,b_.y-sy/2+.6),(sx/2-.6,b_.y-sy/2+.6),(sx/2-1.4,b_.y+sy/2-.6),(-sx/2+1.4,b_.y+sy/2-.6))]+[math.pi/2]
def adif(a,b):return (a-b+math.pi)%(2*math.pi)-math.pi
ZT=sk.z+kd.z*.35                                                     # the collar reaches just over the lower end of the knob
def bpt(u,s,t=0):
    """leather at angle u, s 0 (rim) .. 1 (top of the collar); t = inwards"""
    x0,y0=base(u,-.1);z0=ztop(x0,y0)+.02
    ns=lambda f,q:noise.noise(V((math.cos(u)*f,math.sin(u)*f,q)))
    e=S(s/.78);rn=1.36;cx_,cy_=(sk+kd*(ZT-sk.z))[:2]
    pull=1-(1-min(1,s/.8))**1.75                                      # the leather rises steeply at the rim, lies in a hollow, then climbs the lever
    k=min(1,pull*1.0);n1x,n1y=cx_+rn*math.cos(u),cy_+rn*math.sin(u)
    x=x0+(n1x-x0)*k;y=y0+(n1y-y0)*k
    rid=max(math.exp(-(adif(u,c)/.3)**2) for c in corners[:4]);hz=(1.0+1.45*rid*(.8+.5*ns(.8,5.5)))*math.sin(min(1,s/.2)*math.pi/2)*(1-S((s-.2)/.55))+ (ZT-z0)*(.10*S(s/.5)+.90*max(0,(s-.18)/.82)**1.35);z=z0+hz
    if s>.8:
        f=(s-.8)/.2;x-=0;y-=0;c_=sk+kd*((z-sk.z)/kd.z);sw_=1.36+.13*math.sin(math.pi*min(1,f*1.15))-.1*S((f-.8)/.2);x,y=c_.x+(x-cx_)/max(.01,math.hypot(x-cx_,y-cy_))*sw_,c_.y+(y-cy_)/max(.01,math.hypot(x-cx_,y-cy_))*sw_
    # folds
    fade=math.sin(math.pi*min(1,s/.86))**.8 if s<.86 else 0
    ph=ns(1.3,3.1)*2.4
    d=fade*(.42*math.sin(s*11+ph+2.0*math.sin(u*2+.6))*(.55+.45*math.sin(u*3+1.1))+.75*ns(1.7,s*2.6)+.16*ns(4.5,s*7+2)-.35*(1-rid)*math.sin(math.pi*min(1,s/.55))*(s<.55))
    gath=math.exp(-((s-.72)/.17)**2);d+=gath*(.17*math.sin(u*11+2.2*ns(1.5,.4))+.08*math.sin(u*19+1))
    if s>.8:d+=.05*ns(3,.7)*(1-(s-.8)/.2)
    seam=0
    for c in corners:
        w=abs(adif(u,c))*math.hypot(x-cx_,y-cy_) if s<.8 else abs(adif(u,c))*1.6
        seam+=.13*math.exp(-(w/.28)**2)*min(1,s/.05)
    d+=seam
    dx,dy=x-cx_,y-cy_;q=math.hypot(dx,dy) or 1;st=.35+.65*S((s-.25)/.5);d=max(-1.0,d)*min(1,s/.06)
    lift=d*(1-st*.8)
    p=V((x+dx/q*(d*st-t*st),y+dy/q*(d*st-t*st),z+lift-t*(1-st)))
    r=math.hypot(p.x-b_.x,p.y-b_.y);bx,by=base(u,-.1);R=math.hypot(bx-b_.x,by-b_.y)
    if r>R:p.x=b_.x+(p.x-b_.x)*R/r;p.y=b_.y+(p.y-b_.y)*R/r           # never through the rim
    if t:                                                             # the lining stays clear of the lever
        c_=sk+kd*((p.z-sk.z)/kd.z);e_=V((p.x-c_.x,p.y-c_.y,0))
        if e_.length<.95:p=V((c_.x,c_.y,p.z))+(e_.normalized() if e_.length>.01 else V((math.cos(u),math.sin(u),0)))*.95
    return p
us=[];                                                             # rings denser at the four seams
for i in range(NA):us.append(-math.pi+2*math.pi*i/NA)
for c in corners:
    k=min(range(NA),key=lambda i:abs(adif(us[i],c)));us[k]=c
ss_=[0,.015,.04,.075,.115,.155,.195]+[.235+.605*i/17 for i in range(18)]+[.885,.93,.97,1.0]
def sheet(us,ss_,t,close,m='leather'):
    vs=[bpt(u,s,t+(.45*math.sin(math.pi*s) if t else 0)) for s in ss_ for u in us];n=len(us);uv=[(j/n*9,i/len(ss_)*7) for i in range(len(ss_)) for j in range(n)];fs=[]
    for i in range(len(ss_)-1):
        for j in range(n):a,b=i*n+j,i*n+(j+1)%n;fs.append((a,b,b+n,a+n))
    return vs,fs,n
v1,f1,n=sheet(us,ss_,0,0);r0=len(v1)-n
cc=sk+kd*((ZT-sk.z)/kd.z)
for rr,dh in((1.19,.0),(1.17,-.5),(1.0,-.75),(.75,-.85),(.72,-1.05)):   # hem turned in, closes round the lever under the knob
    b=len(v1);v1+=[cc+kd*(dh+.03)+V((math.cos(u),math.sin(u),0))*(rr) for u in us];f1+=[(r0+j,r0+(j+1)%n,b+(j+1)%n,b+j) for j in range(n)];r0=b
A=obj('b1',v1,f1,'leather');A.data.polygons.foreach_set('use_smooth',[True]*len(f1))
us2=us[::4];v2,f2,n2=sheet(us2,[0,.04,.115,.2,.3,.4,.5,.6,.7,.8],.34,0);r0=len(v2)-n2;b=len(v2)
v2+=[cc-kd*1.15+V((math.cos(u),math.sin(u),0))*.74 for u in us2];f2+=[(r0+j,r0+(j+1)%n2,b+(j+1)%n2,b+j) for j in range(n2)]
B=obj('b2',v2,[f[::-1] for f in f2],'leather')
fr=make('b3',torus(BO,[(-.06,-.7),(-.06,.05),(-.1,.09),(-.24,.09),(-.3,.0),(-.34,-.7)]),'panelblk')
bp=[A,B,fr]
def bnorm(u,s):
    a=bpt(u+.03,s)-bpt(u-.03,s);b=bpt(u,min(1,s+.01))-bpt(u,s-.01);return a.cross(b).normalized()
for c in corners:                                                  # double row of stitches along each seam
    for sd in(-1,1):
        s=.05
        while s<.955:
            x,y,_=bpt(c,s);q=max(1.5,math.hypot(x-sk.x,y-sk.y));w=.24/q*sd;s2=s+.022
            a,b=bpt(c+w,s),bpt(c+w,s2);nn=bnorm(c+w,s);h=A.closest_point_on_mesh(a)
            if (b-a).length>.05:
                a=A.closest_point_on_mesh(a);b=A.closest_point_on_mesh(b);e=(b[1]-a[1]);R=Matrix((nn.cross(e).normalized(),e.normalized(),e.normalized().cross(nn.cross(e).normalized())*-1)).transposed()
                L=min(e.length,.26);mid=(a[1]+b[1])/2+nn*.012;xx=nn.cross(e).normalized();ee=e.normalized()
                vs=[mid+ee*(i*L/2)+xx*(j*.03)+nn*(k) for i,j,k in((-1,-1,0),(-1,1,0),(1,1,0),(1,-1,0),(-.6,0,.032),(.6,0,.032))]
                bp.append(obj('s',vs,[(0,1,4),(1,2,5,4),(2,3,5),(3,0,4,5)],'stitchgrey'))
            s+=.048
o=join('dash_shift_boot',bp);origin(o,b_)
# ------------------------------------------------ tunnel, second half
car=tl(78,TY,0)-tl(77,TY+1,.5)
hc=(sl.x,sl.y+.1);hole=lambda k:csg.cs([(hc[0]+(2.6+k)*math.cos(a),hc[1]+(3.1+k)*math.sin(a)) for a in np.linspace(0,2*math.pi,25)[:-1]]).extrude(6).translate((0,0,-39.5))
zh=zt(hc[1]);la=lambda z:sl+ld*((z-sl.z)/ld.z)
def pleat(k):
    """rubber cover: from the ring over the hole in three folds up to the lever, k = wall"""
    R=[]
    for f,rr,z in((0,3.0,zh-.3),(0,3.0,zh+.25),(.05,2.95,zh+.62),(.2,2.62,zh+.86),(.3,2.2,zh+.62),(.42,2.0,zh+.86),(.52,2.02,zh+1.35),(.62,1.72,zh+1.62),(.7,1.38,zh+1.5),(.8,1.24,zh+1.75),(.9,1.24,zh+2.2),(1,1.02,zh+2.5),(1,.95,zh+2.7),(1,.95,zh+3.4)):
        c=la(z);x=hc[0]+(c.x-hc[0])*f;y=hc[1]+(c.y-hc[1])*f;e=1+.13*(1-f);z-=k*.9 if z>zh and not(k and z>zh+3) else 0
        R.append([(x+(rr-k)*math.cos(a),y+(rr-k)*e*math.sin(a),z) for a in np.linspace(0,2*math.pi,21)[:-1]])
    return csg.loft(R)
ring=csg.paint(union([(hole(.65)-hole(-.1))^(tl(78,TY,-.12)-tl(77,TY+1,.62)),(pleat(0)-pleat(.17).translate((0,0,-.0)))])-rod(sl-ld,sk,.7,20)-boxm(-9,9,80,110,-60,zh-.29),'rubber')
nuts=[];thc=[]
for i,fz in(('console.screw_bin_l',TH),('console.screw_bin_r',TH),('console.screw_switch',.25)):
    p=at(i);t=p.z-fz;y=p.y;lo=zt(y)-.6
    if i.endswith('switch'):br_=union([boxm(p.x-1.6,p.x+1.6,y-1.1,y+1.1,t-.15,t),boxm(p.x-1.6,p.x-1.45,y-1.1,y+1.1,lo-.4,t),boxm(p.x+1.45,p.x+1.6,y-1.1,y+1.1,lo-.4,t),boxm(p.x-2.5,p.x-1.45,y-1.1,y+1.1,zt(y)-.32,zt(y)+.32)^tl(77,TY+1,-.14),boxm(p.x+1.45,p.x+2.5,y-1.1,y+1.1,zt(y)-.32,zt(y)+.32)^tl(77,TY+1,-.14)])
    else:br_=boxm(p.x-1.0,p.x+1.0,y-1.1,y+1.1,lo,t)
    nuts.append(br_);thc.append(rod(p-V((0,0,3)),p+V((0,0,.5)),.2,14))
nuts=csg.paint(union(nuts)-union(thc),'steelblk')
print('   raw car',car.num_tri(),'nuts',nuts.num_tri(),'ring',ring.num_tri());TUN=union([csg.paint(car,'carpet')-hole(.02)-union(thc)-nuts,ring,nuts]).simplify(.01)
o=make('dash_tunnel',TUN,'carpet');lighter(o,.5);origin(o,V((r_.x,r_.y,zt(r_.y))))
# ------------------------------------------------ checks: solids that must not meet, and the way off
LV=union([lev[0],thr]);ov=lambda a,b:(a^b).volume()
print('CHECK overlap console/tunnel %.4f console/lever %.4f tunnel/lever %.4f'%(ov(CON,TUN),ov(CON,LV),ov(TUN,LV)),(CON^TUN).bounding_box())
print('CHECK surface: boot joint %.3f, switch joint %.3f, key hole %.3f, deck at x 0 y+18 %.2f, crown %.3f, at x 8.7 %.3f'%(ztop(0,b_.y)-b_.z,ztop(0,sw.y)-sw.z,ztop(KH_.x,KH_.y)-KH_.z,CON.bounding_box()[4],ztop(0,130)-ZR,ztop(8.7,130)-ZR))
print('CHECK knob top',tuple(round(v,2) for v in sk+kd*KH),'asked',tuple(KT))
end('console')
for o in bpy.data.objects:
    if o.name.startswith('dash_'):o.data.calc_loop_triangles();print('   tris',o.name,len(o.data.loop_triangles))
print('TRIS',sum(len(o.data.loop_triangles) for o in bpy.data.objects if o.name.startswith('dash_')))
