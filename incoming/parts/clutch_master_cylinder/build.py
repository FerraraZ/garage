"""Clutch master cylinder with the damper cylinder of the turbo car. y+ is the firewall side, the cylinder looks along y-."""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('clutch_master_cylinder')
rad=math.radians;Xv=np.array((1.,0,0));Yv=np.array((0,1.,0));Zv=np.array((0,0,1.));unit=lambda v:np.array(v,float)/np.linalg.norm(v)
W0=at('body.clutch_master_cylinder');CX,WALL,CZ=W0
ST=[at(f'body.clutch_master_cylinder_nuts.{k}') for k in(1,2)];SEAT=at('clutch_master_cylinder.nuts.1')[1]     # studs, front face of the flange
PIPE=at('clutch_pipe_fittings.clutch_pipe');n_=unit(at('clutch_master_cylinder.clutch_pipe_fittings')-PIPE)   # the union runs from the pipe end back along n_
UB=PIPE+n_*1.5;UE=PIPE+n_*2.6                                                                       # back face of the union, end of its stub
GK=WALL-.15                                                                                       # flange sits on the gasket
FT=np.array((CX,46.4,CZ));A=unit((-.18,0,1.));TOP=2.0                                             # damper cylinder: foot on the bore, axis, length
RX,RY=CX+.2,50.0;ZB=-12.45                                                                       # reservoir, top of its boss
on=lambda s:FT+A*s
off=[(p[0]-CX,p[2]-CZ) for p in ST];s0=1 if off[0][0]>0 else -1
def body():
    r=[(f_rev([(-1,SEAT+.4),(1.32,SEAT+.4),(1.3,51.9),(1.14,51.7),(1.12,47.9),(1.24,47.75),(1.2,45.3),(-1,45.3)],(CX,0,CZ),Yv,.04),.1),
       (f_rev([(-1,48.2),(1.27,48.2),(1.27,47.75),(-1,47.75)],(CX,0,CZ),Yv,.06),.1),
       (f_rev([(-1,-.2),(1.27,-.2),(1.25,TOP+.3),(-1,TOP+.3)],FT,A,.02),.4),
       (f_rev([(-1,CZ),(1.3,CZ),(1.25,ZB+.3),(-1,ZB+.3)],(RX,RY,0),Zv,.04),.55),
       (f_chain([(EAR[0],EAR[1],CZ+.6),(EAR[0],EAR[1],ZB+.3)],.5),.3)]
    for x,z in off:                                                                                # gussets from the bore to the ears
        u=unit((x,0,z));t=np.array((-u[2],0,u[0]))
        for k in(-1,1):r.append((f_chain([np.array((CX,52.9,CZ))+u*1.0+t*k*.75,np.array((CX,SEAT+.1,CZ))+u*2.0+t*k*1.12],[.24,.2]),.25))
    g=field(r,(CX-3.4,44.7,CZ-3.2),(CX+3.4,SEAT+.35,ZB+.6),.15,.062)
    ear=disc_outline([(0,0,1.95)]+[(x,z,.86) for x,z in off],36)
    fl=prism(ear,GK-SEAT,(CX,GK,CZ),-Yv,Xv,.08)
    fl=union([fl,Y(GK-.02,58.2,CX,CZ,1.38,32)])
    t=on(TOP);g=cut(g,[rod(t,t+A*4,1.9,24),Z(ZB,ZB+3,RX,RY,2.4,24)])
    g=union([g,fl,rev([(0,51.75),(1.42,51.75),(1.52,51.85),(1.5,52.65),(1.4,52.75),(0,52.75)],(CX,0,CZ),Yv,36),rev([(0,0),(1.1,0),(1.25,.14),(1.25,.7),(1.1,.75),(0,.75)],(CX,44.94,CZ),Yv,40),rev([(0,0),(.72,0),(.78,.06),(.78,.4),(0,.4)],(CX,44.8,CZ),Yv,30)])
    c,f=bore((CX,44.8,CZ),-Yv,.27,.5);cu=[c]
    cu+=[Y(50,58,CX+x,CZ+z,.46,20) for x,z in off]
    for x,z in off:cu.append(Y(SEAT,SEAT-2.2,CX+x,CZ+z,.98,28))                                      # spot faces for the nuts
    cu.append(Y(56.0,60,CX,CZ,.98,20));cu.append(Y(57.98,60,CX,CZ,1.1,20))                           # bore with chamfer
    b=cut(g,[c for c in cu[1:]]+[cu[0]])
    rim=paint(rod(on(TOP-.04),on(TOP+.012),1.17,36),'alu')                                          # machined seat under the packing
    parts=[paint(b,'metalblk'),f,rim]
    # piston end and snap ring in the mouth of the spigot
    pis=rev([(0,55.8),(.99,55.8),(.99,57.3),(.8,57.4),(.55,57.4),(.4,57.1),(0,57.0)],(CX,0,CZ),Yv,16);parts.append(paint(pis,'alu'))
    sn=rev([(.76,57.5),(1.06,57.5),(1.06,57.62),(.76,57.62)],(CX,0,CZ),Yv,18)-M.cube((.5,1,1),True).translate((CX,57.5,CZ-1.1));parts.append(paint(sn,'steel'))
    for k in(-1,1):parts.append(paint(Y(57.5,57.62,CX+k*.36,CZ-.72,.15,6),'steel'))
    # gasket with its corner that shows which side is up
    Yh=lambda x,z,r:Y(GK,WALL,CX+x,CZ+z,r,20);hi=max(off,key=lambda q:q[1]);sg=1 if hi[0]>0 else -1
    gk=union([hull(Y(GK,WALL,CX,CZ,2.02,36),*[Yh(x,z,.92) for x,z in off]),hull(Yh(*hi,.92),Yh(hi[0]-sg*.12,hi[1]+1.12,.12),Yh(hi[0]+sg*.72,hi[1]+.42,.2))])
    parts.append(paint(cut(gk,[Y(50,60,CX+x,CZ+z,.44,18) for x,z in off]),'rubber'))
    return parts
EAR=np.array((RX-.95,RY-1.2))
def hexcap(s,h,r,n=24):
    """hexagon with turned corners, standing on s of the damper axis"""
    return M.batch_boolean([rod(on(s),on(s+h),r,6),rev([(0,-.01),(r*.93,-.01),(r*1.02,h*.12),(r*1.02,h*.72),(r*.87,h+.01),(0,h+.01)],on(s),A,max(12,n*2//3))],csg.m.OpType.Intersect)
def union_side():
    """joint bolt, packings, joint pipe and its bolt on top of the damper"""
    s=TOP;o=[];ring=lambda s,h,r,n:paint(rev([(0,-.02),(r-.03,-.02),(r,.03),(r,h-.03),(r-.03,h+.02),(0,h+.02)],on(s),A,n),'brass')
    o.append(ring(s,.14,1.3,36));s+=.14
    hx=[rod(on(s),on(s+.14),1.42,36,1.42),hexcap(s+.1,.68,1.5,36),rod(on(s+.7),on(s+.92),.86,28)];s+=.92;o.append(paint(union(hx),'zinc'))
    o.append(ring(s,.1,.76,26));s+=.1
    H=.92;E=on(s+H/2);d=UE-E;w=unit(d-A*(d@A));turn=UE+n_*.1
    f=[(f_rev([(-1,-H/2),(.78,-H/2+.1),(.78,H/2-.1),(-1,H/2-.1)],E,A,.05),.1),(f_chain([E+w*.4,E+w*.85+A*(d@A)*.4,turn],[.42,.44,.6]),.2),(f_chain([turn,UB+n_*.05],[.62,.6]),.12)]
    j=field(f,np.minimum(E,UB)-1.35,np.maximum(E,UB)+1.35,.11,.03)
    j=cut(j,[rod(on(s+H),on(s+H+2),.87,24),rod(on(s),on(s-2),.87,24),rod(UB+n_*.1,UB-n_*3,2,20)]);j=union([j,rev([(0,-H/2),(.78,-H/2),(.84,-H/2+.06),(.84,H/2-.06),(.78,H/2),(0,H/2)],E,A,30)])
    # large end round the union of the pipe, with its groove
    j=union([j,rev([(0,-.02),(.8,-.02),(.86,.04),(.86,.24),(.8,.28),(.8,.4),(.88,.44),(.88,1.55),(.8,1.68),(.6,1.8),(0,1.8)],PIPE,n_,28)])
    j=cut(j,[rod(PIPE-n_,UB,.722,24),rod(UB-n_*.1,UE,.452,18)]);o.append(paint(j,'clamp'));s+=H
    o.append(ring(s-.0,.1,.76,26));s+=.1
    hd=union([hexcap(s,.62,.82,24),rod(on(s-.03),on(s+.06),.8,24)]);hd=cut(hd,[rod(on(s+.52),on(s+.9),.5,20,.6)])
    o.append(paint(hd,'zinc'));return o
def reservoir():
    x,y=RX,RY;zb,zc,zt=-10.4,-5.5,-4.3;o=[];q=lambda a,r,z:np.array((x+r*math.cos(a),y+r*math.sin(a),z))
    # bushing in the boss, neck of the tank in it, leg in the ear beside it
    o.append(paint(rev([(0,ZB-.1),(1.12,ZB-.1),(1.18,ZB+.02),(1.18,ZB+.2),(1.1,ZB+.29),(.86,ZB+.33),(0,ZB+.33)],(x,y,0),Zv,32),'rubber'))
    R=lambda z:1.82+.16*(z-zb)/(zc-zb)
    t=[rev([(0,ZB+.2),(.72,ZB+.2),(.72,zb-.12),(.86,zb+.02),(1.45,zb+.04),(1.66,zb+.12),(1.78,zb+.28),(1.82,zb+.5),(R(-7.6),-7.6),(R(-7.5)+.07,-7.5),(2.07,zc+.3),(0,zc+.3)],(x,y,0),Zv,36)]
    t.append(Z(ZB-.3,zb+.3,EAR[0],EAR[1],.27,14));t.append(Z(ZB+.0,ZB+.1,EAR[0],EAR[1],.36,14))
    for a in(rad(20),rad(160),rad(-90)):t.append(hull(rod(q(a,.4,ZB+.6),q(a,.4,zb+.2),.09,6),rod(q(a,.86,ZB+1.0),q(a,1.5,zb+.15),.09,6)))
    o.append(paint(union(t),'grey'))
    # level bars and words on the driver's side
    a=rad(-28)
    for w,z in(('MAX',-6.6),('MIN',-9.2)):
        rr=R(z)+(.09 if z>-7.5 else 0);o.append(paint(pipe([q(rad(k),rr,z) for k in range(-190,-52,9)],.045,4,raw=True),'dark'))
        n=np.array((math.cos(a),math.sin(a),-.04));o.append(text(w,q(a,rr-.035,z+.02),n,Zv,.42,'dark',.06).simplify(.022))
    # cap: ribbed skirt, flat ring, trough with knob and pointer
    RC=2.56;cap=rev([(0,zc),(RC+.02,zc),(RC+.06,zc+.05),(RC+.06,zc+.16),(RC-.04,zc+.2),(RC-.04,zt-.1),(RC-.14,zt),(1.72,zt),(1.62,zt-.36),(1.26,zt-.36),(1.2,zt+.12),(1.12,zt+.19),(1.0,zt+.2),(0,zt+.21)],(x,y,0),Zv,48)
    n=40;ribs=[hull(rod(q(2*math.pi*i/n,RC-.06,zc+.15),q(2*math.pi*i/n,RC-.06,zt-.16),.1,3),) for i in range(n)]
    p=rad(-137);u=np.array((math.cos(p),math.sin(p),0));v=np.array((-u[1],u[0],0));C=np.array((x,y,zt))
    bar=hull(*[M.cube((.02,.02,.4)).translate(tuple(C+u*s+v*k-np.array((.01,.01,.36)))) for s,k in((1.,-.26),(1.,.26),(2.3,-.2),(2.3,.2))]+[M.cube((.02,.02,.02)).translate(tuple(C+u*s+v*k+np.array((-.01,-.01,.1)))) for s,k in((1.,-.17),(1.,.17),(2.2,-.12),(2.2,.12))])
    o.append(paint(union([cap,bar]+ribs),'plastic'));return o
add('clutch_master_cylinder',union(body()+union_side()+reservoir()),'metalblk',34,.014)
def fnut(p):
    p=np.array(p,float);q=lambda s:np.array((p[0],SEAT-s,p[2]));d=-Yv
    h=M.batch_boolean([rod(q(.2),q(1.0),.8,6),rev([(0,.1),(.82,.1),(.82,.72),(.7,1.0),(0,1.0)],q(0),d,16)],csg.m.OpType.Intersect)
    return union([paint(union([rev([(0,0),(.92,0),(.95,.05),(.95,.14),(.76,.32),(0,.32)],q(0),d,20),h])-rod(q(.9),q(2),.44,14),'zinc'),paint(Y(WALL+1.3,SEAT-.8,p[0],p[2],.385,12),'steel'),thread(q(.7),q(1.45),.39,.25,'steel',10)])
add('clutch_master_cylinder_nuts',[fnut(p) for p in ST],'zinc')
finish()
