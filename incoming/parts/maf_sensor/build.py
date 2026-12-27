"""Mass air flow sensor: tube with honeycomb and sensing element, flange with two screws to the air cleaner, electronics case with snapped-on lid and
connector, neck for air hose No. 1. All places on neighbours come from the joints. cm, x+ driver's side, y+ rear, z+ up"""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('maf_sensor')
A3=lambda *v:np.array(v,float)
maf,F=at('air_box.maf_sensor'),axis('air_box.maf_sensor')          # F: out of the air cleaner, to the front
hose,D=at('maf_sensor.air_hose_1'),axis('maf_sensor.air_hose_1')   # D: into the hose
UX=A3(1,0,0);Z3=A3(0,0,1)
SCR=[maf+UX*s*4.2 for s in(-1,1)]
RO,RI,RN=3.28,2.95,3.2;FT=.62
box=lambda lo,hi:M.cube(tuple(float(b-a) for a,b in zip(lo,hi))).translate(tuple(float(a) for a in lo))
# ---------------- tube: straight out of the flange, a slight bend to the axis of the hose
AXL=[maf,maf+F*.7,maf+F*1.6,hose-D*2.0,hose-D*1.2,hose-D*.75]
tube=pipe(AXL,RO,44,1)
g=[tube]
END=1.9
g.append(rev([(0,-.7),(RN,-.7),(RN,END-.12),(RN-.1,END),(0,END)],hose,D,44))
g.append(rev([(0,-1.03),(RO-.05,-1.03),(3.52,-.9),(3.52,-.62),(3.46,-.56),(0,-.56)],hose,D,44))             # shoulder in front of which the hose ends
# flange: outline of the seat on the air cleaner, cut back on the driver's side where the wall of the air cleaner's arm stands beside it; bosses with metal sleeves for the screws
o=disc_outline([(0,0,3.75)]+[(-4.15,-2.35,.85),(-4.15,2.35,.85),(3.45,-2.35,.85),(4.02,2.35,.85)],48)
WN=A3(1,0,-.122);WN/=np.linalg.norm(WN);room=place(M.cube((20.,20.,8.),True),maf+A3(4.585,0,0)+WN*4,WN)     # half space of that wall, .1 clear
g.append(prism(o,FT,maf,F,UX,.06))
BT=.95;SO,SI,HX=.36,.275,.4
for q in SCR:g.append(rod(q+F*(FT-.1),q+F*BT,.74,20,.7)-room)
g.append(rev([(0,FT-.05),(RO+.4,FT-.05),(RO+.13,FT+.1),(RO-.03,FT+.36),(0,FT+.36)],maf,F,44))       # fillet at the foot of the tube
# stiffening ribs on the lower half of the tube, from the flange to the shoulder
def along(t):                                                        # centre line of the tube at 0..1
    p=spline(AXL,8);return p[min(len(p)-1,int(round(t*(len(p)-1))))]
def trib(a,h0=.42,h1=.2,w=.09):
    r=A3(math.cos(a),0,math.sin(a));t=A3(-math.sin(a),0,math.cos(a));P=[]
    b0=maf+F*(FT-.1);b1=hose-D*.75;r1=r-D*(r@D);r1/=np.linalg.norm(r1)
    for b,rr,h in((b0,r,h0),(b1,r1,h1)):
        for s in(-1,1):P+=[b+rr*(RO-.25)+t*s*w,b+rr*(RO+h)+t*s*w*.75]
    return M.hull_points(np.array(P))
g+=[trib(math.radians(a)) for a in(-12,-40,-65,-90,-115,-140,-168)]
# ---------------- electronics case on top, turned a little against the tube
ROT=math.radians(-6);U=A3(math.cos(ROT),math.sin(ROT),0);V_=A3(-math.sin(ROT),math.cos(ROT),0)
TOP=maf[2]+4.49;BC=A3(maf[0]-.1,maf[1]-3.5,0);HU,HV=4.35,3.03
P=lambda u,v,z:BC+U*u+V_*v+Z3*z                                       # u to the driver's side, v to the rear, z height
def outl(ins,z,rf=.72,n=5):
    p=[]
    for cu,cv,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        r=max(.1,rf-ins)
        for a in np.radians(np.linspace(a0,a0+90,n)):p.append(P(cu*(HU-rf)+math.cos(a)*r,cv*(HV-rf)+math.sin(a)*r,z))
    return np.array(p)
def stack(l):return loft([outl(i,TOP+z) for i,z in l])
g.append(stack([(.62,-2.55),(.43,-2.4),(.2,-1.2),(.2,-1.1),(0,-1.05),(0,-.8),(.13,-.8),(.13,-.69),(0,-.69),(0,-.36),(.06,-.29),(.2,-.29),(.2,-.24),(.26,-.09),(.38,0),(.55,.002)]))
# webs under the overhang of the case, down to the sides of the tube
for s in(-1,1):
    for v in(-1.75,-.45,.85):
        q=[P(s*3.72,v,TOP-2.45),P(s*3.72,v,TOP-2.75),P(s*2.2,v,TOP-2.45),P(s*2.75,v,maf[2]+.35),P(s*2.2,v,maf[2]+.35)]
        g.append(M.hull_points(np.array([a+V_*k*.08 for a in q for k in(-1,1)])))
# snap loops of the lid over lugs of the case, two on each side
for s in(-1,1):
    for v in(-1.55,1.75):
        n=U*s;c=P(s*HU,v,0)
        lp=cut(prism(disc_outline([(a,b*.34,.1) for a in(TOP-.5,TOP-1.52) for b in(-1,1)],4),.13,c-n*.02,n,Z3),[prism(disc_outline([(a,b*.2,.06) for a in(TOP-.98,TOP-1.36) for b in(-1,1)],4),.6,c-n*.3,n,Z3)])
        g+=[lp,M.hull_points(np.array([c+V_*k*.17+n*a+Z3*z for k in(-1,1) for a,z in((-.4,TOP-1.0),(.02,TOP-1.02),(.17,TOP-1.27),(-.4,TOP-1.33))]))]
# moulded marks on the lid: warning triangle with its word
lt=lambda u,v:P(u,v,TOP-.02)
tri=lambda r:[(r*math.cos(a),r*math.sin(a)) for a in np.radians((90,210,330))]
up=lambda s,h:prism([(y,-x) for x,y in s],h,lt(-.25,-.1),Z3,V_)
g.append(cut(up(tri(.98),.055),[up(tri(.76),.3).translate((0,0,-.1))]))
g+=[M.hull_points(np.array([P(-.25+a*w,-.1+b,TOP+z) for w,b in((.075,.4),(.04,-.08)) for a in(-1,1) for z in(-.03,.035)])),rod(lt(-.25,-.27),lt(-.25,-.27)+Z3*.055,.07,10)]
g.append(text('CAUTION',P(-.25,1.25,TOP-.012),Z3,V_,.27,'plastic',.045).simplify(.012))
g.append(paint(rod(P(1.72,.1,TOP-.05),P(1.72,.1,TOP+.02),.54,22),'blue'))
# ---------------- connector on the engine side: socket out of the case, plug with latch pushed on
SV,SZ=.75,TOP-1.78;N=-U
def rr(u,wv,wz,h,r=.2,bev=.05,dz=0):return prism(disc_outline([(a*(wz/2-r),b*(wv/2-r),r) for a in(-1,1) for b in(-1,1)],8),h,P(-u,SV,SZ+dz),N,Z3,bev)
g+=[rr(3.8,2.9,1.06,1.05,.22),rr(4.55,3.1,1.2,.2,.24)]
plug=[rr(4.7,3.16,1.26,1.11,.24,.07),rr(5.7,2.86,1.0,.42,.2,.06),rr(6.05,2.5,.66,.28,.14,.04)]
pz=SZ+.63
plug+=[M.hull_points(np.array([P(-u,SV+k*.4,z) for k in(-1,1) for u,z in((4.95,pz-.1),(4.95,pz+.12),(5.05,pz+.17),(5.72,pz+.24),(5.8,pz+.2),(5.8,pz-.1))]))]
plug+=[M.hull_points(np.array([P(-u,SV+k*.62+j*.06,z) for j in(-1,1) for u,z in((4.95,pz-.1),(4.95,pz+.2),(5.75,pz+.28),(5.75,pz-.1))])) for k in(-1,1)]
g.append(paint(union(plug),'loom'))
g+=[paint(rod(P(-6.2,SV+k*.44,SZ),P(-6.5,SV+k*.44,SZ),.15,6),'rubbersh') for k in(-2,-1,0,1,2)]
body=union(g).simplify(.02)
# ---------------- openings
air=paint(union([pipe([maf-F*.6,maf+F*1.2,maf+F*2.6,hose-D*1.6,hose+D*(END+.5)],RI,36,raw=True)]),'plastic')
body=body-air
body=body-paint(union([rod(q-F,q+F*2,SO-.02,16) for q in SCR]),'zinc')
g=[body]+[paint(rod(q,q+F*(BT+.03),SO,16)-rod(q-F,q+F*2,SI,12),'zinc') for q in SCR]
# honeycomb just inside the mouth, held by a ring
PT=.805;hx=M.cylinder(3,(PT-.07)/math.sqrt(3),-1,6);cells=[]
for i in range(-5,6):
    for j in range(-5,6):
        a,b=PT*(i+.5*(j%2)),PT*j*math.sqrt(3)/2
        if math.hypot(a,b)<PT*3.05:cells.append(place(hx.rotate((0,0,30)),maf+UX*a+Z3*b-F,F,UX))
comb=paint(rod(maf+F*.12,maf+F*.6,RI+.1,24)-union(cells)-rod(maf-F,maf+F*2,20,8).translate((99,0,0)),'metalblk')
g.append(comb)
# sensing element: strut from the case into the air stream with a small tube for the hot wire
c=maf+F*3.0+A3(0,0,-.1);st=disc_outline([(-.75,0,.16),(.75,0,.24)],14)
g+=[paint(prism([(b,a) for a,b in st],4.0,c,Z3,UX),'metalblk'),paint(rod(c-F*.95,c+F*.95,.72,12)-rod(c-F*2,c+F*2,.54,12),'metalblk'),paint(rod(c-Z3*.6,c+Z3*.6,.05,5),'steel')]
s=union(g).simplify(.01)
add('maf_sensor',s,'plastic',ang=34,tol=.016)
# ---------------- screws
def shank(a,b,r,k=5,n=8):
    L=float(np.linalg.norm(b-a));pr=[(0,0),(r*.8,0)]
    for i in range(k):pr+=[(r,L*(i+.45)/k),(r*.78,L*(i+.95)/k)]
    return rev(pr+[(0,L*(k-.05)/k)],a,b-a,n)
def head(p):
    q=lambda h:p+F*h
    return union([rev([(0,0),(HX*1.06,0),(HX*1.06,.05),(HX*.95,.12),(0,.12)],p,F,18),rod(q(.1),q(.42),HX,6),rod(q(.42),q(.47),HX,6,HX*.86)])-rod(q(.41),q(.6),HX*.45,10,HX*.7)
add('maf_sensor_bolts',[x for q in SCR for x in(head(q+F*(BT+.03)),shank(q-F*1.35,q+F*.15,.247),rod(q,q+F*(BT+.1),.235,8))],'zinc')
finish()
