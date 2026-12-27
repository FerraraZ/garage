"""Dashboard shell of the NB: soft upper pad, airbag cover, hazard switch, lower dash with cheeks, glovebox, driver's knee panel.
The skins are smooth functions of two surface coordinates; dense triangles are laid on them with exact openings and rolled edges, and the exact normals are kept."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dashlib import *
from scipy.interpolate import PchipInterpolator,RectBivariateSpline
from scipy.ndimage import gaussian_filter1d,minimum_filter,gaussian_filter
from scipy.spatial import cKDTree
from dashlib import J as J_
from csg import union,cut,rod,paint,prism,place,hull,rev,cs,M as MF
import manifold3d as m3
A=lambda *p:np.array(p,float)
FAST='--fast' in sys.argv;TOL=.06;KEEP=set()
rng=np.random.default_rng(7);REGN=[]
unit=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
ss=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
ZR=-8.0;yp=lambda z:76+(ZR-z)*.4045                        # y of the center panel plane at height z
# ------------------------------------------------------------------ skins
class Skin:
    """smooth surface P(u,v) from a grid of points; u, v are close to real centimetres"""
    def __init__(s,u,v,P,flip=False,k=1.5):
        s.u,s.v,s.k=u,v,k;s.f=[RectBivariateSpline(u,v,P[:,:,i]) for i in range(3)];s.sg=-1 if flip else 1
        U,W=np.meshgrid(u,v,indexing='ij');s.UV=np.stack([U,W],-1).reshape(-1,2);s.P=P;s.tree=cKDTree(P.reshape(-1,3));s.tree2=cKDTree(P.reshape(-1,3)[:,[0,2]])
        N=s.n(s.UV).reshape(*U.shape,3);J=s.J(s.UV);lu,lv=[np.linalg.norm(J[:,:,i],axis=1).reshape(U.shape) for i in(0,1)]
        ku=np.linalg.norm(np.gradient(N,u,axis=0),axis=2)/lu;kv=np.linalg.norm(np.gradient(N,v,axis=1),axis=2)/lv
        s.st=RectBivariateSpline(u,v,gaussian_filter(np.clip(np.maximum(lu,lv),1.15,4)/1.15,2),kx=1,ky=1)
        s.kap=RectBivariateSpline(u,v,gaussian_filter(np.maximum(ku,kv),2),kx=1,ky=1)
    def p(s,q,d=0):
        q=np.asarray(q,float);r=np.stack([f(q[...,0],q[...,1],grid=False) for f in s.f],-1);return r+(s.n(q)*d if np.ndim(d) or d else 0) if not np.ndim(d) else r+s.n(q)*np.asarray(d)[...,None]
    def J(s,q):q=np.asarray(q,float);return np.stack([np.stack([f(q[...,0],q[...,1],dx=a,dy=b,grid=False) for f in s.f],-1) for a,b in((1,0),(0,1))],-1)
    def n(s,q):j=s.J(q);return unit(np.cross(j[...,0],j[...,1]))*s.sg
    def inv(s,P,it=6):
        """nearest surface coordinates of points in space"""
        P=np.atleast_2d(np.asarray(P,float));q=s.UV[s.tree.query(P)[1]].copy()
        for _ in range(it):q+=np.einsum('nij,nj->ni',np.linalg.pinv(s.J(q)),P-s.p(q));q[:,0]=np.clip(q[:,0],s.u[0],s.u[-1]);q[:,1]=np.clip(q[:,1],s.v[0],s.v[-1])
        return q
    def xz(s,X,vmin=-1e9,vmax=1e9):
        """surface coordinates of points given as seen from behind the car (x, z)"""
        X=np.atleast_2d(np.asarray(X,float));ok=(s.UV[:,1]>=vmin)&(s.UV[:,1]<=vmax);t=cKDTree(s.P.reshape(-1,3)[ok][:,[0,2]]);q=s.UV[ok][t.query(X)[1]].copy()
        for _ in range(8):
            j=s.J(q)[:,[0,2],:];q+=np.clip(np.einsum('nij,nj->ni',np.linalg.pinv(j),X-s.p(q)[:,[0,2]]),-1,1);q[:,0]=np.clip(q[:,0],s.u[0],s.u[-1]);q[:,1]=np.clip(q[:,1],s.v[0],s.v[-1])
        return q
def odd(a,sig,ax):
    """gaussian smoothing that keeps the ends where they are"""
    a=np.moveaxis(a,ax,0);n=int(4*sig)+1;n=min(n,len(a)-1);b=np.concatenate([2*a[:1]-a[n:0:-1],a,2*a[-1:]-a[-2:-n-2:-1]]);return np.moveaxis(gaussian_filter1d(b,sig,axis=0)[n:-n],0,ax)
def net(us,vs,C,su,sv,du=.25,dv=.2):
    """control points C[iu][iv]=(x,y,z) -> smooth dense grid"""
    C=np.array(C,float);u=np.linspace(us[0],us[-1],int((us[-1]-us[0])/du)+1);v=np.linspace(vs[0],vs[-1],int((vs[-1]-vs[0])/dv)+1)
    G=PchipInterpolator(vs,C,axis=1)(v);G=PchipInterpolator(us,G,axis=0)(u);return u,v,odd(odd(G,su/du,0),sv/dv,1)
# ------------------------------------------------------------------ outlines
def smooth_loop(pts,r,step=.45):
    """closed outline with rounded corners (r one number or one per point), points about step apart, counter-clockwise"""
    P=np.array(pts,float)
    if np.ndim(r)==0:r=[r]*len(P)
    if (P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]).sum()<0:P=P[::-1];r=list(r)[::-1]
    o=[]
    for i in range(len(P)):
        a,b,c=P[i-1],P[i],P[(i+1)%len(P)];u,w=unit(a-b),unit(c-b);an=math.acos(np.clip(u@w,-1,1))
        if r[i]<.02 or an>3.1:o.append(b);continue
        t=min(r[i]/math.tan(an/2),.49*min(np.linalg.norm(a-b),np.linalg.norm(c-b)));R=t*math.tan(an/2);m=b+unit(u+w)*R/math.sin(an/2);p0,p1=b+u*t-m,b+w*t-m;ph=math.pi-an
        n=max(2,int(math.ceil(max(R*ph/step,ph/.33))))
        for k in range(n+1):f=k/n;o.append(m+(p0*math.sin((1-f)*ph)+p1*math.sin(f*ph))/math.sin(ph))
    return dense(o,step)
def dense(o,step):
    q=[];o=[np.array(p) for p in o]
    for a,b in zip(o,o[1:]+o[:1]):
        L=np.linalg.norm(b-a)
        if L<1e-3:continue
        n=max(1,int(math.ceil(L/step-.05)));q+=[a+(b-a)*k/n for k in range(n)]
    return np.array(q)
def cspline(pts,step=.45,closed=True):
    """smooth curve through points"""
    P=[np.array(p,float) for p in pts];q=[P[-1]]+P+P[:2] if closed else [2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3];n=max(2,int(np.linalg.norm(c-b)/step+.5))
        for k in range(n):t=k/n;o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o if closed else o+[P[-1]])
def ccw(P):return P if (P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]).sum()>0 else P[::-1]
def inside(q,L):
    x,y=q[:,0][:,None],q[:,1][:,None];a=L;b=np.roll(L,-1,0);o=np.zeros(len(q),bool)
    for i in range(0,len(L),200):
        A_,B=a[i:i+200],b[i:i+200];c=(A_[:,1]>y)!=(B[:,1]>y);xx=A_[:,0]+(y-A_[:,1])*(B[:,0]-A_[:,0])/np.where(B[:,1]==A_[:,1],1e-12,B[:,1]-A_[:,1]);o^=((c&(x<xx)).sum(1)%2).astype(bool)
    return o
def shift(S,L,d,inn=True):
    """outline moved d cm (in space) to its left on the skin"""
    if not np.any(d):return L.copy()
    t=np.roll(L,-1,0)-np.roll(L,1,0);J=S.J(L);T=unit(np.einsum('nij,nj->ni',J,unit(t)));n=S.n(L)*S.sg
    w=np.cross(n,T);j=np.einsum('nij,ni->nj',J,w)
    G=np.einsum('nji,njk->nik',J,J);return L+np.linalg.solve(G,j[:,:,None])[:,:,0]*d
def crossing(P,ln):
    b=0;E=[]
    for n in ln:E+=[(b+i,b+(i+1)%n) for i in range(n)];b+=n
    E=np.array(E);p=P[E[:,0]];r=P[E[:,1]]-p
    for i in range(len(E)):
        d=r[i,0]*r[:,1]-r[i,1]*r[:,0];d=np.where(abs(d)<1e-3,1e9,d);e=p-p[i];t=(e[:,0]*r[:,1]-e[:,1]*r[:,0])/d;u=(e[:,0]*r[i,1]-e[:,1]*r[i,0])/d
        w=np.where((t>1e-5)&(t<1-1e-5)&(u>1e-5)&(u<1-1e-5)&(E[:,0]!=E[i,0])&(E[:,1]!=E[i,0])&(E[:,0]!=E[i,1]))[0]
        for j in w[:1]:print('   crossing at',np.round(p[i],2),np.round(p[j],2))
    raise SystemExit('outlines cross')
def cdt(P,loops):
    from mathutils.geometry import delaunay_2d_cdt
    ed=[];b=0
    for n in loops:ed+=[(b+i,b+(i+1)%n) for i in range(n)];b+=n
    v,_,f,ov,_,_=delaunay_2d_cdt([V((float(x),float(y))) for x,y in P],ed,[],0,1e-7)
    mp=[o[0] if o else -1 for o in ov];-1 in mp and (print('   new points',[tuple(np.round(tuple(v[i]),3)) for i,x in enumerate(mp) if x<0][:5]),crossing(P,loops));return np.array([[mp[i] for i in t] for t in f])
def fill(S,loops,hmin,hmax,tol,grow=.45,relax=14,feat=None):
    """points and triangles between outlines (first = outer, rest = holes)"""
    out,holes=loops[0],loops[1:];lo,hi=out.min(0),out.max(0);B=np.vstack(loops);bs=np.concatenate([np.linalg.norm(np.roll(l,-1,0)-l,axis=1) for l in loops]);nf=0
    if feat is not None:                                         # rows of points along a crease
        q,w=feat;ok=inside(q,out)&(cKDTree(B).query(q)[0]>.3)
        for l in holes:ok&=~inside(q,l)
        B=np.vstack([B,q[ok]]);bs=np.r_[bs,w[ok]];nf=int(ok.sum())
    bt=cKDTree(B)
    def h(q):
        k=np.maximum(S.kap(q[:,0],q[:,1],grid=False),1e-4);m_=S.st(q[:,0],q[:,1],grid=False);a=np.clip(np.sqrt(8*tol/k),hmin,hmax)/m_;d,i=bt.query(q);return np.minimum(a,np.maximum(bs[i],hmin*.8)+grow*d)
    n=int((hi-lo).prod()/hmin**2*9);C=rng.random((min(n,160000),2))*(hi-lo)+lo;C=C[inside(C,out)]
    for l in holes:C=C[~inside(C,l)]
    H=h(C);d,_=bt.query(C);ok=d>.72*H;C,H=C[ok],H[ok];od=np.argsort(H+rng.random(len(H))*.02);cell=hmax;grid={};keep=[]
    for i in od:
        c=C[i];r=.86*H[i];g=(int(c[0]//cell),int(c[1]//cell));bad=False
        for a in(-1,0,1):
            for b in(-1,0,1):
                for x,y in grid.get((g[0]+a,g[1]+b),()):
                    if (x-c[0])**2+(y-c[1])**2<r*r:bad=True;break
                if bad:break
            if bad:break
        if not bad:grid.setdefault(g,[]).append((c[0],c[1]));keep.append(i)
    P=np.vstack([B,C[keep]]);nb=len(B)+nf;ln=[len(l) for l in loops]
    def tri():
        T=cdt(P,ln);c=P[T].mean(1);a=P[T[:,1]]-P[T[:,0]];b=P[T[:,2]]-P[T[:,0]];k=inside(c,out)&(np.abs(a[:,0]*b[:,1]-a[:,1]*b[:,0])>1e-6)
        for l in holes:k&=~inside(c,l)
        return T[k]
    for r in range(relax):
        if r%4==0:T=tri();E=np.unique(np.sort(np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1),axis=0)
        H=h(P)
        w=np.linalg.norm(P[E[:,0]]-P[E[:,1]],axis=1)/(.5*(H[E[:,0]]+H[E[:,1]]))
        s=np.zeros_like(P);c=np.zeros(len(P))
        for a,b in((0,1),(1,0)):np.add.at(s,E[:,a],P[E[:,b]]*w[:,None]);np.add.at(c,E[:,a],w)
        Q=s/np.maximum(c,1e-9)[:,None];P[nb:]+=.6*(Q[nb:]-P[nb:])
    return P,tri(),ln
def solidof(v,t):
    t=np.asarray(t)
    try:g=MF(m3.Mesh64(np.asarray(v,float),t.astype('uint64')))
    except Exception as x:
        print('   bad solid',x);e={}
        for a in t:
            for i in range(3):k=(a[i],a[(i+1)%3]);e[k]=e.get(k,0)+1
        print('   open edges',sum(1 for k in e if (k[1],k[0]) not in e),'double',sum(1 for k in e if e[k]>1));print([(k,np.round(v[k[0]],2),np.round(v[k[1]],2)) for k in e if (k[1],k[0]) not in e or e[k]>1][:8],len(v));raise SystemExit(1)
    return g if g.volume()>0 else solidof(v,t[:,::-1])
def sheet(S,outer,holes=(),T=.35,roll=.3,hrolls=None,steps=3,hmin=.35,hmax=2.1,tol=.012,back=2.2,lift=None,base=0,mat='dashpad',feat=None,sag=0,btol=.14):
    """closed plate on skin S: outline and holes with rolled edges on the seen side. lift(uv): extra height. Returns an exact solid"""
    if FAST:tol*=3;hmin*=1.6
    L=[ccw(np.array(outer))]+[ccw(np.array(h))[::-1] for h in holes];st=[steps]*len(L) if np.ndim(steps)==0 else list(steps);R=[roll]+(list(hrolls) if hrolls is not None else [roll]*len(holes));lf=lift or (lambda q:np.zeros(len(q)))
    V_,N_,Q_,rings=[],[],[],[];n0=0
    for l,r,ns in zip(L,R,st):
        rr=[]
        for k in range(ns+1):
            th=math.pi/2*(1-(k/max(ns,1)));d=r*(1-math.sin(th));q=shift(S,l,d)
            n=S.n(q);J=S.J(l);t=unit(np.einsum('nij,nj->ni',J,unit(np.roll(l,-1,0)-np.roll(l,1,0))));o=-np.cross(S.n(l)*S.sg,t);o=unit(o-n*(o*n).sum(1)[:,None])
            V_.append(S.p(q)+n*(lf(q)+base-r*(1-math.cos(th)))[:,None]);N_.append(n*math.cos(th)+o*math.sin(th));Q_.append(q);rr.append(np.arange(n0,n0+len(l)));n0+=len(l)
        rings.append(rr)
    F=[]
    def strip(a,b):
        n=len(a);i=np.arange(n);j=(i+1)%n;F.append(np.c_[a[i],a[j],b[j]]);F.append(np.c_[a[i],b[j],b[i]])
    for rr in rings:
        for a,b in zip(rr,rr[1:]):strip(a,b)
    inn=[Q_[i-1] for i in np.cumsum([n+1 for n in st])]
    P,tr,ln=fill(S,inn,hmin,hmax,tol,feat=feat);mp=np.concatenate([rr[-1] for rr in rings]+[np.arange(n0,n0+len(P)-sum(ln))]);q=P[sum(ln):]
    n=S.n(q)
    if lift:
        e=1e-3;g=np.stack([(lf(q+A(e,0))-lf(q-A(e,0)))/2/e,(lf(q+A(0,e))-lf(q-A(0,e)))/2/e],-1);Ji=np.linalg.pinv(S.J(q));n2=unit(n-np.einsum('nij,ni->nj',Ji,g))
    else:n2=n
    V_.append(S.p(q)+n*(lf(q)+base)[:,None]);N_.append(n2);Q_.append(q);F.append(mp[tr]);n0+=len(q)
    # back side: coarser, same outline points
    bl=[shift(S,l,0) for l in L];P2,t2,_=fill(S,bl,hmin*back,hmax*1.0,max(btol,tol*2.2 if btol==.14 else 0),relax=8);b0=n0;dp=np.full(len(P2),T);dp[sum(len(l) for l in L):]+=sag;V_.append(S.p(P2)+S.n(P2)*(base-dp)[:,None]);F.append(t2[:,::-1]+b0);o=0
    for rr,l in zip(rings,L):n=len(l);strip(np.arange(b0+o,b0+o+n),rr[0]);o+=n
    f=np.vstack(F);v=np.vstack(V_)
    if '--count' in sys.argv:print('   sheet: rolled edges',sum(len(x) for x in F[:-1-2*len(L)-1]),'front',len(tr),'back',len(t2),'walls',2*sum(len(l) for l in L))
    if S.sg<0:f=f[:,::-1]
    REGN.append((v[:b0],np.vstack(N_),np.vstack(Q_),S));return paint(solidof(v,f),mat)
def band(S,L,ds,hs,mat='dashhard',keep=0):
    """closed collar along an outline: ds=(d of one side, d of the other side) to the left of the outline, hs=(top, bottom) heights along the normal"""
    L=ccw(np.array(L));a,b=shift(S,L,ds[0]),shift(S,L,ds[1]);n=len(L);v=np.vstack([S.p(a)+S.n(a)*hs[0],S.p(b)+S.n(b)*hs[0],S.p(b)+S.n(b)*hs[1],S.p(a)+S.n(a)*hs[1]]);i=np.arange(n);j=(i+1)%n;F=[]
    for k in range(4):p,q=k*n,((k+1)%4)*n;F+=[np.c_[p+i,p+j,q+j],np.c_[p+i,q+j,q+i]]
    g=paint(solidof(v,np.vstack(F)),mat);keep and KEEP.add(g.original_id());return g
def bx(c,s,R=None,bev=0):
    """box with small chamfers: middle c, sizes s, R columns = its axes"""
    if not bev:return MF.cube(tuple(s),True).transform(np.c_[np.eye(3) if R is None else np.array(R),np.array(c,float)])
    a,b,h=[q/2 for q in s];e=min(bev,a*.6,b*.6,h*.6);g=MF.batch_hull([MF.cube((2*(a-(k!=0)*e),2*(b-(k!=1)*e),2*(h-(k!=2)*e)),True) for k in range(3)])
    R=np.eye(3) if R is None else np.array(R);return g.transform(np.c_[R,np.array(c,float)])
def plate(pts,h,p,x,y,mat='dashhard'):
    """flat outline pts in the axes x,y from p, thick h along x cross y"""
    x,y=unit(A(*x)),unit(A(*y));g=cs(pts).extrude(h);return paint(g.transform(np.c_[x,y,np.cross(x,y),np.array(p,float)]),mat)
def slab(loops,h,p,x,y,mat='dashhard'):
    """flat plate with an even net of triangles: outline and holes in the axes x, y from p, thick h along x cross y"""
    x,y=unit(A(*x)),unit(A(*y));L=[ccw(np.array(l,float)) for l in loops];L=[dense(l,2.7) for l in L];B=np.vstack(L);lo,hi=B.min(0),B.max(0);q=np.array([(a+(1.3 if k%2 else 0),b) for k,b in enumerate(np.arange(lo[1]+.9,hi[1],2.2)) for a in np.arange(lo[0]+.9,hi[0],2.6)]).reshape(-1,2)
    ins=lambda q:inside(q,L[0])&np.all([~inside(q,l) for l in L[1:]]+[np.ones(len(q),bool)],0);q=q[ins(q)];q=q[cKDTree(dense_all(L)).query(q)[0]>1.0] if len(q) else q;P=np.vstack([B,q]);ln=[len(l) for l in L];T=cdt(P,ln);d=P[T[:,1]]-P[T[:,0]];e=P[T[:,2]]-P[T[:,0]];T=T[ins(P[T].mean(1))&(np.abs(d[:,0]*e[:,1]-d[:,1]*e[:,0])>1e-7)];n=len(P)
    z=np.cross(x,y);v0=np.array(p,float)+P[:,:1]*x+P[:,1:]*y;v=np.vstack([v0,v0+z*h]);F0=np.vstack([T,T[:,::-1]+n])
    # walls turned so that every edge is used once each way
    want={(a,b) for t in F0 for a,b in((t[0],t[1]),(t[1],t[2]),(t[2],t[0]))};o=0;W_=[]
    for k in ln:
        i=np.arange(o,o+k);j=np.r_[i[1:],i[0]];o+=k
        for a,b in zip(i,j):W_+=[(b,a,a+n),(b,a+n,b+n)] if (a,b) in want else [(a,b,b+n),(a,b+n,a+n)]
    g=paint(solidof(v,np.vstack([F0,np.array(W_)])),mat);KEEP.add(g.original_id());return g
def dense_all(L):return np.vstack([dense(l,.5) for l in L])
def polys(c):
    """pieces of a cross-section as lists of outlines for slab()"""
    return [sorted((np.array(p) for p in q.to_polygons()),key=lambda p:-np.ptp(p[:,0])*np.ptp(p[:,1])) for q in c.decompose()]
def build(name,g,m,ang=38,smooth=()):
    """object from a solid, with the exact normals and even grain on the skins"""
    if '--count' in sys.argv and isinstance(g,Many):
        q=[]
        for x in g.g:z=csg.make('zz',x if x.original_id() in KEEP else x.simplify(2e-4),m,lib.col,MATS,ang);finalize(z);q.append((x.num_tri(),sum(len(p.vertices)-2 for p in z.data.polygons),tuple(np.round(x.bounding_box()).astype(int).tolist())));bpy.data.objects.remove(z)
        print('   pieces',repr(sorted(q,key=lambda a:-a[1])))
    o=csg.make(name,g.simplify(2e-4),m,lib.col,MATS,ang);finalize(o);me=o.data;nv=len(me.vertices);v=np.empty(nv*3);me.vertices.foreach_get('co',v);v=v.reshape(-1,3)
    nl=len(me.loops);li=np.empty(nl,int);me.loops.foreach_get('vertex_index',li);cn=np.empty(nl*3);me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3);uvl=me.uv_layers[0];uv=np.empty(nl*2);uvl.data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
    fs=np.empty(len(me.polygons),int);me.polygons.foreach_get('loop_start',fs);ft=np.empty(len(me.polygons),int);me.polygons.foreach_get('loop_total',ft);fi=np.repeat(np.arange(len(fs)),ft);fn=np.empty(len(fs)*3);me.polygons.foreach_get('normal',fn);fn=fn.reshape(-1,3)[fi];mk=[x.get('uvs',.3) for x in me.materials];mi=np.empty(len(fs),int);me.polygons.foreach_get('material_index',mi);mk=np.array(mk)[mi][fi]
    for P,N,Q,S in REGN:
        d,i=cKDTree(P).query(v[li]);w=np.where((d<2e-4)&((fn*N[i]).sum(1)>.7))[0];cn[w]=N[i[w]]
        near=(d<3)&((fn*N[i]).sum(1)>.6);full=np.zeros(len(fs),int);np.add.at(full,fi,near.astype(int));w=near&(full[fi]==ft[fi])
        q=Q[i[w]]+np.einsum('nij,nj->ni',np.linalg.pinv(S.J(Q[i[w]])),v[li[w]]-P[i[w]]);uv[w]=q*mk[w][:,None]
    uvl.data.foreach_set('uv',uv.ravel());me.normals_split_custom_set([tuple(x) for x in cn]);print('  ',name,len(me.polygons),flush=True);return o
# ================================================================== upper pad
XS=[-64,-55.5,-47,-38,-22,-15,-11.7,0,11.7,17,24,34,48,55.5,64]
def mk_pad():
    end=[(63.5,5.0),(66,5.7),(68.4,4.9),(70.1,2.9),(71.2,.3),(71.8,-2.8),(72.1,-6),(72.0,-9.95)]
    ev=[(62.6,6.0),(66,7.0),(69.4,5.9),(71.9,3.4),(73.6,.8),(74.7,-2.2),(75.3,-5.6),(74.6,-9.95)]
    pm=[(62.5,6.2),(66.4,7.4),(70.2,6.4),(73.4,3.7),(75.3,.2),(76.2,-3.4),(76.0,-6.3),(75.1,-9.95)]
    p38=[(62.5,6.2),(66.5,7.5),(70.9,6.5),(74.3,3.8),(76.3,.3),(76.95,-3.5),(76.4,-6.3),(75.5,-9.95)]
    p22=[(62.5,6.2),(66.2,7.5),(70.0,6.2),(73.2,3.5),(75.2,.3),(76.1,-3.4),(75.9,-6.2),(75.2,-9.95)]
    p15=[(62.5,6.2),(66,7.4),(68.8,5.9),(71.0,3.2),(72.6,.4),(74.0,-3),(75.1,-6),(75.5,-9.5)]
    c12=[(62.5,6.2),(65.8,7.3),(68.3,5.6),(70.4,3.0),(72.3,.2),(74.3,-2.9),(76.0,-6.0),(77.2,-8.75)]
    c0=[(62.5,6.2),(65.5,7.4),(67.8,5.6),(70.0,3.0),(72.7,.5),(74.45,-2.2),(75.4,-5.2),(76.7,-8.75)]
    d12=[(62.5,6.2),(65.8,7.7),(68.4,6.4),(70.6,3.6),(72.2,.4),(74.2,-2.9),(76.0,-6.0),(77.2,-8.75)]
    d17=[(62.5,6.2),(66,7.9),(69,7.2),(71.2,4.3),(72.5,.6),(73.4,-3),(73.9,-6.4),(74.6,-9.95)]
    d24=[(62.5,6.2),(66,7.9),(69,7.2),(71.6,4.3),(73,.6),(73.6,-3),(74,-6.4),(74.5,-9.95)]
    S=[end,ev,pm,p38,p22,p15,c12,c0,d12,d17,d24,d24,d24,ev,end]
    r=np.array(p38);vs=np.r_[0,np.cumsum(np.linalg.norm(np.diff(r,axis=0),axis=1))]
    C=[[(x,*q) for q in s] for x,s in zip(XS,S)];u,v,P=net(XS,vs,C,1.3,.9)
    B=Skin(u,v,P);q=B.UV;p0=B.p(q);n=B.n(q);h=np.zeros(len(q));SD=[]
    # raised pods of the four round vents, running back into the pad
    for k,w in IF['vents'].items():
        c,d=A(*w['center']),unit(A(*w['dir']));SD.append((c,d,5.0))
    def pod(p,c,d,Rf,wf=.14,rc=1.05):
        w=(p-c)@d;b=np.maximum(wf-w,0);ax=np.zeros_like(p)+c;t=A(-d[0]*.4,-1,.02);t=t/(-(t@d));ax=c+d*wf+b[:,None]*t
        ax=np.where((w<wf)[:,None],ax,c+d*w[:,None]);e=p-ax;e=e-(e@d)[:,None]*d;rho=np.linalg.norm(e,axis=1);qx=rho-(Rf+.07*b-rc);qy=w-(wf-rc)
        return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-rc
    def g(h):
        o=h.copy();pp=p0+n*h[:,None]
        for c,d,R in SD:o=csg.smin(o,pod(pp,c,d,R),1.9)
        return o
    lo,hi=np.full(len(q),-.6),np.full(len(q),7.)
    for _ in range(34):m=(lo+hi)/2;s=g(m)>0;hi=np.where(s,m,hi);lo=np.where(s,lo,m)
    P=p0+n*((lo+hi)/2)[:,None]
    def flat(P,c,d,w0,r0,r1):
        """even seat for a round part"""
        a=P-c;w=a@d;r=np.linalg.norm(a-w[:,None]*d,axis=1);f=(1-ss((r-r0)/(r1-r0)))*(np.abs(w-w0)<3);return P+d*((w0-w)*f)[:,None]
    P=P.reshape(*B.P.shape);P=odd(odd(P,1.2,0),1.5,1).reshape(-1,3)
    for c,d,R in SD:P=flat(P,c,d,.14,4.3,7.0)
    hz=at('dash.hazard');P=flat(P,A(*hz),A(*axis('dash.hazard')),.05,2.4,3.6)
    P=P.reshape(*B.P.shape);P=odd(odd(P,3,0),3.6,1).reshape(-1,3)
    for c,d,R in SD:P=flat(P,c,d,.14,4.35,5.9)
    P=flat(P,A(*hz),A(*axis('dash.hazard')),.05,2.4,3.7);P=P.reshape(*B.P.shape);return Skin(u,v,odd(odd(P,.8,0),1,1))
PAD=mk_pad();VE=PAD.v[-1]
def circ(S,c,d,r,n):
    x,y,z=frame(d);c=V(c);return S.inv([c+(x*math.cos(a)+y*math.sin(a))*r for a in np.arange(n)*2*math.pi/n])
W_=23.44;NT=-5.42                                             # center panel plus its gap
def pxz(x,z):return PAD.xz([(x,z)],vmin=4.5)[0]
def ucut(S,x0,x1,z0,zt,r,step=.5,**k):
    """points of a notch seen from behind: up at x0, over at height zt, down at x1 (rounded top corners r)"""
    L=smooth_loop([(x0,z0-9),(x0,zt),(x1,zt),(x1,z0-9)],[0,r,r,0],step);L=L[::-1] if (x0>x1) else L
    i=int(np.argmin(np.hypot(L[:,0]-x0,L[:,1]-(z0-9))));L=np.roll(L,-i,0)
    if abs(L[1][0]-x0)>.01:L=np.roll(L[::-1],1,0)
    L=np.array([p for p in L if p[1]>z0]);return S.xz(L,**k)
def NOTCH():
    L=smooth_loop([(W_/2,-20),(W_/2,NT),(-W_/2,NT),(-W_/2,-20)],[0,2.3,2.3,0],1.9);L=L[L[:,1]>-8.0];i=int(np.argmin(np.hypot(L[:,0]-W_/2,L[:,1]+8)));return sorted(L.tolist(),key=lambda p:math.atan2(p[1]+12,p[0]))
def padedge():
    """outline of the pad: ends, front, seam with the notch over the center panel"""
    b=ucut(PAD,W_/2,-W_/2,-7.6,NT,2.3,.95,vmin=4.5)
    o=[(-64,0),(64,0),(64,VE)];r=[1.6,1.6,1.2]
    for n in(b,):o+=[(n[0][0],VE),*map(tuple,n),(n[-1][0],VE)];r+=[.62]+[0]*len(n)+[.62]
    return smooth_loop(o+[(-64,VE)],r+[1.2],2.7)
def loops_of(c,step=.45,rmin=.3,dev=.03):
    """contours of a cross-section, outer first, with even points"""
    P=sorted((np.array(p) for p in c.to_polygons()),key=lambda p:-abs((p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]).sum()));o=[]
    def thin(p,e):
        a,b=p[0],p[-1];d=b-a;L=np.linalg.norm(d);h=np.abs(d[0]*(p[:,1]-a[1])-d[1]*(p[:,0]-a[0]))/L if L>1e-9 else np.linalg.norm(p-a,axis=1);i=int(np.argmax(h))
        return np.vstack([thin(p[:i+1],e)[:-1],thin(p[i:],e)]) if h[i]>e and 0<i<len(p)-1 else np.vstack([a,b])
    for p in P:
        i=int(np.argmax(np.linalg.norm(p-p[0],axis=1)));k=np.vstack([thin(p[:i+1],dev)[:-1],thin(np.vstack([p[i:],p[:1]]),dev)[:-1]]);q=[k[0]]
        for a in k[1:]:
            if np.linalg.norm(a-q[-1])>rmin:q.append(a)
        if np.linalg.norm(q[-1]-q[0])<rmin:q.pop()
        o.append(ccw(dense(q,step)))
    return o
def soft(c,a,b=None):
    """round the corners of a cross-section: outer corners by a, inner corners by b"""
    b=a if b is None else b;J=m3.JoinType.Round;c=c.offset(-a,J,2,24).offset(a+b,J,2,24).offset(-b,J,2,24);return c
def long(pts,x0,x1,n,mat,sx=2.3,sy=1.98):
    """profile (y, z) drawn from x0 to x1 in n even steps"""
    pts=dense([np.array(p) for p in pts],sy);n=int(math.ceil((x1-x0)/sx));g=paint(cs(pts).extrude(x1-x0,n-1).transform(np.c_[A(0,1,0),A(0,0,1),A(1,0,0),A(x0,0,0)]),mat);KEEP.add(g.original_id());return g
def quad(rings,mat='dashhard'):
    """solid through a row of four-cornered (or more) sections, open row"""
    return paint(csg.loft(rings),mat)
def beam(rings,mat='dashhard'):
    """like quad(), with sections every 2.6 cm; stays as it is"""
    r=[np.array(q,float) for q in rings];o=[]
    for a,b in zip(r,r[1:]):n=max(1,int(math.ceil(np.linalg.norm(b-a,axis=1).max()/2.6)));o+=[a+(b-a)*k/n for k in range(n)]
    g=quad(o+[r[-1]],mat);KEEP.add(g.original_id());return g
def comp(g,c=()):
    """pieces of one moulding: each is cut by the cutters that reach it, then all are kept together"""
    o=[]
    for x in g:
        if x.original_id() in KEEP:o.append(x);continue
        b=x.bounding_box();k=[y for y in c if all(b[i]<y.bounding_box()[i+3] and y.bounding_box()[i]<b[i+3] for i in range(3))];x=cut(x,k) if k else x
        if not x.is_empty():o.append(x.simplify(5e-4))
    return Many(o)
class Many:
    """several closed pieces kept as one part, without cutting them against each other"""
    def __init__(s,g):s.g=[q for x in g for q in (x.g if isinstance(x,Many) else [x])]
    def simplify(s,t):return Many([x if x.original_id() in KEEP else x.simplify(t) for x in s.g])
    def to_mesh64(s):
        class R:pass
        r=R();v=[];t=[];r.run_original_id=[];r.run_index=[0];n=k=0
        for x in s.g:
            m=x.to_mesh64();a=np.array(m.vert_properties)[:,:3];b=np.array(m.tri_verts).astype(int);v.append(a);t.append(b+n);n+=len(a)
            for i,o in enumerate(m.run_original_id):r.run_original_id.append(o);r.run_index.append(k+int(m.run_index[i+1]))
            k+=3*len(b)
        r.vert_properties=np.vstack(v);r.tri_verts=np.vstack(t);return r
def tubeloop(rs,mat,keep=0):
    """closed collar from rings of equal length: r0 -> r1 -> ... -> back to r0"""
    n=len(rs[0]);i=np.arange(n);j=(i+1)%n;F=[]
    for k in range(len(rs)):p,q=k*n,((k+1)%len(rs))*n;F+=[np.c_[p+i,p+j,q+j],np.c_[p+i,q+j,q+i]]
    g=paint(solidof(np.vstack(rs),np.vstack(F)),mat);keep and KEEP.add(g.original_id());return g
def slot8(S,q,s,h,top,spin=0):
    """cutter for a slot"""
    q=np.atleast_2d(q);p,n=S.p(q)[0],S.n(q)[0];x=S.J(q)[0][:,0];x=unit(x-n*(x@n));a,b=s[0]/2,s[1]/2;return place(cs([(a,b),(-a,b),(-a,-b),(a,-b)]).extrude(h),p+n*(top-h),n,x)
def on_skin(S,q,s,h,mat,top=0,spin=0,bev=0):
    """small box sitting on (h>0) or behind the skin at q: sizes s along x-ish and down-ish, from top-h to top along the normal"""
    q=np.atleast_2d(q);p,n=S.p(q)[0],S.n(q)[0];x=S.J(q)[0][:,0];x=unit(x-n*(x@n));y=np.cross(n,x);c_,s_=math.cos(spin),math.sin(spin);x,y=x*c_+y*s_,y*c_-x*s_
    return paint(bx(p+n*(top-h/2),(s[0],s[1],h),np.c_[x,y,n],bev),mat)
# ------------------------------------------------------------------ passenger airbag cover
def pz(x,z):return PAD.xz([(x,z)],vmin=5.5)[0]
DOOR_OUT=ccw(cspline([pz(-20.8,-4.1),pz(-26,-4.2),pz(-34,-4.2),pz(-42,-4.1),pz(-46.4,-3.7),pz(-48.9,-2.0),pz(-49.3,.8),pz(-48.6,3.6),(-47.4,7.0),(-44.6,5.6),(-39,5.3),(-31,5.3),(-22,5.35),(-17.2,5.35),(-14.6,5.75),(-13.5,6.9),(-13.45,8.6),pz(-13.8,4.6),pz(-14.5,2.4),pz(-15.4,.55),pz(-16.65,-1.45),pz(-18.35,-3.2)],1.2))
def mk_door():
    L=cspline([pz(-22.6,-1.65),pz(-30,-1.95),pz(-40,-1.95),pz(-45.6,-1.5),pz(-47.6,.6),(-49,8),(-49,3),(-14,3),(-13,8),pz(-15.4,3.6),pz(-17.8,.6),pz(-19.6,-.9)],.25);q=PAD.UV;ok=(q[:,0]<-9)&(q[:,0]>-53);d=np.full(len(q),9.);d[ok]=csg.poly2(q[ok],L)
    global CREASE
    R=[(shift(PAD,ccw(L),x)[::3],w) for x,w in((-.55,.7),(-.2,.5),(.12,.45),(.42,.45),(.76,.5),(1.15,.7))];CREASE=(np.vstack([r for r,_ in R]),np.concatenate([np.full(len(r),w) for r,w in R]))
    a=-d;h=.32*ss((a+.45)/1.05)+.05*np.exp(-((a-.62)/.42)**2);P=(PAD.p(q)+PAD.n(q)*np.where(ok,h,0)[:,None]).reshape(PAD.P.shape);return Skin(PAD.u,PAD.v,P)
DOOR=mk_door()
# ================================================================== lower dash: skins
US=[0,1.2,3.1,6,8.7,11.4,14.6,17.6,20.6,23.6,26.6,29.6,32.6,39.6,46.6,53];VS=[0,3.6,8.2,12.6,15.4,17.1,20.4,25];X0=10.4
def HW(z):return 11.6-2.3*max(0,((-8-z)/.9272-7)/16.5)**2             # half width of the center panel (same line as dash_panel.py)
def mk_low():
    e=lambda z:HW(z)+.12
    C=[[(e(z),yp(z)+.12,z) for z in(-8.85,-11.8,-15.6,-19.6,-23.2,-26.6)]+[(9.55,84.3,-30),(10.6,83.0,-37)],
       [(e(z)+1.2,yp(z)+.12,z) for z in(-8.9,-11.8,-15.6,-19.6,-23.2,-26.6)]+[(10.95,84.3,-30),(11.5,83.05,-37)],
       [(14.7,75.95,-9.3),(14.7,76.75,-11.9),(14.55,78.0,-15.6),(14.3,79.3,-19.6),(14.0,80.7,-23),(13.6,81.9,-26.6),(12.75,82.6,-30.4),(12.4,82.0,-37)],
       [(17.2,74.5,-9.95),(17.2,75.2,-12.2),(17.15,75.8,-15),(16.9,76.05,-17.7),(15.9,76.7,-20.0),(14.95,78.3,-24.8),(13.8,79.6,-30.6),(13.1,79.2,-37)],
       [(19.5,74.4,-9.95),(19.5,75.3,-12.4),(19.5,75.95,-15.2),(19.3,75.95,-17.9),(18.1,75.0,-19.7),(16.1,75,-23.2),(14.8,75.7,-30),(13.6,74.6,-36.8)],
       [(22,74.35,-9.95),(22,75.45,-12.5),(22,76.1,-15.4),(22,76.2,-18.1),(21.4,75.1,-19.65),(18.7,71.6,-21.3),(16.3,69.5,-28),(14.8,69,-35)]]
    # an even lower edge at z -20, with a belly that carries the knee panel round the steering column
    b=[(74.3,-9.95),(75.5,-12.6),(76.2,-15.6),(76.5,-18.1),(76.25,-19.4),(75.1,-20.0),(72.6,-20.1),(69,-19.8)];B=[(74.3,-9.95),(75.7,-13.2),(77.0,-17.2),(78.2,-21.2),(78.15,-23.7),(76.7,-24.88),(73.6,-25.75),(69,-25.6)]
    for x in(25,28,31,34,37,40,43,50):
        w=float(ss((9.4-abs(x-31))/7.2));q=[((1-w)*a[0]+w*c[0],(1-w)*a[1]+w*c[1]) for a,c in zip(b,B)];X=[x]*8 if x>25 else [25,25,25,25,24.9,24.2,22.8,20.5];C.append([(k,*p) for k,p in zip(X,q)])
    C.append([(57,y-.35,z) for y,z in b]);C.append([(63.4,y,z) for y,z in((72.0,-9.95),(72.8,-12.6),(73.2,-15.6),(73.6,-18.1),(73.4,-19.4),(72.3,-20),(70.2,-20.1),(67.5,-19.8))])
    return C
LC=mk_low();LOWD=Skin(*net(US,VS,LC,.9,1.0,du=.2),k=.3)
_c=[[(-x,y,z) for x,y,z in r] for r in LC];LOWP=Skin(*net(US,VS,_c,.9,1.0,du=.2),flip=True,k=.3)      # passenger side: cheek and the leaf beside the glovebox
def mk_gp():
    b=[(-.9,-9.95),(.25,-12.4),(.85,-15.2),(1.25,-17.5),(1.1,-18.75),(0,-19.4),(-3,-19.5),(-7,-19.3)];o=[]
    for x,d in((14,75.2),(17.4,75.35),(22,75.6),(29,75.95),(38,76.0),(47,75.75),(52,75.2),(57,74.2),(63.4,72.7)):o.append([(-x,d+y-(.35 if i==0 and x<18 else 0),z) for i,(y,z) in enumerate(b)])
    return Skin(*net([14,17.4,22,29,38,47,52,57,63.4],VS,o,1.2,1.0),flip=True,k=.3)
GP=mk_gp()                                                       # passenger side: glovebox door and the end piece
CSX=m3.CrossSection
def CP(L):c=CSX([ccw(np.array(L)).tolist()]);return c
def rect(a,b,c,d):return CSX([[(a,b),(c,b),(c,d),(a,d)]])
def dz(x,z):return LOWD.xz([(x,z)],vmin=-1,vmax=16)[0]
# driver's knee panel (manual 3119): cut-out under the column, a horn on each side, wraps under the edge
KNEE=CP(cspline([dz(23.65,-14.45),dz(24.75,-14.75),dz(25.7,-17.4),dz(27.0,-20.6),dz(28.7,-22.35),dz(31,-22.85),dz(33.3,-22.35),dz(35.0,-20.6),dz(36.3,-17.6),dz(38.4,-14.9),dz(41.2,-12.9),dz(44,-11.85),dz(46.8,-11.7),dz(48.5,-12.9),dz(49.0,-15.4),dz(48.4,-18.0),(34.6,17.2),(30,18.5),(25.5,19.2),(20.6,19.5),(15.7,19.2),(12.6,18.0),(11.2,16.6),dz(21.5,-19.0),dz(22.2,-18.15),dz(22.75,-17.1),dz(23.2,-15.8)],.35))
COLN=CP(smooth_loop([dz(22,-11),dz(40,-11),dz(40,-13.3),dz(38.5,-15.05),dz(36.6,-17.7),dz(35.2,-20.8),dz(33.4,-22.6),dz(31,-23.1),dz(28.6,-22.6),dz(26.8,-20.8),dz(25.5,-17.6),dz(24.7,-14.95),dz(23.5,-14.6),dz(22,-13.1)],[.7,.7,.7,0,0,0,0,0,0,0,0,0,.3,.7],.5))
HOOD=ccw(cspline([pz(18.4,-5.9),pz(19.3,-6.75),pz(24,-6.85),pz(31,-6.85),pz(38,-6.85),pz(42.7,-6.75),pz(43.6,-5.9),pz(43.9,-3.0),pz(43.8,-.6),pz(42.9,1.5),pz(40.9,3.25),pz(37.4,4.45),pz(31,4.95),pz(24.6,4.45),pz(21.1,3.25),pz(19.1,1.5),pz(18.2,-.6),pz(18.1,-3.0)],1.1))
CL='cluster.';BK={'dash_upper':[],'dash_lower':[]}
for k in range(1,8):BK[J[f'{CL}hood_clip.{k}']['a']].append(k)       # which part holds which clip of the hood
# === BUILD
begin()
def path_at(L,pts):
    """points of an outline nearest to the wanted surface places, with the outline's turn angle there"""
    L=np.array(L);o=[]
    for p in pts:i=int(np.argmin(np.hypot(*(L-np.array(p)).T)));t=L[(i+1)%len(L)]-L[i-1];o.append((L[i],math.atan2(t[1],t[0])))
    return o
def seamline(S,v,xs,y0,y1,z0,z1):
    """flat shelf along the seam: xs = surface u values, y measured back from the skin, z from the seam"""
    r=[];m_=2.88 if y1-y0<.5 else 2.55;xs=[a+(b-a)*k/n for a,b in zip(xs,xs[1:]) for n in[max(1,int(math.ceil((b-a)/m_)))] for k in range(n)]+[xs[-1]]
    if min(abs(x) for x in xs)>17.5:xs=np.linspace(xs[0],xs[-1],int(math.ceil((xs[-1]-xs[0])/m_))+1)
    for u in xs:p=S.p(A(u,v));r.append([(p[0],p[1]-y0,p[2]+z0),(p[0],p[1]-y0,p[2]+z1),(p[0],p[1]-y1,p[2]+z1),(p[0],p[1]-y1,p[2]+z0)])
    return quad(r)
def upper():
    hz,hd=at('dash.hazard'),axis('dash.hazard');vents=list(IF['vents'].values());tri=lambda s:smooth_loop([(s*55.2,11.6),(s*60.2,11.2),(s*59.6,7.6)],.7,1.7)
    hole=[circ(PAD,w['center'],w['dir'],4.02,32) for w in vents]+[circ(PAD,hz,hd,2.2,32),shift(PAD,DOOR_OUT,-.07),HOOD,tri(1),tri(-1)]
    g=[sheet(PAD,padedge(),hole,hrolls=[.17]*4+[.3]+[.45,.28,.15,.15],roll=.26,hmin=.68,tol=.1,back=5,sag=.1,steps=[2,2,2,2,2,2,2,2,1,1])];c=[]
    for n_,w in IF['vents'].items():                             # even seat 0.3 thick with a round opening; on its back a place for each of the two clips
        o,d=A(*w['center']),unit(A(*w['dir']));ro=w['opening_d']/2;g.append(rev([(ro,-.3),(4.62,-.3),(4.3,0),(ro,0)],o,d,24));x=unit(np.cross(A(0,0,1),d));y=np.cross(d,x);R_=np.c_[x,y,d]
        for s_ in(-1,1):
            for t in(-1,1):g.append(bx(o+x*s_*4.12+y*t*.56-d*.42,(.95,.16,.34),R_))
            g.append(rod(o+x*s_*4.12-d*.46,o+x*s_*4.12-d*.2,.09,5))
    g.append(rev([(1.8,-1.5),(2.5,-1.5),(2.5,-.29),(2.2,-.29),(2.2,-1.3),(1.8,-1.3)],hz,hd,28))
    # airbag recess: wall, ledge with hook slots, pan, two brackets (manual 2921)
    D=DOOR_OUT;D2=D[::2];g+=[band(PAD,D2,(-.6,-.27),(-.25,-2.35),'dashpad',1),band(PAD,D2,(-.4,.33),(-1.0,-1.28),keep=1),sheet(PAD,shift(PAD,D[::4],-.45),T=.3,roll=0,steps=0,hmax=2.0,base=-2.12,hmin=1.9,tol=.9,back=1.0,mat='dashhard')]
    L=shift(PAD,D,.5);HK[:]=path_at(L,[(-22,6),(-31,6),(-41,6),(-47,9),pz(-48.5,-.5),pz(-43,-3.6),pz(-34,-3.6),pz(-25,-3.6),pz(-17.8,-1.4),pz(-14.5,3)])
    for u in(-26.5,-39.5):
        q=pz(u,1.2);g+=[on_skin(PAD,q,(2.2,3.4),.5,'steelblk',-1.75),on_skin(PAD,q+A(0,2.2),(2.2,1.4),.28,'steelblk',-1.95)];p,n=PAD.p(q),PAD.n(q);c.append(rod(p-n*2,p-n*1.5,.28,14))
    # seat of the cluster hood, pocket behind the dials, clip slots, pin hole, 4 screw bosses on arms, opening for the wires
    H=HOOD[::2];g.append(band(PAD,H,(-.4,1.6),(-.33,-.74)))
    a,b=shift(PAD,H,1.5),shift(PAD,H,1.18);r0,r1=PAD.p(a)-PAD.n(a)*.42,PAD.p(b)-PAD.n(b)*.72;YB=IF['cluster_hood']['opening']['y_front'];CX=IF['cluster_hood']['dial_faces']['center'][0]
    def bk(r,k,y):return np.c_[CX+(r[:,0]-CX)*k,np.full(len(r),y),-1+(r[:,2]+1)*(k-.03)]
    B0,B1=bk(r0,.985,YB),bk(r0,1.005,YB-.3);m0,m1=[[a_+(b_-a_)*f for f in(1/3,2/3)] for a_,b_ in((r0,B0),(r1,B1))];g.append(tubeloop([r0,r1,m1[0],m1[1],B1,B0,m0[1],m0[0]],'dashhard',1))
    g.append(slab([B1[:,[0,2]],rrect(7.4,2.9,.7,3)+A(CX+3,.6)],.3,(0,YB,0),(1,0,0),(0,0,1)))
    for k in BK['dash_upper']:                                    # slots run along y through the skin and a socket behind it
        p,(a_,b_)=at(f'{CL}hood_clip.{k}'),J[f'{CL}hood_clip.{k}']['size'];g.append(bx(p-V((0,1.5,0)),(a_+.7,1.5,b_+.6)));c.append(bx(p-V((0,.2,0)),(a_,3.6,b_)))
    p=at(CL+'hood_pin');g.append(rod(p-V((0,2.3,0)),p-V((0,.75,0)),.55,10));c.append(rod(p-V((0,2.05,0)),p+V((0,1.2,0)),J[CL+'hood_pin']['size']/2,20))
    for k in(1,2,3,4):
        i=f'{CL}boss.{k}';p,d=A(*at(i)),A(*axis(i));q=p-d*2.2;x=p[0]
        g.append(rev([(0,-2.3),(.66,-2.3),(.6,-.06),(.54,0),(0,0)],p,d,14));c.append(rod(p-d*1.3,p+d*.5,J[i]['size']/2,12))
        if k<3:                                                   # arm along the axis of the screw, out of the back wall, with a deep rib
            x1=x+(CX-x)/abs(CX-x)*2.4;t=(p[1]-YB)/d[1];e=p-d*t;e[0]=x1;up=np.cross((1,0,0),d);S1=lambda o,w,h0,h1:[o+A(sx*w,0,0)+up*h for sx,h in((-1,h0),(1,h0),(1,h1),(-1,h1))]
            g.append(beam([S1(q,.5,-.5,.5),S1(p-d*4,.5,-.5,.5),S1(e+(q-e)*.45,.5,-.55,.55),S1(e,.62,-.7,.7)]));g.append(beam([S1(p-d*3,.11,-.5,.5),S1(p-d*7,.12,-1.0,1.0),S1(e,.12,-1.3,1.3)]))
        else:                                                     # flat channel over the floor of the binnacle
            z0,z1=-6.82,-5.72;g.append(csg.hull(bx((x,86.95,(z0+z1)/2),(1.3,.7,z1-z0),None,.08),rod(p-d*2.3,p-d*1.6,.6,20)))
            W=lambda x0,x1,a,b:[(x0,a),(x1,a),(x1,b),(x0,b)]
            for x0,x1,a,b in((x-.8,x+.8,z0,z0+.26),(x-.8,x-.57,z0+.1,z1),(x+.57,x+.8,z0+.1,z1)):g.append(beam([[(X_,y,Z_+f) for X_,Z_ in W(x0,x1,a,b)] for y,f in[(y_,max(0,.45*(73-y_)/7)) for y_ in np.linspace(YB-.1,87,9)]]))
            for y in(70,77,82):g.append(bx((x,y,(z0+z1)/2+(.2 if y<73 else 0)),(1.3,.2,.8)))
    # defroster slots under the windshield, cover of the middle bolt, outlets for the side windows (manual 3116)
    for s in(-1,1):
        for k in range(11):c.append(slot8(PAD,(s*(6.6+k*3.9),1.35),(3.2,.5),1.4,.5))
        T3=tri(s);g.append(sheet(PAD,shift(PAD,T3,-.3),T=.2,roll=0,steps=0,base=-1.0,hmin=1,tol=.1,mat='dashhard'));g.append(band(PAD,T3,(-.32,-.02),(-.2,-1.15)))
        for k,(l,x) in enumerate(((4.3,58.1),(3.1,58.7),(1.7,59.1))):g.append(on_skin(PAD,(s*x,10.75-k*.95),(l,.16),.62,'dashhard',-.42))
    c.append(on_skin(PAD,(0,1.5),(2.9,1.7),.14,'dashpad',.02));C2=on_skin(PAD,(0,1.5),(2.7,1.5),.5,'dashhard',.03,bev=.1)
    # shelf that rests on the lower dash
    for r in((-62.3,-52,-40,-28,-19,-17,-15.5,-14,-13.1,-12.3),(12.3,13.1,14,15.5,17,19,23.6,31,38,44.5,50,57,62.3)):g.append(seamline(PAD,VE,r,.3,1.75,.065,.32))
    for r,b_ in(((-61,-57,-52,-50.6),2.8),((-16.6,-15.5,-14,-13.1,-12.4),1.57),((12.4,13.1,14,15.5,17,19,23.6,31,38,44.5),1.57),((44.5,50,57,61),1.85)):g.append(seamline(PAD,VE,r,b_,b_+.22,-.36,.1));g.append(seamline(PAD,VE,r,1.6,b_+.1,.04,.2)) if b_>1.6 else 0      # lip that closes the seam at the back
    for s in(-1,1):g.append(bx((s*13.1,74.15,-9.3),(2.6,.25,2.0)))
    # sockets for the two top clips of the center panel
    b=[(W_/2,-8.7),(W_/2,-8.2),*map(tuple,NOTCH()),(-W_/2,-8.2),(-W_/2,-8.7)];q=np.array([(-x,(ZR-z)/.9272) for x,z in b]);t=unit(np.gradient(q,axis=0));nn=np.c_[-t[:,1],t[:,0]];nn=nn if nn[len(nn)//2][1]<0 else -nn
    o=q+nn*.72;ow=np.array([(V(PAD.p(PAD.xz([(-a,ZR-v*.9272)],vmin=4.5),-.28)[0])-PO).dot(PN) for a,v in o]);PQ=lambda a,w:PP(a[0],a[1],w)
    g.append(quad([[PQ(q[i]+nn[i]*.86,-1.36),PQ(q[i]+nn[i]*.86,-1.06),PQ(q[i]-nn[i]*.5,-1.06),PQ(q[i]-nn[i]*.5,-1.36)] for i in range(0,len(q))]));g.append(quad([[PQ(q[i]+nn[i]*.86,-1.3),PQ(q[i]+nn[i]*.86,ow[i]),PQ(q[i]+nn[i]*.58,ow[i]),PQ(q[i]+nn[i]*.58,-1.3)] for i in range(0,len(q))]))
    up,rt=-PD,V((-1,0,0));w0=(at('panel.clip_b1')-PO).dot(PN);g+=[paint(bx(PP(u*2.7,-2.65,w0-.17),(2.7,2.3,.34),np.c_[rt,up,PN]),'dashhard') for u in range(-3,4)]
    for u in(-8.6,-2.7,2.7,8.6):g.append(paint(bx(PP(u,-3.32,(w0+.12)/2-.1),(.3,.7,abs(w0)+.42),np.c_[rt,up,PN]),'dashhard'))
    for k in('panel.clip_b1','panel.clip_b2'):p=at(k);g.append(paint(bx(p-PN*.45,(1.7,1.15,.8),np.c_[rt,up,PN]),'dashhard'));c.append(bx(p-PN*.4,(1.1,.6,2),np.c_[rt,up,PN],.02))
    # ribs under the top
    for x in(-30,10.6,14.8):
        v=np.linspace(2.4,9,9);o,i=PAD.p(np.c_[np.full(9,x),v],-.3),PAD.p(np.c_[np.full(9,x),v],-1.5);g.append(plate([(p[1],p[2]) for p in o]+[(p[1],p[2]) for p in i[::-1]],.22,(o[:,0].mean(),0,0),(0,1,0),(0,0,1)))
    return Many([comp(g,c),C2])
HK=[]
def airbag_door():
    L=shift(PAD,DOOR_OUT,.07);g=[sheet(DOOR,L,T=.35,roll=.38,hmin=.62,tol=.09,back=4,feat=CREASE)]
    for q,a in HK:g+=[on_skin(PAD,q,(1.0,.2),1.66,'dashhard',-.04,a),on_skin(PAD,q,(1.0,.3),.3,'dashhard',-1.34,a)]
    for x in(-22,-34,-44):
        for z in(3.2,-.6):q=pz(x,z);p,n=PAD.p(q),PAD.n(q);g.append(paint(rod(p-n*2.1,p-n*.05,.42,10,.55),'dashhard'))
    q=np.atleast_2d(pz(-34,1.6));p,n=PAD.p(q)[0],PAD.n(q)[0];y=unit(np.cross(n,(1,0,0)));X=np.cross(y,n);g.append(beam([[p+X*a+y*b+n*c_ for b,c_ in((-2.6+e,-1.65),(0,-1.65),(2.6-e,-1.65),(2.6-e,-.35),(0,-.35),(-2.6+e,-.35))] for a,e in((-6.5,.3),(-6.2,0),(6.2,0),(6.5,.3))],'steelblk'))
    return comp(g)
def emboss(name,s,S,q0,size,h,m):
    """raised letters that follow the skin; q0 = middle, reading direction towards the passenger's door"""
    o=text('t',s,(0,0,0),size,m,Matrix.Identity(3),.02);me=o.data;q0=np.array(q0);q=[v.co.z for v in me.vertices]
    for v in me.vertices:
        x,y,z=v.co;w=q0+A(-x,-y);v.co=V(S.p(w)+S.n(w)*(h if z>0 else -.03))
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(q[v.index]<0 for v in f.verts)],context='FACES');bm.to_mesh(me);bm.free();me.update();o.name=name;return o
def hazard():
    p,d=at('dash.hazard'),axis('dash.hazard');R=np.c_[(-1,0,0),-A(*PD),A(*d)]
    g=[paint(rev([(1.41,-1),(2.17,-1),(2.17,.02),(2.09,.14),(1.96,.18),(1.88,.15),(1.66,-.18),(1.5,-.26),(1.41,-.28)],p,d,30),'dashhard'),paint(rev([(0,-2.2),(1.44,-2.2),(1.44,-.5),(1.33,-.5),(1.33,.16),(1.28,.27),(1.17,.35),(.9,.42),(.5,.465),(0,.48)],p,d,26),'plastic')]
    for r,t in((.74,.075),(.40,.06)):
        T=lambda k:[(k*math.cos(math.radians(a)),k*math.sin(math.radians(a))-.06) for a in(90,210,330)]
        c=cs(smooth_loop(T(r),.06,2))-cs(smooth_loop(T(r-2*t),0,2));g.append(paint(c.extrude(.3).transform(np.c_[R,A(*p)+A(*d)*.195]),'printred'))
    for x in(-1,1):g.append(paint(bx(p-d*1.75+V((x*1.55,0,0)),(.7,1,.35),R),'plastic'))
    return comp(g)
DF=lambda z:1.5 if HW(z)>11.2 else .8
def cheek(S,s,F):
    """what stands behind the strip beside the center panel: return flange, mounting pad of the center frame, ribs, end with the console screw, bolt cover. s=1 driver"""
    g,c=[],[];xs=lambda x:s*x
    zz=np.r_[np.linspace(-8.86,-29.8,9),-31.5];fr_=lambda z,a,w:(xs(HW(z)+a),yp(z)+w*.9272,z+w*.3746);lp=lambda z:-.96 if HW(z)>9.75 else -.87 if z>-30.5 else -.7
    sk=S.p(S.xz([(xs(HW(z)+.35),z) for z in zz],-1,24))[:,1];tw=lambda z:min(-.1,float(np.interp(-z,-zz,sk)-yp(z))/.9272-.16)
    aa=lambda z,a:a+(.35 if z<-29.9 and a<0 else 0);bb=lambda z,b:b+(.9 if z<-27.5 and b==.3 else 0)
    for a,b,w0,w1 in((.13,.45,-.1,None),(-.3,.3,'l','m')):
        KQ=quad([[fr_(z,aa(z,a),lp(z) if w0=='l' else tw(z)),fr_(z,bb(z,b),lp(z) if w0=='l' else tw(z)),fr_(z,bb(z,b),lp(z)-.18 if w1=='m' else min(-DF(z),tw(z)-.3)),fr_(z,aa(z,a),lp(z)-.18 if w1=='m' else min(-DF(z),tw(z)-.3))] for z in (zz if w0=='l' else zz[zz>-30])]);KEEP.add(KQ.original_id());g.append(KQ)
    fj=at('dash.frame_l' if s>0 else 'dash.frame_r');xf=abs(fj.x);z0,z1=fj.z+8,fj.z-8
    t=lambda z:min(fj.y+4,yp(z)-1.9);zl=np.linspace(z1,z0,7)                                             # pad of the center frame, laid in tiles
    hs=[cs([(y+.2*math.cos(k),z+.2*math.sin(k)) for k in np.arange(8)*math.pi/4]) for y in(69.3,74.0) for z in(z0-2.0,z1+1.35)];pd_=cs([(fj.y-4,a) for a in zl]+[(t(a),a) for a in zl[::-1]])
    for h_ in hs:pd_=pd_-h_
    for q in polys(pd_):g.append(slab(q,.4,(xf if s>0 else -xf-.4,0,0),(0,1,0),(0,0,1)))
    u=np.linspace(.35,8.6 if s>0 else 6.3,8);vv=np.linspace(0,25,140)
    for z in(-11.2,-16.4,-21.0,-25.6):                             # ribs from the pad to the strip
        o=[]
        for a in u:
            r_=[]
            for zc in(z-.05,z+.3):
                P=S.p(np.c_[np.full(140,a),vv],-.42);i=int(np.argmax(P[:,2]<zc));r_.append(P[i] if i and abs(P[i][2]-zc)<.4 else None)
            if any(q is None for q in r_):break
            q=min(r_,key=lambda q:q[1])
            if abs(q[0])<(15.4 if z>-18 else 13.9) and (not o or abs(q[0])>o[-1][0]+.1):o.append((abs(q[0]),q[1]))
        if len(o)<3:continue
        o=[(xf+.1,68.4)]+[(xf+.1,yp(z)-1.35),(HW(z)+.3,yp(z)-.9)]+o+[(o[-1][0]-1.2,68.4 if z>-20 else 70)];g.append(paint(cs([(xs(x),y) for x,y in o]).extrude(.25).translate((0,0,z)),'dashhard'))
    p=at('console.screw_side_l' if s>0 else 'console.screw_side_r');X=V((s,0,0));q=p-X*.38;tp=smooth_loop([(80.4,-37.5),(87.6,-37.5),(88.1,-35.8),(87.4,-33.2),(80.4,-32.6)],.7,.6);g+=[slab([tp,[(p.y+.21*math.cos(k),p.z+.21*math.sin(k)) for k in np.arange(12)*math.pi/6]],.34,(11.38 if s>0 else -11.72,0,0),(0,1,0),(0,0,1)),rod(q-X*1.2,q,.6,14)];c.append(rod(p-X*2,p+X*.6,.21,14))
    q=S.inv([(xs(14.2),76.3,-31.0)])[0];COV.append(on_skin(S,q,(2.6,2.4),.5,'dashhard',.07,bev=.07));c.append(on_skin(S,q,(2.78,2.58),.12,'dashhard',.02))
    return g,c
COV=[]
def cap(S,ue,Sx,s):
    """end of the dash at the door with the two square bolt covers"""
    a=PAD.p(np.c_[np.full(9,s*63.1),np.linspace(1.0,VE-.2,9)],-.52);b=S.p(np.c_[np.full(10,ue),np.linspace(.3,24.6,10)],-.12);x=62.7 if s>0 else -63.1
    P=[(p[1],p[2]) for p in a]+[(p[1],p[2]) for p in b]+[(65.2,-18),(62.9,-12),(62.9,0)];pc=cs(P)
    for y,z in((67.8,-1.2),(68.6,-14.5)):pc=pc-cs([(y+a*1.29,z+b*1.19) for a,b in((1,1),(-1,1),(-1,-1),(1,-1))])
    g=[slab(q,.4,(x,0,0),(0,1,0),(0,0,1)) for q in polys(pc)];c=[]
    for y,z in((67.8,-1.2),(68.6,-14.5)):
        X=s*63.1;c.append(bx((X,y,z),(.24,2.58,2.38),None,.02));COV.append(paint(bx((X-s*.12,y,z),(.36,2.4,2.2),None,.1),'dashhard'));g.append(bx((s*62.74,y,z),(.24,3.0,.4)));COV.append(paint(bx((X+s*.05,y,z-.8),(.1,.8,.14),None,.03),'dashhard'))
    g.append(bx((s*62.0,70.5,-16.8),(1.8,1.6,.3)));g.append(bx((s*62.0,68,-9.9),(1.8,6,.3)));return g,c
LEAF=[(-17.98,-10.36),(-18.32,-11.6),(-18.43,-13),(-18.3,-14.3),(-17.95,-15.4),(-17.4,-16.3),(-16.75,-17.05),(-16.25,-17.6)]      # gap between glovebox and leaf, from both photos
q_=GP.xz([*LEAF,(-15.95,-18.2)],-1,17);r_=GP.xz([(-50.75,-18.2),(-51.15,-14.5),(-51.5,-10.36)],-1,16)
GDOOR=soft(CP([*q_,(15.85,18.0),(50.3,18.0),*r_]),.45)
def lower():
    """the lower dash: driver's side, two cheeks, leaf beside the glovebox, glovebox recess, end pieces"""
    g,c=[],[]
    # ---- driver's side in one sweep from the cheek to the door
    mc,md=A(18.5,75.071,-13.169),unit(A(0,.94,.34));      # place of mirror_switch: joint of the mirror job
    xa=unit(A(1,0,0)-md*md[0]);za=np.cross(xa,md);za=-za if za[2]<0 else za
    sq=lambda w,r,st:smooth_loop([(a*w/2,b*w/2) for a,b in((1,1),(-1,1),(-1,-1),(1,-1))],r,st);ms=LOWD.inv([mc+xa*a+za*b for a,b in sq(5.02,.5,.8)])
    D=soft(CP(smooth_loop([(0,.15),(4.6,.15),(6.6,.07),(53,.07),(53,24.8),(0,24.8)],[0,0,0,0,2.2,2.2],.6))-COLN-KNEE.offset(.05,m3.JoinType.Round,2,24),.45,.4)
    bl=(59.0-X0,-13.6);bs=LOWD.xz(smooth_loop([(55.6,-12.4),(61.0,-12.4),(61.0,-15.0),(55.6,-15.0)],.4,.7),-1,16)
    L=loops_of(D,1.6);g.append(sheet(LOWD,L[0],[*L[1:],ms,bs],hrolls=[.22]*(len(L)-1)+[.2,.15],T=.34,roll=.24,hmin=.72,tol=TOL*2.3,back=2.8,steps=2,sag=.03,mat='dashhard'))
    R=np.c_[xa,za,np.cross(xa,za)*np.sign(np.cross(xa,za)@md)];R=np.c_[xa,za,md] if np.linalg.det(np.c_[xa,za,md])>0 else np.c_[-xa,za,md];o4,i4=cs(sq(5.5,.5,.8)),cs(sq(4.4,.25,.8));f=cut(union([(o4-i4).extrude(1.45).translate((0,0,-1.8)),(cs(sq(4.93,.4,.8))-i4).extrude(.4).translate((0,0,-.41))]),[MF.cube((4.9,.96,.97),True).translate((0,y,-.81)) for y in(-1.12,1.12)]).transform(np.c_[R,mc]);g.append(paint(f,'dashhard'))
    q=dz(58.3,-13.7);g.append(on_skin(LOWD,q,(5.9,3.0),.3,'dashhard',-.32))                                      # blind plate with two covers beside the column
    for x in(-1.3,1.3):g.append(on_skin(LOWD,q+A(x,0),(2.35,2.1),.3,'dashhard',-.16,bev=.08))
    # ledge behind the knee panel with places for its tabs and pins
    J=m3.JoinType.Round;LG=soft((KNEE.offset(.5,J,2,24)-KNEE.offset(-.95,J,2,24))-COLN.offset(.35,J,2,24),.12,.12);
    for a in LG.decompose():
        l=loops_of(a,3,1.1,.12);g.append(sheet(LOWD,l[0],l[1:],T=.26,roll=0,steps=0,base=-.58,hmin=2,tol=.3,back=1.2,mat='dashhard'))
    K=loops_of(KNEE.offset(-.5,J,2,24),.5)[0]
    KT[:]=[(q,a,k) for (q,a),k in zip(path_at(K,[dz(23.5,-15.9),dz(46.0,-12.2),dz(48.2,-17.3),dz(22.0,-18.95),dz(48.6,-14.8),dz(22.8,-17.55)]),'AACCBB')]
    for q,a,k in KT:c.append(on_skin(LOWD,q,(1.7,.5) if k!='B' else (.72,.72),1.0,'dashhard',-.3,a))
    sj,sd=at('dash.lower_panel_screw'),axis('dash.lower_panel_screw');ks=sheet(LOWD,loops_of(soft(KNEE,.3),1.5)[0],T=.47,roll=.05,steps=1,hmin=.8,base=.05);REGN.pop();g+=[x-ks for x in(rod(sj-sd*1.5,sj,.58,20),bx(sj-sd*.9+V((0,-1.0,.1)),(1.8,4.6,.3)),bx(sj-sd*.9+V((0,-1.0,.5)),(.25,4.6,.9)))];c.append(rod(sj-sd*1.4,sj+sd,.22,14));c.append(rod(sj,sj+sd*2,.95,24))
    # ---- passenger's side: cheek with the leaf, end piece, recess
    lf=LOWP.xz([(LEAF[0][0]+.11,-10.02),*[(a+.1,b+.05) for a,b in LEAF[1:]],(-15.83,-18.5),(-15.62,-19.6)],-1,18);lf[0][1]=.07
    P=soft(CP([(0,.07),*lf,(7.9,17.6),(8.7,18.9),(9.6,20.6),(10.1,22.4),(9.8,24.0),(8.8,24.8),(2.0,24.8),(.6,24.3),(0,23)]),.5,.6);g.append(sheet(LOWP,loops_of(P,1.6)[0],roll=.24,hmin=.72,tol=TOL*2.3,back=2.8,steps=2,sag=.03,mat='dashhard'))
    E=soft(CP(smooth_loop([(50,.07),(63.35,.07),(63.35,24.8),(50,24.8)],[0,0,2.2,.0],.6))-GDOOR.offset(.11,m3.JoinType.Round,2,24),.45);g.append(sheet(GP,loops_of(E,2)[0],roll=.24,hmin=1.2,tol=TOL*3,back=2,steps=2,mat='dashhard'))
    pj=at('dash.glovebox_pin_l');out=[(74.35,-10.36),(73.0,-10.2),(72.0,-9.1),(70.7,-7.75),(68.65,-7.15),(66.5,-7.3),(64.6,-8.2),(63.1,-9.7),(62.05,-11.5),(61.55,-13.6),(61.5,-15.8),(61.5,-17.8),(61.5,-19.6),(63.4,-19.6),(65.3,-19.6),(67.2,-19.6),(69.1,-19.6),(71.0,-19.6),(73.0,-19.6)];ins=[(74.35,-10.62),(72.85,-10.46),(71.75,-9.3),(70.55,-8.02),(68.6,-7.45),(66.6,-7.6),(64.8,-8.42),(63.35,-9.87),(62.33,-11.6),(61.84,-13.64),(61.8,-15.8),(61.8,-17.8),(61.8,-19.34),(63.4,-19.34),(65.3,-19.34),(67.2,-19.34),(69.1,-19.34),(71.0,-19.34),(73.0,-19.34)]
    x0,x1=-18.0,-49.9;g.append(long(out+ins[::-1],x1,x0,11,'dashhard',2.1,2.5))
    for x in(x0-.02,x1-.28):
        fr=[(73.6,-17)] if x>-30 else [(p[1],p[2]) for p in GP.p(GP.xz([(x,z) for z in(-17.2,-14.3,-10.9)],-1,16),-.5)]
        g.append(slab([out[1:]+fr+[(74.75,-15.5)]*(x>-30)+[(74.35,-10.4)]],.3,(x,0,0),(0,1,0),(0,0,1)))
    J=m3.JoinType.Round;ST=(GDOOR.offset(.5,J,2,24)-(GDOOR.offset(-.55,J,2,24)-(GDOOR-GDOOR.offset(-1.3,J,2,24)^rect(48,-5,60,30))))^(rect(14.7,.03,19.7,13.6)+rect(50.2,.03,53,13.6))       # strips behind the two side gaps of the glovebox
    for a in(*ST.decompose(),):g.append(sheet(GP,loops_of(a,2.5,.4,.04)[0],T=.25,roll=0,steps=0,base=-.36,hmin=1.5,tol=.2,back=1.2,mat='dashhard'))
    # bearings of the glovebox pins
    yb_=float(LOWP.p(LOWP.xz([(x,z) for x in(-15.1,-14.7) for z in(-19.0,-18.0)],-1,18))[:,1].min())-.15
    pr=at('dash.glovebox_pin_r');X=V((1,0,0));g+=[rod(pj,pj+X*1.1,.6,14),rod(pr,pr-X*1.1,.6,14),bx((-14.9,(72.6+yb_)/2,-18.5),(.5,yb_-72.6,1.2)),bx((-51.35,73.4,-18.4),(1.6,5.0,1.1))];c+=[rod(pj-X*.6,pj+X*1.6,.42,16),rod(pr+X*.6,pr-X*1.6,.42,16),rod(pj-X*1.6,pj,.8,20),rod(pr,pr+X*.7,.8,20)]
    # latch loop
    lx,ly=-37.6,73.75;g.append(paint(csg.pipe([(lx+1,ly,-10.4),(lx+1,ly,-11.35),(lx+.92,ly,-11.6),(lx+.7,ly,-11.72),(lx,ly,-11.74),(lx-.7,ly,-11.72),(lx-.92,ly,-11.6),(lx-1,ly,-11.35),(lx-1,ly,-10.4)],.17,8,1),'chrome'));g.append(paint(bx((lx,ly,-10.67),(3.2,1.1,.14)),'steelblk'))
    # floor of the binnacle: closed edge between the legs of the hood, tabs for its lower clips, wire openings, plates for the clips of the wires
    CX=31.;hw=lambda y:13.25+(y-74)*.4;yf=max(float(PAD.p(PAD.xz([(x,z)],vmin=4.5))[0][1]) for x in(19,24,31,38,43) for z in(-4.7,-5.2,-7,-8.1))+.04;JR=m3.JoinType.Round
    sh=cs(smooth_loop([(CX-hw(yf),yf),(CX+hw(yf),yf),(CX+hw(85.92),85.92),(CX-hw(85.92),85.92)],[.2,.2,.6,.6],99));ho=[cs(rrect(3.0,2.7,.6,2)).translate((float(at(f'cluster.loom_clip.{k}').x),float(at(f'cluster.loom_clip.{k}').y)-.133)) for k in('left','right')];zc={k:float(at(f'cluster.hood_clip.{k}').z)-J_[f'cluster.hood_clip.{k}']['size'][1]/2-.1 for k in BK['dash_lower']};zt=max(zc.values())
    low=[k for k in zc if zc[k]<zt-.05];PK={k:cs(smooth_loop([(at(f'cluster.hood_clip.{k}').x+a,b) for a,b in((-.92,84.1),(.92,84.1),(.92,87),(-.92,87))],[.25,.25,0,0],9)) for k in low}      # lower clips sit in small pockets of the floor
    gr=cs([(-.92,yf-1),(.92,yf-1),(.92,87),(-.92,87)]);gs=[gr.translate((float(at(f'cluster.boss.{k}').x),0)) for k in(3,4)];fl=sh-ho[0]-ho[1]-gs[0]-gs[1]
    for k in low:fl=fl-PK[k]
    for q in polys(fl):g.append(slab(q,.28,(0,0,zt-.28),(1,0,0),(0,1,0)))
    rm=sh-sh.offset(-.28,JR,2,12)-gs[0]-gs[1]
    for k in low:
        o_=PK[k].offset(.24,JR,2,16)^sh;rm=rm-o_;z0=zc[k]-.28;g.append(paint(o_.extrude(zt-.28-z0).translate((0,0,z0))-PK[k].extrude(3).translate((0,0,zc[k])),'dashhard'))
    for q in polys(rm):w=paint(cs(dense(q[0],2.8)).extrude(.2).translate((0,0,zt-.45)),'dashhard');KEEP.add(w.original_id());g.append(w)
    for k in BK['dash_lower']:
        p,(a_,b_)=at(f'cluster.hood_clip.{k}'),J_[f'cluster.hood_clip.{k}']['size'];x=p.x;w=a_/2+.42;h=p.z+b_/2+(.1 if k in low else .34);zk=zc[k]      # a low top at the pockets: the case of the cluster passes .06 above
        g.append(plate([(x-w,zk-.15),(x+w,zk-.15),(x+w,h-.25),(x+w-.25,h),(x-w+.25,h),(x-w,h-.25)],.3,(0,85.98,0),(1,0,0),(0,0,1)));c.append(bx(p,(a_,1.2,b_)))
        for t in(-1,1):g.append(plate([(85.7,zk-.1),(84.7,zk-.1),(85.7,h-.35)],.16,(x+t*(w-.1)-.08,0,0),(0,1,0),(0,0,1)))
    for k in('left','right'):
        i=f'cluster.loom_clip.{k}';p,d,h=A(*at(i)),A(*axis(i)),A(*J_[i]['hole']);X=A(1,0,0);up=np.cross(X,d);up=up if up[2]>0 else -up;L=(zt-.15-p[2])/up[2];Rm=np.c_[X,np.cross(d,X),d]
        e0,e1=(-.45,1.45) if k=='right' else(-1.45,.45)              # set aside so that the mirror switch stays in sight; left = mirror image
        zz_=np.cross(X,up);g.append(slab([smooth_loop([(e0,-2.0),(e1,-2.0),(e1+(.25 if k=='right' else .1),L),(e0-(.1 if k=='right' else .25),L)],[.4,.4,0,0],.8),[((h-p)@X+J_[i]['hole_size']/2*math.cos(k),(h-p)@up+J_[i]['hole_size']/2*math.sin(k)) for k in np.arange(12)*math.pi/6]],.28,p-(d*.28 if zz_@d>0 else 0),X,up))
        for t in(e0+.15,e1-.15):g.append(quad([[p+X*(t+a)+up*v-d*w for a,w in((-.08,.2),(.08,.2),(.08,.2+e),(-.08,.2+e))] for v,e in((-1.6,.1),(L,1.0))]))
    ys=float(LOWD.p(dz(31,-10.55))[1]);yr=max(float(PAD.p(PAD.xz([(x,z)],vmin=4.5))[0][1]) for x in(22,27,31,35,40) for z in(-8.6,-9.3,-9.93))+.06
    rs=[(ys-.25,-10.95),(ys+.08,-10.95),(yr+.3,-10.55),(yr+.3,-8.8),(yr+.3,zt-.15),(yr,zt-.15),(yr,-8.6),(yr,-10.1),(ys-.25,-10.35)]      # riser over the column, in front of the pad
    for a,b in((-9.3,-7.83),(-5.97,5.97),(7.83,9.3)):n=int(math.ceil((b-a)/2.4));w=paint(cs(rs).extrude(b-a,n-1).transform(np.c_[A(0,1,0),A(0,0,1),A(1,0,0),A(CX+a,0,0)]),'dashhard');KEEP.add(w.original_id());g.append(w)
    g.append(plate([(ys-.25,-10.95),(ys+.08,-10.95),(yr+.3,-10.55),(yr+.3,-7.1),(yr,-7.1),(yr,-10.1),(ys-.25,-10.35)],1.9,(CX-7.85,0,0),(0,1,0),(0,0,1)));g.append(plate([(ys-.25,-10.95),(ys+.08,-10.95),(yr+.3,-10.55),(yr+.3,-7.1),(yr,-7.1),(yr,-10.1),(ys-.25,-10.35)],1.9,(CX+5.95,0,0),(0,1,0),(0,0,1)))
    for x in(22.2,27.4,34.6,39.8):g.append(plate([(yr+.2,-10.2),(yr+.2,zt-.15),(82.0,zt-.15),(82.0,zt-.6)],.22,(x-.11,0,0),(0,1,0),(0,0,1)))
    # shelf under the seam of the pad
    for S,r in((LOWD,(1.4,2.2,3,4,5,6.5,8,13.2)),(LOWD,(14,20.6,27,34,40,47,52.3)),(LOWP,(1.4,2.2,3,4,5,6.2,7.2)),(GP,(16.9,17.6,18.3)),(GP,(18.2,24,32,40,49.9)),(GP,(49.8,51.7,55,59,62.8))):g.append(seamline(S,.07,r,(.95 if 18<r[0]<49 else .36) if S is GP else .3,1.8 if S is GP and 18<r[0]<49 else 1.2,-.32,-.05 if S is GP else -.17))
    g.append(beam([[(x,80.9,-33.3),(x,82.7,-33.3),(x,82.7,-33.05),(x,81.15,-33.05),(x,81.15,-32.55),(x,80.9,-32.55)] for x in(-11.55,11.55)]))
    for s,S,ue in((1,LOWD,52.75),(-1,GP,63.1)):
        a,b=cheek(LOWD if s>0 else LOWP,s,None);g+=a;c+=b;a,b=cap(S,ue,None,s);g+=a;c+=b
    return Many([comp(g,c),comp(COV)])
KT=[]
def knee():
    J=m3.JoinType.Round;L=loops_of(soft(KNEE,.3),1.6)[0];g=[sheet(LOWD,L,T=.29,roll=.22,hmin=.7,tol=TOL*2.4,back=2.4,steps=2,mat='dashhard')];c=[]
    sj,sd=at('dash.lower_panel_screw'),axis('dash.lower_panel_screw');g.append(paint(rev([(0,.03),(1.35,.03),(1.3,.1),(.95,.36),(.86,.42),(0,.42)],sj,sd,18),'dashhard'));c+=[rod(sj-sd*1.9,sj+sd*2,.29,16)]
    for q,a,k in KT:
        if k=='A':g+=[on_skin(LOWD,q,(1.35,.24),1.3,'dashhard',-.24,a),on_skin(LOWD,q+A(math.sin(a),-math.cos(a))*.3,(1.35,.7),.2,'dashhard',-1.34,a)]
        elif k=='C':g+=[on_skin(LOWD,q,(1.2,.24),1.1,'dashhard',-.24,a),on_skin(LOWD,q,(1.2,.42),.2,'dashhard',-1.0,a)]
        else:p,n=LOWD.p(q),LOWD.n(q);g+=[paint(rod(p-n*1.1,p-n*.25,.3,10),'dashhard'),paint(rod(p-n*1.45,p-n*1.1,.12,10,.3),'dashhard')]
    for x in(41,45):                                         # stiffening ribs on the back
        v=np.linspace(6.2,13.6,6);o,i=LOWD.p(np.c_[np.full(6,x-X0),v],-.25),LOWD.p(np.c_[np.full(6,x-X0),v],-.8);g.append(plate([(p[1],p[2]) for p in o]+[(p[1],p[2]) for p in i[::-1]],.18,(x,0,0),(0,1,0),(0,0,1)))
    return comp(g,c)
def screw(p,d,L,r=.25,m='steelblk'):
    """pan head screw with cross recess and washer; p = where the head sits"""
    p,d=V(p),V(d).normalized();h=rev([(0,.34),(.3,.33),(.45,.25),(.52,.1),(.52,.05),(.66,.05),(.68,.02),(.68,0),(0,0)],p,d,14);x,y,_=frame(d);R=np.c_[x,y,d]
    h=h-union([bx(p+d*.34,(.52,.1,.34),R,.01),bx(p+d*.34,(.1,.52,.34),R,.01)]);return Many([paint(h,m),csg.thread(p+d*.02,p-d*L,r,.5,m,7)])
def glovebox():
    O=GDOOR
    hx=GP.xz(smooth_loop([(-28.9,-17.15),(-32.9,-13.95),(-40.9,-13.85),(-39.9,-15.6),(-36.3,-17.2)],[.3,1.3,.7,1.2,.8],.85),-1,16)
    g=[sheet(GP,loops_of(O,1.8)[0],[hx],T=.33,roll=.26,hrolls=[.22],hmin=.8,tol=TOL*2.2,back=2.4,steps=2,mat='dashhard')];c=[]
    g+=[band(GP,hx,(-.35,-.05),(-.2,-1.5)),sheet(GP,shift(GP,ccw(hx),-.3),T=.25,roll=0,steps=0,base=-1.3,hmin=1.6,tol=.3,mat='dashhard')]
    pd=GP.xz(smooth_loop([(-31.9,-15.75),(-33.6,-14.3),(-40.3,-14.2),(-39.5,-15.45),(-38.7,-15.95)],[.25,.9,.45,.6,.5],.85),-1,16);g.append(sheet(GP,pd,T=.3,roll=.18,base=-.3,hmin=.8,tol=.06,mat='plastic'));g.append(on_skin(GP,GP.xz([(-36.8,-14.6)],-1,16)[0],(5.5,.5),.9,'plastic',-.5))
    # bin
    o=[(74.7,-12.6),(74.65,-15.5),(74.4,-18.6),(68.8,-19.05),(63.0,-19.05),(62.4,-18.0),(62.4,-16.4),(63.5,-14.7),(65.7,-13.6)];n=[(74.45,-12.6),(74.4,-15.5),(74.17,-18.37),(68.8,-18.8),(63.13,-18.8),(62.65,-17.95),(62.65,-16.47),(63.68,-14.9),(65.8,-13.85)]
    g.append(long(o+n[::-1],-49.2,-18.9,11,'dashhard'))
    for x in(-49.2,-19.15):g.append(slab([o],.25,(x,0,0),(0,1,0),(0,0,1)))
    for x in(-19.3,-26.6,-34,-41.4,-49.1):
        v=GP.xz([(x,z) for z in(-12.7,-14,-15.2,-16.4,-17.5,-18.4)],-1,16);p=GP.p(v,-.28);k=[(a[1],a[2]) for a in p];k=[(min(a,74.95) if -42<x<-28 and b>-17.9 else a,b) for a,b in k];g.append(plate(k+[(74.3,-18.4),(74.6,-12.7)],.22,(x,0,0),(0,1,0),(0,0,1)))
    top=[]
    for x in np.linspace(-48.9,-19.2,13):p=GP.p(GP.xz([(x,-12.0)],-1,16),-.28)[0];top.append([(x,74.45,-12.2),(x,p[1],p[2]-.2),(x,p[1],p[2]+.02),(x,74.45,-11.98)])
    g.append(beam(top));g.append(paint(bx((-37.6,74.55,-12.1),(1.6,1.9,.3)),'steelblk'));g.append(paint(bx((-37.6,73.6,-12.12),(1.2,.3,.36)),'steelblk'))
    pj,pr=at('dash.glovebox_pin_l'),at('dash.glovebox_pin_r');X=V((1,0,0))
    for p,s in((pj,1),(pr,-1)):
        g+=[paint(rod(p-X*s*1.7,p+X*s*.6,.38,20),'dashhard'),paint(rod(p-X*s*1.9,p-X*s*.75,.58,18),'dashhard'),paint(bx(p-X*s*1.35+V((0,-.4,-.2)),(1.1,1.6,.9)),'dashhard')]
    for x in(-19.0,-49.1):g.append(paint(bx((x+(.12 if x>-30 else -.12),65.0,-15.2),(.5,.9,1.3)),'rubber'))           # stoppers
    return comp(g,c)
def crossbar():
    """steel tube behind the dash from door to door, plates at the ends, two struts to the pads of the center frame, bracket that carries the steering column"""
    ty,tz,r=62.6,-3.9,2.4;m='steelblk';an=np.arange(10)*2*math.pi/10;T_=quad([[(x,ty+r*math.cos(a),tz+r*math.sin(a)) for a in an] for x in np.linspace(-62.2,62.2,49)],m);KEEP.add(T_.original_id());g=[T_];c=[];JR=m3.JoinType.Round
    def pl(pts,h,x,rr=.5,holes=()):
        q=cs(smooth_loop(pts,rr,3))
        for a,b,s in holes:q=q-cs([(a+s*math.cos(t),b+s*math.sin(t)) for t in np.arange(12)*2*math.pi/12])
        q=polys(q)[0];return slab(q,h,(x,0,0),(0,1,0),(0,0,1),m)
    for s in(-1,1):
        g.append(pl([(59.8,-6.8),(66,-6.4),(69.3,-3.2),(69.3,.8),(59.8,-.9)],.35,62.2 if s>0 else -62.55,.8,[(67.8,-1.2,.45)]));n=V((62.2*s,67.8,-1.2));g.append(paint(rod(n-V((s*.7,0,0)),n,.75,6)-rod(n-V((s*1,0,0)),n+V((s,0,0)),.4,12),m))
        xp=abs(at('dash.frame_l').x)+.42;g.append(pl([(60.3,-5),(64.8,-5),(68.6,-11.7),(72.6,-12.2),(72.6,-15.6),(67.6,-15.6)],.28,xp if s>0 else -xp-.28,.6))
        for y in(70.5,):g.append(paint(union([rod((s*(xp+.2),y,-13.9),(s*(xp+.85),y,-13.9),.45,6)]),m))
    # bracket of the column: tilted plate, two webs up to the tube
    a,b=at('cluster.column.mount_left'),at('cluster.column.mount_right');d=A(*axis('cluster.column.mount_left'));X=A(1,0,0);t=np.cross(X,d);t=t if t[1]>0 else -t;o=(A(*a)+A(*b))/2;h=(a.x-b.x)/2
    P=cs(smooth_loop([(-4.8,-7.2),(4.8,-7.2),(4.8,-4.4),(h+1.45,-2.4),(h+1.45,1.7),(-h-1.45,1.7),(-h-1.45,-2.4),(-4.8,-4.4)],[.7,.7,.5,.5,.7,.7,.5,.5],3))-cs(smooth_loop([(-3.4,-5.6),(3.4,-5.6),(3.4,.2),(-3.4,.2)],1.0,3))
    zx=np.cross(X,t);
    for x in(-h,h):P=P-cs([(x+.38*math.cos(k),.38*math.sin(k)) for k in np.arange(14)*2*math.pi/14])
    g.append(slab(polys(P)[0],.32,o-(d*.32 if zx@d>0 else 0),X,t,m))
    e=lambda s_,w:(o+t*s_-d*w)[1:]
    for s in(-1,1):
        x=o[0]+s*4.2;w=[tuple(e(1.4,.1)),tuple(e(-7.0,.1)),(70.0,-16.2),(60.6,-6.6),(61.4,-2.6),(64.3,-4.6),(65.7,-8.0),(72.4,-11.75),(77,-12.2),tuple(e(1.4,.75))]
        g.append(pl(w,.28,x-.14,.35))
    for j_ in(a,b):
        p=A(*j_);g.append(paint(rod(p-d*1.25,p-d*.3,.72,6),m));c.append(rod(p-d*2,p+d*1,J_['cluster.column.mount_left']['size']/2,12))
    return comp(g,c)
def main():
    u=build('dash_upper',upper(),'dashpad');origin(u,at('dash.seam'))
    d=build('dash_airbag_door',airbag_door(),'dashpad')
    for t,z,sz in(('SRS',-.55,.62),('AIRBAG',-1.25,.55)):
        e=emboss('t',t,DOOR,pz(-39.2,z),sz,.075,'dashpad');d=join('dash_airbag_door',[d,e])
    origin(d,at('dash.airbag_door'))
    h=build('dash_hazard_switch',hazard(),'plastic');origin(h,at('dash.hazard'))
    l=build('dash_lower',lower(),'dashhard');origin(l,at('dash.lower_panel'))
    k=build('dash_lower_panel',knee(),'dashhard');origin(k,at('dash.lower_panel'))
    sj,sd=at('dash.lower_panel_screw'),axis('dash.lower_panel_screw');k=build('dash_lower_panel_screw',screw(sj+sd*.43,sd,1.7),'steelblk');origin(k,sj)
    b=build('dash_glovebox',glovebox(),'dashhard');origin(b,at('dash.glovebox_pin_l'))
    o=build('dash_crossbar',crossbar(),'steelblk');origin(o,(0,62.6,-3.9))
    end('shell')
if __name__=='__main__':main()
