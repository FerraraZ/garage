"""Windshield washer tank, blow moulded in two halves: body with shoulder, hump, filler neck and snap cap, pump pocket with the washer motor in its grommet, rear arm with the ear, one bolt.
Places on neighbours come from the joints. cm, x+ driver's side, y+ rear, z+ up"""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('washer_tank')
A3=lambda *v:np.array(v,float);Z3=A3(0,0,1)
mt,mn=at('body.washer_tank'),axis('body.washer_tank')
nip,nd=at('washer_tank.washer_hose'),axis('washer_tank.washer_hose');nr=size('washer_tank.washer_hose')/2
WALL=mt[1];CAP=A3(33.2,41.5,-2.45)
# ---------------- blown body
def smax(k,*a):
    o=a[0]
    for b in a[1:]:o=-smin(-o,-b,k)
    return o
def pl(nx,ny,nz,p):
    n=A3(nx,ny,nz);n/=np.linalg.norm(n);p=A3(*p);return lambda q:(q-p)@n
def block(k,*ps):return lambda q:smax(k,*[p(q) for p in ps])
main=block(2.0,
    pl(-1,0,-.055,(28.5,40,-12)),pl(1,0,-.02,(40.2,40,-13)),            # sides, with draft
    pl(0,-1,-.03,(34,33.3,-14)),pl(0,1,0,(34,45.9,-14)),                 # front, rear
    pl(1,1,0,(38.9,41.9,0)),pl(-1,-.9,0,(29.6,33.9,0)),                  # corners rear right, front left
    pl(-.5,-.62,-.6,(32.6,33.6,-18.9)),pl(0,0,-1,(34,40,-22.9)),         # sloping corner, bottom
    pl(.62,0,1,(36.0,40,-3.9)),pl(0,-.42,1,(34,38,-4.0)),pl(0,.1,1,(34,42,-4.2)))
hump=block(1.5,pl(-1,0,-.055,(28.5,40,-12)),pl(0,1,.03,(30,47.1,-6)),pl(1,-.2,.1,(32.7,45.6,-5)),pl(0,-.38,1,(30,45.6,-2.75)),pl(0,-1,0,(30,38,0)),pl(0,-.4,-1,(30,45.9,-14)))
arm=block(1.0,pl(-1,0,0,(28.95,48,0)),pl(1,0,0,(31.6,48,0)),pl(0,.16,1,(30,54,-15.1)),pl(0,-.3,-1,(30,54,-19.4)),pl(0,1,0,(30,55.9,0)),pl(0,-1,0,(30,43,0)))
MX,MY=nip[0]-1.42,nip[1]-.45;MZ=nip[2]-1.95                             # washer motor: axis and lower end
pocket=block(1.1,pl(-1,0,0,(MX-2.05,40,0)),pl(0,-1,0,(38,MY-2.2,0)),pl(0,1,0,(38,MY+2.15,0)),pl(0,0,1,(38,40,-13.0)))
def flute(a,b,r):return f_chain([a,b],r)
items=[(main,.1),(hump,1.6),(arm,1.5),(pocket,-.7),
    (flute((37.0,32.35,-14.6),(37.0,32.3,-26),1.45),-.45),(flute((27.35,39.6,-9.5),(28.15,39.6,-26),1.5),-.5),(flute((27.35,43.0,-9.5),(28.1,43.0,-15),1.3),-.5),
    (f_chain([(30.5,31.9,-12.4),(34,31.95,-12.9),(38.6,32.1,-12.3),(41.1,33.6,-12.1),(41.6,36,-12.0),(41.5,40,-11.4)],1.42),-.6),
    (flute((33.6,46.9,-9),(33.6,46.9,-26),1.5),-.5),
    (f_rev([(0,-7),(2.75,-7),(2.75,-2.9),(0,-2.9)],(CAP[0],CAP[1],0),Z3),.9)]
LO,HI=(26.6,32.3,-24),(41.4,56.2,-1.4)
body=field(items,LO,HI,.35,.055)
seam=field(items,LO,HI,.35,.055,inset=-.075)
# parting line, thickened ridge where the mould halves met
path=[(30.35,31),(30.1,38),(29.25,44.2),(29.25,46.5),(30.25,48.5),(30.25,57)]
slab=union([hull(Z(-26,0,*a,.055,6),Z(-26,0,*b,.055,6)) for a,b in zip(path[:-1],path[1:])])
clear=Z(CAP[2]-1.45,2,*CAP[:2],3.62,48)
over=M.cube((30,5,40)).translate((20,WALL,-35))
tank=cut(union([body,slab^seam]),[clear,over])
g=[tank]
# pinched tab on the seam, behind the hump
g.append(prism(disc_outline([(-1.4,-.35,.08),(-1.4,.35,.08),(.8,-.25,.08),(.8,.25,.08)],8),.34,(29.0,45.6,-2.9),(1,0,0),(0,0,1),.05))
# ear: flat pinched flange on the wall, stiffened at the edge
ET=.5;ez=mt[2]
ear=disc_outline([(1.05,0,1.05),(-1,-.95,.32),(-1,1.05,.32),(-6.4,-.8,.4),(-6.4,.9,.4)],28)
g.append(prism(ear,ET,(mt[0],WALL,ez),mn,Z3,.08))
g.append(prism(disc_outline([(0,0,.93)],28),.12,(mt[0],WALL-ET+.02,ez),mn,Z3,.05))
for s in(-1,1):
    x=mt[0]+(1.18 if s>0 else -1.05);g.append(M.hull_points(np.array([(x+d,y,z) for d in(-.1,.1) for y,z in((WALL-.1,-13.7),(WALL-ET-.1,-13.7),(WALL-.1,-17),(WALL-3.4,-16.2))])))
# neck: collar below the cap
nz=lambda r,h:(r,CAP[2]+h)
g.append(rev([nz(0,-3),nz(2.75,-3),nz(2.75,-1.75),nz(3.3,-1.68),nz(3.36,-1.6),nz(3.36,-1.45),nz(3.3,-1.38),nz(2.8,-1.34),nz(2.8,-.3),nz(0,-.3)],(CAP[0],CAP[1],0),Z3,40))
# ---------------- cap: rolled edge, sunk middle, finger tab behind, strap in front
r_=lambda r,h:(r,h)
g.append(rev([(0,-.6),(3.0,-.6),(3.0,-1.15),(3.32,-1.15),(3.4,-1.05),(3.42,-.35),(3.36,-.12),(3.2,0),(2.98,0),(2.86,-.1),(0,-.06)],CAP,Z3,52))
up=A3(-.1,1,0);up/=np.linalg.norm(up);sd=np.cross(up,Z3)
g.append(prism(disc_outline([(3.0,-1.15,.2),(3.0,1.15,.2),(4.25,-.6,.32),(4.25,.6,.32)],16),.22,CAP-Z3*.42,Z3,up,.05))
g.append(rod(CAP+up*4.2-sd*.55-Z3*.22,CAP+up*4.2+sd*.55-Z3*.22,.13,10))
f=A3(.13,-1,0);f/=np.linalg.norm(f);fs=np.cross(f,Z3)
sp=[(3.15,-.2),(3.55,-.35),(3.72,-.8),(3.72,-1.75),(3.5,-2.05)]
for a,b in zip(sp[:-1],sp[1:]):
    q=lambda c,s:CAP+f*c[0]+Z3*c[1]+fs*s
    g.append(hull(rod(q(a,-.62),q(a,.62),.11,8),rod(q(b,-.62),q(b,.62),.11,8)))
g.append(hull(rod(CAP+f*2.6-Z3*1.85-fs*.5,CAP+f*2.6-Z3*1.85+fs*.5,.2,8),rod(CAP+f*3.6-Z3*1.85-fs*.5,CAP+f*3.6-Z3*1.85+fs*.5,.12,8)))
# raised picture on the cap: windshield with jet, wording under it
CT=CAP-Z3*.08;pt=lambda a,b:CT+sd*a+up*b
def line(ps,r=.055):return [hull(Z(CT[2]-.05,CT[2]+.07,*pt(*a)[:2],r*1.4,6),Z(CT[2]-.05,CT[2]+.07,*pt(*b)[:2],r*1.4,6)) for a,b in zip(ps[:-1],ps[1:])]
arc=lambda r,a0,a1,cy,n=9:[(r*math.sin(t),cy+r*math.cos(t)) for t in np.radians(np.linspace(a0,a1,n))]
a1=arc(3.1,-38,38,-1.55);a2=arc(1.75,-38,38,-1.35,7)
g+=line(a1)+line(a2)+line([a1[0],a2[0]])+line([a1[-1],a2[-1]])
g+=line([(0,.0),(0,.95)])+line(arc(.42,-80,-5,.93,4))+line(arc(.42,80,5,.93,4))
g+=[text('WASHER',pt(0,-.72),Z3,up,.5,'cloud',.07),text('FLUID ONLY',pt(0,-1.45),Z3,up,.42,'cloud',.07)]
# print on the front wall
def printed(s,x,z,h):
    t=text(s,(x,33.3,z),(0,-1,0),(0,0,1),h,'dark',3.0);return t
g.append(paint((printed('A',32.45,-7.5,.72)+printed('NC7',34.0,-7.95,.46))^tank.translate((0,-.02,0)),'dark'))
# ---------------- washer motor in its grommet
c=lambda z,dx=0,dy=0:A3(MX+dx,MY+dy,z)
GX=MX-2.05;gz=MZ+2.9
g.append(paint(rev([(0,-.5),(.72,-.5),(.8,-.3),(.72,0),(1.08,.0),(1.12,.08),(1.12,.26),(1.02,.36),(.6,.36),(0,.36)],(GX,MY,gz),(1,0,0),28),'rubber'))
mo=[rev([(0,0),(1.05,0),(1.2,.12),(1.2,.95),(1.27,1.0),(1.27,1.18),(1.2,1.23),(1.2,4.0),(1.3,4.05),(1.3,4.4),(1.2,4.52),(0,4.52)],c(MZ),Z3,28),
    X(GX+.2,MX,MY,gz,.5,20),X(GX+.55,MX,MY,gz,.68,20)]
q=lambda h:nip+nd*h
mo.append(rev([(0,-1.6),(nr*1.05,-1.6),(nr*1.05,-.12),(nr*.86,-.05),(nr*.86,.5),(nr*1.0,.62),(nr*.8,.95),(nr*.5,.98),(nr*.5,.7),(0,.7)],nip,nd,14))
for a in(35,95,155,-85):                                                 # crush ribs round the lower end
    t=math.radians(a);mo.append(rod(c(MZ+1.2,1.2*math.cos(t),1.2*math.sin(t)),c(MZ+4.1,1.2*math.cos(t),1.2*math.sin(t)),.08,6))
top=MZ+4.5;rr=lambda a,b,r:disc_outline([(s*(a-r),u*(b-r),r) for s in(-1,1) for u in(-1,1)],12)
mo.append(prism(rr(.62,.95,.2),.75,c(top-.05),Z3,(1,0,0),.05))
g.append(paint(union(mo),'metalblk'))
g+=[paint(prism(rr(.72,1.05,.18),.95,c(top+.4),Z3,(1,0,0),.07),'connector'),paint(hull(rod(c(top+.35,.72,-.25),c(top+.35,.72,.25),.09,8),rod(c(top+1.2,.86,-.25),c(top+1.2,.86,.25),.08,8)),'connector')]
g+=[paint(union([rod(c(top+1.3,0,s),c(top+1.42,0,s),.2,10),pipe([c(top+1.3,0,s),c(top+1.55,.1,s),c(top+1.75,.55,s*.8),c(top+1.75,1.15,s*.7)],.11,6,2)]),'rubbersh') for s in(-.42,.42)]
tk=union(g)
tk=cut(tk,[paint(Y(WALL-3,WALL+1,mt[0],ez,.36,20),'bore')])
add('washer_tank',tk,'cloud',ang=38,tol=.008)
# ---------------- bolt
hd=mt+mn*(ET+.1);add('washer_tank_bolt',[bolt(hd,mn,.58),rod(mt-mn*1.4,mt-mn*1.2,.22,14,.3),rod(mt-mn*1.2,hd+mn*.1,.3,14)],'zinc')
finish()
