"""The two front frame rails: a pressed channel closed by an outer plate, S-bend under the toe board, wide part under the floor.
Built for the driver's side in |x| and mirrored; the few differences between the sides hang on s (+1 left, -1 right)."""
from start import *
T=.25; RAISE=.25                        # sheet; the raised field on the top face stands this high over it
PL=.2                                   # reinforcement plates under the joints: the wall lies this much above the joint plane
LAP=33.5; LAP_H=.18                     # rear section laps over the front one here
Y0=float(RAIL[0,0]);Y1=float(RAIL[-1,0]);_s=RAIL[:,0]
_t=lambda k:[(float(a),float(b)) for a,b in zip(_s,RAIL[:,k])]
ZU=float(RAIL[0,4]);ZA=CM['arm'][2]+PL;ZG=CM['tongue'][2]+PL;DB=2.8;YA,YB=31.2,46.9      # the underside bends between the flat of the crossmember tower and that of the arm pad
# each edge of the section along the rail: corners (y, value) and half the length of the curve there
def _round(P,d):return [(y,v,d.get(y,0)) for y,v in P]
# the inner face widens a little later than the outline: the vapour pipe of the canister runs along it
EDGE={1:[(Y0,RAIL[0,1],0),(-20.,RAIL[1,1],2.6),(-14.,RAIL[2,1],2.6),(39.3,RAIL[3,1],3.2),(45.6,RAIL[4,1],2.6),(Y1,RAIL[-1,1],0)],2:_round(_t(2),{}),3:_round(_t(3),{31.5:4.5,45.5:4.5,55.4:.6,60.5:.5}),
      4:[(Y0,ZU,0),(3.,ZU,1.5),(9.,ZU+PL,1.5),(YA+DB,ZU+PL,DB),(YB-DB,ZA,DB),(FIRE_F,ZA,1.15),(60.5,ZG,1.1),(Y1,ZG,0)]}
def column(k):
    Y,Z,D_=[np.array(c) for c in zip(*EDGE[k])]
    def f(y):
        v=np.interp(y,Y,Z)
        for i in range(1,len(Y)-1):
            d=D_[i]
            if d and abs(y-Y[i])<d:
                a=(Z[i]-Z[i-1])/(Y[i]-Y[i-1]);b=(Z[i+1]-Z[i])/(Y[i+1]-Y[i]);v+=(b-a)*(d-abs(y-Y[i]))**2/(4*d)
        return float(v)
    return f
XI,XO,ZT,ZB=[column(k) for k in(1,2,3,4)]
def lap(y,after=True):return LAP_H*float(np.interp(y,[LAP,45.5],[1,0])) if (y>LAP or (y==LAP and after)) else 0.
def wall(y,after=True):
    e=lap(y,after);return XI(y)-e,XO(y),ZT(y)+e*.8,ZB(y)-e
def ring(y,inset=0,after=True,n=3):
    """rounded box section, counted from the inner lower corner round over the bottom"""
    a,b,t,u=wall(y,after);a+=inset;b-=inset;t-=inset;u+=inset;o=[]
    for cx,cz,r,w in((a,u,.85,180),(b,u,.4,270),(b,t,.18,0),(a,t,.8,90)):
        r=max(r-inset,.12);sx=1 if cx==a else -1;sz=1 if cz==u else -1
        m=n if n<3 or cx==a and cz==t else 2 if cx==a else 1
        o+=[(cx+sx*r+r*math.cos(math.radians(w+90*i/m)),y,cz+sz*r+r*math.sin(math.radians(w+90*i/m))) for i in range(m+1)]
    return o
def stations(y0,y1,k=5):
    s={y0,y1,LAP+.75,FIRE_F}
    for P in EDGE.values():
        for y,_,d in P[1:-1]:
            if d and not 27<y<50:s|={round(y+d*i,3) for i in np.linspace(-1,1,k)}
    s|=set(np.linspace(27,50,17 if k>4 else 10))
    s=sorted(y for y in s if y0<=y<=y1);o=[s[0]]
    for y in s[1:]:
        if y-o[-1]>.7 or y in(y1,FIRE_F,LAP+.75):o.append(y)
    return o
def body_loft(y0,y1,inset=0,n=3,step=True,k=5):
    R=[]
    for y in sorted(set(stations(y0,y1,k))|({LAP} if step else set())):
        if y==LAP and step:R+=[ring(y,inset,False,n)];q=ring(y+.05,inset,True,n);R+=[q]
        elif not(step and abs(y-LAP)<.3):R.append(ring(y,inset,True,n))
    return loft(R)
# ------------------------------------------------------------- pressed features on a face
def rr(w,l,r,off,k=5):
    w=w/2+off;l=l/2+off;r=min(max(r+off,.02),w,l);o=[]
    for sx,sy,a in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        o+=[(sx*(l-r)+r*math.cos(math.radians(a+90*i/k)),sy*(w-r)+r*math.sin(math.radians(a+90*i/k))) for i in range(k+1)]
    return o
class F:
    """a spot on a face: point, outward normal, direction of the length"""
    def __init__(s,p,n,up):
        s.p=np.array(p,float);s.n=np.array(n,float);s.n/=np.linalg.norm(s.n);u=np.array(up,float);u-=s.n*(u@s.n);s.u=u/np.linalg.norm(u);s.v=np.cross(s.n,s.u)
    def solid(s,w,l,r,prof,k=5):
        """prof: (outline offset, height over the face)"""
        return loft([[s.p+s.u*a+s.v*b+s.n*h for a,b in rr(w,l,r,o+1e-4*i,k)] for i,(o,h) in enumerate(prof)])
    def at(s,a,b=0,h=0):return F(s.p+s.u*a+s.v*b+s.n*h,s.n,s.u)
D=1e-2
def slope(f,y):return (f(y+D)-f(y-D))/2/D
def inb(y,z):x=wall(y)[0];d=(wall(y+D)[0]-wall(y-D)[0])/2/D;return F((x,y,z),(-1,d,0),(d,1,0))
def top(x,y):d=(wall(y+D)[2]-wall(y-D)[2])/2/D;return F((x,y,wall(y)[2]),(0,-d,1),(0,1,d))
def bot(x,y):d=(wall(y+D)[3]-wall(y-D)[3])/2/D;return F((x,y,wall(y)[3]),(0,d,-1),(0,1,d))
def outb(y,z):return F((XO(y),y,z),(1,0,0),(0,1,0))
class Press:
    def __init__(s):s.hollow=[];s.cut=[];s.add=[];s.late=[]
    def panel(s,f,w,l,r,h,mat,soft=.42,k=3):
        """a panel pressed h deep into the face (h>0: raised instead when mat starts with +)"""
        up=mat[0]=='+';mat=mat.strip('+');c=soft
        if up:s.add.append(paint(f.solid(w,l,r,[(0,-.12),(0,0),(-.6*c,h*.75),(-1.05*c,h)],k),mat))
        else:
            s.cut.append(paint(f.solid(w,l,r,[(.25,.3),(.0,0)]+([(-.25*c,-h*.17),(-.8*c,-h*.83),(-1.05*c,-h)] if w>2.7 and mat=='body' else [(-.6*c,-h*.75),(-1.05*c,-h)]),k),mat))
    def hole(s,f,w,l,mat,depth=0,lip=.55,k=None,r=9):
        if k is None:k=2 if l<1 else 3 if l<2 or mat=='bodydk' else 4
        """drawn hole: rolled edge, collar to the inside. depth = the face lies this deep in a pressed panel"""
        g=f.at(0,0,-depth)
        if not lip and l<1.3:s.late.append(paint(g.solid(w,l,r,[(.03,.35),(0,-.8)],k),'bore'));return        # small ones: a dark hole is all one sees
        if lip:
            s.late.append(paint(g.solid(w,l,r,[(.27,.35),(.27,.0)]+[(.09,-.06)]*(mat=='body')+[(0,-T-.1)],k),mat))
            e=.1
        else:s.late.append(paint(g.solid(w,l,r,([(.07,.35),(.07,0),(0,-.07),(0,-T-.1)] if mat=='body' else [(0,.35),(0,-T-.1)]),k),mat));e=.25
        q=lambda a,b:csg.place(M.cube((l+2*e,w+2*e,b-a)).translate((-l/2-e,-w/2-e,0)),f.p-f.n*a,-f.n,f.u)
        s.hollow.append((q(T+depth,(1.7 if lip else 1.05)+depth),None))
    def spot(s,f,mat,r=.3):i=len(s.add);f=f.at(.05*math.sin(i*2.4),.05*math.cos(i*3.7));s.add.append(paint(rod(f.p-f.n*.05,f.p+f.n*.05,r*1.12,6,r*1.12-.115),mat))
def flange(y0,y1):
    """the two sheets welded together under the outer lower edge"""
    def f(xa,xb,h,a,b):
        Y=sorted({a,a+.35,b-.35,b}|{y for y in stations(a,b,5)});R=[]
        for y in Y:
            z=wall(y)[3];q=h-.35*(y in(a,b));R.append([(xa,y,z+.5),(xb,y,z+.5),(xb,y,z-q),(xa,y,z-q)])
        return loft(R)
    return [paint(f(XO(0)-1.7*T,XO(0),.95,y0,y1),'bodydk')]
def stud(a,b,r=.6,pitch=.32):
    L=float(np.linalg.norm(b-a));k=int(round(L/pitch));c=L/k;pr=[(0,0)]
    for i in range(k-1):pr+=[(r*.9,c*(i+.05)),(r,c*(i+.55))]
    return paint(rev(pr+[(r*.84,L-c),(r*.7,L),(0,L)],a,b-a,7),'zinc')
def colours(o):
    """silver on what the bay shows; dark on the underside, the wheel side and all that lies behind the firewall. Changes follow the bends of the sheet"""
    N=[m.name for m in o.data.materials]
    if 'bodydk' not in N:o.data.materials.append(MATS['bodydk']);N.append('bodydk')
    for f in o.data.polygons:
        if N[f.material_index]!='body' or f.center.y<Y0+.02:continue
        x,y,z=f.center;x=abs(x);a,b,t,u=wall(y)
        if z<u+.8 or x>b-.02 or y>FIRE_F:f.material_index=N.index('bodydk')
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
        if f0.calc_area()<.004 or f0.index in seen:continue
        n=f0.normal.copy();c0=f0.verts[0].co.copy();R=[f0];seen.add(f0.index);i=0
        while i<len(R):
            for e in R[i].edges:
                if len(e.link_faces)!=2:continue
                for q in e.link_faces:
                    if q.index not in seen and q.material_index==f0.material_index and (q.normal.dot(n)>1-4e-6 or q.calc_area()<2e-4) and all(abs((v.co-c0).dot(n))<.004 for v in q.verts):seen.add(q.index);R.append(q)
            i+=1
        if len(R)<4:continue
        S={q.index for q in R};B=[e for q in R for e in q.edges if any(k.index not in S for k in e.link_faces)];u=n.orthogonal().normalized();w=n.cross(u)
        vs=list({v for e in B for v in e.verts});ix={v:i for i,v in enumerate(vs)};P=[V(((v.co-c0).dot(u),(v.co-c0).dot(w))) for v in vs];area=sum(q.calc_area() for q in R)
        sg=np.array([(*P[ix[e.verts[0]]],*P[ix[e.verts[1]]]) for e in B],float)
        rim={(min(a,b),max(a,b)) for a,b in((ix[e.verts[0]],ix[e.verts[1]]) for e in B)}
        def odd(m):                                                                    # inside the field, not in one of its holes
            ya,yb,my=sg[:,1]+.01371*sg[:,0],sg[:,3]+.01371*sg[:,2],m.y+.01371*m.x;a=(ya>my)!=(yb>my);q=sg[a];return int((q[:,0]+(my-ya[a])*(q[:,2]-q[:,0])/(yb[a]-ya[a])>m.x).sum())%2
        def fill(X):
            r=delaunay_2d_cdt(P+X,[(ix[e.verts[0]],ix[e.verts[1]]) for e in B],[],1,1e-6);co=r[0];T_=[tuple(k) for k in r[2]];ar=[abs((co[b]-co[a]).cross(co[c]-co[a]))/2 for a,b,c in T_]
            nb={}
            for i,k in enumerate(T_):
                for a,b in zip(k,k[1:]+k[:1]):nb.setdefault((min(a,b),max(a,b)),[]).append(i)
            done=set();t=[];A=0;tiny=[];cov={}
            def take(Q):
                for j in Q:
                    k=T_[j];t.append(k)
                    for a,b in zip(k,k[1:]+k[:1]):e=(min(a,b),max(a,b));cov[e]=cov.get(e,0)+1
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
                if sum(ar[j] for j in Q)<.002:tiny.append(Q);continue                      # hairline patches: only where the edge needs them
                k=T_[max(Q,key=lambda j:ar[j])]
                if odd((co[k[0]]+co[k[1]]+co[k[2]])/3):take(Q);A+=sum(ar[j] for j in Q)
            for Q in tiny:
                E=[(min(a,b),max(a,b)) for j in Q for a,b in zip(T_[j],T_[j][1:]+T_[j][:1])];E=[e for e in E if e in rim]
                if sum(cov.get(e,0)==0 for e in E)*2>len(E):take(Q)
            return r[0],t,r[3],abs(A-area)<2e-3*area+1e-4
        X=[];lo=[min(p[i] for p in P) for i in(0,1)];hi=[max(p[i] for p in P) for i in(0,1)];h=2.9
        a_,b_=sg[:,:2],sg[:,2:]
        for j in range(1,int((hi[1]-lo[1])/h/.866)+1):
            for i in range(int((hi[0]-lo[0])/h)+2):
                m=V((lo[0]+h*(i+.5*(j%2)),lo[1]+h*.866*j));q=np.array(m);d=b_-a_;t=np.clip(((q-a_)*d).sum(1)/np.maximum((d*d).sum(1),1e-12),0,1)
                if np.hypot(*(a_+d*t[:,None]-q).T).min()>1.5 and odd(m):X.append(m)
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
        if ok:use_=set(sum(t,()));ok=all(sum(i<len(P) for i in og[j])==1 or og[j] and min(og[j])>=len(P) for j in use_) and len(rim)<=len(P)+99
        if not ok:
            kept+=1
            if '-v' in sys.argv:print('kept',ok,len(co)-len(P)-len(X),sum(len(k)!=1 for k in og),len(P),len(X),len(R),[round(v,2) for v in c0],[round(v,2) for v in n],round(area,1),o.data.materials[f0.material_index].name)
            continue
        nv=[None]*len(co)
        for i,k in enumerate(og):nv[i]=vs[min(k)] if min(k)<len(P) else bm.verts.new(c0+u*co[i].x+w*co[i].y)
        kill+=R;new+=[([nv[a] for a in q],n,f0.material_index) for q in t]
    bmesh.ops.delete(bm,geom=kill,context='FACES_ONLY')
    for v,n,m in new:
        f=bm.faces.new(v);f.normal_update()
        if f.normal.dot(n)<0:f.normal_flip()
        f.material_index=m;f.smooth=True
    bmesh.ops.delete(bm,geom=[e for e in bm.edges if not e.link_faces],context='EDGES')
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    print('fields left as they were',kept,'open edges',sum(len(e.link_faces)!=2 for e in bm.edges))
    me=o.data;bm.to_mesh(me);bm.free();me.update();me.set_sharp_from_angle(angle=math.radians(32));uv=me.uv_layers[0]
    for f in me.polygons:
        k=me.materials[f.material_index].get('uvs',.18);i=max(range(3),key=lambda i:abs(f.normal[i]))
        for j in f.loop_indices:p=me.vertices[me.loops[j].vertex_index].co;uv.data[j].uv=(p[(i+1)%3]*k,p[(i+2)%3]*k)
    return o
def tapped(p,n,r,h=1.5,turns=2,cone=.09):
    """threaded hole: a cutter with a few turns of thread behind a small chamfer"""
    p=np.array(p,float);n=np.array(n,float);q=.17;c=[(0,-.3),(r+cone,-.3),(r+cone,0),(r,cone)]
    for i in range(turns):c+=[(r*.84,cone+q*(i+.45)),(r,cone+q*(i+.95))]
    w=p@(1.3,.7,2.1);return paint(csg.place(csg.cs(c+[(r*.84,h),(0,h)]).revolve(11),p,-n,(math.cos(w)+n[0]*9,math.sin(w)*(n[1]==0),math.sin(w)*(n[2]==0)+.1)),'steel')
def bent(path,w,t,at_,ax,up):
    """strip of sheet along a path of points in a plane (rounded where the path has a radius), w wide, edges rounded"""
    P=[np.array(q[:2],float) for q in path];R=[q[2] if len(q)>2 else 0 for q in path];o=[P[0]]
    for i in range(1,len(P)-1):
        a=P[i-1]-P[i];b=P[i+1]-P[i];a/=np.linalg.norm(a);b/=np.linalg.norm(b);h=math.acos(np.clip(a@b,-1,1))/2;l=R[i]/math.tan(h);c=P[i]+(a+b)/np.linalg.norm(a+b)*R[i]/math.sin(h)
        u=P[i]+a*l-c;v=P[i]+b*l-c;g=math.acos(np.clip(u@v/R[i]**2,-1,1));o+=[c+(math.sin((1-k/4)*g)*u+math.sin(k/4*g)*v)/math.sin(g) for k in range(5)]
    o.append(P[-1]);C=m3.CrossSection
    dot=lambda q:C.circle(t/2,6).translate((float(q[0]),float(q[1])))
    g=C.batch_boolean([C.batch_hull([dot(a),dot(b)]) for a,b in zip(o,o[1:])],m3.OpType.Add).extrude(w)
    return csg.place(g,at_,ax,up)
def rect(x0,x1,y0,y1,r,z,k=5):
    """rounded rectangle as a ring of points at height z"""
    o=[]
    for cx,cy,a in((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)):o+=[(cx+r*math.cos(math.radians(a+90*i/k)),cy+r*math.sin(math.radians(a+90*i/k)),z) for i in range(k+1)]
    return o
def stab_bracket(P):
    """pressed box under the rail for the stabilizer bracket: flat pad, walls that sweep out into flanges, one of them up the inner face of the rail"""
    x,y,z,pitch=STAB_PAD;K='bodydk';xi=XI(y);h=ZU-z;F_=[]
    # share of the height, spread of the walls on the outer side, the front and the rear
    for t,e in((0,-.28),(.02,-.12),(.055,0),(.3,.16),(.6,.42),(.78,.8),(.9,1.5),(.965,2.3),(1.03,2.75)):
        F_.append(rect(xi-.24+(.28-.12*(t>0) if t<.03 else 0),x+1.75+e*.62,y-4.55-e*1.15,y+4.55+e*1.15,1.15+max(e,0)*.35,z+h*t,4))
    P.add.append(paint(loft(F_),K))
    P.add.append(paint(loft([rect(xi-.2,x+3.55-q,y-7.9+q,y+7.9-q,1.1,zz,4) for q,zz in((0,ZU+.1),(0,ZU-.13),(.06,ZU-.2))]),K))                    # flange on the underside
    f=F((xi,y,ZU+.6),(-1,0,0),(0,1,0));P.add.append(paint(f.solid(3.0,9.1,.8,[(0,-.1),(0,.18),(-.06,.24)],4),K))                                 # flange on the inner face
    for a in(-3.6,-1.2,1.2,3.6):P.spot(f.at(a,-.98 if f.v[2]<0 else .98,.24),K)
    for a in(-6.9,6.9):
        for b in(38.0,40.3):P.spot(F((b,y+a,ZU-.2),(0,0,-1),(0,1,0)),K)
    f=F((xi-.24,y,z+2.35),(-1,0,0),(0,1,0));P.panel(f,1.5,6.2,.7,.2,K,.3);P.hole(f,.8,.8,K,.2,0,2)
    for d in(-.5,.5):P.late.append(tapped((x,y+d*pitch,z),(0,0,-1),.5,1.9))
def corner_bracket(P):
    """hat-shaped strip under the front end, with the stud for the front corner of the undertray"""
    x,y=TRAY_CORNER;z=TRAY_CORNER_Z;K='bodydk';t=.25;zu=ZU-t/2+.02;w=3.3;zz=z+t/2
    pts=[(x-3.35,zu),(x-2.45,zu,.45),(x-1.75,zz,.5),(x+1.75,zz,.5),(x+2.45,zu,.45),(x+3.45,zu)]
    g=bent(pts,w,t,(0,y+w/2,0),(0,-1,0),(1,0,0))
    # corners of the two flanges rounded
    g=g^loft([rect(x-3.6,x+3.7,y-w/2,y+w/2,.75,q,4) for q in(z-1,ZU+.2)]);P.add.append(paint(g,K))
    for s in(-1,1):
        for d in(-.85,.85):P.spot(F((x+s*2.95,y+d,ZU-t+.02),(0,0,-1),(0,1,0)),K,.24)
    n=np.array((0,0,-1.));p=np.array((x,y,z))
    P.late_add=getattr(P,'late_add',[])+[paint(rod(p+n*-.2,p+n*0,.62,14),K),stud(p-n*.35,p+n*STUD_L,.3,.23)]
STUD_L=1.6
def rail_solid(s):
    P=Press();B,K='body','bodydk'
    g=paint(body_loft(Y0,Y1),B);up=(0,1,0)
    # ---- top face: raised field beside the step of the inner fender, holes as in the bay
    x0,x1,y0,y1=(41.55,46.12,-16.8,-1.8) if s>0 else(42.35,46.12,-16.8,-4.7);z=ZT(0)       # passenger's side: free for the feet of front bracket and reservoir bracket
    P.panel(F(((x0+x1)/2,(y0+y1)/2,z),(0,0,1),up),x1-x0,y1-y0,1.75,RAISE,'+'+B,.5,6)
    if s<0:                                                                                       # threads for the brackets on top
        for j,r in(('body.purge_canister_bolts.1',.32),('body.purge_canister_bolts.2',.32),('front_bracket.bolts.1',.42)):q=at(j);P.cut.append(paint(rod((abs(q.x),q.y,z-1.2),(abs(q.x),q.y,z+.5),r,20),B))
    P.hole(top(41.0 if s<0 else 40.4,-3.7),1.,1.,B,0,0,4);P.hole(top(42.8,3.0),1.,1.,B,0,0,4);P.hole(top(39.9,-15.1),.3,.3,B,0,0,2)
    P.hole(F(top(39.35,-13.5).p,(0,0,1),(.67,.74,0) if s<0 else up),.85,1.75,B,0,0,4)
    for y in(-16.3,-12.8,*(()if s<0 else(-9.0,)),-2.4,2.2,6.8,11.4,16.,20.6,25.2):P.spot(top(XI(y)+1.35,y),B,.42)
    P.panel(top(40.6,24.6),2.8,9.4,1.2,.3,B,.45,4);P.hole(top(40.6,24.6),1.4,2.8,B,.3,.5)
    P.hole(top(39.6,9.6),.8,1.7,B,0,0);P.hole(top(39.6 if s<0 else 40.4,17.4),.9,.9,B,0,0,3)
    if s>0:P.hole(top(43.2,8.6),1.9,3.4,B,0,.5)
    P.hole(top(42.4,-40.4),1.3,2.4,B,0,.5)
    P.panel(top(42.2,38.5),2.4,7.2,1.1,.32,B)
    P.panel(F(top(37.4,52.4).p,top(37.4,52.4).n,(1,0,0)),2.6,14.5,1.3,.32,B);P.hole(top(43.6,46.9),.9,.9,B,0,0,3)
    P.hole(top(30.0,47.6),.7,1.4,B,0,0)
    # ---- inboard face
    zm=(ZT(0)+ZB(-10))/2
    P.panel(inb(-31.6,zm),5.6,17.6,1.9,.36,B,.5,5);P.hole(inb(-35.4,zm),3.3,5.2,B,.36,.6,4);P.hole(inb(-28.2,zm),2.2,2.2,B,.36,.5);P.hole(inb(-25.2,zm+.9),.8,.8,B,.36,0,3)
    zp=zm+.45;P.panel(inb(.9,zp),5.0,21.,1.7,.38,B,.5,5);P.hole(inb(-5.4,zp),2.8,5.0,B,.38,.6,4);P.hole(inb(.4,zp),1.7,1.7,B,.38,.5);P.hole(inb(3.9,zp),1.7,1.7,B,.38,.5);P.hole(inb(2.15,zp+1.3),.65,.65,B,.38,0,3);P.hole(inb(8.2,zp),2.4,2.4,B,.38,.6,3)
    P.panel(inb(20.0,zm+.1),5.2,12.6,1.7,.38,B,.5,5);P.hole(inb(18.4,zm+.1),2.8,5.0,B,.38,.6,4);P.hole(inb(23.6,zm+.1),1.3,1.3,B,.38,0,3)
    for y,w in((37.4,1.7),(43.3,.9)):a,b,t,u=wall(y);P.hole(inb(y,t*.5+u*.5),w,w,B,0,.4*(w>1),3)
    # ---- outer plate in front of the inner fender
    P.panel(outb(-29.5,zm),4.8,19,1.8,.35,K,.45,3)
    # ---- underside
    P.hole(bot(43.6,-18.6),1.6,2.8,K,0,.5);P.hole(bot(42.6,-34.2),2.2,2.2,K,0,.5)
    P.panel(bot(43.3,3.6),2.7,11.5,1.2,.32,K,.42);P.hole(bot(43.3,1.2),1.4,3.0,K,.32,.4)
    P.panel(bot(41.0,39.05),4.6,8.0,1.6,.35,K,.45,3);P.hole(bot(41.0,38.6),2.4,3.8,K,.35,.5,3);
    P.panel(bot(39.6,50.6),8.8,6.2,1.7,.38,K,.5,3);P.hole(bot(39.6,50.6),3.4,3.4,K,.38,.6,3)
    P.panel(bot(39.7,69.8),8.6,14,2,.42,K,.5,3);P.hole(bot(39.7,66.6),3.2,5.0,K,.42,.6,3)
    for x,y in TRAY_SIDE:P.late.append(tapped((x,y,ZU),(0,0,-1),.3,1.2,1,.07))
    stab_bracket(P);corner_bracket(P)
    # ---- plates under the joints. Their lower face is the joint plane
    J=f'frame_rail_{SIDE[s]}.subframe.'
    plate=lambda x0,x1,y0,y1,z,r:F(((x0+x1)/2,(y0+y1)/2,z),(0,0,-1),(0,1,0)).solid(x1-x0,y1-y0,r,[(0,-PL-.1),(0,-.05),(-.05,0)],3)
    zt,za,zg=at(J+'tower').z,at(J+'arm').z,at(J+'tongue').z;tx0,tx1=CM['tower_x'];ty0,ty1=CM['tower_y'];py0,py1=ty0-.7,min(ty1+.3,YA-.05)
    P.add+=[paint(plate(XI(10)+.06,tx1+.35,py0,py1,zt,.5),K)]
    ax,ay=abs(at(J+'arm').x),at(J+'arm').y;P.add.append(paint(plate(ax-3.6,ax+3.8,ay-3.55,ay+3.55,za,1),K))
    gx,gy=abs(at(J+'tongue').x),at(J+'tongue').y;P.add.append(paint(plate(gx-2.9,gx+3.1,gy-5.35,gy+5.6,zg,1),K))
    def stitch(a,b,m=K):
        a=np.array(a,float);b=np.array(b,float);P.add.append(paint(pipe([a,a+(b-a)*.12,b-(b-a)*.12,b],lambda t:.09 if t in(0,1) else .165,5,1,True),m))
    z=zt+.17
    for y in(15.6,21.4,27.2):stitch((tx1+.37,y,z),(tx1+.37,y+2.4,z))
    for x in(38.2,42.2):stitch((x,py0-.02,z),(x+1.5,py0-.02,z))
    for x,y in((ax+3.82,ay-2.2),(ax+3.82,ay+.6)):stitch((x,y,za+.17),(x,y+1.6,za+.17))
    for y in(gy-3.4,gy+1.6):stitch((gx+3.12,y,zg+.17),(gx+3.12,y+1.8,zg+.17))
    # studs for the crossmember, holes with captive nuts for its bolts
    dn=np.array((0,0,-1.))
    for b in bolts(J+'tower'):p=np.array((abs(b.x),b.y,zt));P.late_add+=[stud(p-dn*.4,p+dn*3,.6,.34)]
    for b in bolts(J+'arm')+bolts(J+'tongue'):
        p=np.array((abs(b.x),b.y,b.z));
        P.late.append(paint(rod(p-dn*2.4,p+dn*.4,.64,16),'bore'));P.late.append(paint(rod(p-dn*.12,p+dn*.02,.64,16,.76),K))
    # ---- flanges
    P.add+=flange(-19.4,12.8);P.add+=flange(32.4,54.6)
    for y in np.arange(-17.2,12.,6.4):P.spot(F((XO(0),y,wall(y)[3]-.42),(1,0,0),up),K)
    for y in np.arange(33.6,54.4,5.):P.spot(F((XO(0),y,wall(y)[3]-.42),(1,0,0),up),K)
    zf=RAIL[-1,4]                                                            # lips under the floor sheet
    for x0,x1 in((XI(70)-1.05,XI(70)+.5),(XO(70)-.5,XO(70)+1.05)):
        o=1 if x1>40 else -1;xm=(x0+x1)/2;P.add.append(paint(F((xm,70.5,RAIL[-1,3]),(0,0,1),up).solid(x1-x0,18.6,.45,[(-.03,-T),(0,0)],2),K))
    # ---- spot welds: lap joint
    y=LAP+.75;a,b,t,u=wall(y)
    for q in(.2,.42,.62,.82):P.spot(inb(y,u+(t-u)*q).at(0,0,.045),B)
    for x in(39.0,41.6,44.2):P.spot(top(x,y).at(0,0,.045),B)
    # ---- end plate, set into the end of the box and welded round its edge; threaded holes for the bumper beam
    a,b,t,u=wall(Y0);e=F(((a+b)/2,Y0,(t+u)/2),(0,-1,0),(0,0,1))
    q=lambda o:e.solid(b-a-2*o,t-u-2*o,.6,[(0,-.07),(0,.2)],4)
    P.late.append(paint(q(.24)-q(.32),K))
    # ---- box bracket for the bumper beam, welded to the end plate, with a thread in its top and bottom face
    x0,x1,y0,z0,z1,by=BEAM_BOX;c=((x0+x1)/2,0,(z0+z1)/2)
    def bar(g,ya,yb,r=.6):
        w,h=(x1-x0)/2+g,(z1-z0)/2+g;q=[(sx*(w-r)+r*math.cos(t),sz*(h-r)+r*math.sin(t)) for sx,sz,t0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for t in np.radians(t0+np.arange(0,91,30))]
        return prism(q,yb-ya,(c[0],yb,c[2]),(0,-1,0),(1,0,0)) if (np.cross((0,-1,0),(1,0,0))@np.array((0,0,1)))**2>.5 else None
    P.add+=[paint(csg.hull(bar(0,y0+.2,Y0+.05),bar(-.2,y0,Y0)),K),paint(csg.hull(bar(.32,Y0-.12,Y0+.05),bar(.02,Y0-.4,Y0)),'weld')]
    P.late.append(paint(bar(-.45,y0-.3,y0+2.2),'bore'))
    oc=[(x0-.3,y0+.1),(43.2,y0+1.4),(46.3,y0+3.4),(47.2,y0+4.1)];oc2=[(x0-.3,y0-.01),(43.2,y0-.01),(46.3,y0+.4),(47.2,y0+.7)]        # the outer upper corner follows the bumper cover
    for (a,b),(c_,d) in zip(zip(oc,oc[1:]),zip(oc2,oc2[1:])):P.late.append(paint(M.hull_points(np.array([(x,y,z) for q,z in((a,z1+.3),(b,z1+.3),(c_,z1-6.2),(d,z1-6.2),(c_,z0-.3),(d,z0-.3)) for x,y in(q,(q[0],y0-6))])),K))
    for z,q in((z1,1),(z0,-1)):P.late.append(tapped(((x0+x1)/2,by,z),(0,0,q),.4,1.2))
    if s<0:P.late.append(tapped((41.0,-18.3,RAIL[0,4]),(0,0,-1),.3,1.4))      # air pipe No. 5
    room=body_loft(Y0+.3,Y1+1,.66,1,False,3);H=union([a+(b^room) if b else a for a,b in P.hollow]+[M.cube((2.6,FIRE_F-51,2.6)).translate((37,51,-51.8)),body_loft(79,81,T,1,False,2)])
    if '-v' in sys.argv:print([(n,len(l),sum(q.num_tri() for q in l)) for n,l in(('add',P.add),('cut',P.cut),('late',P.late),('studs',P.late_add))],'box',g.num_tri(),'rooms',H.num_tri())
    g=union([g]+P.add);g=cut(g,[paint(H,'bore')]+P.cut)
    # recess over the rear bolt of the upper suspension arm: a round channel pressed into the inboard lower edge, with its own wall
    ux,(_,uy),uz=CM['up'];ch=lambda r:csg.hull(rod((ux,uy-3.6,uz),(ux,uy+6,uz),r,30),rod((ux,uy+6,uz),(ux,uy+6+r*.45,uz),r*.72,30))
    g=union([g,paint(ch(2.95)^body_loft(uy-3.7,uy+12,.02,1,False,3),'body')]);g=cut(g,[paint(ch(2.7),'body')]+P.late);g=union([g]+P.late_add)
    g=g.simplify(.022)
    return g if s>0 else g.mirror((1,0,0))
if __name__=='__main__':
    O=[]
    for s in(1,-1):
        g=rail_solid(s);print(SIDE[s],'pieces',sorted((round(c.volume(),3) for c in g.decompose()),reverse=True)[:6],'tris',g.num_tri());O.append(tidy(colours(make('frame_rail_'+SIDE[s],g,'body',32))))
    save('frame_rails',O)
