"""Brake pipe joint: cast block with two separate circuits, bolted to a pressed bracket on the firewall. y+ is the firewall side."""
import sys,json;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('brake_pipe_joint')
N='brake_pipe_joint';BO=N+'_bolts'
xv=np.array((1.,0,0));yv=np.array((0,1.,0));zv=np.array((0,0,1.))
W0=at('body.'+N);P1=at(N+'.primary');P2=at(N+'.secondary');MC=at(N+'.mc_a')
OLD={i:at(f'{N}.{i}') for i in('mc_a','mc_a_fittings','primary','primary_fittings','secondary','secondary_fittings')}
p_,d_=base.ends_of('brake_pipe_mc_a')[1];MD=-np.array(d_[:])                     # the way this pipe really leaves its port
if MD[0]<0:MD=-MD
T=.25;YB=51.4;YP=YB+T;WALL=W0[1];CX=W0[0]                                        # sheet, back of the block, back of the plate
ZU=P1[2]-1.75;ZL=P1[2]-3.3                                                       # middle of the upper and the lower gallery
PL=np.array((MC[0],P2[1],ZL))                                                    # second inlet, closed with a plug
LUG=[(P1[0]-1.3,P1[2]-2.9),(P2[0]+1.33,P2[2]-.08)];YL=YB-.5                       # two bolts of the block, face of their lugs
ZS=ZL-.75;FOOT=[(CX-1.6,ZS-1.12),(CX+1.6,ZS-1.12)];XW=2.5;ZF=ZS-2.15               # shelf of the bracket, bolts and lower edge of the foot

def screw(a,b,r,k,mat,n):
    """light thread: k sharp turns from a to b"""
    a=np.array(a,float);b=np.array(b,float);L=float(np.linalg.norm(b-a));pr=[(0,0)]
    for i in range(k):pr+=[(r*.84,L*i/k),(r,L*(i+.5)/k)]
    return paint(rev(pr+[(r*.84,L),(0,L)],a,b-a,n),mat)
def port(p,d,r=.47,h=.62):
    """tapped port with a flare seat: (cutter, seat)"""
    p=np.array(p,float);d=np.array(d,float)
    c=union([screw(p-d*h,p+d*.004,r,3,'alu',14),rod(p-d*(h+.12),p-d*(h-.02),r*.84,14),rod(p-d*.07,p+d*.03,r*.86,14,r+.1)])
    s=rev([(0,-h-.2),(r*.9,-h-.2),(r*.9,-h-.1),(.3,-.3),(.13,-.01),(0,-.01)],p,d,10)
    return paint(c,'brass'),paint(s,'brass')
def block():
    y=P1[1];r=.8
    items=[(f_rev([(0,P1[2]+.2),(r,P1[2]+.2),(r+.03,ZL-.4),(r-.05,ZL-.62),(r-.28,ZL-.8),(r-.55,ZL-.87),(0,ZL-.88)],(P1[0],y,0),zv,0),.1),
           (f_rev([(0,P2[2]+.2),(r,P2[2]+.2),(r+.02,ZU-.3),(r-.25,ZU-.82),(0,ZU-.82)],(P2[0],y,0),zv,0),.22),
           (f_chain([(P1[0],y,ZL),(PL[0]-.75,y,ZL)],[.72,.72]),.3),
           (f_rev([(0,-.95),(.78,-.95),(.78,.2),(0,.2)],PL,xv,0),.22),
           (f_rev([(0,-1.2),(.74,-1.2),(.78,.2),(0,.2)],MC,MD,0),.25)]
    ear=lambda cir:disc_outline([(z,x,q) for x,z,q in cir],24)
    # flange at the back, webs to the barrels
    flange=prism([(a,-b) for a,b in ear([(*LUG[0],.68),(P1[0],ZL,.8),(P2[0]-.4,ZL,.7),(P2[0],P2[2]-.6,.7),(*LUG[1],.68)])],.36,(0,YB,0),-yv,zv,.05)
    for x,z0,z1,w in((P1[0],P1[2]-.25,ZL-.45,.42),(P2[0],P2[2]-.25,ZL,.42)):
        items.append((f_prism([(z0,-x-w),(z1,-x-w),(z1,-x+w),(z0,-x+w)],YB+.1-y,(0,YB+.1,0),-yv,zv,.08),.3))
    items.append((f_prism([(ZL-.32,-P1[0]),(ZL-.32,-PL[0]+.5),(ZL+.32,-PL[0]+.5),(ZL+.32,-P1[0])],YB+.1-y,(0,YB+.1,0),-yv,zv,.08),.3))
    g=field(items,(P1[0]-2.3,y-1.15,ZL-1.2),(MC[0]+1.1,YB+.3,P1[2]+.8),.12,.034)
    # parting line of the casting
    q=g.rotate((90,0,0));sec=q.slice(y);line=sec.simplify(.06).offset(.045,csg.m.JoinType.Miter,2,0).extrude(.09).translate((0,0,y-.045)).rotate((-90,0,0))
    g=union([g,line]).simplify(.052)
    g=union([g,flange]+[Y(YL,YB-.05,x,z,.68,24) for x,z in LUG])
    g=union([g]+[rev([(0,-.34),(.8,-.34),(.86,-.28),(.86,-.05),(.81,0),(0,0)],p,d,22) for p,d in((P1,zv),(P2,zv),(MC,MD))])      # turned collars of the ports
    face=[Z(p[2],p[2]+1.6,p[0],p[1],1.12,30) for p in(P1,P2)]+[rod(MC,MC+MD*1.5,1.0,30),rod(PL,PL+xv*1.5,.95,30)]
    face+=[M.cube((20,2,20)).translate((25,YB,-28))]+[Y(YL,YL-.72,x,z,.69,16) for x,z in LUG]
    holes=[Y(YL-1,YB+1,x,z,.34,12) for x,z in LUG]
    seats=[];cuts=[]
    for p,d in((P1,zv),(P2,zv),(MC,MD),(PL,xv)):c,s=port(p,d);cuts.append(c);seats.append(s)
    g=cut(paint(g,'brass'),[paint(f,'brass') for f in face+holes]+cuts)
    # plug of the second inlet, with its sealing ring; small plugs at the closed end of both galleries
    q=lambda s:PL+xv*s
    plug=[paint(rod(q(-.5),q(.05),.5,8),'zinc'),paint(rev([(0,0),(.68,0),(.7,.03),(.7,.1),(.68,.13),(0,.13)],PL,xv,20),'alu'),
          paint(union([rev([(0,.1),(.64,.1),(.64,.26),(.6,.3),(0,.3)],PL,xv,20),rod(q(.2),q(.72),.56,6),rod(q(.72),q(.79),.56,6,.46)])-rod(q(.68),q(1),.2,8,.3),'zinc')]
    a=np.array((P1[0]-.74,y,ZL));ex=[paint(rod(a,a-xv*.2,.42,16)-rod(a-xv*.06,a-xv*.5,.22,6),'zinc'),rod(a+xv*.3,a-xv*.1,.56,20)]
    return union([g]+seats+plug+[ex[1],ex[0]])

def sheet(ps,R,t,n=6):
    """outline of a bent strip of thickness t along ps (middle line), bends of middle radius R"""
    ps=[np.array(p,float) for p in ps];c=[ps[0]]
    for a,b,d in zip(ps,ps[1:],ps[2:]):
        u=(a-b)/np.linalg.norm(a-b);v=(d-b)/np.linalg.norm(d-b);h=math.acos(max(-1,min(1,u@v)))/2;L=R/math.tan(h);m=b+(u+v)/np.linalg.norm(u+v)*R/math.sin(h)
        s=b+u*L-m;e=b+v*L-m;w=math.acos(max(-1,min(1,s@e/R/R)))
        for k in range(n+1):f=k/n;c.append(m+(s*math.sin((1-f)*w)+e*math.sin(f*w))/math.sin(w))
    c.append(ps[-1]);c=np.array(c);g=np.gradient(c,axis=0);T_=np.diff(c,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None];tg=np.vstack([T_[:1],T_[:-1]+T_[1:],T_[-1:]]);tg/=np.linalg.norm(tg,axis=1)[:,None];nn=np.c_[-tg[:,1],tg[:,0]]*t/2
    return np.vstack([c+nn,(c-nn)[::-1]])
def bracket():
    zs=ZS-T/2;ym=YB+T/2;yf=WALL-T/2
    # cross section in (y,z), drawn along x
    strip=prism([(y,z) for y,z in sheet([(ym,ZL+.2),(ym,zs),(yf,zs),(yf,ZF)],.38,T,4)],2*XW,(CX-XW,0,0),xv,yv)
    plate=prism([(z,-x) for z,x in disc_outline([(z,x,q) for x,z,q in((*LUG[0],.88),(*LUG[1],.88),(P1[0]-.35,P1[2]-.75,.7),(CX-XW+.3,ZL,.3),(CX+XW-.3,ZL,.3))],24)],T,(0,YP,0),-yv,zv,.035)
    # rounded corners of the foot
    keep=prism([(z,-x) for z,x in disc_outline([(z,x,.55) for x in(CX-XW+.55,CX+XW-.55) for z in(ZF+.55,10)],20)],20,(0,60,0),-yv,zv)
    strip=strip^keep
    # turned down edges of the shelf
    side=[prism([(YB+.7,zs),(WALL-.12,zs),(WALL-.12,ZS-1.0),(WALL-.4,ZS-.98),(WALL-1.2,ZS-.74),(YB+1.35,ZS-.6),(YB+.95,ZS-.48),(YB+.7,ZS-.25)],T*.85,(x,0,0),xv,yv) for x in(CX-XW,CX+XW-T*.85)]
    # pressed ribs across both bends
    def dart(x,p,a,b,L,r=.2):
        """round rib across an inner corner p, from the face along a to the face along b"""
        p=np.array((x,*p));a=np.array((0,*a));b=np.array((0,*b));e=[ball(p+a*L,r,7),ball(p+b*L,r,7)];return hull(*e,ball(p,.1,4))
    ribs=[dart(CX,(YP,ZS),(1.,0.),(0.,1.),L=.95),dart(CX,(WALL-T,ZS-T),(-1.,0.),(0.,-1.),L=.9)]
    nuts=[]
    for x,z in LUG:nuts.append(union([rod((x,YP-.05,z),(x,YP+.46,z),.6,6),rod((x,YP-.05,z),(x,YP+.08,z),.66,20)]))
    g=union([strip,plate]+side+ribs+nuts)
    c=[Y(YB-1,YP+2,x,z,.33,18) for x,z in LUG]+[Y(WALL-1,WALL+1,x,z,.36,14) for x,z in FOOT]
    c+=[Z(ZS-1,ZS+1,CX+s*1.45,YP+1.75,.62,22) for s in(-1,1)]
    return paint(cut(g,c),'zinc')
add(N,union([block(),bracket()]),'brass',34,.006)

def bolt6(p,d,L):
    p=np.array(p,float);d=np.array(d,float);q=lambda h:p+d*h
    hd=union([rev([(0,0),(.65,0),(.65,.07),(.52,.17),(0,.17)],p,d,16),rod(q(.1),q(.47),.56,6),rod(q(.47),q(.56),.56,6,.46)])-rod(q(.5),q(.8),.3,8,.36)
    return union([paint(hd,'zinc'),paint(rod(q(.05),q(-L*.5),.3,8),'steel'),screw(q(-L*.4),q(-L),.3,round(L*2.4),'steel',8)])
S=[((x,WALL-T,z),1.5) for x,z in FOOT]+[((x,YL,z),1.25) for x,z in LUG]
add(BO,[bolt6(p,-yv,L) for p,L in S],'zinc',34,.004)

# joints
J={};r3=lambda p:[round(float(c),3) for c in p]
def j(i,a,b,t,p,d,s,**k):J[i]=dict(a=a,b=b,type=t,on='',at=r3(p),dir=r3(d),size=s,src=k.pop('src','estimate'),**k)
j('body.'+N,'body',N,'face',(CX,WALL,(ZS-.505+ZF)/2),-yv,[4.8,1.6],open=False,by=[BO])
for k,(x,z) in enumerate(FOOT,1):
    j(f'body.{BO}.{k}','body',BO,'thread',(x,WALL,z),-yv,.6);j(f'{N}.bolts.{k}',N,BO,'thread',(x,WALL-T,z),-yv,1.2)
for k,(x,z) in enumerate(LUG,3):j(f'{N}.bolts.{k}',N,BO,'thread',(x,YL,z),-yv,1.2,src='manual 5282')
for i,b,t,d,sz,ln in(('mc_a','brake_pipe_mc_a','bore',xv,.5,'brake_pipe_mc_a:b'),('mc_a_fittings','brake_pipe_mc_a_fittings','thread',xv,1.1,None),('primary','brake_pipe_primary','bore',zv,.5,'brake_pipe_primary:b'),('primary_fittings','brake_pipe_primary_fittings','thread',zv,1.1,None),('secondary','brake_pipe_secondary','bore',zv,.5,'brake_pipe_secondary:b'),('secondary_fittings','brake_pipe_secondary_fittings','thread',zv,1.1,None)):
    j(f'{N}.{i}',N,b,t,OLD[i],d,sz,**({'line':ln} if ln else {}))                 # same places as before, no longer hung on the wall joint
json.dump(J,open('/home/user/w/groups/brake_pipe_joint/anchors.json','w'),indent=1)
finish()
