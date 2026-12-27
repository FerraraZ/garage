"""Coolant reserve tank, blow moulded: stepped top, parting seam, foot, ear on the side wall, ear in front on a welded body bracket, snap cap with hose elbow, two bolts.
Places on neighbours come from the joints. cm, x+ driver's side, y+ rear, z+ up"""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('coolant_reservoir')
A3=lambda *v:np.array(v,float);Z3=A3(0,0,1)
m1,m2=at('body.coolant_reservoir.1'),at('body.coolant_reservoir.2');FL=m1[2]
nip,nd=at('coolant_reservoir.overflow_hose'),axis('coolant_reservoir.overflow_hose');nr=size('coolant_reservoir.overflow_hose')/2
wl,wn=at('body.coolant_reservoir.3'),axis('body.coolant_reservoir.3')          # rear ear on the side wall
fe,fn=at('coolant_reservoir_bracket.coolant_reservoir'),axis('coolant_reservoir_bracket.coolant_reservoir')   # front ear on the bracket
rl=at('body.coolant_reservoir_bracket')
CAP=A3(-61.55,8.15,-7.62)
def smax(k,*a):
    o=a[0]
    for b in a[1:]:o=-smin(-o,-b,k)
    return o
def pl(nx,ny,nz,p):
    n=A3(nx,ny,nz);n/=np.linalg.norm(n);p=A3(*p);return lambda q:(q-p)@n
def block(k,*ps):return lambda q:smax(k,*[p(q) for p in ps])
# ---------------- blown body
sides=[pl(-1,0,-.03,(-68.7,1,-11)),pl(-.58,-.81,-.02,(-64.6,-1.75,-11)),pl(0,-1,.07,(-55,-5.1,-14)),pl(1,0,.09,(-50.15,0,-13)),pl(.8,.6,.05,(-51.9,6.6,-14)),pl(1,.22,.05,(-54.4,11,-12))]
main=block(1.75,*sides,pl(0,1,0,(-60,12.6,0)),pl(-.05,-.07,1,(-60,0,-10.8)),pl(0,.0,-1,(-60,0,-17.9)))
top=block(.8,pl(-1,0,.12,(-68.0,8,-9.2)),pl(0,1,.05,(-60,13.1,-9)),pl(.05,0,1,(-61.5,8,-8.82)),pl(0,0,-1,(-60,8,-13)),
    pl(.12,-1,.25,(-63.5,4.6,-9.4)),pl(.5,-.8,.3,(-59.6,5.7,-9.5)),pl(1,.2,.3,(-55.2,11,-9.6)))
u=m2-m1;L=np.linalg.norm(u);u/=L;s=np.cross(u,Z3)                              # foot runs through both seats
q0=(m1+m2)/2
foot=block(1.5,pl(*(u+Z3*-.05),q0+u*(L/2+1.75)),pl(*(-u+Z3*-.05),q0-u*(L/2+1.75)),pl(*(s+Z3*-.07),q0+s*1.7),pl(*(-s+Z3*-.07),q0-s*1.7),pl(0,0,-1,(0,0,FL+.35)),pl(0,0,1,(0,0,-14)))
tongue=block(.8,pl(-1,-.07,0,(-70.7,14,0)),pl(.75,.66,0,(-67.2,13.9,0)),pl(0,0,1,(0,0,-9.85)),pl(0,0,-1,(0,0,-13.6)),pl(0,1,0,(0,15.7,0)),pl(0,-1,0,(0,9.5,0)))
fl=lambda a,b,r:f_chain([a,b],r)
items=[(main,.1),(top,.45),(foot,2.0),(tongue,1.6),
    (f_chain([(-66.5,5.0,-9.45),(-64.9,4.75,-9.3),(-62.6,4.95,-9.25),(-60.9,5.15,-9.25),(-59.6,5.95,-9.3),(-58.2,7.2,-9.45)],.32),.35),   # bead along the step
    (fl((-57.6,-6.35,-15.2),(-53.4,-6.3,-15.2),1.5),-.6),                      # shallow recess low in the front
    (fl((q0+Z3*-.2+s*1.0)-s*4,(q0+Z3*-.2)+s*4,1.0),-.6),                        # arch under the foot, leaves two seats
    (f_rev([(0,-4),(2.05,-4),(2.05,-1.1),(0,-1.1)],CAP,Z3),.7)]
LO,HI=(-71.3,-6.6,-28),(-48.6,16.4,-7.9)
body=field(items,LO,HI,.36,.05);skin=field(items,LO,HI,.36,.05,inset=-.075)
path=[(-59.9,-7),(-60.7,-2.4),(-61.7,-.4),(-61.35,.9),(-62.8,2.1),(-63.0,3.6),(-64.0,5.5),(-64.6,7),(-64.6,17)]
path=spline(path,5)
slab=union([hull(Z(-18.6,0,*a,.055,6),Z(-18.6,0,*b,.055,6)) for a,b in zip(path[:-1],path[1:])])
g=[cut(union([body,slab^skin]),[Z(CAP[2]-.98,2,*CAP[:2],3.0,44)])]
for p in(m1,m2):g.append(rev([(0,0),(1.24,0),(1.32,.08),(1.32,1.4),(0,1.6)],p,Z3,32))
# ---------------- rear ear: flat flange on the wall, stiffening edge towards the tank
ET=.45;oy=np.cross(Z3,wn)                                                      # along the wall, + to the rear
ear=lambda rs,d=0:disc_outline([(z,y,r-d) for z,y,r in rs],24)
E=[(.0,.0,1.1),(-2.1,.35,.6),(-2.4,-4.0,.45),(1.2,-4.0,.35),(.62,.55,.35)]
g.append(prism(ear(E),ET,wl,wn,Z3,.07) if np.cross(wn,Z3)@oy>0 else prism([(a,-b) for a,b in ear(E)][::-1],ET,wl,wn,Z3,.07))
g.append(rod(wl+wn*(ET-.03),wl+wn*(ET+.1),.92,28))
w=lambda y,z,h:wl+oy*y+Z3*z+wn*h
for z in(-1.75,):g.append(M.hull_points(np.array([w(y,z+d,h) for y,h in((-3.0,.1),(-3.0,2.6),(-.2,.1),(-.2,.6)) for d in(-.13,.13)])))
# ---------------- front ear: pinched plate, thicker at the root
fx=fe[0];fy=fe[1];FT=.5
pad=disc_outline([(fx+.72,fy+.75,.45),(fx+.88,fy-1.45,.45),(fx-4.6,fy+2.2,.4),(fx-4.6,fy-2.05,.3)],24)
g.append(prism(pad,FT,A3(0,0,fe[2]),Z3,(1,0,0),.07))
g.append(rod(fe+Z3*(FT-.03),fe+Z3*(FT+.08),.95,28))
root=M.hull_points(np.array([(x,y,z) for x,z in((fx-4.8,fe[2]),(fx-4.8,fe[2]+2.0),(fx-3.9,fe[2]+1.0),(fx-3.0,fe[2]+.3),(fx-3.0,fe[2])) for y in(fy-1.6,fy+1.6)]))
g.append(root)
# ---------------- neck and cap
r_=lambda pts,n=48:rev(pts,CAP,Z3,n)
g.append(r_([(0,-3),(2.1,-3),(2.1,-1.0),(2.3,-.96),(2.3,-.8),(2.1,-.74),(2.1,-.3),(0,-.3)],36))
g.append(r_([(0,-.5),(2.3,-.5),(2.3,-.78),(2.5,-.78),(2.58,-.7),(2.62,-.25),(2.55,-.06),(2.42,0),(2.26,0),(2.16,-.09),(1.75,-.09),(1.68,-.03),(0,-.03)],52))
for a in(15,75,135,195,255,315):                                               # raised marks round the rim
    t=math.radians(a);c=A3(math.sin(t),-math.cos(t),0);e=np.cross(Z3,c);g.append(hull(*[Z(CAP[2]-.12,CAP[2]+.07,*(CAP+c*1.9+e*k)[:2],.15,8) for k in(-.24,.24)]))
bk=A3(.3,1,0);bk/=np.linalg.norm(bk);sd=np.cross(bk,Z3)                        # finger lip behind
g.append(prism(disc_outline([(2.0,-.95,.2),(2.0,.95,.2),(3.15,-.42,.36),(3.15,.42,.36)],14),.2,CAP-Z3*.4,Z3,bk,.04))
g.append(rod(CAP+bk*3.38-sd*.4-Z3*.2,CAP+bk*3.38+sd*.4-Z3*.2,.12,10))
f=A3(-.45,-1,0);f/=np.linalg.norm(f);fs=np.cross(f,Z3)                         # strap to the button on the tank
q=lambda a,h,k=0:CAP+f*a+Z3*h+fs*k
BT=body.trim_by_plane((0,0,1),-14)
def topz(x,y):
    c=(Z(-14,0,x,y,.05,8)^body).bounding_box();return c[5]
bp=q(4.1,-.35);bz=topz(*bp[:2]);bp[2]=bz
sp=[]
for a,h,k in((2.4,-.45,0),(2.75,-.5,0),(3.0,-.72,-.05),(3.25,-1,-.1),(3.5,-3,-.18),(3.72,-3,-.25),(3.9,-3,-.3)):
    p_=q(a,h,k);p_[2]=max(p_[2],topz(*p_[:2])+(.12 if a<3.6 else .3));sp.append(p_)
for a,b in zip(sp[:-1],sp[1:]):g.append(hull(rod(a-fs*.24,a+fs*.24,.085,8),rod(b-fs*.24,b+fs*.24,.085,8)))
g.append(rev([(.2,.2),(.58,.2),(.64,.27),(.58,.4),(.2,.4)],bp,Z3,22))
g.append(rev([(0,-.5),(.26,-.5),(.26,.42),(.36,.46),(.3,.6),(.12,.66),(0,.66)],bp,Z3,18))
# elbow out of the cap, nipple into the hose
b0=nip-nd*1.15;b0=A3(b0[0]-.05,b0[1],0)
g.append(rev([(0,-.2),(1.0,-.2),(1.0,.0),(.92,.07),(0,.07)],A3(b0[0],b0[1],CAP[2]),Z3,28))
g.append(pipe([A3(b0[0],b0[1],CAP[2]-.1),A3(b0[0]+.02,b0[1],CAP[2]+.32),nip-nd*.6,nip-nd*.1],nr*1.08,18,6))
g.append(rev([(0,-.4),(nr*1.08,-.4),(nr*1.08,-.06),(nr*.88,-.02),(nr*.86,.3),(nr*.92,.4),(nr*.76,.62),(nr*.5,.64),(nr*.5,.45),(0,.45)],nip,nd,20))
# ---------------- raised print on the tank
def on(s,x,y,h,rr,dp=.09):
    """lettering that follows the top: each letter sits on the surface below it"""
    rr=A3(*rr,0);rr/=np.linalg.norm(rr);up=np.cross(Z3,rr);o=[];adv=h*.92;n=len(s)
    for i,c in enumerate(s):
        if c==' ':continue
        p=A3(x,y,0)+rr*adv*(i-(n-1)/2);a,b,c0=[topz(*(p+d)[:2]) for d in(rr*.3,up*.3,A3(0,0,0))];nn=np.cross(rr*.3+Z3*(a-c0),up*.3+Z3*(b-c0));p[2]=c0;nn/=np.linalg.norm(nn)
        o.append(text(c,p-nn*.03,nn,up,h,'cloud',dp))
    return o
RD=(.1,1)
g+=on('BP8J',-55.41,3.55,1.1,RD,.13)+on('BP8J',-55.45,3.55,1.1,RD,.13)+on('COOLANT',-56.5,-.35,.62,RD,.12)+on('ONLY',-55.55,-1.1,.62,RD,.12)
def side(s,y,z,h,dp=.09):
    """on the driver's side face, read from that side"""
    o=[];adv=h*.95;fx_=lambda y,z:(X(-54,-47,y,z,.05,8)^body).bounding_box()[3];e=h*.3
    for i,c in enumerate(s):
        yy=y+adv*(i-(len(s)-1)/2);x=fx_(yy,z);nn=np.cross(A3((fx_(yy+e,z)-fx_(yy-e,z))/2/e,1,0),A3((fx_(yy,z+e)-fx_(yy,z-e))/2/e,0,1));nn/=np.linalg.norm(nn)
        o.append(text(c,A3(x,yy,z)-nn*.0,nn,Z3,h,'cloud',dp+.01))
    return o
def level(y0,y1,z):
    ps=[A3((X(-54,-47,y,z,.05,8)^body).bounding_box()[3],y,z) for y in np.linspace(y0,y1,6)];return [hull(ball(a,.075,8),ball(b,.075,8)) for a,b in zip(ps[:-1],ps[1:])]
g+=side('FULL',-1.7,-12.0,.8)+level(-3.6,.5,-12.75)+side('LOW',-2.2,-15.0,.8)+level(-3.6,.2,-15.75)+side('>PP<',3.0,-13.6,.5)
tk=union(g)
tk=cut(tk,[paint(rod(wl-wn,wl+wn*2,.36,18),'bore'),paint(rod(fe-Z3,fe+Z3*2,.36,18),'bore')])
add('coolant_reservoir',tk,'cloud',ang=38,tol=.008)
# ---------------- body bracket under the front ear: foot on the rail, web, top flange, side flanges
BT_=.22;zt=fe[2]-0;zb=rl[2];x0=fx-1.15;xw=rl[0]+.55-1.5
def plate(ps,h,p,d,up):return prism(ps,h,p,d,up,.04)
bk_=[plate(disc_outline([(fx-.55,fy+.85,.5),(fx-.55,fy-1.2,.5),(rl[0]-1.05,fy-1.45,.2),(rl[0]-1.05,fy+1.1,.2)],16),BT_,A3(0,0,zt-BT_),Z3,(1,0,0)),
     plate([(zb,1.9-rl[1]),(zb,-1.9-rl[1]),(zt,-1.3-fy),(zt,1.65-fy)],BT_,A3(rl[0]-1.2,0,0),(1,0,0),Z3),
     plate(disc_outline([(rl[0]-1.05,rl[1]-1.7,.2),(rl[0]-1.05,rl[1]+1.7,.2),(rl[0]+1.05,rl[1]-1.4,.45),(rl[0]+1.05,rl[1]+1.4,.45)],16),BT_,A3(0,0,zb),Z3,(1,0,0))]
xx=rl[0]-1.2
def tri(ps,t=.2):return M.hull_points(np.array(ps))
for sg in(-1,1):
    y0=rl[1]+sg*1.8;y1=(fy+1.2) if sg>0 else (fy-1.55)
    bk_.append(M.hull_points(np.array([(x,y+d,z) for y,z,xs in((y0,zb+.05,(xx,xx+1.7)),(y0+(y1-y0)*.35,zb+(zt-zb)*.35,(xx,xx+.8)),) for x in xs for d in(-.1,.1)])))
    bk_.append(M.hull_points(np.array([(x,y+d,z) for y,z,xs in((y0+(y1-y0)*.33,zb+(zt-zb)*.33,(xx,xx+.8)),(y1,zt-.05,(xx,xx+.75))) for x in xs for d in(-.1,.1)])))
bk_.append(hull(rod((xx+.2,fy,zb+2.4),(xx+.38,fy,zb+2.4),.5,14,.36),rod((xx+.2,fy,zt-2.6),(xx+.38,fy,zt-2.6),.5,14,.36)))   # pressed bead
NB=fe-Z3*BT_
bk_.append(rod(NB+Z3*.03,NB-Z3*.62,.62,6))
for a,b in((-.8,-1.3),(-.8,1.3),(.7,0)):bk_.append(rev([(0,.15),(.34,.15),(.34,.25),(.22,.31),(0,.33)],A3(rl[0]+a,rl[1]+b,zb),Z3,14))
bb=cut(union(bk_),[paint(rod(fe-Z3*2,fe+Z3,.29,16),'bore')])
add('coolant_reservoir_bracket',bb,'body')
# ---------------- bolts
hr=wl+wn*(ET+.1);hf=fe+Z3*(FT+.08)
bo=lambda h,d,l:[bolt(h,d,.56,washer=1.5),rod(h-d*l,h-d*(l-.2),.22,14,.3),rod(h-d*(l-.2),h+d*.1,.3,14)]
add('coolant_reservoir_bolts',bo(hr,wn,1.9)+bo(hf,Z3,1.75),'zinc')
finish()
