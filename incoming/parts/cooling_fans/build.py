import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('cooling_fans')
A=lambda *v:np.array(v,float)
def rr(x0,x1,z0,z1,r,n=5):
    r=[r]*4 if np.isscalar(r) else r;P=[]                                     # (lo,lo) (hi,lo) (hi,hi) (lo,hi)
    for (x,z,s),q in zip(((x0,z0,2),(x1,z0,3),(x1,z1,0),(x0,z1,1)),r):
        cx=x+(q if s in(1,2) else -q);cz=z+(q if s in(2,3) else -q)
        P+=[(cx+q*math.cos(math.pi/2*(s+i/n)),cz+q*math.sin(math.pi/2*(s+i/n))) for i in range(n+1)]
    return P
def ay(q,y0,y1,bev=0):return prism(q,y1-y0,(0,y1,0),(0,-1,0),(1,0,0),bev)      # outline (x,z) between two depths
def ax(q,x0,x1,bev=0):return prism(q,x1-x0,(x0,0,0),(1,0,0),(0,1,0),bev)       # outline (y,z) between two x
def sk(secs):return loft([[(x,y,z) for x,z in rr(*q)] for y,q in secs])        # skin through (depth, rounded rectangle)
yb=(0,1,0)
ears=['radiator.cooling_fans.5','radiator.cooling_fans.6','radiator.cooling_fans.8']
feet=['radiator.cooling_fans.1','radiator.cooling_fans.2'];peg='radiator.cooling_fans.4'
sock=at('cooling_fans.fan_harness_fittings')
# ------------------------------------------------ main measures
XW=31.4;ZB=-53.45;ZT=-23.12;YF=-24.4;YP=-20.9;YR=-17.0;T=.26                  # frame, front edge, rear plate, rear end of the rings
CX=(-15.5,15.5);CZ=-37.0;RI=14.55;RO=RI+T
fc=[A(x,0,CZ) for x in CX];so=sock-A(CX[0],0,CZ)                               # place of the motor plug from its fan axis
# ------------------------------------------------ cowling shell
def box(i):
    """frame body, i = inset of the wall"""
    return sk([(YF-(.3 if i else 0),(-XW+i,XW-i,ZB+i,ZT-i,.7-i*.8)),(-23.7,(-XW+i,XW-i,ZB+i,ZT-i,.7-i*.8)),(-23.3,(-XW+i+.05,XW-i-.05,-52.75+i,ZT-i,.8-i*.8)),
        (YP-.75-i,(-XW+i+.2,XW-i-.2,-52.5+i,ZT-i,1.0-i*.8)),(YP-.25-i,(-XW+i+.36,XW-i-.36,-52.4+i,ZT-i-.12,1.1-i*.8)),(YP-i,(-XW+i+.8,XW-i-.8,-52.1+i,ZT-i-.5,1.1-i*.8))])
def hood(x0,x1,zt,i):
    r=[.3,.3,1.9-i*.9,1.9-i*.9];y1=-19.0
    return sk([(-23.55+i,(x0+i,x1-i,-25.5,zt-i,r)),(y1-.9-i,(x0+i+.1,x1-i-.1,-25.5,zt-i-.25,r)),(y1-.3-i,(x0+i+.2,x1-i-.2,-25.5,zt-i-.42,r)),(y1-i,(x0+i+.6,x1-i-.6,-25.5,zt-i-.9,r))])
H=[(-23.0,-12.0,-19.75),(3.6,24.4,-19.9)]
gR=lambda r,y0,y1,n=64:[rod(c+A(0,y0,0),c+A(0,y1,0),r,n) for c in fc]
shell=union([box(0)]+[hood(*h,0) for h in H]+gR(RO,YP-1.0,YR))
inner=[box(T)]+[hood(*h,T) for h in H]
tub=[rev([(RI,YP-.9),(RO+.25,YP-.9),(RO+.05,YP+.35),(RO,YR-.3),(RO,YR),(RI,YR)],c,yb,64) for c in fc]
bell=[rev([(0,YP-2),(RI+.6,YP-2),(RI+.6,YP-.55),(RI+.42,YP-.3),(RI+.12,YP-.02),(RI,YP+.35),(RI,YR+1),(0,YR+1)],c,yb,64) for c in fc]
g=union([cut(shell,inner)]+tub)
# front rim: outward bead all round and a second step on the top rail
rim=ay(rr(-XW-.3,XW+.3,ZB-.22,ZT+.28,.9),YF,YF+.34,.1)
add_=[rim-ay(rr(-XW+T,XW-T,ZB+T,ZT-T,.5),YF-1,YF+2)]
for z,y0,y1 in((ZT-.05,-22.75,-22.45),):add_.append(ay(rr(-XW+.05,XW-.05,z-.2,z+.2,.1,2),y0,y1,.06))
for s in(-1,1):add_.append(ay(rr(*sorted((s*(XW-.25),s*(XW+.12))),-52.3,ZT-.4,.08,2),-22.75,-22.45,.05))
# partition between the two halves
for s in(-1,1):add_.append(ay(rr(*sorted((s*.22,s*.46)),-52.6,ZT-.1,.05,1),YF+.1,YP-.05))
for z in(-49.5,-45.8,-28.2,-24.8):add_.append(ay(rr(-.4,.4,z-.12,z+.12,.05,1),YF+.35,YP-.05))
# rolled edge of the rings
for c in fc:add_.append(rev([(RI,YR-.42),(RO+.1,YR-.42),(RO+.3,YR-.3),(RO+.34,YR-.15),(RO+.27,YR-.02),(RO+.1,YR+.05),(RI+.08,YR+.05),(RI,YR-.03)],c,yb,64))
# gussets between ring and plate
for k,c in enumerate(fc):
    for a in(38,52,128,142,218,232,308,322):
        e=math.radians(a);d=A(math.cos(e),0,math.sin(e));q=np.cross(yb,d);w=.11;L=1.9 if a%90 in(38,52) else 1.9
        p=lambda r,y,s:c+d*r+A(0,y,0)+q*s*w
        add_.append(hull(*[ball(p(r,y,0),w,4) for r,y in((RO-.1,YP-.12),(RO+L,YP-.12),(RO-.1,YR-.45))]))
# rib pairs on the hoods
for x0,x1,zt in H:
    m_=(x0+x1)/2-(.5 if x0<0 else -.2)
    for s in(-.55,.55):add_.append(ax([(-23.5,zt-.4),(-19.25,zt-.9),(-19.25,zt-.05),(-19.6,zt+.32),(-23.3,zt+.62),(-23.5,zt+.45)],m_+s-.13,m_+s+.13,.04))
for x in(-20.6,-14.4,7.2,20.8):
    zt=H[0][2] if x<0 else H[1][2];add_.append(ax([(-23.4,zt-.35),(-19.3,zt-.9),(-19.3,zt-.33),(-23.4,zt+.12)],x-.1,x+.1))
# ------------------------------------------------ mounts
hol=[];FB=[]
TH=.42
for i in ears:
    p=at(i);d=axis(i);y0=p[1]
    out=rr(p[0]-1.25,p[0]+1.25,p[2]-1.05,p[2]+1.0,[.12,.12,.8,.8])
    add_.append(ay(out,y0,y0+TH,.05))
    add_.append(hull(ay(rr(p[0]-1.25,p[0]+1.25,p[2]-1.0,p[2]-.72,.05,1),y0+.02,y0+TH),ay(rr(p[0]-1.4,p[0]+1.4,ZT-.25,ZT-.02,.05,1),y0+.12,y0+TH+.55)))
    add_.append(ay(rr(p[0]-1.4,p[0]+1.4,ZT-.24,ZT+.12,.05,1),y0+.1,-22.6,.04))
    for s in(-1,1):add_.append(ax([(y0+.1,ZT-.2),(-21.7,ZT-.2),(-21.7,ZT+.05),(y0+TH+.3,p[2]+.1),(y0+TH-.1,p[2]+.45),(y0+.1,p[2]+.45)],p[0]+s*1.14-.11,p[0]+s*1.14+.11,.03))
    hol.append((p,d));FB.append((i,p,d))
def slab(p,d,x0,x1,u0,u1,h0,h1):
    """block on a mounting face: x along the car's width, u up along the face, h off the face"""
    u=np.cross((1,0,0),d);return M.hull_points([tuple(p+A(1,0,0)*x+u*w+d*h) for x in(x0,x1) for w in(u0,u1) for h in(h0,h1)])
def foot(i):
    p=at(i);d=axis(i);u=np.cross((1,0,0),d);u*=np.sign(u[2])
    pl=prism([(a,b) for a,b in rr(-.82,.82,-1.25,1.25,[.12,.6,.6,.12] )],TH,p,d,u,.05) if 0 else None
    q=M.hull_points([tuple(p+A(1,0,0)*x+u*w+d*h) for x,w in rr(-1.25,1.25,-.85,.62,[.6,.6,.08,.08],5) for h in(0,TH)])
    up=lambda x0,x1:hull(M.hull_points([tuple(p+A(1,0,0)*x+u*w+d*h) for x in(x0,x1) for w in(.3,.6) for h in(.1,TH)]),ay(rr(x0,x1,-53.4,-52.95,.05,1),-24.1,-23.5))
    r=[q,up(p[0]-1.25,p[0]+1.25) if 0 else up(-1.25,1.25)] if 0 else [q]
    s=[M.hull_points([tuple(p+A(1,0,0)*x+u*w+d*h) for x in(-1.25,1.25) for w in(.4,.6) for h in(.16,TH)]+[(p[0]+x,y,z) for x in(-1.4,1.4) for y in(-24.0,-23.45) for z in(-53.35,-53.1)])]
    for k in(-1,1):s.append(M.hull_points([tuple(p+A(1,0,0)*(k*1.14+e)+u*w+d*h) for e in(-.11,.11) for w,h in((-.45,TH-.1),(.5,TH-.1),(-.45,TH+.12))]+[(p[0]+k*1.14+e,y,z) for e in(-.11,.11) for y,z in((-23.6,-53.0),(-22.9,-52.75))]))
    return p,d,u,r+s
for i in feet:
    p,d,u,s=foot(i);add_+=s;hol.append((p,d));FB.append((i,p,d))
p,d,u,s=foot(peg);add_+=s
tip=p-u*.85+d*(TH/2)
add_.append(hull(M.hull_points([tuple(p+A(1,0,0)*x+u*w+d*h) for x in(-.55,.55) for w in(-.6,-.3) for h in(.06,TH)]),M.hull_points([tuple(p+A(1,0,0)*x+u*w+d*h) for x in(-.42,.42) for w in(-1.5,-1.4) for h in(.06,TH)]),M.hull_points([tuple(p+A(1,0,0)*x+u*w+d*h) for x in(-.14,.14) for w in(-1.95,) for h in(.12,TH-.1)]),ball(p-u*1.9+d*.24,.1,6)))
# ------------------------------------------------ spokes, motor ring
RM=5.35;ym0,ym1=-18.45,-17.25                                                # ring that carries the motor
def chan(c,a,w0,w1):
    """spoke with a flat web and two raised edges, open to the front"""
    e=math.radians(a);d=A(math.cos(e),0,math.sin(e));q=np.cross(yb,d);P=lambda r,s,y:tuple(c+d*r+q*s+A(0,y,0));r0,r1=RM-.5,RI+.1
    o=[M.hull_points([P(r,s*w,y) for r,w in((r0,w0),(r1,w1)) for s in(-1,1) for y in(ym1-.28,ym1)])]
    for s in(-1,1):o.append(M.hull_points([P(r,s*(w-k),y) for r,w,h in((r0,w0,1.15),(r1,w1,.8)) for k in(0,.24) for y in(ym1-h,ym1)]))
    for r in(8.0,11.0):
        w=w0+(w1-w0)*(r-r0)/(r1-r0);o.append(M.hull_points([P(r+k,s*(w-.1),y) for k in(-.1,.1) for s in(-1,1) for y in(ym1-.62,ym1-.1)]))
    k=[(RI-1.7,0),(RI-.9,.12),(RI-.35,.38),(RI+.12,.85)]
    for (ra,wa),(rb,wb) in zip(k,k[1:]):o.append(M.hull_points([P(r,s*(w1+w),y) for r,w in((ra,wa),(rb,wb)) for s in(-1,1) for y in(ym1-.28,ym1)]))
    return o
SA=(38,142,218,322);LA=(90,210,330)
def pol(c,r,a,y):e=math.radians(a);return c+A(r*math.cos(e),y,r*math.sin(e))
sp=[];sc=[];scr=[]
for c in fc:
    for a in SA:sp+=chan(c,a,1.15,1.55)
    sp.append(rev([(4.0,ym1),(4.0,ym0+.1),(4.1,ym0),(4.32,ym0),(4.42,ym0+.1),(4.42,ym1-.35),(RM-.3,ym1-.35),(RM-.3,ym0+.1),(RM-.2,ym0),(RM-.08,ym0),(RM,ym0+.1),(RM,ym1)],c,yb,40))
    for a in LA:q=pol(c,4.95,a,0);sp.append(rod(q+A(0,ym0-.05,0),q+A(0,ym1,0),.62,14));sc.append(rod(q+A(0,ym0-1,0),q+A(0,ym1+1,0),.24,10))
    sc.append(rod(c+A(0,YP-3,0),c+A(0,YR+2,0),4.0,40))
# ------------------------------------------------ motor plug sockets
def socket(c,open_):
    p=c+so+A(0,0,0);p[1]=sock[1];o=[ay(rr(p[0]-.98,p[0]+.98,p[2]-.8,p[2]+.8,.18,3),p[1]-1.5,p[1],.04),ay(rr(p[0]-1.08,p[0]+1.08,p[2]-.9,p[2]+.9,.2,3),p[1]-1.5,p[1]-.95),
        ay(rr(p[0]-.3,p[0]+.3,p[2]+.7,p[2]+1.08,.06,2),p[1]-1.3,p[1]-.12,.04)]
    b=union(o)
    if open_:
        b=b-ay(rr(p[0]-.8,p[0]+.8,p[2]-.62,p[2]+.62,.1,2),p[1]-.95,p[1]+1);b=paint(b,'connector')
        return union([b]+[paint(ay(rr(p[0]+s*.38-.2,p[0]+s*.38+.2,p[2]-.05,p[2]+.05,.02,1),p[1]-1.05,p[1]-.2),'zinc') for s in(-1,1)]),p
    return paint(b,'connector'),p
S=[socket(c,k) for k,c in enumerate(fc)]
stand=[ay(rr(p[0]-1.2,p[0]+1.2,p[2]-1.0,p[2]+1.0,.25,3),ym0+.1,p[1]-1.2) for _,p in S]   # seat on the spoke
cowl=union([cut(g,bell+gR(RI,YP-1,YR+1,64))]+add_+tub)
cowl=cut(cowl,bell)                       # the mouths stay clear
hp=at('radiator.lower_radiator_hose');hr=size('radiator.lower_radiator_hose')/2+.62
arch=(rod((hp[0],YF,hp[2]),(hp[0],-23.1,hp[2]),hr+.24,40)^ay(rr(hp[0]-4,hp[0]+4,ZB-.2,-50,.05,1),YF,-23.1))
cowl=cut(union([cowl]+sp+stand+[arch]),[rod((hp[0],YF-1,hp[2]),(hp[0],-22.9,hp[2]),hr,40)])        # room for the lower hose
wash=[rod(p+d*TH,p+d*2.2,.86,24) for i,p,d in FB]
cowl=cut(cowl,sc+[rod(p-d*.6,p+d*2,.34,18) for p,d in hol]+wash)
cowl=paint(cowl,'plastic')
# ------------------------------------------------ motors, from behind into the ring
def motor(c,p):
    o=[paint(rev([(0,-19.0),(3.3,-19.0),(3.75,-18.85),(3.9,-18.5),(3.92,-17.4),(3.92,-15.1),(3.98,-15.05),(3.98,-14.75),(3.88,-14.7),(3.84,-13.6),(3.6,-13.1),(3.1,-12.85),(1.75,-12.8),(1.6,-12.65),(1.55,-12.1),(1.3,-11.9),(0,-11.85)],c,yb,40),'metalblk')]
    cu=[];
    for k in range(4):
        a=45+90*k;q=pol(c,2.35,a,-12.85);cu.append(rod(q-A(0,.35,0),q+A(0,.5,0),.42,12))
    for k in range(4):
        a=20+90*k;d=pol(A(0,0,0),1,a,0);q=c+d*3.9;cu.append(hull(rod(q+A(0,-16.4,0)-d*.25,q+A(0,-16.4,0)+d*.4,.28,10),rod(q+A(0,-15.7,0)-d*.25,q+A(0,-15.7,0)+d*.4,.28,10)))
    b=cut(union(o),cu);o=[b]
    for a in LA:                                                               # three lugs of the motor lie on the ring
        q=pol(c,4.95,a,0);n=pol(c,3.6,a,0);y0,y1=ym1,ym1+.2
        l=hull(rod(q+A(0,y0,0),q+A(0,y1,0),.62,14),rod(n+A(0,y0,0),n+A(0,y1,0),1.35,14))-rod(c+A(0,-19,0),c+A(0,-15,0),3.7,40)
        o.append(paint(l,'metalblk'));o.append(paint(rod(q+A(0,y1-.02,0),q+A(0,y1+.42,0),.42,6),'zinc'))
        z0=q+A(0,ym0-.02,0);o.append(paint(union([rod(z0,z0-A(0,.08,0),.55,14),rod(z0,z0-A(0,.42,0),.38,6)]),'zinc'));o.append(paint(rod(q+A(0,ym0-.2,0),q+A(0,y1+.62,0),.22,10),'zinc'))
    a0=math.degrees(math.atan2(so[2],so[0]))
    # rubber sleeve with the two leads: motor -> socket
    e=p+A(0,-.75,-.8);st=pol(c,3.7,a0+36,-15.6);dr=pol(A(0,0,0),1,a0+36,0)
    o.append(paint(pipe([st,st+dr*.7+A(0,-.1,0),(st+dr*1.1+e+A(0,.1,-1.0))/2+A(-.25,.1,0),e+A(0,0,-.55),e+A(0,0,.2)],.25,8,3),'loom'))
    o.append(paint(rod(st-dr*.2,st+dr*.45,.42,16,.32),'rubber'));o.append(paint(rod(e+A(0,0,-.35),e+A(0,0,.1),.36,14),'rubber'))
    # shaft, washer, nut
    o.append(paint(rod(c+A(0,-19.3,0),c+A(0,-18.9,0),1.1,24),'steel'));o.append(paint(rod(c+A(0,-23.35,0),c+A(0,-18.9,0),.32,14),'steel'))
    o.append(paint(union([rod(c+A(0,HF+.03,0),c+A(0,HF-.12,0),.8,20),rod(c+A(0,HF,0),c+A(0,HF-.68,0),.58,6,.55)]),'zinc'))
    return o
# ------------------------------------------------ fans
HF=-22.35;NB=7
def blade(c,th0):
    R=[];n=9
    for k in range(8):
        t=(0,.18,.36,.55,.73,.88,.96,1)[k];r=3.9+(14.15-3.9)*t;ch=3.9+4.9*t**.8-(1.7*max(0,t-.8)/.2 if 0 else 0);be=math.radians(50-25*t);sw=.30*t**1.5
        th=.34-.17*t;s=np.linspace(0,1,n);s=.35*s+.65*(1-np.cos(s*math.pi))/2;up=[];lo=[]
        for q in s:
            w=max(.04,th*(4*q*(1-q))**.5);cam=.085*ch*4*q*(1-q)
            up.append((q-.5,cam+w/2));lo.append((q-.5,cam-w/2))
        sec=[(a*ch,b) for a,b in up]+[(a*ch,b) for a,b in lo[::-1]]
        rnd=0
        ring=[]
        for a,b in sec:
            # rounded tip corners: ends of the blade are pulled in near the rim
            aa=a*1;T_=aa*math.cos(be)-b*math.sin(be);Y_=aa*math.sin(be)+b*math.cos(be)
            f=th0+sw+T_/r;rr_=r-1.25*t**5*abs(2*a/ch)**3.4;ring.append((c[0]+rr_*math.cos(f),-20.45+Y_*.92,c[2]+rr_*math.sin(f)))
        R.append(ring)
    return loft(R)
def fan(c,ph):
    hub=rev([(0,HF),(1.15,HF),(1.3,HF+.08),(1.9,HF+.08),(2.0,HF),(3.5,HF),(3.95,HF+.14),(4.2,HF+.5),(4.28,-19.2),(4.05,-19.2),(3.95,HF+.65),(3.6,HF+.35),(1.0,HF+.35),(.9,-19.6),(0,-19.6)],c,yb,40)
    b=[blade(c,ph+2*math.pi*k/NB) for k in range(NB)]
    rb=[]
    for k in range(NB):
        e=ph+2*math.pi*k/NB+.2;q=lambda r,y:c+A(r*math.cos(e),y,r*math.sin(e));rb.append(hull(ball(q(.8,HF+.4),.08,4),ball(q(4.05,HF+.45),.08,4),ball(q(4.05,-19.5),.08,4),ball(q(.8,-19.8),.08,4)))
    bl=cut(union(b),[rod(c+A(0,-26,0),c+A(0,-15,0),3.95,40)])
    return paint(union([hub,bl]+rb),'dome')
sol=[cowl]+[s for s,_ in S]
for c,(s_,p),ph in zip(fc,S,(.35,.75)):sol+=motor(c,p)+[fan(c,ph)]
add('cooling_fans',sol,'plastic',tol=.014)
B=[]
for i,p,d in FB:
    s=p+d*TH;B+=[bolt(s,d,.577),paint(rod(p-d*1.1,s+d*.1,.3,14),'zinc'),paint(rod(p-d*1.3,p-d*1.1,.2,14,.3),'zinc')]
add('cooling_fans_bolts',B,'zinc',tol=.012)
finish()
import json
J={'radiator.cooling_fans.3':None,'radiator.cooling_fans.7':None};r2=lambda v:[round(float(x),4) for x in v]
o=json.load(open('/home/user/w/groups/cooling_fans/group.json'))
for i,p,d in FB:J[i]=dict(a='radiator',b='cooling_fans',type='face',open=False,on='',at=r2(p),dir=r2(d),size=size(i),by=['cooling_fans_bolts'],src='manual 6219')
J[peg]=dict(a='radiator',b='cooling_fans',type='face',open=False,on='',at=r2(at(peg)),dir=r2(axis(peg)),size=size(peg),by='rests',src='manual 6219')
for k,(i,p,d) in enumerate(FB,1):
    J[f'cooling_fans.bolts.{k}']=dict(a='radiator',b='cooling_fans_bolts',type='thread',on='',at=r2(p),dir=r2(d),size=.6,src='manual 6219')
    J[f'cooling_fans.bolt_seat.{k}']=dict(a='cooling_fans',b='cooling_fans_bolts',type='face',open=False,on='',at=r2(p+d*TH),dir=r2(d),size=1.4,by='itself',src='manual 6219')
json.dump(J,open('/home/user/w/groups/cooling_fans/anchors.json','w'),indent=1)
