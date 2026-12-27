"""Add-on footwell cupholder (large), its bracket and the screw -> work/x_cupholder.blend, spec/cup_anchors.json
./b.sh model/x_cupholder.py [-- check]      then  ./b.sh model/export_area.py -- cupholder
The whole kit hangs on ONE joint, "console.side_screw_p" of spec/cup_anchors.json: change its "at" and "dir" and run again. An existing entry is kept, the others are written anew.
Kit frame: X = rearward (o x u), Y = o, out of the console side, Z = u, up made square to o. Y 0 = face of the console side, X 0 Z 0 = middle of its screw hole.
Cup frame: axis of the cup = z, x points at the mount, angle t from the mount. cup(x,y,z) = kit(y, AX-x, z+Z0)"""
import os,sys,json,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,bmesh,numpy as np
from mathutils import Vector as V,Matrix
from mathutils.bvhtree import BVHTree
import lib;from lib import mat,MATS
ROOT=lib.ROOT;SPEC=ROOT+'/spec/cup_anchors.json';WORK=ROOT+'/work'
# ---------------------------------------------------------------- sizes, cm
RI,RO,H=4.45,4.75,8.9            # inside radius, outside radius, height (maker: 89 mm both; wall from photo)
FL,CR=.3,.8                      # floor thickness, outer radius of the lower edge
PB,PF,PM=.02,.62,.32             # bracket plate: back face, front face, where the wider front flange starts
AX=PF+4.95                       # axis of the cup from the console face
MF=5.5                           # outer face of the mount, from the axis of the cup
ZS,ZT,ZF=-1.38,3.23,-3.57        # bracket: shoulder of the foot, top, bottom
MB=3.0;GAP=.01;Z0=ZS+GAP-MB      # bottom of the mount in the cup; the cup stands on the shoulders of the foot
CL=.04                           # clearance round the bracket in the socket
RAISED=False                    # 'LHD P' on the back: the photos show it sunk in (dark strokes, the inside of the D level with the face). True = raised
SEAT=.30;HEAD=.28;SLEN=2.3       # screw seat (Y), head height, whole length
flange=lambda z:1.18-.068*(z-ZS) # half width of the bracket's wide front layer
narrow=lambda z:flange(z)-.11    # and of the narrower back layer, which leaves the groove
TC=2.30;TR=flange(TC)            # round top: centre, radius
TAB,TW,GW=120,11.0,1.9           # spring tabs: middle, half width, slit, degrees
# ---------------------------------------------------------------- the joint
def joints():
    J=json.load(open(SPEC)) if os.path.exists(SPEC) else {}
    J={'console.side_screw_p':J.get('console.side_screw_p') or {"a":"dash_console","b":"cup_bracket","type":"thread","on":"","at":[-11.8,86.5,-37],"dir":[-1,0,0],"size":.4,"src":"estimate"}}
    j=J['console.side_screw_p'];o=V(j['dir']).normalized();u=V((0,0,1));u=(u-o*u.dot(o)).normalized();R=Matrix((o.cross(u),o,u)).transposed()
    def add(i,a,b,t,p,d,size,src,**k):
        w=lambda q:[round(c,4)+0 for c in R@V(q)]
        if 'pads' in k:k['pads']=[w(q) for q in k['pads']]
        J[i]=dict(a=a,b=b,type=t,on='console.side_screw_p',at=w(p),dir=w(d),size=size,src=src,**k)
    add('cup_bracket.rest','dash_console','cup_bracket','rest',(0,0,0),(0,1,0),.4,'estimate',pads=[[0,0,1.2],[0,0,2.5]])
    add('cup_bracket.boss','dash_console','cup_bracket','bore',(0,-.2,0),(0,1,0),1.7,'photo')
    add('cup_bracket.hook','dash_console','cup_bracket','rest',(0,-.25,-2.83),(0,0,-1),.5,'photo',pads=[[-1.2,0,-.38],[1.2,0,.38]])
    add('cup_bracket.screw','cup_bracket','cup_screw','thread',(0,SEAT,0),(0,1,0),.4,'photo')
    add('cup_holder.slide','cup_bracket','cup_holder','face',(0,(PB+PF)/2,ZS),(0,0,1),[2.84,.6],'photo',open=False)
    json.dump(J,open(SPEC,'w'),indent=1);return V(j['at']),R
# ---------------------------------------------------------------- solids
col=bpy.context.scene.collection
def ob(n,vs,fs):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,v)) for v in vs],[],fs);me.update();bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new(n,me);col.objects.link(o);return o
def loft(rings,n='l'):
    """closed solid through rings of equal length (3D points)"""
    K=len(rings[0]);N=len(rings);assert {len(r) for r in rings}=={K};vs=[p for r in rings for p in r];fs=[(i*K+j,i*K+(j+1)%K,(i+1)*K+(j+1)%K,(i+1)*K+j) for i in range(N-1) for j in range(K)]
    return ob(n,vs,fs+[tuple(range(K)),tuple(range((N-1)*K,N*K))])
def revolve(pts,N,at=lambda r,a,h:(r*math.cos(a),r*math.sin(a),h)):
    """pts (radius,height), first and last on the axis"""
    vs=[at(0,0,pts[0][1]),at(0,0,pts[-1][1])];M=pts[1:-1];K=len(M)
    for j in range(N):a=2*math.pi*j/N;vs+=[at(r,a,h) for r,h in M]
    f=[]
    for j in range(N):
        a,b=2+j*K,2+(j+1)%N*K;f+=[(0,a,b),(1,b+K-1,a+K-1)]+[(a+i,a+i+1,b+i+1,b+i) for i in range(K-1)]
    return ob('rev',vs,f)
def boolean(a,b,op):
    for x in(b if isinstance(b,list) else [b]):
        m=a.modifiers.new('b','BOOLEAN');m.operation=op;m.solver='EXACT';m.object=x;lib.app(a);bpy.data.objects.remove(x)
    return a
cut=lambda a,b:boolean(a,b,'DIFFERENCE');add=lambda a,b:boolean(a,b,'UNION')
def fillet(P,n=6):
    """P: (x,y,radius) corners -> outline with round corners"""
    o=[]
    for i,(x,y,r) in enumerate(P):
        p=np.array([x,y]);a=np.array(P[i-1][:2])-p;b=np.array(P[(i+1)%len(P)][:2])-p;la,lb=np.linalg.norm(a),np.linalg.norm(b);a/=la;b/=lb
        if r<=0:o.append(p);continue
        h=math.acos(np.clip(a@b,-1,1))/2;t=min(r/math.tan(h),la*.49,lb*.49);r=t*math.tan(h);c=p+(a+b)/np.linalg.norm(a+b)*r/math.sin(h)
        s=p+a*t-c;e=p+b*t-c;w=math.pi-2*h;sg=np.sign(s[0]*e[1]-s[1]*e[0]) or 1
        for k in range(n+1):q=sg*w*k/n;o.append(c+np.array([s[0]*math.cos(q)-s[1]*math.sin(q),s[0]*math.sin(q)+s[1]*math.cos(q)]))
    return np.array(o)
def dense(P,step,n=None):
    """extra points along the outline: one every `step`, or n[i] pieces on side i"""
    o=[]
    for i,(a,b) in enumerate(zip(P,np.roll(P,-1,0))):
        k=n[i] if n else max(1,math.ceil(np.linalg.norm(b-a)/step-1e-6));o+=[a+(b-a)*i/k for i in range(k)]
    return np.array(o)
def grow(P,d):
    """outline moved d outwards"""
    x,y=P.T;ar=(x*np.roll(y,-1)-np.roll(x,-1)*y).sum();e=np.roll(P,-1,0)-P;e/=np.linalg.norm(e,axis=1)[:,None];n=np.stack([e[:,1],-e[:,0]],1)*np.sign(ar);m=n+np.roll(n,1,0);m/=np.linalg.norm(m,axis=1)[:,None]
    return P+m*(d/np.clip((m*n).sum(1),.5,1))[:,None]
RM=4.6
def window(P,r0=4.1,r1=5.1,b=.055):
    """cutter for a hole in the wall with bevelled edges. P: outline (degrees, z, fillet)"""
    P=dense(fillet([(math.radians(t)*RM,z,r) for t,z,r in P]),.16)
    return loft([[(r*math.cos(s/RM),r*math.sin(s/RM),z) for s,z in grow(P,g)] for r,g in((r0,2*b),(RI-b,2*b),(RI+b,0),(RO-b,0),(RO+b,2*b),(r1,2*b))])
def curve(X,Y):
    """smooth monotone curve through points"""
    X=np.array(X,float);Y=np.array(Y,float);h=np.diff(X);d=np.diff(Y)/h;m=np.zeros(len(X))
    for i in range(1,len(X)-1):m[i]=0 if d[i-1]*d[i]<=0 else 2/(1/d[i-1]+1/d[i])
    def f(x):
        i=int(np.clip(np.searchsorted(X,x)-1,0,len(h)-1));t=(x-X[i])/h[i];return Y[i]*(1+2*t)*(1-t)**2+m[i]*h[i]*t*(1-t)**2+Y[i+1]*t*t*(3-2*t)+m[i+1]*h[i]*t*t*(t-1)
    return f
rim=curve([0,44,48,53,60,68,75,84,91,97,101.5,105.5,180],[H,H,8.8,8.5,8.15,7.98,7.93,7.98,8.15,8.5,8.79,H,H])
def cup():
    N=180;rows=[]
    for j in range(N):
        t=360*j/N;h=rim(min(t,360-t));c=RO-CR;e=.07;a=[(0,0)]
        arc=lambda cx,cz,r,a0,a1,n:[(cx+r*math.cos(math.radians(a0+(a1-a0)*k/n)),cz+r*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]
        up=[CR+(h-e-CR)*k/26 for k in range(1,26)]
        a+=[(1.3,0),(2.6,0)]+arc(c,CR,CR,-90,0,8)+[(RO,z) for z in up]+arc(RO-e,h-e,e,0,90,4)+arc(RI+e,h-e,e,90,180,4)+[(RI,z) for z in up[::-1]]+arc(c,CR,CR-FL,0,-90,8)+[(2.6,FL),(1.3,FL),(0,FL)]
        rows.append(a)
    K=len(rows[0])-2;vs=[(0,0,0),(0,0,FL)];fs=[]
    for j,a in enumerate(rows):t=2*math.pi*j/N;vs+=[(r*math.cos(t),r*math.sin(t),z) for r,z in a[1:-1]]
    for j in range(N):
        a,b=2+j*K,2+(j+1)%N*K;fs+=[(0,b,a),(1,a+K-1,b+K-1)]+[(a+i,b+i,b+i+1,a+i+1) for i in range(K-1)]
    o=ob('cup_holder',vs,fs)
    # openings: hexagon window opposite the mount, two swept ones beside the mount, two arches round the tabs
    w=[window([(180,7.75,.12),(161.3,6.33,.15),(161.3,3.62,.15),(171.6,2.62,.15),(188.4,2.62,.15),(198.7,3.62,.15),(198.7,6.33,.15)])]
    g=TW+GW
    def og(w,z,e,h=1.75):                                                       # pointed arch: two arcs, upright at the foot
        c=math.radians(w)*RM;q=(c*c+h*h)/(2*c);return [(math.degrees((c-q+math.sqrt(q*q-(h*k/6)**2))/RM),z-h+h*k/6,0) for k in range(6)]+[(0,z,e)]
    A=[(48.5,1.2,.28),(g,5.0,1.0)]+og(g,8.27,.04);half=A+[(-t,z,r) for t,z,r in A[-2::-1]]
    B=[(TW,.82,.12)]+og(TW,8.2,.16);tab=B+[(-t,z,r) for t,z,r in B[-2::-1]]
    for s in(1,-1):
        w.append(window([(s*t,z,r) for t,z,r in((33.5,7.42,.85),(87,5.18,.4),(48,1.28,.65),(33.5,1.28,.5))]))
        w.append(window([(s*TAB+t,z,r) for t,z,r in half[:-1]+[(-48.5,1.2,.28),(-46,.82,.2)]+tab[::-1]+[(46,.82,.2)]]))
    cut(o,w)
    # floor: X with four openings; the slots that part the floor from the lower ring beside the tabs
    f=[];zz=((-.4,.12),(-.06,.12),(.06,0),(FL-.06,0),(FL+.06,.12),(.5,.12));a0=.925;r=3.5
    e=math.asin(a0/r);arc=[(r*math.cos(e+(math.pi/2-2*e)*k/20),r*math.sin(e+(math.pi/2-2*e)*k/20),.4 if k in(0,20) else 0) for k in(0,4,5,6,7,8,9,10,11,12,13,14,15,16,20)]
    q=dense(fillet([(a0,a0,.3)]+arc),.3)
    for k in range(4):
        R=np.array([[math.cos(k*math.pi/2),-math.sin(k*math.pi/2)],[math.sin(k*math.pi/2),math.cos(k*math.pi/2)]]);f.append(loft([[(*p,z) for p in grow(q@R.T,g_)] for z,g_ in zz]))
    for s in(1,-1):
        for d in(1,-1):
            rm=4.15;q=dense(fillet([(math.radians(s*TAB+d*t)*rm,r-rm,.1) for t,r in((TW+1.2,3.99),(39,3.99),(39,4.3),(TW+1.2,4.3))]),.15)
            f.append(loft([[((rm+v)*math.cos(u/rm),(rm+v)*math.sin(u/rm),z) for u,v in q] for z in(-.4,1.0)]))
    cut(o,f)
    # inward bumps of the tabs: round above, flat slanted face below, joined to the inside of the tab
    for s in(1,-1):
        top=curve([5.0,6.2,6.8,7.45,8.12],[2.7,3.25,3.66,4.07,4.6]);RB=4.6
        hw=curve([3.6,6.5,6.95,7.58,8.0,8.2],[.82,.82,.74,.5,.2,.05]);rings=[]                       # half width at the wall
        low=lambda z:3.2+(6.2-z)*.5;Y=lambda z,k,x:(hw(z)+.17*min(1,hw(z)/.7)*(RB-min(x,RB))/1.3)*k/6
        def ridge(k):                                                          # height where the round upper face meets the slanted lower one
            a,b=5.0,6.6
            for _ in range(40):
                z=(a+b)/2;a,b=(z,b) if low(z)>top(z)+.24*(Y(z,k,low(z))/.95)**2 else (a,z)
            return a
        zr=[ridge(k) for k in range(-6,7)]
        for t in [i/9-1 for i in range(9)]+[i/18 for i in range(19)]:
            r=[]
            for k in range(-6,7):                                              # inner face, side to side: a little wider than the tab where it reaches in
                m=zr[k+6];z=m+(m-3.66)*t if t<=0 else m+(8.05-m)*t;x=y=0
                for _ in range(8):x=low(z) if t<=0 else top(z)+.24*(y/.95)**2;y=Y(z,k,x)
                q=min(1,RB/math.hypot(x,y));r.append((x*q,y*q,z))
            a=math.asin(hw(r[0][2])/RB);a=math.atan2(r[-1][1],r[-1][0]) if math.hypot(*r[-1][:2])>RB-1e-6 else a
            rings.append(r+[(RB*math.cos(q),RB*math.sin(q),r[0][2]) for q in np.linspace(a,-a,13)])
        b=bump(rings);a=math.radians(s*TAB);b.data.transform(Matrix.Rotation(a,4,'Z'));add(o,b)
    # mount with the socket
    def M_(x,g_,t,c):return [(x,y,z) for y,z in grow(dense(np.array([(-1.6,MB),(1.6,MB),(1.6,c),(1.3,t),(-1.3,t),(-1.6,c)]),0,[7,12,1,5,1,12]),g_)]
    m=loft([M_(3.9,0,9.0,8.72),M_(4.72,0,8.84,8.54),M_(MF-.08,0,8.66,8.34),M_(MF,-.08,8.66,8.34)])
    cut(m,revolve([(0,-1),(4.6,-1),(4.6,10),(0,10)],180));add(o,m)
    def S(w,x,g_):
        zt=8.4+Z0;q=fillet([(w(zt)+CL,zt,.4),(-w(zt)-CL,zt,.4)][:1]+[(-w(zt)-CL,zt,.4),(-w(-9)-CL,-9,0),(w(-9)+CL,-9,0)],8);P=[q[-2],q[-1],*q[:-2]]
        return [(x,y,z-Z0) for y,z in grow(dense(np.array(P),0,[3,16]+[1]*8+[3]+[1]*8+[16]),g_)]
    e=AX-PM;cut(o,[loft([S(flange,AX-PF-.05,0),S(flange,e+.03,0)]),loft([S(narrow,e-.02,0),S(narrow,MF-.05,0),S(narrow,MF+.05,.1),S(narrow,MF+.5,.1)])])
    P=dense(fillet([(-.475,-1,0),(.475,-1,0),(.475,6.5,.06),(-.475,6.5,.06)]),.6);cut(o,loft([[(x,*p) for p in P] for x in(4.6,4.97)]))
    return o
def bump(rings):
    """solid through the rings, welded where the inner face meets the back"""
    o=loft(rings);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-3);bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-4);bmesh.ops.triangulate(bm,faces=bm.faces);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();return o
def bracket():
    foot=fillet([(-1.42,ZF,.12),(1.42,ZF,.12),(1.42,ZS,.05),(-1.42,ZS,.05)],4)      # 4 corners of 5 points
    def B(w,y,g_=0,tip=0):
        """whole outline at depth y: foot, taper with half width w(z), round top"""
        n=28;S=[(w(z),z) for z in (ZS+(TC-ZS)*k/8 for k in range(9))]
        for k in range(1,n):a=math.pi/2*k/n;q=min(1,a/.7);q=TR-tip*q*q*(3-2*q);z=TC+q*math.sin(a);S.append((min(w(z),q*math.cos(a)),z))
        return [(x,y,z) for x,z in grow(np.array([*foot[:15],*S,(0,TC+TR-tip),*[(-x,z) for x,z in S[::-1]],*foot[15:]]),g_)]
    o=bump([B(narrow,PB,-.03),B(narrow,PB+.03),B(narrow,PM),B(flange,PM),B(flange,PF-.17),B(flange,PF-.05,0,.12),B(flange,PF,-.045,.165)])
    def L(y,g_):return [(x,y,z) for x,z in grow(dense(fillet([(-1.415,ZF+.005,.12),(1.415,ZF+.005,.12),(1.415,ZF+1.2,.06),(-1.415,ZF+.3,.06)],4),.7),g_)]
    add(o,loft([L(-.45,-.04),L(-.41,0),L(PB+.1,0)]))                         # ledge under the edge of the console, taller at the rear
    y=lambda r,a,h:(r*math.cos(a),h,r*math.sin(a))
    add(o,revolve([(0,-.2),(.81,-.2),(.85,-.16),(.85,PB+.1),(0,PB+.1)],64,y))
    cut(o,revolve([(0,-.5),(.25,-.5),(.25,-.24),(.25,-.2),(.22,-.17),(.22,SEAT),(.52,SEAT),(.52,PF-.05),(.57,PF),(.62,PF+.05),(.62,PF+.3),(0,PF+.3)],48,y))
    c=bpy.data.curves.new('t','FONT');c.body='LHD P';c.size=.56;c.extrude=.045;c.offset=.012;c.align_x='CENTER';c.align_y='CENTER';c.resolution_u=3;c.space_character=1.05
    t=bpy.data.objects.new('t',c);col.objects.link(t);me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(t)
    # seen from the back with the round end up the word runs from the boss up to the tip
    me.transform(Matrix.Translation((0,PB,1.86))@Matrix(((0,-1,0,0),(0,0,-1,0),(1,0,0,0),(0,0,0,1))))
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    t=bpy.data.objects.new('t',me);col.objects.link(t);(add if RAISED else cut)(o,t);o.name='cup_bracket';return o
def screw():
    y0=SEAT+.05;y1=SEAT+HEAD-SLEN;N=32;p=.165;rc,rm=.135,.2;pr=[(0,0),(.3,0),(.47,1),(.57,1),(.74,0)];K=len(pr);T=int((y0-y1)/p)+3
    vs=[];tip=.5
    for a in range(N):
        for m in range(T*K):
            f,h=pr[m%K];d=(m//K-1+f+a/N)*p;y=y0-d
            y=min(y0,max(y1,y));L=y-y1;c=rc*min(1,(L/tip)**.75) if L<tip else rc;c=max(.012,c);w=min(1,max(0,(y0-.42-y)/.12))*min(1,max(0,L/.28))
            r=c+(rm-rc)*h*w;t=2*math.pi*a/N;vs.append((r*math.cos(t),y,r*math.sin(t)))
    f=[]
    for a in range(N):
        for m in range(T*K-1):
            i=a*T*K+m;j=(a+1)%N*T*K+m+(K if a==N-1 else 0)
            if j+1<N*T*K and not(a==N-1 and m+K+1>=T*K):f.append((i,i+1,j+1,j))
    me=bpy.data.meshes.new('s');me.from_pydata(vs,[],f);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
    bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0);bmesh.ops.triangulate(bm,faces=bm.faces);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    s=bpy.data.objects.new('s',me);col.objects.link(s)
    y=lambda r,a,h:(r*math.cos(a),h,r*math.sin(a));q=SEAT+.004;t=SEAT+HEAD
    o=revolve([(0,q),(.36,q),(.40,q+.012),(.425,q+.045),(.425,q+.11),(.413,q+.155),(.38,q+.2),(.33,q+.235),(.26,q+.258),(.17,t-.004),(.08,t),(0,t)],48,y)
    def arm(k):
        g=lambda y,l,w:[(x*math.cos(k)-z*math.sin(k),y,x*math.sin(k)+z*math.cos(k)) for x,z in((-l,-w),(l,-w),(l,w),(-l,w))];return loft([g(t+.05,.235,.052),g(t-.05,.2,.045),g(t-.17,.085,.032)])
    x=add(arm(.35),arm(.35+math.pi/2));cut(o,x);add(o,s);o.name='cup_screw';return o
# ---------------------------------------------------------------- finish
def printed():
    """black ASA with fine print layers: a small tile of 32 layers (0.64 cm), lines along u"""
    n=512;rng=np.random.default_rng(4);y=np.arange(n)/n*32;k=rng.normal(0,1,32);u=np.arange(n)/n
    amp=1+.35*k[y.astype(int)%32];w=sum(rng.normal()/(j**.8)*np.sin(2*math.pi*(j*u+rng.random())) for j in range(1,9))*.05
    f=(y[:,None]+w[None])%1;ny=-np.cos(math.pi*f)*amp[:,None]*.16;nx=rng.normal(0,.012,(n,n));nx=(nx+np.roll(nx,1,1)+np.roll(nx,2,1)+np.roll(nx,3,1))/2
    v=np.stack([nx,ny,np.ones((n,n))],-1);v/=np.linalg.norm(v,axis=2)[:,:,None];px=np.ones((n,n,4),'f');px[...,:3]=v*.5+.5
    im=bpy.data.images.new('cup_layers',n,n);im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(px.ravel());im.update();im.pack()
    m=mat('cup_asa',(40,40,42),.42,uvs=1/.64);nt=m.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=im;q=nt.nodes.new('ShaderNodeNormalMap');q.inputs[0].default_value=.9
    nt.links.new(t.outputs[0],q.inputs['Color']);nt.links.new(q.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
def finish(o,m,uv,exact=None,ang=30):
    """weld, sharp edges, layer direction, true round normals"""
    me=o.data;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-4);bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-4)
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]);bm.to_mesh(me);bm.free()
    me.materials.clear();me.materials.append(MATS[m]);me.polygons.foreach_set('material_index',[0]*len(me.polygons));lib.sm(o,ang)
    for l in list(me.uv_layers):me.uv_layers.remove(l)
    l=me.uv_layers.new(name='UVMap');k=MATS[m]['uvs'];N=[V(c.vector) for c in me.corner_normals]
    for p in me.polygons:
        c=[me.vertices[me.loops[i].vertex_index].co for i in p.loop_indices]
        for i,q in zip(p.loop_indices,uv(p,c)):l.data[i].uv=(q[0]*k,q[1]*k)
        if exact:
            for i,q in zip(p.loop_indices,c):N[i]=exact(q,p.normal) or N[i]
    me.normals_split_custom_set(N)
def cup_uv(p,c):
    w=math.hypot(p.center.x,p.center.y)
    if p.normal.z>.3 and p.center.z>7.8 and RI-.01<w<RO+.01:                          # top of the rim: lines run round
        a=[math.atan2(q.y,q.x) for q in c];return [((t+2*math.pi if t-a[0]<-3 else t-2*math.pi if t-a[0]>3 else t)*4.6,math.hypot(q.x,q.y)+q.z) for t,q in zip(a,c)]
    if abs(p.normal.z)>.93:return [((q.x+q.y)*.7071,(q.x-q.y)*.7071) for q in c]
    if p.center.x>4.8:return [(q.y+q.x,q.z) for q in c]
    a=[math.atan2(q.y,q.x) for q in c];return [((t+2*math.pi if t-a[0]<-3 else t-2*math.pi if t-a[0]>3 else t)*4.6,q.z) for t,q in zip(a,c)]
def cup_n(q,n):
    r=math.hypot(q.x,q.y);d=V((q.x/r,q.y/r,0)) if r>1e-6 else None
    if d is None:return
    for R,s in((RO,1),(RI,-1)):
        if abs(r-R)<2e-3 and q.z>=CR-1e-3 and n.dot(d)*s>.995:return d*s
    w=V((r-(RO-CR),q.z-CR))
    if q.z<CR+1e-3 and w.x>-1e-3:
        for R,s in((CR,1),(CR-FL,-1)):
            if abs(w.length-R)<4e-3:
                e=(d*w.x+V((0,0,w.y))).normalized()*s
                if n.dot(e)>.98:return e
def br_uv(p,c):
    if abs(p.normal.y)>.75:return [((q.x+q.z)*.7071,(q.x-q.z)*.7071) for q in c]      # flat faces: diagonal fill, as printed
    return [((q.z if abs(p.normal.x)>abs(p.normal.z) else q.x),q.y) for q in c]
def build():
    at,R=joints();mat('metalblk',(26,26,28),.4,.2);printed()
    c,b,s=cup(),bracket(),screw()
    finish(c,'cup_asa',cup_uv,cup_n);finish(b,'cup_asa',br_uv);finish(s,'metalblk',lambda p,c:[(q.x,q.y) for q in c],ang=38)
    c.data.transform(Matrix(((0,1,0,0),(-1,0,0,AX),(0,0,1,Z0),(0,0,0,1))))                    # cup frame -> kit frame (a turn, no mirror)
    for o,p in((c,(0,(PB+PF)/2,ZS)),(b,(0,0,0)),(s,(0,0,0))):
        o.data.transform(Matrix.Translation(-V(p)));o.data.transform(R.to_4x4());o.matrix_world=Matrix.Translation(at+R@V(p))
    c['late']=2;s['late']=1;return at,R,c,b,s
def check(at,R,c,b,s):
    bpy.context.view_layer.update();bad=0
    def bm_(o,d=V((0,0,0))):
        bm=bmesh.new();bm.from_mesh(o.data);bm.transform(Matrix.Translation(d)@o.matrix_world);return bm
    for o in(c,b,s):
        bm=bm_(o);nm=sum(not e.is_manifold for e in bm.edges);lv=[v for v in bm.verts if not v.is_manifold];seen=set();parts=0
        for v in bm.verts:
            if v in seen:continue
            parts+=1;st=[v];seen.add(v)
            while st:
                for e in st.pop().link_edges:
                    w=e.other_vert([x for x in e.verts if x in seen][0])
                    for w in e.verts:
                        if w not in seen:seen.add(w);st.append(w)
        print(f'MESH {o.name}: {len(bm.verts)} vertices, {sum(len(f.verts)-2 for f in bm.faces)} triangles, open or shared edges {nm}, bad vertices {len(lv)}, pieces {parts}, volume {bm.calc_volume():.2f}');bad+=nm+len(lv)+parts-1;bm.free()
    u=R@V((0,0,1));out=R@V((0,1,0));T={o:BVHTree.FromBMesh(bm_(o)) for o in(b,s)};P=[b.matrix_world@v.co for v in b.data.vertices];res=[]
    for k in range(33):
        d=u*(k*.25);t=BVHTree.FromBMesh(bm_(c,d));res.append((k*.25,len(t.overlap(T[b])),len(t.overlap(T[s])),min(t.find_nearest(p)[3] for p in P)))
    print('SLIDE lift, crossings with bracket, with screw, nearest gap:',*(f'{a:.2f}:{x}/{y}/{g:.3f}' for a,x,y,g in res));bad+=sum(r[1]+r[2] for r in res)
    n=len(T[b].overlap(T[s]));print('SCREW crossings with bracket',n);bad+=n
    print('CUP nearest to console plane %.3f'%min((c.matrix_world@v.co-at).dot(out) for v in c.data.vertices),' BRACKET above hole edge, behind plane %.3f'%min((b.matrix_world@v.co-at).dot(out) for v in b.data.vertices))
    for o in(c,b,s):
        q=[R.transposed()@(o.matrix_world@v.co-at) for v in o.data.vertices];print('SIZE',o.name,'rear-front, out, up:',*(f'{max(p[i] for p in q)-min(p[i] for p in q):.3f}' for i in range(3)))
    print('CHECK','PASSED' if not bad else f'FAILED {bad}');return bad
if __name__=='__main__':
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    k=build();check(*k)
    os.makedirs(WORK,exist_ok=True);f=WORK+'/x_cupholder.blend';bpy.data.libraries.write(f,set(k[2:]),fake_user=True);print('SAVED',f)
