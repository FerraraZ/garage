"""Clutch release cylinder on two lugs of the bell housing, its push rod on the end of the release fork. y- is the front of the car; the cylinder pushes to y+."""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
G_='clutch_release_cylinder';start(G_)
from scene import lib_
Xv=np.array((1.,0,0));Yv=np.array((0,1.,0));Zv=np.array((0,0,1.));unit=lambda v:np.array(v,float)/np.linalg.norm(v)
P=at('clutch_release_cylinder.clutch_hose_fittings');PT=P[2]-.1                     # inlet, face under the nut of the pipe
B=[at(f'clutch_release_lugs.clutch_release_cylinder_bolts.{k}') for k in(1,2)]       # where the bolts enter the lugs
C=(B[0]+B[1])/2;AX,YF,AZ=C;TIP=at('clutch_release_cylinder.clutch_release_fork')[1];FT=.85;YE=YF-FT
q=lambda y,x=0,z=0:np.array((AX+x,y,AZ+z))
off=[(b[0]-AX,b[2]-AZ) for b in B]
GB=csg.solid(lib_('/home/user/w/base/live.blend',['gearbox'])['gearbox'])
HM='cast'
def cylinder():
    bl=unit((.42,-.62,.72));b0=q(P[1]-1.05,.15,.15);bt=b0+bl*2.75
    r=[(f_rev([(-1,YF-.12),(1.62,YF-.12),(1.6,P[1]-.9),(1.3,P[1]-1.75),(.9,P[1]-2.1),(-1,P[1]-2.1)],(AX,0,AZ),Yv,.1),.1),
       (f_rev([(-1,AZ-.2),(1.08,AZ-.2),(1.03,PT+.4),(-1,PT+.4)],(P[0],P[1],0),Zv,.03),.55),
       (f_rev([(-1,-.4),(.86,-.4),(.76,3.2),(-1,3.2)],b0,bl,.03),.5)]
    for x,z in off:
        u=unit((x,0,z));r.append((f_chain([q(YE-1.0)+u*1.45,q(YE+.12)+u*1.95],[.35,.6]),.45))                  # gusset in front of each ear
    g=field(r,q(P[1]-3.6,-2.6,-2.2),(AX+2.6,YF,PT+.9),.2,.055)
    g=cut(g,[Z(PT,PT+3,P[0],P[1],2,8),rod(bt,bt+bl*3,2,8)])
    ear=disc_outline([(x,z,1.08) for x,z in off],44)
    fl=union([prism(ear,FT,(AX,YF,AZ),-Yv,Xv,.09),Y(YE+.02,YF,AX,AZ,1.72,44)])
    sp=rev([(0,YF-.1),(1.45,YF-.1),(1.45,YF+.3),(1.28,YF+.36),(1.28,YF+.7),(1.45,YF+.78),(1.45,YF+1.7),(0,YF+1.7)],(AX,0,AZ),Yv,30)
    seam=prism([(1.66,YE),(1.66,P[1]-.9),(1.34,P[1]-1.77),(-1.34,P[1]-1.77),(-1.66,P[1]-.9),(-1.66,YE)],.1,(AX,0,AZ-.05),Zv,Xv)   # parting line
    cu=[Y(40,60,AX+x,AZ+z,.45,20) for x,z in off]+[Y(YE,YE-2,AX+x,AZ+z,.98,28) for x,z in off]
    c1,f1=bore((P[0],P[1],PT),Zv,.42,.75);c2,f2=bore(bt,bl,.36,.4)
    b=cut(union([g,fl,sp,seam]),cu+[c1,c2]);o=[paint(b,'castdk'),f1,f2]
    for p,d,r1,r2 in((np.array((P[0],P[1],PT)),Zv,.98,.42),(bt,bl,.58,.36)):                                    # machined seats
        o.append(paint(rod(p-d*.05,p+d*.004,r1,24)-rod(p-d,p+d,r2,18),'alu'))
    t=lambda s:bt+bl*s
    o.append(paint(union([rod(t(-.45),t(.12),.35,14),rod(t(.1),t(.62),.52,6),rod(t(.6),t(.95),.27,14)]),'zinc'))    # bleeder screw
    o.append(paint(rev([(0,.68),(.4,.68),(.46,.76),(.46,.92),(.38,.98),(.38,1.5),(.44,1.56),(.44,1.7),(.3,1.84),(0,1.86)],bt,bl,20),'rubber'))
    s=unit(np.cross(bl,Xv));o.append(paint(pipe([t(.86)+s*.34,t(1.0)+s*.72,t(1.36)+s*.78,t(1.6)+s*.36],.075,6,4),'rubber'))          # its strap
    return o
def boot():
    a=YF+.32;e=TIP-1.45;n=4;s=a+1.45;pr=[(0,a),(1.6,a),(1.72,a+.08),(1.72,a+1.12),(1.62,a+1.28),(1.18,s-.02)];w=(e-s)/n
    for i in range(n):
        R=1.62-.1*i;v=1.12-.09*i;y=s+w*i
        pr+=[(v,y+.06*w),(R-.05,y+.36*w),(R-.05,y+.62*w),(v-.05,y+.94*w)]
    pr+=[(.84,e+.03),(.84,e+.22),(0,e+.22)]
    rodend=[(0,e+.1),(.74,e+.1),(.74,TIP-.62),(.68,TIP-.5),(.46,TIP-.33),(.34,TIP-.26),(.33,TIP-.12),(.22,TIP-.03),(.08,TIP),(0,TIP)]
    return [paint(rev(pr,(AX,0,AZ),Yv,30),'rubber'),paint(rev(rodend,(AX,0,AZ),Yv,20),'steel')]
HS=lambda y,z:np.array(GBT.ray_cast(V((-40,y,z)),V((1,0,0)))[0])
from mathutils.bvhtree import BVHTree
_m=GB.to_mesh64();GBT=BVHTree.FromPolygons(np.array(_m.vert_properties)[:,:3].tolist(),np.array(_m.tri_verts).tolist())
LL=2.5                                                                                 # length of the lugs
def lugs():
    hu,hl=(0,1) if off[0][1]>off[1][1] else (1,0);ym=YF+LL/2+.05;r=[];ft=[]
    for k,zr in((hu,AZ+3.6),(hl,AZ-2.9)):
        e=B[k]+Yv*(LL/2);h=HS(ym+.3,zr);m_=e+(h-e)*.5
        r.append((f_rev([(-1,YF-.3),(1.12,YF-.3),(1.05,YF+LL),(-1,YF+LL)],(e[0],0,e[2]),Yv,.1),.35))
        r.append((f_chain([e,m_,h+Xv*.6],[.72,.88,1.15]),.5))
        r.append((f_chain([h-Xv*1.0,h+Xv*.8],[1.1,1.75]),.9));ft.append((e,h))
    (e1,h1),(e2,h2)=ft                                                                                          # web between the two arms, in front of the fork
    x0=AX+2.35;zt=lambda x:e1[2]+(h1[2]-e1[2])*(x-e1[0])/(h1[0]-e1[0]);zb=lambda x:e2[2]+(h2[2]-e2[2])*(x-e2[0])/(h2[0]-e2[0]);x1=max(h1[0],h2[0])+.8
    r.append((f_prism([(x,z) for x,z in((x0,zt(x0)),(x1,zt(x1)),(x1,zb(x1)),(x0+.9,zb(x0+.9)),(x0,AZ-1.4))],.55,(0,YF+.95,0),-Yv,Xv,.1),.4))
    for zz in(.9,-.9):r.append((f_chain([(x0+.5,YF+.35,AZ+zz*.75),(-8.6,YF+.35,AZ+zz*1.4)],.2),.3))                  # ribs of the web
    g=field(r,(min(e1[0],e2[0])-1.5,YF-1,min(h2[2],e2[2])-2.2),(-5.2,YF+4.0,h1[2]+2.2),.21,.05)
    g=cut(g,[M.cube((40,10,40)).translate((-40,YF-10,-70))])
    F,n,u,v=frame();room=loft([rrect(F+n*s_,u,v,1.75+.16,2.15+.16,.5) for s_ in(-2,4)])                       # clear of the boot of the fork
    o=[]
    for b in B:
        o.append(Y(YF,YF+.3,b[0],b[2],1.02,30))
    g=union([g]+o);g=cut(g,[GB,room]+[Y(YF-1,YF+LL+1,b[0],b[2],.385,16) for b in B]);g=max(g.decompose(),key=lambda s:s.volume())
    fc=[paint(rod(b-Yv*0,b+Yv*.05,.99,30)-Y(YF-1,YF+1,b[0],b[2],.385,16),'alu') for b in B]
    return [paint(g,HM)]+fc
def rrect(p,u,v,a,b,r,n=4):
    o=[]
    for sx,sy,t in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(n+1):
            w=math.radians(t+90*i/n);o.append(np.array(p)+u*(sx*(a-r)+r*math.cos(w))+v*(sy*(b-r)+r*math.sin(w)))
    return o
def frame():
    F=at('gearbox.clutch_release_fork');n=unit(axis('gearbox.clutch_release_fork'));v=unit(Zv-n*(Zv@n));return F,n,np.cross(v,n),v
def fork():
    F,n,u,v=frame()
    # rubber boot in the opening of the housing: stepped, narrower towards the fork
    R=[(-1.2,1.75,2.15),(.42,1.75,2.15),(.5,1.67,2.07),(.52,1.5,1.9),(1.2,1.44,1.84),(1.3,1.34,1.74),(1.32,1.16,1.6),(1.95,1.1,1.54),(2.05,1.0,1.46),(2.07,.86,1.34),(2.7,.8,1.28),(2.8,.7,1.2),(2.82,.45,.9)]
    bt=cut(loft([rrect(F+n*s,u,v,a,b,.45) for s,a,b in R]),[GB]);bt=max(bt.decompose(),key=lambda s:s.volume())
    # pressed steel fork: channel open to the rear, cranked towards the cylinder
    ps=spline([F+n*.8,F+n*3.0,(AX+4.6,TIP-.9,AZ+.05),(AX+2.6,TIP+.02,AZ),(AX+1.3,TIP+.22,AZ),(AX-1.45,TIP+.22,AZ)],7);T=np.gradient(ps,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
    N=np.array([unit(np.cross(Zv,t)) for t in T]);N*=np.sign(N[-1][1])
    ZC=ps[:,2].mean()
    def band(a,b,h):
        k=len(ps)-1;return union([hull(*[M.cube((.01,.01,2*h)).translate(tuple(p-np.array((.005,.005,h)))) for i in(j,j+1) for p in(ps[i]+N[i]*a,ps[i]+N[i]*b)]) for j in range(k)])
    o=band(-.2,.95,1.2);o=cut(o,[band(.18,2.0,.88)])
    out=hull(Y(TIP-6,TIP+4,AX-.45,AZ,.98,28),M.cube((.1,10,2.3)).translate((AX+3,TIP-6,AZ-1.15)),M.cube((.1,10,2.8)).translate((AX+13,TIP-6,AZ-1.4)))
    o=M.batch_boolean([o,out],csg.m.OpType.Intersect)
    cup=rev([(.3,-.12),(.62,-.12),(.74,-.02),(.74,.3),(.3,.3)],(AX,TIP,AZ),Yv,26)                                # raised ring round the seat of the push rod
    seat=rev([(0,0.0),(.4,0.0),(.4,.45),(0,.45)],(AX,TIP,AZ),Yv,20)
    o=cut(o,[M.cube((40,4,20)).translate((AX-20,55.7,AZ-10))])                                                  # clear of the firewall
    return [paint(bt,'rubber'),paint(union([cut(o,[Y(TIP-1,TIP+.02,AX,AZ,.32,18),M.cube((4,4,8)).translate((AX-3.5,TIP+.41,AZ-4))]),cup,seat]),'steel')]
add(G_,cylinder()+boot(),'castdk',36,.028)
add(G_+'_bolts',[union([bolt((b[0],YE,b[2]),-Yv,.69,mat='zinc'),thread((b[0],YE-.05,b[2]),b+Yv*2.0,.4,.4,'steel',8)]) for b in B],'zinc')
add('clutch_release_lugs',lugs(),HM,40,.06)
add('clutch_release_fork',fork(),'steel',36,.01)
finish()
