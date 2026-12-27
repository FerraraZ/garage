import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('headlamps')
# Both lamps are made as the driver's one (x+); the passenger's one is mirrored at the end. a = outboard along the lamp, b = forward out of the lamp, z = up
TH=.55;E=np.array([math.cos(TH),math.sin(TH),0]);F=np.array([math.sin(TH),-math.cos(TH),0]);UP=np.array([0,0,1.]);MX=np.array([-1,1,1.])
P=lambda a,b,z:E*a+F*b+UP*z
N=66
def closed(ps,n):
    """smooth closed curve, n points evenly along it"""
    p=np.array(ps,float);q=np.r_[p[-2:],p,p[:3]];o=[]
    for i in range(2,len(p)+2):
        a,b,c,d=q[i-1:i+3]
        for t in np.arange(24)/24:o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.array(o+[o[0]]);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];s=np.arange(n)/n*l[-1];return np.c_[np.interp(s,l,o[:,0]),np.interp(s,l,o[:,1])]
OUT=closed([(5.2,-18.0),(6.7,-15.6),(10.5,-13.8),(17,-12.2),(25,-11.0),(33,-10.6),(40,-11.3),(46,-13.3),(49.9,-16.4),(51,-19.4),(49,-22.4),(44,-24.8),(37,-26.2),(30,-26.4),(23,-26.0),(16,-24.8),(10,-22.6),(6.5,-20.6)],N)
t_=np.roll(OUT,-1,0)-np.roll(OUT,1,0);t_/=np.linalg.norm(t_,axis=1)[:,None];INN=np.c_[t_[:,1],-t_[:,0]]                                   # inward normal of the outline
CEN=np.array([29,-18.7])
def S(a,z):
    """seam between housing and lens: leans back at the top, sweeps back at both ends"""
    a=np.asarray(a,float);return 63.35+.27*(-13.6-np.asarray(z,float))-.008*np.maximum(0,a-28)**2-.0042*np.maximum(0,28-a)**2
def lay(q,w):q=np.atleast_2d(q);b=S(q[:,0],q[:,1])+w;return E*q[:,:1]+F*b[:,None]+UP*q[:,1:]
ring=lambda i,w,k=1:lay(CEN+(OUT+INN*i-CEN)*k,w)
def sweep(prof,mat):
    """closed profile (inset, height over the seam) carried round the whole outline"""
    R=np.array([ring(i,w) for i,w in prof]);K=len(prof);v=R.reshape(-1,3);f=[]
    for i in range(K):
        for j in range(N):
            a,b=i*N+j,i*N+(j+1)%N;c,d=(i+1)%K*N+j,(i+1)%K*N+(j+1)%N;f+=[(a,b,d),(a,d,c)]
    f=np.array(f)
    if (np.cross(v[f[:,1]],v[f[:,2]])*v[f[:,0]]).sum()<0:f=f[:,::-1]
    g=M(csg.m.Mesh64(v,f.astype('uint64')));assert not g.is_empty(),g.status();return paint(g,mat)
def along(i0,i1,prof,mat):
    """the same for a part of the outline only"""
    j=np.arange(i0,i1+1)%N;R=np.array([ring(i,w)[j] for i,w in prof]);return paint(loft(R.transpose(1,0,2)),mat)
idx=lambda a,top=True:int(min((k for k in range(N) if (OUT[k,1]>-18.5)==top),key=lambda k:abs(OUT[k,0]-a)))
def box(a,b,z,mat=None,bev=.12):
    """box in lamp axes, each a (from, to)"""
    c=[((a[0],z[0])),(a[1],z[0]),(a[1],z[1]),(a[0],z[1])];g=prism(c,b[1]-b[0],P(0,b[0],0),F,E,0) if not bev else None
    if g is None:
        i=[(a[0]+bev,a[1]-bev,z[0]+bev,z[1]-bev,b[0],b[1]),(a[0],a[1],z[0]+bev,z[1]-bev,b[0]+bev,b[1]-bev),(a[0]+bev,a[1]-bev,z[0],z[1],b[0]+bev,b[1]-bev)]
        g=M.hull_points(np.array([P(x,y,w) for x0,x1,z0,z1,b0,b1 in i for x in(x0,x1) for y in(b0,b1) for w in(z0,z1)]))
    return paint(g,mat) if mat else g
# ---- free space the car leaves: front corner panel, bumper support, front crossmember (with air round them)
KEEP=[M.extrude(cs([(36.9,-32.6),(44,-31.5),(50,-26),(58,-17),(66,-10),(80,-2),(90,-4),(86,-14),(70,-26),(56,-38),(46,-42.4),(36.9,-42.6)]).offset(.35,csg.m.JoinType.Round,2,0),3.42).translate((0,0,-16.47)),
      M.cube((40,4.7,7.7)).translate((6.35,-45.75,-25.85)),M.cube((40,10.4,4.8)).translate((-.6,-42.6,-20.2))]
LOW=(63.3,-20.6);HIGH=(52.4,-20.3);TURN=(41.5,-17.9)                                                                                         # middles (x, z) of the three reflectors; they look straight ahead
C_LOW=(64.0,-21.5);C_HIGH=(52.3,-21.0)                                                                                                       # and of the covers behind them
MID=at('body.headlamps.2')*[1,1,0]+[0,0,-16.2];INNER=at('body.headlamps.4');OUTER=at('body.headlamps.6')                                       # three mounting tabs
def tube_y(c,prof,mat=None,n=48):
    """turned round the axis straight ahead: (radius, y)"""
    g=rev([(r,-y) for r,y in prof],(c[0],0,c[1]),(0,-1,0),n);return paint(g,mat) if mat else g
def cover(c,y,r,mat='plastic'):
    """twist-on cap with collar, grip lugs and a rubber boot"""
    g=[tube_y(c,[(0,y-3),(r+.12,y-3),(r+.12,y-.35),(r+.3,y-.25),(r+.3,y+.3),(r-.1,y+.45),(r-.2,y+1.35),(r-.55,y+1.7),(0,y+1.72)],mat,40)]
    for k in range(6):
        t=k*math.pi/3+.3;d=np.array([math.cos(t),0,math.sin(t)]);q=np.array([c[0],0,c[1]])+d*(r-.2);g.append(M.hull_points(np.array([q+d*u+np.cross(d,(0,1,0))*s+[0,h,0] for u,h,s_ in((-.4,y+1.5,.34),(-.1,y+1.5,.34),(.4,y+.55,.4),(.4,y+.35,.46),(-.4,y+.35,.46)) for s in(-s_,s_)])))
    for k in range(8):
        t=k*math.pi/4;d=np.array([math.cos(t),0,math.sin(t)]);q=np.array([c[0],y,c[1]])+d*(r+.28);g.append(Y(y-.2,y+.28,q[0],q[2],.16,6))
    g.append(tube_y(c,[(0,y+1),(r-1.5,y+1),(r-1.6,y+2.05),(r-2.1,y+1.9),(r-2.3,y+2.2),(0,y+2.2)],'rubbersh',26));return g
def housing(sock):
    base=[]
    # shell: from the seam back between the panel and the wheel-house, two round towers
    def sec(b,k):q=np.c_[33+(OUT[:,0]-29)*.62*k,-21.75+(OUT[:,1]+18.5)*.63*k];c=S(OUT[:,0],OUT[:,1])-2.0-(61-b)*.55;b=-1.1*np.log(np.exp(-b/1.1)+np.exp(-c/1.1));return E*q[:,:1]+F*b[:,None]+UP*q[:,1:]
    base.append(loft([q[::2] for q in(ring(2.2,-.45,.2),ring(2.2,-.45,.45),ring(2.2,-.45,.72),ring(.35,-.3),ring(.45,-1.7),sec(61.0,1),sec(58.6,.985),sec(56.4,.955),sec(55.7,.93),sec(55.35,.88))]))
    base+=[Y(-37,-27.4,*C_LOW,4.35,40),Y(-41,-32.2,*C_HIGH,3.95,40)]
    for y in(-30.6,):base.append(tube_y(C_LOW,[(4,y-.15),(4.6,y-.1),(4.6,y+.1),(4,y+.15)],None,40))
    base.append(tube_y(C_HIGH,[(3.6,-34.15),(4.2,-34.1),(4.2,-33.9),(3.6,-33.85)],None,40))
    # stiffening ribs on the back
    big=loft([q[::2] for q in(sec(63.5,1.06),sec(58.6,1.03),sec(56.4,1.01),sec(55.2,.985),sec(54.85,.94))])
    for a in(20.4,24.5,31.6,34.4):base.append(box((a-.14,a+.14),(54,59.6),(-28,-15),None,.05)^big)
    for z in(-24.6,-18.8):base.append(box((10,40),(54,59.6),(z-.13,z+.13),None,.05)^big)
    front_=loft([ring(.5,-9),ring(.5,-.5),ring(2.2,-.5),ring(2.2,-.5,.8),ring(2.2,-.5,.6),ring(2.2,-.5,.4),ring(2.2,-.5,.2)])
    base.append(union([tube_y(LOW,[(0,-45),(5.5,-45),(5.5,-32.4),(4.4,-30.6),(0,-30.2)],None,32),tube_y(HIGH,[(0,-50),(5.0,-50),(5.0,-40),(3.6,-37.6),(0,-37)],None,32),tube_y(TURN,[(0,-55),(3.4,-55),(3.4,-46.6),(2.6,-45.8),(0,-45.8)],None,28)])^front_)
    ahead=loft([ring(2.2,-.4,.2),ring(2.2,-.4,.45),ring(2.2,-.4,.72),ring(2.2,-.4),ring(.25,-.4),ring(.25,9)])
    g=cut(union(base),KEEP+[ahead])
    # frame of the reflectors, dark like on this model
    bez=paint(loft([ring(.2,-.9),ring(.2,.35),ring(.75,.45),ring(1.3,-.05),ring(2.2,-.25),ring(2.2,-.25,.72),ring(2.2,-.25,.45),ring(2.2,-.25,.2)]),'grey');g=union([g,bez])
    # chrome reflectors: rims, then the bowls cut out of the whole
    par=lambda y0,y1,r,k=5:[(0,y0)]+[(r*math.sqrt(t),y0+(y1-y0)*t) for t in np.linspace(.04,1,k)]
    front={LOW:4.75,HIGH:4.35,TURN:2.7};rims=[]
    for (x,z),r in list(front.items())[:2]:
        rim=tube_y((x,z),[(0,-60),(r+.38,-60),(r+.38,-30),(0,-30)],None,40)^paint(loft([ring(.9,-1.2),ring(.9,.12),ring(2.2,.12,.99),ring(2.2,.12,.8),ring(2.2,.12,.6),ring(2.2,.12,.4),ring(2.2,.12,.2)]),'letter');rims.append(rim)
    g=cut(union([g]+rims),KEEP)
    bowls=[tube_y(LOW,par(-32.1,-34.9,4.75)+[(4.75,-60),(0,-60)],'letter',44),tube_y(HIGH,par(-38.6,-41.0,4.35)+[(4.35,-60),(0,-60)],'letter',44),tube_y(TURN,par(-46.5,-48.0,2.7,4)+[(2.7,-60),(0,-60)],'letter',28)]
    g=cut(g,bowls)
    # low beam: projector with its glass; high beam and turn lamp: bulbs
    g=union([g,tube_y(LOW,[(0,-29),(2.0,-29),(2.4,-31),(3.55,-34.8),(3.55,-36.05),(3.4,-36.2),(3.05,-36.2),(3.05,-35.6),(0,-35.6)],'alu',32),tube_y(LOW,[(0,-35),(3.06,-35),(3.06,-35.9)]+[(3.0*math.cos(t),-36.0-1.75*math.sin(t)) for t in np.linspace(.12,1.35,5)]+[(0,-37.75)],'glass',32),
        tube_y(HIGH,[(0,-37.5),(.85,-37.5),(.85,-38.6),(.45,-38.8),(.45,-41.3),(0,-41.3)],'glass',24),tube_y(HIGH,[(0,-40.9),(1.0,-40.7),(1.0,-41.6),(.85,-41.85),(0,-41.95)],'alu',22),
        tube_y(TURN,[(0,-46.1),(.8,-46.1),(.8,-46.9),(.55,-47.0),(.75,-47.7),(.5,-48.5),(0,-48.8)],'orange',16)])
    for s in(-1,1):g=union([g,paint(hull(ball((HIGH[0]+s*.9,-41.2,HIGH[1]),.1,8),ball((HIGH[0]+s*4.6,-41.9,HIGH[1]),.1,8),ball((HIGH[0]+s*.9,-41.5,HIGH[1]),.1,8),ball((HIGH[0]+s*4.6,-42.2,HIGH[1]),.1,8)),'alu')])
    # fluted side reflector at the outer end
    zone=loft([ring(1.35,-.9,k) for k in(.2,.45,.72,1)]+[ring(1.35,.6,k) for k in(1,.72,.45,.2)])-tube_y(LOW,[(0,-70),(5.6,-70),(5.6,-20),(0,-20)],None,48)
    fl=[paint(rod(lay((a,-26),-.1)[0],lay((a,-12),-.1)[0],.36,8),'letter') for a in np.arange(45.0,50,.7)];g=union([g,union(fl)^zone])
    # seam: channel of the housing, foot and skirt of the lens, clips, rubber strip on top
    L=[g,sweep([(.6,-1.05),(-.45,-1.05),(-.62,-.88),(-.62,.3),(-.5,.42),(-.26,.36),(-.24,-.35),(.6,-.35)],'plastic'),
       sweep([(-.12,-.5),(.22,-.5),(.4,1.8),(.72,2.68),(1.42,3.16),(1.42,3.3),(1.0,3.32),(.6,3.0),(.28,2.5),(.0,1.2)],'glass')]
    for a,top in((17,1),(29.5,1),(41.5,1),(18,0),(30,0),(42,0)):
        i=idx(a,bool(top));L.append(along(i-1,i+1,[(.2,-1.0),(.2,-1.17),(-.72,-1.17),(-.8,-1.08),(-.8,.5),(-.7,.6),(-.02,.62),(-.02,.4),(-.5,.38),(-.5,-1.0)],'steel'))
    i0,i1=idx(14),idx(47);lo_,hi_=min(i0,i1),max(i0,i1);L.append(along(lo_,hi_,[(-.5,-.95),(-.75,-1.05),(-1.15,-1.0),(-1.35,-.75),(-1.38,-.4),(-1.2,-.12),(-.85,-.05),(-.5,-.1)],'rubber'))
    # bulb covers and sockets
    L+=cover(C_LOW,-26.4,4.3)+cover(C_HIGH,-31.4,3.85)
    L+=sock
    # sleeve at the bottom, two aiming screws, socket of the turn bulb, vent
    L+=[rod(P(28.2,59,-25.0),P(28.2,53.3,-25.3),1.25,20),rod(P(28.2,53.4,-25.3),P(28.2,53.15,-25.3),1.36,20)]
    for a,z in((37.4,-18.6),(22.2,-19.6)):
        c=lambda b:P(a,b,z);L+=[rod(c(56.8),c(54.6),1.05,24),rod(c(54.7),c(53.5),.42,14)]
        gear=[(r*math.cos(t),r*math.sin(t)) for k in range(9) for r,t in((.6,k*2*math.pi/9),(.8,k*2*math.pi/9+.2),(.8,k*2*math.pi/9+.45),(.6,k*2*math.pi/9+.65))]
        L.append(paint(cut(prism(gear,.75,c(54.1),-F,UP),[hull(*[rod(c(53.2)+u*s,c(53.75)+u*s*.5,.07,4) for s in(-.3,.3)]) for u in(E,UP)]),'cloud'))
    T=lambda b:P(20.6,b,-23.4)
    L+=[rod(T(58.6),T(55.6),1.35,20),paint(union([rod(T(55.8),T(55.0),1.2,18),rod(T(55.1),T(54.2),.95,14),box((20.0,21.2),(52.7,54.4),(-23.9,-22.9),None,.1)]+[box((20.6-1.45*abs(c)-.13,20.6+1.45*abs(c)+.13),(55.0,55.5),(-23.4-1.45*abs(s)-.13,-23.4+1.45*abs(s)+.13),None,.05) for c,s in((1,0),)]),'connector')]
    # tabs
    t=.42;pad=lambda p,z0,z1,w,h,r=.7:paint(M.extrude(cs([(w/2-r,h/2-r),(-w/2+r,h/2-r),(-w/2+r,-h/2+r),(w/2-r,-h/2+r)]).offset(r,csg.m.JoinType.Round,2,14),z1-z0).translate((p[0],p[1],z0)),'plastic')
    z=MID[2];am,bm=MID@E,MID@F
    A=[pad(MID,z-t,z,4.4,3.3),box((am-1.75,am+1.75),(bm+.6,59),(z-t-.12,z-.14),None,.08)]+[M.hull_points(np.array([P(am+s*1.6+w,b,q) for w in(-.13,.13) for b,q in((bm-.4,z-t+.1),(bm-.4,z-t-.12),(57,z-t+.1),(57,-19.6),(bm+1.7,-17.5))])) for s in(-1,1)]
    z=OUTER[2];ao,bo=OUTER@E,OUTER@F
    A+=[pad(OUTER,z-t,z,3.1,3.0),hull(box((ao-1.3,ao+1.1),(bo+1.05,bo+1.5),(z-t,z-.12),None,.05),box((ao-3.4,ao-.6),(bo+3.0,bo+4.4),(-20.8,-18.6),None,.1))]+[M.hull_points(np.array([P(ao+s+w,b,q) for w in(-.12,.12) for b,q in((bo-.9,z-t+.1),(bo-.9,z-t-.08),(bo+3,z-.2),(bo+3.4,-19.4))])) for s in(-1.32,)]
    z=INNER[2];x,y=INNER[:2];sl=lambda s0,s1,za,zb,e=7.6:hull(*[M.cube((s1-s0,.3,za_[1]-za_[0])).translate((x+s0,yy,za_[0])) for yy,za_ in((y-2.75,za),(y-e,zb))])
    A+=[pad(INNER,z,z+t,3.0,2.9),hull(M.cube((2.6,.3,t-.06)).translate((x-1.3,y-1.1,z+.06)),M.cube((2.6,.3,t-.06)).translate((x-1.3,y-2.75,z+.06))),sl(-1.3,1.3,(z+.06,z+t),(z-.85,z-.3))]+[sl(s-.13,s+.13,(z+.06,z+t+.25),(z-.8,z+.05),6.7) for s in(-1.22,1.22)]
    A+=[rod(MID-UP*(t-.1),MID-UP*(t+.08),1.0,18),rod(OUTER-UP*(t-.1),OUTER-UP*(t+.08),1.0,18),rod(INNER+UP*(t-.1),INNER+UP*(t+.08),1.0,18)]
    g=union(L+A);return cut(g,[Z(q[2]-1.2,q[2]+1.2,q[0],q[1],.35,12) for q in(MID,OUTER,INNER)])
def socket(i,w,h,deep,mat='connector',flip=False):
    """connector housing whose mouth lies on the plug of the harness"""
    p=at(i)*(MX if flip else 1);a,b,z=p@E,p@F,p[2];b=RB
    return [box((a-w/2,a+w/2),(b,b+deep),(z-h/2,z+h/2),mat,.12),box((a-w/2-.22,a+w/2+.22),(b+1.0,b+1.3),(z-h/2-.22,z+h/2+.22),mat,.08),box((a-.35,a+.35),(b+.1,b+1.1),(z+h/2-.1,z+h/2+.2),mat,.06)]
RB=at('headlamps.xenon_igniter_lead_1_fittings')@F
def d2s():
    p=(at('headlamps.xenon_igniter_lead_1_fittings')+at('headlamps.xenon_igniter_lead_2_fittings'))/2;a,z=p@E,p[2];q=lambda b:P(a,b,z)
    return [box((a-1.75,a+1.75),(RB,RB+2.2),(z-1.0,z+1.0),'plastic',.14),paint(union([rod(q(RB+1.6),q(RB+2.1),2.15,20),rod(q(RB+2.0),q(RB+4.6),1.9,20)]),'plastic')]+[box((a-1.95,a+1.95),(RB+b,RB+b+.2),(z-1.15,z+1.15),'plastic',.06) for b in(.55,1.05)]
left=housing(socket('headlamps.front_harness_left_fittings',2.7,2.6,5.2)+socket('headlamps.headlamp_relay_harness_fittings.2',2.7,2.4,4.0)+d2s())
right=housing(socket('headlamps.front_harness_right_fittings',3.0,2.6,5.0,flip=True)+socket('headlamps.headlamp_relay_harness_fittings.1',2.7,2.4,4.0,flip=True)+d2s()).mirror((1,0,0))
print('pieces',[len(g.decompose()) for g in(left,right)],[round(q.volume(),3) for q in left.decompose()])
add('headlamps',[left,right],'plastic',tol=.034)
B=[]
for s in(1,-1):
    for p,d in((MID,-UP),(INNER,UP),(OUTER,-UP)):p=p*[s,1,1];k_=d is UP;h=p+d*.5;q=lambda x:h+d*x;B+=[union([paint(union([rod(q(0),q(.12),.88,14),rod(q(.12),q(.2),.88,14,.7),rod(q(.15),q(.62),.577,6),rod(q(.62),q(.7),.577,6,.48)])-rod(q(.62),q(.8),.27,10,.36),'metalblk' if k_ else 'zinc'),paint(union([rod(q(.05),p-d*1.35,.3,10),rod(p-d*1.3,p-d*1.55,.3,10,.2)]),'steel')])]
add('headlamp_bolts',B,'zinc')
finish()
