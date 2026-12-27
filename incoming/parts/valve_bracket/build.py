import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('valve_bracket')
A=lambda *p:np.array(p,float)
def unit(v):v=np.array(v,float);return v/np.linalg.norm(v)
def ax(q,h,x,bev=0):return prism(q,h,(x,0,0),(1,0,0),(0,1,0),bev)      # outline (y,z), along +x
def ay(q,h,y,bev=0):return prism(q,h,(0,y,0),(0,-1,0),(1,0,0),bev)     # outline (x,z), from y to the front
def az(q,h,z,bev=0):return prism(q,h,(0,0,z),(0,0,1),(1,0,0),bev)      # outline (x,y), up
def fillet(q,r,n=4,closed=True):
    """outline with rounded corners; r one radius or one per corner"""
    q=[A(*p) for p in q];N=len(q);r=[r]*N if np.isscalar(r) else r;o=[]
    for i in range(N):
        if r[i]<=0 or (not closed and i in(0,N-1)):o.append(tuple(q[i]));continue
        a,b,c=q[i-1],q[i],q[(i+1)%N];u,v=unit(a-b),unit(c-b);t=math.acos(max(-1,min(1,u@v)));l=min(r[i]/math.tan(t/2),.49*np.linalg.norm(a-b),.49*np.linalg.norm(c-b));R=l*math.tan(t/2)
        if math.pi-t<.05:o.append(tuple(b));continue
        m_=b+unit(u+v)*R/math.sin(t/2);s=b+u*l-m_;e=b+v*l-m_;w=math.acos(max(-1,min(1,(s@e)/(R*R))))
        for k in range(n+1):f=k/n;o.append(tuple(m_+(s*math.sin((1-f)*w)+e*math.sin(f*w))/math.sin(w)))
    return o
def rr(a0,a1,b0,b1,r,n=3):return fillet([(a0,b0),(a1,b0),(a1,b1),(a0,b1)],r,n)
def fold(q,t,r=.3,n=4):
    """section of a bent sheet: q = its outer line, t = thickness to the left of the line"""
    q=fillet(q,r,n,False);p=np.array(q);d=np.diff(p,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];m_=np.vstack([d[:1],d[:-1]+d[1:],d[-1:]]);m_/=np.linalg.norm(m_,axis=1)[:,None]
    k=np.r_[1,1/np.maximum(.5,(m_[1:-1]*d[1:]).sum(1)),1];s=p+np.c_[-m_[:,1],m_[:,0]]*(t*k)[:,None];return [tuple(x) for x in p]+[tuple(x) for x in s[::-1]]
def ring_clamp(p,d,r,ref,w=.62):
    """spring clamp: band with an open slot and two raised tabs"""
    p=np.array(p,float);d=unit(d);x=np.array(ref,float);x=unit(x-d*(x@d));y=np.cross(d,x)
    b=rev([(r,-w/2),(r+.07,-w/2),(r+.07,w/2),(r,w/2)],p,d,28)
    f=lambda a,b_,c,e,g,h:place(M.cube((b_-a,e-c,h-g)).translate((a,c,g)),p,d,x)      # x = ref, y across, z along the hose
    b=b-f(0,r+.5,-.3,.3,-w*.17,w*.17)
    t=[f(r-.0,r+.5,.13,.2,-w/2,w/2)-f(r+.12,r+.36,0,.4,-w*.28,w*.28),f(r-.0,r+.5,-.2,-.13,-w*.42,w*.42),f(r+.43,r+.5,.13,.33,-w/2,w/2),f(r+.43,r+.5,-.33,-.13,-w*.42,w*.42),f(r-.0,r+.07,-.2,-.12,-w*.42,w*.42),f(r,r+.07,.12,.2,-w/2,w/2)]
    return paint(union([b]+t),'steel')
def barb(p,d,r,ins,n=20):
    """hose end of a molded nipple from .4 behind the mouth of the hose to its tip, with the bore"""
    return rev([(0,-.4),(r,-.4),(r,ins*.6),(r*1.1,ins*.72),(r*.92,ins),(r*.6,ins),(r*.6,ins-.5),(0,ins-.5)],p,d,n)
def weldnut(p,d,r,h,b,n=16):p=np.array(p,float);d=np.array(d,float);return rod(p-d*.02,p+d*h,r,6)-rod(p-d,p+d*(h+1),b,n)
def screw(p,d,l,r,hr,washer=1.35):
    """flange bolt seated on p, shank l long"""
    p=np.array(p,float);d=unit(d);return [bolt(p,d,hr,washer=washer),paint(rod(p+d*.02,p-d*(l-.12),r,14),'steel'),paint(rod(p-d*(l-.13),p-d*l,r,14,r*.75),'steel')]
P='plastic';Zu=A(0,0,1.)
T=.22;ZS=-5.9                                     # sheet, top of the shelf
wall=at('body.valve_bracket');ZB=float(wall[2])
egr,egd=at('egr_boost_solenoid.boost_sensor_solenoid_hose'),axis('egr_boost_solenoid.boost_sensor_solenoid_hose')
pi_,pid=at('purge_solenoid.purge_intake_hose'),axis('purge_solenoid.purge_intake_hose')
pt,ptd=at('purge_solenoid.purge_tank_hose'),axis('purge_solenoid.purge_tank_hose')
vh,vhd=at('vtcs_switch.hose'),axis('vtcs_switch.hose')
# places of the parts on the bracket
FX=-64.7                                          # face of the upright plate for the pressure sensor
S1,S2=A(FX,25.2,-4.72),A(FX,29.9,-4.72)           # its two bolts
ZT=-8.5;PB=A(-62.0,20.7,ZT)                       # low tab and its bolt
CC=A(-60.05,28.35,-10.35)                         # foot of the vacuum switch
SP=A(-63.45,27.35,ZS-.55)                         # mouth of the hose on the sensor's port
# ================================================= bracket
shelf_=fillet([(-69.75,25.2),(-65.35,25.2),(-64.95,24.9),(-64.75,23.75),(-61.05,23.95),(-60.95,25.2),(-61.75,26.75),(-61.95,27.0),(-61.95,29.45),(-64.4,30.6),(-66.0,29.85),(-70.0,27.95)],[.25,.3,.3,.0,.0,.5,.3,.15,.5,.5,.6,.45])
B=[az(shelf_,T,ZS-T)]
# ramp and low tab: one sheet, bent twice
prof=ax(fold([(24.6,ZS),(23.75,ZS),(21.55,ZT),(18.0,ZT)],T,.35),12,-68)
ramp=az(fillet([(-64.75,24.3),(-61.0,24.3),(-60.75,22.6),(-60.62,21.2),(-60.62,19.3),(-60.75,18.75),(-61.35,18.55),(-62.4,19.35),(-63.2,20.1),(-63.35,21.0),(-62.85,21.6),(-62.55,21.75),(-62.7,22.15),(-64.55,23.5)],[0,0,.5,.4,.3,.3,.3,.3,.45,.45,.3,.12,.15,.4]),6,-10)
B.append(prof^ramp)
for x0,x1 in((-64.35,-63.35),):B.append(hull(ball((x0+.6,23.35,ZS-.42),.13,8),ball((-62.35,21.95,ZT+.42),.13,8)))     # pressed bead of the ramp
# front lip, open where the hose of the solenoid passes
lip=ax(fold([(25.7,ZS),(25.2,ZS),(25.2,ZS-1.0)],T,.25),4.55,-69.72)
B.append(lip^ay(fillet([(-69.8,-5),(-69.8,-6.5),(-69.35,-6.7),(-69.25,-6.14),(-67.05,-6.14),(-66.9,-6.75),(-65.6,-6.75),(-65.2,-6.3),(-65.2,-5)],.12,3),3,27))
B.append(pipe([(-69.1,26.75,ZS-.06),(-68.2,26.8,ZS-.0),(-66.9,27.0,ZS-.0),(-65.9,27.15,ZS-.06)],.16,10,3))                # bead of the shelf
B.append(rev([(0,-.1),(.34,-.1),(.34,.06),(.25,.2),(0,.23)],(-62.55,25.35,ZS),(0,0,1),18))                               # rivet head
# upright plate for the sensor, folded up out of the shelf
up=[(24.55,ZS-T),(24.45,-5.0),(24.45,-4.5),(24.9,-4.02),(25.6,-4.02),(26.3,-4.6),(28.7,-4.6),(29.4,-4.02),(30.3,-4.02),(31.15,-4.3),(31.15,-5.4),(30.2,ZS-T)]
B.append(ax(fillet(up,[0,.3,.3,.4,.4,.4,.4,.4,.4,.3,.3,0]),T,FX-T))
B+=[Y(24.6,30.2,FX-T-.02,ZS+.02,.15,10)]
for s in(S1,S2):B.append(weldnut(s-A(T,0,0),(-1,0,0),.62,.5,.29))
# arm behind the sensor with the ear that holds its connector
arm=ay(fillet([(FX-T,-5.55),(-61.2,-5.35),(-60.35,-5.3),(-60.35,-4.95),(-61.4,-4.75),(-62.6,-4.2),(-63.3,-4.05),(-63.5,-3.45),(-64.2,-3.2),(FX-T,-3.35)],[0,.2,.2,.1,.4,.3,.25,.3,.35,.25]),T,31.15)
B.append(arm)
B.append(az(fillet([(-61.4,31.15),(-61.4,30.93),(-60.5,30.3),(-59.6,28.98),(-58.55,28.98),(-58.55,29.7),(-60.0,31.15)],[0,0,.2,.15,.15,.3,.3]),.2,-5.3))
# hanger for the vacuum switch
hz=ay(fold([(-63.2,ZS),(-61.95,ZS),(-61.95,CC[2]),(-58.4,CC[2])][::1],-T,.3),2.45,29.45)
hz=ay(fold([(-63.0,ZS-T),(-61.95-T,ZS-T),(-61.95-T,CC[2]-T),(-58.0,CC[2]-T)],T,.3),2.45,29.45)
B.append(hz^az(fillet([(-64,27.0),(-60.4,27.0),(-58.75,27.35),(-58.55,28.4),(-58.75,29.45),(-64,29.45)],[0,.3,.6,.6,.6,0]),9,-12))
B.append(hull(ball((-61.95,28.2,-7.0),.12,8),ball((-61.95,28.2,-9.4),.12,8)))
# leg down to the body, a channel with a foot
lg=[(24.6,ZS-.1),(24.6,-11.0),(18.75,ZB+T+.02),(18.75-.02,ZB+T),(15.9,ZB+T)]
lg=[(24.62,ZS-.08),(24.62,-11.0),(18.7,ZB),(15.9,ZB)]
front=lambda i:ay(fillet([(-65.25+i,-5.95),(-65.25+i,-11.5),(-63.95+i,-17),(-63.95+i,-29),(-59.25-i,-29),(-59.25-i,-25.0),(-61.1-i,-19.5),(-62.25-i,-11.5),(-62.25-i,-5.95)],[0,1,1,0,0,1.5,2,1,0]),14,28)
leg=ax(fold(lg,-T,.45),9,-67)
fz=az(fillet([(-63.95,15.95),(-59.25,15.95),(-59.25,30),(-63.95,30)],[.6,.6,0,0]),2.0,ZB-1)
F=front(0);B.append(((leg-ax([(10,ZB+.8),(18.6,ZB+.8),(18.6,-29),(10,-29)],9,-67))^F)+((leg^fz)^ax([(10,ZB+.8),(18.65,ZB+.8),(18.65,-29),(10,-29)],9,-67)))
ch=ax(fold(lg[:3],-.85,.45),9,-67)^ax([(30,-6),(30,ZB+.5),(10,ZB+.5),(10,-6)],9,-67)
B.append((ch^F)-front(T))
B.append(pipe([(-63.6,24.6,-7.6),(-63.6,24.6,-8.8),(-63.6,24.6,-10.2)],.2,8,2))
FB=[A(wall[0]+s*1.35,float(wall[1])+.05,ZB+T) for s in(-1,1)]
hole=[X(FX-1,FX+.5,s[1],s[2],.33,16) for s in(S1,S2)]+[Z(PB[2]-.6,PB[2]+.6,PB[0],PB[1],.36,16),Z(SP[2]-.4,SP[2]+1,SP[0],SP[1],.52,20),Z(CC[2]-1,CC[2]+.3,CC[0],CC[1],.33,16)]+[Z(ZB-.5,ZB+1,f[0],f[1],.36,16) for f in FB]
hole+=[az(rr(-67.6,-66.5,28.0,28.45,.2),1,ZS-.6),az(rr(-69.3,-68.5,27.4,27.75,.15),1,ZS-.6),ay(fillet([(-63.3,-15),(-62.2,-15),(-62.2,-18.5),(-62.9,-18.5)],.4),9,27)]
add('valve_bracket',cut(union(B),hole),'zinc')
# ================================================= pressure sensor with its connector
ay0,az0=27.75,-4.72                               # axis of the connector
def sect(i,x):return [(x,y,z) for y,z in fillet([(25.98+i,-5.62+i),(28.75-i,-5.62+i),(28.75-i,-4.45-i),(28.4-i,-4.05-i),(26.35+i,-4.05-i),(25.98+i,-4.45-i)],.12,2)]
fl=disc_outline([(S1[1],S1[2],.93),(S2[1],S2[2],.93)],24);fl2=disc_outline([(26.2,-4.72,.93),(28.9,-4.72,.93)],24)
sen=[ax(fl,.62,FX,.06),X(FX,FX+.72,S1[1],S1[2],.86,28),X(FX,FX+.72,S2[1],S2[2],.86,28),loft([sect(0,FX+.3),sect(0,-61.3),sect(.1,-61.15)])]
sen+=[ax(rr(26.3,28.6,-5.45,-4.3,.2),1.0,-61.6,.05),ax(rr(ay0-1.02,ay0+1.02,az0-.72,az0+.7,.3),3.0,-61.0,.05)]                  # neck and socket shell
sen+=[ax(rr(ay0-1.12,ay0+1.12,az0-.82,az0+.84,.32),.2,-60.6,.04)]
sen+=[ax(rr(ay0-.95+k*.5-.05,ay0-.95+k*.5+.05,az0+.56,az0+.82,.03,1),.7,-60.45) for k in(0,1,2,3)]+[az(rr(-59.5,-58.6,ay0-.3,ay0+.3,.06,2),.18,az0+.65)]
sen+=[az(rr(-64.2,-61.4,y-.05,y+.05,.04,1),.1,-4.09) for y in(26.42,28.25)]                                                      # ribs beside the label
sen+=[ay(rr(-64.2,-61.6,-5.0,-4.88,.05,2),.14,26.15)]
sen.append(rod((SP[0],SP[1],-5.3),(SP[0],SP[1],SP[2]+.1),.3,18));sen.append(rod((SP[0],SP[1],-5.55),(SP[0],SP[1],-5.75),.42,18))
sen.append(barb(SP,(0,0,-1),.2,.75,16))
sen=cut(union(sen),[X(FX-1,FX+2,s[1],s[2],.34,16) for s in(S1,S2)]+[az(rr(-64.02,-62.2,26.5,28.1,.08),.03,-4.065)])
sen=paint(sen,P)
sl=[paint(rod(s+A(.02,0,0),s+A(.75,0,0),.46,20)-rod(s-A(1,0,0),s+A(2,0,0),.33,16),'steel') for s in(S1,S2)]                     # steel sleeves in the ears
lab=[paint(az([(-64.0,27.1),(-62.2,27.1),(-62.2,27.7),(-62.32,28.08),(-64.0,28.08)],.05,-4.09),'yellow'),paint(az([(-64.0,26.52),(-62.2,26.52),(-62.2,27.11),(-64.0,27.11)],.05,-4.09),'markw')]
lab+=[paint(az(rr(-63.85,-62.2-k*.35,26.68+k*.17,26.74+k*.17,.01,1),.03,-4.06),'dark') for k in range(2)]
# mating connector (grey) with latch, then its round rear cap and the cable
cg=[ax(rr(ay0-1.0,ay0+1.0,az0-.86,az0+.72,.3),2.5,-58.85,.06),ax(rr(ay0-.62,ay0+.62,az0+.5,az0+1.0,.14),2.55,-59.35,.05),ax(rr(ay0-.95,ay0-.78,az0+.3,az0+.98,.06),2.3,-58.75,.04),ax(rr(ay0+.78,ay0+.95,az0+.3,az0+.98,.06),2.3,-58.75,.04)]
cg+=[ax(rr(ay0-1.06,ay0+1.06,az0-.92,az0+.78,.34),.16,-56.65,.04),ax(rr(ay0-1.0,ay0+1.0,az0+.88,az0+.99,.05),.28,-56.9,.03)]
DX=.9;cg=cut(union(cg),[az(rr(-58.85,-58.1,ay0-.3,ay0+.3,.08),1,az0+.9),ax(rr(ay0-.72,ay0-.66,az0+.6,az0+1.1,.02,1),3,-59.5),ax(rr(ay0+.66,ay0+.72,az0+.6,az0+1.1,.02,1),3,-59.5)])
cp=[rev([(0,0),(.9,0),(.93,.06),(.93,.2),(.88,.26),(.88,1.75),(.8,1.9),(.55,1.9),(.55,1.5),(0,1.5)],(-56.45,ay0,az0),(1,0,0),36)]+[ax(rr(ay0-.12,ay0+.12,az0-.95,az0+.95,.05,2),1.3,-56.4,.03)]
cb=[paint(rev([(0,0),(.5,0),(.5,.5),(.42,.62),(.3,.66),(0,.66)],(-55.0,ay0,az0),(1,0,0),20),'rubber'),paint(pipe([(-54.6,ay0,az0),(-53.9,ay0-.05,az0-.02),(-53.2,ay0-.3,az0-.05),(-52.75,ay0-.65,az0-.08)],.24,12,4),'loom')]
ws=[paint(union([pipe([(-52.85,ay0-.57+dy,az0-.07+dz),(-52.6,ay0-.8+dy,az0-.09+dz),(-52.4,ay0-1.02+dy,az0-.15+dz)],.07,8,2)]),c) for dy,dz,c in((.1,.05,'brass'),(-.05,.1,'white'),(-.02,-.08,'loom'))]
cg=cg.translate((DX,0,0));cp=[g.translate((DX,0,0)) for g in cp];cb=[paint(rev([(0,0),(.5,0),(.5,.5),(.42,.62),(.3,.66),(0,.66)],(-55.0+DX,ay0,az0),(1,0,0),20),'rubber'),paint(pipe([(-53.7,ay0,az0),(-53.35,ay0,az0),(-53.0,ay0-.08,az0-.02),(-52.75,ay0-.22,az0-.04)],.24,12,4),'loom')]
ws=[paint(pipe([(-52.95,ay0-.12+dy,az0-.03+dz),(-52.7,ay0-.26+dy,az0-.05+dz),(-52.45,ay0-.44+dy,az0-.09+dz)],.07,8,2),c) for dy,dz,c in((.1,.05,'brass'),(-.05,.1,'white'),(-.02,-.08,'loom'))]
wt=[paint(az(rr(-58.0+DX,-57.4+DX,ay0-.3,ay0+.3,.1),.05,az0+.97),'markw')]
add('boost_sensor',[sen]+sl+lab+[paint(cg,'grey'),paint(union(cp),'grey')]+cb+ws+wt,P)
# ================================================= solenoid valve of the sensor, hung under the shelf
zc=-7.95;xa=-69.3;H=ZS-T                          # axis of the coil, seat
eg=[ay(rr(xa-1.0,xa+1.0,zc-1.05,zc+.98,.28),2.75,29.35,.07),ay(rr(xa-.85,xa+.85,zc+.8,zc+1.5,.05,2),2.4,29.15),
    ay(rr(xa-1.0,xa+1.25,H-.42,H,.06,2),2.1,29.0),ay(rr(xa-1.06,xa+1.06,zc-1.11,zc+1.04,.3),.22,26.85,.04),ay(rr(xa-1.06,xa+1.06,zc-1.11,zc+1.04,.3),.2,28.85,.04)]
eg=[g for g in eg]+[Y(26.7,26.15,xa+.1,-7.7,.82,28,.6),Y(29.3,30.5,xa,zc,.78,28),Y(30.45,30.6,xa,zc,.78,28,.68)]
eg+=[Y(29.75+.3*k,29.87+.3*k,xa,zc,.83,24) for k in range(2)]
eb=egr-egd*.4;eg+=[pipe([(xa+.1,26.7,-7.65),(xa+.2,26.4,-7.58),tuple(egr-egd*.55),tuple(egr-egd*.2)],.31,16,4),ball(egr-egd*.75,.42,12),barb(egr,egd,.27,.9)]
EP,EPd=A(-67.15,25.95,-7.75),unit((.97,-.25,0));eg+=[rod(EP-EPd*1.6,EP-EPd*.3,.36,18),barb(EP,EPd,.2,.8,16)]
eg+=[ay(rr(xa-.78,xa+.72,-10.45,zc-.8,.12),1.9,29.3,.05),ay(rr(xa-.85,xa+.79,-10.52,-9.6,.14),.25,29.35),ay(rr(xa-.3,xa+.24,-10.62,-10.3,.06,2),1.0,29.15)]     # plug housing, open to the rear
sk=ay(rr(xa-.6,xa+.54,-10.28,-9.3,.08),1.4,29.6)
hk=[az(rr(-69.2,-68.6,27.47,27.68,.05,2),.6,H-.3),az(rr(-69.2,-68.6,27.47,27.9,.05,2),.14,ZS+.02)]        # sprung hook through the shelf
hk+=[az(rr(-68.2,-66.65,28.12,28.33,.06,2),.3,H-.35),az(rr(-67.5,-66.65,28.12,28.33,.05,2),.62,H-.32),az(rr(-67.5,-66.65,28.12,28.6,.05,2),.14,ZS+.02)]
eg=paint(cut(union(eg+hk),[sk,Y(30.2,31,xa,zc,.5,20)]),P)
add('egr_boost_solenoid',[eg,paint(Y(30.15,30.25,xa,zc,.55,20),'grey')]+[paint(ay(rr(xa+x-.12,xa+x+.06,-9.9,-9.7,.02,1),.9,28.9),'brass') for x in(-.25,.3)],P)
# ================================================= short hose from the solenoid valve to the sensor
path=np.array(spline([EP+EPd*0,EP+EPd*.45,EP+EPd*1.0,A(-65.0,25.6,-8.0),A(-63.95,26.2,-8.35),A(-63.5,27.05,-7.95),SP-Zu*.5,SP],5))
q=[pipe(path,.4,13,raw=True)-union([rod(EP-EPd*.3,EP+EPd*1.0,.215,16),rod(SP+Zu*.3,SP-Zu*.95,.215,16)])]
add('boost_sensor_hose',q,'rubber')
cl=[EP+EPd*.42,SP-Zu*.4]
add('boost_sensor_hose_clamps',[ring_clamp(cl[0],EPd,.39,(-.1,-.5,1)),ring_clamp(cl[1],-Zu,.39,(-1,-.8,0),.5)],'steel')
# ================================================= purge solenoid valve
G=.2;hz_=ZT-T                                     # its frame: ear under the tab, step up, cover
fr=ay(fold([(-63.6,hz_-G),(-60.24,hz_-G),(-60.24,-7.95),(-57.4,-7.95)],G,.16,3),6,24.5)
o1=az(fillet([(-63.0,20.2),(-62.4,19.6),(-60.2,19.6),(-60.2,21.65),(-62.6,21.65),(-63.0,21.2)],[.5,.4,0,0,.5,.3]),.7,hz_-.5)
o2=az(fillet([(-60.7,19.75),(-57.95,19.45),(-57.75,21.35),(-58.15,21.5),(-58.1,22.1),(-57.65,22.3),(-57.7,22.55),(-60.05,23.0),(-60.7,23.0)],[0,.25,.15,.12,.12,.12,.15,.2,0]),2,-8.68)
F_=(fr^o1)+(fr^o2)+(fr^ax(rr(19.62,21.65,-9,-7.8,.01,1),.5,-60.46))
F_+=ay(fold([(-57.95,-8.3),(-57.95,-7.95),(-58.4,-7.95)],.0+G,.1,2),.01,20)
F_=cut(union([F_,ax(fold([(19.9,-7.75),(19.5,-7.75),(19.5,-8.3)],-G,.15,3),1.9,-59.95),weldnut(PB-Zu*(T+G),(0,0,-1),.62,.45,.29)]),[Z(PB[2]-.8,PB[2],PB[0],PB[1],.33,16),Z(-8.5,-7,-58.75,20.35,.16,12)])
F_=paint(F_,'zinc')
# valve head with both ports
hx0,hx1=-60.12,-58.9
hd=[ax(fillet([(14.35,-7.55),(15.75,-8.25),(20.0,-8.25),(20.0,-7.98),(18.72,-7.6),(18.5,-6.3),(14.8,-6.05),(14.35,-6.4)],[.3,.3,0,0,.2,.35,.35,.3]),hx1-hx0,hx0,.09)]
hd+=[ax(fillet([(14.25,-7.2),(18.75,-7.2),(18.75,-7.05),(14.25,-7.05)],.04,2),hx1-hx0+.16,hx0-.05)]                                # parting edge
hd+=[ay(rr(hx0+.1,hx1-.1,-6.4,-6.0,.05,2),.12,y) for y in(15.45,18.2)]
hd+=[rod(A(-59.85,17.7+.1,-6.5),A(-59.85,17.7+.1,-7.9),.4,18)]
for p,d,r in((pi_,pid,.44),(pt,ptd,.41)):
    r=r;hd+=[rod(p-d*1.75,p-d*.5,r*1.42,26,r*1.3),rod(p-d*.75,p-d*.22,r*1.05,24),barb(p,d,r,1.3,24)]
hd+=[az(rr(-60.15,-57.75,19.62,22.35,.2),1.12,-9.12,.05),ay(rr(-60.1,-59.1,-9.0,-7.98,.12),1.6,20.6)]                              # coil under the cover
hd+=[az(rr(-60.2,-57.7,y,y+.12,.03,1),.95,-9.17) for y in(20.2,21.75)]
hd+=[ax(rr(20.6,21.8,-9.12,-8.25,.15),1.2,-58.2,.04)]
YC=21.2;ZC=-8.72
pc=[ax(rr(YC-.72,YC+.72,ZC-.52,ZC+.46,.18),1.75,-57.5,.06),ax(rr(YC-.32,YC+.32,ZC+.4,ZC+.66,.08),1.4,-57.6,.04),ax(rr(YC-.79,YC+.79,ZC-.59,ZC+.53,.2),.16,-56.1,.04)]
pc+=[paint(az(rr(-57.05,-56.55,YC-.26,YC+.26,.05,2),.05,ZC+.64),'markw')]
pw=[paint(pipe([(-55.95,YC+dy,ZC),(-55.6,YC+dy,ZC-.03),(-55.3,YC-.1+dy,ZC-.2),(-55.1,YC-.2+dy,ZC-.55)],.1,8,3),c) for dy,c in((-.3,'white'),(0,'teal'),(.3,'wirered'))]
hd=paint(cut(union(hd),[Z(-6.4,-6.0,-59.5,16.7,.22,16)]),P)
add('purge_solenoid',[F_,hd,paint(union(pc[:3]),P),pc[3]]+pw,P)
# ================================================= vacuum switch
c0=CC[2];s=[paint(rev([(0,0),(.75,0),(.75,.18),(.62,.24),(.62,.5),(1.2,.62),(1.32,.75),(1.36,1.3),(1.5,1.36),(1.5,1.5),(0,1.5)],CC,Zu,32),P)]
s+=[paint(rev([(0,1.45),(1.6,1.45),(1.64,1.5),(1.64,1.72),(1.6,1.77),(0,1.77)],CC,Zu,40),'steel')]
s+=[paint(rev([(0,1.7),(1.56,1.7),(1.55,2.45),(1.48,2.62),(1.36,2.68),(1.3,2.66),(1.22,2.64),(0,2.66)],CC,Zu,40),'loom')]
s+=[paint(union([rod(CC+Zu*.65+A(math.cos(a),math.sin(a),0)*.5,CC+Zu*.65+A(math.cos(a),math.sin(a),0)*1.38,.09,8) for a in np.arange(8)*math.pi/4+.2]),P)]
k=vh-vhd*.4;top=k-vhd*.35
s+=[paint(union([pipe([CC+A(.15,-.9,1.05),CC+A(.15,-1.45,1.35),A(top[0]+.12,top[1]+.28,top[2]-.05),A(*(k-vhd*.08)),A(*vh)],.24,14,5),barb(vh,vhd,.2,.8,16),hull(ball(CC+A(.15,-1.0,1.05),.4,10),ball(CC+A(.15,-1.42,1.1),.36,10))]),P)]
s+=[paint(union([ax(rr(29.75,31.0,c0+.55,c0+1.35,.14),1.9,-60.75,.05),ay(rr(-60.7,-59.4,c0+.6,c0+1.3,.1),1.0,30.3)])-ax(rr(29.88,30.87,c0+.68,c0+1.22,.08),1.0,-59.7),P)]
s+=[paint(rod(CC+Zu*.1,CC-Zu*.95,.29,14),'steel')]
s+=[paint(rev([(0,2.6),(.35,2.6),(.35,2.72),(.28,2.76),(0,2.76)],CC,Zu,20),'loom')]
add('vtcs_switch',s,P)
# ================================================= fasteners
add('boost_sensor_bolts',sum([screw(s+A(.75,0,0),(1,0,0),1.95,.285,.52,1.32) for s in(S1,S2)],[]),'zinc')
add('purge_solenoid_bolt',screw(PB,Zu,1.05,.285,.55,1.4),'zinc')
nb=CC-Zu*T;d=-Zu;add('vtcs_switch_nut',union([rod(nb,nb+d*.1,.72,22),rod(nb+d*.08,nb+d*.55,.55,6),rod(nb+d*.55,nb+d*.62,.55,6,.46)])-rod(nb-d,nb+d*2,.295,14),'zinc')
add('valve_bracket_bolts',sum([screw(f,Zu,1.35,.3,.58,1.4) for f in FB],[]),'zinc')
finish()
# ================================================= joints
J={}
def j(i,a,b,t,p,d,s,**k):J[i]=dict(a=a,b=b,type=t,on='',at=[round(float(v),3) for v in p],dir=[float(v) for v in d],size=s,src='estimate',**k)
b_='valve_bracket';foot=A(wall[0],wall[1],ZB)
j('body.'+b_,'body',b_,'face',foot,Zu,[4.0,2.0],open=False,by=[b_+'_bolts'])
for i,f in enumerate(FB,1):j(f'body.{b_}_bolts.{i}','body',b_+'_bolts','thread',(f[0],f[1],ZB),Zu,.6);j(f'{b_}.bolts.{i}',b_,b_+'_bolts','thread',f,Zu,1.2)
j(b_+'.boost_sensor',b_,'boost_sensor','face',(S1+S2)/2,(1,0,0),[5.6,1.2],open=False,by=['boost_sensor_bolts'])
for i,s in enumerate((S1,S2),1):j(f'{b_}.boost_sensor_bolts.{i}',b_,'boost_sensor_bolts','thread',s,(1,0,0),.6);j(f'boost_sensor.bolts.{i}','boost_sensor','boost_sensor_bolts','thread',s+A(.75,0,0),(1,0,0),1.1)
j(b_+'.purge_solenoid',b_,'purge_solenoid','face',PB-Zu*T,-Zu,[1.8,1.6],open=False,by=['purge_solenoid_bolt'])
j('purge_solenoid.bolt','purge_solenoid','purge_solenoid_bolt','thread',PB-Zu*T,Zu,.6);j(b_+'.purge_solenoid_bolt',b_,'purge_solenoid_bolt','thread',PB,Zu,1.2)
j(b_+'.vtcs_switch',b_,'vtcs_switch','face',CC,Zu,1.5,open=False,by=['vtcs_switch_nut'])
j('vtcs_switch.nut','vtcs_switch','vtcs_switch_nut','thread',CC-Zu*(T+.3),-Zu,.58);j(b_+'.vtcs_switch_nut',b_,'vtcs_switch_nut','thread',CC-Zu*T,-Zu,1.2)
j(b_+'.egr_boost_solenoid',b_,'egr_boost_solenoid','face',(-68.75,27.9,H),-Zu,[1.6,1.5],open=False,by='itself')
j('egr_boost_solenoid.boost_sensor_hose','egr_boost_solenoid','boost_sensor_hose','nipple',EP,EPd,.8)
j('boost_sensor.boost_sensor_hose','boost_sensor','boost_sensor_hose','nipple',SP,-Zu,.8)
for i,(p,d) in enumerate(((cl[0],EPd),(cl[1],-Zu)),1):j(f'boost_sensor_hose.clamps.{i}','boost_sensor_hose','boost_sensor_hose_clamps','clamp',p,d,.8)
import anchors as an_
for i in('egr_boost_solenoid.boost_sensor_solenoid_hose','purge_solenoid.purge_intake_hose','purge_solenoid.purge_tank_hose','vtcs_switch.hose'):
    e=dict(json.load(open('/home/user/w/src2/spec/anchors.json'))[i]);e['on']='';e['at']=[round(float(v),3) for v in an_.at(i)];e.pop('pads',None);J[i]=e
json.dump(J,open('/home/user/w/groups/valve_bracket/anchors.json','w'),indent=1)
