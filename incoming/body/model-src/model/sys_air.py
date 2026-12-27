"""Intake, charge air and crankcase ventilation lines.  ./b.sh model/sys_air.py  ->  work/sys_air.blend"""
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
from anchors import at
begin('air')
def ss(x):x=max(0,min(1,x));return x*x*(3-2*x)
def step(s,at,w,a,b):return a+(b-a)*ss((s-at)/w+.5)      # radius a before 'at', b after it, blended over w
def plen(p):return sum((b-a).length for a,b in zip(p,p[1:]))
def along(p,s):
    """point and direction at arc length s of a splined path"""
    q=spline(p,.15);a=0
    for u,v in zip(q,q[1:]):
        d=(v-u).length
        if a+d>=s:return u.lerp(v,(s-a)/d),(v-u).normalized()
        a+=d
    return q[-1],(q[-1]-q[-2]).normalized()
def rem(o,m,f):
    """give the faces whose centre passes f(point, material name) another material"""
    if m not in [x.name for x in o.data.materials]:o.data.materials.append(MATS[m])
    k=[x.name for x in o.data.materials].index(m);names=[x.name for x in o.data.materials]
    for p in o.data.polygons:
        if f(p.center,names[p.material_index]):p.material_index=k
    return o
def lip(o,ends,m,d=1.3):
    """the first d cm inside an open end show the pipe's own material, deeper it is dark"""
    return rem(o,m,lambda c,n:n=='bore' and any((c-V(e)).length<d+2.6 and abs((c-V(e)).dot(U(t)))<d for e,t in ends))
def weld(n,br,rb,main,rm,m='alu',bead=.14,out=0,k=36):
    """bead along the line where a branch (path br, radius rb(s,L), last point inside) enters a main pipe (path main, radius rm)"""
    M=spline(main,.1);b=spline(br,.08);L=plen(b);T=(b[-1]-b[-2]).normalized();x,y,_=frame(T);pts=[]
    near=lambda q:min((q-c).length for c in M)
    N=len(b);cum=[0]
    for u,v in zip(b,b[1:]):cum.append(cum[-1]+(v-u).length)
    i0=max(0,N-int(6/.08));near0=[c for c in M if (c-b[-1]).length<8];near=lambda q:min((q-c).length for c in near0)
    for j in range(k):
        a=2*math.pi*j/k;last=None
        for i in range(i0,N):
            t=(b[min(i+1,N-1)]-b[max(i-1,0)]).normalized();xx=(x-t*x.dot(t)).normalized();yy=t.cross(xx);q=b[i]+(xx*math.cos(a)+yy*math.sin(a))*rb(cum[i],L)
            if near(q)<rm:last=q;break
        if last is not None:pts.append(last)
    pts.append(pts[0]);return tube(n,pts,bead,m,8,raw=True,cap=False)
def enter(br,main,rm):
    """how far along branch br its axis is when it reaches the skin (radius rm) of the main pipe"""
    M=spline(main,.1);a=0;b=spline(br,.05)
    for u,v in zip(b,b[1:]):
        if min((v-c).length for c in M if (c-v).length<9 or c is M[0])<rm:return a
        a+=(v-u).length
    return a
def clamps(n,i,L):return tag(join(n,L),i,'clamp')
def sc(i,j,r,ref,m='clamp',w=1.1):
    """spring clamp on line i at joint j. i can also be the points of a piece of hose"""
    c,d=Run(i).on(j);return sclamp('c',c,d,r+.02,ref,m,w)
def trim(o,main,rm):
    """a branch stops in the wall of the main pipe: nothing of it shows inside"""
    M=spline(main,.1)
    for v in o.data.vertices:
        c=min(M,key=lambda m:(m-v.co).length);d=v.co-c
        if d.length<rm:v.co=c+(d.normalized() if d.length>1e-3 else V((0,0,1)))*rm
    return o
def lines(o,*ids):o['lines']=','.join(ids);return o

# ================= air pipe No. 1: one welded part with four branches
IN,CH,BY,NI=(path('air_pipe_1_'+k) for k in('inlet','charge','bypass','nipple'))
def ap1():
    rin=lambda s,L:step(s,3.1,1.0,2.55,2.3)+.09*math.exp(-((L-s-2.6)/.16)**2)
    a=hol('p',IN,rin,'alu',.17,(6,3),(.09,.1),40,.45);lip(a,ends_of('air_pipe_1_inlet'),'alu',.7)
    rch=lambda s,L:2.35-.03*(1-ss((s-2.2)/.5))-.03*(1-ss((L-s-2.6)/.5))
    c=hol('p',CH,rch,'alu',.17,(4,4),(.09,.09),40,.6);lip(c,ends_of('air_pipe_1_charge'),'alu',1.4)
    e1=enter(BY,IN,2.3);rby=lambda s,L:1.2+.4*math.exp(-(max(0,e1+.1-s)/.45)**2)+.12*math.exp(-((s-2.75)/.16)**2)
    b=hol('p',BY,rby,'alu',.13,(3,0),(.07,0),28,.3);trim(b,IN,2.2)
    e2=enter(NI,IN,2.45);rni=lambda s,L:step(s,1.45,.3,.41,.475)+.16*math.exp(-(max(0,e2+.1-s)/.35)**2)
    n=hol('p',NI,rni,'alu',.09,(1.2,0),(.03,0),20,.15);trim(n,IN,2.2);setpath('air_pipe_1_nipple',NI[:-2]+[Run(NI).at(e2+.2)])      # ends in the wall of the pipe
    w=[weld('p',BY,rby,IN,2.3,bead=.1),weld('p',NI,rni,IN,2.33,bead=.05)]
    # tab between the two big pipes, bolt from above (page 2282); second lug under the inlet branch, bolt sideways to the cylinder head
    t=[box('p',(19.3,11.0,-5.92),(3.5,3.4,.3),'alu',.1),bolt((19.25,11.0,-5.77),(0,0,1),1.0,'zinc',.7),lathe('p',[(.3,0),(.3,1.0),(0,1.05)],(19.25,11.0,-6.07),(0,0,-1),'zinc',14)]
    t+=[poly('p',[(-1.0,-1.1),(1.0,-1.1),(1.25,1.9),(-1.25,1.9)],.3,'alu',.08,rot((1,0,0)),(17.3,7.5,-7.2)),bolt((17.6,7.5,-7.3),(1,0,0),1.0,'zinc',.7),lathe('p',[(.3,0),(.3,1.2),(0,1.25)],(17.3,7.5,-7.3),(-1,0,0),'zinc',14)]
    return tag(lines(join('air_pipe_1',[a,c,b,n]+w+t),'air_pipe_1_inlet','air_pipe_1_charge','air_pipe_1_bypass','air_pipe_1_nipple'),'air_pipe_1_inlet')
ap1()

# ================= air hose No. 1 with its moulded elbow
H1=path('air_hose_1');EL=path('air_hose_1_nipple')
def ah1():
    ribs=[(5.5+i*1.42,.6,.70) for i in range(5)];L0=plen(spline(H1,.12))
    body=lambda s,L:step(s,5.0,.7,3.1,3.0)+.3*ss((s-14)/12)+step(L-s,4.0,.5,.35,0)+.07*math.exp(-((s-3.0)/.12)**2)
    a=hol('h',H1,rings(body,ribs),'rubbersh',.4,(3.4,3.2),(0,0),48,.2)
    rel=lambda s,L:step(s,2.0,.3,1.1,1.3)+.55*math.exp(-(max(0,L-s-3.05)/.3)**2)
    e=hol('h',EL,rel,'rubbersh',.2,(1.5,0),(.05,0),28,.2)
    # round moulded collar where the elbow leaves the hose
    M=spline(H1,.1);b=spline(EL,.1);q=next(p for p in b if min((p-c).length for c in M)<3.45);d=(b[-1]-b[-8]).normalized();c=min(M,key=lambda m:(m-q).length);d=(c-q).normalized()
    k=lathe('h',[(2.15,1.6),(2.15,.15),(2.0,-.08),(1.75,-.12),(1.6,.0),(1.2,.05)],q-d*.25,d,'rubbersh',40)
    return tag(lines(join('air_hose_1',[a,e,k]),'air_hose_1','air_hose_1_nipple'),'air_hose_1')
ah1()
def ah1c():
    p,d=spot('air_hose_1','air_hose_1.clamp');r=3.16;x=V((.86,-.5,.12));x=(x-d*x.dot(d)).normalized();y=d.cross(x);z=d;Rm=Matrix((z,x.cross(z),x)).transposed()
    a=[strip('c',p,d,r,0,360,.38,.95,'zinc',.09,x),strip('c',p,d,r,0,360,-.95,-.38,'zinc',.09,x),strip('c',p,d,r,0,28,-.4,.4,'zinc',.09,x),strip('c',p,d,r,58,82,-.4,.4,'zinc',.09,x),strip('c',p,d,r,150,300,-.4,.4,'zinc',.09,x)]
    a+=[box('c',p+x*(r+.3),(1.9,1.5,.5),'zinc',.12,Rm),lathe('c',[(.52,0),(.52,.2),(.4,.28),(0,.28)],p+x*(r+.54),x,'steel',24),box('c',p+x*(r+.83),(.12,.6,.03),'dark',0,Rm),box('c',p+x*(r+.83),(.6,.12,.03),'dark',0,Rm)]
    o=join('air_hose_1_clamp',a);sm(o,35);return tag(o,'air_hose_1','clamp')
ah1c()
def ah1r():
    p,d=spot('air_hose_1','air_hose_1.clamp_maf');return tag(worm('air_hose_1_clamp_maf',p,d,3.72,(1,-.3,-.35),'steel',1.25),'air_hose_1','clamp')
ah1r()

# ================= air hose No. 2
A2=path('air_hose_2')
def ah2():
    L=plen(spline(A2,.15));r=lambda s,L:2.9+.1*(1-ss((s-1.9)/.3))+.1*(1-ss((L-s-3.9)/.4))
    o=hol('air_hose_2',A2,r,'weave',.42,(3.4,3.6),(0,0),44,.3);q=spline(A2,.2);S=[0]
    for u,v in zip(q,q[1:]):S.append(S[-1]+(v-u).length)
    def cuff(c,n):
        s=S[min(range(len(q)),key=lambda i:(q[i]-c).length)];return n=='weave' and (s<2.0 or s>L-4.0)
    rem(o,'rubbersh',cuff)
    p,d=along(A2,3.9);up=V((-.05,-.35,1));up=(up-d*up.dot(d)).normalized();m=strip('h',p,d,2.905,-11,11,-.2,.2,'mark',.012,up)
    return tag(join('air_hose_2',[o,m]),'air_hose_2')
ah2()
clamps('air_hose_2_clamps','air_hose_2',[sc('air_hose_2','air_hose_2.clamps.2',3.0,(.55,-.3,.75),'metalblk',1.0),sc('air_hose_2','air_hose_2.clamps.1',3.0,(-.1,-.9,.45),'metalblk',1.0)])

# ================= air pipe No. 3 with two brackets
P3=path('air_pipe_3');F3=at('body.air_pipe_3.1');G3=at('body.air_pipe_3.3')
def ap3():
    r=lambda s,L:2.45+.1*ss((s-3.6)/.6)*ss((L-s-2.2)/.6)
    o=hol('p',P3,r,'alu',.17,(3,3),(.09,.09),44,.35);a=[o]
    # front bracket: pressed strap from under the pipe to a rubber mount on the radiator support
    st=[(13.36,-1.74),(11.56,-1.39),(10.26,-.19),(8.96,1.01),(5.76,1.21)];w=1.55;vs=[];fs=[]
    q=spline([(0,F3.y+y,F3.z+z) for y,z in st],.35);N=len(q);pr=[(-1,0),(-.5,0),(-.32,.22),(.32,.22),(.5,0),(1,0)]
    for i,c in enumerate(q):
        t=(q[min(i+1,N-1)]-q[max(i-1,0)]).normalized();up=V((1,0,0)).cross(t);up=up if up.z>0 else -up;k=1 if i<N*.62 else max(0,1-(i-N*.62)/(N*.12))
        e=min(1,((N-1-i)*.35+.25)/1.2);wd=w*(1-(1-e)**2)**.5
        for x,h in pr:vs.append(V((F3.x-.1+x*wd,c.y,c.z))+up*h*k)
    m=len(pr);fs=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(N-1) for j in range(m-1)];s=obj('p',vs,fs,'alu');md=s.modifiers.new('s','SOLIDIFY');md.thickness=.22;md.offset=0;app(s);sm(s,45);a.append(s)
    a+=[bolt(F3+V((-.1,7.06,1.34)),(0,0,1),1.2,'zinc',.8),lathe('p',[(1.7,0),(1.75,-.25),(1.3,-.5),(1.3,-.65),(1.75,-.9),(1.7,-1.05),(0,-1.05)],F3+V((-.1,7.06,1.06)),(0,0,1),'dark',28)]
    a+=[box('p',F3+V((0,3.56,-.18)),(4.6,9.6,.34),'body',.12)]
    # rear bracket at the bend, up to the inner fender
    a+=[tube('p',[(56.6,-13.6,-18.2),(58.2,-11.8,-18.0),(60.2,-9.6,-18.2),(61.6,-8.1,-20.4),(61.9,-7.8,-24.0),(62.4,-7.3,-26.7),G3+V((.17,-.17,.17))],.16,'alu',12,flat=6),bolt(G3+V((-.33,-.67,.35)),(0,0,1),1.1,'zinc',.7)]
    return tag(join('air_pipe_3',a),'air_pipe_3')
ap3()

# ================= air hose No. 3, pipe No. 2, hose No. 4 (turbo side)
def ah3():
    p=path('air_hose_3');o=hol('h',p,lambda s,L:2.95+.07*math.exp(-((s-2.7)/.12)**2),'rubbersh',.42,(3.4,2.8),(.05,0),40,.35)
    c,d=along(p,3.4);up=(V((0,-.1,1))-d*V((0,-.1,1)).dot(d)).normalized();return tag(join('air_hose_3',[o,strip('h',c,d,2.955,-13,13,-.1,.1,'mark',.015,up)]),'air_hose_3')
ah3()
clamps('air_hose_3_clamps','air_hose_3',[sc('air_hose_3','air_hose_3.clamps.1',2.95,(.9,0,.35),'metalblk',1.0),sc('air_hose_3','air_hose_3.clamps.2',2.95,(.9,.2,0),'metalblk',1.0)])
def ap2():
    p=path('air_pipe_2');o=hol('p',p,lambda s,L:2.2+.14*(1-ss((s-2.4)/.5))+.12*math.exp(-((L-s-.1)/.35)**2),'alu',.17,(3,0),(.09,0),40,.35)
    e,d=ends_of('air_pipe_2')[1];z=d.normalized();x=V((0,1,0));x=(x-z*x.dot(z)).normalized();y=z.cross(x);   # ears front and rear, as on the compressor outlet
    R=Matrix((x,y,z)).transposed()
    f=[poly('p',rrect(7.8,5.4,2.3),.6,'alu',.14,R,e-d*.70,2),poly('p',rrect(7.9,5.5,2.3),.03,'dark',0,R,e-d*.095,1),lathe('p',[(1.95,0),(1.95,.015),(0,.015)],e+d*.005,d,'bore',32)]+[bolt(e-d*.70+x*s*3.05,-d,1.1,'zinc',.7) for s in(-1,1)]
    return tag(join('air_pipe_2',[o]+f),'air_pipe_2')
ap2()
def ah4():
    tag(hol('air_hose_4',path('air_hose_4'),lambda s,L:step(L-s,2.6,1.4,3.02,2.85),'rubber',.5,(2.8,1.2),(0,0),40,.35),'air_hose_4')
ah4()
def wc(i,j,r,ref):c,d=spot(i,j);return worm('c',c,d,r+.02,ref,'steel',1.1)
clamps('air_hose_4_clamps','air_hose_4',[wc('air_hose_4','air_hose_4.clamps.1',2.85,(1,-.3,0)),wc('air_hose_4','air_hose_4.clamps.2',3.02,(1,0,.3))])

# ================= charge air cooler side: hose 5, pipe 4, hose 6, hose 7, pipe 5, hose 8
def plain(i,a,b,ref,wall=.36):
    """straight hose with both spring clamps. a, b = numbers of the clamp joints"""
    line(i,m='rubber',wall=wall,bore=(3,3),seg=36);clamps(i+'_clamps',i,[sc(i,f'{i}.clamps.{k}',2.95,ref) for k in(a,b)])
def bare(i,br):
    o=hol('p',path(i),lambda s,L:2.45+.1*ss((s-2.6)/.5)*ss((L-s-2.6)/.5),'alu',.17,(2.4,2.4),(.09,.09),32,.7);return tag(join(i,[o]+br),i)
plain('air_hose_5',2,1,(.3,-1,0))
B=at('body.air_pipe_4')
bare('air_pipe_4',[box('p',B+V((0,.95,-3.9)),(2.0,.3,7.2),'alu',.1),box('p',B+V((0,0,-.17)),(2.0,2.2,.3),'alu',.1),bolt(B+V((0,-.2,-.38)),(0,0,-1),1.1,'zinc',.7),box('p',B+V((0,1.7,-7.2)),(1.6,1.6,.5),'alu',.1)])
plain('air_hose_6',2,1,(0,-1,.2));plain('air_hose_7',1,2,(0,-1,.2))
B=at('body.air_pipe_5')
bare('air_pipe_5',[box('p',B+V((.32,0,-.17)),(3.05,2.4,.3),'alu',.1),box('p',B+V((1.7,0,-1.48)),(.3,2.4,2.9),'alu',.1),bolt(B+V((0,0,-.33)),(0,0,-1),1.1,'zinc',.7),lathe('p',[(.32,0),(.32,1.2),(.2,1.3),(0,1.3)],B+V((0,0,-.1)),(0,0,1),'zinc',14)])      # angle under the rail, welded to the top of the pipe
plain('air_hose_8',1,2,(-.6,-1,0),.4)

# ================= air pipe No. 6 (moulded elbow at the throttle body) with its three ports
E6=path('air_pipe_6');BN=path('air_bypass_hose')
WP=path('wastegate_pressure_hose');WD=U(WP[0]-WP[1]);EC=at('throttle_elbow.elbow_fitting')      # mouth of the sensor port
def el6():
    ov=(V(E6[-1])-V(path('air_hose_8')[-1])).length   # the shoulder sits on the mouth of air hose No. 8
    r=lambda s,L:step(s,2.35,.5,4.72,4.05)+.12*math.exp(-((s-2.95)/.2)**2)-1.35*ss((s-8.2)/3.2)+.12*math.exp(-((L-s-ov-.32)/.2)**2)-.22*ss((s-(L-ov-.22))/.16)
    a=[hol('e',E6,r,'rubbersh',.36,(1.9,3),(0,.09),48,.3)]
    def stub(p,q,rs,fl,bore=(1.6,0),lipb=.06,seg=24):   # p: open end, q: inside the elbow
        L0=(V(q)-V(p)).length;en=enter([p,q],E6,4.05);return hol('e',[p,V(p).lerp(V(q),.5),q],lambda s,L:rs+fl*math.exp(-(max(0,en+.1-s)/.35)**2),'rubbersh',max(.09,rs*.18),bore,(lipb,0),seg,.15)
    d=U(V(BN[-1])-V(BN[-2]));p=V(BN[-1]);a.append(stub(p-d*1.9,p+d*1.6,1.36,.35))
    e=WP[0];a.append(stub(e-WD*1.2,e+V((-3.06,1.25,-1.5)),.43,.2,(1,0),.02,18));a.append(stub(EC,EC+V((2.4,.1,-.1)),2.1,.3,(1.1,0),0,36))
    return tag(join('throttle_elbow',a),'air_pipe_6')
el6()
def tec():
    p,d=spot('air_pipe_6','throttle_elbow.clamp');return tag(worm('throttle_elbow_clamp',p,d,4.74,(-.02,-.45,1),'steel',1.3),'air_pipe_6','clamp')
tec()
LEAD=path('iat_sensor_2_lead')
def iat():
    c=EC;d=U((-1,-.05,.04));x,y,z=frame(d);R=Matrix((x,y,z)).transposed()
    a=[strip('e',c-d*.62,d,2.13,0,360,-.75,.75,'steel',.07,(0,-.3,1)),box('e',c-d*.62+V((0,.35,2.31)),(1.3,.6,.3),'steel',.08,rot((0,.1,1)))]
    a+=[lathe('e',[(1.6,-1.0),(1.6,.1),(2.15,.15),(2.15,1.05),(1.2,1.1)],c,d,'steel',36),poly('e',[(2.75*math.cos(k*math.pi/3),2.75*math.sin(k*math.pi/3)) for k in range(6)],.75,'plastic',.12,R,c+d*1.08)]
    a+=[lathe('e',[(1.25,0),(1.25,.4),(.9,.5)],c+d*1.8,d,'dark',28),box('e',c+d*3.0,(1.7,2.3,1.9),'plastic',.18,R),box('e',c+d*3.0+V((0,0,.92)),(1.3,.8,.25),'grey',.06),box('e',c+d*4.1,(1.3,1.7,.8),'plastic',.14,R),lathe('e',[(.6,0),(.55,.7),(.43,.9)],c+d*4.4,d,'dark',18)]
    tag(hol('iat_sensor_2_lead',LEAD,.4,'tapeblk',.1,(1,0),(0,0),12,.35),'iat_sensor_2_lead')
    return tag(join('elbow_fitting',a),'air_pipe_6','fitting')
iat()
def abh():
    r=lambda s,L:1.72+.13*(1-ss((L-s-3.0)/.15))
    p=path('air_bypass_hose');o=hol('h',p,rings(r,[(4.6,.35,.07)]),'rubber',.42,(3,2.4),(0,0),30,.25)
    c,d=along(p,3.6);m=strip('h',c,d,1.745,20,70,-.18,.18,'mark',.015,(0,-.4,1));tag(join('air_bypass_hose',[o,m]),'air_bypass_hose')
    clamps('air_bypass_hose_clamps','air_bypass_hose',[sc('air_bypass_hose','air_bypass_hose.clamps.1',1.72,(0,.3,1),'metalblk',1.0),sc('air_bypass_hose','air_bypass_hose.clamps.2',1.85,(0,-1,.35),'metalblk',1.1),clampedge()])
def clampedge():   # clamp of the bypass return pipe on the outlet elbow of the air bypass valve
    return sclamp('c',at('air_bypass_valve.air_pipe_1')+V((.15,0,-.02)),(1,0,0),1.86,(0,-.8,.7),'metalblk',.95)
abh()

# ================= fresh-air duct with its closed U-shaped resonator
from cams import K as CAM
def duct():
    p=path('fresh_air_duct');ps=spline(p,.2);k=min(range(len(ps)),key=lambda i:(ps[i]-p[9]).length);A=plen(ps[:k+1])
    r=lambda s,L:3.35+step(s,.72,.12,0,1.45)-.5*ss((s-1.4)/.8)-1.1*math.exp(-((s-A)/3.6)**2)-.2-.2*ss((A-s)/4)
    o=hol('d',p,r,'rubbersh',.3,(2,9),(0,.22),40,.3);lip(o,[ends_of('fresh_air_duct')[1]],'rubbersh',2.2)
    q=path('fresh_air_duct_resonator')
    e5=plen(spline(q,.05))-enter(q[::-1],p,3.2);rr=lambda s,L:(1.95+.45*math.exp(-(max(0,s-e5+.1)/.6)**2))*max(.06,1-max(0,1-(L-s)/.9)**2.6)**.5+.08*math.exp(-((L-s-1.1)/.13)**2)
    u=hol('d',q,rr,'rubbersh',.2,(0,0),(0,0),32,.18)
    s1=V((52.65,10.95,-4.5));Q=spline(q,.1);k=min(range(5,len(Q)-5),key=lambda i:(Q[i]-s1).length);c=Q[k];ax=(Q[k+3]-Q[k-3]).normalized();up=V(CAM['0223'][1])-c;up=(up-ax*up.dot(ax)).normalized()
    t=[lathe('d',[(.55,0),(.5,.15),(.2,.2),(.18,.1),(0,.1)],c+up*1.94,up,'steel',20)]
    M=at('body.fresh_air_duct');t+=[box('d',M+V((-1.3,0,1.62)),(4.4,2.4,.45),'rubbersh',.18),lathe('d',[(1.0,-1.6),(1.0,-1.1),(.75,-1.0),(.75,-.6),(1.0,-.5),(1.0,.25),(.5,.3)],M+V((0,0,1.62)),(0,0,1),'dark',24),bolt(M+V((0,0,1.87)),(0,0,1),1.1,'zinc',.7)]
    return tag(lines(join('fresh_air_duct',[o,u]+t),'fresh_air_duct','fresh_air_duct_resonator'),'fresh_air_duct')
duct()

# ================= crankcase ventilation
VP=path('ventilation_pipe');CV=path('cover_breather_hose');BR=path('ventilation_branch_hose');S1=at('strut_bar.ventilation_branch_hose.1');TN=at('crankcase_breather_pipe.ventilation_branch_hose')
SB=[BR[0]+V(q) for q in((-2.95,2.0,.1),(-1.35,1.25,.08),(-.15,.15,.02),(.95,-.6,-.18))]                             # side nipple of the pipe
BL=[S1+V((.96,0,-.4))]+[V(q) for q in REG['ventilation_branch_hose']['path_rear']]+[TN]                                # second half of the branch hose, from the bar to the drain line
def vent():
    r=lambda s,L:1.21+.14*ss((s-2.2)/.4)*ss((L-s-2.2)/.4)
    a=hol('p',VP,r,'alu',.13,(2.4,2.4),(.07,.07),28,.6)
    e=CV[-1];c=e+V((.7,1.45,1.25));d=U(c-e);T=[e-d*1.2,e+d*.4,c];e3=enter(T,VP,1.35);rs=lambda s,L:.56+.3*math.exp(-(max(0,e3+.1-s)/.25)**2);b=hol('p',T,rs,'alu',.1,(1,0),(.04,0),18,.12)
    q=SB[:];e4=plen(spline(SB,.05))-enter(SB[::-1],VP,1.35);rq=lambda s,L:.5+.3*math.exp(-(max(0,s-e4+.1)/.25)**2);c=hol('p',q,rq,'alu',.1,(0,1),(0,.03),18,.12)
    S=at('valve_cover_bolts.breather_pipe');strap_=[box('p',S+V((-.44,2.6,3.36)),(.2,1.5,7.0),'steel',.05),box('p',S+V((-.44,1.05,.6)),(.15,3.2,1.2),'steel',.03),box('p',S+V((-.04,0,.04)),(1.0,1.5,.16),'steel',.04)]   # strap from the pipe down to a bolt of the valve cover
    return tag(join('breather_pipe',[a,b,c,weld('p',T,rs,VP,1.35,bead=.06),weld('p',q[::-1],lambda s,L:rq(L-s,L),VP,1.35,bead=.06)]+strap_),'ventilation_pipe')
vent()
VH=path('ventilation_hose_front')
def bh():
    a=hol('h',VH,1.6,'rubber',.27,(2.4,2.0),(0,0),28,.3);q=spline(VH,.2);i0=min(range(len(q)),key=lambda i:abs(q[i].y-12.7));i1=min(range(len(q)),key=lambda i:abs(q[i].y+8.7));p=q[i0:i1+1]
    s=hol('h',p[::2],lambda s,L:2.14-.12*(1-ss(s/.25))-.12*(1-ss((L-s)/.25)),'plastic',.5,(1.2,1.2),(0,0),36,raw=True);return tag(join('breather_hose',[a,s]),'ventilation_hose_front')
bh()
clamps('breather_hose_clamps','ventilation_hose_front',[sc('ventilation_hose_front','breather_hose.clamps.2',1.6,(-.6,-.2,.8)),sc('ventilation_hose_front','breather_hose.clamps.1',1.6,(.5,-.2,.8))])
def cbh():
    q=spline(CV,.2);o=hol('cover_breather_hose',CV,lambda s,L:.95+.05*ss((s-3.4)/.15)*ss((L-s-3.2)/.15),'rubber',.2,(1.8,1.8),(0,0),22,.25)
    rem(o,'braidhose',lambda c,n:n=='rubber' and 17.0<c.y<27.6);tag(o,'cover_breather_hose')
    clamps('cover_breather_hose_clamps','cover_breather_hose',[sc('cover_breather_hose','cover_breather_hose.clamps.1',.95,(.9,-.2,.2),w=.85),sc('cover_breather_hose','cover_breather_hose.clamps.2',.95,(-.3,-.7,-.5),w=.85)])
    n=CV[0];d=U(CV[1]-n);k=at('valve_cover.cover_breather_hose_fittings');tag(join('cover_breather_hose_fittings',[hol('f',[k-V((.8,.02,0)),k+V((.45,.01,.01)),n-d*.35,n+d*1.2],.56,'zinc',.1,(0,1),(0,.05),20,.12)]),'cover_breather_hose','fitting')      # elbow pressed into the cover
cbh()
def osh():
    line('oil_separator_hose',bore=(2.6,2.6),wall=.18);clamps('oil_separator_hose_clamps','oil_separator_hose',[sc('oil_separator_hose','oil_separator_hose.clamps.2',1.5,(0,.7,.7)),sc('oil_separator_hose','oil_separator_hose.clamps.1',1.5,(-.7,.3,.6))])
osh()
def osd():
    line('oil_separator_drain_hose',bore=(2.6,2.2));clamps('oil_separator_drain_hose_clamps','oil_separator_drain_hose',[sc('oil_separator_drain_hose','oil_separator_drain_hose.clamps.1',1.5,(-.2,-.5,.8)),sc('oil_separator_drain_hose','oil_separator_drain_hose.clamps.2',1.5,(.5,-.2,.8))])
osd()
def cbp():
    p=path('crankcase_breather_pipe')
    o=hol('p',p,1.1,'steel',.12,(1.5,1.5),(.05,0),20,.6)
    n=TN;t=[n-U(n-BL[-2])*1.2,n+V((-.05,.05,-.3)),n+V((-.05,-.2,-2.0)),n+V((.1,-1.3,-3.8))];b=hol('p',t,.53,'steel',.1,(1,0),(.04,0),18,.15);return tag(join('crankcase_breather_pipe',[o,b]),'crankcase_breather_pipe')
cbp()
def vbh():
    """branch hose: seen from the stub on the ventilation pipe to the strut bar; it runs inside the bar and comes out at the other end onto the drain line (page 5072)"""
    a=hol('h',BR,lambda s,L:.8+.09*ss((s-5.0)/.15)*ss((L-s-5)/.3),'rubber',.17,(1.6,1),(0,0),20,.25);rem(a,'braidhose',lambda c,n:n=='rubber' and c.y>21.6 and c.z<.6)
    b=hol('h',BL,.8,'rubber',.17,(1,1.6),(0,0),20,.3)
    g=[lathe('h',[(1.5,0),(1.5,.35),(1.15,.55),(.82,.6)],p,d,'dark',28) for p,d in((BR[-1]+V((.82,0,.4)),(1,0,0)),(S1+V((.14,0,0)),(-1,0,0)))]
    return tag(join('ventilation_branch_hose',[a,b]+g),'ventilation_branch_hose')
vbh()
clamps('ventilation_branch_hose_clamps','ventilation_branch_hose',[sc('ventilation_branch_hose','ventilation_branch_hose.clamps.1',.8,(.1,-.3,.9),w=.8),sc(BL,'ventilation_branch_hose.clamps.2',.8,(.8,-.2,.3),w=.8)])
end()
