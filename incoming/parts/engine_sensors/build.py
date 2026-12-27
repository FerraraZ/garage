import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
import json
from anchors import JOINTS as J_
start('engine_sensors')
A=lambda *q:np.array(q,float)
U1=lambda v:np.array(v,float)/np.linalg.norm(v)
def rrect(w,h,r,n=2):
    return [(sx*(w/2-r)+r*math.cos(a),sy*(h/2-r)+r*math.sin(a)) for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for a in np.radians(a0+np.arange(n+1)*90/n)]
class Frame:
    """box pieces in the frame of a connector: x = across, n = outward, d = along"""
    def __init__(s,o,d,x):s.o=A(*o);s.d=U1(d);x=A(*x);x-=s.d*(x@s.d);s.x=U1(x);s.n=np.cross(s.d,s.x)
    def p(s,a,b,c):return s.o+s.x*a+s.n*b+s.d*c
    def block(s,a,b,w,h,c0,c1,r=.15,bev=.05):return prism(rrect(w,h,r),c1-c0,s.p(a,b,c0),s.d,s.x,bev)
    def bar(s,a0,a1,b0,b1,c0,c1,bev=.03):
        """thin rib; the outline lies across the connector"""
        return prism([(a0,b0),(a1,b0),(a1,b1),(a0,b1)],c1-c0,s.p(0,0,c0),s.d,s.x,bev)
def wires(ps_mats,r,n=7,k=3):return [paint(pipe(p,r,n,k),m) for p,m in ps_mats]
def cable_mouth(i,r,back=.12,fwd=.35):
    """rubber plug that closes the end of the lead where the single wires go in"""
    p,d=at(i),U1(axis(i));return paint(union([rod(p-d*back,p+d*.02,r*.78,16,r*1.08),rod(p,p+d*fwd,r*1.08,16,r*.9)]),'dark')
# ================================================= camshaft position sensor
HD=at('cylinder_head.cam_sensor');LD=at('cam_sensor.lead');TC=at('timing_cover_upper.crank_sensor_connector')
FACE=TC[1]+.88                                                               # front face of the timing cover beside its bosses
E1=HD+A(.59,.92,-.12);AX=U1((2.0,3.5,-.8))                                   # end and axis of the bore in the cylinder head
S=lambda y:E1+AX*((y-E1[1])/AX[1])                                           # point of the axis at depth y
F=S(-1.9);HB=lambda h:F+AX*h
SEAT=A(HD[0]-2.4,FACE,HD[2]-.45);OUT=A(0,-1,0)
L=lambda y:float((S(y)-F)@AX)
K=Frame((LD[0]-.3,-2.95,LD[2]+3.62),(0,-.42,-.907),(1,0,0))
if K.n[1]>0:K.x=-K.x;K.n=-K.n
def sensor():
    e=float((E1-F)@AX)
    # moulded head and barrel, spun about the axis of the bore
    head=rev([(0,-.98),(.1,-.98),(.13,-.93),(.56,-.93),(.6,-1.0),(.72,-1.0),(.8,-.97),(.86,-.88),(.88,-.55),(1.0,-.5),(1.04,-.45),(1.04,-.02),(1.0,.03),(.72,.05),(.62,.12),(.6,.3),(.6,L(2.75)),(.8,L(3.0)),(.8,L(3.75)),(.7,L(3.8)),(.7,L(3.95)),(.8,L(4.0)),(.8,e-.12),(.72,e),(0,e)],F,AX,26)
    ring=paint(rev([(.6,L(3.8)),(.76,L(3.8)),(.8,L(3.875)),(.76,L(3.95)),(.6,L(3.95))],F,AX,18),'rubber')
    # ear: flat foot on the timing cover, web up to the head
    foot=union([prism(disc_outline([(0,0,.51)],24),.5,SEAT,OUT,(0,0,1),.05),prism(disc_outline([(0,0,.5),(.5,0,.48)],14),.3,SEAT+OUT*.17,OUT,(0,0,1))])
    c=F-AX*.25
    leg=hull(prism(disc_outline([(.15,0,.5),(.5,0,.45)],12),.3,SEAT+OUT*.17,OUT,(0,0,1)),rod(c-AX*.12,c+AX*.12,.55,16))
    leg=cut(leg,[rod(SEAT+OUT*.5,SEAT+OUT*4,.66,24)])
    relief=[M.cube((4,.35,.9)).translate((SEAT[0]-2,FACE-.15,SEAT[2]+.24)),M.cube((2,.35,4)).translate((SEAT[0]-2.34,FACE-.15,SEAT[2]-2))]     # raised edge of the timing cover
    foot,leg=cut(foot,relief),cut(leg,relief)
    webs=[hull(rod(SEAT+A(q,-.28,.62),SEAT+A(q,-.62,.62),.05,8),rod(c+A(q*.8,-.55,-.2),c+A(q*.8,.1,-.2),.05,8)) for q in(-.42,-.72)]
    # arm from the head to the connector, with ribs above and below as in the photo
    a0=F-AX*.62;k=K.p(-.0,-.1,1.05)
    body=lambda g:hull(rod(a0-AX*.3,a0+AX*.3,.68+g,24),K.block(0,-.12,1.3,.72+2*g,.35-g,1.75+g,.15+g,0))
    arm=body(0);wide=body(.075);v=U1(k-a0);w_=float(np.linalg.norm(k-a0))
    ribs=[wide^rod(a0+v*(w_*t-.055),a0+v*(w_*t+.055),2,12) for t in(.4,.54,.68)]
    # connector: shell with collar, ribs and a window; the plug of the lead sits in it
    sh=[K.block(0,0,1.62,1.16,0,1.75,.2,.09),K.block(0,0,1.76,1.3,1.5,1.72,.24,.06)]
    sh+=[K.bar(s*.62-.05,s*.62+.05,.5,.66,.2,1.6) for s in(-1,1)]
    sh+=[K.bar(s*.81-.02,s*.81+.03,-.06,.06,.1,1.55,.01) for s in(-1,1)]     # parting line of the mould
    pl=[K.block(0,0,1.44,1.0,1.6,2.98,.17,.07),K.block(0,0,1.54,1.08,2.45,2.86,.18,.05)]
    pl+=[K.bar(s*.75-.04,s*.75+.04,-.36,.36,q,q+.09,.015) for s in(-1,1) for q in(1.92,2.1,2.28)]
    pl+=[K.block(0,.56,.62,.24,1.35,2.35,.06,.04),K.block(0,.68,.66,.14,2.12,2.36,.05,.03)]      # catch
    lock=[paint(rod(K.p(q,.52,2.64),K.p(q,.57,2.64),.1,12),'markw') for q in(-.45,.45)]
    seal=[paint(rod(K.p(q,-.05,2.9),K.p(q,-.05,3.08),.17,12),'yellow') for q in(-.42,0,.42)]
    pl=[paint(union(pl),'dome')]
    g=cut(union([head,foot,leg,arm]+webs+ribs+sh),[rod(SEAT-OUT*.2,SEAT+OUT*1.2,.34,16)]);g=paint(g,'plastic')
    sleeve=paint(rod(SEAT,SEAT+OUT*.5,.38,16)-rod(SEAT-OUT*.1,SEAT+OUT*.6,.32,16),'zinc')
    d=U1(axis('cam_sensor.lead'));ws=[]
    for q,m,o in((-.42,'markw',(-.13,.02,.1)),(0,'loom',(0,0,-.1)),(.42,'markw',(.13,-.02,.08))):
        a=K.p(q,-.05,3.0);ws.append(([a,a+K.d*.22,LD-d*.3+A(*o)*1.2,LD+d*.12+A(*o)],m))
    return union([g,ring,sleeve,cable_mouth('cam_sensor.lead',.36)]+pl+lock+seal+wires(ws,.085,6,6))
add('cam_sensor',sensor(),'plastic',38,.008)
sb=SEAT+OUT*.5
add('cam_sensor_bolt',[bolt(sb,OUT,.4,washer=1.22),thread(SEAT-OUT*.75,sb+OUT*.05,.3,.17,'zinc',8)],'zinc',36,.008)
# room the valve cover has to leave: arch in the front wall, bore through its foot
def room(g=.12):
    c=S(-1.2)+A(.28,0,.35);arch=prism(disc_outline([(0,0,1.62),(-6,0,1.62)],56),2.3,(c[0],-.55,c[2]),OUT,(0,0,1))
    return union([arch,rod(S(-1.5),S(3.0),.6+g,32),rod(S(2.6),E1,.8+g,32)])
# ================================================= connector of the crankshaft position sensor
W0=at('crank_sensor_connector.wire');C0=at('crank_sensor_connector.lead')
def crank():
    y0=TC[1];x0=TC[0];H=Frame((x0+.25,y0-1.12,TC[2]-1.35),(0,0,-1),(1,0,0))
    if H.n[1]>0:H.x=-H.x;H.n=-H.n
    # steel holder: round foot on the boss, strap down behind the connector with turned edges, tongue in the connector
    st=[prism(disc_outline([(0,0,.93)],28),.18,(x0,y0,TC[2]),OUT,(0,0,1),.03),
        prism(rrect(1.2,4.6,.2),.18,(x0+.18,y0,TC[2]-2.35),OUT,(1,0,0),.03)]
    st+=[prism(rrect(.12,3.0,.04),.36,(x0+.18+s*.54,y0-.06,TC[2]-2.9),OUT,(1,0,0),.03) for s in(-1,1)]
    st=paint(cut(union(st),[rod((x0,y0+.2,TC[2]),(x0,y0-1,TC[2]),.34,24)]),'metalblk')
    # half on the sensor side (above), half of the lead (below)
    up=[H.block(0,0,1.95,1.4,0,2.0,.18,.09),H.block(0,0,2.12,1.56,1.72,2.0,.22,.06),H.block(0,0,1.6,1.05,-.22,.1,.2,.07)]
    up+=[H.bar(q-.05,q+.05,.62,.79,.15,1.8,.02) for q in(-.82,-.5,.5,.82)]
    up+=[H.bar(s*1.0-.06,s*1.0+.06,-.35,.35,q,q+.12,.02) for s in(-1,1) for q in(.35,.65,.95)]
    clip=[H.block(0,-.76,.9,.3,.5,1.5,.05,.03)]                               # guide on the back that slides over the tongue of the holder
    dn=[H.block(0,0,1.74,1.2,1.8,3.55,.16,.08),H.block(0,0,1.92,1.36,2.95,3.4,.18,.06)]
    dn+=[H.bar(s*.9-.05,s*.9+.05,-.4,.4,q,q+.11,.02) for s in(-1,1) for q in(2.25,2.48,2.71)]
    dn+=[H.block(0,.66,.74,.26,1.45,2.75,.06,.04),H.block(0,.82,.8,.16,2.5,2.78,.05,.03)]
    dn+=[paint(rod(H.p(q,0,3.45),H.p(q,0,3.68),.2,12),'dark') for q in(-.5,0,.5)]
    d=U1(axis('crank_sensor_connector.lead'));ws=[]
    for q,m,o in((-.5,'loom',(-.13,.03,0)),(0,'wirered',(0,-.1,0)),(.5,'loom',(.13,.04,0))):
        a=H.p(q,0,3.5);ws.append(([a,a+H.d*.45,C0-d*.4+A(*o)*1.2,C0+d*.12+A(*o)],m))
    # the wire of the sensor comes up in front, turns over and enters from above
    t=H.p(0,.0,-.15);wz=W0[2]
    loop=paint(pipe([W0,W0+A(0,0,1.2),A(W0[0]+.05,W0[1],TC[2]-1.15),A(W0[0]+.2,W0[1]+.18,TC[2]-.62),A((W0[0]+t[0])/2,(W0[1]+t[1])/2,TC[2]-.4),A(t[0]-.12,t[1]-.12,TC[2]-.62),A(t[0],t[1],TC[2]-1.05),t],.25,10,3),'tapeblk')
    boot=paint(rev([(0,0),(.5,0),(.46,.12),(.36,.18),(.4,.26),(.34,.34),(.27,.44),(0,.44)],H.p(0,0,-.18),(0,0,1),14),'dark')
    return union([st,paint(union(up+clip+dn[:-3]),'connector'),*dn[-3:],loop,boot,cable_mouth('crank_sensor_connector.lead',.31)]+wires(ws,.095))
add('crank_sensor_connector',crank(),'connector',38,.008)
cb=A(TC[0],TC[1]-.18,TC[2])
add('crank_sensor_connector_bolt',[bolt(cb,OUT,.46,washer=1.4),thread(cb+A(0,1.35,0),cb+A(0,-.05,0),.3,.17,'zinc',8)],'zinc',36,.008)
finish()
# ================================================= joints
R=lambda v:[round(float(q),3) for q in v];N={}
def again(i,**k):j={q:v for q,v in J_[i].items() if q not in('pads','sink')};j.update(on='',at=R(at(i)));j.update(k);N[i]=j
again('cylinder_head.cam_sensor',by='rests');N['cam_sensor.valve_cover.1']=None;N['cam_sensor.valve_cover.2']=None
new=lambda a,b,t,p,d,s,**k:dict(a=a,b=b,type=t,on='',at=R(p),dir=R(d),size=s,src='estimate',**k)
N['timing_cover_upper.cam_sensor']=new('timing_cover_upper','cam_sensor','face',SEAT,OUT,1.0,open=False,by=['cam_sensor_bolt'])
N['cam_sensor.bolt']=new('timing_cover_upper','cam_sensor_bolt','thread',SEAT,OUT,.6)
N['cam_sensor.bolt.seat']=new('cam_sensor','cam_sensor_bolt','face',sb,OUT,.95,open=False,by='rests')
again('timing_cover_upper.crank_sensor_connector',open=False,by=['crank_sensor_connector_bolt'])
N['crank_sensor_connector.bolt']=new('timing_cover_upper','crank_sensor_connector_bolt','thread',TC,OUT,.6)
N['crank_sensor_connector.bolt.seat']=new('crank_sensor_connector','crank_sensor_connector_bolt','face',cb,OUT,1.2,open=False,by='rests')
json.dump(N,open('/home/user/w/groups/engine_sensors/anchors.json','w'),indent=1)
# cutter for the owner of the valve cover, kept apart from the group
for o in list(bpy.data.objects):bpy.data.objects.remove(o)
csg.make('valve_cover_cutout',room(),'red',lib.col,MATS)
bpy.ops.wm.save_as_mainfile(filepath='/home/user/w/groups/engine_sensors/cover_cutout.blend',compress=True)
