"""Footwell around the clutch pedal -> work/pd_floor.blend + work/pd_floor_joints.json
Firewall (cabin side), carpet, brake pedal, accelerator pedal, column support, dash wiring trunk. Shared numbers: model/place_pedals.json.
Drawings: brake pedal exploded and side view (38.35 px of the 3x side view = 1 cm, push rod pin = (677,400)), accelerator pedal and cable.
The bay booster sits lower than in the side view (rod -20 instead of about -15), so the pedal arm is shortened below its shoulder to keep the pedal height."""
from base import *
import csg as c
from csg import M,union,cut,rod,hull,paint,prism,rev,pipe,loft,ball,thread,X,Z
import manifold3d as m3
import pd_covers as PC
CY=c.Y;MY=WORK+'/pd_floor';os.makedirs(MY,exist_ok=True);PL=json.load(open(H+'/place_pedals.json'));A=np.array
CJ=json.load(open(WORK+'/pd_clutch_joints.json')) if os.path.exists(WORK+'/pd_clutch_joints.json') else {}
print('clutch joints',len(CJ))
def carpet_tex():
    from PIL import Image
    from scipy.ndimage import gaussian_filter as G
    r=np.random.default_rng(3);N=256;h=np.zeros((N,N))
    for s,k in((.9,1.),(1.8,1.3),(5,1.0)):
        q=G(r.standard_normal((N,N)),s,mode='wrap');h+=k*q/q.std()
    h/=h.std();dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.42;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.42;n=np.stack([-dx,dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1)[...,None]
    Image.fromarray(((n*.5+.5)*255+.5).astype('uint8')).save(MY+'/pd_carpet_n.png')
    f=r.standard_normal((N,N));b=np.clip(31+4.5*h+5*(f>1.9),8,70);Image.fromarray(np.stack([b,b*1.0,b*1.04],-1).astype('uint8')).save(MY+'/pd_carpet.png')
carpet_tex()
mat('pdcarpet',(32,32,34),.95,0,'../../work/pd_floor/pd_carpet_n',.9,tex=MY+'/pd_carpet.png',uvs=.13)
mat('pdpad',(188,190,193),.34,.92)
mat('pdwall',(66,65,70),.8,0,'cast',.1,uvs=.1)                           # matte: a glossy wall mirrors the hand lamp at the pedals
JT={}
def J(i,a,b,t,at,d,size,src='estimate',**k):
    JT['footwell.'+i]=dict(a=a,b=b,type=t,on='',at=[round(float(q),3) for q in at],dir=[round(float(q),4) for q in V([float(q) for q in d]).normalized()],size=size,src=src,**k)
def mk(n,g,mt,ori=None,ang=36,late=0,bev=0,L=0):
    o=c.make(n,g,mt,lib.col,MATS,ang)
    if L:finalize_len(o,L)
    if ori is not None:p=V([float(q) for q in ori]);o.data.transform(Matrix.Translation(-p));o.location=p
    if late:o['late']=late
    return o
def finalize_len(o,L):
    """split long edges so that the baked shading has somewhere to sit"""
    bm=bmesh.new();bm.from_mesh(o.data)
    for i in range(3):
        v=[q.co[i] for q in bm.verts];a,b=min(v),max(v);n=int((b-a)/L)
        for k in range(1,n):
            d=V([float(i==j) for j in range(3)]);x=a+(b-a)*k/n+.013
            fs=[f for f in bm.faces if min(q.co[i] for q in f.verts)<x-.02<max(q.co[i] for q in f.verts)-.04 and max(e.calc_length() for e in f.edges)>L*.8]
            bmesh.ops.bisect_plane(bm,geom=fs+list({e for f in fs for e in f.edges})+list({q for f in fs for q in f.verts}),dist=1e-3,plane_co=d*x,plane_no=d)
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
    bm.to_mesh(o.data);bm.free();me=o.data;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.set_sharp_from_angle(angle=math.radians(36))
def bslab(pts,h,p,d,up,bev=.06,seg=2):
    """flat outline (also concave) with rounded edges: pts along up, across; h along d"""
    o=poly('t',[(float(a),float(b)) for a,b in pts],h,'steel',bev,None,(0,0,0),seg);g=c.solid(o);bpy.data.objects.remove(o);return c.place(g,p,d,up)
yz=dict(d=(1,0,0),up=(0,1,0))                                        # prism(pts=(y,z), h along +x)
def side(pts,x0,x1,bev=0):return (bslab(pts,x1-x0,(x0,0,0),(1,0,0),(0,1,0),bev) if bev else prism(pts,x1-x0,(x0,0,0),(1,0,0),(0,1,0)))
def face(pts,y0,y1,bev=0):                                               # pts=(z,x), h along +y
    return (bslab if bev else prism)(pts,y1-y0,(0,y0,0),(0,1,0),(0,0,1),*([bev] if bev else []))
def rr(z0,z1,x0,x1,r,n=5):
    q=rrect(z1-z0,x1-x0,r,n);return [(a+(z0+z1)/2,b+(x0+x1)/2) for a,b in q]
def hexn(p,d,af,h,mt='zinc',r=0,wash=0):
    """hexagon nut with chamfers, bored for a thread of radius r"""
    p=A(p,float);d=A(d,float)/np.linalg.norm(d);R=af/2/math.cos(math.pi/6);q=lambda s:p+d*s
    g=rod(q(0),q(h),R,6)^rev([(0,0),(af*.485,0),(R*1.01,h*.16),(R*1.01,h*.84),(af*.485,h),(0,h)],p,d,30)
    if wash:g=union([g,rod(q(0),q(.12),wash,28)])
    if r:g=g-rod(q(-.1),q(h+.1),r,18)
    return paint(g,mt)
def hbolt(p,d,af,h,r,L,mt='zinc',wash=0):
    """bolt: head on p facing d, threaded shank of length L the other way"""
    p=A(p,float);d=A(d,float)/np.linalg.norm(d);return union([hexn(p,d,af,h,mt,0,wash),paint(rod(p+d*.05,p-d*L*.45,r,18),mt),thread(p-d*L*.4,p-d*L,r,.2,mt,10)])
def coil(ax0,d,r,w,turns,pitch,n=14,seg=8,a0=0,up=(0,0,1)):
    B=c.basis(d,up);k=int(turns*n);return [A(ax0,float)+B@A((r*math.cos(a0+2*math.pi*i/n),r*math.sin(a0+2*math.pi*i/n),pitch*i/n)) for i in range(k+1)]
def off(pl,d):
    """polyline (2D) moved d to its left"""
    P=[A(q,float) for q in pl];o=[]
    for i in range(len(P)):
        t0=P[i]-P[i-1] if i else P[1]-P[0];t1=P[i+1]-P[i] if i<len(P)-1 else t0;t0=t0/np.linalg.norm(t0);t1=t1/np.linalg.norm(t1)
        n0=A((-t0[1],t0[0]));n1=A((-t1[1],t1[0]));b=n0+n1;b/=np.linalg.norm(b);o.append(P[i]+b*d/(b@n0))
    return o
# ============================================================ places
YW0=PL['wall_y'];TH=.15;YW=YW0+TH;CS=PL['carpet_y'];CT=CS-YW;ZT=-3.2;YE=135.;ZF=PL['floor_z']-CT;ZC=PL['carpet_top_z'];ZB=PL['carpet_bend_z'];TD=A(PL['toe_dir'][1:]);TD=TD/np.linalg.norm(TD);TN=A((-TD[1],TD[0]))   # TN points into the cabin
XK=69.3;XL=-70.
CX,CZ=PL['clutch']['x'],PL['clutch']['rod_z'];BX,BZ=PL['brake']['booster_axis'];AXC,AZC=PL['accelerator']['cable'];LOCK=tuple(PL['lock_module_nut']['xz'])
# cabin side of the sheet in (y,z): wall, toe board, floor
q0=A((CS,ZB))-TN*CT
def on_toe(y=None,z=None):t=(y-q0[0])/TD[0] if y is not None else (z-q0[1])/TD[1];return q0+TD*t
SP=[A((YW,ZT)),on_toe(y=YW),on_toe(z=ZF),A((YE,ZF))]
# tunnel, cabin side in (x,z)
def bez(p0,p1,p2,p3,n):t=np.linspace(0,1,n+1)[:,None];return (1-t)**3*A(p0)+3*(1-t)**2*t*A(p1)+3*(1-t)*t*t*A(p2)+t**3*A(p3)
arc=[(.7+13.2*math.cos(math.radians(a)),-47.2+13.2*math.sin(math.radians(a))) for a in range(180,24,-11)]+[(.7+13.2*math.cos(math.radians(25)),-47.2+13.2*math.sin(math.radians(25)))]
p=arc[-1];TUN=[tuple(q) for q in arc]+[tuple(q) for q in bez(p,(p[0]+2.7,p[1]-5.8),(19.5,ZF),(26.5,ZF),12)[1:]]
STUDS=[(BX+s*3.9,BZ+t) for s in(-1,1) for t in(2.7,-2.7)]               # brake booster studs: heights from the side view, spread an estimate
CST=[]                                                                      # clutch bracket studs, from the clutch script
for k,j in CJ.items():
    if j.get('b')=='pedal_firewall' or j.get('a')=='pedal_firewall':
        s=j['size'] if isinstance(j['size'],(int,float)) else max(j['size']);CST.append((k,j['at'][0],j['at'][2],s,j['type']))
print('clutch at the wall',CST)
HARN_L=(65.6,-7.6);HARN_R=(-13.64,-7.6);HARN_F=(68.15,115.0)            # last one: grommet in the floor under the carpet
# ============================================================ firewall
def bead(x0,z0,x1,z1,w=.9,h=.32):
    """pressed bead: raised in the cabin, hollow from the front"""
    f=lambda r,y0,y1,r2:hull(CY(y0,y1,x0,z0,r,16,r2),CY(y0,y1,x1,z1,r,16,r2))
    return f(w,YW-.02,YW+h,w-h*1.1),f(w-.05,YW0-.1,YW+h-TH,w-h*1.1-.03)
def firewall():
    poly_=SP+[q for q in off(SP,-TH)][::-1]
    g=[prism(poly_,XK+TH-10,(10,0,0),(1,0,0),(0,1,0)),face(rr(-47,ZT,XL,14,.6),YW0,YW)]
    o2=off(TUN,-TH)                                                      # tunnel sheet (TUN runs left to right: its left side is up, the cabin)
    under=TUN+[(27,-60),(-13,-60)];deep=prism([(a,b) for a,b in o2]+[(26.5,-60),(-12.3,-60)],YE-YW0+20,(0,YW0-10,0),(0,1,0),(1,0,0)) if 0 else None
    xz=lambda pts,y0,y1:M.extrude(c.cs([(a,-b) for a,b in pts]),y1-y0).transform(A([[1,0,0,0],[0,0,1,y0],[0,-1,0,0]],float))
    inner=xz([tuple(q) for q in o2]+[(26.5,-60),(-12.35,-60)],YW0-5,YE+5);sheet=xz([tuple(q) for q in TUN]+[tuple(q) for q in o2[::-1]],YW0,YE)
    # the floor sheet must not be eaten where the tunnel runs out into it
    g=[cut(union(g),[inner-xz([(24.9,-70),(24.9,-49),(40,-49),(40,-70)],0,200)])]+[sheet]
    sh=cut(union(g),[hull(Z(-40,-25,0,91,5.2,24),Z(-40,-25,0,99,5.2,24))])                   # shift lever opening
    # nothing of the tunnel in front of the toe board
    kick=[(YW0,ZT),(75.4,ZT),(76.8,-4.6),(78.6,-24),(80.2,-32.5),(83,-37),(88,-39.6),(94,-40.2),(YE,-40.2),(YE,ZF-TH),(SP[2][0]-.1,ZF-TH),(YW0,SP[1][1]-.1)]
    k=side(kick,XK,XK+TH);ex=[k]
    ex.append(side([(75.4,ZT),(76.8,-4.6),(78.6,-24),(80.2,-32.5),(83,-37),(88,-39.6),(94,-40.2),(YE,-40.2),(YE,-39.9),(94,-39.9),(87.9,-39.3),(82.8,-36.8),(79.9,-32.4),(78.3,-24),(76.55,-4.75),(75.3,ZT-.15)][::-1],XK-1.1,XK+TH))   # folded edge of the door opening
    ex.append(cut(prism([(YW0,ZT),(YW+1.3,ZT),(YW+1.3,ZT-TH),(YW0,ZT-TH)],XK-XL,(XL,0,0),(1,0,0),(0,1,0)),[]))                          # flange under the cowl
    a_,c_=[],[]
    for b in((35.6,-9.2,42.6,-9.2),(16.5,-13.5,16.5,-23.5),(20,-13.5,20,-23.5),(-60,-13,-24,-13),(-60,-21,-24,-21),(-60,-29,-24,-29),(-60,-37,-24,-37)):
        u,v=bead(*b);a_.append(u);c_.append(v)
    sh=cut(union([sh]+ex+a_),c_)
    # openings
    h=[CY(50,60,CX,CZ,1.2,32),CY(50,60,BX,BZ,1.95,40),CY(50,60,AXC,AZC,.95,28),CY(50,60,*HARN_L,1.55,28),CY(50,60,*HARN_R,1.75,28)]
    h+=[CY(50,60,x,z,.43,16) for x,z in STUDS]
    for k_,x,z,s,t in CST:
        if math.hypot(x-CX,z-CZ)>1.3:h.append(CY(50,60,x,z,.42 if t=='face' else s/2+.03,20))
    h+=[CY(50,60,x,z,.36,14) for x,z in ((LOCK),*SUPB,*ACCB)]
    h+=[Z(ZF-1,ZF+1,*HARN_F,.9,28),X(XK-1,XK+1,62,-16,1.5,28),CY(50,60,-62,-18,1.0,24)]        # last two: wires of the wiring job
    for y,z in((64,-9),(71,-9),(66,-24)):h.append(X(XK-1,XK+1,y,z,.38,14))                                     # plugged service holes in the kick panel
    h+=[rod(p-n*1.6,p+n*.2,.32,14) for p,n in FRB]                                                           # foot rest bolts
    sh=cut(sh,h);ex=[]
    for p,n in FRB:ex.append(paint(cut(rod(p-n*(CT+TH-.03),p-n*(CT+TH+.45),.6,6),[rod(p-n*3,p,.32,14)]),'zinc'))         # weld nuts on the engine side
    for y,z in((64,-9),(71,-9),(66,-24)):ex.append(paint(rev([(0,-.16),(.4,-.16),(.4,0),(.6,.02),(.55,.12),(0,.16)],(XK,y,z),(-1,0,0),20),'rubber'))
    # nut for the lock module: raised boss, welded
    ex.append(paint(cut(rev([(0,0),(1.05,0),(.98,.06),(.8,.1),(.78,.45),(.72,.5),(0,.5)],(LOCK[0],YW-.01,LOCK[1]),(0,1,0),28),[CY(50,60,*LOCK,.31,16)]),'zinc'))
    # grommets
    def grom(x,z,R,r,mt='rubber'):return paint(rev([(r,-TH-.02),(R-.01,-TH-.02),(R-.01,.0),(R+.38,.0),(R+.42,.08),(R+.3,.24),(r+.26,.3),(r+.12,.56),(r+.02,.6),(r,.56)],(x,YW,z),(0,1,0),32),mt)
    ex+=[grom(*HARN_L,1.55,.78),grom(*HARN_R,1.75,1.03),paint(rev([(.7,-TH-.02),(.89,-TH-.02),(.89,0),(1.05,0),(1.05,.07),(.9,.14),(.78,.2),(.7,.2)],(*HARN_F,ZF),(0,0,1),28),'rubber')]
    # welded nuts: accelerator bracket studs come out of the wall
    for x,z in ACCB:ex+=[paint(CY(YW0,YW-.005,x,z,.36,14),'zinc'),thread((x,YW,z),(x,YW+1.45,z),.3,.15,'zinc',10)]
    for x,z in SUPB:ex.append(paint(cut(rod((x,YW0-.02,z),(x,YW0+.04,z),.6,6),[CY(50,60,x,z,.36,14)]),'zinc'))
    # seam sealer in the corners
    s=lambda ps,r=.17:paint(pipe(ps,r,7,3,raw=True),'grey')
    e=.05;ex+=[s([(XK-e,YW+e,ZT-.3),(XK-e,YW+e,SP[1][1]),(XK-e,SP[2][0],ZF+e),(XK-e,YE-.05,ZF+e)]),s([(XK-.05,SP[1][0]+.02,SP[1][1]),(12.5,SP[1][0]+.02,SP[1][1])],.12)]
    g=union([paint(sh,'pdwall')]+ex);return g

SUPB=[(23.6,-13.9),(23.6,-19.3)]                                        # column support foot
ACCB=[(30.3,-15.6),(34.5,-19.6)]                                        # accelerator bracket
# ============================================================ carpet
def carpet():
    from skimage.measure import marching_cubes
    st=.42;lo=A((9.,56.,-52.));hi=A((71.,137.,-24.));n=np.ceil((hi-lo)/st).astype(int)+1;ax=[lo[i]+st*np.arange(n[i]) for i in range(3)]
    q2=np.stack(np.meshgrid(ax[0],ax[2],indexing='ij'),-1).reshape(-1,2)
    tun=c.poly2(q2,A(TUN+[(26.5,-70),(-12.5,-70)])).reshape(n[0],1,n[2]).astype('f')
    x=ax[0][:,None,None];y=ax[1][None,:,None];z=ax[2][None,None,:]
    dw=y-YW;dt=(y-q0[0])*TN[0]+(z-q0[1])*TN[1];df=z-ZF;dk=XK-x
    a=c.smin(c.smin(dw,dt,1.0),df,1.0)
    a=c.smin(np.broadcast_to(a,(1,n[1],n[2])),np.broadcast_to(dk,(n[0],n[1],n[2])),5.8)          # wide corner on the left: the wiring runs under it
    a=c.smin(a,np.broadcast_to(tun,a.shape),1.2).astype('d')
    def iso(t):                                                             # everything on the cabin side of the surface
        f=t-a
        for k in range(3):
            for e in(0,-1):i=[slice(None)]*3;i[k]=e;f[tuple(i)]=np.maximum(f[tuple(i)],.01)
        f[np.abs(f)<1e-5]=1e-5;v,t_,_,_=marching_cubes(f,0,spacing=(st,)*3);v=v+lo
        if (np.cross(v[t_[:,1]],v[t_[:,2]])*v[t_[:,0]]).sum()<0:t_=t_[:,::-1]
        me=m3.Mesh64(v.astype('d'),t_.astype('uint64'));me.merge();g=M(me);assert not g.is_empty(),g.status();return max(g.decompose(),key=lambda s:s.volume()).simplify(.1)
    g=iso(.045)-iso(CT)
    keep=side([(56,ZC),(CS+.3,ZC),(60.4,-30.5),(63.5,-37.2),(67.5,-40.6),(73,-42.2),(80,-43),(YE-.4,-43),(YE-.4,-53),(56,-53)],10,71)
    g=g^keep;g=max(g.decompose(),key=lambda s:s.volume())
    g=cut(g,[rod(p-n*1.2,p+n*.6,.42,12) for p,n in FRB])
    return paint(g,'pdcarpet')
# ============================================================ brake pedal
PV=A((67.67,BZ+6.65));PIN=A((67.15,BZ))                              # pivot and clevis pin (y,z)
def bp(px,py):                                                              # side view pixels -> (y,z), arm shortened below the shoulder
    return (PIN[0]+(px-677)/38.35,PIN[1]-(py-400)/38.35+5.25*(lambda t:t*t*(3-2*t))(min(1,max(0,(py-540)/600))))
PX=PL['brake']['pad_x'];PM=A((CS+17.6,PL['clutch']['pad_mid_rest'][1]));PTL=A((.478,-.878));PNL=A((.878,.478));PR=13.
def curved(g,R=PR,mid=PM,t=PTL,n=PNL,x0=PX,L=.8):
    """flat piece (x across, y along the pad downwards, z out) laid round the pad's curve"""
    C_=mid-n*R
    def f(v):
        v=np.asarray(v);a=v[:,1]/R;r=R+v[:,2];u=C_+(np.outer(r*np.cos(a),n)+np.outer(r*np.sin(a),t));return np.c_[v[:,0]+x0,u]
    return g.refine_to_length(L).warp_batch(f)
def flat(w,h,r,t,z0,bev=.05,n=6,seg=2):
    o=poly('t',[(float(a),float(b)) for a,b in rrect(w,h,r,n)],t,'steel',bev,None,(0,0,z0),seg);g=c.solid(o);bpy.data.objects.remove(o);return g
BD=A((0,.991,.134));BD=BD/np.linalg.norm(BD);ST=A((BX+.1,70.36,BZ-.26))    # brake switch axis, and where it meets the stopper tab
swp=lambda s:ST+BD*s
PSC=[(-1.62,-2.7),(1.62,2.7)]                                              # studs on the back of the pad cover (x, along)
def brake():
    fr=[(622,145),(622,320),(625,535),(630,552),(638,562),(634,600),(632,640),(640,700),(655,765),(682,835),(706,885),(735,935),(764,995),(795,1050),(840,1120),(880,1175),(925,1232),(960,1240),(1025,1240)]
    bk=[(775,145),(775,270),(783,400),(787,500),(787,535),(780,548),(762,556),(756,575),(752,640),(757,690),(765,740),(787,835),(820,935),(850,1000),(880,1050),(920,1100),(975,1150)]
    arm=bslab([bp(*q) for q in fr]+[bp(*q) for q in bk[::-1]]+[(PV[0]+1.99*math.cos(a),PV[1]+1.99*math.sin(a)) for a in np.linspace(.12,math.pi-.12,14)],.76,(BX-.38,0,0),(1,0,0),(0,1,0),.09)
    sm_=lambda t:t*t*(3-2*t)
    def f(v):v=np.array(v);v[:,0]+=(PX-BX)*sm_(np.clip((-24.2-v[:,2])/7.2,0,1));return v
    arm=arm.refine_to_length(1.1).warp_batch(f)
    g=[arm]
    tube_=X(BX-2.3,BX+2.3,*PV,1.12,40);fil=[rev([(1.05,.3),(1.5,.38),(1.3,.5),(1.12,.7),(1.05,.7)],(BX,*PV),(s,0,0),36) for s in(-1,1)]
    st=curved(flat(4.9,7.4,.9,.26,-.78))                                     # pad plate behind the aluminum pad
    trim=curved(M.cube((14,9,8),True).translate((0,1.45,4-.64)).refine_to_length(.7))      # the arm stops in the plate
    g=[cut(union([arm]),[trim]),tube_,st]+fil
    w=[bp(858,1075),bp(930,1190)]                                                                 # weld between arm and plate
    # tab for the stopper: wraps the outboard face, bent round the rear edge
    B=c.basis(BD,(0,0,1));t0=[(-.95,-.95),(-.95,.75),(.95,.75),(.95,-.95)]
    g.append(bslab([(a,b) for a,b in rrect(1.9,2.0,.3,4)],.26,swp(-.26)+A((.05,0,0)),BD,(0,0,1),.05))
    g.append(hull(bslab(rrect(1.9,.26,.06,2),.2,swp(-.26)+A((.92,0,0)),-BD,(0,0,1),0.0),rod((BX+.5,69.0,ST[2]+.6),(BX+.76,69.0,ST[2]+.6),.35,12),rod((BX+.5,69.0,ST[2]-.6),(BX+.76,69.0,ST[2]-.6),.35,12)))
    g=cut(union(g),[X(BX-10,BX+10,*PV,.93,36),X(BX-1,BX+1,*PIN,.42,24),X(BX-1,BX+1,*bp(757,314),.24,16),rod(swp(-1.2),swp(.4),.2,14)]+[curved(M.cylinder(2,.29,.29,16).translate((a,b,-1.8))) for a,b in PSC])
    return paint(g,'metalblk')
BSL=[(v,x,1.75) for v in(1.4,-1.4,-3.3) for x in(-1.3,1.3)]                  # slots of the brake cover: as in the scan; the lower part (emblem) and the band at 0 (lettering) stay plain
def brake_pad():
    """aluminum cover with rubber inserts as on the car, a little wider than the clutch's. Two studs on its back go through the pad plate"""
    al,ru=PC.cover(lambda g:curved(g,L=9),lambda v:0.,lambda v:2.7,-4.7,4.7,BSL,r=.85);z=-PC.RUB-PC.TA
    ru=cut(ru,[curved(M.cylinder(1,.45,.45,20).translate((u,v,z-.87)),L=9) for u,v in PSC])
    st=[curved(paint(union([M.cylinder(.1,.44,.44,20).translate((u,v,z+.155)),M.cylinder(.8,.25,.25,14).translate((u,v,z-.62)),M.cylinder(.5,.215,.25,14).translate((u,v,z-1.1))]),'zinc'),L=5) for u,v in PSC]
    return union([paint(al,'pdpad'),paint(ru,'tapeblk')]+st)
def round_normals(o,mid=None,n_=None,R=None,x=None,k0=.985):
    """exact normals on the curved faces of a cover: long thin faces would shade unevenly"""
    mid=PM if mid is None else mid;n_=PNL if n_ is None else n_;R=R or PR
    me=o.data;L=A(o.location);C_=A((0,*(mid-n_*R)))-L;n=[tuple(q.vector) for q in me.corner_normals]
    for f in me.polygons:
        q=[A(me.vertices[me.loops[l].vertex_index].co)-C_ for l in f.loop_indices];h=[math.hypot(v[1],v[2]) for v in q]
        if min(h)<R-.6 or max(h)>R+.05 or max(h)-min(h)>.03:continue
        top=max(h)-min(h)<.004 and any(abs(h[0]-R+e)<.004 for e in(PC.RUB,.005))
        for l,d in zip(f.loop_indices,q):
            d=A((0,d[1],d[2]));d/=np.linalg.norm(d);k=float(A(f.normal)@d)
            if top or abs(k)>k0:n[l]=tuple(d if top else d*np.sign(k))
    me.normals_split_custom_set(n);return o
BW=2.75;BT=.23
def b_top(y):return np.interp(y,[59.3,61,63.8,64.35,66,80.4],[-15.4,-14.6,-12.7,-12.05,-11.88,-11.55])+BZ+20
def b_bot(y):return np.interp(y,[59.3,60.4,61.6,62.8,65.9,71.9,78.4,80.4],[-23.3,-22.5,-21.2,-19.9,-18.4,-16.1,-13.95,-13.6])+BZ+20
def b_w(y):return np.interp(y,[59.3,60.3,62.5,80.4],[2.95,2.8,BW,BW])
def brake_bracket():
    ys=[59.2,59.6,60.4,61,61.6,62.2,62.8,63.8,64.05,64.35,66,69,71.9,75,78.4,80.4]
    def ring(y,d,ext=0,dz=0):
        w=b_w(y)-d;t=b_top(y)-d;b=b_bot(y)-dz;r=max(.08,.5-d);a=np.linspace(0,math.pi/2,5);P=[(-w,b)]+[(-w+r-r*math.cos(q),t-r+r*math.sin(q)) for q in a]+[(w-r+r*math.sin(q),t-r+r*math.cos(q)) for q in a]+[(w,b)]
        return [(BX+u,y,v) for u,v in P]
    outer=loft([ring(y,0) for y in ys]);inner=loft([ring(y,BT,0,3) for y in [58]+ys+[81.5]])
    em=loft([ring(y,-.13) for y in ys])^union([hull(*[X(BX-10,BX+10,y,z+BZ+20,.35,16) for y,z in((61.6,-16.1),(64.3,-14.6),(65.0,-15.6),(61.9,-18.4))]),hull(X(BX,BX+10,69.8,-13.7+BZ+20,.3,14),X(BX,BX+10,77.6,-12.9+BZ+20,.3,14))])
    em=em^union([M.cube((20,40,2.9)).translate((40,50,b_top(66)-.75-2.9+BZ*0))]) if 0 else em
    ch=cut(union([outer,em]),[inner])
    g=[ch]
    for s in(-1,1):                                                              # bottom edges turned outwards
        r=[]
        for y in ys[6:]:
            w=b_w(y);b=b_bot(y);e=.85*min(1,(y-62.6)/1.4)
            r.append([(BX+s*(w-BT),y,b),(BX+s*(w+e),y,b),(BX+s*(w+e),y,b+BT),(BX+s*(w-BT),y,b+BT)])
        g.append(loft(r))
    g.append(face(rr(BZ-5.3,BZ+4.75,BX-5.1,BX+5.1,1.2,6),59.1,59.36,.05))      # base plate
    g.append(bslab([(b_top(80)-.1,-1.75),(b_top(80)-1.95,-1.6),(b_top(80)-1.95,1.6),(b_top(80)-.1,1.75)],BT,(BX,80.4-BT,0),(0,1,0),(0,0,1),.04))   # rear end turned down
    g+=[cut(rev([(0,0),(.86,0),(.86,1.5),(.8,1.57),(0,1.57)],(x,YW,z),(0,1,0),28),[CY(50,60,x,z,.42,18)]) for x,z in STUDS]          # collars that stand on the wall
    # tab for the brake switch, welded to the outboard wall
    s0=1.15;P=[(-1.45,-1.1),(1.05,-1.1),(1.45,-.7),(1.45,2.4),(2.38,3.1),(2.38,6.4),(-.7,6.4),(-.9,2.6),(-1.45,1.9)]
    tab=bslab([(z,x) for x,z in P][::-1],.24,swp(s0)+A((-.1,0,0)),BD,(0,0,1),.05)
    B=c.basis(BD,(0,0,1));wing=hull(rod(swp(s0)+A((1.2,0,-.4)),swp(s0)+A((1.4,0,-.4)),.2,10),rod(swp(s0)+A((1.2,0,2.6)),swp(s0)+A((1.4,0,2.6)),.2,10),rod(swp(s0-1.0)+A((1.2,0,2.4)),swp(s0-1.0)+A((1.4,0,2.4)),.2,10))
    g+=[tab,wing]
    zt=b_top(70)
    cu=[CY(50,59.5,BX,BZ,1.95,40),X(BX-10,BX+10,*PV,.53,24)]+[CY(50,60,x,z,.45,18) for x,z in STUDS]
    cu+=[Z(zt-1,zt+2,BX-1.0,64.95,.3,18),hull(*[Z(zt-1,zt+2,BX+a,b,.35,14) for a,b in((-.75,66.25),(.75,66.25),(-.75,69.5),(.75,69.5))]),
         hull(*[Z(zt-1,zt+2,BX+a,b,.35,14) for a,b in((-.95,71.8),(.95,71.8),(-.95,75.6),(.95,75.6))]),hull(*[Z(zt-1,zt+2,BX+a,b,.3,14) for a,b in((.1,75),(.95,75),(.1,77.4),(.95,77.4))])]
    cu+=[hull(*[Z(b_top(62)-2.4,b_top(66)+2,BX+a,b,.4,14) for a,b in((-1.3,60.5),(1.3,60.5),(-1.3,62.9),(1.3,62.9))]),rod(swp(s0-1),swp(s0+1),.62,24),Z(zt-1,zt+2,SPX,SPE[1]-.35,.22,14)]
    cu+=[rod((BX-5,y,z),(BX-2,y,z),.33,16) for y,z in SUPJ];g+=[X(BX-BW+BT-.01,BX-BW+BT+.28,y,z,.6,6) for y,z in SUPJ]
    return paint(cut(union(g),cu),'metalblk')
SPX=BX-1.5;SPE=A((SPX,78.3,b_top(78)-.12));SPA=A((SPX,*bp(757,314)))   # return spring, upper rear end and pedal end
SUPJ=[(71.0,-14.35+BZ+20),(74.6,-13.9+BZ+20)]                             # bolts of the column support in the inboard wall
def brake_hw():
    g=[];z='zinc'
    # booster: rear nose with boot, four studs with nuts
    g.append(paint(rev([(0,0),(1.85,0),(1.85,1.3),(1.72,1.5),(1.3,1.55),(1.3,1.7),(1.42,1.85),(1.2,2.1),(1.34,2.4),(1.12,2.7),(1.26,3.0),(1.04,3.3),(1.16,3.6),(.9,3.95),(.62,4.6),(.55,5.0),(0,5.0)],(BX,YW0,BZ),(0,1,0),40),'rubber'))
    g.append(paint(rev([(0,0),(1.88,0),(1.88,1.25),(1.8,1.33),(0,1.33)],(BX,YW0,BZ),(0,1,0),40),'metalblk'))
    for x,y in STUDS:g+=[paint(CY(YW0,60.2,x,y,.4,16),z),thread((x,60.1,y),(x,61.0,y),.4,.16,z,10),hexn((x,59.36,y),(0,1,0),1.2,.72,z,0,.86)]
    # push rod, locknut, clevis
    r=lambda a,b,q,n=20:CY(a,b,BX,BZ,q,n)
    g+=[paint(r(YW0+4.8,63.6,.42),z),thread((BX,63.5,BZ),(BX,65.52,BZ),.42,.16,z,12),hexn((BX,64.35,BZ),(0,1,0),1.4,.6,z)]
    fk=union([hull(r(64.98,65.2,.78,24),r(65.3,65.55,.82,24))]+[hull(X(BX+a,BX+b,*PIN,.84,30),X(BX+a,BX+b,65.6,BZ,.84,24)) for a,b in((-.8,-.47),(.47,.8))]+[hull(X(BX-.8,BX+.8,65.3,BZ+.5,.18,12),X(BX-.8,BX+.8,65.3,BZ-.5,.18,12))])
    g.append(paint(cut(fk,[r(64,64.99,.43,16),X(BX-2,BX+2,*PIN,.41,24)]),z))
    g+=[paint(union([X(BX-1.02,BX+1.45,*PIN,.4,24),rev([(0,0),(.68,0),(.75,.07),(.75,.2),(.66,.27),(0,.27)],(BX-.82,*PIN),(-1,0,0),28)])-X(BX+1.05,BX+1.25,PIN[0],PIN[1],.1,8),'steel')]
    # spring clip through the pin
    xc=BX+1.14;y,zz=PIN;g.append(paint(pipe([(xc,y-.02,zz+1.15),(xc,y,zz+.6),(xc,y,zz-.8)],.07,7,3),'steel'));g.append(paint(pipe([(xc,y-.02,zz+1.13),(xc,y+.24,zz+1.4),(xc,y+.52,zz+1.1),(xc,y+.42,zz+.62),(xc,y+.5,zz+.1),(xc,y+.4,zz-.35),(xc,y+.62,zz-.85)],.07,7,4),'steel'))
    # pivot: bolt, guide pipe, bushings, washer, nut
    a,b=BX-BW+BT,BX+BW-BT;p=lambda x:(x,*PV)
    g+=[paint(cut(X(a,b,*PV,.71,30),[X(a-1,b+1,*PV,.51,20)]),'steel'),hexn(p(BX+BW),(1,0,0),1.7,.75,z,0,1.05),paint(X(a-1.55,b+.3,*PV,.5,20),z),thread(p(a-1.0),p(a-1.75),.5,.15,z)]
    g+=[paint(rod(p(BX-BW),p(BX-BW-.24),.92,26),'steel'),hexn(p(BX-BW-.24),(-1,0,0),1.7,.95,z)]
    for s in(-1,1):g.append(paint(cut(rev([(.72,-1.9),(.92,-1.9),(.92,.0),(1.1,.0),(1.13,.04),(1.13,.13),(1.08,.19),(.72,.19)],(BX+s*2.3,*PV),(s,0,0),32),[]),'white'))
    # return spring
    d=SPE-SPA;L=np.linalg.norm(d);d/=L;w=.095;R=.42;n0,n1=1.5,L-1.4;tn=17
    cl=coil(SPA+d*n0,d,R,w,tn,(n1-n0)/tn,12);hk=[A((BX+.48,SPA[1],SPA[2]))+d*.14,A((BX+.1,SPA[1],SPA[2]))+d*.14,A((BX-.55,SPA[1]+.0,SPA[2]))+d*.14,SPA+d*.35+A((.35,0,0)),SPA+d*1.0]
    e=cl[-1];up=[e+d*.3,SPE-d*.55,A((SPX,SPE[1]-.55,SPE[2]+.05)),A((SPX,SPE[1]-.42,SPE[2]+.32)),A((SPX,SPE[1]-.15,SPE[2]+.36)),A((SPX,SPE[1]+.12,SPE[2]+.36))]
    g.append(paint(pipe(hk+[c_ for c_ in cl[::1]]+up,w,5,1),'steel'))
    # stopper pressed into the pedal tab
    g.append(paint(rev([(0,-.75),(.12,-.7),(.26,-.42),(.19,-.3),(.19,0),(.74,.0),(.8,.07),(.8,.36),(.72,.45),(0,.47)],swp(0),BD,28),'white'))
    # nuts of the pad cover
    for u,v in PSC:g.append(curved(paint(union([M.cylinder(.42,.46,.46,6),M.cylinder(.1,.58,.58,20).translate((0,0,.33))])-M.cylinder(3,.258,.258,14).translate((0,0,-1)),z).translate((u,v,-1.225)),L=5))
    return union(g)
def brake_switch():
    g=[paint(union([rod(swp(.47),swp(1.0),.3,16)]),'white'),thread(swp(.85),swp(3.1),.6,.15,'plastic',18),hexn(swp(1.15+.24),BD,1.7,.6,'zinc')]
    b=lambda s0,s1,w,h,bev,mt,dz=0:paint(bslab(rrect(h,w,.12,3),s1-s0,swp(s0)+A((0,0,dz)),BD,(0,0,1),bev),mt)
    g+=[b(2.95,5.2,1.9,2.7,.1,'plastic'),b(5.1,6.3,1.5,1.7,.06,'plastic'),b(5.55,7.35,1.9,2.1,.1,'connector'),b(7.25,7.75,1.2,1.2,.1,'connector')]
    g.append(paint(bslab([(-.5,-.35),(-.5,.35),(.5,.35),(.5,-.35)],.16,swp(6.3)+A((0,0,1.0)),(0,0,1),(0,1,0),.04),'connector'))
    return union(g)
SWEND=lambda:swp(7.75)
# ============================================================ column support
CA=A((0,.921,.391));CA=CA/np.linalg.norm(CA);CU=A((0,-CA[2],CA[1]));C0=A((0,82.8,-21.0));CB=(26.8,35.2)      # bolts of the steering column in its final place
def cp(x,u,a=0):return A((x,0,0))+C0+CU*u+CA*a
def col_support():
    """cross plate square to the column bolts, 25 cm behind the wall: carried on the right by a deep channel from the firewall, on the left by an angle on the side of the brake bracket"""
    CS_=m3.CrossSection;circ=lambda x,u,r,n=32:CS_.circle(r,n).translate((x,u));hl=lambda *q:CS_.batch_hull(list(q))
    box=lambda x0,x1,u0,u1:CS_([[(x0,u0),(x1,u0),(x1,u1),(x0,u1)]])
    o=hl(circ(26.8,0,1.12),circ(26.6,6.2,1.5))+hl(circ(35.2,0,1.12),circ(35.4,6.2,1.5))                       # two legs
    o=o+hl(circ(24.75,4.5,1.0),circ(24.75,8.1,1.0),circ(35.6,5.7,1.2),circ(35.6,8.3,1.2))+hl(circ(35.4,5.9,1.3),circ(35.4,8.2,1.3),circ(37.3,8.05,1.35),circ(37.3,8.75,1.35))
    o=o+hl(circ(37.2,8.05,1.35),circ(37.2,8.75,1.35),circ(BX-BW-.35,8.0,.12),circ(BX-BW-.35,9.4,.12))
    o=o-hl(circ(31,2,2.95,48),circ(31,-3,2.95,48))
    o=o-box(BX-BW-1.2,BX,4,8.42)                                                     # clear of the turned-out edge of the brake bracket
    HO=((24.95,6.35,.62),);ho=circ(*HO[0])
    def ex(cs_,a0,a1):                                                          # cross section (x,u) -> solid between a0 and a1
        g=cs_.extrude(a1-a0);R=np.c_[A((1,0,0)),CU,CA]
        if np.linalg.det(R)<0:R=np.c_[A((1,0,0)),CU,-CA];return g.transform(np.c_[R,C0+CA*(a1-.012)])
        return g.transform(np.c_[R,C0+CA*(a0-.012)])
    rim=(o-o.offset(-.26,m3.JoinType.Round,2,16))^(box(20,BX-BW-.95,3.2,14)+box(20,26.4,1.15,4)+box(35.6,40,1.15,4))    # folded forward all round, also down the outer sides of the legs
    g=[ex(o-ho-circ(26.8,0,.37,18)-circ(35.2,0,.37,18),-.28,0),ex(rim,-2.1,-.1)]
    g+=[ex((circ(x,u,r_+.26)-circ(x,u,r_)),-.55,-.1) for x,u,r_ in HO]
    g.append(ex(hl(circ(28.6,7.0,.42),circ(33.6,7.05,.42)),-.40,-.1))                                       # pressed bead over the column
    dent=ex(hl(circ(28.6,7.0,.27),circ(33.6,7.05,.27)),-.24,.1)
    # angle on the brake bracket: upright leaf against its wall, top leaf turned towards the column
    xw=BX-BW;k=BZ+20;top=[(70.5,-12.55),(74,-12.35),(79.0,-12.2)]
    leaf=[(69.6,-15.3),(69.75,-13.2),(70.5,-12.55),(74,-12.35),(79.0,-12.2),(79.54,-13.38),(75.4,-14.48),(71.5,-15.62),(70.1,-15.75)]
    fl=side([(y,z+k) for y,z in leaf],xw-.26,xw,.05)
    ov=[(y,z+k) for y,z in top]+[(y,z-.26+k) for y,z in top[::-1]];leaf2=side(ov,xw-1.7,xw-.02,.04)
    leaf2=cut(leaf2,[prism([(xw-1.0,69),(xw-3,69),(xw-3,72.2)],8,(0,0,-16+k),(0,0,1),(1,0,0))])                  # corner cut off
    ribs=[X(xw-.40,xw-.2,y,z,.28,14) for y,z in ()]
    g+=[fl,leaf2]+ribs
    # channel from the wall: web upright, both edges folded outboard, deepest in the middle, leans outboard from the foot to the plate
    web=[(YW+.02,-15.05),(59.4,-14.9),(63.6,-12.95),(79.55,-12.95),(81.2,-17.05),(72.5,-18.85),(64.2,-19.25),(59.4,-18.15),(YW+.02,-18.15)]
    we=[(56,-15.05),(59.4,-14.9),(63.6,-12.95),(83,-12.95),(84,-16.5),(72.5,-18.85),(64.2,-19.25),(59.4,-18.15),(56,-18.15)]
    c_o=side(web,0,1.75,.05);c_i=side(off(we+[we[0]],.25)[:-1] if 0 else [tuple(q) for q in np.array(m3.CrossSection([we[::-1]]).offset(-.25,m3.JoinType.Miter).to_polygons()[0])],.25,3)
    ch=cut(c_o,[c_i]+[X(-1,1,y,z,r_,24) for y,z,r_ in((63.6,-16.05,1.15),(68.4,-15.95,1.35),(73.3,-15.75,1.25))])
    ch=union([ch]+[cut(X(.2,.5,y,z,r_+.25,24),[X(0,1,y,z,r_,24)]) for y,z,r_ in((63.6,-16.05,1.15),(68.4,-15.95,1.35),(73.3,-15.75,1.25))])
    lean=lambda y:23.2+(y-YW)*.034
    def sh_(v):v=np.array(v);v[:,0]+=lean(v[:,1]);return v
    ch=ch.refine_to_length(6).warp_batch(sh_);ch=ch-ex(box(10,60,-20,20),-.02,8)
    g+=[ch,face(rr(-20.6,-12.6,22.5,24.75,.7),YW,YW+.26,.05)]
    # weld seams: channel to foot, channel to cross plate, angle to cross plate
    def seam(a,b,r_=.13):return hull(ball(a,r_,8),ball(b,r_,8))
    e=lambda u,x,a=-.28:tuple(cp(x,u,a))
    x0=lean(80.2);g+=[seam((lean(YW)+.0,YW+.27,-15.4),(lean(YW)+.0,YW+.27,-17.8)),seam((lean(YW)+.27,YW+.27,-15.4),(lean(YW)+.27,YW+.27,-17.8)),seam(e(4.7,x0+.26),e(7.7,x0+.26))]
    g.append(seam(e(8.6,xw-.27),e(9.2,xw-.27),.11))
    g=[cut(union(g),[X(xw-1,xw+1,y,z,.33,16) for y,z in SUPJ]+[X(xw,xw+4,72,-14+k,14,8),dent]+[CY(50,60,x,z,.34,16) for x,z in SUPB])]
    o=[paint(g[0],'metalblk')]
    for x in CB:o.append(paint(cut(union([rod(cp(x,0,-.28),cp(x,0,-.98),.86,6)])^rev([(0,.0),(.76,0),(.87,.1),(.87,.6),(.74,.7),(0,.7)],cp(x,0,-.28),-CA,30),[rod(cp(x,0,1),cp(x,0,-3),.365,18)]),'zinc'))
    for x,z in SUPB:o.append(hbolt((x,YW+.26,z),(0,1,0),1.2,.6,.32,.55,'zinc',.82))
    for y,z in SUPJ:o.append(hbolt((xw-.26,y,z),(-1,0,0),1.2,.6,.32,.82,'zinc',.8))
    return union(o)
# ============================================================ accelerator
AP=A((63.0,-20.0));LX=AXC;AWX=PL['accelerator']['pad_x'];APM=A((71.25,-35.75));at_=A((.42,-.9075));an_=A((.9075,.42));AR=34.
def acurved(g,L=.8):return curved(g,AR,APM,at_,an_,AWX,L)
ACV=lambda v:(lambda t:0 if t<=0 else .60*t*t/(t+2.2))(1.6-v)                    # middle line of the pad: straight below, bent outboard in its upper part
AHW=lambda v:float(np.interp(v,[-8.2,-3,1.2,7.6],[1.95,2.2,2.32,2.08]))
ASL=[(6.8,.55,2.1),(4.85,.6,2.1),(4.85,-1.3,.55),(3.1,.68,2.05),(3.1,-1.35,.85),(1.3,.8,1.85),(1.3,-1.3,1.15)]+[q for v in(-.6,-2.55,-4.5,-6.6) for q in((v,.98,1.5),(v,-1.0,1.4))]
ASCS=[(5.82,.95),(-5.55,1.0)]                                                   # both screws seen in the photos
def accel():
    p=lambda v,off,h:A(tuple(acurved(M.cube((.02,.02,.02),True).translate((*PC.at(ACV,v,off)[:2],h)),L=9).bounding_box()[i] for i in range(3)))+.01
    lv=[(LX,62.62,AZC-1.0),(LX,62.62,-14.2),(LX,62.8,-16.6),(LX,63.0,-20),(LX+.05,63.9,-23.6),(28.2,64.9,-26.6),(28.9,65.9,-29.2),tuple(p(-3.2,0,-1.9)),tuple(p(-1.6,0,-1.28)),tuple(p(.2,0,-1.14)),tuple(p(2.6,0,-1.14))]
    g=[pipe(lv,lambda t:.42,14,5)]
    eye=cut(union([hull(CY(62.45,62.79,LX,AZC,.72,24),CY(62.4,62.84,LX,AZC-1.9,.34,16))]),[CY(60,65,LX,AZC,.17,16),CY(62.69,65,LX,AZC,.4,20)])
    g.append(eye)
    g.append(union([X(LX,34.15,*AP,.4,20),X(LX-.55,LX,*AP,.36,20),X(LX,LX+1.5,62.86,-17.2,.27,16),X(LX-.5,LX,62.86,-17.2,.24,16)])-union([rev([(.3,33.72),(.6,33.72),(.6,33.84),(.3,33.84)],(0,*AP),(1,0,0),20)]))
    # pressed plate behind the cover, end of the lever welded to it; the cover hooks round its upper end and is screwed on near the lower end
    z=-PC.RUB-PC.TA;XY=[PC.at(ACV,*q)[:2] for q in ASCS];bp=PC.P.slab(PC.outline(ACV,lambda v:AHW(v)-.30,-7.5,7.0,.6),.24,b=.05).translate((0,0,z-.24))
    bp=cut(bp,[M.cylinder(3,.21,.21,16).translate((*q,z-2)) for q in XY])
    g+=[acurved(bp)]+[acurved(cut(M.cylinder(.34,.42,.42,6).translate((*q,z-.56)),[M.cylinder(3,.2,.2,16).translate((*q,z-2))])) for q in XY]
    for s_ in(-1,1):
        q=[p(v,s_*.44,z-.24-.01) for v in np.linspace(-1.2,2.6,8)];g.append(pipe(q,lambda t:.15*(1 if .06<t<.94 else .6),8,3,raw=True))
    o=[paint(union(g),'metalblk')]
    al,ru=PC.cover(lambda g:acurved(g,9),ACV,AHW,-8.2,7.6,ASL,r=.7,holes=[(*q,.27) for q in ASCS])
    tb=[]
    for v,s_ in((-5.55,1),(-5.55,-1)):                                             # folded tabs of the cover, round the edge of the plate
        x1,y1,a_=PC.at(ACV,v,s_*(AHW(v)-.085));x2,y2,_=PC.at(ACV,v,s_*(AHW(v)-.42))
        r_=lambda w,h,l,x,y,zc:M.cube((w,l,h),True).rotate((0,0,-math.degrees(a_))).translate((x,y,zc))
        tb+=[r_(.15,.75,1.5,x1,y1,z-.02),r_(.82,.15,1.5,x2,y2,z-.24-.085)]
    o+=[paint(union([al]+[acurved(q,.7) for q in tb]),'pdpad'),paint(ru,'tapeblk')]
    o+=[acurved(PC.screw(*q,1.05),9) for q in XY]
    return union(o)
def accel_bracket():
    g=[]
    base=[(-14.55,29.4),(-14.55,31.0),(-17.2,31.9),(-18.4,35.2),(-18.9,35.45),(-20.4,35.45),(-20.7,35.2),(-22.4,33.8),(-22.6,33.4),(-22.6,29.9),(-22.3,29.4)]
    g.append(bslab(base,.24,(0,YW,0),(0,1,0),(0,0,1),.05))
    x0,x1=29.2,33.4;W=.24
    sideP=[(YW+.1,-17.9),(63.2,-18.6),(64.0,-19.2),(64.2,-20.1),(63.9,-20.9),(63.2,-21.3),(61.2,-21.9),(YW+.1,-22.5)]
    inn=[(YW+.1,-17.9),(63.2,-18.6),(64.0,-19.2),(64.2,-20.1),(63.9,-20.9),(63.2,-21.25),(61.7,-21.6),(61.45,-24.1),(60.5,-24.1),(YW+.1,-22.5)]
    g+=[side(inn,x0,x0+W,.04),side(sideP,x1-W,x1,.04)]
    g.append(cut(side([(YW+.1,-17.9),(63.2,-18.6),(63.2,-18.84),(YW+.1,-18.14)],x0,x1,0),[]))            # web
    g.append(bslab([(-22.2,-2.1),(-24.1,-2.1),(-24.1,.1),(-22.2,.1)],.24,(x0,61.2,0),(0,1,0),(0,0,1),.05))      # tab with the stop bolt
    cu=[X(28,35,*AP,.42,22),hull(Z(-20,-15,31.3,59.6,.65,20),Z(-20,-15,31.3,61.2,.65,20)),CY(60,62,LX,-23.1,.31,16),X(33,34,62.6,-19.35,.14,10)]+[CY(50,60,x,z,.32,16) for x,z in ACCB]
    return paint(cut(union(g),cu),'metalblk')
# ============================================================ foot rest
FR=PL['footrest'];FX=FR['mid'][0];FM=A(FR['mid'][1:]);FT=A(FR['down'][1:])/np.linalg.norm(FR['down'][1:]);FN=A((-FT[1],FT[0]));FRR=120.
def fcurved(g,L=.9):return curved(g,FRR,FM,FT,FN,FX,L)
FCV=lambda v:float(PCH(v));VS=[-9.6,-7.7,-5.8,-3.6,-.78,1.43,3.65,5.9,9.6];from scipy.interpolate import PchipInterpolator as _P
PCH=_P(VS,[2.15,1.85,1.3,.72,.3,-.06,-.42,-.86,-1.45]);PHW=_P(VS,[2.65,2.95,3.0,2.8,2.42,2.12,2.08,2.05,2.12]);FHW=lambda v:float(PHW(v));FL=9.4      # middle line and half width measured on the scan
FSL=[(8.75,0,3.55),(5.9,0,3.55),(3.65,.03,3.6),(1.43,-.45,2.5),(1.43,1.5,.62),(-.78,-.78,2.5),(-.78,1.6,.98),(-3.6,-1.1,2.5),(-3.6,1.5,1.7),(-5.8,-1.45,2.4),(-5.8,1.5,2.15),(-7.7,-1.42,2.3),(-7.7,1.42,2.15)]
FSC=[(7.3,0),(-2.2,.12),(-8.8,0)]                                               # screws: all three are seen in the scan
fpos=lambda q:PC.pos(FCV,*q,True)
FZ=-PC.RUB-PC.TA
def footrest():
    al,ru=PC.cover(lambda g:fcurved(g,9),FCV,FHW,-FL,FL,FSL,r=.75,sh=.56,holes=[(*q,.27) for q in FSC],fine=.8,level=True)
    return union([paint(al,'pdpad'),paint(ru,'tapeblk')])
def footrest_screws():
    return union([fcurved(PC.screw(*fpos(q),1.15),9) for q in FSC])
def carpet_pt(s):return A((CS,ZB))+TD*s                                          # surface of the carpet on the toe board, s along the slope from its upper edge
FLX=(58.2,60.03);FLS=(2.2,10.2)                                                 # legs of the support: x of both, where they stand on the toe board
FRB=[(A((x,*carpet_pt(s_))),A((0,*TN))) for x in(FLX[0]-1.05,FLX[1]+1.05) for s_ in(3.7,8.7)]
def footrest_support():
    """pressed support (not visible in the scan: estimate): plate behind the cover, two legs with feet on the toe board, lower end resting on the carpet"""
    t=.22;pl=PC.P.slab(PC.outline(FCV,lambda v:FHW(v)-.28,-FL+.28,FL-.3,.6,level=True),t,b=.04).translate((0,0,FZ-t))
    pl=cut(pl,[M.cylinder(3,.205,.205,16).translate((*fpos(q),FZ-2)) for q in FSC])
    g=[fcurved(pl)]+[fcurved(cut(M.cylinder(.35,.42,.42,6),[M.cylinder(3,.2,.2,16).translate((0,0,-1))]).translate((*fpos(q),FZ-t-.33)),9) for q in FSC]
    back=lambda v,h:FM+FT*v+FN*(FZ-t+h);a_,b_=carpet_pt(FLS[0]),carpet_pt(FLS[1]);w=.2
    prof=[back(-4.6,.06),back(6.4,.06),b_+TN*(-.04),a_+TN*(-.04)]
    mid=sum(prof)/4;ho=[mid+(q-mid)*.52 for q in prof]
    for x,s_ in((FLX[0],-1),(FLX[1],1)):
        g.append(cut(side([tuple(q) for q in prof],x-w/2,x+w/2,.04),[side([tuple(q) for q in PC.P.fil([(*q,.9) for q in ho],.9,5)],x-1,x+1)]))
        g.append(c.place(bslab([(u,v) for u,v in rrect(FLS[1]-FLS[0],2.0,.5,5)],w,(0,0,0),(0,0,1),(1,0,0),.04),A((x+s_*.9,*(carpet_pt((FLS[0]+FLS[1])/2)-TN*.02))),(0,*TN),(0,*TD)))
        r_=lambda u:hull(*[rod((x+s_*.1,*(q+TN*.12)),(x+s_*.1,*(q+TN*.13)),.12,8) for q in u])
        g.append(hull(ball((x+s_*.1,*(a_+TN*.14+TD*.5)),.14,8),ball((x+s_*.1,*(b_+TN*.14-TD*.5)),.14,8)))
        g.append(hull(ball((x-s_*.1,*back(-4.2,0)),.12,8),ball((x-s_*.1,*back(6.0,0)),.12,8)))
    o=[paint(cut(union(g),[rod(p-n,p+n,.34,14) for p,n in FRB]),'metalblk')]
    for p,n in FRB:o.append(hbolt(p+n*.15,n,1.0,.55,.3,1.75,'zinc',.68))
    return union(o)
def accel_hw():
    g=[hexn((x,YW+.24,z),(0,1,0),1.0,.55,'zinc',.302,.72) for x,z in ACCB]
    # full throttle stop: bolt with rubber end
    g+=[thread((LX,60.35,-23.1),(LX,61.9,-23.1),.3,.15,'zinc',10),hexn((LX,61.2,-23.1),(0,-1,0),1.0,.45,'zinc'),paint(rev([(0,0),(.36,0),(.5,.12),(.52,.35),(.4,.6),(.18,.7),(0,.72)],(LX,61.8,-23.1),(0,1,0),24),'rubber')]
    # push-on clip on the pivot
    g.append(paint(cut(rev([(.3,0),(.75,0),(.82,.06),(.75,.1),(.3,.1)],(33.73,*AP),(1,0,0),26),[X(33,34.5,AP[0]+.5*math.cos(a),AP[1]+.5*math.sin(a),.09,8) for a in np.arange(6)*math.pi/3]),'steel'))
    # torsion spring on the pivot: short leg in the outer lug, long leg in front of the lever
    w=.1;cl=coil((29.62,*AP),(1,0,0),.62,w,9,.3,14,a0=math.radians(195),up=(0,1,0))
    s=cl[0];e=cl[-1];g.append(paint(pipe([A((27.2,63.72,-22.75)),A((27.38,63.2,-22.6)),A((28.1,63.05,-22.4)),A((28.9,63.0,-21.95)),A((29.6,62.75,-21.6)),A((29.62,62.45,-20.9))]+cl+[e+A((.2,.02,.12)),A((33.0,62.6,-19.35)),A((33.55,62.6,-19.35))],w,6,1),'steel'))
    return union(g)
def accel_cable():
    p=lambda y:(AXC,y,AZC)
    g=[paint(rev([(0,0),(.94,0),(.94,TH),(1.38,TH),(1.42,TH+.07),(1.42,.5),(1.3,.62),(.95,.66),(.95,1.25),(.85,1.4),(.55,1.45),(.5,2.2),(.4,2.35),(.16,2.35),(.16,1.9),(0,1.9)],p(YW0),(0,1,0),32),'plastic'),
       paint(CY(YW0+1.8,63.0,AXC,AZC,.09,8),'steel')]
    for y in(60.75,61.75):g.append(paint(rev([(0,0),(.2,0),(.34,.12),(.34,.42),(.2,.55),(0,.55)],p(y),(0,1,0),20),'white' if 0 else 'rubber'))
    g.append(paint(rev([(0,0),(.36,0),(.38,.05),(.38,.42),(.28,.55),(0,.58)],p(62.7),(0,1,0),20),'steel'));return union(g)
# ============================================================ harness
def tape(ps,r,seg=10,step=1.05,mt='tapeblk'):
    p=np.array([tuple(q) for q in spline([V([float(x) for x in q]) for q in ps],step)]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
    k=[0]
    def rr_(t):k[0]+=1;return r*(1.0+(.05 if k[0]%2 else -.0))
    return paint(pipe(p,rr_,seg,raw=True),mt)
def cj(i,default,dd):
    for k,j in CJ.items():
        if i in k:return A(j['at'],float),A(j['dir'],float),True
    return A(default,float),A(dd,float),False
def clip(p,d,r,wall,w=1.0):
    """strap round the trunk with a foot on the wall. wall: 'y' firewall or 'x' kick panel"""
    p=A(p,float);d=A(d,float)/np.linalg.norm(d);g=rod(p-d*w/2,p+d*w/2,r+.12,24)-rod(p-d*w,p+d*w,r*.97,24)
    n=A((0,-1,0)) if wall=='y' else A((1,0,0));s=np.cross(d,n);h=(p[1]-YW) if wall=='y' else XK-p[0];f=p+n*h
    foot=c.place(bslab(rrect(w,2*r+2.0,.2,3),.14,(0,0,0),(0,0,1),(1,0,0),.03),f-n*.14+s*1.0,n,d)
    neck=c.place(M.cube((w*.9,.16,h-r*.6+.02),True),f-n*(h-r*.6)/2+s*(r*.75),n,d)
    b=f-n*.14+s*(1.25+r);return [paint(union([g,neck,foot]),'plastic'),hexn(b,-n,.8,.35,'zinc',0,.5)]
CLIPX=(2,21.5,34.5,45,54)                                            # clips of the trunk on the wall
CLIPB=[(74.9,-9.3),(69.9,-9.65)]                                      # clips of the clutch switch branch on the clutch bracket (y,z)
def harness():
    r=1.05;zt=-5.1;yt=YW+1.55
    T=[(HARN_R[0],YW0,HARN_R[1]),(HARN_R[0],YW+.8,HARN_R[1]),(HARN_R[0]+.12,YW+1.7,HARN_R[1]+.03),(HARN_R[0]+1.2,YW+3.0,-7.35),(HARN_R[0]+3.4,YW+3.3,-6.75),(-7,YW+2.4,-5.7),(-3,yt+.1,zt),(2,yt,zt),(12,yt,zt),(30,yt,zt),(48,yt,zt),(58,yt,zt),(62.1,yt,zt)]
    w_=off(SP,.9);hug=[w_[1]+A((0,3.)),w_[1]+A((.28,-.35)),(w_[1]+w_[2])/2+TN*-.02,w_[2]+A((-.4,.9)),w_[2]+A((1.3,.08))]
    D=[(60.5,yt,zt),(63,yt,zt-.1),(65.8,yt+.35,zt-.45),(67.75,yt+.9,-7.6),(68.35,yt+.6,-11),(68.4,yt-.1,-16),(68.4,YW+1.0,-24),(68.42,YW+.95,-30),*[(68.42,*q) for q in hug],(68.42,SP[2][0]+4.5,ZF+.85),(68.42,100,ZF+.85),(68.40,109,ZF+.85),(68.25,113.0,ZF+.85),(HARN_F[0]+.02,114.15,ZF+.80),(HARN_F[0],114.8,ZF+.48),(*HARN_F,ZF+.05),(*HARN_F,ZF-TH)]
    G=[(61.5,yt,zt),(63.4,yt+.1,zt-.35),(65.1,yt+.1,-6.5),(HARN_L[0],YW+1.05,HARN_L[1]),(HARN_L[0],YW+.6,HARN_L[1]),(HARN_L[0],YW0,HARN_L[1])]
    g=[tape(T,r),tape(D,.72),tape(G,.8)]
    g.append(paint(hull(X(61.6,62.2,yt,zt,1.13,28),ball((64.5,yt+.17,zt-.24),.80,20),ball((64.15,yt+.13,zt-.72),.86,20)),'tapeblk'))        # taped over where the trunk splits
    for x in CLIPX:g+=clip((x,yt,zt),(1,0,0),r,'y')
    g.append(paint(rev([(1.02,.45),(1.24,.5),(1.22,.95),(1.10,1.5),(1.02,1.55)],(HARN_R[0],YW,HARN_R[1]),(0,1,0),28),'tapeblk'))        # taped over the neck of the grommet
    g+=clip((68.4,YW+1.35,-19.8),(0,0,1),.72,'x',.8)
    # branches: loose tape, 0.35
    BR=[]
    e=SWEND();BR.append([(BX+x,y,z) for x,y,z in((-4,yt,zt),(-2.4,yt+.3,zt-.3),(.6,yt+2.4,-6.3),(4.2,65.2,-8.4),(4.6,70,-10.6),(4.7,75,-13.4),(3.7,79,-16.2),(1.8,80.6,-18.2))]+[tuple(e+BD*1.35),tuple(e-BD*.35)])
    p,d,ok=cj('harness.clutch_switch',(50.64,77.769,-11.199),(-.6,-.706,-.376))
    # splice of the clutch switch connector: the cable ends in a moulded ball that turns in this holder when the plug is pulled, so nothing opens at any angle.
    # the holder hangs on a clip on the brake bracket
    q_=lambda h:tuple(p-d*h);hold=rev([(0,-1.8),(.42,-1.8),(.46,-1.74),(.46,-.85),(.60,-.60),(.68,-.30),(.68,.08),(.64,.13),(0,.13)],p,-d,32)
    g.append(paint(cut(hold,[ball(p,.512,36),rod(q_(.0),q_(.3),.505,32)]),'rubber'))
    S2=A((53.45,69.9,-9.2));C_=p+d*4.7;u1=(S2-C_)/np.linalg.norm(S2-C_);t_=math.acos(u1@(-d))/2;R_=1.95;m_=u1-d;m_/=np.linalg.norm(m_);O_=C_+m_*R_/math.sin(t_);e1=C_+u1*R_/math.tan(t_)-O_;e2=C_-d*R_/math.tan(t_)-O_
    arc_=[tuple(O_+(e1*math.sin((1-k)*(math.pi-2*t_))+e2*math.sin(k*(math.pi-2*t_)))/math.sin(math.pi-2*t_)) for k in np.linspace(0,1,8)]      # drip loop: even bend back up to the holder
    B1=[(48.6,yt,zt),(50.2,yt+.35,zt-.12),(51.9,61.6,-5.95),(53.1,64.2,-7.35),(53.58,67.4,-8.45),tuple(S2),*arc_,tuple(p+d*1.2),tuple(p+d*.56)];BR.append(B1)
    XW=PL['clutch']['x']-2.78                                                     # inboard wall of the clutch bracket
    def strap(q,t,f0,r_,w=.55):                                                     # ring round the branch at q, arm to a foot on the inboard wall of the clutch bracket
        q=A(q,float);t=A(t,float)/np.linalg.norm(t);ring=rod(q-t*.35,q+t*.35,r_+.13,22);f=A((XW,*f0))
        foot=c.place(bslab(rrect(1.1,1.2,.2,4),.16,(0,0,0),(0,0,1),(1,0,0),.03),f,(-1,0,0),(0,0,1));n=q-f+A((.1,0,0));n/=np.linalg.norm(n)
        arm=hull(c.place(M.cube((w,.75,.1),True),f+A((-.1,0,-.1)),(-1,0,0),(0,0,1)),rod(q-n*(r_*.8)-t*.3,q-n*(r_*.8)+t*.3,.12,10))
        return [paint(cut(union([ring,foot,arm]),[rod(q-t,q+t,r_-.02,22)]),'plastic'),paint(rev([(0,.15),(.36,.15),(.36,.22),(.26,.31),(0,.33)],f+A((0,0,.22)),(-1,0,0),18),'plastic')]
    g+=strap(p+d*1.05,d,CLIPB[0],.46);g+=strap(S2,(-.38,.84,-.38),CLIPB[1],.38)
    p2,d2,ok2=cj('harness.interlock',(61.74,61.9,-8.9),(0,0,1))
    # mating half of the interlock connector: a sleeve over the pigtail's shell
    f=lambda w,l,s0,s1,bev:bslab(rrect(w,l,.18,3),s1-s0,p2+d2*s0,d2,(1,0,0),bev)
    g.append(paint(cut(union([f(1.86,1.74,-.62,1.35,.06),f(1.2,.9,1.3,1.75,.08),f(.7,.16,-.2,.9,.03)+c.place(M.cube((.7,.2,.9),True),p2+d2*.3+A((0,.93,0)),d2,(1,0,0))]),[prism(rrect(1.53,1.4,.12,3),2.0,p2-d2*2.0,d2,(1,0,0))]),'connector'))
    e2=p2+d2*1.75;BR.append([(56.9,yt,zt),(58.3,yt+.3,zt),(60.0,yt+1.4,-5.3),tuple(e2+A((-.55,-.55,1.0))),tuple(e2+d2*.45),tuple(e2-d2*.25)])
    g+=[tape(b,.36,7,.65) for b in BR]
    return union(g),BR,(p,d,ok),(p2,d2,ok2)
# ============================================================ build
if __name__=='__main__':
    only=sys.argv[sys.argv.index('--')+1].split(',') if '--' in sys.argv else None
    BUILD=[('pedal_firewall',lambda:mk('pedal_firewall',firewall(),'pdwall',L=12)),('pedal_carpet',lambda:mk('pedal_carpet',carpet(),'pdcarpet',late=1,L=8,ang=50)),
      ('pedal_brake',lambda:mk('pedal_brake',brake(),'metalblk',(BX,*PV),L=3)),('pedal_brake_pad',lambda:round_normals(mk('pedal_brake_pad',brake_pad(),'pdpad',(BX,*PV)))),
      ('pedal_brake_bracket',lambda:mk('pedal_brake_bracket',brake_bracket(),'metalblk',L=3)),('pedal_brake_hardware',lambda:mk('pedal_brake_hardware',brake_hw(),'zinc',(BX,*PV))),
      ('pedal_brake_switch',lambda:mk('pedal_brake_switch',brake_switch(),'plastic',swp(0))),('pedal_column_support',lambda:mk('pedal_column_support',col_support(),'metalblk',L=3)),
      ('pedal_accelerator',lambda:round_normals(mk('pedal_accelerator',accel(),'metalblk',(LX,*AP)),APM,an_,AR)),('pedal_accelerator_bracket',lambda:mk('pedal_accelerator_bracket',accel_bracket(),'metalblk',L=3)),
      ('pedal_accelerator_hardware',lambda:mk('pedal_accelerator_hardware',accel_hw(),'steel',(LX,*AP))),('pedal_footrest',lambda:round_normals(mk('pedal_footrest',footrest(),'pdpad',(FX,*FM)),FM,FN,FRR)),('pedal_footrest_screws',lambda:mk('pedal_footrest_screws',footrest_screws(),'steel',(FX,*(FM+FT*FSC[0][0])))),('pedal_footrest_support',lambda:mk('pedal_footrest_support',footrest_support(),'metalblk',L=3)),
      ('pedal_accelerator_cable',lambda:mk('pedal_accelerator_cable',accel_cable(),'plastic',(AXC,YW0,AZC)))]
    for n,f in BUILD:
        if only and n not in only:continue
        o=f();print(n,len(o.data.polygons),'tris',[round(min(v.co[i] for v in o.data.vertices)+o.location[i],2) for i in range(3)],[round(max(v.co[i] for v in o.data.vertices)+o.location[i],2) for i in range(3)])
    h,BR,s1,s2=harness();o=mk('pedal_harness',h,'tapeblk',ang=60);print('pedal_harness',len(o.data.polygons),'tris','clutch points from file:',s1[2],s2[2])
    fw='pedal_firewall';bb='pedal_brake_bracket';hw='pedal_brake_hardware';m1='manual 5435 brake pedal, '
    J('firewall','body',fw,'face',(20,YW0,-30),(0,1,0),20,open=False)
    J('carpet.wall',fw,'pedal_carpet','rest',(45,YW,-32),(0,1,0),8,'manual side view');J('carpet.floor',fw,'pedal_carpet','rest',(45,100,ZF),(0,0,1),20,'manual side view')
    for i,(x,z) in enumerate(STUDS):
        J(f'brake_bracket.{i+1}',fw,bb,'face',(x,YW,z),(0,1,0),1.7,'manual side view for the height, sideways estimate');J(f'booster_stud.{i+1}',fw,hw,'bore',(x,YW0+.07,z),(0,1,0),.8);J(f'booster_nut.{i+1}',bb,hw,'thread',(x,59.36,z),(0,1,0),1.2,'manual exploded view')
    J('booster_nose','body',hw,'face',(BX,YW0,BZ),(0,1,0),3.7,'manual side view, place = bay booster',open=False)
    J('brake_pivot',hw,'pedal_brake','bore',(BX+2.0,*PV),(1,0,0),2.0,'manual exploded view');J('brake_pivot_bolt',bb,hw,'bore',(BX+BW,*PV),(1,0,0),1.0,'manual exploded view')
    J('brake_clevis_pin','pedal_brake',hw,'bore',(BX,*PIN),(-1,0,0),.8,'manual exploded view');J('brake_pad','pedal_brake','pedal_brake_pad','face',(PX,*(PM-PNL*.52)),(0,*PNL),[4.6,6.8],'scan of the car, height manual',open=False)
    for i,(u,v) in enumerate(PSC):q=PM-PNL*(PR-(PR-1.0)*math.cos(v/PR))+PTL*(PR-1.0)*math.sin(v/PR);J(f'brake_pad_nut.{i+1}','pedal_brake_pad',hw,'thread',(PX+u,*q),(0,*(PNL*math.cos(v/PR)+PTL*math.sin(v/PR))),.5,'estimate: no fastener shows on the front in the scan')
    J('brake_stopper','pedal_brake',hw,'bore',swp(-.13),BD,.4,'manual exploded view');J('brake_switch',bb,'pedal_brake_switch','thread',swp(1.15+.12),BD,1.2,'manual exploded view');J('brake_switch_tip',hw,'pedal_brake_switch','rest',swp(.47),BD,.6,'manual side view')
    J('brake_spring.pedal','pedal_brake',hw,'bore',(BX,SPA[1],SPA[2]),(-1,0,0),.4,'manual side view');J('brake_spring.bracket',bb,hw,'bore',(SPX,SPE[1]-.35,SPE[2]+.12),(0,0,1),.4)
    for i,(x,z) in enumerate(SUPB):J(f'column_support.wall.{i+1}',fw,'pedal_column_support','thread',(x,YW,z),(0,1,0),.7)
    for i,(y,z) in enumerate(SUPJ):J(f'column_support.bracket.{i+1}',bb,'pedal_column_support','thread',(BX-BW,y,z),(-1,0,0),.7)
    for n,x in(('left',35.2),('right',26.8)):J(f'column_support.column_{n}','pedal_column_support','cluster_column','thread',cp(x,0),CA,.7,'gauge cluster job')
    for i,(x,z) in enumerate(ACCB):J(f'accelerator_bracket.{i+1}',fw,'pedal_accelerator_bracket','face',(x,YW,z),(0,1,0),.9,'manual drawing, place estimate',open=False);J(f'accelerator_nut.{i+1}',fw,'pedal_accelerator_hardware','thread',(x,YW+.5,z),(0,1,0),.6,'manual drawing, place estimate');J(f'accelerator_nut_seat.{i+1}','pedal_accelerator_bracket','pedal_accelerator_hardware','face',(x,YW+.24,z),(0,1,0),1.2,'manual drawing, place estimate',open=False)
    J('accelerator_pivot','pedal_accelerator_bracket','pedal_accelerator','bore',(33.28,*AP),(1,0,0),.8,'manual drawing, place estimate');J('accelerator_clip','pedal_accelerator','pedal_accelerator_hardware','bore',(33.78,*AP),(1,0,0),.6,'manual drawing, place estimate')
    J('accelerator_stop','pedal_accelerator_bracket','pedal_accelerator_hardware','thread',(LX,61.32,-23.1),(0,1,0),.6,'manual drawing, place estimate')
    J('accelerator_spring','pedal_accelerator_bracket','pedal_accelerator_hardware','bore',(33.28,62.6,-19.35),(1,0,0),.25,'manual drawing, place estimate');J('accelerator_spring_lever','pedal_accelerator','pedal_accelerator_hardware','rest',(27.75,63.25,-22.55),(0,-1,0),.4,'manual drawing, place estimate')
    J('accelerator_cable.wall',fw,'pedal_accelerator_cable','bore',(AXC,YW,AZC),(0,1,0),1.9,'bay part accelerator_cable');J('accelerator_cable.lever','pedal_accelerator','pedal_accelerator_cable','bore',(LX,62.69,AZC),(0,1,0),.4,'manual drawing')
    J('lock_module_boss',fw,'lock_module_bracket','thread',(LOCK[0],YW+.49,LOCK[1]),(0,1,0),.6,'between the brake and clutch brackets')
    for i,(p,n) in enumerate(FRB):J(f'footrest_support.{i+1}',fw,'pedal_footrest_support','thread',p-n*CT,n,.6);J(f'footrest_foot.{i+1}','pedal_carpet','pedal_footrest_support','rest',p,n,1.6)
    J('footrest_floor','pedal_carpet','pedal_footrest','rest',(FX+FCV(9.2),*(FM+FT*FL+FN*FZ)),(0,0,1),2,'scan of the car')
    for i,(v,f_) in enumerate(FSC):x,y=fpos((v,f_));q=(FX+x,*(FM+FT*y+FN*-.1));J(f'footrest_screw.{i+1}','pedal_footrest','pedal_footrest_screws','face',q,(0,*FN),.8,'scan of the car');J(f'footrest_thread.{i+1}','pedal_footrest_support','pedal_footrest_screws','thread',(FX+x,*(FM+FT*y+FN*(FZ-.35))),(0,*FN),.4)
    J('footrest',"pedal_footrest_support",'pedal_footrest','face',(FX+FCV(5),*(FM+FT*5+FN*FZ)),(0,*FN),3,'scan of the car',open=False)
    J('harness.grommet_right',fw,'pedal_harness','bore',(HARN_R[0],YW+.4,HARN_R[1]),(0,1,0),2.2,'grommet of the bay engine harness');J('harness.grommet_left',fw,'pedal_harness','bore',(HARN_L[0],YW+.4,HARN_L[1]),(0,1,0),1.7)
    for i,x in enumerate(CLIPX):J(f'harness.clip.{i+1}',fw,'pedal_harness','rest',(x,YW,-5.65),(0,1,0),2)
    J('harness.clip.6',fw,'pedal_harness','rest',(XK,YW+1.35,-19.8),(-1,0,0),2)
    J('harness.grommet_floor',fw,'pedal_harness','bore',(*HARN_F,ZF+.1),(0,0,1),1.4)
    for i,(y,z) in enumerate(CLIPB):J(f'harness.clip.{i+7}','pedal_bracket','pedal_harness','rest',(PL['clutch']['x']-2.78,y,z),(-1,0,0),1.2)
    J('harness.brake_switch','pedal_brake_switch','pedal_harness','plug',SWEND(),BD,.7);
    if s1[2]:J('harness.clutch_switch','pedal_clutch_switch_plug','pedal_harness','plug',s1[0],s1[1],.7)
    if s2[2]:J('harness.interlock',next(j.get('a') or 'pedal_interlock_switch' for k,j in CJ.items() if 'harness.interlock' in k),'pedal_harness','plug',s2[0],s2[1],.7)
    json.dump(JT,open(WORK+'/pd_floor_joints.json','w'),indent=1)
    if not only:
        mine=[o for o in lib.col.objects if o.type=='MESH' and o.name.startswith('pedal_')];bpy.data.libraries.write(WORK+'/pd_floor.blend',set(mine),fake_user=True)
        print('SAVED',len(mine),'objects',sum(len(o.data.polygons) for o in mine),'triangles',len(JT),'joints')
