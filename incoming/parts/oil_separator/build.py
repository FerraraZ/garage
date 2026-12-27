import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
from mathutils.bvhtree import BVHTree
start('oil_separator')
# ------------------------------------------------ own frame of the canister: x across to the engine, y along it to the lid, z up to the strut bar
A=np.array((.72,.56,.41));A/=np.linalg.norm(A);WX=np.cross(A,(0,0,1));WX/=np.linalg.norm(WX);UZ=np.cross(WX,A)
R=np.c_[WX,A,UZ];O=np.array((-41.4,25.3,-7.4))
L=lambda p:R.T@(np.array(p,float)-O)
Ld=lambda d:R.T@np.array(d,float)
G=lambda p:O+R@np.array(p,float)
def out(g):return g.transform(np.c_[R,O])
MB='metalblk'
# ------------------------------------------------ canister: deep-drawn cup, lid rolled over its rim
cx,cz=-.12,-.2;HW,HZ=2.42,2.15;y0,y1=-5.0,7.75
def rr(hw,hz,r,z=cz,n=8):
    r=min(r,hw-.02,hz-.02);P=[]
    for k,(sx,sz) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        for i in range(n+1):
            t=math.pi/2*(k+i/n);P.append((cx+sx*(hw-r)+r*math.cos(t),z+sz*(hz-r)+r*math.sin(t)))
    return P
def dz(y):t=np.clip((y-y0)/(y1-y0),0,1);return -.5+.6*t,.03+.02*t                     # draft of the drawn cup: a little wider toward the lid
def skin(rows):return loft([[(x,y,z) for x,z in rr(HW-i-.12+.12*(y-y0)/(y1-y0),HZ-i+dz(y)[0],max(r-i*.6,.3),cz+dz(y)[1])] for y,i,r in rows])
rb=1.25;rows=[]
for t in np.linspace(0,math.pi/2,8):rows.append((y0+rb*(1-math.sin(t)),.12+rb*(1-math.cos(t)),1.75))
rows=rows[::-1];rows=[(y0+.12,2.05,1.75),(y0+.02,1.6,1.75)]+[r for r in rows]
rows+=[(y1-.55,0,1.75)]
cup=skin(rows)
seam=skin([(y1-.6,.02,1.75),(y1-.5,-.1,1.78),(y1-.42,-.2,1.8),(y1-.3,-.25,1.8),(y1+.02,-.25,1.8),(y1+.12,-.2,1.8),(y1+.17,-.1,1.8),(y1+.17,.1,1.75)])
groove=skin([(y1-.16,-.4,1.8),(y1-.1,-.4,1.8)])-skin([(y1-.3,-.21,1.8),(y1,-.21,1.8)])
lid=skin([(y1,.12,1.75),(y1+.2,.16,1.75),(y1+.42,.24,1.7),(y1+.6,.42,1.6),(y1+.7,.7,1.5),(y1+.74,1.05,1.4),(y1+.74,1.3,1.4)])
can=[cup,seam-groove,lid]
# ------------------------------------------------ nipples: bent tubes welded in
def bend(a,k,b,rad,r,n=26,m=9):
    """tube a -> k -> b with a round elbow of radius rad at k"""
    a,k,b=[np.array(q,float) for q in(a,k,b)];u=(a-k)/np.linalg.norm(a-k);v=(b-k)/np.linalg.norm(b-k);h=math.acos(np.clip(u@v,-1,1))/2
    T=min(rad/math.tan(h),np.linalg.norm(a-k)-.05,np.linalg.norm(b-k)-.05);rad=T*math.tan(h);w=(u+v)/np.linalg.norm(u+v);c=k+w*rad/math.sin(h);p,q=k+u*T-c,k+v*T-c;g=math.acos(np.clip(p@q/rad**2,-1,1))
    arc=[c+(p*math.sin(g*(1-t))+q*math.sin(g*t))/math.sin(g) for t in np.linspace(0,1,m)]
    return pipe([a]+arc+[b],r,n,raw=True)
def ringbead(p,d,r,h=.13):
    p=np.array(p,float);d=np.array(d,float);return rev([(r-.2,-h*1.5),(r,-h*1.5),(r+h*.75,-h*.8),(r+h,0),(r+h*.75,h*.8),(r,h*1.5),(r-.2,h*1.5)],p,d,26)
nr=size('oil_separator.drain_hose')/2-.2
nd,nh='oil_separator.drain_hose','oil_separator.hose'
D,dD=L(at(nd)),Ld(axis(nd));H,dH=L(at(nh)),Ld(axis(nh));print('drain',D,dD,'hose',H,dH)
kH=H-dH*1.75;eH=np.array((cx-HW+.9,kH[1]-.25,kH[2]*.5+cz*.5));IN=2.0
def bends(ps,rad,r,n=26,m=8):
    """tube along ps with a round elbow at every inner point"""
    ps=[np.array(p,float) for p in ps];o=[ps[0]]
    for a,k,b in zip(ps[:-2],ps[1:-1],ps[2:]):
        u=(a-k)/np.linalg.norm(a-k);v=(b-k)/np.linalg.norm(b-k);h=math.acos(np.clip(u@v,-1,1))/2;T_=rad/math.tan(h);w=(u+v)/np.linalg.norm(u+v);c=k+w*rad/math.sin(h);p,q=k+u*T_-c,k+v*T_-c;g=math.pi-2*h
        assert T_<min(np.linalg.norm(a-k),np.linalg.norm(b-k)),(T_,k)
        o+=[c+(p*math.sin(g*(1-t))+q*math.sin(g*t))/math.sin(g) for t in np.linspace(0,1,m)]
    return pipe(np.array(o+[ps[-1]]),r,n,raw=True)
kD=D-dD*1.95;eD=np.array((-.35,y0+.6,-.42));k1=np.array((-.95,kD[1]+.35,-.5))
def drain(r):return bends([eD,k1,kD,D+dD*IN],1.55,r)
def upper(r):return bends([eH,kH,H+dH*IN],1.42,r)
pipes=[drain(nr),upper(nr)]
def fat(g):return skin([(y-(g if y<y0+.1 else 0),i-g,r) for y,i,r in rows])
for t in(drain,upper):                                   # weld fillet round each tube
    for a,b in((.19,.1),(.12,.17)):pipes.append((t(nr+a)^fat(b))-Y(y0+.9,y1,cx,cz,.3))
beads=[ringbead(D-dD*.26,dD,nr,.12),ringbead(H-dH*.26,dH,nr,.12)]
holes=[rod(D+dD*.3,D+dD*(IN+.5),nr-.16,20),rod(H+dH*.3,H+dH*(IN+.5),nr-.16,20)]
# ------------------------------------------------ bracket: pad pressed to the inside of the strut bar, two legs down to the canister
with bpy.data.libraries.load('/home/user/w/base/live.blend') as(q,b):b.objects=['strut_bar']
sb=b.objects[0];BV=BVHTree.FromPolygons([sb.matrix_world@v.co for v in sb.data.vertices],[p.vertices[:] for p in sb.data.polygons]);bpy.data.objects.remove(sb)
nU=np.array((-.50969,.22563,.83024));cB=np.array((-41.9888,26.3283,-.50735))      # axis of the bolt of the strut bar
e1=np.array((.8,.55,.35));e1-=nU*(e1@nU);e1/=np.linalg.norm(e1);e2=np.cross(nU,e1)
PT=lambda a,b,h:cB+e1*a+e2*b+nU*h
def under(a,b):
    k=BV.ray_cast(V(PT(a,b,-3.5)),V(nU),6);return k[3]-3.5
BB=np.array([-1.7,-1.5,-1.3,-1.1,-.9,-.75,-.6,-.45,-.3,-.15,0,.15,.3,.5,.7]);AA=np.linspace(-2.2,1.6,20)
H_=np.array([[under(a,b) for b in BB] for a in AA]);T=.22
def sheet(top,bot,AA=AA,BB=BB):
    na,nb=len(AA),len(BB);v=np.array([[L(PT(a,b,h[i,j])) for j,b in enumerate(BB)] for h in(top,bot) for i,a in enumerate(AA)]).reshape(-1,3);f=[];I=lambda s,i,j:s*na*nb+i*nb+j
    q=lambda a,b,c,d:f.extend([(a,b,c),(a,c,d)])
    for i in range(na-1):
        for j in range(nb-1):q(I(0,i,j),I(0,i+1,j),I(0,i+1,j+1),I(0,i,j+1));q(I(1,i,j),I(1,i,j+1),I(1,i+1,j+1),I(1,i+1,j))
    for i in range(na-1):q(I(0,i,0),I(1,i,0),I(1,i+1,0),I(0,i+1,0));q(I(0,i,nb-1),I(0,i+1,nb-1),I(1,i+1,nb-1),I(1,i,nb-1))
    for j in range(nb-1):q(I(0,0,j),I(0,0,j+1),I(1,0,j+1),I(1,0,j));q(I(0,na-1,j),I(1,na-1,j),I(1,na-1,j+1),I(0,na-1,j+1))
    f=np.array(f)
    if (np.cross(v[f[:,1]],v[f[:,2]])*v[f[:,0]]).sum()<0:f=f[:,::-1]
    g=M(csg.m.Mesh64(v,f.astype('uint64')));assert not g.is_empty(),g.status();return g

pad=sheet(H_-.004,H_-T*1.25)
A2=np.linspace(-2.8,2.2,26);B2=np.r_[-2.1,-1.9,BB,.9,1.1,1.3];H2=np.array([[under(a,b) for b in B2] for a in A2]);bar=sheet(H2+.9,H2-.004,A2,B2)     # room the strut bar takes
bp,bn=L(PT(0,0,-.4)),Ld(nU)
print('bolt local',bp,bn,'pad edges',L(PT(0,BB[0],under(0,BB[0]))),L(PT(0,BB[-1],under(0,BB[-1]))),'ends y',L(PT(AA[0],0,-.4))[1],L(PT(AA[-1],0,-.4))[1])
def ribbon(ps,y,yy,t=T,n=4):
    """bent sheet: line ps in (x,z) with rounded corners, thickness t, from y to yy"""
    p=[np.array(ps[0],float)]
    for i in range(1,len(ps)-1):
        a,k,b=[np.array(q,float) for q in ps[i-1:i+2]];u,v=(a-k),(b-k);d=min(.35,np.linalg.norm(u)*.45,np.linalg.norm(v)*.45);u=u/np.linalg.norm(u)*d;v=v/np.linalg.norm(v)*d
        p+=[k+u*(1-s)**2+v*s*s for s in np.linspace(0,1,n)]
    p=np.array(p+[np.array(ps[-1],float)]);t_=np.gradient(p,axis=0);t_/=np.linalg.norm(t_,axis=1)[:,None];nn=np.c_[-t_[:,1],t_[:,0]]*t/2
    q=np.vstack([p+nn,(p-nn)[::-1]]);return prism([(a,b) for a,b in q],yy-y,(0,yy,0),(0,-1,0),(1,0,0))
rE,lE=L(PT(-.3,BB[0],under(-.3,BB[0])-.16)),L(PT(-.3,BB[-1],under(-.3,BB[-1])-.16))
yA,yB=L(PT(AA[0],0,-.4))[1],L(PT(AA[-1],0,-.4))[1];ym=(yA+yB)/2-.25
tp=lambda y:cz+dz(y)[1]+HZ+dz(y)[0]
top=tp(ym);xr=cx+HW
front=[(rE[0]-.45,rE[2]-.02),(rE[0]+.1,rE[2]-.1),(rE[0]+.6,top+.55),(xr-.75,top-.1),(xr+.75,top-1.0)]
fr=ribbon(front,yA-.1,yB+.1)
# outline of the front leg: wide under the bar, waist, tab with a hole at the end
x_=rE[0];fo=[(-9,yA-.1),(x_+.2,yA-.1),(x_+.34,yA+.2),(x_+.72,ym-1.1),(x_+1.0,ym-.82),(xr+.45,ym-.8),(xr+.7,ym-.55),(xr+.7,ym+.55),(xr+.45,ym+.8),(x_+1.0,ym+.82),(x_+.75,ym+1.1),(x_+.5,yB+.02),(x_+.2,yB+.1),(-9,yB+.1)]
fr=fr^prism(fo,30,(0,0,-15),(0,0,1),(1,0,0))
rear=[(lE[0]+.4,lE[2]+.12),(lE[0]-.02,lE[2]-.15),(lE[0]-.1,top+.1),(lE[0]+.95,top+.08)]
re_=ribbon(rear,yA+.2,yB-.1)
# closed end of the bracket on the side of the lid, folded over from the front leg
gs=prism([(lE[0]-.05,lE[2]-.2),(rE[0]+.05,rE[2]-.2),(rE[0]+.4,top+.8),(rE[0]+.45,top-.4),(lE[0]+.1,top-.4),(lE[0]-.08,top+.1)],T,(0,yB-.05,0),(0,-1,0),(1,0,0))
# stiffening bead pressed into the front leg
sb_=pipe([(rE[0]+.02,ym,rE[2]-.75),(rE[0]+.42,ym,top+1.2),(rE[0]+.7,ym,top+.62),(xr-1.0,ym,top+.12)],.2,10,3)
# tongue beside the lid
hk=hull(rod((rE[0]+.42,yB-.4,top+.86),(rE[0]+.5,yB-.4,top+.66),.4,18),rod((rE[0]+.42,yB+1.0,top+.86),(rE[0]+.5,yB+1.0,top+.66),.4,18))
# weld beads along the feet
def wb(x,ya,yb,r=.13):
    zs=lambda y:tp(y)+.03
    n=int((yb-ya)/.32);return [hull(ball((x,ya+i*.32,zs(ya+i*.32)),r,8),ball((x,ya+(i+.6)*.32,zs(ya+i*.32)),r*.75,8)) for i in range(n)]
wl=wb(lE[0]-.2,yA+.45,yB-.4)+wb(lE[0]+.95,yA+.45,yB-.4)
tb=[np.array((xr+.14,ym,0))]
# tab hole with its square clip nut
u=np.array(front[-1])-np.array(front[-2]);u/=np.linalg.norm(u);tn=np.array((-u[1],0,u[0]));tn=tn if tn[2]>0 else -tn;q=np.array(front[-2])+u*(np.linalg.norm(np.array(front[-1])-np.array(front[-2]))-.72);tc=np.array((q[0],ym,q[1]))
sq=lambda h0,h1,r:prism([(-r,-r),(r,-r),(r,r),(-r,r)],h1-h0,tc+tn*h0,tn,(0,1,0),.04)
clip=paint(sq(-.5,-.08,.5)-rod(tc-tn,tc+tn,.27,16),'zinc');lipn=paint(rod(tc-tn*.2,tc+tn*.16,.42,18)-rod(tc-tn,tc+tn,.27,16),'zinc')
# weld nut under the pad, the bolt of the strut bar runs through it
hx=lambda h0,h1,r,n,r2=-1:rod(L(PT(0,0,h0)),L(PT(0,0,h1)),r,n,r2)
wn=[hx(-1.75,-.98,.76,6),hx(-1.0,-.55,.74,24,.5)]
sh=[thread(L(PT(0,0,-.42)),L(PT(0,0,-2.3)),.4,.125,n=14)]
br=cut(union([pad,fr,re_,gs,sb_,hk]),[rod(tc-tn,tc+tn,.4,18),hx(-3,0,.45,18)])
body=cut(union(can+pipes+beads+wl+[br]+wn),holes+[hx(-3,0,.38,16)])
liner=[paint(rod(p+d*(IN-.9),p+d*(IN-.7),nr-.1,20),'bore') for p,d in((D,dD),(H,dH))]
body=union([paint(body,MB),clip,lipn]+sh)-bar
add('oil_separator',[out(body)],MB)
finish()
J={'body.oil_separator':None}
def j(i,a,b,t,p,d,s,**k):J[i]=dict(a=a,b=b,type=t,on='',at=[round(float(v),3) for v in p],dir=[round(float(v),4) for v in d],size=s,src='estimate',**k)
j('strut_bar.oil_separator','strut_bar','oil_separator','face',PT(-1.0,-.05,-.4),-nU,[1.0,.6],open=False,by=['strut_bar'])
j('oil_separator.strut_bar_bolt','oil_separator','strut_bar','thread',PT(0,0,-.41),nU,.8)
q=json.load(open('/home/user/w/src2/spec/anchors.json'))
for i in(nd,nh):e=dict(q[i]);e.pop('pads',None);e.update(on='',at=[round(float(v),3) for v in at(i)]);J[i]=e
json.dump(J,open('/home/user/w/groups/oil_separator/anchors.json','w'),indent=1)
