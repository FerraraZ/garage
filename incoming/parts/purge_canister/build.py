import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('purge_canister')
A=lambda *p:np.array(p,float);Zu=A(0,0,1.)
P='plastic'
def az(q,h,z,bev=0):return prism(q,h,(0,0,z),(0,0,1),(1,0,0),bev)      # outline (x,y), up
def ax(q,h,x,bev=0):return prism(q,h,(x,0,0),(1,0,0),(0,1,0),bev)      # outline (y,z), along +x
def rr(a0,a1,b0,b1,r,n=4):
    o=[]
    for cx,cy,t in((a1-r,b0+r,-90),(a1-r,b1-r,0),(a0+r,b1-r,90),(a0+r,b0+r,180)):
        o+=[(cx+r*math.cos(math.radians(t+90*k/n)),cy+r*math.sin(math.radians(t+90*k/n))) for k in range(n+1)]
    return o
def arc(cx,cy,r,a,b,n=5):return [(cx+r*math.cos(math.radians(a+(b-a)*k/n)),cy+r*math.sin(math.radians(a+(b-a)*k/n))) for k in range(n+1)]
v,vd=at('purge_canister.canister_vapor_hose'),axis('purge_canister.canister_vapor_hose')
t,td=at('purge_canister.purge_tank_hose'),axis('purge_canister.purge_tank_hose')
mid=at('body.purge_canister');rear=at('body.purge_canister_rear');ZR=float(mid[2])
C=A((v[0]+t[0])/2+1.05,(v[1]+t[1])/2+.75,0)      # axis of the can: the hose ends sit off centre
ZT=float(v[2])-.75;ZB=-24.42                      # flat top, underside of the can
c=lambda z:A(C[0],C[1],z)
# ================================================= can
R=3.92
pr=[(0,ZB),(R-.3,ZB)]+arc(R+.13,ZB+.2,.2,-90,0,2)+arc(R+.13,ZB+.26,.2,0,90,2)                            # rolled edge
pr+=[(R+.13,ZB+.46),(R+.27,ZB+.46),(R+.27,ZB+.56),(R+.04,ZB+.56)]+[(R,ZB+.72)]                               # ledge above it
pr+=[(R-.1,ZT-2.15)]+arc(R-.35,ZT-2.0,.25,10,60,2)+arc(R-.02,ZT-1.35,.42,235,180,3)                        # shoulder, drawn in
pr+=arc(R-1.02,ZT-.55,.55,2,90,6)+[(2.35,ZT),(2.3,ZT-.07),(0,ZT-.07)]
can=[rev([(r,z-ZB) for r,z in pr],c(ZB),Zu,52)]
for p,d,r in((v,vd,.49),(t,td,.46)):
    b=p-d*((p[2]-ZT)/d[2]);q=lambda h:p+d*h
    can+=[rod(b-Zu*.2,b+Zu*.13,.98,24),rod(b+Zu*.12,b+Zu*.2,.98,24,.9),rod(b+Zu*.1,b+Zu*.42,.78,28,.6)]                 # stepped seat
    can+=[rev([(0,-.62),(r+.04,-.62),(r,-.3),(r,.95),(r*1.05,1.05),(r*1.05,1.12),(r,1.25),(r,1.5),(r*.86,1.75),(r*.6,1.75),(r*.6,.2),(0,.2)],p,d,20)]
g0=c(ZT-.07);can=union(can)
can+=text('>PP<',(C[0]+1.75,C[1]+.25,ZT-.09),(0,0,1),(1,0,0),.62,P,.08)
can=paint(can,P)
# ================================================= holder: dished ring under the can, crimped over the ledge, two legs
T=.2;zp=ZB-T;Z='zinc'
h=[rev([(0,0),(R+.26,0),(R+.44,.14),(R+.44,.62),(R+.38,.74),(R+.1,.79),(R+.1,.68),(R+.345,.62),(R+.345,.24),(R+.2,T),(0,T)],c(zp),Zu,48)]
h=[cut(h[0],[az(rr(C[0]+1.1,C[0]+2.7,C[1]-1.8,C[1]+1.8,.5),1,zp-.4),az(rr(C[0]-2.7,C[0]-1.9,C[1]-1.8,C[1]+1.8,.35),1,zp-.4)])]
x0,x1=mid[0]-1.5,mid[0]+1.5;ym=float(mid[1])
def leg(y,s,foot,xa,xb,zt):
    """bent strip: down from the plate, foot along s*y on the rail; inner corners rounded"""
    r=.3;o=[(y,zt),(y,ZR+r)]+[(y+s*(r-r*math.cos(a)),ZR+r-r*math.sin(a)) for a in np.linspace(0,math.pi/2,5)][1:]+[(y+s*foot,ZR)]
    i=[(y+s*foot,ZR+T)]+[(y+s*(r-(r-T)*math.cos(a)),ZR+r-(r-T)*math.sin(a)) for a in np.linspace(math.pi/2,0,5)]+[(y+s*T,zt)]
    return ax(o+i,xb-xa,xa)
h.append(leg(ym-.42,1,.95,x0,x1,zp+.05))
yl=float(rear[1])-1.0;w=float(size('body.purge_canister_rear')[0])/2
ft=leg(yl,1,1.95,rear[0]-w,rear[0]+w,zp+T)^az(rr(rear[0]-w,rear[0]+w,yl-4,yl+1.95,.5),9,ZR-1)
h.append(ft)
arm=[(rear[0]-w,yl+T),(rear[0]-w,C[1]+2.6),(rear[0]+w,C[1]+2.6),(rear[0]+w,yl+T)]
h.append(az(arm,T,zp))
for x in(rear[0]-w,rear[0]+w-T*.8):h.append(ax([(yl+.05,zp+.05),(yl+.05,ZR+.35),(yl+.5,ZR+T-.02),(yl+.62,ZR+T-.02),(yl+.62,ZR+.45),(yl+.3,zp+.05)],T*.8,x))      # turned-up edges
B=[at(f'body.purge_canister_bolts.{k}') for k in(1,2)]
h=cut(union(h),[Z_ for b in B for Z_ in(rod(b-Zu*.5,b+Zu*1.0,.35,18),)])
add('purge_canister',[can,paint(h,Z)],P)
s=[]
for b in B:
    p=b+Zu*T;s+=[bolt(p,Zu,.56,washer=1.4),paint(rod(p+Zu*.02,b-Zu*.95,.3,14),'steel'),paint(rod(b-Zu*.94,b-Zu*1.1,.3,14,.22),'steel')]
add('purge_canister_bolts',s,'zinc')
finish()
