"""Thermostat housing, thermostat, gasket, cover, bolt and nut, coolant tee: pages 1999 and 6207, photos 0216 0218 0224"""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('thermostat')
CAST='castiron'                                                              # warm grey, fine grain, as in photo 0218
F=(0,-1,0);UP=(1,0,0)                                                        # outlines below are (x, z) on a plane that faces forward
NUT=at('thermostat_cover.bolts.1');BOLT=at('thermostat_cover.bolts.2')
CX,_,CZ=at('thermostat_housing.thermostat_gasket');YH=at('thermostat_housing.thermostat_gasket')[1];YC=at('thermostat_cover.thermostat_gasket')[1];YB=NUT[1]
SEAT=at('thermostat_housing.thermostat')[1]
A=np.array((CX,0,CZ))
plate=lambda pts,y0,y1,bev=0:prism(pts,y0-y1,(0,y0,0),F,UP,bev)               # y0 = rear, y1 = front
# ---------------- gasket: the outline of page 6207, traced; bolts 45 degrees off vertical in the car
OUT=[(-4.99,-22.28),(-5.07,-22.15),(-5.06,-21.78),(-4.71,-21.14),(-4.63,-20.87),(-4.68,-19.42),(-4.57,-18.43),(-4.37,-17.84),(-4.17,-17.42),(-3.71,-16.76),(-3.32,-16.38),(-2.58,-15.94),(-2.01,-15.71),(-1.4,-15.58),(-.73,-15.57),
 (1.93,-15.84),(2.48,-16.03),(3.17,-16.4),(3.21,-16.54),(3.19,-16.9),(2.84,-17.57),(2.77,-17.79),(2.94,-19.25),(2.93,-19.81),(2.78,-20.53),(2.57,-21.07),(2.3,-21.51),(1.88,-22.01),(1.36,-22.46),(.72,-22.81),(.35,-22.94),(-.17,-23.06),(-.93,-23.09),(-3.57,-22.93),(-3.94,-22.83)]
OUT=[(x-(-.875)+CX,z+19.375+CZ) for x,z in OUT]
g=paint(plate(OUT,YH,YC),'teal')
g=cut(g,[Y(YH+1,YC-1,CX,CZ,2.8,72)]+[Y(YH+1,YC-1,p[0],p[2],.46,24) for p in(NUT,BOLT)])
add('thermostat_gasket',g,'teal',tol=.001)
# ---------------- cover
R=3.8;corner=lambda p,r=.95:(p[0]+(.4 if p[0]>CX else -.4),p[2]+(.4 if p[2]>CZ else -.4),r)
def outline(grow=0,n=40):return disc_outline([(CX,CZ,R+grow)]+[(x,z,r+grow) for x,z,r in map(corner,(NUT,BOLT))],n)
HO=at('thermostat_cover.upper_radiator_hose');HD=axis('thermostat_cover.upper_radiator_hose')
END=HO+HD*2.55
way=[(CX+.35,-10.2,-18.75),(-2.4,-11.55,-17.95),HO-HD*.4]                     # neck, comes in on the upper half of the dome
body=lambda ext:[(f_chain([(CX,-7.0,CZ),(CX+.12,-8.9,CZ-.02)],[2.95,2.9]),.1),(f_chain(way+ext,[1.9,1.97]+[1.95]*(1+len(ext))),.75),(f_chain([(CX,-6.2,CZ),(CX,-7.4,CZ)],[3.05,2.98]),.3)]
fl=(f_prism(outline(-.02),1.05,(0,YC,0),F,UP,.16),.55)
boss=[(f_chain([(p[0],-7.0,p[2]),(p[0],YB+.45,p[2])],.98),.35) for p in(NUT,BOLT)]
lo,hi=(-8,-15.2,-24),(4,-6.0,-14)
dent=lambda r:[(f_chain([(p[0],YB,p[2]),(p[0],-12,p[2])],r),-.5) for p in(NUT,BOLT)]                    # the dome steps back round the bolt heads
solid_=field(body([HO+HD*.1])+dent(1.0)+[fl]+boss,lo,hi,.125,.016)
inner=field(body([HO+HD*4])+dent(1.02),(-9,-15.2,-24),(4,-5.6,-14),.2,.03,inset=.42)
nip=rev([(0,-.6),(1.94,-.6),(1.92,-.12),(1.86,0),(1.86,1.72),(1.9,1.8),(1.99,1.98),(1.99,2.08),(1.9,2.26),(1.82,2.34),(1.8,2.5),(1.76,2.55),(0,2.55)],HO,HD,56)
c=paint(union([solid_,nip,plate(outline(-.05),YC,YC-.5,.03)]),CAST)
cutm=[paint(Y(-4,YC,CX,CZ,9,8),'alu'),paint(union([inner,Y(-6,-7.1,CX,CZ,2.4,64),rod(HO-HD*.8,END+HD,1.5,40)]),CAST)]
for p in(NUT,BOLT):cutm+=[paint(Y(YB,YB-4,p[0],p[2],1.0,36),'alu'),paint(Y(-6,-9,p[0],p[2],.45,20),'bore')]
c=cut(c,cutm)
for a_,b_ in(((-9.3,-19.05),(-9.75,-19.95)),):                                # ground-off sprue on the driver's side of the dome
    e=[max((c^rod((0,y,z),(5,y,z),.03,6)).bounding_box()[3] for _ in(0,)) for y,z in(a_,b_)];p,q_=[np.array((x,*k)) for x,k in zip(e,(a_,b_))]
    n_=np.array((.9,-.43,-.06));c=c+paint(hull(rod(p-n_*.35,p+n_*.05,.3,20),rod(q_-n_*.35,q_+n_*.05,.36,20)),CAST)
add('thermostat_cover',c,CAST,tol=.009)
# ---------------- housing: flange with the square lug for the tee, chamber, neck into the head
NK=at('cylinder_head.thermostat_housing');TJ=at('thermostat_housing.coolant_tee');TD=axis('thermostat_housing.coolant_tee')
XL=TJ[0];ho=disc_outline([(CX,CZ,R+.04)]+[(x,z,r+.02) for x,z,r in map(corner,(NUT,BOLT))],40)
flange=union([plate(ho,-5.5,YH,.07),plate([(0,-20.75),(XL-.12,-20.75),(XL,-20.87),(XL,-22.83),(XL-.12,-22.95),(0,-22.95)],-5.5,YH,.05)])
can=[(f_chain([(CX,-5.7,-19.1),(CX,-3.7,-18.95),(CX+.1,-3.0,-18.4)],[2.62,2.58,2.4]),.1),(f_chain([(CX+.1,-3.0,-18.2),(NK[0],-1.7,NK[2]-.35),(NK[0],-1.0,NK[2])],[2.2,1.72,1.5]),.9),
 (f_rev([(0,0),(.72,0),(.72,1.15),(0,1.15)],(BOLT[0],-5.35,BOLT[2]),(0,1,0),.1),.5),                                             # boss of the bolt hole
 (f_chain([(XL-.6,-5.2,-18.45),(XL-1.7,-5.0,-18.5)],.62),.5),                                                     # side boss with the spare hole
 (f_chain([TJ+np.array((-.8,.35,.6)),TJ+np.array((-1.9,.8,.7))],[.72,.75]),.5),                                                # round the tee
]
hb=field(can,(-5,-6.2,-23),(3.9,-.6,-14),.13,.018)
hb=cut(hb,[Y(-5.5,-9,CX,CZ,9,8),Z(-21.6,-24,CX,-3,9,8)])
neck=rev([(0,-1.4),(1.5,-1.4),(1.52,1.2),(1.585,1.3),(1.585,1.8),(1.585,3.35),(1.5,3.45),(1.5,3.85),(1.42,3.93),(0,3.93)],(NK[0],0,NK[2]),(0,1,0),48)
h=paint(union([hb,flange,neck,X(1.4,XL-.02,-5.0,-18.45,.62,28)]),CAST)
SP=(-5.37,-13.645);w=np.array((NK[0]-SP[0],0,NK[2]-SP[1]));w/=np.linalg.norm(w);nk=np.array((NK[0],0,NK[2]));q=lambda y,o=0:nk+w*o+np.array((0,y,0))
cuts=[paint(Y(SEAT,YH-1,CX,CZ,2.76,72),'alu'),paint(plate(disc_outline([(CX,CZ,9)]),YH,YH-3),CAST),
 paint(union([Y(-5.75,-6.4,CX,CZ,2.38,48),hull(Y(-5.6,-5.8,CX,-19.15,2.16,48),Y(-3.6,-3.7,CX,-19.0,2.08,48)),hull(Y(-3.6,-3.7,CX,-18.9,1.95,40),rod(q(-1.6),q(-1.5),1.1,40)),rod(q(-1.7),q(-1.05),1.1,32),rod(q(-1.2,.45),q(3.5,.45),.62,28),rod(q(3.3),q(5),1.15,36)]),CAST),
 paint(Y(-.75,3.08,SP[0],SP[1],4.88,72),CAST)]                                                              # room for the camshaft sprocket
cuts+=[paint(Y(-4.0,YH-1,BOLT[0],BOLT[2],.41,20),'bore'),paint(X(XL-1.3,XL+1,-5.0,-18.45,.36,20),'bore'),paint(X(XL-.12,XL+1,-5.0,-18.45,.36,20,.6),CAST)]
stud=[paint(Y(-5.7,YB+.3,NUT[0],NUT[2],.38,18),'zinc'),thread((NUT[0],YB+.35,NUT[2]),(NUT[0],YB-1.02,NUT[2]),.385,.125,'zinc',12)]
stud=[cut(union(stud),[Y(YB-.95,YB-2,NUT[0],NUT[2],2,8)])]
import bpy
with bpy.data.libraries.load('/home/user/w/base/live.blend') as(l_,k_):k_.objects=['timing_backplate']
bp=k_.objects[0];bp=csg.solid(bp).transform(np.array(bp.matrix_world)[:3])^M.cube((4.4,2.2,4.4)).translate((NK[0]-2.2,1.2,NK[2]-2.2))
h=cut(h,[paint(bp.simplify(.02).minkowski_sum(M.sphere(.09,6)),CAST)]+cuts);h=max(h.decompose(),key=lambda k:k.volume())       # air round the timing backplate
add('thermostat_housing',union([h]+stud),CAST,tol=.005)
# ---------------- one bolt, one nut
def hexa(p,h0,h1,r):
    """hexagon with turned corners"""
    p=np.array(p,float);d=np.array(F,float);e=(h1-h0)*.2;return rod(p+d*h0,p+d*h1,r,6)^rev([(0,h0),(r*1.01,h0),(r*1.01,h1-e),(r*.8,h1),(0,h1)],p,d,36)
b=[Y(YB,YB-.1,BOLT[0],BOLT[2],1.0,40),Y(YB-.1,YB-.24,BOLT[0],BOLT[2],1.0,40,.78),hexa(BOLT*(1,0,1)+(0,YB,0),.15,.92,.72)]
b=cut(union(b),[rod((BOLT[0],YB-.885,BOLT[2]),(BOLT[0],YB-1.2,BOLT[2]),.47,28,.6)])
b=paint(union([b,Y(YB+.05,-7.0,BOLT[0],BOLT[2],.37,18).translate((0,0,0)),Y(YB-.05,-6.9,BOLT[0],BOLT[2],.37,18),thread((BOLT[0],-6.95,BOLT[2]),(BOLT[0],-4.2,BOLT[2]),.385,.19,'zinc',10)]),'zinc')
n=cut(union([Y(YB,YB-.06,NUT[0],NUT[2],.68,32),hexa(NUT,.05,.68,.75)]),[Y(YB+1,YB-2,NUT[0],NUT[2],.385,18),Y(YB-.6,YB-.8,NUT[0],NUT[2],.38,18,.5)])
add('thermostat_cover_bolts',union([b,paint(n,'zinc')]),'zinc')
# ---------------- tee: bent tube with a brazed branch
BO=at('coolant_tee.bypass_hose');BD=axis('coolant_tee.bypass_hose');TO=at('coolant_tee.throttle_body_hose');TT=axis('coolant_tee.throttle_body_hose')
def tube(ps,r,k=6):return pipe(ps,r,28,k)
main=[TJ-TD*.2,TJ,TJ*.45+BO*.55-BD*.05,BO+BD*.5,BO+BD*1.3]
rB,rT=.7,.47
def tip(p,d,r,l):return rev([(0,l-.8),(r,l-.8),(r,l-.55),(r+.03,l-.4),(r+.03,l-.32),(r,l-.16),(r-.03,l-.03),(r-.06,l),(0,l)],p,d,28)
branch=[TO-TT*1.55,TO-TT*.75,TO-TT*.1,TO+TT*.5]
o=[tube(main,lambda t:np.interp(t,[0,.25,.45,1],[.46,.5,.68,.7])),tip(BO,BD,rB,1.9),tube(branch,rT),tip(TO,TT,rT,1.15),
 rev([(0,-1.0),(.56,-1.0),(.6,-.88),(.56,-.72),(rT+.01,-.6),(0,-.6)],TO,TT,28)]                                      # collar and braze round the branch
t=cut(paint(union(o),'zinc'),[paint(union([tube([BO+BD*.2,BO+BD*1,BO+BD*2.4],rB-.1),tube([TO-TT*.1,TO+TT*.7,TO+TT*2],rT-.09)]),'bore')])
add('coolant_tee',t,'zinc')
# ---------------- thermostat: flange with rubber edge in the recess, frame and point to the front, wax element and spring to the rear
a=(CX,0,CZ);P=lambda pts,n=40:rev(pts,a,(0,-1,0),n)                             # heights = -y
s=-SEAT;e=-YC
ring_=paint(P([(2.42,s),(2.66,s),(2.72,s+.07),(2.72,e-.07),(2.66,e),(2.42,e)],48),'rubber')
disc=P([(1.35,s+.1),(2.5,s+.1),(2.5,s+.24),(1.75,s+.24),(1.62,s+.42),(1.45,s+.42),(1.35,s+.3)],48)
valve=P([(0,s-.02),(1.5,s-.02),(1.5,s+.1),(1.38,s+.2),(.62,s+.42),(.5,s+.62),(.3,s+.62),(.3,s+.75),(0,s+.75)])
arch=[]
for k in(-1,1):arch.append(pipe([(CX+k*1.55,-(s+.2),CZ),(CX+k*1.42,-(s+.75),CZ),(CX+k*.85,-(s+1.2),CZ),(CX+k*.2,-(s+1.4),CZ)],.17,10,5))
point=P([(0,s+.7),(.13,s+.7),(.13,s+1.2),(.42,s+1.22),(.42,s+1.42),(.27,s+1.55),(.09,s+1.95),(0,s+1.97)],24)
wax=paint(P([(0,s-2.05),(.5,s-2.05),(.58,s-1.97),(.58,s-1.2),(.66,s-1.12),(.66,s-.4),(.75,s-.3),(.75,s+.1),(0,s+.1)],32),'brass')
th=np.linspace(0,2*math.pi*3.75,48);spring=pipe([(CX+1.12*math.cos(v)*(1-.012*v),-(s-.12-1.15*v/th[-1]),CZ+1.12*math.sin(v)*(1-.012*v)) for v in th],.085,6,raw=True)
foot=P([(.5,s-1.42),(1.35,s-1.42),(1.35,s-1.32),(1.05,s-1.18),(.5,s-1.18)],36)
legs=[hull(rod((CX+dx-.02,-(s+.14),CZ+k*1.72),(CX+dx+.02,-(s+.14),CZ+k*1.72),.07,8),rod((CX+dx-.02,-(s-1.34),CZ+k*1.27),(CX+dx+.02,-(s-1.34),CZ+k*1.27),.07,8)) for k in(-1,1) for dx in(-.3,.3)]
legs=[hull(legs[0],legs[1]),hull(legs[2],legs[3])]
pin=[rod((CX,-(s-.15),CZ+2.08),(CX,-(s+.45),CZ+2.08),.09,12),ball((CX,-(s+.45),CZ+2.08),.15,12),ball((CX,-(s-.15),CZ+2.08),.13,10)]
add('thermostat',union([ring_,paint(union([disc,valve,point,spring,foot]+arch+legs+pin),'steel'),wax]),'steel')
finish()
