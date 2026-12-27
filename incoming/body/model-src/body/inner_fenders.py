"""The two inner fenders: pressed panels from the outer top edge of the frame rail to the ledge under the wing, bay floor and top of the wheel arch above, wheel house below.
Worked out for positive x and mirrored at the end: s=+1 left, -1 right. `Side.G` = grid of the face seen from the bay."""
from start import *
import bmesh
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,map_coordinates
T_=.25;TOL=.004;TRI=14000;JIT=2e-4;LF=-21.4;YF,YR=FENDER_Y;TX,TY,RO,RR=TOWER['x'],TOWER['y'],8.8,11.5
TOWER_FLAT=47.0                                           # |x| of the straight inboard side of the opening for the strut
RNG=np.random.default_rng(3)                              # a hair of unevenness keeps the mesh regular through the exact cuts
WY,WZ,WR=WHEEL['y'],WHEEL['z'],WHEEL['r']+1.5               # wheel centre in side view, radius of the arch (upper face)
CLR=WHEEL['r']+1.2;XT=WHEEL['x'][0]-1.2                   # nothing of the wheel house inside this radius, outboard of this |x|
A=lambda *p:np.array(p,float)
def sm(t):t=np.clip(t,0,1);return t*t*(3-2*t)
def pill(u,v,a,b,w,h,e=.45):
    """pressed bar from a to b, half width w, height h, slope e wide"""
    d=A(*b)-A(*a);t=np.clip(((u-a[0])*d[0]+(v-a[1])*d[1])/max(d@d,1e-9),0,1);r=np.hypot(u-a[0]-t*d[0],v-a[1]-t*d[1]);return h*sm((w+e/2-r)/e)
def pad(u,v,u0,u1,v0,v1,r,h,e=.5):
    """pressed rounded rectangle"""
    qx=np.abs(u-(u0+u1)/2)-(u1-u0)/2+r;qy=np.abs(v-(v0+v1)/2)-(v1-v0)/2+r;d=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r;return h*sm((e/2-d)/e)
def bez(a,b,c,n):
    t=np.linspace(0,1,n)[:,None];return (1-t)**2*a+2*t*(1-t)*b+t*t*c
def arch(y):return WZ+np.sqrt(np.maximum(WR**2-(y-WY)**2,0))
def smax(a,b,k):h=np.maximum(k-np.abs(a-b),0)/k;return np.maximum(a,b)+h*h*k*.25
def smin(a,b,k):h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
LOW=SHELF-1.6                                             # "stay on the shelf" for the limits below
# what stands in the bay and keeps the arch low. Boxes: |x| from, to, y from, to, height allowed; lines: points (|x|, y, z of the middle), radius with air
BOXES={1:[(62.6,65.6,-6.4,-4.7,LOW),(52,57.2,35.8,39.7,LOW),(61.2,67,7.6,30,-25.9)],-1:[(50,55.6,34.5,42,LOW),(44,66.4,-6.4,15.5,LOW),(59.5,63.8,16.2,18.3,LOW)]}
LINES={1:[([(61.9,-4,-17.1),(61.9,0,-18.0),(61.9,2,-18.7),(62.0,4,-19.3),(62.4,6,-20.0),(63.4,8,-20.6),(65.4,10,-20.9)],1.35)],
 -1:[([(57.4,-8,-21.9),(60,-5.4,-22.2),(64.6,-2.4,-22.7),(67.5,-.4,-23.0),(68.7,3,-23.3),(69.1,8,-23.3),(68.9,16,-22.7),(68.9,26,-22.1),(68.8,32,-21.5),(68.4,37,-20.8),(67.6,40,-20.0),(66.5,43,-18.7),(65.7,46,-16.8)],1.75)]}
class Side:
    def __init__(s,sg):
        s.sg=sg;s.L=sg>0;y0=LF if s.L else YF;s.y=np.linspace(y0,YR,int((YR-y0)/.42)+1)
        g=[s.section(y) for y in s.y];s.G=np.array(g)
        n=np.cross(np.gradient(s.G,axis=0),np.gradient(s.G,axis=1));n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-9)
        if n[len(g)//2,s.seg['shelf'].start+30,2]<0:n=-n
        s.G=s.G+n*s.press(s.G)[...,None]
        n=np.cross(np.gradient(s.G,axis=0),np.gradient(s.G,axis=1));n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-9)
        if n[len(g)//2,s.seg['shelf'].start+30,2]<0:n=-n
        s.N=n;s.tree=cKDTree(s.G.reshape(-1,3))
    # ---- shape
    def bulge(s,x,y):
        """top of the wheel arch where it may rise into the bay, corners rounded"""
        if not hasattr(s,'lift'):
            gx=np.arange(44,77,.2);s.lift=gaussian_filter(np.maximum([s.limit(gx,v) for v in np.arange(-25,58.1,.2)],LOW-8),3.0,mode='nearest')
        x=np.asarray(x,float);return map_coordinates(s.lift,[np.full(x.size,(y+25)/.2),(x.ravel()-44)/.2],order=1,mode='nearest').reshape(x.shape)
    def limit(s,x,y):
        x=np.asarray(x,float);z=arch(y)*np.ones(x.shape);d=np.hypot(x-TX,y-TY);z=smin(z,LOW+3.1*(x-54.8),2.0);z=smin(z,LOW+3.4*np.maximum(d-RR-.1,0),2.0)
        for x0,x1,y0,y1,q in BOXES[s.sg]:z=smin(z,q+2.5*np.hypot(np.maximum(np.maximum(x0-x,x-x1),0),max(y0-y,y-y1,0)),2.0)
        for L,rr in LINES[s.sg]:
            z0=np.full(x.shape,99.)
            for a,b in zip(L[:-1],L[1:]):
                a=A(*a);b=A(*b);e=b-a;t=np.clip(((x-a[0])*e[0]+(y-a[1])*e[1])/(e[0]**2+e[1]**2),0,1);z0=np.minimum(z0,a[2]+t*e[2]-rr+2.0*np.maximum(np.hypot(x-a[0]-t*e[0],y-a[1]-t*e[1])-.7,0))
            z=smin(z,z0,1.6)
        return z
    def lean(s,y):return float(np.interp(y,[-9.305,12.016],[.203/.979,.174/.985]))
    def face(s,y,z):                                      # the leaning inboard face of the step
        return float(np.interp(y,[-9.305,12.016],[47.971+.0234,47.989-.0108]))+s.lean(y)*(z+26.5)
    def Z(s,x,y):
        """height of the shelf"""
        x=np.asarray(x,float);d=np.hypot(x-TX,y-TY);z=np.full(x.shape,float(SHELF));out=sm((d-RR-.15)/1.6)
        xw=ledge(s.sg,y)[0]
        if s.L:
            z=z-2.75*(1-sm((y+10.3)/2.9))*sm((x-47.8)/1.2)
            sh=1.7*(1-sm((y+10)/3.6));j='body.duct_bracket';p=at(j);k=axis(j).x/axis(j).z
            ramp=p.z-(x-p.x+sh)*k;top=-24.05-.5*(1-sm((y+14)/5));w=np.clip((d-RR-.05)/1.5,0,1) if y>-2 else 1.
            st=np.minimum(top,ramp);h=np.maximum(.35-np.abs(top-ramp),0)/.35;st=st-h*h*.35*.25;st=z+(st-z)*w if y<20 else z*1
            h=np.maximum(.3-np.abs(st-z),0)/.3;z=np.maximum(z,st)+(h*h*.3*.25*np.clip(w*3,0,1) if y<20 else 0)
            # room under the brake servo
            q=9.0**2-(x-50)**2;dip=np.where(q>0,-20-np.sqrt(np.maximum(q,0)),0)*1.;e=sm((y-46.2)/3)
            z=z-e*1.5*sm((6.6-np.abs(x-50))/4.2)
        else:
            z=z-2.3*sm((-3.5-y)/8.5)*sm((69-x)/9)*sm((x-47)/3)
            f=sm((x-54.5)/7)*sm((-5.4-y)/2.6);ph=(y+.22*(x-60));z=z+f*(1.25*np.cos((ph+5.9)*2*math.pi/7.6)-.35)
            f=sm((x-61.5)/6)*sm((y-22)/4)*sm((abs(y-33.4)-1.1)/1.8)*out;z=z+f*.0
            z=np.where(y<17,smin(z,SHELF+.2+3*np.maximum(x-62,0),.15),z)
            # way of the brake pipe behind the tower
            P=A((55.2,36.2),(54.3,38),(53.1,40),(51.7,42),(50.2,44));dd=np.full(x.shape,99.)
            for a,b in zip(P[:-1],P[1:]):
                t=np.clip(((x-a[0])*(b-a)[0]+(y-a[1])*(b-a)[1])/((b-a)@(b-a)),0,1);dd=np.minimum(dd,np.hypot(x-a[0]-t*(b-a)[0],y-a[1]-t*(b-a)[1]))
            z=z-1.55*sm((3.0-dd)/2.3)*sm((d-RR-.05)/1.2)*sm((43.4-y)/2.4)
        return smax(z,s.bulge(x,y),1.4)
    def press(s,G):
        """beads and pressings, along the normal, + towards the bay"""
        o=np.zeros(G.shape[:2]);x,y,z=G[...,0],G[...,1],G[...,2];i=s.seg['shelf'];X,Y=x[:,i],y[:,i];f=o[:,i];d=np.hypot(X-TX,Y-TY);free=sm((d-RR-.2)/.8)
        up=np.array([s.bulge(a,b) for a,b in zip(X,s.y)])-SHELF;lo=1-sm((up+.9)/.8)                             # lo: 1 on the flat shelf, 0 on the arch
        if s.L:
            f+=pill(X,Y,(48.1,37),(48.1,45),.5,.45)
            f+=(pad(X,Y,50.6,57.2,40.3,45.4,1.4,.34)+pill(X,Y,(61.9,48.5),(61.9,53),.45,.4)+pill(X,Y,(59.6,48.5),(59.6,53),.45,.4))*lo
            for yy in(37.4,40.4):f+=pill(X,Y,(60.4,yy),(62.4,yy),.6,.4,.6)                                     # stiffening ribs over the arch
            f+=pill(X,Y,(60.0,-1.2),(63,-1.2),.6,.36,.6)
            f+=pill(X,Y,(50.0,-1.6),(50.2,8.8),.42,-.3)                                                          # groove on top of the step
        else:
            f+=pill(X,Y,(48.0,-12),(48.0,13),.5,.27)+pill(X,Y,(48.1,37),(48.1,53),.5,.5)
            f+=(pad(X,Y,52.9,54.9,1.5,3.9,.6,-.3)+pad(X,Y,50.4,55.4,-12.4,-6.4,1.3,-.34)+pill(X,Y,(50.4,10.1),(56.4,10.5),.5,-.3,.6)+pad(X,Y,55.6,57.9,1.2,6.8,.9,-.3))*lo
            f+=(pill(X,Y,(60.5,48),(60.5,53),.55,.42)+pill(X,Y,(57.6,45),(57.6,53),.55,.42)+pill(X,Y,(50.4,47.5),(54.6,47.5),.5,.4)+pill(X,Y,(50.4,51),(54.6,51),.5,.4))*lo
        o[:,i]=f*free
        i=s.seg['apron'];Y,Q=y[:,i],z[:,i];f=o[:,i]                                  # long swages of the apron
        for a,b in((((46.4,-38.0),(52.6,-38.0)),((44.6,-32.8),(52.6,-32.8))) if s.L else (((46.4,-38.0),(52.6,-38.0)),((44.6,-32.8),(52.6,-32.8)))):f+=pill(Y,Q,a,b,.6,.36,1.0)
        o[:,i]=f
        i=s.seg['wall'];Y,Q=y[:,i],z[:,i];f=o[:,i];top=np.array([ledge(s.sg,v)[1] for v in s.y])[:,None]
        for yy,z0,z1,w in(((-3.4,-21,-10.6,1.0),(1.4,-21.5,-10.2,1.0),(16.2,-22,-10,1.7),(22.2,-22,-10,1.7),(28.2,-22,-10,1.7),(37.6,-22.5,-10.5,1.3),(42.2,-22.5,-10.5,1.3),(48.6,-21,-12,2.0)) if s.L else ((-9.5,-19,-12,1.4),(-4.2,-19.5,-10.5,1.1),(1.2,-20,-10.5,1.6),(8,-20,-10.5,2.1),(20,-21,-11,1.2),(24.4,-21,-11,1.2),(37.6,-22,-10.5,1.5),(49,-21,-10.5,2.4))):
            k=np.abs(s.y-yy)<w+.4;z0=max(z0,Q[k,0].max()+.9)
            if z1-z0>2*w+.8:f+=pill(Y,Q,(yy,z0+w),(yy,z1-w),w,.42,.7)
        f+=pill(Y,Q,(-12,-8.9+0),(-12,-8.9),0,0)
        if s.L:f-=f*sm((3.4-np.hypot(Y-9.6,(Q+21)*.8))/.8)
        i=s.seg['ledge'];X,Y=x[:,i]-np.array([ledge(s.sg,v)[0] for v in s.y])[:,None],y[:,i];f=o[:,i]
        for b in s.bolt_y():f+=pad(X,Y,1.75,4.45,b-1.5,b+1.5,1.1,.14,.8)
        for b in s.slot_y():f+=pad(X,Y,1.7,4.3,b-2.2,b+2.2,1.0,-.24,.8)
        o[:,s.seg['ledge']]=f;return o
    def bolt_y(s):return(-9.5,9.6,35.2,49.8) if s.L else(-9.5,11,31.5,50)
    def slot_y(s):return(-3.6,40.6,45.2) if s.L else(-3.6,2.4,17.6,24.6,38.2,44)
    def edge(s,y):
        """|x| of the outer wall and z of the ledge; left: the ledge rises a hair to a flat seat for the xenon bracket"""
        x,z=ledge(s.sg,y)
        if s.L:j='body.xenon_bracket.1';p=at(j);d=axis(j);z+=(p.z-(y-p.y)*d.y/d.z-z)*sm((y-11.6)/.9)*sm((33.3-y)/.9)
        return x,float(z)
    def section(s,y):
        """points of the bay face at y, from the lower edge on the rail to the rolled edge of the ledge"""
        zr=rail(y)[2];xw,zl=s.edge(y);r=.5;zz=lambda q:float(s.Z(A(q),y)[0])
        z0=zz(46.9) if not s.L or y>30 else SHELF
        ap=[A(46.4,v) for v in np.linspace(zr-6.3,z0-r,34)];cr=list(bez(ap[-1],A(46.4,z0),A(46.4+r,z0),7)[1:])       # flange on the outer face of the rail, bend at its top edge
        R=float(np.interp(y,[-8,-3,4],[1.0,1.0,2.3])) if s.L else float(np.interp(y,[-14,0,6,40,55],[3.2,3.4,1.6,2.4,1.6]))
        xe=xw-R;xa=46.4+r;head=np.zeros((0,2))
        if s.L:                                           # rail edge, drain gutter, leaning face of the step; the lines of the grid follow its foot
            zt=zz(49.4);h=zt-z0;xf=s.face(y,SHELF);xt=xf+s.lean(y)*max(h,0)+(1-min(max(h,0)/3,1))*1.2;F=A(xf,z0);T=A(xt,zt);u=(T-F)/np.linalg.norm(T-F);l=np.linalg.norm(T-F);a=min(.5,.35*l);b=min(.7,.35*l)
            head=np.vstack([np.c_[np.linspace(xa,xf-a,4)[1:],np.full(3,z0)],bez(F-A(a,0),F,F+u*a,6)[1:],[F+u*(a+(l-a-b)*v) for v in(.25,.5,.75,1)],bez(T-u*b,T,A(xt+b,zz(xt+b)),7)[1:]])
            e1=sm((y+11)/6);p,q=50.6+.6*e1,52.6+1.1*e1;xs=np.r_[np.linspace(xt+b,p,8)[1:],np.linspace(p,q,17)[1:],np.linspace(q,xe,42)[1:]]
        else:xs=np.r_[np.linspace(xa,49.4,12)[1:],np.linspace(49.4,xe,58)[1:]]
        sh=np.vstack([head,np.c_[xs,s.Z(xs,y)]]);ze=sh[-1,1];ft=bez(sh[-1],A(xw,ze),A(xw,ze+R),7)[1:]
        q=.55;wa=np.c_[np.full(32,xw),np.linspace(ze+R,zl-q,32)][1:];tp=bez(wa[-1],A(xw,zl),A(xw+q,zl),5)[1:]
        W=5.0+(.45*float(sm((y-10.6)/1.9)*sm((34.3-y)/1.9)) if s.L else 0);le=np.c_[np.linspace(xw+q,xw+W-.5,16),np.full(16,zl)][1:];ro=bez(le[-1],A(xw+W,zl),A(xw+W,zl-.5),5)[1:];ro=np.vstack([ro,[xw+W,zl-.9],[xw+W,zl-1.25]])
        parts=[('apron',ap),('corner',cr),('shelf',sh),('foot',ft),('wall',wa),('top',tp),('ledge',le),('roll',ro)]
        if not hasattr(s,'seg'):
            s.seg={};n=0
            for k,v in parts:s.seg[k]=slice(n,n+len(v));n+=len(v)
        P=np.vstack([np.array(v) for _,v in parts]);return np.c_[P[:,0],np.full(len(P),y),P[:,1]]
    def near(s,*p):
        """nearest point of the bay face and its normal"""
        i=s.tree.query(p)[1];return s.G.reshape(-1,3)[i],s.N.reshape(-1,3)[i]
    def top(s,x,y):
        """height of the shelf straight below (x, y)"""
        g=s.G[int(np.abs(s.y-y).argmin()),s.seg['shelf']];return float(np.interp(x,g[:,0],g[:,2]))
    def on(s,x,y):return A(x,y,s.near(x,y,-27.5)[0][2])
    # ---- solids
    def shell(s):
        g=s.G;return [paint(slab(*fewer(g,g-s.N*T_*.5,TOL)),'body'),paint(slab(*fewer(g-s.N*T_*.3,g-s.N*T_,TOL*2.5)),'bodydk')]
    def xin(s,y,z):
        """where a panel below meets the apron"""
        return 46.47
def slab(a,b):
    """closed solid between two equal grids"""
    n,k,_=a.shape;v=np.vstack([a.reshape(-1,3),b.reshape(-1,3)]);o=n*k;v=v+RNG.uniform(-JIT,JIT,v.shape);I=np.arange(o).reshape(n,k);p,q,r,t=(I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,1:].ravel(),I[1:,:-1].ravel())
    f=[np.c_[p,r,q],np.c_[p,t,r],np.c_[o+p,o+q,o+r],np.c_[o+p,o+r,o+t]];rim=np.r_[I[0],I[1:,-1],I[-1,-2::-1],I[-2:0:-1,0]];x=np.roll(rim,-1);f+=[np.c_[rim,x,o+x],np.c_[rim,o+x,o+rim]];f=np.vstack(f)
    if (np.cross(v[f[:,1]],v[f[:,2]])*v[f[:,0]]).sum()<0:f=f[:,::-1]
    g=M(m3.Mesh64(v,f.astype('uint64')));assert not g.is_empty(),g.status();return g
def grid(P,t):
    """sheet from a grid of points, t along the normal, all one material"""
    P=np.array(P,float);n=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1));n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-9);return slab(P,P+n*t)
def spot(p,n,r=.3):p=A(*p);n=A(*n);return rod(p-n*.08,p+n*.045,r,7,r*.72)
def lip(p,n,r,h=.45,w=.2,k=20):
    """turned edge of a pressed hole, on the far side of the sheet"""
    p=A(*p);n=A(*n);return rod(p-n*(h+T_),p-n*.12,r+w,k)
def oval(p,n,up,a,b,h=1.2,k=16):
    """cutter for a long hole: half length a along up, half width b"""
    return prism(csg.disc_outline([(a-b,0,b),(b-a,0,b)],k),2*h,A(*p)-A(*n)*h,n,up)
def build(sg):
    s=Side(sg);print([len(lines(s.G,t,a)) for t in(TOL,TOL*2.5) for a in(0,1)]);B=[];C=[];D=[];E=[];CORE=[];PL=[];KEEP=[];SURF=[];ed=lambda g:E.append(g)
    shell=s.shell();dk=lambda g:D.append(g);bd=lambda g:B.append(g)
    xw=lambda y:ledge(sg,y)[0];zl=lambda y:s.edge(y)[1]
    box=lambda y:(-10.6 if s.L else -14)<y<-3 or y>43                      # over the closed box in front of and behind the opening
    def hole(x,y,r,turned=True,z=None,k=16):
        p,n=s.near(x,y,SHELF if z is None else z);C.append(rod(p-n*1.2,p+n*.6,r,k))
        if turned and not box(y):dk(lip(p,n,r,.3,.16,k))
    def slot(x,y,up,a,b):q,n=s.near(x,y,SHELF);C.append(oval(q,n,up,a,b))
    def thread(j,deep,weld=True,af=.62):
        """threaded hole of a joint, square to its face, with a weld nut behind the sheet"""
        p=A(*at(j))*A(sg,1,1);n=A(*axis(j))*A(sg,1,1);r=size(j)[0]/2 if isinstance(size(j),(list,tuple)) else size(j)/2;C.append(rod(p-n*deep,p+n*.6,r+.02,20));KEEP.append((p*A(sg,1,1),n*A(sg,1,1),r+.05,deep+.1))
        if weld:dk(rod(p-n*(T_+.2+r*1.7),p-n*(T_-.06),r+.42,6))
        return p,n
    # ---- wheel house: arch panel in front of and behind the opening of the strut
    def prof(front):
        z0=-27.62;j=-7.2 if front else 46.8;sl=-(j-WY)/math.sqrt(WR**2-(j-WY)**2);c=A(j-(arch(j)-z0)/sl,z0);q=bez(A(-2.4 if front else 43.5,z0),c,A(j,arch(j)),12)
        if front:                                         # left: along the circle and up to the charge air pipe; right: straight on to the corner panel
            t=np.linspace(j,-11.25 if s.L else -8.6,8)[1:];q=np.vstack([q,np.c_[t,arch(t)]])
            if not s.L:y=-8.6;sl=-(y-WY)/math.sqrt(WR**2-(y-WY)**2);t=np.linspace(y,YF,6)[1:];q=np.vstack([q,np.c_[t,arch(y)+(t-y)*sl]])
            return q
        t=np.linspace(j,50.3,9)[1:];e=A(50.3,arch(50.3))
        return np.vstack([q,np.c_[t,arch(t)],bez(e,A(50.88,-43.4),A(50.9,-47),6)[1:],[[50.93,-50.2]],bez(A(50.93,-50.2),A(50.95,-52.6),A(53.2,-52.6),7)[1:],[[54.6,-52.6]],bez(A(54.6,-52.6),A(YR,-52.6),A(YR,-53.4),5)[1:],[[YR,-54.4],[YR,-55.6]]])
    zar={}
    for front in(1,0):
        q=prof(front);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];u=np.unique(np.r_[np.linspace(0,L[-1],44),L]);q=np.c_[np.interp(u,L,q[:,0]),np.interp(u,L,q[:,1])];zar[front]=q
        P=[]
        for (y,z),l in zip(q,u):
            a=s.xin(y,z)+.6*(z>-28.4);b=xw(y)+(1.5 if z>-52 else .3);t=np.linspace(a,b,34);P.append(np.c_[t,np.full(34,y),np.full(34,z)])
        P=np.array(P);n=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1));n/=np.linalg.norm(n,axis=2,keepdims=True)
        if n[8,8,2]<0:n=-n
        Lg=np.repeat(u[:,None],34,1);X=P[...,0];h=np.zeros(X.shape);m=xw(YF if front else 45)
        for l in((8.6,12.6) if front else(9.6,14.4,19.2)):
            if l<L[-1]-1.8:h+=pill(X,Lg,(49.8,l),(m-3.0,l),.8,.45,.7)
        P=P+n*h[...,None];fn=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1));fn/=np.linalg.norm(fn,axis=2,keepdims=True);fn=fn if fn[8,8,2]>0 else -fn;SURF.append((P-n*T_,-fn));dk(slab(*fewer(P,P-n*T_,.015)))
        # rolled outer edge, and front edge
        e=P[:,-1]-n[:,-1]*.12;dk(pipe(np.vstack([e[1:-1:2],e[-1:]]),.24,6,raw=True))
        if front:e=P[-1]-n[-1]*.12;dk(pipe(e[1::4],.24,6,raw=True))
        # side of the box between shelf and arch, in line with the outer wall
        k=q[:,0].argsort();yy=np.linspace(YF+.1,-4.6,20) if front else np.linspace(44.0,YR-.05,22);R=[]
        for y in yy:
            z1=float(np.interp(y,q[k,0],q[k,1])) if front or y<52 else -52.6;z0=float(s.G[int(np.abs(s.y-y).argmin()),s.seg['wall'].start][2])+.9;e=sm(((-4.6-y) if front else (y-44.0))/2.4);z0=(z1+.25)*(1-e)+z0*e;t=np.linspace(z0,z1-.12,16);R.append(np.c_[np.full(16,xw(y)+.03),np.full(16,y),t])
        R=np.array(R);h=np.zeros(R.shape[:2]);h+=pad(R[...,1],R[...,2],*((-13.0,-9.4,-32.6,-28.9) if front else(51.6,54.4,-48.,-32.)),1.1,.4,.7);R[...,0]+=h
        dk(slab(*fewer(R,R+A(T_,0,0),.05)))
    # panel that closes the box in front (left: behind the charge air pipe)
    y=-10.35 if s.L else YF+.06;za=float(np.interp(-y,-zar[1][:,0],zar[1][:,1]));P=[]
    for t in np.linspace(0,1,24):
        r=[]
        for v in np.linspace(0,1,18):
            a=s.xin(y,za+.2);x=a+(xw(y)+.12-a)*t;g=s.G[int(np.abs(s.y-y).argmin()),s.seg['corner'].stop-1:s.seg['shelf'].stop];zt=min(float(np.interp(x+e,np.maximum.accumulate(g[:,0]),g[:,2])) for e in(-1,-.6,-.3,0,.3,.6,1))-.12;z=za-.12+(zt-za+.12)*v
            x=max(x,s.xin(y,z)) if t<.3 else x;r.append((x,y,z))
        P.append(r)
    P=np.array(P);
    for a,b in((49.6,54.4),(57.2,62.6)):P[...,1]+=pad(P[...,0],P[...,2],a,b,za+2.2,(-31.8 if s.L else -32.6),1.0,.4,.6)
    dk(slab(*fewer(P,P+A(0,T_,0),.05)))
    # the lower flange is deeper where the box of the wheel house lies against the rail
    for q,y0,y1 in((zar[1],YF,-4.),(zar[0],44.,YR-.02)):
        k=q[:,0].argsort();yy=np.linspace(y0,y1,18);lo=[max(float(np.interp(y,q[k,0],q[k,1])),-52.6,rail(y)[3]+.5) if not(q is zar[0] and y>52) else -52.6 for y in yy];hi=[rail(y)[2]-6.1 for y in yy]
        bot=[(y,min(a-.12,b-.1)) for y,a,b in zip(yy,lo,hi)];o=csg.cs(bot+[(y,b) for y,b in zip(yy[::-1],hi[::-1])]);dk(o.extrude(T_).transform(np.array([[0,0,1,46.42],[1,0,0,0],[0,1,0,0]],float)))
    # the closed box itself: filled, so that no face lies where nobody can see it
    i=slice(s.seg['corner'].stop+1,s.seg['wall'].start+1)
    for q,y0,y1 in((zar[1],-10.25 if s.L else YF+.15,-3.2),(zar[0],44.2,YR-.1)):
        k=q[:,0].argsort();yy=np.linspace(y0,y1,int((y1-y0)/.5));U=[];W=[]
        for y in yy:
            j=min(max(int(np.searchsorted(s.y,y)),1),len(s.y)-1);t=(y-s.y[j-1])/(s.y[j]-s.y[j-1]);g=lambda m:m[j-1,i]*(1-t)+m[j,i]*t;top=g(s.G)-g(s.N)*.15
            zb=-52.5 if y>52 and q is zar[0] else max(float(np.interp(y,q[k,0],q[k,1])),-52.5)+-.1;a=s.xin(y,zb)+.9;v=(top[:,0]-top[0,0])/(top[-1,0]-top[0,0]);we=xw(y)+.12-2.2*(1-float(sm(((-3.2-y) if q is zar[1] else (y-44.2))/2.4)));W.append(np.c_[a+(we-a)*v,np.full(len(v),y),np.full(len(v),zb)]);top[:,1]=y;U.append(top)
        U=np.array(U);W=np.array(W);W[...,2]=np.minimum(W[...,2],U[...,2]-.02);CORE.append(slab(*fewer(U,W,.05)))
    # edge of the arch outside the wall: carries on between the two panels
    t=np.radians(np.linspace(36.5,143.5,64));P=np.array([[(ledge(sg,WY-WR*math.cos(a))[0]+b,WY-WR*math.cos(a),WZ+WR*math.sin(a)) for b in(.1,.6,1.05,1.5)] for a in t]);R=np.array([[(0,-math.cos(a),math.sin(a))]*4 for a in t])
    D.append(slab(P,P-R*T_));D.append(pipe(P[:,-1]-R[:,-1]*.12,.24,6,raw=True))
    # room for the tyre
    room=rod((XT,WY,WZ),(90,WY,WZ),CLR,128);bay=slab(s.G-s.N*.03,s.G+s.N*.8);D[:]=[g-room-bay for g in D];CORE[:]=[g-room-bay for g in CORE]      # nothing of it shows through the pressed sheet
    # ---- front flange for the corner panel of the radiator support, rear flange on the firewall
    x,z=xw(YF),zl(YF);o=[(x+.2,z-.15),(63.4,z-.55),(61.6,z-1.0),(60.9,z-1.8),(60.8,z-4.6),(61.3,z-5.5),(62.2,z-5.9),(x-2.6,z-6.0),(x-1.5,z-6.6),(x-1.15,z-8),(x-1.1,-25.2),(x+.2,-25.8)]
    bd(plate(o,YF,YF+T_));
    for k in range(3):bd(spot((61.7+1.5*k,YF+T_,-13.4 if k%2 else -14.4),(0,1,0)))
    x,z=xw(YR),zl(YR);q=s.G[-1,s.seg['corner'].start:s.seg['shelf'].stop];q=q[(q[:,0]>46.75)&(q[:,0]<x-.8)][::2]
    o=csg.cs([(x-1.35,z-.3),(x+.15,z-.2),(x+.15,-27.6),(x-1.35,-27.6)])
    if s.L:                                               # scalloped round the flange corner of the clutch master cylinder
        j=at('body.clutch_master_cylinder_nuts.1');o=o-csg.cs(csg.disc_outline([(j.x-.2,j.z,1.45),(j.x-.6,j.z-1.2,1.45)],48));o=o.offset(-.25,m3.JoinType.Round,2,20).offset(.25,m3.JoinType.Round,2,20)
    for e in o.to_polygons():bd(plate(e,YR-T_,YR))
    dk(plate([(a[0],a[2]-.14) for a in q]+[(x+.1,-27.6),(x+.1,-52.75),(46.42,-52.75),(46.42,-29.2)],YR-T_,YR))
    for k in range(5):bd(spot((x-(.35 if s.L and k==1 else .7),YR-T_,(-9.8,-13.2,-16.8,-20.6,-24.4)[k] if s.L else -10-3.6*k),(0,-1,0)))
    for k in range(5):dk(spot((49.4+4.*k,YR-T_,-54.7),(0,-1,0)))
    # sealer along the firewall and at the front flange
    e=[(a[0],YR-T_-.03,a[2]+.03) for a in s.G[-1,s.seg['shelf'].start:s.seg['wall'].stop-1:3]];bd(pipe(e,.17,8,raw=True))
    # ---- opening for the strut, holes
    o=m3.CrossSection.circle(RO,64).translate((TX,TY))-m3.CrossSection.square((10,40)).translate((TOWER_FLAT-10,TY-20))
    if not s.L:o=o-m3.CrossSection.square((8,7)).translate((57.9,13.1))          # shelf under the seat of the valve bracket goes on to the wall of the strut tower
    C.append(o.offset(-.8,m3.JoinType.Round,2,32).offset(.8,m3.JoinType.Round,2,32).extrude(5.5).translate((0,0,-31.5)))
    if s.L:
        hp=(57.17,-14.25,-30.25);C.append(rod((57.17,-14.25,-33),(57.17,-14.25,-28),3.45,40));dk(lip(hp,(0,0,1),3.45,.35,.22,40))
        # front edge: tongue round the charge air hole
        far=M.cube((60,20,60)).translate((30,YF-20,-60));FE=-15.75;o=csg.cs([(46.8,YF+1),(46.8,FE),(51.6,FE),(51.6,-19.6),(53.4,LF+.05),(60.6,LF+.05),(62.4,-19.6),(62.4,YF+1)]).offset(-.9,m3.JoinType.Round,2,40).offset(.9,m3.JoinType.Round,2,40)
        keep=o.extrude(14).translate((0,0,-34));C.append(far-keep)
        pts=[(51.75,FE+.6),(51.75,-17.4),(51.75,-19.2),(52.15,-19.95),(53.2,-21),(54,-21.22),(60,-21.22),(60.8,-21),(61.85,-19.95),(62.25,-19.2),(62.25,YF+.3)];bd(pipe([(a,b,s.top(a,max(b,LF+.4))-.13) for a,b in pts],.2,8,raw=True))
        # turned-in end of the step, it stiffens the seat of the oil reservoir
        i=int(np.abs(s.y-FE).argmin());g=(s.G[i]-s.N[i]*.12)[s.seg['shelf']];g=g[(g[:,0]>47.3)&(g[:,0]<51.7)][:,[0,2]];o=csg.cs([*g,(50.9,g[-1,1]-.1),(50.2,-27.7),(47.3,-27.7)]);dk(plate(o.to_polygons()[0],FE+.12,FE+.36))
        # seats and threads of the oil reservoir and the air box
        for k in(1,2):thread(f'body.power_steering_reservoir_bolts.{k}',1.5)
        p,n=thread('body.air_box_bolt',1.9);e=np.cross(n,A(0,1,0));e*=np.sign(e[2])        # pressed blister that carries the face of the step on to the foot of the strut tower
        def lay(h,a,b,c,d,r):return [rod(p-n*h+A(0,u,0)+e*v,p-n*(h+.01)+A(0,u,0)+e*v,r,12) for u in(a+r,b-r) for v in(c+r,d-r)]
        bd(M.batch_hull(lay(.004,-.5,2.2,-1.15,.9,.2)+lay(.12,-.5,2.3,-1.15,1.02,.3)+lay(.95,-.5,2.05,-1.2,.55,.3)))
        p,n=thread('body.air_box_nut',1.9);bd(rod(p-n*.4,p-n*.03,1.4,28));bd(rod(p-n*.031,p,1.4,28,1.32))
        # threads of the xenon bracket in the ledge, small bracket on the wall for its inner bolt
        for k in(1,2):thread(f'body.xenon_bracket_bolts.{k}',1.3)
        p,n=thread('body.xenon_bracket_bolts.3',1.3);u=A(1,0,0);v=np.cross(n,u);w=xw(p[1])+.04-p[0];Q=np.c_[u,v,n,p];q=lambda *a:p+u*a[0]+v*a[1]+n*a[2]
        o=m3.CrossSection.batch_hull([m3.CrossSection.circle(1.2,32),m3.CrossSection.circle(.5,20).translate((w-.55,1.35)),m3.CrossSection.circle(.5,20).translate((w-.55,-1.35))])+csg.cs([(w-.6,-1.85),(w,-2.05),(w,2.05),(w-.6,1.85)])
        l=csg.cs([(-3,-T_),(w-.3,-T_),(w-.3,-2.5),(w,-2.5),(w,0),(-3,0)]).offset(.35,m3.JoinType.Round,2,24).offset(-.35,m3.JoinType.Round,2,24)
        L_=plate(l.to_polygons()[0],-2.05,2.05);bd((L_^o.extrude(4).translate((0,0,-3))).transform(Q))
        for k in(-1,1):
            bd(M.batch_hull([rod(q(a,b*k,-.12),q(a,b*k,c),.11,8) for a,b,c in((.35,1.03,-.5),(w-.12,1.68,-.6),(w-.12,1.68,-2.1))]));bd(spot(q(w-.3,k*.85,-1.7),(-1,0,0),.26))
        for p in((57.4,48.6),(51.2,38.4)):hole(*p,.42)
        hole(53.6,42.0,.95,k=24);hole(62.6,44.6,.4);hole(50.6,-11.9,.35)
        for p in((54.6,5.0),(54.6,.8)):slot(*p,(0,1,0),.95,.36)
        # grommet of the front harness in the outer wall
        q=A(xw(9.58),9.58,-21.);C.append(oval(q,(1,0,0),(0,0,1),1.76,1.0,2,28));PL.append(prism(csg.disc_outline([(.76,0,1.12),(-.76,0,1.12)],28),.4,A(at('body.front_harness_left').x+.22,q[1],q[2]),(1,0,0),(0,0,1)))      # dark plug, the harness ends on it
        # seat of the fresh air duct on the ledge
        p=at('body.fresh_air_duct');bd(rrect(p.x-1.25,p.x+1.3,p.y-1.35,p.y+1.35,p.z-.5,p.z,.35))
        # tab for the hood release cable
        z=at('body.hood_release_cable.1').z;p=at('body.hood_release_cable_fittings.1');o=csg.cs([(60.05,32.2),(64.4,31.9),(xw(33.5)+.15,31.5),(xw(33.5)+.15,36),(64.4,35.6),(60.05,35.2)]).offset(-.9,m3.JoinType.Round,2,24).offset(.9,m3.JoinType.Round,2,24)
        o=o+csg.cs([(63.5,31.95),(xw(33.5)+.15,31.5),(xw(33.5)+.15,36),(63.5,35.5)]);bd(o.extrude(T_).translate((0,0,z-T_)));C.append(rod((p.x,p.y,z-1),(p.x,p.y,z+.4),.8,20));PL.append(rod((p.x,p.y,z-.55),(p.x,p.y,z-T_+.05),1.0,24)-rod((p.x,p.y,z-.28),(p.x,p.y,z),.74,24));C.append(rod((61.5,34.,-6.62),(62.05,36.3,-6.4),.4,12))
        for yy in(32.1,35.15):bd(M.batch_hull([rod((a,yy,b),(a,yy+.25,b),.05,6) for a,b in((62.9,z-.2),(xw(yy)+.12,z-.2),(xw(yy)+.12,z-2.4))]))
        # bracket of the brake pipe joint, standing on the shelf
        j='body.brake_pipe_front_left_fittings.1';p=A(*at(j));n=A(*axis(j));n[2]=0;n/=np.linalg.norm(n);u=np.cross(n,A(0,0,1));zf=s.on(p[0],p[1]-1)[2];h=p[2]+1.45-zf
        o=csg.cs([(-.05,-1.75),(-.05,1.75),(2.2,1.45),(h,1.3),(h,-1.3),(2.2,-1.45)]).offset(-.45,m3.JoinType.Round,2,20).offset(.45,m3.JoinType.Round,2,20).to_polygons()[0]
        q=p-n*T_;q[2]=zf;pl=prism([(a,b) for a,b in o],T_,q,n,(0,0,1));foot=prism([(-1.75,-.25),(1.75,-.25),(1.75,1.9),(1.2,2.4),(-1.2,2.4),(-1.75,1.9)],T_,A(p[0],p[1],zf-.03),(0,0,1),-u if np.cross(A(0,0,1),-u)@n<0 else u)
        fold=[M.batch_hull([rod(p-n*(a+T_)+u*w+A(0,0,b-p[2]),p-n*(a+T_)+u*(w+.22*k)+A(0,0,b-p[2]),.05,6) for a,b in((0,zf),(1.5,zf),(0,zf+5.2))]) for w,k in((-1.42,1),(1.42,-1))]
        bd(pl);bd(foot);[bd(f) for f in fold];q=p-n*(T_+1.4)
        for w in(-.8,.8):bd(spot(A(q[0],q[1],zf+T_-.03)+u*w,(0,0,1)))
    else:
        for x,yy,r in((52.4,-2.6,.42),(52.6,-9.6,.42),(56.7,5.,.55),(52.2,49.2,.5)):hole(x,yy,r)
        for p,up in(((55.2,-4.0),(1,.5,0)),((50.9,-4.2),(0,1,0)),((66.2,-9.),(1,0,0))):slot(*p,up,.85,.42)
        hole(67.4,40.5,1.05,k=24)
        # bracket of the brake pipe joint under the edge of the opening
        j='body.brake_pipe_front_right_fittings';p=A(*at(j))*A(-1,1,1);n=A(*axis(j))*A(-1,1,1);n/=np.linalg.norm(n);up=np.cross(n,A(1,0,0));up/=np.linalg.norm(up);up=up if up[2]>0 else -up
        e=np.cross(n,up);R=[]
        pl=prism(csg.cs([(-.95,-1.65),(-.95,1.65),(1.0,1.65),(1.0,-1.65)]).offset(-.3,m3.JoinType.Round,2,16).offset(.3,m3.JoinType.Round,2,16).to_polygons()[0],T_,p-n*T_,n,up);ed(pl)
        for a in(57.42,54.33):
            ye=TY+math.sqrt(RO**2-(a+.1-TX)**2);ed(M.batch_hull([rod((a,b,c),(a+.23,b,c),.06,8) for b,c in((28.98-.05,-29.2),(28.55,-27.62),(ye+1.5,-27.6),(ye+1.1,-28.35))]))
        q=A(*at('body.brake_pipe_front_right'))*A(-1,1,1);v=A(*axis('body.brake_pipe_front_right'));ed(rod(q-v*.45,q-v*.05,.3,14))
        w=[(55.99,29.6,-28.1),(56.05,32,-28.1),(55.72,34,-28.1),(55.5,35,-28.1),(55.17,36,-28.08),(54.78,37,-28.02),(54.3,38,-27.9)];C.append(pipe(w,.56,14,raw=True));C.append(oval((54.75,37.0,-27.6),(0,0,1),(-.42,1,0),1.75,.85,2.2,24))       # the pipe comes up through this slot
        for k in(1,2):thread(f'body.valve_bracket_bolts.{k}',1.5)
        # flat seat of the second foot of the A/C joint bracket
        p=A(*at('body.ac_joint_bracket.2'));bd(rrect(-p[0]-.6,-p[0]+.6,p[1]-.85,p[1]+.85,p[2]-.6,p[2],.25))
    # ---- brake hose plate and tab for the cable of the ABS sensor, under the shelf
    hp=prism(csg.cs([(54.2,36.1),(57.6,36.1),(57.6,38.9),(54.2,38.9)]).offset(-.6,m3.JoinType.Round,2,20).offset(.6,m3.JoinType.Round,2,20).to_polygons()[0],.2,(0,0,-30.5),(0,0,1),(1,0,0))
    zf=float(s.on(57.5,37.5)[2]);web=M.cube((.22,2.8,zf+30.36)).translate((57.38,36.1,-30.5));fl=M.cube((.9,2.8,.22)).translate((56.7,36.1,-27.93)) if s.L else web
    dk(cut(union([hp,web,fl]),[rod((55.6,37.5,-31),(55.6,37.5,-30),.63,20)]))
    dk(cut(union([M.cube((.2,2.6,2.3)).translate((52.5,33.0,-29.95)),M.cube((.9,2.6,.2)).translate((51.8,33.0,-27.93))]),[rod((52,34.3,-28.5),(53,34.3,-28.5),.34,16)]))
    if not s.L:p=A(*at('body.coolant_reservoir_bolts.1'))*A(sg,1,1);n=A(*axis('body.coolant_reservoir_bolts.1'))*A(sg,1,1);bd(rod(p-n*.4,p,1.15,28))      # flat seat for the reservoir's ear
    for j in(('body.fresh_air_duct_bolt','duct_bracket.bolts.1','duct_bracket.bolts.2') if s.L else('body.coolant_reservoir_bolts.1','ac_joint_bracket.bolts.1','ac_joint_bracket.bolts.2')):thread(j,1.5)
    # ---- wing bolts and holes in the ledge
    for yy in s.bolt_y():
        p=A(xw(yy)+3.1,yy,s.near(xw(yy)+3.1,yy,zl(yy))[0][2]);C.append(rod(p-A(0,0,1),p+A(0,0,.5),.42,16));dk(rod(p-A(0,0,T_+.75),p-A(0,0,T_-.05),.78,6))
        s.late=getattr(s,'late',[])+[csg.bolt(p-A(0,0,.005),(0,0,1),.56),paint(rod(p-A(0,0,1.5),p+A(0,0,.1),.36,14),'zinc')]
    for k,yy in enumerate(s.slot_y()):
        p,n=s.near(xw(yy)+3.,yy,zl(yy));C.append(oval(p,(0,0,1),(0,1,0) if k%2 else(1,0,0),.75,.45) if k%3 else rod(p-A(0,0,1),p+A(0,0,1),.5,16))
    # ---- spot welds: lower flange (seen from the wheel house), overlap of the arch panels, ledge
    for yy in np.arange(-12.4,54.6,3.9):dk(spot((46.4+T_,yy,rail(yy)[2]-3.1),(1,0,0)))
    for x in np.arange(49.8,58.6,2.9):
        dk(spot((x,-3.3,-27.87),(0,0,-1)));dk(spot((x,44.2,-27.87),(0,0,-1)))
    for yy in np.arange(-11.8,54.6,4.3):
        if all(abs(yy-b)>1.9 for b in s.bolt_y()) and not(s.L and(3<yy<8 or 12.2<yy<32.8)):bd(spot((xw(yy)+1.05,yy,zl(yy)),(0,0,1),.27))
    body=union([shell[0],*[paint(g,'body') for g in B]]);low=union([shell[1],*[paint(g,'bodydk') for g in CORE],*[paint(g,'bodydk') for g in D]])
    g=cut(union([body,low]),C);g=union([g,*s.late,*[paint(q,'bodydk') for q in E],*[paint(q,'bore') for q in PL]])
    pc=g.decompose();print('loose',[(np.round(q.bounding_box(),2).tolist()) for q in pc if .5<q.volume()<50]);print(SIDE[sg],'pieces',[round(q.volume(),2) for q in pc][:8]);g=max(pc,key=lambda q:q.volume()) if len(pc)>1 else g
    print(g.num_tri());print(SIDE[sg],g.num_tri())
    if sg<0:g=g.mirror((1,0,0))
    o=thin(make('inner_fender_'+SIDE[sg],g,'body'),TRI,KEEP);SURF.append((s.G,s.N));SURF.append((s.G-s.N*T_,-s.N));smooth(o,SURF,sg);return o
def smooth(o,surf,sg):
    """shading from the true shape of the pressing instead of from the thinned triangles"""
    m=A(sg,1,1);P=np.vstack([p.reshape(-1,3) for p,_ in surf])*m;N=np.vstack([n.reshape(-1,3) for _,n in surf])*m;t=cKDTree(P);me=o.data;k=len(me.loops)
    nl=np.zeros(k*3);me.corner_normals.foreach_get('vector',nl);nl=nl.reshape(-1,3);vi=np.zeros(k,int);me.loops.foreach_get('vertex_index',vi);co=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)[vi]
    fn=np.zeros((k,3))
    for p in me.polygons:fn[p.loop_start:p.loop_start+p.loop_total]=p.normal
    d,i=t.query(co,k=12);ok=(np.einsum('ijk,ik->ij',N[i],fn)>.75);w=ok/(d+.03)**2;n=np.einsum('ij,ijk->ik',w,N[i]);l=np.linalg.norm(n,axis=1);q=np.where(ok,d,9).min(1)
    off=np.abs(np.einsum('ij,ij->i',co-P[i[np.arange(k),np.where(ok,d,9).argmin(1)]],n/np.maximum(l,1e-9)[:,None]));use=(q<.45)&(off<.035)&(l>0)
    nl[use]=n[use]/l[use][:,None];me.normals_split_custom_set(nl.tolist());print('true shading on',int(use.sum()),'of',k)
def thin(o,n,keep=(),laps=2):
    """fewer triangles where the sheet is flat, none lost at beads and edges; even triangles in the flat areas, no edge over 2.95"""
    def turn():                                           # better diagonals where the sheet is flat
        e=[e for e in bm.edges if len(e.link_faces)==2 and e.link_faces[0].material_index==e.link_faces[1].material_index and e.calc_face_angle(9)<.03]
        bmesh.ops.beautify_fill(bm,faces=list({f for k in e for f in k.link_faces}),edges=e,method='ANGLE')
    vg=o.vertex_groups.new(name='thin') if keep else None
    for lap in range(laps):
        if vg:                                            # threaded holes stay round
            c=np.zeros(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',c);c=c.reshape(-1,3);w=np.ones(len(c),bool)
            for p,a,r,l in keep:h=(c-p)@a;w&=~((np.linalg.norm(c-p-h[:,None]*a,axis=1)<r)&(h<.1)&(h>-l))
            vg.remove(range(len(c)));vg.add(np.nonzero(w)[0].tolist(),1.,'REPLACE')
        me=o.data;k=len(me.polygons);d=o.modifiers.new('d','DECIMATE');d.ratio=min(1,n/k);d.vertex_group=vg.name if vg else ''
        dg=bpy.context.evaluated_depsgraph_get();new=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=new
        bm=bmesh.new();bm.from_mesh(new);bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
        for q in range(30):
            if q<6:turn()
            big=sorted((e for e in bm.edges if e.calc_length()>2.95),key=lambda e:-e.calc_length());used=set()
            if not big:break
            for e in big:
                if any(f in used for f in e.link_faces):continue
                fs=list(e.link_faces);op=[next(v for v in f.verts if v not in e.verts) for f in fs]
                if any(max(k.calc_length() for k in f.edges)>e.calc_length()+1e-6 for f in fs):continue
                _,v=bmesh.utils.edge_split(e,e.verts[0],.5)
                for f,w in zip(fs,op):m,_=bmesh.utils.face_split(f,v,w);used|={f,m}
        bm.to_mesh(new);bm.free();print('lap',lap,k,len(new.polygons))
    o.vertex_groups.clear()
    new.polygons.foreach_set('use_smooth',[True]*len(new.polygons));new.set_sharp_from_angle(angle=math.radians(36));return o
def lines(P,tol,ax,mx=2.7):
    """which rows (or columns) of a grid are needed: the rest lies within tol of the straight way between them"""
    P=np.moveaxis(P,ax,0);o=[0];i=0
    while i<len(P)-1:
        j=i+1
        while j+1<len(P):
            a,b=P[i],P[j+1];d=b-a;l=np.linalg.norm(d,axis=1);w=P[i+1:j+1]-a;t=np.clip((w*d).sum(2)/np.maximum(l*l,1e-12),0,1);e=np.linalg.norm(w-t[...,None]*d,axis=2).max()
            if e>tol or l.max()>mx:break
            j+=1
        o.append(j);i=j
    return np.array(o)
def fewer(a,b,tol):
    """two equal grids without the lines nobody needs"""
    r=lines(a,tol,0);c=lines(a,tol,1);return a[r][:,c],b[r][:,c]
def plate(o,y0,y1):
    """flat plate with outline o (x, z) between y0 and y1"""
    return csg.cs([(a,-b) for a,b in o]).extrude(y1-y0).rotate((-90,0,0)).translate((0,y0,0))
def rrect(x0,x1,y0,y1,z0,z1,r):
    o=csg.cs([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]).offset(-r,m3.JoinType.Round,2,20).offset(r,m3.JoinType.Round,2,20);i=o.offset(-.1,m3.JoinType.Round,2,20);return M.batch_hull([o.extrude(z1-z0-.1).translate((0,0,z0)),i.extrude(z1-z0).translate((0,0,z0))])
if __name__=='__main__':save('inner_fenders',[build(1),build(-1)])
