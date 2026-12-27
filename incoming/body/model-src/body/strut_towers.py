"""Strut towers, the shock absorbers' upper ends in them, and the black brackets that carry the strut bar.
Everything is built in the driver's-side frame (inboard = smaller x) and mirrored for the passenger's side; the two sides differ where the neighbours do."""
from start import *
from csg import hull,thread
AX,AY,TOP=TOWER['x'],TOWER['y'],TOWER['top']
FT=5.404                                 # the strut bar's feet lie flat on the brackets at z -5.4; a hair (.04 mm) below, so that the faces do not coincide
def mir(g,s):return g if s>0 else g.mirror((1,0,0))
# ---------------------------------------------------------------- tower
def ray_poly(P,a):
    """distance from the axis along angle a to an open polyline, or a large number"""
    d=np.array([math.cos(a),math.sin(a)]);b=99.
    for p,q in zip(P[:-1],P[1:]):
        p=np.array(p,float);e=np.array(q,float)-p;D=d[0]*-e[1]+e[0]*d[1]
        if abs(D)<1e-9:continue
        t=(p[0]*-e[1]+e[0]*p[1])/D;u=(d[0]*p[1]-d[1]*p[0])/D
        if t>0 and -1e-9<=u<=1+1e-9:b=min(b,t)
    return b
def smooth(x):x=min(1,max(0,x));return x*x*(3-2*x)
XM=59.75                                 # passenger's side: the wall is pressed flat here, so that the vacuum valves beside it can be seen and reached
def smin(a,b,k=.9):h=max(k-abs(a-b),0)/k;return min(a,b)-h*h*k/4      # minimum with a rounded bend
def leg_lim(a,z):
    """passenger's side: free distance from the axis along angle a at height z in front of the valve bracket's foot and leg (the leg leans to the rear as it rises)"""
    x0,x1=58.93-AX,66-AX;y0=(15.7 if z<-27 else 12.5)-AY;y1=max(19.12,19.44+.36*(z+26))-AY;b=99.
    for k in range(-4,5):
        q=a+math.radians(k*.7);c,d=math.cos(q),math.sin(q)
        if c<=.05 or d>=-.01:continue
        t0,t1=max(x0/c,y1/d),min(x1/c,y0/d)
        if t0<t1:b=min(b,t0)
    return b
def tower(s):
    n=66;A=np.arange(n)*2*math.pi/n;T=.25;ro,rf=TOWER['r_top'],11.3
    # outer face: radius, height
    out=[(4.4,TOP-.55),(4.4,TOP-.2),(4.45,TOP-.05),(4.6,TOP),(5.4,TOP),(6.65,TOP),(6.95,TOP-.05),(7.2,TOP-.2),(7.4,TOP-.45),(7.5,TOP-.8),(7.56,TOP-1.5),(7.62,TOP-2.3),(7.7,TOP-3.2),(7.8,TOP-4.1),(7.95,TOP-4.7),(8.3,TOP-5.15),(8.75,TOP-5.4),(9.0,TOP-5.75),(9.12,TOP-6.5),(9.2,TOP-7.6),(9.3,TOP-8.9),(9.42,TOP-9.8),(9.62,TOP-10.35),(9.95,TOP-10.67),(10.4,TOP-10.75),(rf,TOP-10.75)]
    assert abs(TOP-11-TOWER['foot'])<1e-6
    if s>0:lim=np.full(n,99.)
    else:                                # flat for the oil separator, and flat on the outboard side
        P=[(-9.5,-2.9),(-5.3,-2.75),(-4.2,-1.0),(-4.2,9.5),(-1,14)];lim=np.array([ray_poly(P,a) for a in A]);lim=np.minimum(lim,12)
        m=np.array([min(lim[(i+k)%n] for k in range(-1,2)) for i in range(n)]);w=np.exp(-(np.arange(-4,5)/1.7)**2);w/=w.sum()
        lim=np.array([sum(w[k+4]*m[(i+k)%n] for k in range(-4,5)) for i in range(n)])
    grid=np.zeros((n,len(out),3))
    for i,a in enumerate(A):
        d=math.degrees((a+math.pi)%(2*math.pi)-math.pi)      # 0 outboard, 90 rear, -90 front
        wide=math.exp(-((d+38)/52)**2)*(1 if s>0 else .25)   # the foot runs out forward and outboard
        for j,(r,z) in enumerate(out):
            if r>2.95:
                L=lim[i];fl=min(L,(XM-AX)/math.cos(a)) if s<0 and math.cos(a)>.3 else L;ll=leg_lim(a,z) if s<0 else 99
                if j<=9:
                    dl=min(0,min(fl,ll)-7.5);r=r+dl*smooth((r-2.92)/(6.65-2.92)) if r<6.65 else r+dl
                else:
                    if 10<=j<=18:
                        r+=wide*(.0 if j<12 else .25 if j==12 else .55 if j==13 else .75 if j<18 else .5)
                        z+=wide*(1.9*math.exp(-((j-15.5)/2.6)**2))           # the step climbs there
                        rib=sum(math.exp(-((d-c+180)%360-180)**2/(2*3.4**2)) for c in RIB[s])
                        r+=.32*rib*smooth(min(j-9.5,18-j)/1.5)
                    if j>22 and s>0:r-=min(.8,max(0,r-10.35))*smooth((38-abs(d))/16)   # the wall under the wing starts here
                    if j<23:
                        lo=smooth((-23.55-z)/2.3);r=min(r,L+(9.42-L)*lo if L<9.42 else 99)
                r=min(r,ll+(j-22)*.012) if j>22 else smin(r,ll,.9 if j>9 else .01)
                if s<0 and j<23 and math.cos(a)>.3:r=smin(r,(XM-AX+.4*smooth((-26.1-z)/.6))/math.cos(a),.7 if j>9 else .01)
            if s>0 and j>20 and abs(d)<60:r=min(r,(63.3+.028*(j-21)-AX)/math.cos(a))     # the shelf bends up into the wall under the wing from |x| 63.4
            xm=46.95 if j>=23 else 46.1+1.2*smooth((-19.5-z)/5)          # stays beside the frame rail
            x_=AX+r*math.cos(a);grid[i,j]=(x_ if x_>xm else xm-(xm-x_)*.02,AY+r*math.sin(a),z)
    u=np.roll(grid,-1,0)-np.roll(grid,1,0);w=np.gradient(grid,axis=1);nm=np.cross(u,w);nm/=np.linalg.norm(nm,axis=2,keepdims=True)
    if nm[0,5,2]>0:nm=-nm
    keep=[0,2,5,7,10,14,16,18,21,22,23,25];off=grid+nm*T
    # beside the valve bracket's foot and where the driver's-side shelf ends there is no flange: the wall itself stands on the shelf
    for i,a in enumerate(A):
        if (leg_lim(a,TOWER['foot'])<10.3 if s<0 else math.cos(a)*10.3>9.42):off[i,20:]=grid[i,20:]-T*np.array([math.cos(a),math.sin(a),0])
    inn=off[:,keep];inn[:,-1:,2]=TOWER['foot'];inn[:,0]=grid[:,0]+np.stack([T*np.cos(A),T*np.sin(A),0*A],1)
    ring=np.concatenate([grid,inn[:,::-1]],1);k=ring.shape[1];v=ring.reshape(-1,3);f=[]
    for i in range(n):
        for j in range(k):
            a,b,c,d=i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k;f+=[(a,b,c),(a,c,d)]
    f=np.array(f)
    if (np.cross(v[f[:,1]],v[f[:,2]])*v[f[:,0]]).sum()<0:f=f[:,::-1]
    g=M(m3.Mesh64(v,f.astype('uint64')));assert not g.is_empty(),g.status();g=g.simplify(.015)
    adds=[];cuts=[]
    for x,y in STRUT_STUDS:cuts.append(rod((AX+x,AY+y,TOP-1),(AX+x,AY+y,TOP+1),.58,20))
    zf=TOWER['foot']+.25;hit=[]
    for q in range(20):                                     # spot welds round the flange
        a=(q+.5)*2*math.pi/20;x,y=AX+10.7*math.cos(a),AY+10.7*math.sin(a)
        if x<48 or s>0 and x>62.9:continue
        if s<0 and leg_lim(a,zf)<11.3:continue
        adds.append(rod((x,y,zf-.1),(x,y,zf+.04),.32,12,.24))
    for c,z in PLUG[s]:                                     # pressed holes with a rubber plug
        a=math.radians(c);i=int(round(a/(2*math.pi)*n))%n;j=int(np.argmin(abs(grid[i,:,2]-z)+(np.arange(len(out))<9)*9));p=grid[i,j];nn=-nm[i,j]
        if s<0:p=p-nn*.13                                   # sits a little deeper, inside the free width
        adds+=[rev([(0,-.35),(.78,-.35),(.78,.0),(1.0,.0),(1.02,.1),(.9,.2),(.62,.22),(.5,.12),(0,.12)],p,nn,20)];hit.append(len(adds)-1)
    for h in hit:adds[h]=paint(adds[h],'rubber')
    return cut(union([g]+adds),cuts)
RIB={1:(-88,-112,118,150),-1:(-92,-112,75,20)};PLUG={1:((-82,-18.2),(65,-24.6)),-1:((40,-19.0),(-12,-24.4))}
# ---------------------------------------------------------------- upper end of the shock absorber: one solid, seen from above and from the wheel
def strut_top():
    c=lambda z:(AX,AY,z);up=(0,0,1);R=lambda pr,m=None,n=30:(lambda g:paint(g,m) if m else g)(rev(pr,c(0),up,n));g=[]
    zt=TOP-.25
    # pressed mount: flat ears for the studs, deep cup, flared into the upper spring seat; clear of the brake line that ends beside it
    ear=lambda z0,z1,q:hull(*[rod((AX+x,AY+y,z0),(AX+x,AY+y,z1),1.0-q,16) for x,y in STRUT_STUDS],rod(c(z0),c(z1),3.05-q,30))
    g.append(union([ear(zt-.36,zt-.12,0),ear(zt-.12,zt-.06,.08)]))
    g.append(R([(2.6,zt-.02),(3.05,zt-.02),(3.2,zt-.1),(3.55,zt-.3),(3.6,-17.5),(3.6,-20.6),(3.72,-20.85),(3.72,-21.35),(3.6,-21.6),(3.6,-27.2),(3.66,-28.6),(3.8,-29.45),(4.1,-29.85),(4.85,-29.98),(5.1,-30.1),(5.18,-30.35),(5.1,-30.62),(4.95,-30.6),(4.85,-30.36),(4.0,-30.28),(3.45,-29.9),(3.3,-29),(3.25,-20),(2.6,-20)]))
    for x,y in STRUT_STUDS:g+=[thread((AX+x,AY+y,zt-.3),(AX+x,AY+y,-14.55),.46,.32,n=8),paint(rod((AX+x,AY+y,zt-.7),(AX+x,AY+y,zt-.3),.72,16),'steel')]
    # bushing through the hole in the tower, dished washer, nut, rod
    g.append(R([(0,-19.8),(2.9,-19.8),(2.9,zt-.56),(2.59,zt-.38),(2.59,TOP+.08),(2.95,TOP+.1),(3.05,TOP+.4),(2.95,TOP+.68),(2.6,TOP+.8),(0,TOP+.8)],'rubber',40))
    g.append(R([(0,TOP+.7),(2.45,TOP+.7),(2.86,TOP+.86),(3.0,TOP+1.02),(2.9,TOP+1.12),(2.4,TOP+.94),(1.55,TOP+.92),(1.4,TOP+1.02),(0,TOP+1.02)],'brass',32))
    g.append(paint(union([rod(c(TOP+.95),c(TOP+1.13),1.12,24),rod(c(TOP+1.08),c(TOP+1.78),.95,6),rod(c(TOP+1.78),c(TOP+1.88),.95,6,.76)]),'zinc'))
    g+=[thread(c(TOP+1.8),c(-14.25),.5,.2,n=12),paint(rod(c(-14.3),c(-14.05),.4,16),'castiron'),paint(rod(c(-14.05),c(-14.0),.4,16,.34),'castiron')]
    # rod, bump rubber and dust boot down to the damper body
    g.append(paint(rod(c(-41),c(-19),.62,16),'steel'));b=[(0,-29.2),(2.75,-29.2),(3.4,-29.6),(3.4,-30.1),(2.6,-30.35)];z=-30.5
    while z>-38.2:b+=[(2.12,z),(2.62,z-.64)];z-=1.28
    b+=[(2.2,z),(2.75,z-.15),(2.78,z-.9),(0,z-.9)];g.append(R(b[::-1],'rubber',20));zb=z-.9
    g.append(R([(0,zb+.3),(2.5,zb+.3),(2.55,-41.9),(2.75,-42.05),(4.75,-42.15),(5.05,-41.85),(5.2,-41.8),(5.28,-42.0),(5.05,-42.5),(3.4,-43.0),(2.9,-43.7),(2.85,-44.0),(2.55,-44.0),(0,-44.0)],'metalblk',30))
    g.append(R([(0,-43),(2.55,-43),(2.55,-47.6),(2.35,-47.95),(0,-48)],'castdk',30))
    g.append(paint(rev([(2.4,-44.3),(2.72,-44.2),(2.72,-44.02),(2.4,-43.9)],c(0),up,32),'weld'))
    # coil spring: closed end coils on both seats
    wr=.56;z0,z1=-30.36-wr+.12,-42.12+wr-.1;N=3.6;q=[]
    for k in range(int(N*20)+1):
        t=k/20;h=min(t,N-t);e=.34;f=lambda x:0 if x<=0 else x*x/(2*e) if x<e else x-e/2
        u=f(t-.45)/(f(t-.45)+f(N-t-.45)) if .45<t<N-.45 else float(t>1);a=2*math.pi*t+.6;q.append((AX+4.25*math.cos(a),AY+4.25*math.sin(a),z0+(z1-z0)*u))
    g.append(paint(pipe(q,wr,8,raw=True),'metalblk'))
    return union(g).simplify(.03)
# ---------------------------------------------------------------- brackets
def foot(cx,l,m):return cx+.497*l+.868*m,24.4-.868*l+.497*m         # plan position in the frame of the bar's foot
def box(L,r):
    """rounded box through levels of corner points"""
    b=[[ball((x,y,z),r,16) for x,y in P] for z,P in L]
    return union([hull(*a,*c) for a,c in zip(b,b[1:])]) if len(b)>2 else hull(*b[0],*b[1])
class Shell:
    """folded sheet box of thickness t with bends of radius R; beads are pressed outwards"""
    def __init__(s,L,R=.7,t=.3):s.L,s.R,s.t=L,R,t;s.out=box(L,R);s.inn=box(L,R-t);s.add=[];s.cut=[]
    def bead(s,reg,h=.28):
        s.add.append(box(s.L,s.R+h)^reg(0));s.cut.append(box(s.L,s.R-s.t+h)^reg(.24))
    def solid(s,adds=(),cuts=()):
        return cut(union([cut(union([s.out]+s.add),[s.inn]+s.cut)]+list(adds)),cuts)
def upright(pts,d,p0,L):
    """prism along the horizontal direction d from p0; pts (across, z)"""
    d=np.array([d[0],d[1],0.]);d/=np.linalg.norm(d);return prism([(z,a) for a,z in pts],L,(p0[0],p0[1],0),d,(0,0,1))
def pill(x0,x1,z0,z1,q=0):
    r=(x1-x0)/2-q;c=(x0+x1)/2;h=(x1-x0)/2;return [(c+r*math.cos(a),z1-h+r*math.sin(a)) for a in np.linspace(0,math.pi,11)]+[(c-r*math.cos(a),z0+h-r*math.sin(a)) for a in np.linspace(0,math.pi,11)]
def slot(x0,x1,z0,z1,q=0):
    """standing round-ended outline, shrunk by q"""
    r=(x1-x0)/2-q;c=(x0+x1)/2;return [(c+r*math.cos(a),z1-(x1-x0)/2+r*math.sin(a)) for a in np.linspace(0,math.pi,13)]+[(c-r,z0+q),(c+r,z0+q)]
def hit(g,o,d):
    """first point of the solid g on the ray from o along d"""
    m=g.to_mesh();v=np.array(m.vert_properties)[:,:3].astype(float);a,b,c=(v[np.array(m.tri_verts)[:,k]] for k in range(3));e,f=b-a,c-a;h=np.cross(d,f);D=(e*h).sum(1);D[abs(D)<1e-12]=1e-12
    u=((o-a)*h).sum(1)/D;q=np.cross(o-a,e);w=(q@d)/D;t=(f*q).sum(1)/D;k=(u>=-1e-6)&(w>=-1e-6)&(u+w<=1+1e-6)&(t>0);return o+d*t[k].min()
def front_lap(s_out,L,R,A,B,z0,back=.55):
    """the top plate laps over the front wall and is welded along its edge"""
    d=np.array([B[0]-A[0],B[1]-A[1],0]);ln=np.linalg.norm(d);d/=ln;nf=np.array([d[1],-d[0],0])
    reg=prism([(-back,-.1),(2,-.1),(2,ln+.1),(-back,ln+.1)],-FT-z0,(A[0],A[1],z0),(0,0,1),nf)
    lap=box(L,R+.2)^reg;w=[];k=int(ln/.25);z=np.array([0,0,z0-.04])
    for i in range(k+1):
        q=i/k*(ln+.3)-.15;p=hit(s_out,np.array([A[0],A[1],0])+d*q+nf*3+z,-nf);w.append(paint(ball(p+nf*.03,.25+.02*math.sin(i*2.3),8),'castdk' if .3<i/k<.7 else 'metalblk'))
    return lap,w
def studholes():return [rod((AX+x,AY+y,TOP-.5),(AX+x,AY+y,TOP+.8),.58,20) for x,y in STRUT_STUDS]
def weldnut(x,y,t=.3):
    z=-FT-t;return [rod((x,y,z+.05),(x,y,z-.2),.98,20),rod((x,y,z-.1),(x,y,z-.62),.84,6)],rod((x,y,-FT+.3),(x,y,z-.8),.5,18),thread((x,y,-FT-.12),(x,y,z-.95),.52,.3,n=10)
def finish(g,nuts):
    g=cut(union([g]+[n for q in nuts for n in q[0]]),[q[1] for q in nuts]);return union([g]+[q[2] for q in nuts]).simplify(.01)
def mount_room():
    """air over the rubber mount of the shock absorber, which stands in the tower's hole"""
    return rev([(0,-17),(4.25,-17),(4.25,-16.1),(4.0,-15.7),(3.5,-15.1),(3.0,-14.5),(2.45,-13.6),(1.25,-13.2),(1.25,-12.2),(0,-12.2)],(AX,AY,0),(0,0,1),32)
def bracket_left():
    cx=47.8;R=.7;A,B,C,D=[foot(cx,l,m) for l,m in((6.3,-2.4),(6.3,3.1),(-5.6,3.1),(-5.6,-2.4))]
    bot=[(48.8,20.2),(49.6,19.2),(57.0,19.3),(59.5,22),(59.9,27),(59,29.5),(50,30),(48.2,28.5)];L=[(TOP+R,bot),(-FT-R,[A,B,C,D])];s=Shell(L)
    s.bead(lambda q:upright(pill(-1.1,1.1,-14.4,-7.8,q),(-1,0),(50.5,23.0),12));s.bead(lambda q:upright(pill(-1.1,1.1,-14.4,-7.8,q),(-1,0),(50.5,26.6),12))
    s.bead(lambda q:upright(slot(-2.75,2.75,-15.0,-8.0,q),(.1,-1),(52.7,21.6),9),.25)                                             # pressed panel with an access hole for the strut's nut
    c=[(rod((AX,AY,TOP-.5),(AX,AY,TOP+.8),3.4,40)),upright(slot(-1.7,1.7,-14.5,-11.3),(.1,-1),(52.7,21.8),9),
       rod((52.0,27,-11.6),(52.2,34,-11.6),1.7,28)]
    c.append(hull(*[ball((x+dx,y+dy,z),.4,10) for x,y,z in((52.4,21.7,-6.6),(48.0,29.6,-6.6),(57.4,20.6,-15.3),(59.0,22.5,-15.3),(59.3,26.8,-15.3),(58.4,28.9,-15.3)) for dx,dy in((0,0),(6,1.6))]))
    lap,w=front_lap(s.out,L,R,A,B,-7.1)
    return finish(cut(s.solid([lap]+w),c+studholes()+[mount_room()]),[weldnut(49.2,21.6),weldnut(46.0,28.2)])
def bracket_right():
    """narrow under the bar's foot, a sloping front welded on below it; the engine side steps back over the oil separator"""
    cx=47.2;R=.7;F=lambda l,m:foot(cx,l,m)
    Fi,Fo=(47.15,21.2),(51.4,18.0);zw=-8.4
    bot=[(50.45,19.9),(51.0,19.0),(56.2,19.7),(58.0,21.6),(58.0,24.6),(57,25.4),(50.5,25.4)]
    mid=[(50.5,20.4),(51.7,18.7),(53.4,19.0),(53.95,20.0),(53.95,24.6),(53.0,25.5),(50.5,25.4)]
    L=[(TOP+R,bot),(-9.9,mid),(zw,[Fi,Fo,(52.9,19.2),(52.4,24.6),(50.6,26.2),(48.6,25.8)]),(-FT-R,[F(3.0,-1.95),F(4.5,-1.5),F(4.5,1.7),F(-2.4,1.95),F(-2.0,-.9)])]
    s=Shell(L);s.bead(lambda q:upright(slot(-1.9,1.9,-15.1,-10.4,q),(.12,-1),(53.4,21.6),9),.22)
    c=[rod((AX,AY,TOP-.5),(AX,AY,TOP+3.3),3.4,40),upright(slot(-1.15,1.15,-14.5,-11.6),(.12,-1),(53.4,21.8),9)]
    c.append(hull(*[ball((x+dx,y+dy,z),.35,10) for x,y,z in((52.9,21.6,-9.0),(51.6,25.4,-8.0),(56.4,21.0,-15.3),(57.4,22.0,-15.3),(57.4,25.6,-15.3)) for dx,dy in((0,0),(6,1.0))]))
    c.append(hull(*[ball((x,25.7+dy,z),.5,12) for x,z in((52.2,-15.35),(60.0,-15.35),(50.6,-7.6),(60,-7.6)) for dy in(-.8,5)]))                                 # arch over the shock absorber's nut, open to the rear
    x,y=AX+STRUT_STUDS[0][0],AY+STRUT_STUDS[0][1]
    c.append(prism([(z,a) for a,z in slot(-1.45,1.45,TOP+.31,-13.9)],4,(x+1.7,y,0),(-1,0,0),(0,0,1)))                 # arch in the engine-side wall for the front nut
    # base: tongue under the front nut, tab to the rear for the second nut, with an upturned edge
    ci=lambda q,z0,z1,r:rod((q[0],q[1],z0),(q[0],q[1],z1),r,24)
    base=union([hull(ci((51.0,24),TOP,TOP+.3,1.0),ci((52.0,28.8),TOP,TOP+.3,1.0),ci((57.9,28.3),TOP,TOP+.3,1.4),ci((57.8,23.6),TOP,TOP+.3,.8)),hull(ci((x,y),TOP,TOP+.3,1.25),ci((x+2,y),TOP,TOP+.3,1.25))])
    lip=hull(ci((52.2,29.62),TOP+.02,TOP+1.1,.15),ci((56.2,29.55),TOP+.02,TOP+1.1,.15))
    # top plate: a little larger than the bar's foot, flat up to its edge
    P=[F(l,m) for l,m in((4.0,-1.5),(4.0,1.5),(3.4,2.15),(-4.0,2.15),(-4.9,1.2),(-4.9,-1.2),(-4.0,-2.15),(2.6,-2.15))];pl=lambda q,z0,z1:hull(*[ci(p,z0,z1,q) for p in P])
    top=union([pl(.68,-FT-.22,-FT-.06),hull(pl(.68,-FT-.07,-FT-.06),pl(.62,-FT-.01,-FT)),hull(pl(.6,-FT-.3,-FT-.29),pl(.68,-FT-.23,-FT-.2))])
    edge=hull(*[ci(F(l,2.62),z,z+.02,.15) for l in(2.4,-3.6) for z in(-6.35,-5.62)])
    lap,w=front_lap(s.out,L,R,Fi,Fo,-8.6,3.2)
    return finish(cut(s.solid([lap,base,lip,top,edge]+w),c+studholes()+[mount_room()]),[weldnut(48.6,21.6),weldnut(47.6,27.6)])
def nuts():
    g=[]
    for s in(1,-1):
        for x,y in STRUT_STUDS:
            p=np.array([AX+x,AY+y,TOP+.3]);q=lambda h:p+np.array([0,0,h]);h=union([rod(q(0),q(.16),1.08,24),rod(q(.15),q(.26),1.0,24,.9),rod(q(.2),q(.95),.81,6),rod(q(.95),q(1.05),.81,6,.66)])
            g.append(mir(paint(cut(h,[rod(q(-.2),q(1.3),.53,18)]),'zinc'),s))
    return union(g)
if __name__=='__main__':
    O=[]
    for s in(1,-1):
        S=SIDE[s];O+=[make('strut_tower_'+S,mir(tower(s),s),'body'),make('strut_bracket_'+S,mir(bracket_left() if s>0 else bracket_right(),s),'metalblk')]
    save('strut_towers',O);print('TOTAL',sum(len(o.data.polygons) for o in O))
