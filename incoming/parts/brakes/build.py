"""Brake booster and tandem master cylinder. y+ is the firewall side, so the cylinder looks along y-."""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('brakes')
FONT='/usr/share/fonts/truetype/freefont/FreeSansBold.ttf'
rad=math.radians;Yv=np.array((0,1.,0));Zv=np.array((0,0,1.));Xv=np.array((1.,0,0))
W0=at('body.brake_booster');MC=at('brake_booster.brake_master_cylinder');CX,HUB,CZ=MC          # wall mount, middle of both parts and the plane they meet in
NIP=at('brake_booster.brake_vacuum_hose_booster');ND=axis('brake_booster.brake_vacuum_hose_booster')
PORT=at('brake_master_cylinder.brake_pipe_mc_a_fittings');PD=axis('brake_master_cylinder.brake_pipe_mc_a_fittings')
WALL=W0[1];BACK=WALL+2.0                                                                        # both faces of the firewall
c3=lambda r,a,y:np.array((CX+r*math.cos(a),y,CZ+r*math.sin(a)))
box=lambda x0,x1,y0,y1,z0,z1:M.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
WS=[(W0[0]+i*3.45,W0[2]+k*2.85) for i in(-1,1) for k in(-1,1)]                                   # studs through the firewall
MS=[CX-3.25,CX+3.25]                                                                             # studs for the master cylinder

# ---------------------------------------------------------------- booster
def shell():
    """front shell: a dish, pressed in where the vacuum hose runs across its shoulder"""
    pr=[(8.98,52.7),(8.96,52.2),(8.88,51.7),(8.72,51.2),(8.48,50.7),(8.16,50.2),(7.78,49.72),(7.36,49.3),(6.9,48.95),(6.4,48.68),(5.9,48.49),(5.4,48.36),(5.0,48.28),(4.74,48.2),(4.62,48.08),(4.56,47.92),(4.46,47.78),(4.32,HUB),(2.0,HUB)]
    H=base.path('brake_vacuum_hose_booster');H=np.array([q[:] for q in base.Run('brake_vacuum_hose_booster').cut(-8.5,None,.25)]);n=72;R=[]
    cl=at('brake_vacuum_hose_booster.clamps.1');Q=np.r_[np.c_[H,np.full(len(H),1.32)],[[*cl,1.62]],[[*(cl+ND*.4),1.6]],[[*(cl-ND*.35),1.6]]]
    for k,(r,y) in enumerate(pr):
        o=[]
        for i in range(n):
            p=c3(r,2*math.pi*i/n,y);d=np.hypot(Q[:,0]-p[0],Q[:,2]-p[2]);c=Q[:,3];f=np.where(d<c*.72,np.sqrt(np.maximum(c*c-d*d,.01)),c*.694-(d-c*.72)*1.5);g=(Q[:,1]+f).max()
            if r>4.8:h=max(.9-abs(y-g),0)/.9;p[1]=min(max(y,g)+h*h*.9*.25,52.55-.002*(len(pr)-k)) if g>y-.9 else y
            o.append(p)
        R.append(o)
    return loft(R)
def booster():
    g=[shell()]
    rim=[(0,52.4),(9.1,52.4),(9.45,52.42),(9.62,52.5),(9.7,52.66),(9.7,53.42),(9.58,53.64),(9.2,53.7),(8.5,54.06),(7.2,54.46),(5.4,54.62),(0,54.62)]
    body=rev(rim,(CX,0,CZ),Yv,72);cuts=[];tabs=[]
    for i in range(16):                                                                          # lances of the crimped seam
        a=2*math.pi*(i+.5)/16;u=c3(1,a,0)-c3(0,a,0);t=np.array((-u[2],0,u[0]))
        cuts.append(place(M.cube((.7,1.15,.5),True),c3(9.72,a,52.5),Yv,u));tabs.append(hull(place(M.cube((.06,.95,.06),True),c3(9.36,a,52.62),Yv,u),place(M.cube((.06,.95,.06),True),c3(9.6,a,53.0),Yv,u),place(M.cube((.06,.95,.06),True),c3(9.3,a,53.0),Yv,u)))
    g+=[cut(body,cuts)]+tabs
    # mounting pad and gasket on the firewall
    pad=[(z-W0[2],x-W0[0],.85) for x,z in WS];ol=disc_outline(pad,12)
    g.append(prism(ol,1.0,(W0[0],WALL-1.16,W0[2]),Yv,Zv,.0))
    gk=cut(union([prism([(s*3.35,t*3.95) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))],.18,(W0[0],WALL-.18,W0[2]),Yv,Zv)]+[Y(WALL-.18,WALL,x,z,.85,12) for x,z in WS]),[prism([(s*1.9,t*2.35) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))],1,(W0[0],WALL-.5,W0[2]),Yv,Zv)])
    studs=[paint(Y(WALL-.4,BACK+.05,x,z,.36,10),'steel') for x,z in WS]+[paint(rev([(0,BACK+.04),(.4,BACK+.04),(.4,BACK+1.45),(.32,BACK+1.6),(0,BACK+1.6)],(x,0,z),Yv,8),'steel') for x,z in WS]
    # studs for the cylinder, with their pressed collars
    for x in MS:studs+=[paint(Y(HUB+.2,HUB-1.62,x,CZ,.38,10),'steel'),thread((x,HUB-1.6,CZ),(x,HUB-2.5,CZ),.4,.225,'steel',10)]
    # vacuum nipple: grommet in the shell, elbow, hose end
    L=np.array((CX+5.45,0,CZ+1.05));s=48.33
    grom=paint(rev([(0,s+.4),(.98,s+.4),(1.02,s-.02),(.98,s-.2),(.84,s-.3),(0,s-.3)],(L[0],0,L[2]),Yv,22),'rubber')
    q=lambda y:np.array((L[0],y,L[2]))
    way=spline([q(s+.2),q(47.95),np.array((L[0]-.32,47.42,L[2]+.38)),np.array((L[0]-.86,47.3,L[2]+1.1)),NIP-ND*.75,NIP-ND*.1],4)
    elb=[pipe(way,.62,16,raw=True),rod(NIP-ND*.3,NIP+ND*1.75,.62,16),rev([(0,-.36),(.8,-.36),(.86,-.3),(.86,-.16),(.8,-.1),(0,-.1)],NIP,ND,16)]
    elb+=[rev([(.5,h),(.72,h),(.72,h+.08),(.5,h+.38)],NIP,ND,14) for h in(.35,1.3)]+[Y(s-.55,s,L[0],L[2],.74,20)]
    b,f=bore(NIP+ND*1.78,ND,.4,1.2)
    g=[union(g)-Y(HUB-.5,HUB+1.75,CX,CZ,1.72,40)];g.append(paint(Y(HUB+1.7,HUB+1.85,CX,CZ,1.8,32),'bore'));g.append(paint(rod((CX,HUB+1.9,CZ),(CX,HUB+1.35,CZ),.45,8),'steel'))
    return union(g+[paint(gk,'rubber'),paint(union(elb)-b,'plastic'),f,grom]+studs)
add('brake_booster',booster(),'metalblk',34,.016)

def hexnut(p,d,r,h,hole,spring=True):
    """nut on p facing d; with a split spring washer under it"""
    p=np.array(p,float);q=lambda s:p+np.array(d,float)*s;o=[];z=0
    if spring:
        w=rod(q(0),q(.2),r*1.04,16);t=basis(d,Zv)[:,0];u=basis(d,Zv)[:,1]
        o.append(paint(w-place(M.cube((r,.1,.6),True),p+t*r*.95+np.array(d)*.1,d,t),'steel'));z=.18
    o.append(paint(M.batch_boolean([rod(q(z),q(z+r*1.0),r,6),rev([(0,z-.1),(r*.86,z-.1),(r*.9,z),(r*1.02,z+r*.14),(r*1.02,z+r*.84),(r*.88,z+r*1.0),(0,z+r*1.0)],p,d,8 if not spring else 18)],csg.m.OpType.Intersect),'zinc'))
    return union(o)-rod(q(-.5),q(3),hole,10)
add('brake_booster_nuts',[hexnut((x,BACK,z),Yv,.75,.7,.37,False) for x,z in WS],'zinc')

# ---------------------------------------------------------------- master cylinder
F=46.72                                                                                          # front face of the flange at the nuts
YF,YR=42.75,46.2;XR=CX-.3;ZT=-13.0                                                               # reservoir inlets, top of their bosses
RC=np.array((CX-.7,45.0));SP=np.array((CX+1.95,40.35,CZ+.55));SD=np.array((.96,0,.28));SD/=np.linalg.norm(SD)      # reservoir middle; second outlet
def cylinder():
    ear=disc_outline([(0,0,2.3),(-3.25,0,.92),(3.25,0,.92)],40);up=Xv
    b=[(f_rev([(0,47.9),(1.8,47.9),(1.78,44.5),(1.68,39.4),(0,39.4)],(CX,0,CZ),Yv,.05),.1),
       (f_prism(disc_outline([(0,0,2.2),(-3.25,0,.8),(3.25,0,.8)],32),1.15,(CX,HUB+.3,CZ),-Yv,up,.06),.4),
       (f_rev([(0,CZ),(1.42,CZ),(1.36,ZT),(0,ZT)],(CX,YF,0),Zv,.04),.45),
       (f_rev([(0,CZ),(1.06,CZ),(1.0,ZT),(0,ZT)],(XR,YR,0),Zv,.04),.4),
       (f_chain([PORT-PD*2.6,PORT-PD*.1],[1.1,.98]),.4),
       (f_chain([(CX,SP[1],CZ),SP],[1.1,.95]),.4),
       (f_chain([(CX,SP[1],CZ),(CX,SP[1],CZ-2.0)],.8),.35),
       (f_prism([(-.13,-1.9),(.13,-1.9),(.13,1.9),(-.13,1.9)],3.2,(CX,44.6,CZ),Zv,Xv,.05),.3)]                      # web between the two bosses
    for s in(-1,1):b.append((f_chain([(CX+s*1.2,43.6,CZ-.1),(CX+s*2.35,46.9,CZ-.1)],.2),.35))          # webs to the flange ears
    b.append((f_chain([(CX,41.5,CZ-1.72),(CX,46.9,CZ-1.9)],.2),.35))
    g=field(b,(44.2,38.6,-20.4),(53,48.1,-12.7),.17,.045)
    g=cut(g,[box(40,58,HUB,50,-24,-8),box(40,58,30,39.15,-24,-8),box(40,58,30,50,ZT,-8),rod(PORT,PORT+PD*3,1.3,20),rod(SP,SP+SD*3,1.4,20),Z(CZ-2.45,-30,CX,SP[1],1.5,20)])
    g=union([g,prism(ear,HUB-F+.06,(CX,HUB,CZ),-Yv,up,.07),rev([(0,39.15),(1.62,39.15),(1.74,39.27),(1.74,39.5),(1.9,39.56),(1.95,39.64),(1.95,39.92),(1.9,40.0),(1.74,40.05),(0,40.05)],(CX,0,CZ),Yv,32),rev([(0,41.4),(1.72,41.4),(1.92,41.5),(1.92,41.66),(1.72,41.76),(0,41.76)],(CX,0,CZ),Yv,32)])
    fl=cut(g,[Y(F,F-3,x,CZ,.88,28) for x in MS]+[Y(40,50,x,CZ,.47,20) for x in MS])
    ex=[];cu=[]
    ex.append(rev([(0,HUB-.3),(1.62,HUB-.3),(1.62,HUB+1.1),(1.55,HUB+1.2),(0,HUB+1.2)],(CX,0,CZ),Yv,24))
    ex.append(paint(rev([(1.45,HUB+.52),(1.66,HUB+.58),(1.7,HUB+.67),(1.66,HUB+.78),(1.45,HUB+.84)],(CX,0,CZ),Yv,24),'rubber'))
    # front plug with its snap ring
    ex.append(rev([(0,38.35),(1.0,38.35),(1.2,38.45),(1.28,38.62),(1.28,39.2),(0,39.2)],(CX,0,CZ),Yv,30));ex.append(paint(rev([(1.2,38.95),(1.42,38.95),(1.42,39.2),(1.2,39.2)],(CX,0,CZ),Yv,24),'steel'))
    # the outlets: spotface and threaded hole
    c,f=bore(PORT,PD,.5,.9);cu.append(paint(c,'alu'));ex.append(f)
    c,f=bore(SP,SD,.5,1.1);cu+=[paint(c,'alu'),paint(rod(SP-SD*.1,SP+SD,.62,20),'alu')];ex.append(f)
    # screw plug below, stop screw on the side
    p=(CX,SP[1],CZ-2.45);ex.append(paint(union([Z(p[2]+.3,p[2]-.12,CX,SP[1],.82,24),Z(p[2],p[2]-.7,CX,SP[1],.68,6)]),'zinc'))
    ex.append(bolt((CX-1.72,43.9,CZ-.35),(-1,0,-.1),.36));ex.append(rod((CX-1.4,43.9,CZ-.35),(CX-1.76,43.9,CZ-.354),.55,20))
    return cut(union([paint(fl,'alu')]+[paint(e,'alu') if i in(0,2) else e for i,e in enumerate(ex)]),cu)
def reservoir():
    x,y=RC;zb,zc,zt=-10.95,-3.4,-1.72;o=[]
    A=rev([(0,zb),(2.5,zb),(2.9,zb+.07),(3.17,zb+.25),(3.3,zb+.55),(3.72,zc-.5),(3.74,zc+.6),(0,zc+.6)],(x,y,0),Zv,48)
    o.append(A)
    for px,py,r in((CX,YF,1.33),(XR,YR,.98)):
        o.append(rev([(0,ZT+.12),(r-.12,ZT+.12),(r,ZT+.2),(r,ZT+.5),(r-.1,ZT+.58),(r-.14,zb+.4),(0,zb+.4)],(px,py,0),Zv,28))
        o.append(paint(rev([(0,ZT-.1),(r-.02,ZT-.1),(r+.03,ZT+.06),(r-.02,ZT+.14),(0,ZT+.14)],(px,py,0),Zv,22),'rubber'))
    # webs on the inlet neck, one stands up the front of the tank
    fy=YF-1.24
    ty=y-math.sqrt(3.3**2-(CX-x)**2);o.append(hull(box(CX-.13,CX+.13,fy-.2,fy+.5,ZT+.35,ZT+.45),box(CX-.17,CX+.17,ty-.1,ty+.5,zb+.6,zb+.7),box(CX-.36,CX+.36,ty-.12,ty+.4,zb+1.25,zb+1.35)))
    for s in(-1,1):o.append(hull(box(CX+s*1.0-.1,CX+s*1.0+.1,YF-.2,YF+.2,ZT+.4,ZT+.5),box(CX+s*1.75-.1,CX+s*1.75+.1,YF-.2,YF+.2,zb+.25,zb+.4),box(CX+s*.8-.1,CX+s*.8+.1,YF-.2,YF+.2,zb,zb+.2)))
    o.append(box(CX-.12,CX+.12,YF+1.0,YR-.8,ZT+.55,zb+.1))
    # bead under the cap, upright ribs on the sides
    o.append(rev([(3.2,zc-.45),(3.86,zc-.36),(3.9,zc-.28),(3.86,zc-.2),(3.2,zc-.12)],(x,y,0),Zv,48))
    rr=lambda z:3.3+.42*(z-zb-.55)/(zc-.5-zb-.55);q=lambda a,r,z:np.array((x+r*math.cos(a),y+r*math.sin(a),z))
    for a in(rad(145),rad(45)):o.append(hull(*[rod(q(a,rr(z)-.3,z),q(a,rr(z)+.09,z),.09,8) for z in(-10.0,-4.7)]))
    # level marks on the driver's side
    a=rad(-8);n=np.array((math.cos(a),math.sin(a),-.07));t=np.array((-math.sin(a),math.cos(a),0))
    for w,z in(('MAX',-5.25),('MIN',-8.75)):
        g=[];S=[q(a+k*.09,rr(z)+.045,z) for k in range(-4,5)];o.append(pipe(S,.075,5,raw=True));o.append(text(w,q(a,rr(z+.42)-.02,z+.42),n,Zv,.42,'cloud',.09).simplify(.012))
    o=[union(o)]
    # cap: skirt, collar with slots, crowned top with the raised warning
    R=4.1;cap=rev([(0,zc),(R+.08,zc),(R+.14,zc+.06),(R+.14,zc+.44),(R+.06,zc+.52),(R,zt-.2),(R-.05,zt-.08),(R-.17,zt),(R-.5,zt+.0),(R-.56,zt-.05),(0,zt-.05)],(x,y,0),Zv,60)
    sl=[];n=16
    for i in range(n):
        a=2*math.pi*(i+.5)/n;u=np.array((math.cos(a),math.sin(a),0));sl.append(place(M.cube((.36,.95,.22),True),q(a,R+.16,zc+.25),Zv,u))
    o.append(paint(cut(cap,sl),'dark'))
    for i,s in enumerate(('CLEAN FILLER CAP','BEFORE REMOVING','USE ONLY DOT 3','BRAKE FLUID')):
        o.append(text(s,(x,y+1.5-1.0*i,zt-.06),Zv,Yv,.5,'dark',.05,FONT).simplify(.027))
    # level sensor in the foot of the tank, its lead and plug
    a=rad(12);d=np.array((math.cos(a),math.sin(a),0));s0=q(a,2.6,-10.15);s1=q(a,3.95,-10.15);up=Zv
    o.append(paint(union([rod(s0,s1,.52,20),rod(s1-d*.35,s1-d*.2,.62,20)]),'plastic'));
    P=np.array((54.35,44.9,-10.0));pd=np.array((.93,-.33,-.12));pd/=np.linalg.norm(pd);B=basis(pd,Zv);w=B[:,1]
    for k in(-1,1):o.append(paint(pipe([s1-d*.15+w*.0+np.cross(d,Zv)*k*-.2,s1+d*.3+np.cross(d,Zv)*k*-.19,P-pd*1.5+w*k*.2,P-pd*.6+w*k*.2],.12,6,4),'loom' if k<0 else 'teal'))
    con=lambda a,b,h0,h1,l0,l1,bev=.08:prism([(h0,l0),(h1,l0),(h1,l1),(h0,l1)],b-a,P+pd*a,pd,Zv,bev)
    pl=[con(-1.0,1.7,-.42,.42,-.85,.85,.1),con(-1.0,-.55,-.5,.5,-.93,.93,.06),con(.95,1.75,-.52,.52,-.95,.95,.05),con(-.4,1.35,.38,.62,-.24,.24,.05),con(.75,1.05,.4,.78,-.3,.3,.05)]+[con(-.45,.9,-.36,.36,s*.84-.07,s*.84+.07,.03) for s in(-1,1)]
    pl=cut(union(pl),[con(.9,2.2,-.34,.34,-.72,.72,0)]);o.append(paint(pl,'plastic'))
    # harness half pushed home in the plug, its two wires run into a taped tail with a closed end
    hp=[con(.84,1.9,-.35,.35,-.73,.73,0),con(1.76,2.05,-.52,.52,-.95,.95,.06),con(1.98,2.75,-.43,.43,-.84,.84,.09),con(2.0,2.6,.36,.56,-.3,.3,0)]+[con(2.12+k*.2,2.2+k*.2,-.47,.47,-.89,.89,0) for k in range(3)]
    o.append(paint(union(hp),'connector'))
    T0=P+pd*3.55+Zv*-.12;tail=spline([T0-pd*.12,T0+pd*.35+Zv*-.12,P+pd*4.3+np.array((0,.25,-1.1)),P+pd*4.45+np.array((0,.7,-2.4)),P+pd*4.3+np.array((0,1.2,-3.7))],4)
    e=tail[-1]-tail[-2];e/=np.linalg.norm(e);tail=np.vstack([tail,[tail[-1]+e*x for x in(.1,.18,.23)]]);n=len(tail)
    rt=lambda t:{0:.2,1:.27,n-3:.28,n-2:.2,n-1:.08}.get(round(t*(n-1)),.31)
    o.append(paint(pipe(tail,rt,10,raw=True),'tapeblk'))
    for k in(-1,1):o.append(paint(pipe([P+pd*2.6+w*k*.38,P+pd*2.95+w*k*.36,T0+w*k*.11-pd*.1,T0+w*k*.1+pd*.2],.12,6,2),'loom' if k<0 else 'teal'))
    return union(o)

add('brake_master_cylinder',union([cylinder(),reservoir()]),'cloud',34,.021)
add('brake_master_cylinder_nuts',[hexnut((x,F,CZ),-Yv,.75,.7,.37) for x in MS],'zinc')
finish()
