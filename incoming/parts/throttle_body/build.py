import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('throttle_body')
A=lambda *p:np.array(p,float)
def unit(v):v=np.array(v,float);return v/np.linalg.norm(v)
def ax(q,h,x,bev=0):return prism(q,h,(x,0,0),(1,0,0),(0,1,0),bev)      # outline (y,z), along +x
def ay(q,h,y,bev=0):return prism(q,h,(0,y,0),(0,-1,0),(1,0,0),bev)     # outline (x,z), from y to the front
def az(q,h,z,bev=0):return prism(q,h,(0,0,z),(0,0,1),(1,0,0),bev)      # outline (x,y), up
def fillet(q,r,n=4):
    """closed outline with rounded corners; r one radius or one per corner"""
    q=[A(*p) for p in q];N=len(q);r=[r]*N if np.isscalar(r) else r;o=[]
    for i in range(N):
        if r[i]<=0:o.append(tuple(q[i]));continue
        a,b,c=q[i-1],q[i],q[(i+1)%N];u,v=unit(a-b),unit(c-b);t=math.acos(max(-1,min(1,u@v)));l=min(r[i]/math.tan(t/2),.49*np.linalg.norm(a-b),.49*np.linalg.norm(c-b));R=l*math.tan(t/2)
        if math.pi-t<.05:o.append(tuple(b));continue
        m_=b+unit(u+v)*R/math.sin(t/2);s=b+u*l-m_;e=b+v*l-m_;w=math.acos(max(-1,min(1,(s@e)/(R*R))))
        for k in range(n+1):f=k/n;o.append(tuple(m_+(s*math.sin((1-f)*w)+e*math.sin(f*w))/math.sin(w)))
    return o
def rr(a0,a1,b0,b1,r,n=3):return fillet([(a0,b0),(a1,b0),(a1,b1),(a0,b1)],r,n)
def screw(p,d,r,mat='zinc'):
    """small pan head screw with a cross, seated on p"""
    p=A(*p);d=unit(d);b=basis(d);g=rev([(0,-.05),(r,-.05),(r,.12),(r*.85,.24),(r*.5,.3),(0,.3)],p,d,18)
    return paint(g-union([place(M.cube((r*1.1,.09,.3),True),p+d*.32,d),place(M.cube((.09,r*1.1,.3),True),p+d*.32,d)]),mat)
C='cast'
# ================================================= places
F0=at('manifold.throttle');FR=size('manifold.throttle')/2;TF=1.3        # joint face, radius of the way through, flange thickness
J=at('throttle_body.throttle_elbow');D=axis('throttle_body.throttle_elbow')        # mouth of the elbow, out to the front
BT=[at(f'throttle_body.intake_bolts.{i}') for i in(1,2,3,4)]
DR=at('throttle_body.accelerator_cable_fittings');SY,SZ=DR[1],DR[2]     # cable drum: outer face; the shaft runs through it
XO=DR[0]-.01;XI=XO+.72                                                  # both faces of the drum
bx=lambda y:F0+(J-F0)*(y-F0[1])/(J[1]-F0[1])                            # middle of the bore at y
S0=bx(SY);XT=S0[0]+3.4                                                  # XT: machined pad of the throttle sensor
SH=lambda x:A(x,SY,SZ)
# ================================================= casting
def ch(ps,r,k):return f_chain(ps,r),k
B2,B4=BT[1],BT[3];top=F0[2]+4.08                                        # upper edge of the flange
out=disc_outline([(b[2]-F0[2],b[0]-F0[0],.86) for b in BT],20)
BY,BZ=4.12,top+.72                                                      # idle air passage across the top
AP=A(-24.35,BY,BZ);AD=unit((0,-.86,.5))                                 # boss of the air adjusting screw
IY,IZ=2.62,-13.6;IX=-27.75                                              # idle air valve: axis along x, its seat
it=[(f_rev([(0,-4.9),(3.45,-4.9),(3.42,-2.5),(3.62,-1.9),(4.28,-1.15),(4.46,-.95),(4.46,-.62),(0,-.62)],J,D),.1),
    (f_prism(out,1.0,(F0[0],F0[1]-1.12,F0[2]),(0,1,0),(0,0,1),.1),1.1),
    ch([A(-29.3,BY,BZ),A(-24.4,BY,BZ)],.78,.4),
    ch([AP-AD*.2,AP+AD*1.15],[.95,.82],.4),
    ch([A(-25.3,3.9,top-.1),A(-25.2,2.9,-4.85),A(-25.1,1.2,-5.15)],[.55,.5,.3],.7),            # rib from the passage down to the bell
    ch([SH(-28.35),SH(-26.6)],[1.02,1.35],.7),                          # bearing boss, cable side
    ch([SH(XT-.55),SH(XT-1.6)],[1.0,1.2],.7),
    (f_prism(fillet([(1.62,-7.35),(2.75,-7.35),(2.75,-6.4),(1.62,-6.4)],.2),2.7,(-30.3,0,0),(1,0,0),(0,1,0),.12),.5),     # stop lug over the spring
    ch([A(-28.0,2.2,-6.9),A(-26.4,2.9,-6.4)],[.42,.8],.6),
    (f_prism(rr(.62,1.95,-10.3,-9.5,.2),1.9,(-28.75,0,0),(1,0,0),(0,1,0),.1),.5),                                   # lug that carries the stop bracket
    (f_prism(rr(1.5,3.65,-12.62,-11.2,.35),4.9,(-27.0,0,0),(1,0,0),(0,1,0),.2),.5),                                 # water jacket under the bore
    (f_prism(rr(IY-.95,IY+1.0,IZ-.85,-11.9,.4),2.2,(IX+.2,0,0),(1,0,0),(0,1,0),.2),.45),                              # housing of the idle air valve
    ch([A(IX+.15,IY,IZ),A(IX+1.6,IY,IZ)],1.12,.3)]
body=field(it,(-31,-.6,-15.4),(-19.3,5.4,-1.6),.155,.02)
# only what lies between the elbow and the manifold; then the machined pieces
add_=[prism(disc_outline([(b[2]-F0[2],b[0]-F0[0],.98) for b in BT],28),TF,F0-A(0,TF,0),(0,1,0),(0,0,1),.07)]
add_+=[rev([(0,-1.4),(4.2,-1.4),(4.52,-.98),(4.56,-.92),(4.56,-.42),(4.5,-.36),(4.33,-.33),(4.33,1.2),(4.36,1.28),(4.36,1.42),(4.24,1.6),(0,1.6)],J,D,72)]     # stop collar and spigot of the elbow
tsd=unit((0,.5,.87));TS=[SH(XT)+tsd*s*1.75 for s in(1,-1)]
add_+=[ax(disc_outline([(SY,SZ,1.28),(TS[0][1],TS[0][2],.52),(TS[1][1],TS[1][2],.52)],28),.75,XT-.75,.05)]
ivd=unit((0,.65,.76));IV=[A(IX,IY,IZ)+ivd*s*1.5 for s in(1,-1)];ivo=disc_outline([(IY,IZ,1.25),(IV[0][1],IV[0][2],.44),(IV[1][1],IV[1][2],.44)],26)
add_+=[ax(ivo,.5,IX,.05)]
PT=top+.62                                                              # block that carries the casting marks: flat top, drafted sides
add_+=[hull(az(rr(-23.35,-19.75,3.72,5.06,.3),.1,PT-.1,0),az(rr(-23.45,-19.65,3.6,5.1,.32),.1,PT-.2),az(rr(-23.45,-19.65,3.6,5.1,.32),.1,top-.5))]
add_+=[hull(az(rr(-29.55,-19.75,3.86,5.06,.3),.1,top+.16),az(rr(-29.62,-19.68,3.8,5.1,.3),.1,top+.06),az(rr(-29.62,-19.68,3.8,5.1,.3),.1,top-.6))]      # ledge along the flange
add_+=[hull(rod(AP+AD*.1,AP+AD*.75,.7,24),az(rr(-22.6,-22.3,3.95,4.9,.1),.1,PT-.12))]                          # slope from the boss to the block
add_+=[X(-28.3,-28.9,SY,SZ,1.0,32),X(-28.8,-30.55,SY,SZ,.72,28),X(-29.7,-29.0,BY,BZ,.79,32)]
add_+=[rod(AP+AD*1.0,AP+AD*1.42,.84,32),rod(AP+AD*1.41,AP+AD*1.47,.84,32,.78)]
# way through: round at the flange, wide at the elbow
ring=lambda c,d,r:[c+r*(math.cos(a)*basis(d,(0,0,1))[:,0]+math.sin(a)*basis(d,(0,0,1))[:,1]) for a in np.arange(64)*math.pi/32]
u0=unit(J-F0);way=loft([ring(F0+A(0,.4,0),(0,-1,0),FR),ring(F0,(0,-1,0),FR),ring(bx(3.9),unit((0,-1,-.06)),FR),ring(bx(.7),u0,FR),ring(J-D*.55,u0,FR+.08),ring(J+D*.2,D,FR+.32),ring(J+D*.95,D,3.62),ring(J+D*1.62,D,4.06),ring(J+D*2.4,D,4.3)])
holes=[Y(b[1]-.5,F0[1]+.5,b[0],b[2],.43,20) for b in BT]
room=[Y(b[1],b[1]-(1.75 if b[2]>F0[2] else 1.35),b[0],b[2],1.0,30) for b in BT]                                     # flat seats, room for the heads
casting=cut(union([body]+add_),[paint(way,'alu')]+[paint(h,'bore') for h in holes]+[paint(g,'alu') for g in room]+[M.cube((14,2,16)).translate((F0[0]-7,F0[1],F0[2]-8))])
casting=cut(casting,[paint(rod(AP+AD*1.1,AP+AD*2,.5,24),'bore'),M.cube((3,3,3)).translate((-32.7,BY-1.5,BZ-1.5))])
seven=text('7',A(-23.75,1.75,-3.5),(0,0,1),(0,1,0),.66,C,1.8)^casting.translate((0,0,.07))      # raised mark that follows the neck
P_=[casting,paint(seven,C)]
P_+=[paint(union([rod(AP+AD*.9,AP+AD*1.36,.44,20)])-place(M.cube((.12,.8,.3),True),AP+AD*1.38,AD),'brass')]
P_+=[paint(union([X(-29.65,-29.95,BY,BZ,.74,32),X(-29.94,-30.05,BY,BZ,.74,32,.62)]),'alu')]
# casting marks on top
pt=A(-21.55,4.4,PT)
P_+=[text(s,pt+A(0,dy,.0),(0,0,1),(0,1,0),.44,C,.08) for s,dy in(('BP6D',.27),('60  A2',-.27))]
# ================================================= shaft and butterfly
P_+=[paint(union([X(XI,XT-.3,SY,SZ,.42,24),X(XO-1.0,XI+.02,SY,SZ,.29,20)]),'steel')]
n=unit(u0+A(0,.0,.12));c=bx(SY);c=A(c[0],SY,SZ)
P_+=[paint((rod(bx(SY)-n*.08,bx(SY)+n*.08,FR+.06,64)),'brass')]
P_+=[screw(A(c[0]+s,SY,SZ)+n*.4,n,.24,'steel') for s in(-1.1,1.1)]
P_+=[paint(X(-30.5,-30.75,SY,SZ,.6,24),'dark')]                          # seal of the bearing
# ================================================= cable side: drum plates, return spring, stop
q=lambda L:[(SY+a,SZ+b) for a,b in L]
t=.2
inner=fillet(q([(-1.25,-1.55),(-.2,-1.5),(1.1,-1.0),(1.45,.1),(1.2,1.2),(1.05,2.5),(.55,2.55),(.25,1.55),(-.8,1.25),(-1.35,.2)]),[.2,.4,.6,.6,.4,.2,.2,.4,.7,.6])
ipl=[ax(inner,t,XI,.03)]
yt=SY-1.0;zt=SZ-1.25                                                    # tab that meets the stop screw
ipl+=[ax(rr(yt-.02,yt+.18,zt-.28,zt+.26,.05,2),1.35,XI,.0)]
P_+=[paint(union(ipl),'zinc')]
outer=fillet(q([(-1.75,-1.35),(-.9,-1.75),(.6,-1.5),(1.3,-.3),(1.15,1.0),(1.0,2.1),(.35,2.3),(-.1,1.45),(-1.0,1.0),(-1.7,-.2)]),[.25,.4,.6,.6,.5,.25,.25,.4,.7,.5])
o1=ax(outer,t,XO-t,.03)-union([X(XO-1,XO+1,SY+a,SZ+b,.24,14) for a,b in((.7,-.7),(-.75,.35))])
fing=ax(rr(SY-1.75,SY-1.55,SZ-1.25,SZ-.1,.05,2),1.0,XO-1.0)              # edge folded out, with a rolled end
roll=Z(SZ-1.25,SZ-.1,XO-1.0,SY-1.42,.33,20)-Z(SZ-2,SZ+1,XO-1.0,SY-1.42,.14,14)
up_=[ax(fillet(q([(1.13,1.0),(1.0,2.1),(.35,2.3),(.0,1.62)]),[0,.25,.25,0]),t,XO-t)]
arm=hull(ax(rr(SY+.36,SY+1.0,SZ+2.0,SZ+2.2,.05,2),.18,XO-t),ax(rr(SY+.4,SY+.95,SZ+2.7,SZ+2.9,.05,2),.18,XO-.75))     # arm bent outwards
P_+=[paint(union([o1,fing,roll,arm]),'zinc')]
P_+=[paint(X(XO-t,XO-t-.08,SY,SZ,.62,24),'steel'),paint(X(XO-t-.07,XO-t-.55,SY,SZ,.56,6),'zinc'),thread(SH(XO-t-.5),SH(XO-1.05),.29,.12,n=16)]
# spring: wound wire between the drum and the bearing boss
rs,rw=1.08,.105;x0,x1=XI+t+.13,-28.98;N=10;k=28
hel=[A(x0+(x1-x0)*i/(N*k),SY+rs*math.cos(i/k*2*math.pi+1.2),SZ+rs*math.sin(i/k*2*math.pi+1.2)) for i in range(N*k+1)]
a0=1.2;e0=[A(XI+.05,SY+(rs+.28)*math.cos(a0-.35),SZ+(rs+.05)*math.sin(a0-.35)),A(x0-.05,SY+(rs+.1)*math.cos(a0-.18),SZ+(rs+.04)*math.sin(a0-.18))]
a1=1.2+2*math.pi*N;e1=[A(x1+.03,SY+rs*math.cos(a1)-.25,SZ+rs*math.sin(a1)+.12),A(x1+.05,SY+.05,SZ+1.55),A(x1+.05,SY+.05,SZ+1.95)]
P_+=[paint(pipe(e0+hel+e1,rw,6,raw=True),'steel')]
P_+=[paint(X(XI+t-.02,XI+t+.12,SY,SZ,1.2,28),'dark')]                    # seat ring of the spring
# stop bracket under the spring with the throttle adjusting screw
zb=-10.3;w=.18;xb0,xb1=-30.95,-27.95
bk=[az(fillet([(xb0,.12),(xb1,.75),(xb1,1.75),(-28.6,1.95),(-29.4,1.6),(xb0,1.5)],[.0,.25,.3,.3,.3,.25]),w,zb-w,.0),ay(fillet([(xb0,zb-w),(-29.55,zb-w),(-29.55,-9.75),(-30.0,-9.45),(-30.65,-9.45),(xb0,-9.75)],[.05,.0,.2,.2,.2,.2]),w,.12+w)]
bk+=[az([(xb0,.12),(-29.55,.12),(-29.0,.55),(-29.0,.9),(xb0,.9)],w,zb-w)]
sx=(xb0-29.55)/2-.0;ps=A(sx,.12,zt)
P_+=[paint(union(bk),'zinc')]
P_+=[paint(rod(ps+A(0,.03,0),ps-A(0,.32,0),.36,6),'zinc'),paint(rod(ps-A(0,.31,0),ps-A(0,.36,0),.36,6,.3),'zinc')]
P_+=[thread(A(sx,yt,zt),A(sx,-.42,zt),.2,.1,n=14)-place(M.cube((.07,.5,.2),True),A(sx,-.44,zt),(0,-1,0))]
P_+=[bolt((-28.32,1.28,zb-w),(0,0,-1),.33,mat='zinc')]
# ================================================= throttle position sensor
T=[ax(disc_outline([(TS[0][1],TS[0][2],.47),(TS[1][1],TS[1][2],.47)],24),.4,XT,.05),X(XT,XT+.62,SY,SZ,1.22,40),X(XT+.6,XT+.72,SY,SZ,1.22,40,1.1),X(XT+.7,XT+.82,SY,SZ,.72,28,.66)]
T+=[ax([(SY+math.cos(a)*r-math.sin(a)*h,SZ+math.sin(a)*r+math.cos(a)*h) for r,h in((.6,-.05),(1.05,-.05),(1.05,.05),(.6,.05))],.12,XT+.68) for a in np.arange(6)*math.pi/3+.5]
PG=json.load(open('/home/user/w/groups/throttle_body/plug.json'));pc,pd,pu=(A(*PG[k_]) for k_ in('face','out','up'))      # front face of the neighbour's plug: middle, normal, height
sock=[prism(rr(-.66,.66,-.71,.71,.16),.62,pc+pd*.0,pd,pu,.0),prism(rr(-.57,.57,-.62,.62,.16),1.2,pc+pd*.2,pd,pu,.0),prism(rr(.6,.82,-.24,.24,.05,2),.55,pc,pd,pu)]
sock+=[hull(prism(rr(-.6,.6,-.5,.5,.16),.1,pc+pd*.75,pd,pu),X(XT+.03,XT+.55,SY-.35,SZ-.5,.55,20))]
T=[g for g in T]+[g for g in sock]
T=union(T)-union([M.cube((5,14,14)).translate((XT-5,-6,-16))])
P_+=[paint(cut(T,[X(XT-1,XT+2,s_[1],s_[2],.24,14) for s_ in TS]),'plastic')]
for s_ in TS:P_+=[paint(X(XT-.2,XT+.45,s_[1],s_[2],.27,14),'steel'),screw(s_+A(.42,0,0),(1,0,0),.36)]
# ================================================= idle air control valve
V_=[ax(ivo,.3,IX-.3,.05)]
P_+=[paint(union(V_),'steel')]
P_+=[paint(rev([(0,.28),(1.06,.28),(1.06,1.75),(1.0,1.83),(0,1.83)],(IX,IY,IZ),(-1,0,0),40),'steel')]
P_+=[paint(union([rev([(0,1.8),(1.16,1.8),(1.18,1.84),(1.18,2.6),(1.08,2.72),(.98,2.78),(.86,2.78),(.84,2.68),(.62,2.68),(.6,2.8),(.5,2.86),(0,2.86)],(IX,IY,IZ),(-1,0,0),40)]+[X(IX-1.78,IX-1.95,IY,IZ,1.24,40)]+[X(IX-1.9,IX-2.6,IY+1.17*math.cos(a),IZ+1.17*math.sin(a),.06,6) for a in np.arange(12)*math.pi/6]+
     [ay(rr(IX-2.72,IX-1.82,IZ-.62,IZ+.5,.16),1.5,IY-.7,.04),ay(rr(IX-2.82,IX-1.72,IZ-.72,IZ+.6,.18),.95,IY-1.35,.04)]),'plastic')]
yc=IY-2.3;xc=IX-2.27;zc=IZ-.06
P_+=[paint(cut(union([ay(rr(xc-.42,xc+.42,zc-.44,zc+.44,.12),1.2,yc+.2),ay(rr(xc-.5,xc+.5,zc-.52,zc+.52,.14),.75,yc-.02,.04),ay(rr(xc-.22,xc+.22,zc+.45,zc+.72,.06,2),1.1,yc+.35,.03)]),[ay(rr(xc-.13,xc+.13,zc+.5,zc+.6,.02,1),.5,yc+.3)]),'grey'),
     paint(rev([(0,0),(.42,0),(.42,.3),(.33,.42),(.28,.75),(0,.75)],(xc,yc-.75,zc),(0,-1,0),18),'dark'),paint(pipe([(xc,yc-1.4,zc),(xc-.05,yc-1.9,zc-.12),(xc-.25,yc-2.3,zc-.6),(xc-.5,yc-2.5,zc-1.3)],.22,10,5),'tapeblk')]
for s_ in IV:P_+=[screw(s_-A(.3,0,0),(-1,0,0),.34)]
# ================================================= water pipes
for i,way_ in(('throttle_body.hose',lambda p,d:[p-d*.5,p-d*.95+A(-.12,0,0),A(-21.75,2.72,-12.2),A(-22.6,2.7,-12.0)]),('throttle_body.hose_out',lambda p,d:[p-d*.35,p-d*.9])):
    p,d=at(i),axis(i);r=size(i)/2-.275
    P_+=[paint(rev([(r*.72,1.5),(r,1.5),(r+.012,1.4),(r+.012,1.2),(r-.01,1.0),(r-.01,-.05),(r+.13,-.12),(r+.13,-.24),(r,-.3),(r,-.55),(0,-.55),(0,.3),(r*.72,.3)],p,d,22),'steel')]
    if 'out' not in i:P_+=[paint(pipe(way_(p,d),r,18,6),'steel'),paint(X(-21.78,-22.4,2.72,-12.1,r+.12,22),'steel')]
    else:P_+=[paint(rod(p-d*.5,p-d*1.3,r,20),'steel')]
u_=union(P_)
for z_ in sorted(u_.decompose(),key=lambda q_:-q_.volume())[1:]:print('loose',z_.volume(),[round(v_,2) for v_ in z_.bounding_box()])
add('throttle_body',P_,C)
# ================================================= intake air temperature sensor No. 2 with its plug, in the port of the elbow
E0=at('throttle_elbow.elbow_fitting');E1=at('elbow_fitting.iat_sensor_2_lead');d=unit(E1-E0);L=float(np.linalg.norm(E1-E0));cu=unit(A(0,-.55,1)-d*(A(0,-.55,1)@d));f=lambda h:E0+d*h
R_=size('throttle_elbow.elbow_fitting')
g=[rev([(0,-.6),(1.64,-.6),(1.695,-.52),(1.695,-.42),(1.62,-.38),(1.62,-.22),(1.695,-.18),(1.695,0),(2.1,0),(2.13,.04),(2.13,.72),(2.05,.8),(1.9,.84),(1.9,1.1),(0,1.1)],E0,d,48)]
hx=[(2.72*math.cos(k*math.pi/3),2.72*math.sin(k*math.pi/3)) for k in range(6)]
g+=[prism(fillet(hx,.18,3),.62,f(.95),d,cu,.07),rod(f(1.5),f(1.78),1.25,32),rod(f(1.77),f(1.84),1.25,32,1.15)]
g=paint(union(g),'plastic')
band=[paint(rev([(2.12,-.02),(2.13,-.3),(2.2,-.52),(2.29,-.52),(2.235,-.3),(2.215,-.05),(2.215,.58),(2.12,.58)],E0,d,56),'steel')]
ev=np.cross(d,cu);ear=-cu*.85+ev*.5;ear=unit(ear);band+=[paint(prism(fillet([(2.15,-.34),(2.62,-.26),(2.62,.26),(2.15,.34)],.12),.5,f(.05),d,ear)-prism(rr(2.2,2.5,-.18,.18,.08),2,f(-.8),d,ear),'steel')]
brs=[paint(rod(f(1.8),f(2.05),.98,6),'brass')]                            # hexagon of the sensor itself
pr=lambda a,b,w_,h_,r,bev=0,o=0:prism([(x+o,y) for x,y in rr(-h_,h_,-w_,w_,r)],b-a,f(a),d,cu,bev)
so=paint(cut(union([rod(f(2.03),f(2.35),.82,28),pr(2.3,3.25,.98,.68,.22,.04),pr(3.1,3.3,1.05,.75,.25,.03)]),[]),'plastic')
co=paint(cut(union([pr(3.2,4.25,.86,.57,.18,.04),pr(3.45,4.3,.95,.62,.2,.04),pr(2.95,4.2,.36,.12,.07,.02,.82),pr(3.55,4.15,.14,.2,.05,.0,.72).translate(tuple(ev*.62)),pr(3.55,4.15,.14,.2,.05,.0,.72).translate(tuple(-ev*.62))]),[pr(3.35,3.6,.2,.3,.04,0,1.05)]),'connector')
mk=paint(pr(3.75,4.1,.24,.02,.03,0,.945),'markw')
bt=[paint(rev([(0,0),(.56,0),(.56,.2),(.5,.26),(.5,.42),(.54,.48),(.44,.8),(.42,L-4.2),(.41,L-4.2),(0,L-4.2)],f(4.2),d,22),'dark'),paint(rod(f(L-.1),f(L+.35),.27,14),'tapeblk')]
add('elbow_fitting',[g]+band+brs+[so,co,mk]+bt,'plastic')
finish()
# ================================================= joints
import anchors as an
K={}
for i,by,dr in(('manifold.throttle',['intake_bolts'],()),('throttle_elbow.elbow_fitting','itself',('sink','pads')),('throttle_body.accelerator_cable_fittings','itself',('sink','pads'))):
    j=dict(json.load(open('/home/user/w/src2/spec/anchors.json'))[i]);j['at']=[round(float(v),3) for v in at(i)];j['on']='';j['by']=by
    for k_ in dr:j.pop(k_,None)
    K[i]=j
json.dump(K,open('/home/user/w/groups/throttle_body/anchors.json','w'),indent=1)
