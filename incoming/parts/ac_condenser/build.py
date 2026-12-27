"""Air conditioning condenser: parallel-flow core (flat tubes, fins, channel plates) between two header tubes, receiver/drier beside
the passenger's side header, connection blocks, two mounting brackets with their bolts, two lower pins.
Places on neighbours come from the joints; the rest is drawn round them. cm, x+ driver's side, y+ rear, z+ up"""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('ac_condenser')
A3=lambda *v:np.array(v,float);UX,UY,UZ=A3(1,0,0),A3(0,1,0),A3(0,0,1);JR=m.JoinType.Round
def box(a,b):
    a,b=np.minimum(a,b),np.maximum(a,b);return M.cube(tuple(float(v) for v in b-a)).translate(tuple(float(v) for v in a))
def xy(pts,z0,z1):return cs(pts).extrude(z1-z0).translate((0,0,z0))                               # outline (x, y) extruded up
def xz(pts,y0,y1,bev=0):return prism([(a,-b) for a,b in pts],y1-y0,(0,y0,0),UY,UX,bev)          # outline (x, z) extruded to the rear
def yz(pts,x0,x1,bev=0):return prism(pts,x1-x0,(x0,0,0),UX,UY,bev)                              # outline (y, z) extruded to the driver's side
def rnd(pts,r,n=20):return cs(pts).offset(-r,JR,2,n).offset(r,JR,2,n).to_polygons()[0]

# ---------------- fixed places
OUT=at('ac_condenser.ac_cooler_pipe_3_fittings')                # plug of the liquid pipe, middle
INH=at('ac_condenser.ac_flexible_hose_hi');INF=at('ac_condenser.ac_flexible_hose_hi_fittings')
CHP=at('ac_condenser.ac_high_side_charging_pipe')
BR=[at('body.ac_condenser.1'),at('body.ac_condenser.2')]
CY=-35.9;HR=1.1                                                 # middle plane of core and headers, header radius
XP=float(OUT[0]+.77);XD=float(INH[0]-2.2)                       # header axes, passenger's and driver's side
ZT,ZB=-24.5,-53.0                                               # core with its channel plates
g=[];H=[]
add_=lambda *s:g.extend(s)

# ---------------- core: fin edges stand on a dark slab, flat tubes run in front of and behind them
c0,c1=XP+.8,XD-.8;PL=.16;z0,z1=ZB+PL,ZT-PL;NT=27;hd=1.0
add_(paint(box((c0-.2,CY-.66,z0-.03),(c1+.2,CY+.66,z1+.03)),'fins'))
def fins(s,k):
    p=(c1-c0-.1)/k;w=[]
    for i in range(k):
        x=c0+.05+(i+.5)*p;o=[(x-.075,CY+s*.64),(x+.075,CY+s*.64),(x+.0,CY+s*(hd-.13))];w.append(xy(o,z0+.02,z1-.02))
    return paint(union(w),'alu')
add_(fins(-1,250),fins(1,90))
pt=(z1-z0)/(NT+1);tb=[]
for i in range(NT):
    z=z0+(i+1)*pt
    for s in(-1,1):
        h=.1;tb.append(yz([(CY+s*(hd-.12),z-h),(CY+s*(hd-.04),z-h),(CY+s*hd,z-.045),(CY+s*hd,z+.045),(CY+s*(hd-.04),z+h),(CY+s*(hd-.12),z+h)],XP+.42,XD-.42))
add_(paint(union(tb),'alu'))
for s,z in((1,ZT),(-1,ZB)):                                     # U-shaped plates above and below, lips away from the core
    L=.62;o=[(-1.06,-PL),(1.06,-PL),(1.12,-PL+.06),(1.12,L-.04),(1.08,L),(1.0,L),(.96,L-.04),(.96,0),(-.96,0),(-.96,L-.04),(-1.0,L),(-1.08,L),(-1.12,L-.04),(-1.12,-PL+.06)]
    q=yz([(CY+a,z+s*b) for a,b in o],XP+.4,XD-.4)
    e=[]
    for x in(XP+9.5,XD-9.5):                                    # saw cuts that let the plate stretch
        e.append(box((x-.09,CY-2,z-s*.02),(x+.09,CY+2,z+s*1)))
    for x0,x1 in((XP+12,XP+28),(XD-28,XD-12)):                   # long pressed beads in the floor of the channel
        g.append(paint(hull(ball((x0,CY,z-s*.12),.3,12),ball((x1,CY,z-s*.12),.3,12)),'alu'))
    add_(paint(cut(q,e),'alu'))

# ---------------- headers: tube in two halves, the slotted half laps round the other, domed caps
HT,HB=ZT+.95,ZB-.75
def header(x,s):
    """s: side of the core"""
    q=[rev([(0,HB+.1),(HR-.05,HB+.1),(HR,HB+.2),(HR,HT-.2),(HR-.05,HT-.1),(0,HT-.1)],A3(x,CY,0),UZ,28)]
    lap=rod((x,CY,HB+.45),(x,CY,HT-.45),HR+.07,28)^box((x+s*.12,CY-2,HB),(x+s*2,CY+2,HT));q.append(lap)
    for z in np.linspace(HB+3.4,HT-6.4,5):                       # tabs folded over the seam
        for t in(-1,1):q.append(hull(*[rod((x+s*a,CY+t*b,z+c),(x+s*a,CY+t*(HR*1.02+.04),z+c),.12,6) for a,b in((-.18,.9),(.3,.9)) for c in(-.22,.22)]))
    for z,d in((HT,1),(HB,-1)):
        q.append(rev([(0,-.7),(HR+.09,-.7),(HR+.09,-.14),(HR+.03,-.04),(HR-.12,0),(HR-.3,0),(HR-.38,-.1),(HR-.55,-.13),(0,-.1)],A3(x,CY,z),UZ*d,28))
    return [paint(a,'alu') for a in q]
add_(*header(XP,1),*header(XD,-1))

# ---------------- lower pins: shouldered pin on the bottom cap
for x in(XP,XD):add_(paint(rev([(0,-.2),(.72,-.2),(.72,.12),(.62,.2),(.42,.24),(.42,1.35),(.28,1.62),(0,1.62)],A3(x,CY,HB),-UZ,20),'alu'))

# ---------------- outlet block on the passenger's side header: takes the plug and the flange of the liquid pipe
fy=OUT[1]+.85;px,pz=OUT[0],OUT[2];bx2=px+1.55                      # flat face, plug axis, bolt axis
b=[xz(disc_outline([(px-.02,pz,.78),(bx2,pz,.78)],24),fy-.75,fy,.06)]
b+=[hull(Y(fy-1.0,fy-.4,px+.3,pz,1.05,24),box((XP-.95,CY,pz-.95),(XP+.95,CY+.3,pz+.95)))]
b+=[hull(Z(pz-1.0,pz+1.0,XP,CY,HR+.16,32))]                      # saddle round the header
add_(paint(union(b),'alu'))
r_=.715;pe=OUT[1]-.52
H+=[paint(Y(pe,fy+1,px-.03,pz,r_,28),'alu'),paint(Y(fy-.62,fy+1,bx2,pz,.3,14),'bore')]

# ---------------- inlet block on the driver's side header: high pressure hose from behind, charging pipe on top
yr=INF[1];zt=CHP[2];zm=float(INH[2]);hz=zt-zm;lx=INH[0]+1.85        # rear face, top face, axis height, half height, bolt axis
side=xz([(XD,zm-hz),(lx,zm-hz)]+[(lx+hz*math.sin(a),zm-hz*math.cos(a)) for a in np.linspace(0,math.pi,13)][1:-1]+[(lx,zm+hz),(XD,zm+hz)],yr-3,yr,.05)
plan=xy(rnd([(XD,yr+1),(lx+1,yr+1),(lx+1,yr-1.25),(lx-.75,yr-1.25),(CHP[0]+.95,CHP[1]-.86),(CHP[0]-.95,CHP[1]-.86),(CHP[0]-1.55,yr-1.0),(XD,yr-1.0)],.22,20),zm-2,zm+2)
add_(paint(side^plan,'alu'),paint(Z(zm-hz-.18,zm+hz+.18,XD,CY,HR+.16,32),'alu'))
H+=[paint(Y(yr-.125,yr+1,INH[0],zm,.67,28),'alu'),paint(Y(yr-1.4,yr+1,lx,zm,.29,14),'bore'),paint(Y(yr-1.05,yr,INH[0],zm,.42,20),'bore')]

# ---------------- receiver/drier: spun can beside the header, two bridges, holding band, screwed plug below
RX,RY,RR=XP-3.33,CY-.1,1.52;R0,R1=-52.6,-29.2
can=[(0,0),(RR-.12,0),(RR-.02,.1),(RR,.22),(RR,.9),(RR-.09,1.0),(RR-.09,1.14),(RR,1.24)]
top=[(RR*math.cos(a),R1-R0-.85+.85*math.sin(a)) for a in np.radians(np.linspace(0,78,7))]
add_(paint(rev(can+top+[(0,R1-R0)],A3(RX,RY,R0),UZ,40),'alu'))
add_(paint(rev([(0,-.05),(.36,-.05),(.36,.14),(.28,.2),(0,.2)],A3(RX,RY,R1),UZ,16),'alu'))    # filling stub, pinched shut
add_(paint(rev([(0,-.2),(1.22,-.2),(1.22,.22),(1.12,.32),(0,.32)],A3(RX,RY,R0),-UZ,36),'alu'));H.append(paint(rod((RX,RY,R0-.12),(RX,RY,R0-1),.5,6),'dark'))
for z in(-48.6,-45.4):                                          # bridges: saddle on both tubes, necked between
    q=[hull(box((RX+.9,RY-.62,z-.62),(RX+1.2,RY+.62,z+.62)),box((RX+1.72,RY-.42,z-.42),(RX+1.76,RY+.42,z+.42))),hull(box((XP-.9,CY-.62,z-.62),(XP-.6,CY+.62,z+.62)),box((XP-1.32,CY-.42,z-.42),(XP-1.30,CY+.42,z+.42))),box((RX+1,CY-.66,z-.42),(XP-.7,CY+.38,z+.42))]
    add_(paint(union(q),'alu'))
bz=-32.6                                                        # band with its ears and screw, welded to the header
ring=rod((RX,RY,bz-.6),(RX,RY,bz+.6),RR+.13,40)
ear=[box((RX+.35+k,RY-RR-.75,bz-.6),(RX+.35+k+.14,RY-RR+.35,bz+.6)) for k in(0,.42)]
arm=xy(rnd([(RX+.5,RY+1.12),(XP-.2,CY+1.12),(XP-.2,CY+.98),(RX+.5,RY+.92)],.03,8),bz-.6,bz+.6)
ring=cut(ring,[box((RX+.49,RY-3,bz-1),(RX+.77,RY-RR+.02,bz+1))])
y_=RY-RR-.42;scr=[paint(rod((RX+.1,y_,bz),(RX+1.25,y_,bz),.17,12),'zinc'),paint(rod((RX+.14,y_,bz),(RX+.36,y_,bz),.33,20,-1),'zinc'),paint(rod((RX+.88,y_,bz),(RX+1.12,y_,bz),.32,6),'zinc')]
add_(paint(union([ring,arm]+ear),'zinc'),*scr)

# ---------------- mounting brackets: pressed angle, one leg brazed to the outside of the header, the other flat on the body
T=.3;SH=.3
def bracket(J,x,s):
    """J: middle of the face on the body, x: header axis, s: +1 driver's side"""
    X_=lambda a:s*a;bx,by,bz=J;ax=abs(bx);xo=abs(x)+HR-.02           # inner side of the leg on the header
    ri=.45;arc=lambda r:[(xo-ri+r*math.cos(a),by+T+ri-r*math.sin(a)) for a in np.linspace(math.pi/2,0,7)]
    yo=CY+.15
    pl=[(ax-1.75,by),*arc(ri+T),(xo+T,yo),(xo,yo),*arc(ri)[::-1],(ax-1.75,by+T)]
    q=xy([(X_(a),b) for a,b in pl],-30,-18)
    zu,zl=bz+1.5,bz-1.5
    front=[(ax-1.45,zl),(ax+2.0,zl),(xo-1.0,bz-3.0),(xo+2,bz-3.0),(xo+2,zu),(ax-1.45,zu)]
    leg=[(by-1,bz-3.0),(by+1.6,bz-3.0),(yo-1.7,bz-5.0),(yo+.6,bz-5.0),(yo+.6,bz-1.6),(yo-1.7,bz-1.6),(by+1.8,zu),(by-1,zu)]
    F=xz(rnd([(X_(a),b) for a,b in front],.7,24),by-1,by+1.0);yy=by+1.0-.02
    S=yz(rnd(leg,.45,20),min(X_(xo-3),X_(xo+2)),max(X_(xo-3),X_(xo+2)))
    q=union([q^F^box((-60,by-1,-31),(60,yy-.2,-17)),q^S^box((-60,yy-.25,-31),(60,-30,-17))])
    b0,b1=A3(X_(ax+1.9),by+T,bz-.1),A3(X_(xo-1.1),by+T,bz-.75)     # stiffening bead, open to the front
    k0,k1=A3(X_(xo),by+1.7,bz-1.0),A3(X_(xo),yo-1.9,bz-2.7)
    hl=lambda a,b,r,o:hull(*[ball(p+o,r,14) for p in(a,b)])
    n1,n2=-UY,A3(X_(1),0,0)
    q=union([q,hl(b0,b1,.42,n1*.2),hl(k0,k1,.4,n2*.18)])
    q=cut(q,[hl(b0,b1,.4,n1*.5),hl(k0,k1,.38,n2*-.12),box((-60,by-2,-31),(60,by,-17))])
    q=union([q,hull(ball((X_(xo-.05),by+T+.05,bz+.2),.12,10),ball((X_(xo-.95),by+T-.02,bz+.2),.12,10),ball((X_(xo),by+T+.95,bz+.2),.12,10))])   # gusset in the bend
    q=cut(q,[Y(by-1,by+2,bx,bz,SH+.04,24)])
    wx=X_(xo+T*.1+.02);w=[paint(rod((X_(abs(x)+HR*.93),CY+t,bz-1.75),(X_(abs(x)+HR*.93),CY+t,bz-4.85),.16,8),'weld') for t in(-.42,)]
    return [paint(q,'alu')]+w
for J,x,s in((BR[0],XP,-1),(BR[1],XD,1)):add_(*bracket(J,x,s))

add('ac_condenser',cut(union(g),H),'alu',ang=34,tol=.005)

# ---------------- flange bolts M6, put in from behind
N=[]
for J in BR:
    f=J+UY*T;N.append(union([bolt(f,UY,.58),paint(rod(f+UY*.1,J-UY*.05,SH-.01,14),'zinc'),paint(rod(J,J-UY*1.3,SH,14),'zinc')]))
add('ac_condenser_bolts',N,'zinc')
finish()
