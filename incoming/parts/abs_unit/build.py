import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('abs_unit')
def rr(a0,a1,b0,b1,r,n=6):
    """rounded rectangle; r one radius or four: (lo,lo) (hi,lo) (hi,hi) (lo,hi)"""
    r=[r]*4 if np.isscalar(r) else r;P=[]
    for (x,y,s),q in zip(((a0,b0,2),(a1,b0,3),(a1,b1,0),(a0,b1,1)),r):
        cx=x+(q if s in(1,2) else -q);cy=y+(q if s in(2,3) else -q);k=max(1,n if q>.12 else 1)
        P+=[(cx+q*math.cos(math.pi/2*(s+i/k)),cy+q*math.sin(math.pi/2*(s+i/k))) for i in range(k+1)]
    return P
def ax(q,h,x,bev=0):return prism(q,h,(x,0,0),(1,0,0),(0,1,0),bev)      # outline (y,z), along +x
def ay(q,h,y,bev=0):return prism(q,h,(0,y,0),(0,-1,0),(1,0,0),bev)     # outline (x,z), from y to the front
def az(q,h,z,bev=0):return prism(q,h,(0,0,z),(0,0,1),(1,0,0),bev)      # outline (x,y), up
def loft2(a,ya,b,yb):
    """straight skin between two like outlines (x,z) at two depths"""
    return loft([[(x,ya,z) for x,z in a],[(x,yb,z) for x,z in b]])
def torx(p,d,r=.42,mat='steel'):
    p=np.array(p,float);d=np.array(d,float);q=lambda h:p+d*h
    hd=rev([(0,-.3),(r*.5,-.3),(r*.5,0),(r,0),(r,.1),(r*.86,.22),(r*.5,.3),(0,.31)],p,d,16)
    return paint(hd-rod(q(.12),q(.6),r*.42,6),mat)
P=lambda n:at('abs_unit.brake_pipe_'+n+'_fittings')
ports={n:P(n) for n in('front_left','rear','primary','secondary')};pf=P('front_right');df=axis('abs_unit.brake_pipe_front_right_fittings')
top=float(at('abs_unit.brake_pipe_rear')[2]);wall=at('body.abs_unit' if 'body.abs_unit' in anchors.JOINTS else 'body.abs_unit_body_bracket');WY=float(wall[1])
x0,x1=-54.4,-45.4;y0,yr=48.3,54.72;ys=51.3;zs=-11.2;zb=-18.6;cx=(x0+x1)/2
sy,sz=51.9,-10.0                      # side studs
T=.25;Lx=-55.85;Rx=-43.5              # bracket sheet, outer faces of its two arms
# ------------------------------------------------ hydraulic block
c=.1
blk=[ax([(y0+c,top),(yr-c,top),(yr,top-c),(yr,zs+.35),(yr-.35,zs),(ys+.25,zs),(ys,zs-.25),(ys,zb+c),(ys-c,zb),(y0+c,zb),(y0,zb+c),(y0,top-c)],x1-x0-2*c,x0+c)]
ends=lambda i:[(y0+c+i,top-i),(yr-c-i,top-i),(yr-i,top-c-i),(yr-i,zs+.35),(yr-.35,zs+i),(ys+.25-i,zs+i),(ys-i,zs-.25),(ys-i,zb+c+i),(ys-c-i,zb+i),(y0+c+i,zb+i),(y0+i,zb+c+i),(y0+i,top-c-i)]
for a,b in((x0+c,x0),(x1-c,x1)):blk.append(loft([[(a+(a-b)*.5,y,z) for y,z in ends(0)],[(a,y,z) for y,z in ends(0)],[(b,y,z) for y,z in ends(c*.95)]]))
ear=hull(rod(pf-df*.55,pf,.8,28),rod(pf-df*.55-np.array([.9,0,1.0]),pf-df*.9-np.array([.9,0,.2]),.75,28));blk.append(ear)
cuts=[rod(pf,pf+df*1.5,1.1,32)]
liners=[]
for p,d in [(q,np.array([0,0,1.])) for q in ports.values()]+[(pf,df)]:
    a,b=bore(p,d,.44,.8);cuts.append(a);liners.append(b)
def drill(x,y,r,h):return rev([(0,-h-r*.45),(r,-h),(r,.01),(r+.05,.05),(r+.05,.3),(0,.3)],(x,y,top),(0,0,1),28)
cuts+=[drill(-50.35,51.1,.5,.14),drill(-49.72,51.55,.46,.2),drill(-48.6,50.0,.34,.35)]
LB=[]
def side(x,s,y,z,r):       # pressed-in ball plug in the side of the block
    cuts.append(rod((x-s*.16,y,z),(x+s*.3,y,z),r,24));LB.append(paint(ball((x-s*(r*.62+.12),y,z),r*.8,8),'steel'))
for x,s in((x0,-1),(x1,1)):side(x,s,49.6,-12.9,.5);side(x,s,49.9,-15.6,.55);side(x,s,53.6,-9.9,.36)
for t,q in(('R',ports['rear']),('LF',ports['front_left']),('M1',ports['primary']),('M2',ports['secondary'])):
    o=(1.02 if q[0]<cx else -1.05)*(1 if len(t)<2 or q[0]<cx else 1.05);cuts.append(text(t,(q[0]+o,q[1]+(.42 if t=='LF' else -.1),top),(0,0,1),(0,1,0),.44,'grey',.05))
cuts+=[paint(Z(top-.05,top+.1,q[0]+(.6 if q[0]<cx else -.45),q[1]-.72,.11,12),'dark') for q in ports.values()]
cuts.append(Z(zb-.2,zb+1.1,cx,49.9,.36,18))     # locating hole for the pin of the lower mount
block=cut(paint(union(blk),'weld'),cuts)
# ------------------------------------------------ side studs in rubber mounts
def mount(xa,xb,xe):
    s=1 if xb>xa else -1;L=abs(xb-xa);p=(xa,sy,sz);d=(s,0,0)
    r=[paint(rev([(0,-.05),(1.0,-.05),(1.0,.14),(.92,.2),(0,.2)],p,d,24),'zinc'),
       paint(rev([(0,.15),(.98,.15),(1.02,.24),(1.02,L*.36),(.86,L*.5),(1.02,L*.64),(1.02,L-.18),(.96,L-.1),(0,L-.1)],p,d,24),'rubber'),
       paint(rev([(0,L-.14),(.9,L-.14),(.9,L),(0,L)],p,d,24),'zinc'),paint(rod((xb-s*.2,sy,sz),(xb+s*.35,sy,sz),.38,16),'steel'),
       thread((xb+s*.3,sy,sz),(xe,sy,sz),.4,.19,n=12)]
    return r
mL,mR=mount(x0,Lx+T,-56.95),mount(x1,Rx-T,-42.15)
# ------------------------------------------------ pump motor
mz,mr=-15.15,3.8;mp=(cx,ys,mz);D=(0,1,0);L=WY-T-.45-ys
motor=[paint(rev([(0,-.1),(mr-.25,-.1),(mr-.25,.0),(mr,.0),(mr+.02,.28),(mr-.12,.34),(mr-.12,L-.55),(mr-.2,L-.3),(mr-.45,L-.1),(mr-.8,L),(1.75,L),(1.6,L+.12),(1.35,L+.2),(0,L+.2)],mp,D,44),'metalblk')]
for a in(35,155,215,325):
    e=math.radians(a);q=np.array([cx+math.cos(e)*(mr-.05),ys+.02,mz+math.sin(e)*(mr-.05)])
    if q[2]>zs-.6 or q[2]<zb+.4 or not x0+.4<q[0]<x1-.4:continue
    motor+=[paint(rod(q-(0,.1,0),q+(0,.3,0),.5,20),'metalblk'),torx(q+(0,.3,0),D,.36)]
# ------------------------------------------------ control module (black molding) on the front face
fr=[ay(rr(-54.95,-44.95,-18.85,-8.2,(.7,.7,.5,.5)),.75,y0,.09)]
for x,z in((-54.25,-9.05),(-46.2,-9.05),(-54.3,-18.1),(-45.6,-18.1)):fr.append(rod((x,y0-.6,z),(x,y0-.95,z),.62,24,.56))
def dome(i,dz=0):return [(-54.75+i,-13.2),(-46.1-i,-13.2),(-46.1-i,-12.1)]+[(-48.1-i+2.0*math.cos(a),-10.95-dz+2.1*math.sin(a)) for a in np.linspace(0,math.pi/2,9)]+[(-52.95+i-.55*math.sin(a),-9.4-dz+.55*math.cos(a)) for a in np.linspace(0,1.1,5)]
dm=[loft2(dome(0),47.7,dome(.12,.25),46.95),loft2(dome(.02,.2),46.97,dome(.2,.72),45.62),loft2(dome(.32,.86),45.65,dome(.5,1.05),45.3)]
dm.append(loft2(dome(.1,.6),45.92,dome(.12,.66),45.66))              # lip along the front edge
gv=[]
for x in(-52.1,-50.6,-49.1):gv.append(hull(ball((x+.1,47.4,-9.55),.11,8),ball((x-.15,46.1,-10.0),.11,8),ball((x+.1,47.4,-9),.11,8),ball((x-.15,46.1,-9),.11,8)))
seam=[]
# lower housing with the socket
hs=[loft2(rr(-55.0,-45.2,-18.45,-12.4,.5,4),47.75,rr(-54.8,-45.4,-18.3,-12.55,.55,4),45.7),
    loft2(rr(-54.6,-45.8,-17.9,-15.9,.35),45.9,rr(-54.5,-45.9,-17.75,-15.95,.4),44.3),
    ay(rr(-54.7,-45.7,-16.15,-15.75,.12),2.0,46.0)]
for x in(-53.2,-51.6,-50.0,-48.4,-46.8):hs.append(hull(ball((x,45.75,-18.1),.12,8),ball((x,45.75,-16.4),.12,8),ball((x,44.35,-16.4),.12,8),ball((x,44.3,-17.55),.12,8)))
# latch on the lower left edge
hs+=[ay(rr(-54.2,-52.4,-18.75,-17.6,.12),.35,45.95),ay(rr(-53.95,-52.65,-18.5,-18.0,.1),.55,45.95)]
# connector shell: sloped top, cut corner on the lever side, two latches, slide rail
co=lambda i,dz:[(-55.15+i,-15.7),(-49.0-i,-15.7),(-48.75-i,-15.4),(-48.8-i,-13.9-dz),(-49.1-i,-13.6-dz),(-51.15-i*.5,-12.45-dz),(-51.45-i*.5,-12.35-dz),(-54.75+i,-12.35-dz),(-55.05+i,-12.5-dz),(-55.15+i,-12.8-dz)]
cn=[loft2(co(0,0),46.2,co(0,.02),44.75),loft2(co(0,.02),44.76,co(.1,.12),44.45),loft2(co(.1,.12),44.46,co(.3,.42),44.12)]
cn.append(ay(rr(-55.3,-48.55,-15.85,-15.35,.1),1.95,45.95,.05))
for x in(-53.6,-50.2):
    cn+=[ay(rr(x-.45,x+.45,-16.35,-14.95,.1),.22,44.2,.05),ay(rr(x-.28,x+.28,-16.15,-15.85,.05),.3,44.1)]
cn+=[ay(rr(-52.0,-51.8,-15.9,-15.4,.05),.3,44.15)]
# lock lever: U-shaped slide pushed home, its grip out on the driver's side
lv=[ax(rr(44.25,45.7,-15.4,-14.95,.08),2.6,-49.2),ax(rr(44.25,44.5,-15.4,-14.2,.08),2.2,-49.2),ax(rr(45.45,45.7,-15.4,-14.2,.08),2.2,-49.2),
    ax(rr(44.6,45.35,-15.25,-14.35,.12),2.9,-49.0),ax(rr(43.95,46.0,-15.6,-13.95,.3),.32,-46.45,.08),ax(rr(44.2,45.75,-15.35,-14.2,.25),.18,-46.7)]
# wire outlet at the harness joint
hp,hd=at('abs_unit.abs_harness'),axis('abs_unit.abs_harness')
nk=[hull(rod(hp-hd*.62,hp-hd*.05,1.02,28),rod(hp-hd*1.3,hp-hd*1.0,1.1,28)),hull(rod(hp-hd*1.25,hp-hd*.9,1.05,24),ax(rr(45.7,47.7,-15.6,-13.2,.3),.4,-54.9))]
mod=union(fr+dm+hs+cn+lv+nk);mod=cut(mod,gv+[rod(hp-hd*.35,hp+hd,.78,24),ay(rr(-48.55,-47.0,-17.4,-16.6,.15),.5,44.7)])
mod=paint(mod,'plastic');wire=[paint(rod(hp-hd*.55,hp-hd*.3,.95,24),'dark')]
scr=[torx((x,y0-.95,z),(0,-1,0),.46) for x,z in((-54.25,-9.05),(-46.2,-9.05),(-54.3,-18.1),(-45.6,-18.1))]
add('abs_unit',[block]+liners+LB+mL+mR+motor+[mod]+scr+wire,'alu')
# ------------------------------------------------ stamped bracket that carries the unit
zf=-19.95;yb0,yb1=49.0,53.7;zc=-20.75
U=ay(rr(Lx,Rx,zf-T,-7,(.6,.6,.01,.01)),yb1-yb0,yb1)-ay(rr(Lx+T,Rx-T,zf,-5,(.35,.35,.01,.01)),yb1-yb0+2,yb1+1)
def arm(top_):
    o=[(yb0,-21),(yb1,-21),(yb1,-15.2),(yb1-.03,-14.6)]+[(yb1-.05-1.0*t**1.5,-14.6+4.2*t) for t in(.25,.5,.75,1)]+[(sy+.8,top_),(sy+.55,top_+.12),(sy-.75,top_+.12),(sy-1.0,top_-.05),(sy-1.12,-10.5)]+[(yb0+.05+1.7*t**1.5,-14.6+4.1*t) for t in(.75,.5,.25)]+[(yb0+.02,-14.6),(yb0,-15.2)]
    return ax(o,30,-65)
U=U^arm(-8.95)
slot=[ax(rr(sy-.45,sy+.45,sz-.45,-7,(.449,.449,.01,.01),8),30,-65)]
def arch(x,s,wy=1.3,zt=-12.2,z0=-19.2):
    q=[(x,sy-.55-wy+.0,z0),(x,sy-.55-wy,zt-wy)]+[(x,sy-.55-wy*math.cos(a),zt-wy+wy*math.sin(a)) for a in np.linspace(.4,math.pi-.4,6)]+[(x,sy-.55+wy,zt-wy),(x,sy-.55+wy,z0)]
    return q
bd=[];gr=[]
for x,s in((Lx,-1),(Rx,1)):
    q=arch(x,s,1.55);bd.append(pipe(q,.2,8,2));gr.append(pipe([(a-s*(T+.04),b,c_) for a,b,c_ in q],.15,6,2))
yc=sy-.55
win=[ax(rr(yc-.85,yc+.85,-15.1,-13.0,(.15,.15,.84,.84),7),4,Lx-2),ax(rr(yc-.8,yc+.8,-18.9,-13.0,(.2,.2,.79,.79),7),4,Rx-2)]
bx=[(-52.8,50.35,52.4),(-46.9,50.35,52.4)]
fl=[pipe([(-54.4,y,zf-.06),(-52.4,y,zf-.06),(-47.4,y,zf-.06),(-45.0,y,zf-.06)],.17,8,2) for y in(51.4,52.7)]
# strip down to the foot
st=[ax(rr(yc-.9,yc+.9,zc-.05,-19.3,.05),T,Rx-T),az(rr(Rx-T,-41.75,yc-.95,yc+.95,(.05,.55,.55,.05)),T,zc-T)]
st.append(Y(yc+.9,yc-.9,Rx-T+.02,zc-T+.27,.27,16))
# front lug with the clip pin
lg=[az(rr(-54.7,-52.6,46.9,49.4,.3),T,zf-T),ay(rr(-54.7,-52.6,zf-T,-19.05,(.1,.1,.35,.35)),T,47.15),paint(rod((-53.65,46.95,-19.5),(-53.65,46.2,-19.5),.2,14,.15),'zinc')]
fb=np.array([-42.62,yc,zc]);lb=np.array([Lx,yc,-16.75])          # the two bracket bolts
# lower rubber mount with its pin
po=[paint(rev([(0,-.1),(.95,-.1),(.95,.1),(.8,.2),(.8,.45),(.95,.6),(.95,.8),(.85,zb-zf),(0,zb-zf)],(cx,49.9,zf),(0,0,1),28),'rubber'),paint(rev([(0,0),(.3,0),(.3,2.0),(.2,2.15),(0,2.15)],(cx,49.9,zf),(0,0,1),18),'zinc')]
br=cut(union([U]+bd+fl+st+lg),slot+gr+win+[rod(fb-(0,0,1),fb+(0,0,.6),.44,20),rod(lb-(1,0,0),lb+(1,0,0),.44,20)])
br=br-ax(rr(sy-.95,sy+.95,sz-.9,-7,.01),1,Lx-1)-ax(rr(sy-.95,sy+.95,sz-.9,-7,.01),1,Rx)          # flat seats under the nuts
add('abs_unit_bracket',[paint(br,'metalblk')]+po,'metalblk')
# ------------------------------------------------ bracket on the body
yw=WY-T;bl=Lx+T;zh=zc-2*T
pl=[(bl,-20.9),(bl,-14.2),(bl+1.1,-13.4),(-47.2,-13.4),(-46.6,-12.9),(-46.45,-12.0),(-46.0,-11.5),(-44.2,-11.5),(-43.95,-11.8),(-43.95,-18.6),(-43.35,-19.3),(-43.35,zh),(-48.4,zh),(-48.6,-20.6),(-51.6,-20.6),(-52.0,-21.0),(bl+.3,-21.0)]
w=[ay(pl,T,WY)]
w.append(ax(rr(yc-.95,WY,-18.0,-15.5,(.5,.01,.01,.5)),T,bl));w.append(ax([(WY,-19.6),(WY,-14.3),(WY-1.6,-15.5),(WY-1.6,-18.0)],T,bl))       # ear for the left arm
w.append(az([(-48.4,WY),(-48.4,53.6),(-46.6,50.5),(-45.9,yc-.95),(-42.3,yc-.95),(-41.75,yc-.4),(-41.75,yc+.4),(-42.3,yc+.95),(-43.35,yc+1.6),(-43.35,WY)],T,zh))
w+=[ax([(WY,-20.7),(WY,-19.4),(WY-1.1,-20.95),(WY-1.1,-21.2)],T,-43.6)]
w+=[ay(rr(-54.4,-47.4,-13.65,-13.4,.05),.42,WY),pipe([(-53.9,yw+.05,-18.9),(-51,yw+.05,-19.4),(-47.4,yw+.05,-19.0)],.18,8,4)]
wn=[]
def weldnut(p,d,r=.75,h=.65):p=np.array(p,float);d=np.array(d,float);return rod(p-d*.02,p+d*h,r,6)-rod(p-d,p+d*(h+1),.4,16)
wn=[weldnut(fb-(0,0,2*T),(0,0,-1)),weldnut(lb+(2*T,0,0),(1,0,0))]
W3=[np.array([-54.3,yw,-20.0]),np.array([-46.3,yw,-19.85]),np.array([-45.1,yw,-12.55])]
bb=cut(union(w),[rod(q-(0,1,0),q+(0,1,0),.33 if i<2 else .43,18) for i,q in enumerate(W3)]+[rod(fb-(0,0,2),fb+(0,0,1),.4,20),rod(lb-(1,0,0),lb+(1.5,0,0),.4,20),Y(WY-1,WY+1,cx,mz+.2,1.3,32)])
add('abs_unit_body_bracket',[bb]+wn,'zinc')
# ------------------------------------------------ fasteners
def sh(p,d,l,r):       # plain shank, thread only where the end shows
    p=np.array(p);d=np.array(d,float);return paint(rod(p+d*.02,p-d*l,r,14,r*.9),'steel')
N=[]
for x,s in((Lx,-1),(Rx,1)):
    p=np.array([x,sy,sz]);d=np.array([s,0,0]);n=nut(p,d,.68,.4);n=union([rod(p,p+d*.12,.68*1.36,24),rod(p+d*.1,p+d*.72,.68,6),rod(p+d*.72,p+d*.82,.68,6,.57)])-rod(p-d,p+d*2,.405,16);N.append(paint(n,'zinc'))
add('abs_unit_nuts',N,'zinc')
B=[];
for p,d,l in((fb,(0,0,1),1.5),(lb,(-1,0,0),1.35)):B+=[bolt(p,d,.68),sh(p,d,l,.395)]
add('abs_unit_bracket_bolts',B,'zinc')
B=[]
for q in W3[:2]:B+=[bolt(q,(0,-1,0),.56),sh(q,(0,-1,0),1.4,.3)]
q=W3[2];d=np.array([0,-1.,0]);B+=[paint(union([rod(q,q+d*.12,.9,24),rod(q+d*.1,q+d*.72,.66,6),rod(q+d*.72,q+d*.82,.66,6,.55)]),'zinc'),thread(q+d*1.05,q+d*.6,.4,.19,n=12),paint(rod(q+d*.65,q-d*1.2,.36,12),'steel')]
add('abs_unit_body_bracket_bolts',B,'zinc')
finish()
# ------------------------------------------------ joints
J={'body.abs_unit':None}
def j(i,a,b,t,p,d,s,**k):J[i]=dict(a=a,b=b,type=t,on='',at=[round(float(v),3) for v in p],dir=[float(v) for v in d],size=s,src='estimate',**k)
A,BR,BB='abs_unit','abs_unit_bracket','abs_unit_body_bracket'
j('body.'+BB,'body',BB,'face',wall,(0,-1,0),[7.0,5.1],open=False,by=[BB+'_bolts'])
for i,q in enumerate(W3,1):
    j(f'body.{BB}_bolts.{i}','body',BB+'_bolts','thread',(q[0],WY,q[2]),(0,-1,0),.6 if i<3 else .8);j(f'{BB}.bolts.{i}',BB,BB+'_bolts','thread',q,(0,-1,0),1.2 if i<3 else 1.6)
j(f'{BB}.{BR}.1',BB,BR,'face',fb-(0,0,T),(0,0,1),[1.6,1.7],open=False,by=[BR+'_bolts'])
j(f'{BB}.{BR}.2',BB,BR,'face',(lb[0]+T,(yc-.95+yb1)/2,lb[2]),(-1,0,0),[2.9,2.3],open=False,by=[BR+'_bolts'])
for i,(q,d) in enumerate(((fb,(0,0,1)),(lb,(-1,0,0))),1):
    j(f'{BB}.{BR}_bolts.{i}',BB,BR+'_bolts','thread',np.array(q)-np.array(d)*T,d,.8);j(f'{BR}.bolts.{i}',BR,BR+'_bolts','thread',q,d,1.6)
for i,(x,s) in enumerate(((Lx,-1),(Rx,1)),1):
    j(f'{BR}.{A}.{i}',BR,A,'face',(x-s*T,sy,sz),(-s,0,0),[1.8,1.8],open=False,by=[A+'_nuts'])
    j(f'{A}.nuts.{i}',A,A+'_nuts','thread',(x+s*.4,sy,sz),(s,0,0),.8);j(f'{BR}.{A}_nuts.{i}',BR,A+'_nuts','thread',(x,sy,sz),(s,0,0),1.7)
j(f'{BR}.{A}.3',BR,A,'face',(cx,49.9,zb),(0,0,1),[1.6,1.6],open=False,by='rests')
import anchors as an_
for i,q in json.load(open('/home/user/w/src2/spec/anchors.json')).items():
    if q['a']==A:
        e=dict(q);e['on']='';e['at']=[round(float(v),3) for v in an_.at(i)];e.pop('pads',None);e['by']='itself';J[i]=e
json.dump(J,open('/home/user/w/groups/abs_unit/anchors.json','w'),indent=1)
