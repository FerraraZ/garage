"""Radiator support: upper tie bar, two corner panels, side brackets standing on the frame rails, lower bar on two straps welded to the inboard faces of the rails, hood lock.
Every panel is a pressed sheet: outline, pressed features and holes in its own plane, folded edges."""
from start import *
from mathutils.geometry import delaunay_2d_cdt
from csg import cs,spline,poly2,rev
T=.2;SIMP=float(os.environ.get('SIMP','.014'))
# the lamp relay loom of the present model dives through the corner panels at (48.4,-26.3); on the car it goes round their outer edge.
# True = the bolt dish and the dished hole stand where the photo has them, no loom hole
LOOM_ROUND_EDGE=False
# ------------------------------------------------------------- pressing tool
def fillet(P,k=3):
    """corner points (x, y, radius) -> outline with rounded corners"""
    o=[];n=len(P)
    for i in range(n):
        p=np.array(P[i][:2],float);a=np.array(P[i-1][:2],float)-p;b=np.array(P[(i+1)%n][:2],float)-p;r=P[i][2] if len(P[i])>2 else 0
        la,lb=np.linalg.norm(a),np.linalg.norm(b);a/=la;b/=lb;c=math.acos(np.clip(a@b,-1,1))
        if r<=0 or c>math.pi-.02:o.append(tuple(p));continue
        t=min(r/math.tan(c/2),.48*la,.48*lb);r=t*math.tan(c/2);m=a+b;m=p+m/np.linalg.norm(m)*r/math.sin(c/2);u=p+a*t-m;w=p+b*t-m
        A=math.atan2(u[1],u[0]);D=(math.atan2(w[1],w[0])-A+math.pi)%(2*math.pi)-math.pi;q=max(2,int(round(k*abs(D)/(math.pi/2))))
        o+=[(m[0]+r*math.cos(A+D*j/q),m[1]+r*math.sin(A+D*j/q)) for j in range(q+1)]
    return ccw(o)
def ccw(p):
    p=np.array(p,float);x,y=p.T;return p if (x*np.roll(y,-1)-y*np.roll(x,-1)).sum()>0 else p[::-1]
def nrm(p):
    t=np.roll(p,-1,0)-p;t/=np.maximum(np.linalg.norm(t,axis=1),1e-9)[:,None];n=np.c_[t[:,1],-t[:,0]];m=n+np.roll(n,1,0);m/=np.linalg.norm(m,axis=1)[:,None]
    return m/np.maximum((m*n).sum(1),.6)[:,None]
def grow(p,d):return ccw(p)+nrm(ccw(p))*(d if np.isscalar(d) else np.asarray(d)[:,None])
def dense(p,L):
    o=[]
    for a,b in zip(p,np.roll(p,-1,0)):
        k=max(1,int(np.ceil(np.linalg.norm(b-a)/L)));o+=[a+(b-a)*j/k for j in range(k)]
    return np.array(o)
def circ(x,y,r,n=16):return np.array([(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n)) for i in range(n)])
def slot(x,y,w,l,a=0,n=4):
    """rounded slot l long, w wide, turned by a degrees"""
    c=[(sx*(l-w)/2+w/2*math.cos(math.radians(q+180*i/n)),w/2*math.sin(math.radians(q+180*i/n))) for sx,q in((1,-90),(-1,90)) for i in range(n+1)];a=math.radians(a)
    return ccw([(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a)) for u,v in c])
def press(outline,base,fold=None,feats=(),holes=(),t=T,lines=(),to=None,L=1.6,hold=1,bend=(38,90)):
    """outline: outer extent of the panel. base: height of the outer face, number or f(x,y).
    fold(x,y)->(bend radius, depth below the face) of the edge, None = raw edge. feats: (outline, height, width of its wall). holes: (outline, lip depth).
    to: maps (u,v,w) to world; default plan view"""
    o=dense(ccw(outline),L);bf=base if callable(base) else (lambda x,y:np.full(len(x),float(base)))
    R=[fold(*p) if fold else (0,0) for p in o];r=np.array([a for a,_ in R]);ring=grow(o,-r)
    feats=[(dense(ccw(f),2.8),h,w) for f,h,w in feats];hs=[]
    for f,d in holes:e=.14 if d else 0;hs.append((grow(f,e),d,e))
    def H(x,y):
        z=np.array(bf(x,y),float);u=np.c_[x,y]
        for f,h,w in feats:
            s=np.clip(-poly2(u,f)/w,0,1);z=z+h*s*s*(3-2*s)
        return z
    V2=[];E=[]
    def add(p,closed=True):
        i=len(V2);V2.extend(V(q) for q in p);n=len(p);E.extend((i+j,i+(j+1)%n) for j in range(n if closed else n-1))
    add(ring);add(grow(ring,-.22))
    for h,_,e in hs:add(h);add(grow(h,.16))
    for f,h,w in feats:
        for s in(-.13/w,0,.45,1):add(grow(f,-s*w))
    for l in lines:add([np.array(a) for a in l],False)
    lo,hi=ring.min(0),ring.max(0);D=2.5;q=np.array([(x+(j%2)*D/2,y) for j,y in enumerate(np.arange(lo[1]+.7,hi[1],D*.8)) for x in np.arange(lo[0]+.7,hi[0],D)])      # evenly spread points on the flats
    k=poly2(q,ring)<-.8
    for h in [a for a,_,_ in hs]+[a for a,_,_ in feats]:k&=abs(poly2(q,h))>.8
    for l in lines:
        for a,b in zip(l[:-1],l[1:]):a,b=np.array(a),np.array(b);u=np.clip((q-a)@(b-a)/((b-a)@(b-a)),0,1);k&=np.linalg.norm(q-a-u[:,None]*(b-a),axis=1)>.6
    V2.extend(V(p) for p in q[k])
    v,_,f,*_=delaunay_2d_cdt(V2,E,[],0,1e-5);v=np.array([tuple(q) for q in v]);f=np.array([tuple(q) for q in f])
    c=v[f].mean(1);k=poly2(c,ring)<0
    for h,_,_e in hs:k&=poly2(c,h)>0
    f=f[k];a=v[f];ar=(a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,1,1]-a[:,0,1])*(a[:,2,0]-a[:,0,0]);f[ar<0]=f[ar<0][:,::-1]
    jit=.0025*np.sin(v[:,0]*17+v[:,1]*31)**2*hold;z=H(v[:,0],v[:,1])-jit;P=[tuple(q) for q in np.c_[v,z]];F=[tuple(q) for q in f] # a hair of unevenness keeps the holding rings beside the folds through the unions
    ed=set();[ed.update(((q[0],q[1]),(q[1],q[2]),(q[2],q[0]))) for q in F];nx={a:b for a,b in ed if (b,a) not in ed}
    free=[]
    while nx:
        s=next(iter(nx));l=[s];n=nx.pop(s)
        while n!=s:l.append(n);n=nx.pop(n)
        p=v[l];n2=nrm(p);outer=abs(poly2(p[:1],ring)[0])<1e-3;prof=[]
        if outer:
            for q in p:
                i=np.argmin(np.linalg.norm(ring-q,axis=1));prof.append(R[i])
            if max(d for _,d in prof)==0:free.append(l);continue
            A=[(math.sin(g),1-math.cos(g)) for g in np.radians(bend)]
            rows=[[(a*rr,b*rr) if d else (a*1e-3,b*1e-3) for rr,d in prof] for a,b in A]+[[(rr,max(d,rr+.01)) if d else (1e-3,2e-3) for rr,d in prof]]
        else:
            h=min(hs,key=lambda h:abs(poly2(p[:1],h[0])[0]));d,e=h[1:]
            if not d:free.append(l);continue
            rows=[[(e*a,e*b)]*len(l) for a,b in((.6,.2),)]+[[(e,e if d>.42 else d)]*len(l)]+([[(e,d)]*len(l)] if d>.42 else [])
        last=l
        for row in rows:
            i=len(P);P+=[(q[0]+m[0]*(a-w),q[1]+m[1]*(a-w),P[j][2]-b-w) for q,m,(a,b),j in zip(p,n2,row,l) for w in(0,)];cur=list(range(i,i+len(l)))
            for j in range(len(l)):
                a,b=last[j],last[(j+1)%len(l)];c_,d_=cur[j],cur[(j+1)%len(l)];F+=[(b,a,c_),(b,c_,d_)]
            last=cur
        free.append(last)
    P=np.array(P);F=np.array(F);n=np.zeros_like(P);g=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);g/=np.maximum(np.linalg.norm(g,axis=1),1e-12)[:,None]
    e=P[F]
    for j in range(3):
        a=e[:,(j+1)%3]-e[:,j];b=e[:,(j+2)%3]-e[:,j];w=np.arccos(np.clip((a*b).sum(1)/np.maximum(np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1),1e-12),-1,1));np.add.at(n,F[:,j],g*w[:,None])
    n/=np.maximum(np.linalg.norm(n,axis=1),1e-9)[:,None];N=len(P);n[n[:,2]>.9985]=(0,0,1);P0=P.copy();P0[:len(jit),2]+=jit;Q=np.vstack([P,P0-n*t]);W=[F,F[:,::-1]+N]   # the back is left plain
    for l in free:
        for a,b in zip(l,l[1:]+l[:1]):W.append(np.array([(b,a,a+N),(b,a+N,b+N)]))
    if to:Q=np.array([to(*q) for q in Q])
    W=np.vstack(W)
    if (np.cross(Q[W[:,1]],Q[W[:,2]])*Q[W[:,0]]).sum()<0:W=W[:,::-1]
    m=m3.Mesh64(Q,W.astype('uint64'));m.merge();s=M(m);assert not s.is_empty(),s.status();return s
def strip(pro,x0,x1,t,axis=0,mat=None):
    """flat bar bent along pro [(a,z)], from x0 to x1 along the other axis. The face is on the left of the way"""
    pro=spline_c(pro);rows=[[((x,a,z) if axis==0 else (a,x,z)) for a,z in pro] for x in(x0,x1)];g=sheet(rows,t);return paint(g,mat) if mat else g
def spline_c(P):return [tuple(p) for p in fillet_open(P)]
def fillet_open(P,k=4):
    o=[np.array(P[0][:2],float)]
    for i in range(1,len(P)-1):
        p=np.array(P[i][:2],float);a=np.array(P[i-1][:2],float)-p;b=np.array(P[i+1][:2],float)-p;r=P[i][2] if len(P[i])>2 else .35;la,lb=np.linalg.norm(a),np.linalg.norm(b);a/=la;b/=lb
        c=math.acos(np.clip(a@b,-1,1));t=min(r/math.tan(c/2),.45*la,.45*lb);o+=[(1-s)**2*(p+a*t)+2*s*(1-s)*p+s*s*(p+b*t) for s in np.linspace(0,1,k+1)]
    return o+[np.array(P[-1][:2],float)]
def weld(p,d=(0,0,1)):
    p=np.array(p,float);d=np.array(d,float);return rod(p-d*.03,p+d*.04,.32,7,.24)
lerp=lambda a,xs,ys:float(np.interp(a,xs,ys))
def smooth(x,a,b):s=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return s*s*(3-2*s)
BOLTAT=[]                                                  # seat and way out of every fastener of this part
seat=lambda p,d:BOLTAT.append(([round(float(x),3) for x in p],[float(x) for x in d]))
def hexnut(p,d,r=.55,h=.33):
    p=np.array(p,float);d=np.array(d,float);q=lambda a:p+d*a
    return paint(union([rod(q(.0),q(.18*r),r*1.36,18),rod(q(.1*r),q(1.2*r),r,6),rod(q(1.2*r),q(1.34*r),r,6,r*.82)])-rod(q(-1),q(2),h,12),'zinc')
def screw(p,d,r,L=0,mat='zinc',sh=.25):
    """flange bolt seated flat on p, shank L long into a real hole"""
    seat(p,d);p=np.array(p,float);d=np.array(d,float);g=csg.bolt(p+d*(.05*r+.012),d,r,mat=mat);return union([g,paint(rod(p-d*L,p+d*.05,sh,12),mat)]) if L else g
def joint(i):
    """seat point, way out of this part, radius of the hole for the neighbour's bolt or stud"""
    return np.array(at(i),float),np.array(axis(i),float),float(np.max(size(i)))/2+.02
def weldnut(p,d,r,t=T,h=.5):
    """nut welded to the back of a sheet t thick whose seat p faces d; r: radius of the bore"""
    q=lambda a:p-d*a
    return paint(union([rod(q(t-.03),q(t+.12),r+.36,18),rod(q(t+.05),q(t+h),r+.24,6),rod(q(t+h),q(t+h+.06),r+.24,6,r+.14)])-rod(q(0),q(t+h+.5),r,14),'zinc')
def stitches(P,d,r=.17):
    """short weld beads: P = [(a, b)], raised r, d = the way out of the seam"""
    d=np.array(d,float);o=[]
    for a,b in P:a,b=np.array(a,float)+d*.04,np.array(b,float)+d*.04;o.append(pipe([a,a+(b-a)*.12,b-(b-a)*.12,b],lambda t:.09 if t in(0,1) else r,7,1,True))
    return o
def tidy(o,L=2.985):
    """even triangles on the flat faces instead of slivers: every flat field is filled again round a few points inside"""
    import bmesh
    from mathutils.geometry import delaunay_2d_cdt
    bm=bmesh.new();bm.from_mesh(o.data)
    flat=lambda e:len(e.link_faces)==2 and e.link_faces[0].material_index==e.link_faces[1].material_index and e.link_faces[0].normal.dot(e.link_faces[1].normal)>1-2e-6
    from bmesh.utils import edge_split,face_split
    todo=[e for e in bm.edges if e.calc_length()>L and not flat(e)]
    while todo:
        e=todo.pop();F_=[(f,next(v for v in f.verts if v not in e.verts)) for f in e.link_faces];ne,v=edge_split(e,e.verts[0],1/math.ceil(e.calc_length()/L))
        for f,q in F_:face_split(f,v,q)
        todo+=[k for k in(e,ne) if k.calc_length()>L]
    bm.faces.index_update();bm.verts.index_update();bm.normal_update();seen=set();kill=[];new=[];kept=0
    for f0 in sorted(bm.faces,key=lambda f:-f.calc_area()):
        if f0.index in seen:continue
        n=f0.normal.copy();c0=f0.verts[0].co.copy();R=[f0];seen.add(f0.index);i=0
        while i<len(R):
            for e in R[i].edges:
                if len(e.link_faces)!=2:continue
                for q in e.link_faces:
                    if q.index not in seen and q.material_index==f0.material_index and q.normal.dot(n)>1-4e-6 and all(abs((v.co-c0).dot(n))<.004 for v in q.verts):seen.add(q.index);R.append(q)
            i+=1
        if len(R)<4:continue
        S={q.index for q in R};B=[e for q in R for e in q.edges if any(k.index not in S for k in e.link_faces)];u=n.orthogonal().normalized();w=n.cross(u)
        vs=list({v for e in B for v in e.verts});ix={v:i for i,v in enumerate(vs)};P=[V(((v.co-c0).dot(u),(v.co-c0).dot(w))) for v in vs];area=sum(q.calc_area() for q in R)
        sg=np.array([(*P[ix[e.verts[0]]],*P[ix[e.verts[1]]]) for e in B],float)
        rim={(min(a,b),max(a,b)) for a,b in((ix[e.verts[0]],ix[e.verts[1]]) for e in B)}
        def odd(m):                                                                    # inside the field, not in one of its holes
            a=(sg[:,1]>m.y)!=(sg[:,3]>m.y);q=sg[a];return int((q[:,0]+(m.y-q[:,1])*(q[:,2]-q[:,0])/(q[:,3]-q[:,1])>m.x).sum())%2
        def fill(X):
            r=delaunay_2d_cdt(P+X,[(ix[e.verts[0]],ix[e.verts[1]]) for e in B],[],1,1e-6);co=r[0];T_=[tuple(k) for k in r[2]];ar=[abs((co[b]-co[a]).cross(co[c]-co[a]))/2 for a,b,c in T_]
            nb={}
            for i,k in enumerate(T_):
                for a,b in zip(k,k[1:]+k[:1]):nb.setdefault((min(a,b),max(a,b)),[]).append(i)
            done=set();t=[];A=0
            for i in range(len(T_)):                                                   # patches between the outlines: the field itself, or one of its holes
                if i in done:continue
                Q=[i];done.add(i)
                for j in Q:
                    k=T_[j]
                    for a,b in zip(k,k[1:]+k[:1]):
                        e=(min(a,b),max(a,b))
                        if e not in rim:
                            for h in nb[e]:
                                if h not in done:done.add(h);Q.append(h)
                k=T_[max(Q,key=lambda j:ar[j])]
                if odd((co[k[0]]+co[k[1]]+co[k[2]])/3):t+=[T_[j] for j in Q];A+=sum(ar[j] for j in Q)
            return r[0],t,r[3],abs(A-area)<2e-3*area+1e-4
        X=[];lo=[min(p[i] for p in P) for i in(0,1)];hi=[max(p[i] for p in P) for i in(0,1)];h=2.6
        a_,b_=sg[:,:2],sg[:,2:]
        for j in range(1,int((hi[1]-lo[1])/h/.866)+1):
            for i in range(int((hi[0]-lo[0])/h)+2):
                m=V((lo[0]+h*(i+.5*(j%2)),lo[1]+h*.866*j));q=np.array(m);d=b_-a_;t=np.clip(((q-a_)*d).sum(1)/np.maximum((d*d).sum(1),1e-12),0,1)
                if np.hypot(*(a_+d*t[:,None]-q).T).min()>1.3 and odd(m):X.append(m)
        for _ in range(12):
            co,t,og,ok=fill(X)
            if not ok:break
            far=sorted(((co[a]-co[b]).length,(co[a]+co[b])/2) for q in t for a,b in zip(q,q[1:]+q[:1]) if a<b and (co[a]-co[b]).length>L)[::-1];add=[]
            for _,m in far:
                if all((m-q).length>L*.85 for q in add):add.append(m)
            if not add:break
            X+=add
        use={}
        for q in t:
            for a,b in zip(q,q[1:]+q[:1]):k=(min(a,b),max(a,b));use[k]=use.get(k,0)+1
        ok=ok and {k for k,c in use.items() if c==1}==rim
        if not ok or len(co)!=len(P)+len(X) or any(len(k)!=1 for k in og):kept+=1;continue
        nv=[None]*len(co)
        for i,k in enumerate(og):nv[i]=vs[k[0]] if k[0]<len(P) else bm.verts.new(c0+u*co[i].x+w*co[i].y)
        kill+=R;new+=[([nv[a] for a in q],n,f0.material_index) for q in t]
    bmesh.ops.delete(bm,geom=kill,context='FACES_ONLY')
    for v,n,m in new:
        f=bm.faces.new(v);f.normal_update()
        if f.normal.dot(n)<0:f.normal_flip()
        f.material_index=m;f.smooth=True
    bmesh.ops.delete(bm,geom=[e for e in bm.edges if not e.link_faces],context='EDGES')
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    print('fields left as they were',kept,'open edges',sum(len(e.link_faces)!=2 for e in bm.edges))
    me=o.data;bm.to_mesh(me);bm.free();me.update();me.set_sharp_from_angle(angle=math.radians(36));uv=me.uv_layers[0]
    for f in me.polygons:
        k=me.materials[f.material_index].get('uvs',.18);i=max(range(3),key=lambda i:abs(f.normal[i]))
        for j in f.loop_indices:p=me.vertices[me.loops[j].vertex_index].co;uv.data[j].uv=(p[(i+1)%3]*k,p[(i+2)%3]*k)
    return o
G=[];B=[]                                                  # solids of the support, fasteners
add=lambda *g:G.extend(g)
# ------------------------------------------------------------- upper tie bar
BZ=at('body.radiator_mounts.1').z                          # its top face
REAR=[(-37.6,-32.95),(-30.9,-33.1),(-23,-33.05),(-11.6,-32.95),(5.2,-32.85),(16.1,-33.35),(27.4,-34.1),(33,-34.5),(37.6,-34.8)]
FRONT=[(35.9,-42.85),(34.6,-42.9),(28.2,-43.15),(24,-43.2),(22,-42.7),(20,-41.95),(17,-42.0),(13.2,-42.1),(8.2,-41.95),(4.6,-41.55),(.4,-41.5),(-.5,-41.2),(-1.2,-40.88),(-1.9,-40.75),(-3.4,-40.75),(-4.1,-40.9),(-4.9,-41.3),(-5.8,-41.58),(-10.2,-41.7),(-16.8,-41.6),(-19.8,-41.25),(-22.3,-41.35),(-24.6,-42.1),(-27.2,-42.5),(-33.5,-42.2),(-35.35,-42.0),(-36.0,-41.9)]
ry=lambda x:np.interp(x,*zip(*REAR))
fy=lambda x:np.interp(x,*zip(*sorted(FRONT)))
STEP_Y=lambda x:-39.9-.012*np.asarray(x)+.75*np.exp(-((np.asarray(x)+2.65)/2.4)**4)              # front shelf .2 lower, the crease runs under the loom
def bar_z(x,y):return BZ-.2*smooth(-(np.asarray(y)-STEP_Y(x)),0,.6)
def bar_fold(x,y):
    if abs(x)>35.7 and -42.7+.3*(x<0)<y<-35.2+1.4*(x<0) or abs(x)>37.4:return .0,0
    return (.75,2.6) if y>-37 else (.45,1.9)
xs=np.r_[np.linspace(-37.5,-7,4),np.linspace(-5.4,.1,7),np.linspace(2,37.5,4)]
lines=[[(x,STEP_Y(x)-d) for x in xs] for d in(-.12,.08,.5,.72)]
feats=[(fillet([(12.9,-39.5,.7),(19.3,-39.6,.7),(19.6,-41.0,.6),(18.6,-41.25,.6),(13.3,-41.2,.6)]),.22,.35),
       (fillet([(-23.6,-38.9,.6),(-17.2,-38.8,.6),(-17.4,-40.45,.6),(-23.2,-40.5,.6)]),.22,.35),
       (circ(17.6,-40.4,.62,16),-.1,.16),(circ(-21.6,-39.7,.62,16),-.1,.16)]
holes=[(circ(-27.2,-41.1,.62),.4),(circ(-5.75,-40.28,.5,14),.3),(circ(1.75,-40.28,.45,14),.3),(slot(24,-42.0,.8,1.5,-6),.4),(slot(14.8,-40.35,.5,1.15,90),0),(slot(-19,-39.7,.45,1.2,90),0),(circ(-29.7,-35.3,.2,10),0),(circ(26,-36.5,.2,10),0),(circ(33.2,-40.9,.45,12),.3),(circ(-33.6,-40.7,.45,12),.3)]
for i in(1,2):p,_,r_=joint(f'body.radiator_mounts_nuts.{i}');holes.append((circ(p[0],p[1],r_,18),0))         # studs of the radiator brackets
add(press(np.array([(x,y) for x,y in REAR]+FRONT),bar_z,bar_fold,feats,holes,T,lines,None,2.6))
# closing channel under the bar, welded to both folded edges
def hat(x):
    a,b=ry(x)-.78,max(fy(x)+.9,-41.0);return [(a,-17.3),(a-.05,-19.1),(a-.45,-19.5),(b+.45,-19.5),(b+.05,-19.1),(b-.05,-15.95)]
g=sheet([[(x,)+q for q in hat(x)] for x in np.linspace(-35.6,35.6,26)],-T)
g=cut(g,[rod((x,(ry(x)+fy(x))/2+d,-21),(x,(ry(x)+fy(x))/2+d,-18),r,18) for x,d,r in((-33,0,1.1),(-22,2.4,.5),(-14,0,1.3),(-4,2.4,.5),(3,0,1.1),(12,2.4,.5),(20,0,1.3),(33,0,1.1))]);add(paint(g,'bodydk'))
for s in(1,-1):y=fy(s*35.7);y0,y1=float(y)+.35,float(ry(s*35.7))-.65;add(prism([(y0,-15.9),(y0,-17.8),(-41.0,-18.8),(y1,-18.8),(y1,-15.9)],.2,(s*35.9-.1,0,0),(1,0,0),(0,1,0)))        # end walls
for x in np.arange(-35,36,7.0):add(paint(weld((x,ry(x)+.02,-17.6),(0,1,0)),'body'))
# ------------------------------------------------------------- corner panels
PZ=-13.6
ARM={1:dict(out=[(35.9,-42.4),(36.8,-42.37),(37.4,-42.35),(37.9,-42.33),(38.5,-42.31),(39.3,-42.29),(41.2,-42.25),(42.35,-41.6),(42.65,-40.2),(43.1,-37.6),(44.4,-35.0),(46.7,-32.6),(49.4,-30.2),(53.4,-26.6),(56.6,-24.4),(60.1,-22.7),(65,-20.8),(67.6,-19.7),(69.3,-18.8),(69.85,-18.1),(69.95,-17.0)],inn=[(60.4,-15.2),(57.6,-17.2),(52.9,-20.2),(48.2,-23.8),(43.6,-27.6),(40.5,-30.4),(38.2,-32.9),(36.8,-34.5)],end=35.5),
    -1:dict(out=[(36.7,-42.1),(37.3,-42.15),(37.8,-42.2),(38.4,-42.22),(39.2,-42.25),(41.2,-42.25),(42.35,-41.6),(42.65,-40.2),(43.2,-37.8),(44.5,-35.4),(46.5,-33.3),(49.2,-30.8),(52.7,-27.4),(57,-23.6),(61,-21.0),(66,-19),(67.8,-18.3),(69.3,-17.6),(69.85,-16.9),(69.95,-15.9)],inn=[(60.6,-15.0),(57.6,-16.6),(53.0,-20.0),(49.3,-22.8),(44.2,-27.5),(40.1,-31.3),(38.0,-32.8),(36.8,-33.9)],end=36.3)}
XF=69.95                                                    # the outer skin passes here in front of the inner fender
def pan(s,i,x0,x1,front,out,top):
    """pressed tab under the corner panel: flat underside on the joint plane, edges turned up, the rear one lapped on the panel's front edge. x0..x1, front: its outline; top: how far the rear edge goes up"""
    p,d,r=joint(i);ax=abs(p[0]);zs=float(p[2]);e=np.array(out);e=e[np.r_[True,np.diff(e[:,0])>0]]
    ye=lambda x:float(np.interp(x,e[:,0],e[:,1]));raw=x1>XF-.1;xr=x1-.95 if raw else x1;rear=[(x,ye(x)+.03) for x in np.linspace(x0,xr,6)]+([(x1,ye(xr)-1.1)] if raw else []);ym=float(p[1])
    o=fillet([(s*x,y) for x,y in rear]+[(s*x1,front,.8),(s*x0,front,.8)],4)
    def pf(x,y):
        a=abs(x)
        if x0-.01<=a<=xr+.01 and abs(y-ye(a)-.03)<.12:return .35,top
        if raw and a>xr+.01 and y>front+.1:return 0,0
        return .35,.6
    mid=(ye(ax)+ym+1.3)/2;b=slot(p[0],mid,1.1,min(3.0,x1-x0-1.6),0)
    g=press(o,-zs,pf,[(b,-.2,.3)],[(circ(p[0],p[1],r,16),0)],T,[],lambda u,v,w:(u,v,-w),1.1,0)
    w=[]
    for x in np.linspace(x0+.75,xr-(.4 if raw else .75),3):t=np.array([.1,ye(x+.05)-ye(x-.05)]);t/=np.linalg.norm(t);n=np.array([t[1]*s,-t[0]]);q=np.array([s*x,ye(x)+.03])+n*T;w.append(weld((*q,zs+top-.42),(*n,0)))
    return union([g,weldnut(p,d,r)]+w)
for s in(1,-1):
    A=ARM[s];OUT=[tuple(q) for q in spline(A['out'],2)];wall=ledge(s,-14)[0];X1=wall+5.5;Lz=ledge(s,-14)[1]
    o=[(A['end'],-34.6 if s>0 else -34.0),(A['end'],A['out'][0][1]+.05)]+OUT+[(XF,-14),(61.6,-14)]+[tuple(q) for q in spline(A['inn'],2)]
    o=[(s*x,y) for x,y in o]
    xa=A['end']+(1.5 if s>0 else .95);xe=lambda y:40.4-1.75*(1-smooth(y,-38.9,-36.4))                              # rise from the bar to the panel, steeper in front of the pad for the lamp's inner tab
    def pz(x,y):return PZ-(PZ-BZ-T+.02)*(1-smooth((np.abs(x)-xa)/(xe(y)-xa),0,1))
    def pf(x,y,s=s):
        a=abs(x)
        if a<A['end']+.3 or y>-14.3:return 0,0
        lift=float(pz(np.array([x]),y)[0])-BZ
        r=.38 if a<39 else .5
        return r,max(lift+.25,1.15 if a>41 else 0,r+.02)
    hl,ft=[],[]
    if s>0:ARMP=cs(grow(o,-.75)).extrude(4).translate((0,0,-17))
    big=(47.3,-28.0,1.95) if s>0 else (-50.1,-26.0,1.95)
    if not LOOM_ROUND_EDGE:
        big=(45.0,-29.6,1.55) if s>0 else (-52.4,-24.2,1.7);c=(s*(48.15 if s>0 else 48.5),-26.5);h=slot(c[0],c[1],3.0,4.9,90,5);hl.append((h,.35));ft.append((grow(h,1.0),.18,.35))
        add(paint(press(grow(h,.6),PZ+.36,lambda x,y:(.2,.34),[],[(grow(h,-.12),.42)],.14,(),None,1.6,0),'rubber'))
    if s>0:
        stop=(59.8,-19.1);ft+=[(circ(*stop,2.5,16),-.35,.7),(circ(big[0],big[1],big[2],18),-.4,.6)]
        ov=fillet([(41.0,-31.2,.8),(42.9,-30.7,.8),(44.0,-33.3,.8),(42.6,-34.3,.8),(41.3,-33.3,.8)]) if LOOM_ROUND_EDGE else fillet([(40.3,-32.3,.75),(42.0,-31.3,.75),(43.5,-33.6,.75),(42.5,-34.5,.75),(41.2,-34.2,.75)])
        ft.append((ov,.3,.35));c=ov.mean(0);hl+=[(circ(c[0]-.45,c[1]+.75,.36,14),.3),(slot(c[0]+.4,c[1]-.75,.55,1.05,75),0),(circ(*stop,.75),0)]
        dots=[(52.3,-24.9),(39.9,-33.9),(58.0,-23.0)]
    else:
        stop=(-60.4,-18.3);ft+=[(circ(*stop,2.4,16),-.35,.7),(circ(big[0],big[1],big[2],18),-.45,.6)]
        hl+=[(circ(big[0],big[1],.72,18),.3),(circ(*stop,.75),0)];dots=[(-55.6,-21.6),(-42.4,-31.8)]
    ft.append((slot(s*66.6,-16.6,1.3,5.0,s*20),-.25,.4))
    if s>0:hl.append((circ(big[0],big[1],.4,14),0))
    ls=[[(s*float(xa+(xe(y)-xa)*k),y) for y in(-44,-41.5,-38.9,-38.1,-37.4,-36.4,-32)] for k in(0,.2,.5,.8,1)]
    p,d,r=joint('headlamps.bolts.%d'%(4 if s>0 else 3));hl.append((circ(p[0],p[1],r,16),0));add(weldnut(p,d,r))        # pad for the lamp's inner tab
    g=press(o,pz,pf,ft,hl,T,ls,None,2.9)
    # joggle where the panel laps over the bar, and its row of welds
    add(g);[add(weld((s*(A['end']+(.6 if s>0 else .47)),y,BZ+T-.02))) for y in np.linspace(-41.2,-35.6,4)]
    for d in dots:add(rev([(0,.09),(.24,.07),(.36,.0),(.36,-.1),(0,-.1)],(*d,PZ),(0,0,1),14))
    # rear edge: turned up against the inner fender and over its ledge
    x0,x1=61.4,X1-.3
    lo=[[(s*x,y,z) for y,z in spline_c([(-15.0,PZ-.04),(-14.0,PZ-.04,.5),(-14.0,Lz+.25)])] for x in(x0,wall-.4)];hi=[[(s*x,y,z) for y,z in spline_c([(-15.0,PZ-.04),(-14.0,PZ-.04,.5),(-14.0,Lz+.25,.3),(-13.72,Lz+.25)])] for x in(wall-.8,x1)]
    g=union([sheet(lo,T if s>0 else -T),sheet(hi,T if s>0 else -T)])-M.cube((9,3,3)).translate((XF if s>0 else -XF-9,-14.2-3,-15))-M.cube((9,3,2)).translate((XF if s>0 else -XF-9,-15,-15.4))   # outboard only the upright flange on the inner fender goes on
    # sloping inner corner of the turned-up edge
    w=cs([(s*(x0-1),-12.4),(s*(wall-2.2),Lz+.6),(s*(x0-1),Lz+.6)]).extrude(3).transform(np.array([[1,0,0,0],[0,0,-1,-12.5],[0,1,0,0]],float));add(g-w)
    for x in np.arange(63.2,X1-1,3.4):add(weld((s*x,-14-T,PZ+1.5),(0,-1,0)))
    # rubber stop in its dish: base ring, body, square head
    a=(*stop,PZ-.35);tw=1 if s>0 else 0
    add(paint(union([rev([(0,-.7),(.7,-.7),(.95,-.45),(.95,-.21),(.72,-.2),(.72,-.02),(1.45,-.02),(1.45,.22),(1.25,.36),(1.0,.36),(.98,1.0),(.86,1.15),(0,1.15)],a,(0,0,1),12),prism(fillet([(-.8,-.8,.2),(.8,-.8,.2),(.8,.8,.2),(-.8,.8,.2)],2),.75,(a[0],a[1],a[2]+1.05),(0,0,1),(1,.35,0),.12)]),'rubber'))
    if s>0:
        zb=PZ-.4;B.append(screw((big[0],big[1],zb),(0,0,1),.62,1.2,'zinc',.32));add(paint(rod((big[0],big[1],zb-T-.55),(big[0],big[1],zb-T+.03),.75,6)-rod((big[0],big[1],zb-2),(big[0],big[1],zb+1),.4,14),'zinc'))
        # clip for the hood stay: two screws, folded strap, hook
        a,b=np.array((51.3,-22.7,PZ)),np.array((55.0,-22.0,PZ));c=(a+b)/2
        add(paint(prism([(q[0]-c[0],q[1]-c[1]) for q in csg.disc_outline([(*a[:2],.72),(*b[:2],.72)],20)],.18,(c[0],c[1],PZ-.02),(0,0,1),(1,0,0),.04),'metalblk'),
            paint(pipe([(53.0,-23.6,PZ+.1),(53.0,-23.3,PZ+.75),(53.05,-22.4,PZ+1.15),(53.2,-21.5,PZ+.8),(53.25,-21.25,PZ+.05)],.24,8,4),'metalblk'),paint(pipe([(55.0,-22.9,PZ+.1),(55.5,-23.3,PZ+.35),(56.0,-23.1,PZ+.75)],.17,8,3),'metalblk'))
        for q in(a,b):B.append(screw((q[0],q[1],PZ+.16),(0,0,1),.5,.9,'metalblk'));G[:]=[cut(p,[rod((q[0],q[1],-15),(q[0],q[1],PZ+.4),.31,12)]) if p.bounding_box()[0]<q[0]<p.bounding_box()[3] and p.bounding_box()[5]<-10 and p.bounding_box()[1]<q[1]<p.bounding_box()[4] else p for p in G]
    # two tabs below the front edge for the lamp's middle and outer tab
    add(pan(s,'headlamps.bolts.%d'%(2 if s>0 else 1),53.35,58.75,-30.75,OUT,1.75),pan(s,'headlamps.bolts.%d'%(6 if s>0 else 5),66.4,XF,-25.6,OUT,1.75))
# bracket for the charge air pipe under the left corner panel
j=at('body.air_pipe_3.1');g=strip([(40.6,PZ-T-.0),(41.4,PZ-T-.0,.3),(41.7,j.z,.4),(46.55,j.z,.4),(46.8,PZ-T,.3),(47.3,PZ-T)],-33.3,-30.0,T,1);g=g^union([ARMP,M.cube((30,30,.6)).translate((30,-45,-16.5))]);add(g)
# ------------------------------------------------------------- tape over the bar (two strips), taken up where the loom rests on it
for k,(p,q) in enumerate((((-12.7,-33.6),(-10.0,-39.85)),((10.4,-33.9),(8.35,-41.75)))):
    j=at('body.headlamp_relay_harness_fittings.%d'%(2-k));p,q=np.array(p),np.array(q);m=np.array((j.x,j.y));R=[]
    for y in np.r_[np.linspace(p[1],m[1]+1.9,4),m[1]+np.array((1.4,1.0,.7,.45,0,-.45,-.7,-1.0,-1.3)),np.linspace(m[1]-1.5,q[1],3)[1:]]:
        if y<q[1]:continue
        x=np.interp(y,(q[1],m[1],p[1]),(q[0],m[0],p[0]));h=(j.z-BZ-.07)*(1-smooth(abs(y-m[1]),.45,1.35));R.append([(x+w,y+.12*w,float(bar_z(x,y))+.07+h+.02*math.sin(5*x+3*y+w)*(abs(y-m[1])>.9)) for w in(-1,-.94,.0,.94,1)])
    R=np.array(R);R[:,0,2]=R[:,1,2];lo=R.copy();lo[:,:,2]=np.minimum(bar_z(R[:,:,0],R[:,:,1])-.05,99);a,b=R.shape[:2];v=np.vstack([R.reshape(-1,3),lo.reshape(-1,3)])
    g=union([M.hull_points(np.vstack([R[i:i+2,c:c+2].reshape(-1,3),lo[i:i+2,c:c+2].reshape(-1,3)])) for i in range(a-1) for c in range(b-1)]);add(paint(g,'tapeblk'))
# ------------------------------------------------------------- upright tabs that take the upper edge of the bumper cover
for x in(-32.12,32.12):
    yb=float(max(fy(x)+.9,-41.0));Y,ZT=-46.58,-17.65-T/2
    t=strip([(yb-.02,-15.9),(yb-.02,ZT-1.0,.4),(-43.6,ZT-1.0,.4),(-43.9,ZT,.3),(Y-1.2,ZT)],x-1.2,x+1.2,T)
    add(t-rod((x,Y,-20),(x,Y,-15),.31,14),paint(rod((x,Y,ZT-T/2-.45),(x,Y,ZT-T/2+.02),.55,6)-rod((x,Y,-20),(x,Y,-15),.31,14),'zinc'))
# ------------------------------------------------------------- tabs hanging from the bar, lapped on the front of its closing channel
front=lambda x:float(max(fy(x)+.9,-41.0))
for i in(1,2):                                               # condenser: flat rear face, edges turned forwards, weld nut in front
    p,d,r=joint(f'ac_condenser.bolts.{i}');ys=float(p[1]);yt=front(p[0])+.09
    o=fillet([(p[0]-1.6,-17.5,.5),(p[0]+1.6,-17.5,.5),(p[0]+1.6,-24.0,.8),(p[0]-1.6,-24.0,.8)],4)
    g=press(o,lambda x,z:ys+(yt-ys)*smooth(z,-20.5,-19.7),lambda x,z:(.32,lerp(z,[-20.6,-19.6],[.75,.45])) if z<-18.0 else (0,0),[],[(circ(p[0],p[2],r,16),0)],T,[[(p[0]+a,z) for a in(-1.2,1.2)] for z in(-20.5,-20.1,-19.7)],lambda u,v,w:(u,w,v),1.1,0)
    add(g,weldnut(p,d,r),*[weld((p[0]+a,yt-T,-18.3),(0,-1,0)) for a in(-.8,.8)])
def foot_tab(p,y1,w=1.3,nut=0):
    """angle: down from the bar, foot forwards to y1 with its flat underside at the height of p, both edges turned up"""
    yt=front(p[0])-.11;z=float(p[2]);x=float(p[0]);g=strip([(yt,-17.5),(yt,z+T,.45),(y1,z+T)],x-w,x+w,T)
    o=fillet([(yt+.1,-19.9,0),(yt-.05,-19.9,0),(yt-.6,-20.7,.5),(yt-.6,z+1.75,.8),(yt-1.35,z+.75,.6),(y1+.3,z+.72,.35),(y1,z+.3,.1),(y1,z+T/2,0),(yt-.35,z+T/2,0),(yt+.1,z+.6,0)],3)
    e=[prism(o,T,(x+q,0,0),(1,0,0),(0,1,0),.04) for q in(-w,w-T)]
    k=[weld((x+a,yt,-18.4),(0,-1,0)) for a in(-.7,.7)]
    if nut:g=g-rod((x,p[1],z-1),(x,p[1],z+1),nut,16);k.append(weldnut(np.array(p,float),np.array((0,0,-1.)),nut))
    add(union([g]+e+k))
for i in(1,2):p,_,r=joint(f'charge_air_cooler.bolts.{i}');foot_tab(p,-43.7,nut=r)
p=np.array(at('body.charge_air_cooler_stay'),float);foot_tab(p,-44.6,1.35)
add(*[q for a in(-1,1) for q in stitches([((p[0]+a*1.08,y,p[2]),(p[0]+a*1.08,y+.7,p[2])) for y in(-43.95,-42.95)],(0,0,-1),.12)])   # weld of the stay
# ------------------------------------------------------------- side brackets: pressed arch from the corner panel down to the rail top, open for the air conditioning pipes
rt,rb=RAIL[0,3:];LT=-61.0                                  # top and underside of the rail; LT: top of the lower bar
plane=lambda u,v,w:(u,w,v)
FT=.2                                                      # sheet of the foot plates
def bracket(s,face,o,inn,front,rear,bead,holes):
    """face: |x| of the smooth side; the edges are folded away from it, over the rail. o, inn: outer line and rim of the opening, y z, from the foot of the front leg to that of the rear leg"""
    way=1 if face<43 else -1                                # +1: smooth side inboard, folds outboard
    zf=rt+.03;outl=fillet([(o[0][0],zf,.5)]+o[1:-1]+[(o[-1][0],zf,.5),(inn[-1][0],zf,.5)]+inn[1:-1][::-1]+[(inn[0][0],zf,.5)],4)
    yb0,yb1=o[0][0],o[-1][0];ip=np.array(fillet([(p[0],p[1],p[2] if len(p)>2 else 0) for p in inn]+[(inn[-1][0],-40),(inn[0][0],-40)],4))
    def pf(y,z):
        if abs(poly2(np.array([(y,z)],float),ip)[0])<.06 and z>zf+.35:return .35,.95       # rim of the opening
        if z>-14.25:return .35,1.6 if way<0 else .95
        f=y<-30;return .35,(lerp(z,*front) if f else lerp(z,*rear))
    to=lambda u,v,w:(s*(-w*way),u,v)
    g=press(outl,-way*face,pf,bead,holes,.22,[],to,1.5,0,(38,90))
    y0,y1=yb0-.0,yb1+.0;a,b=sorted((face+.05*way,face+way*6.75))
    a,b=max(a,39.25),min(b,46.05)
    foot=press(fillet([(s*a,y0,.7),(s*b,y0,.7),(s*b,y1,.7),(s*a,y1,.7)]),-rt,lambda u,v:(.2,.42),[],[(circ(s*43.9,y0+3.6,.42,14),0),(circ(s*43.9,y1-1.6,.42,14),0),(slot(s*41.2,y1-3.4,.7,1.5,90),0)],FT,[],lambda u,v,w:(u,v,-w),2.4,0,(38,90))
    x=s*(face+way*1.9);W=[]
    for y in np.arange(yb0+2.6,yb1-1.5,3.0):W.append(((s*b,y,rt+.13),(s*b,y+1.3,rt+.13)))
    for xx in(40.6,43.6):W+=[((s*xx,y0,rt+.13),(s*(xx+1.2),y0,rt+.13)),((s*xx,y1,rt+.13),(s*(xx+1.2),y1,rt+.13))]
    st=stitches(W[:-4],(s*.7,0,.7),.15)+[q for i,e in enumerate(W[-4:]) for q in stitches([e],(0,-.7 if i%2==0 else .7,.7),.15)]
    # spots: through the folds of the legs, and along the arch
    sp=[weld((s*x_,y,rt+FT),(0,0,1)) for x_,y in((42.6,y0+1.0),(40.9,-29.0),(44.6,-29.0),(40.9,-32.6),(44.6,-32.6))]
    return union([g,foot]+st+sp)
def eyelet(g,p,r=.95):
    """hole with a small rolled collar through the front wall"""
    p=np.array(p,float);return union([cut(g,[rod(p-(0,1,0),p+(0,.5,0),r+.08,20)]),rev([(r,.42),(r,.0),(r+.1,-.07),(r+.3,-.04),(r+.36,.03),(r+.2,.1),(r+.16,.42)],p,(0,1,0),20)])
FRONT_L=([-27.5,-25,-21,-17],[6.1,4.6,1.9,1.3]);REAR_L=([-27.5,-25,-21.5,-17],[3.0,2.4,1.3,1.2])
kb=bracket(1,39.2,[(-36.7,0),(-36.7,-21.0,2.0),(-35.7,-13.98,.7),(-31.8,-13.98,.7),(-27.6,-15.4,2.5),(-22.5,-20.6,2.2),(-22.5,0)],
    [(-34.25,0),(-34.25,-17.4,1.3),(-32.4,-16.75,1.2),(-28.6,-18.0,1.5),(-24.75,-21.0+.9,.9),(-24.75,0)],FRONT_L,REAR_L,
    [(slot(-35.45,-22.6,.8,5.2,90),-.22,.24)],[])
add(eyelet(kb,(42.0,-36.7,-25.2)))
# right: the beam ducks under the overflow hose; both air conditioning lines pass through the opening
kb=bracket(-1,39.2,[(-36.7,0),(-36.7,-21.0,2.0),(-35.7,-13.98,.7),(-32.5,-13.98,.7),(-32.1,-17.8,1.4),(-29.6,-18.95,2.0),(-22.4,-18.95,1.7),(-22.4,0)],
    [(-34.25,0),(-34.25,-19.3,1.1),(-32.8,-19.0,.9),(-30.6,-20.88,1.6),(-24.75,-20.6,.7),(-24.75,0)],FRONT_L,([-27.5,-25,-21.5,-17],[2.4,2.0,1.2,1.2]),
    [(slot(-35.45,-23.2,.8,5.2,90),-.22,.24)],[])
add(eyelet(kb,(-42.0,-36.7,-25.2)))
# ------------------------------------------------------------- hangers: bent straps from the inboard face of the rails down inside the undertray's walls to the ends of the lower bar
RI=RAIL[0,1];XB=37.0;HB=[(35.6,-27.1),(35.6,-24.1)]                # inboard face of the rail, end of the bar, bolts strap to bar
def tri(a,b,c,cut_,r=.5):return fillet([(*q,r) for q in grow(np.array([a,b,c],float),-cut_)],3)
class way:
    """course of the strap's outer face, |x| and z from the rail down and in along the bar. v runs like z on the upright part and on along the foot"""
    def __init__(s,P):
        q=[np.array(P[0][:2],float)]
        for i in range(1,len(P)-1):                                  # true arcs, a point every 6 degrees
            p,a,b=(np.array(P[k][:2],float) for k in(i,i-1,i+1));a-=p;b-=p;a/=np.linalg.norm(a);b/=np.linalg.norm(b);c=math.acos(np.clip(a@b,-1,1));t=P[i][2]/math.tan(c/2);m=a+b;m=p+m/np.linalg.norm(m)*P[i][2]/math.sin(c/2)
            u,w=p+a*t-m,p+b*t-m;g=math.pi-c;k=max(2,math.ceil(math.degrees(g)/6));q+=[m+(u*math.sin(g*(1-j/k))+w*math.sin(g*j/k))/math.sin(g) for j in range(k+1)]
        q=np.array(q+[np.array(P[-1][:2],float)]);d=np.linalg.norm(np.diff(q,axis=0),axis=1);s.q=q;s.v=q[0,1]-np.r_[0,np.cumsum(d)]
        t=np.gradient(q,s.v,axis=0,edge_order=1);t/=-np.linalg.norm(t,axis=1)[:,None];s.n=np.c_[-t[:,1],t[:,0]]
    def at(s,v):
        f=lambda c:float(np.interp(-v,-s.v,c));return np.array([f(s.q[:,0]),f(s.q[:,1])]),np.array([f(s.n[:,0]),f(s.n[:,1])])
    def foot(s,x):k=s.q[:,1]<s.q[-1,1]+.01;return float(np.interp(-x,-s.q[k,0],s.v[k]))
def hanger(s,P,skew,depth,rows):
    """P: way of the strap. skew: how far it leans outboard per cm rearward, over z. depth: height of the folded edges over v"""
    W=way(P);ve=W.v[-1];bend=[v for v in W.v if v<-37];K=lambda v:lerp(v,*skew)
    yf=lambda v:lerp(v,[ve,-60,-58.5,-42.5,-39,-37],[-28.45,-28.4,-28.3,-28.3,-28.85,-29.25]);yr=lambda v:lerp(v,[ve,-61,-58.5,-42.5,-39,-37],[-22.85,-23.0,-23.4,-23.4,-22.5,-21.8])
    st=sorted({round(v,3) for v in bend if v>ve+.8}|{-37.0,-37.4,-37.8,-38.3,-38.8,-39.4,-40,-42,-45,-48,-51,-54,-57})
    o=[(yf(ve),ve,.8)]+[(yf(v),v,.0) for v in st]+[(-29.3,-36.5,.5),(-29.3,-35.15,.5),(-24.6,-28.95,1.0),(-21.75,-28.95,.7),(-21.75,-36.5,.8)]+[(yr(v),v,0) for v in st[::-1]]+[(yr(ve),ve,.8)]
    def pf(y,v):
        d=min(lerp(v,*depth),.33+.5*(v-ve));return (0,0) if d<.05 else (min(.38,.7*d),d)
    def to(u,v,w):
        q,n=W.at(v);return s*(q[0]+n[0]*w+K(v)*(u+25.5)),u,q[1]+n[1]*w
    fy_=lambda v:yf(v)+.75;ry_=lambda v:yr(v)-.75;hl=[(circ(-23.9,-32.3,.85,18),.3)]
    for i in range(len(rows)-2):                                      # struts run to and fro between the two edges
        a,b,c=rows[i:i+3];f,r=(fy_,ry_) if i%2==0 else (ry_,fy_);hl.append((tri((f(a),a),(r(b),b),(f(c),c),.38),.3))
    ln=[[(y,v) for y in np.linspace(yf(v)+.75,yr(v)-.75,5)] for v in st if v<-58.6]
    g=press(fillet(o,4),0,pf,[(slot(-25.85,-55.7,2.0,4.4,90,6),-.18,.6)],hl,.25,ln,to,1.3,0,(38,90))
    xi=RI-.25;d=(-s*.7,0,0)                                           # welds on the rail: round the plate's edge, two plugs in the rail's lower lip
    w=stitches([((s*(RI-.13),-21.75,z),(s*(RI-.13),-21.75,z-1.6)) for z in(-29.8,-32.2,-34.4)],(-s*.7,.7,0),.16)+stitches([((s*(RI-.13),-24.3,-28.95),(s*(RI-.13),-22.4,-28.95))],(-s*.7,0,.7),.16)+stitches([((s*(RI-.13),-29.3,-35.35),(s*(RI-.13),-29.3,-36.2))],(-s*.7,-.7,0),.16)
    return paint(union([g]+w+[weld((s*xi,y,-35.65),(-s,0,0)) for y in(-28.2,-25.6,-23.0)]),'bodydk')
FT_=LT-.02
add(hanger(1,[(RI,-28.95),(RI,-37.6,4),(39.4,-51.5,6),(39.42,-54.6,6),(38.97,-58.2,6),(38.6,FT_,1.15),(34.2,FT_)],([-62,-57.5,-54,-48,-38],[.13,.13,.08,0,0]),
    ([-61,-59.7,-58.4,-56.5,-55,-53,-49.5,-46,-41.5,-40,-38.6,-37.6,-36.9],[.6,.5,.28,.28,.34,.42,1.4,2.0,2.0,1.75,1.1,.4,.06]),[-38.7,-42.4,-46.1,-49.8,-53.0]))
add(hanger(-1,[(RI,-28.95),(RI,-49,6),(38.75,-54,6),(38.6,-58,6),(38.45,FT_,1.15),(34.2,FT_)],([-62,-38],[0,0]),
    ([-61,-59.5,-56.5,-53.2,-51.0,-47,-41.5,-40,-38.6,-37.6,-36.9],[.6,.6,.9,1.0,1.8,2.0,2.0,1.75,1.1,.4,.06]),[-38.7,-42.4,-46.1,-49.8,-53.0]))
# ------------------------------------------------------------- lower bar
yf=float(at('subframe.ps_cooler_pipe_fittings.1').y+.005);yb=-22.0;ym=(yf+yb)/2
pins=(-30.0,26.0);gy=-27.2
ft=[(slot(x,ym,1.9,l),.28,.45) for x,l in((-20.2,11),(-3.2,15),(14.6,13))]+[(circ(x,gy,1.7,20),-.25,.4) for x in pins]
hl=[(circ(x,gy,.95),0) for x in pins]+[(circ(-11.7,ym,.9),.35),(circ(6.2,ym,.9),.35),(slot(32.4,ym,1.4,3.0,90),.35),(slot(-33.1,-25,1.3,3.0,90),.35),(circ(23.0,-24.6,.5,10),0),(circ(-26.6,-24.6,.5,10),0)]
g=press(fillet([(-XB,yf,1),(XB,yf,1),(XB,yb,1),(-XB,yb,1)]),LT,lambda x,y:(.5,3.3),ft,hl,.25,[],None,2.9,1,(38,90))
g=cut(g,[rod((x,yf-1,-62.75),(x,yf+1,-62.75),.55,16) for x in(-33,-12.5,13.5,33)]);add(paint(g,'metalblk'))
XC=XB-.13                                                    # closing plate with openings for the socket under the four bolts
g=press(fillet([(-XC,yf+.13,.87),(XC,yf+.13,.87),(XC,yb-.13,.87),(-XC,yb-.13,.87)]),-63.35,None,[],[(circ(x,ym,r,n),0) for x,r,n in((-28,1.3,14),(-14,.6,10),(0,1.3,14),(14,.6,10),(28,1.3,14))]+[(circ(s*x,y,1.05,18),0) for s in(1,-1) for x,y in HB],.25,[],None,2.8,1);add(paint(g,'metalblk'))
for x in np.arange(-35,36,14.0):
    if min(abs(x-q) for q in(-26,0,28))>1.6:add(paint(weld((x,yf,-63.47),(0,-1,0)),'metalblk'))
for x in pins:add(paint(rev([(.45,-.5),(1.1,-.5),(1.25,-.35),(.9,-.24),(.9,.02),(1.45,.02),(1.45,.3),(1.2,.62),(.7,.62),(.45,.4)],(x,gy,LT-.25),(0,0,1),16),'rubber'))
for s in(1,-1):                                              # bolts from below into nuts welded on the straps' feet
    for x,y in HB:add(weldnut(np.array((s*x,y,LT-.02)),np.array((0,0,-1.)),.31,.25));B.append(screw((s*x,y,LT-.25),(0,0,-1),.55,1.1,'zinc',.25))
DRILL=[rod((s*x,y,LT-.6),(s*x,y,LT+.4),.31,14) for s in(1,-1) for x,y in HB]
# ------------------------------------------------------------- hood lock
blk=lambda g:paint(g,'metalblk');K=[]
cx=-1.0;yk=-41.75
bp=fillet([(-7.4,-17.1,.5),(-5.6,-16.5,.4),(3.6,-16.5,.4),(5.4,-17.1,.5),(5.4,-19.6,.5),(3.8,-22.9,.8),(-5.8,-22.9,.8),(-7.4,-19.6,.5)])
g=press(bp,yk,lambda u,v:(.3,.7),[],[(slot(cx,-19.3,1.5,3.0,90),0)],.25,[],plane,1.4,1,(38,90));K.append(g)      # back plate, edge folded forwards
for x in(-4.9,3.1):                                                                                              # two cheeks for the pivots
    K.append(prism(fillet([(-42.0,-17.0,.3),(-45.1,-17.6,.7),(-45.6,-19.4,.8),(-44.2,-21.6,.6),(-42.0,-22.0,.3)]),.22,(x-.11,0,0),(1,0,0),(0,1,0)))
K.append(strip([(-42.0,-22.2),(-44.6,-22.2,.4),(-45.2,-21.4)],-5.0,3.2,.22))                                      # floor of the lock, drains
G+=[blk(k) for k in K]
hx=[(x,-44.2+.5*math.cos(a),-18.3+.5*math.sin(a)) for a in np.linspace(0,2*math.pi*11,11*9+1) for x in(-4.1+4.6*a/(2*math.pi*11),)]
add(paint(csg.pipe(hx,0.105,5,1,raw=True),'steel'),blk(rod((-5.35,-44.2,-18.3),(3.55,-44.2,-18.3),.2,12)),blk(pipe([(.45,-43.72,-18.3),(.9,-44.0,-18.35),(1.4,-44.2,-18.3)],.105,6,4)),blk(pipe([(-4.05,-43.72,-18.3),(-4.5,-44.0,-18.3),(-4.95,-44.0,-18.6)],.105,6,4)))
add(blk(rod((-5.3,-43.7,-20.6),(3.5,-43.7,-20.6),.33,14)),*[paint(rod((x,-43.7,-20.6),(x+d,-43.7,-20.6),.5,16,.42),'zinc') for x,d in((3.19,.3),(-4.99,-.3))])
claw=fillet([(-43.1,-21.3,.3),(-44.4,-21.3,.4),(-45.2,-19.7,.4),(-45.4,-17.0,.25),(-44.9,-16.2,.2),(-43.4,-16.9,.2),(-43.6,-17.4,.15),(-44.7,-17.5,.25),(-44.5,-19.2,.3),(-43.2,-19.6,.3)])
add(blk(prism(claw,.45,(1.55,0,0),(1,0,0),(0,1,0),.06)),blk(prism(fillet([(-43.0,-21.2,.3),(-44.3,-21.2,.3),(-45.0,-19.0,.4),(-46.6,-18.4,.35),(-46.9,-17.6,.3),(-44.6,-17.9,.4),(-43.2,-19.6,.3)]),.3,(-3.2,0,0),(1,0,0),(0,1,0),.05)))
add(blk(strip([(-46.0,-18.05),(-47.2,-17.75,.3),(-48.0,-18.2)],-3.6,-1.6,.2)))                                      # finger tab of the safety catch
add(blk(rod((3.0,-43.1,-19.9),(4.9,-43.1,-19.9),.5,16)),
    paint(pipe([(4.8,-43.1,-19.9),(5.8,-43.1,-19.9),(6.15,-43.2,-20.6),(6.1,-43.4,-22.3)],.24,10,5),'rubber'))
for q,w in(((-6.3,-18.4),0),((4.3,-18.4),0),((cx,-20.95),1)):                                                      # hood lock: two bolts and a nut (manual)
    p=(q[0],yk-.25,q[1]);w and seat(p,(0,-1,0));B.append(hexnut((q[0],yk-.265,q[1]),(0,-1,0),.5,.27) if w else screw(p,(0,-1,0),.52))
    if w:add(paint(rod((q[0],yk,q[1]),(q[0],yk-1.15,q[1]),.24,12),'zinc'))
# seat for the two bolts behind the plate, and struts from the bar down to it
add(strip([(yk+.02,-22.6),(yk+.02,-17.4)],-5.4,3.4,T),strip([(yk+.02,-22.8),(yk+.02,-18.3,.4),(-40.7,-17.6,.4),(-40.6,-16.0)],-6.9,-5.7,T),strip([(yk+.02,-22.8),(yk+.02,-18.3,.4),(-40.7,-17.6,.4),(-40.6,-16.0)],3.7,4.9,T))
# small hook standing in the keyhole of the left pad
add(paint(strip([(-39.75,-15.9),(-40.6,-15.5,.2),(-42.6,-15.75,.3),(-42.9,-16.6)],-19.3,-18.6,.14),'metalblk'))
if __name__=='__main__':
    half=lambda up:[p for p in G if (p.bounding_box()[2]>rb+.5)==up]                              # the frame rails lie between the upper and the lower half
    whole=lambda g:union([p for p in g.decompose() if p.volume()>.01])
    g=union([whole(union(half(True))).simplify(SIMP),whole(cut(union([p.simplify(.01) for p in half(False)]),DRILL))]);n=g.decompose()
    print('pieces',len(n),[(round(p.volume(),2),[round(v,1) for v in p.bounding_box()]) for p in n],g.num_tri())
    parts=sorted(g.decompose(),key=lambda c:-c.bounding_box()[5]);print('pieces',[(round(c.volume(),2),[round(v,1) for v in c.bounding_box()]) for c in parts])
    up=union([c for c in parts if c.bounding_box()[2]>rb+.5]);lo=union([c for c in parts if c.bounding_box()[2]<=rb+.5])
    a=tidy(make('radiator_support',up,'body'));l=tidy(make('radiator_lower_support',lo,'metalblk'));b=make('radiator_support_bolts',union(B).simplify(.012),'zinc');save('radiator_support',[a,l,b])
    import json;assert len(BOLTAT)==len(B);json.dump([[p,d] for p,d in BOLTAT],open(ROOT+'/body/out/rs_bolts.json','w'));print('fasteners',len(B))
