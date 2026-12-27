"""Air cleaner: cover with the tall chamber and the arm beside the air flow sensor, lower case with the duct port and two feet, their fasteners, intake air temperature sensor No. 1.
All places on neighbours come from the joints; the rest is drawn round them. cm, x+ driver's side, y+ rear, z+ up"""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('air_box')
A3=lambda *v:np.array(v,float)
maf,fd=at('air_box.maf_sensor'),at('air_box.fresh_air_duct')
rear,rn=at('body.air_box'),axis('body.air_box');foot=at('body.air_box.front');iat=at('air_box.iat_sensor_1')
FACE=maf[1];SPLIT=-17.0;TOP=maf[2]+4.29
# ---------------- plan of the joint line: rounded corners, the driver's side bends round the duct, a hollow in the front edge clears air hose No. 1
def corner(c,a0,a1,r,n=7):return [(c[0]+r*math.cos(t),c[1]+r*math.sin(t)) for t in np.radians(np.linspace(a0,a1,n))]
def plan(amp=1.45,yf=-5.0):
    xl,yb=28.0,22.3;hx=maf[0]-.1
    p=corner((xl+1.8,yf+1.8),180,270,1.8)
    p+=[(hx+3.3*s,yf+amp*math.cos(s*math.pi/2)**2) for s in np.linspace(-1,1,13)]
    p+=corner((39.45,yf+1.8),270,360,1.8)
    p+=[tuple(q[:2]) for q in spline([(41.3,.6,0),(41.75,2.4,0),(42.9,4.7,0),(43.9,7.2,0),(44.4,10.5,0)],3)]
    p+=corner((41.5,yb-3.4),0,90,3.4,9)+corner((xl+2.2,yb-2.2),90,180,2.2)
    return np.array(p)
P0=plan();_e=np.roll(P0,-1,0)-np.roll(P0,1,0);NN=np.c_[_e[:,1],-_e[:,0]];NN/=np.linalg.norm(NN,axis=1)[:,None]
def ring(off,z,left=0,amp=None):
    """outline moved in by off; left: extra slope of the inboard wall"""
    o=min(off,1.3);q=(P0 if amp is None else plan(amp))-NN*o;lo,hi=q.min(0),q.max(0);c=(lo+hi)/2
    q=c+(q-c)*(1-2*(off-o)/(hi-lo));q[:,0]+=left*np.clip((36-q[:,0])/8,0,1);return np.c_[q,np.full(len(q),z)]
def stack(l):return loft([ring(*r) for r in l])
def on(x=None,y=None,side=0):
    """point and outward normal on the outline: side 'l','r' at y or 'f','b' at x"""
    k={'l':(NN[:,0]<-.8),'r':(NN[:,0]>.8),'f':(NN[:,1]<-.7),'b':(NN[:,1]>.8)}[side];i=np.where(k)[0]
    v,c=(y,1) if side in'lr' else (x,0);o=i[np.argsort(P0[i,c])];return A3(*[np.interp(v,P0[o,c],P0[o,j]) for j in(0,1)],0),A3(*[np.interp(v,P0[o,c],NN[o,j]) for j in(0,1)],0)
Z3=A3(0,0,1)
def fin(p,n,za,zb,oa,ob,ia,ib,w=.13,wt=.09):
    """moulded rib: at za from ia (inside the wall) to oa, at zb from ib to ob; measured outwards along n from the joint line"""
    t=np.cross(Z3,n);q=[]
    for z,o,i,k in((za,oa,ia,w),(zb,ob,ib,wt)):
        for s in(-1,1):q+=[p+n*o+t*s*wt+Z3*z,p+n*i+t*s*k+Z3*z]
    return M.hull_points(np.array(q))
box=lambda lo,hi:M.cube(tuple(float(b-a) for a,b in zip(lo,hi))).translate(tuple(float(a) for a in lo))
def rbox(c,d,up,w,h,t,r=.3,bev=.06):
    """rounded plate: middle of its foot c, thickness t along d, w along up, h across"""
    o=disc_outline([(s*(w/2-r),u*(h/2-r),r) for s in(-1,1) for u in(-1,1)],16);return prism(o,t,c,d,up,bev)
# ---------------- cover
def smax(k,*a):
    o=a[0]
    for b in a[1:]:o=-smin(-o,-b,k)
    return o
_P=P0
def side(q,off,k=.075):return (poly2(q[:,:2],_P)+off+k*(q[:,2]-SPLIT))
dome=lambda q:smax(1.5,side(q,.75,.05),q[:,2]-TOP-.02*(q[:,1]-14),(8.5-q[:,1])-.12*(q[:,0]-34)+.08*(q[:,2]-TOP),)
arm1=lambda q:smax(.9,side(q,.6,.0),q[:,2]+7.45-.17*(q[:,1]-4.4),(38.75-q[:,0])+.12*(q[:,2]+8),q[:,1]-10,(.0-q[:,1])+.5*(q[:,2]+8.6))
arm2=lambda q:smax(.75,side(q,.6,.0),q[:,2]+9.55-.2*q[:,1],(38.55-q[:,0])+.12*(q[:,2]+9),(-3.75-q[:,1])+.12*(q[:,2]+10.4),q[:,1]-9)
low=lambda q:smax(.8,side(q,.9),q[:,1]-10,q[:,2]+15.05-.09*q[:,1])
IAX=axis('air_box.iat_sensor_1')
boss=f_chain([iat-IAX*3.2,iat-IAX*1.05],[1.15,1.05])
collar=f_chain([maf+A3(0,2.4+3.9,0),maf+A3(0,9,0)],[3.9,3.9])
cover=field([(low,.1),(dome,1.6),(collar,1.0),(arm2,1.2),(arm1,1.1),(boss,.6)],(27,-6,SPLIT-.4),(47,22.6,-4.6),.17,.024)
cover=cut(cover,[box((20,-10,-30),(60,30,SPLIT+.3)),rod(iat-IAX*.0,iat+IAX*3,2,16)])
flc=stack([(.14,SPLIT+.02),(0,SPLIT+.12),(0,SPLIT+.82),(.1,SPLIT+.92),(.26,SPLIT+.92),(.36,SPLIT+.62),(1.6,SPLIT+.62)])
g=[paint(cover,'plastic'),flc]
WALL=lambda z,off=.75,k=.05:-(off+k*(z-SPLIT))
for y in(11.6,13.7,15.8,17.9):p,n=on(y=y,side='r');g.append(fin(p,n,SPLIT+.6,-8.2,-.3,WALL(-8.2)+.04,-2,-2.4))
for y in(-1.8,.6,3.2):p,n=on(y=y,side='r');g.append(fin(p,n,SPLIT+.6,-10.6,-.3,-.57,-1.8,-2.2))
for y in(9.8,12.2,14.6,17):p,n=on(y=y,side='l');g.append(fin(p,n,SPLIT+.6,-8.2,-.3,WALL(-8.2)+.04,-2,-2.4))
for x in(32,34.6,37.2,39.8):p,n=on(x=x,side='b');g.append(fin(p,n,SPLIT+.6,-8.2,-.3,WALL(-8.2)+.04,-2,-2.4))
for x in(29.9,31.5,33.4,35.3,36.9):p,n=on(x=x,side='f');g.append(fin(p,n,SPLIT+.6,-15.55,-.3,-.95,-1.5,-1.8))
p,n=on(x=39.4,side='f');g.append(fin(p,n,SPLIT+.6,-12.2,-.3,-.5,-1.7,-1.9))
for y in(-1,1.6,4.2,6.8):p,n=on(y=y,side='l');g.append(fin(p,n,SPLIT+.6,-15.3,-.3,-.95,-1.5,-1.8))
# air flow sensor seat: round neck out of the chamber, flat face with two threaded inserts and a raised seal rim behind it
UX=A3(1,0,0);FY=A3(0,-1,0);back=lambda s:maf-FY*s
seat=disc_outline([(0,0,3.75)]+[(s*4.15,t*2.35,.85) for s in(-1,1) for t in(-1,1)],48)
g+=[prism(seat,.8,back(.8),FY,UX,.07),rod(back(4.6),back(.7),3.95,56),rod(back(1.35),back(.7),4.12,56)]
INS=[maf+UX*s*4.2 for s in(-1,1)]
for q in INS:g.append(hull(rod(q-FY*.7,q-FY*1.9,.62,18),rod(maf-FY*.7+(q-maf)*.75,maf-FY*3.2+(q-maf)*.75,.5,12)))
g+=[hull(rod(back(1),back(1.2),.13,8).translate((s*2.4,0,-3.4)),rod(back(4.4),back(4.6),.13,8).translate((s*2.4,0,-3.4)),rod(back(1),back(4.6),.13,8).translate((s*2.4,0,-4.6))) for s in(-1,0,1)]
g+=[text('>PP<',(39.85,-1.95,-9.94),(0,-.2,1),(1,0,0),.46,'plastic',.05)]
# ---------------- lower case
CB=-26.7
prof=[(.95,SPLIT-.5,0,1.45),(1.0,-18.0,.1,1.2),(1.12,-19.2,.5,.3),(1.4,-21.4,1.5,0),(1.75,-24.6,2.2,0),(1.95,CB+.75,2.4,0),(2.12,CB+.32,2.45,0),(2.5,CB+.07,2.5,0),(2.95,CB,2.5,0)]
g+=[stack(prof),stack([(.4,SPLIT-.95),(.14,SPLIT-.85),(0,SPLIT-.72),(0,SPLIT-.2),(.12,SPLIT-.1)]),paint(stack([(.3,SPLIT-.2),(.3,SPLIT+.1)]),'rubbersh')]
def crib(p,n,l):
    z=-25.4 if l!='f' else -24.6;s=2.3 if l=='l' else 0
    if l=='l':return fin(p,n,SPLIT-.8,-21.6,-.3,-2.8,-2.2,-4,.12,.1)
    return fin(p,n,SPLIT-.8,z,-.3,-1.75,-2.2,-3,.12,.1)
for l,ps in dict(l=(1.6,4.2,6.8,9.4,12,14.6,17.2),r=(4.8,7,9.0,15.4,17.6),f=(36.9,38.3),b=(33.6,35.6,37.6,39.6)).items():
    for v in ps:p,n=on(**{'y' if l in'lr' else 'x':v},side=l);g.append(crib(p,n,l))
for x in(32.4,34.1,35.8):g.append(fin(A3(x,-5,0),A3(0,-1,0),-19.7,-25.3,-.85,-2.0,-2.4,-3.4,.12,.1))
# duct port: oval neck out of the side wall that turns up into a round socket over the end of the duct
import base
DP=[A3(*q) for q in base.path('fresh_air_duct')];DD=A3(.76,.46,.46);DD/=np.linalg.norm(DD);DC=DP[0]+DD*.55
RB=basis(DD,(0,0,1));SR=4.43
def oval(c,Bx,By,a,b,n=44,e=.8):
    t=np.arange(n)*2*math.pi/n;f=lambda v:np.sign(v)*np.abs(v)**e;return c+a*f(np.cos(t))[:,None]*Bx+b*f(np.sin(t))[:,None]*By
sg=lambda s,r:oval(DC+DD*s,RB[:,0],RB[:,1],r,r,e=1)
def lip(s,r,top=0):
    """rim of the socket: lower towards the car's centre line, where the duct bends round"""
    t=np.arange(44)*2*math.pi/44;h=s-.1-.68*np.cos(t-math.radians(15));return sg(0,r)+(h+top)[:,None]*DD
def neck(dr,s0,s1):
    a=[oval(A3(37.6,.1,-22.0),Z3,A3(0,-1,0),3.3-dr,2.7-dr),oval(A3(39.7,-.1,-21.75),Z3,A3(0,-1,0),3.4-dr,3.5-dr),sg(s0,SR+.42-dr),lip(s1,SR+.42-dr)]
    k=np.array(a);return loft([sum(w*k[i] for i,w in enumerate(ws)) for ws in([1,0,0,0],[0,1,0,0],[0,.68,.32,0],[0,.32,.68,0],[0,.08,.92,0],[0,0,1,0],[0,0,0,1])])
g+=[neck(0,-1.45,0),loft([lip(-.5,SR+.3),lip(-.42,SR+.72),lip(-.08,SR+.72),lip(0,SR+.62)])]
# feet: front one on top of the frame rail (stud and nut), rear one against the side of the rail (bolt)
PT=.85
arm=disc_outline([(foot[0],foot[1],1.55),(45.3,-3.9,1.35)],28);root=disc_outline([(45.3,-3.9,1.35),(39.2,-2.0,1.9)],28)
flat=lambda o,z0,z1:cs(o).extrude(z1-z0).translate((0,0,z0))
fz=foot[2];g+=[flat(arm,fz,fz+PT),flat(root,fz,fz+PT)]
for s,(a,b,c) in zip((-1,1),(((37.6,-3.2),(45.1,-5.15),(48.6,-5.85)),((40.2,-.2),(45.5,-2.65),(48.6,-3.0)))):   # upright edges of the foot
    q=lambda p,z0,z1:Z(z0,z1,p[0],p[1],.16,8);g+=[hull(q(a,fz,fz+2.4),q(b,fz,fz+1.25)),hull(q(b,fz,fz+1.25),q(c,fz,fz+PT))]
g.append(paint(Z(fz,fz+PT+.12,foot[0],foot[1],.98,28),'zinc'))
bt=A3(0,1,0);bz=np.cross(rn,bt);bz*=np.sign(bz[2]);T2=.8
rp=lambda a,b,c:rear+rn*a+bt*b+bz*c
g.append(prism(disc_outline([(-.1+s*.35,u*2.0,.55) for s in(-1,1) for u in(-1,1)],16),T2,rear,rn,bz,.07))
for u in(-2.35,2.35):                                                                          # webs from the case wall to the pad, a lower shelf ties them
    w=[rp(.05,u,-.8),rp(.05,u,.6),A3(41.2,rear[1]+u*1.25,-25.3),A3(41.6,rear[1]+u*1.25,-19.6),rp(.7,u,.75),rp(.7,u,-.85)]
    g.append(M.hull_points(np.array([q+bt*s for q in w for s in(-.17,.17)])))
g.append(M.hull_points(np.array([q+A3(0,0,z) for q in(rp(.12,-2.35,-.7),rp(.12,2.35,-.7),A3(41,rear[1]-2.9,-25.2),A3(41,rear[1]+2.9,-25.2)) for z in(0,.35)])))
# catches: two spring clips on the engine side, two tongues in loops on the driver's side
for y in(2.9,13.3):
    p,n=on(y=y,side='l');t=np.cross(Z3,n);q=lambda a,z,s:p+n*a+Z3*(SPLIT+z)+t*s
    def strip(a,b,w,th=.07):return hull(rod(q(*a,-w),q(*a,w),th,8),rod(q(*b,-w),q(*b,w),th,8))
    c=[strip(a,b,.75) for a,b in zip([(-.42,1.0),(-.05,1.12),(.2,.85),(.2,-.35),(.42,-.75),(.24,-1.45)],[(-.05,1.12),(.2,.85),(.2,-.35),(.42,-.75),(.24,-1.45),(.5,-2.0)])]
    g+=[paint(union(c),'zinc'),paint(rod(q(.16,-.55,-1.0),q(.16,-.55,1.0),.1,10),'zinc')]
    for s in(-.95,.95):g.append(hull(rod(q(.16,-.55,s-.12),q(.16,-.55,s+.12),.28,14),rod(q(-.3,-.5,s-.12),q(-.3,-.5,s+.12),.34,14)))
for y in(-3.3,14.6):
    p,n=on(y=y,side='r');t=np.cross(Z3,n);q=lambda a,z,s:p+n*a+Z3*(SPLIT+z)+t*s
    pl=disc_outline([(s*.62,z,.28) for s in(-1,1) for z in(-.5,1.25)],14);hl=disc_outline([(s*.42,z,.12) for s in(-1,1) for z in(.12,.92)],10)
    g+=[cut(prism([(b,-a) for a,b in pl],.24,q(.42,0,0),n,Z3),[prism([(b,-a) for a,b in hl],.6,q(.3,0,0),n,Z3)]),hull(rod(q(-.3,-.45,-.7),q(-.3,-.45,.7),.22,10),rod(q(.5,-.5,-.7),q(.5,-.5,.7),.16,10))]
    g+=[hull(rod(q(-.4,.5,-.34),q(-.4,.5,.34),.22,10),rod(q(.95,.45,-.34),q(.95,.45,.34),.14,10)),hull(rod(q(.8,.45,-.34),q(.8,.45,.34),.12,8),rod(q(.92,.82,-.34),q(.92,.82,.34),.1,8))]
body=union(g)
# ---------------- openings and holes
H=[]
H.append(paint(union([rod(back(-1),back(5.5),2.98,56),box((31.2,9.2,-15.2),(39.8,18.6,-7.4))]),'bore'))
H.append(paint(rod(back(-1),back(.35),3.12,56),'plastic'))
H.append(paint(union([neck(.42,-1.45,.4),box((32.6,-2.4,-25.6),(38.3,17,-18.6))]),'bore'))
H.append(paint(rod(DC-DD*1.45,DC+DD*3,SR,48),'plastic'))
H+=[paint(rod(q-FY*1.6,q+FY,.25,14),'brass') for q in INS]
H.append(paint(Z(fz-1,fz+3,*foot[:2],.46,20),'zinc'));H.append(paint(rod(rear-rn,rear+rn*2,.46,20),'zinc'))
H.append(paint(rod(iat-IAX*3.6,iat+IAX,.62,24),'bore'))
body=body-union([rod(q-FY*1.5,q-FY*0,.4,16) for q in INS])+paint(union([rod(q-FY*1.6,q,.42,16) for q in INS]),'brass')
box_=cut(body,H);box_=max(box_.decompose(),key=lambda s:s.volume())
add('air_box',box_,'plastic',ang=32,tol=.006)
# ---------------- fasteners
z1=foot+A3(0,0,PT+.12);add('air_box_nut',[nut(z1,Z3,.75,.4),paint(rod(foot-Z3*1.4,z1+Z3*.9,.4,16),'zinc')],'zinc')
h1=rear+rn*T2;add('air_box_bolt',[bolt(h1,rn,.75),thread(rear-rn*1.5,h1+rn*.1,.4,.2,n=12)],'zinc')
# ---------------- intake air temperature sensor No. 1: pushed into the boss up to its collar
u=A3(0,1,0);w=np.cross(IAX,u);s=lambda a,b=0,c=0:iat+IAX*a+u*b+w*c
sen=[paint(union([rev([(0,-2.9),(.3,-2.8),(.36,-2.2),(.36,-1.6),(.6,-1.5),(.6,-.95),(.5,-.9),(.5,-.6),(.6,-.55),(.6,.02),(0,.02)],iat,IAX,28),rev([(0,0),(1.0,0),(1.05,.06),(1.05,.3),(.98,.36),(.72,.4),(.72,.75),(0,.75)],iat,IAX,32)]),'metalblk')]
sen+=[prism(disc_outline([(a*.42,b*.62,.2) for a in(-1,1) for b in(-1,1)],14),1.35,s(.7),IAX,w,.05),paint(prism(disc_outline([(a*.55,b*.75,.18) for a in(-1,1) for b in(-1,1)],14),1.7,s(1.15),IAX,w,.06),'loom')]
sen+=[paint(hull(rod(s(1.3,-.3,.78),s(1.3,.3,.78),.1,8),rod(s(2.7,-.3,.92),s(2.7,.3,.92),.1,8)),'loom'),paint(hull(rod(s(1.25,-.3,.6),s(1.25,.3,.6),.12,8),rod(s(1.4,-.3,.85),s(1.4,.3,.85),.12,8)),'loom')]
sen+=[paint(prism(disc_outline([(a*.4,b*.58,.14) for a in(-1,1) for b in(-1,1)],10),.35,s(2.8),IAX,w,.04),'dark')]
sen+=[paint(rod(s(3.0,b),s(3.45,b),.17,12),'rubbersh') for b in(-.33,.33)]
add('iat_sensor_1',sen,'metalblk')
finish()
