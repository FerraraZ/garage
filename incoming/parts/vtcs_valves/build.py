import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('vtcs_valves')
A=lambda *p:np.array(p,float);Zu=A(0,0,1.);Xl=A(-1.,0,0);Fr=A(0,-1.,0);unit=lambda v:np.array(v,float)/np.linalg.norm(v)
P,K,Z_='plastic','metalblk','zinc'
def rr(a0,a1,b0,b1,r,n=3):
    o=[]
    for cx,cy,t in((a1-r,b0+r,-90),(a1-r,b1-r,0),(a0+r,b1-r,90),(a0+r,b0+r,180)):
        o+=[(cx+r*math.cos(math.radians(t+90*k/n)),cy+r*math.sin(math.radians(t+90*k/n))) for k in range(n+1)]
    return o
def box(p,ax,up,l,h,w,r=.1,bev=0):return prism(rr(-h/2,h/2,-w/2,w/2,r),l,p,ax,up,bev)
def ycut(q,y0,y1):                                                              # outline (z,x) extruded along y
    c=m.CrossSection([[(float(a),float(b)) for a,b in q]]);q=q if c.area()>0 else q[::-1]
    return prism([(a,b) for a,b in q],y1-y0,(0,y0,0),(0,1,0),(0,0,1))            # across = y x z = x
def xcut(q,x0,x1):                                                              # outline (y,z) extruded along x
    c=m.CrossSection([[(float(a),float(b)) for a,b in q]]);q=q if c.area()>0 else q[::-1]
    return prism([(a,b) for a,b in q],x1-x0,(x0,0,0),(1,0,0),(0,1,0))
def soft(q,r=.2,ri=.25):                                                       # outline with rounded corners
    c=m.CrossSection([[(float(a),float(b)) for a,b in q]]);c=m.CrossSection([[(float(a),float(b)) for a,b in q][::-1]]) if c.area()<=0 else c
    J=m.JoinType.Round;return [tuple(k) for k in c.offset(-r,J,2,20).offset(r+ri,J,2,20).offset(-ri,J,2,20).to_polygons()[0]]
def port(p,d,back,r=.195,rb=.36):
    return [rod(p-d*back,p-d*.1,rb,14,rb*.94),rev([(0,-.12),(r+.05,-.12),(r,.02),(r,.4),(r+.02,.46),(r-.01,.62),(r-.01,.84),(r+.02,.9),(r-.06,1.06),(0,1.06)],p,d,12)]
def bored(g,p,d,r=.1):return union([cut(g,[rod(p+d*.4,p+d*1.4,r,10)]),paint(rod(p+d*.38,p+d*.44,r+.015,10),'bore')])
T=.16
# ================================================= solenoid valve
F=at('manifold.vtcs_valve');h1,e1=at('vtcs_valves.vtcs_control_hose.2'),axis('vtcs_valves.vtcs_control_hose.2');h2,e2=at('vtcs_valves.vtcs_supply_hose'),axis('vtcs_valves.vtcs_supply_hose')
B1=at('vtcs_valves.bolts.1');R=.84
C=A(h1[0]-.55,h1[1]+.05,h1[2]-1.12)                                              # top of the coil on its axis
L=2.7;c=lambda s:C-Zu*s
pr=[(0,0),(R-.12,0),(R-.03,.04),(R,.12),(R,.26),(R-.05,.31),(R-.05,L-.31),(R,L-.26),(R,L-.12),(R-.03,L-.04),(R-.12,L),(0,L)]
g=[paint(rev(pr,C,-Zu,30),'bodydk')]
# valve head over the coil
x0,x1=h2[0]-.55,h1[0]+.55;y0,y1=C[1]-.62,h2[1]+.6;xm,ym=(x0+x1)/2,(y0+y1)/2
hd=[box(A(xm,ym,C[2]+.0),Zu,(1,0,0),.78,x1-x0,y1-y0,.3,.06),rev([(0,-.12),(R-.03,-.12),(R-.03,.1),(0,.1)],C,Zu,32)]
hd+=[box(A(xm,ym,C[2]+.2),Zu,(1,0,0),.13,x1-x0+.14,y1-y0+.14,.36)]                                   # welded seam of cover and body
for s in(-1,1):hd+=[box(c(.42)+Xl*s*(R-.02),Zu,(1,0,0),.75,.14,.5,.04),box(c(.42)+Xl*s*(R+.03),Zu,(1,0,0),.14,.2,.5,.04)]   # snap legs
hd+=[box(A(xm,ym+f,C[2]+.72),Zu,(1,0,0),.14,.62,.09,.03) for f in(-.55,.55)]
hd+=port(h1,e1,.55)+port(h2,e2,.55)
g.append(bored(bored(paint(union(hd),P),h1,e1),h2,e2))
# terminal housing at the foot of the coil, open to the side
zc=c(L-.72)[2];o=A(C[0]-R+.25,C[1],zc);H_,W_=1.0,1.35;w=.12;xo=1.75
hs=union([box(o,Xl,Zu,.6,.95,1.15,.15),box(o+Xl*.5,Xl,Zu,xo-.5,H_+2*w,W_+2*w,.18),box(o+Xl*.5,Xl,Zu,.1,H_+2*w+.1,W_+2*w+.1,.2),box(o+Xl*1.25,Xl,Zu,.1,H_+2*w+.08,W_+2*w+.08,.2),
    hull(box(o+Xl*1.42+Zu*(H_/2+w),Xl,Zu,.05,.2,.4,.04),box(o+Xl*1.66+Zu*(H_/2+w),Xl,Zu,.03,.06,.4,.02)),rev([(0,-.08),(R-.12,-.08),(R-.03,.0),(R-.03,.14),(0,.14)],c(L),Zu,32)])
hs=paint(cut(hs,[box(o+Xl*.75,Xl,Zu,2,H_,W_,.09)]),P)
g+=[hs,paint(box(o+Xl*.72,Xl,Zu,.05,H_+.05,W_+.05,.09),'bore')]+[paint(box(o+Xl*.72+A(0,y,0),Xl,Zu,.75,.2,.07,.02),'brass') for y in(-.3,.3)]
# stamped angle: tab flat on the flange of the manifold, bend, plate beside the coil
yb=C[1]-R+.05;zt,zb=F[2]+.86,F[2]-.62;r=.1                                          # plate face against the coil, top and foot of the tab
ye=B1[1]+.82
def angle(yi,xe):
    """sheet in plan (x,y): tab on x=F, inner corner rounded, plate out to xe"""
    xi=F[0]-T;ts=np.linspace(0,math.pi/2,6);ou=[(F[0],ye)]+[(F[0]-(r+T)*(1-math.cos(t)),yi-T+(r+T)*(1-math.sin(t))) for t in ts]+[(xe,yi-T)]
    inn=[(xe,yi)]+[(xi-r*(1-math.sin(t)),yi+r*(1-math.cos(t))) for t in ts]+[(xi,ye)]
    return ou+inn
an=angle(yb,C[0]-.95);an=prism(an if m.CrossSection([an]).area()>0 else an[::-1],zt-zb,(0,0,zb),(0,0,1),(1,0,0))
tab=soft([(F[1]-3,zb),(ye,zb),(ye,B1[2]+.75),(B1[1]-1.1,zt),(F[1]-3,zt)],.3,.3)
an=an^xcut(tab,F[0]-9,F[0]+1)
an=an^ycut(soft([(zb,F[0]+1),(zb,C[0]-.9),(zt,C[0]-.9),(zt,F[0]+1)],.25,.25),yb-1,ye+1)
an=cut(an,[rod(B1-A(1,0,0),B1+A(1,0,0),.33,20)])          # bolt hole
g.append(paint(an,K))
valve=union(g)
# ================================================= actuator: vacuum can on its bracket, rod, lever on the end of the shutter shaft
J=at('manifold.vtcs_actuator');B2=at('vtcs_valves.bolts.2');h3,e3=at('vtcs_valves.vtcs_control_hose.1'),axis('vtcs_valves.vtcs_control_hose.1');SH=at('manifold.vtcs_shaft')
R2=1.78;ya=SH[1]-1.45;za=SH[2]-2.0;xb,xr=J[0]-.55,J[0]-3.25                                 # axis of the can (along x), its two ends
can=[(0,0),(.95,0),(1.05,.05),(1.12,.16),(1.35,.22),(1.5,.34),(1.56,.5),(1.6,1.2),(1.68,1.3),(R2,1.33),(R2+.03,1.4),(R2+.03,1.56),(R2-.02,1.63),(1.68,1.65),(1.6,1.75),(1.52,2.25),(1.4,2.42),(1.2,2.5),(.6,2.5),(.6,2.62),(.42,2.7),(0,2.7)]
q=lambda s,y=0,z=0:A(xb-s,ya+y,za+z)
a=[paint(rev(can,q(0),Xl,34),Z_)]
for k in range(6):                                                                       # crimped lugs of the rim
    t=math.radians(30+60*k);n=A(0,math.cos(t),math.sin(t));a.append(paint(box(q(1.24)+n*(R2-.02),Xl,n,.46,.14,.5,.04),Z_))
# vacuum pipe: out of the closed half, round to the hose
p0=q(.75,-1.1,.0);a.append(paint(pipe([p0,q(.75,-1.9,-.02),q(.95,-2.6,0),A((q(.95)[0]+h3[0])/2-.1,h3[1]-.62,za+.12),h3-e3*1.35,h3-e3*.6,h3],.17,10,4),Z_))
a.append(paint(rod(q(.75,-1.35),q(.75,-1.72),.32,16,.27),Z_))
a.append(bored(paint(port(h3,e3,.3,.195,.24)[1],Z_),h3,e3))
# rod with eye, lever, pin with E-ring
yl=ya+.2;xe=SH[0]
a.append(paint(union([rod(q(2.6),A(xe+.62,ya,za),.17,14),rod(q(2.6),q(2.95),.3,16,.2),hull(rod(A(xe+.75,ya,za),A(xe+.6,ya,za),.17,14),box(A(xe+.3,ya,za),Xl,Zu,.04,.5,.2,.05)),rod((xe,ya-.1,za),(xe,ya+.1,za),.42,20),box(A(xe+.34,ya,za),Xl,Zu,.3,.5,.2,.05)]),'steel'))
lv=disc_outline([(za,xe,.42),(SH[2],xe,.62)],28);lv=ycut(lv,yl-.1,yl+.1)
stop=ycut(soft([(SH[2]-.3,xe+.3),(SH[2]-.35,xe+1.0),(SH[2]+.2,xe+1.05),(SH[2]+.3,xe+.3)],.08,.02),yl-.1,yl+.1)
lv=union([lv,stop,box(A(xe+.95,yl-.1,SH[2]-.07),A(0,1,0),Zu,.55,.5,.18,.05)])
a.append(paint(lv,Z_))
a.append(paint(union([rod((xe,ya-.34,za),(xe,yl+.24,za),.17,16),rod((xe,ya-.3,za),(xe,ya-.23,za),.3,16),rod((xe,ya-.1,za),(xe,ya-.18,za),.24,14),rod((xe,yl+.05,za),(xe,yl+.22,za),.27,16)]),'steel'))
sh=[rod((xe,yl-.28,SH[2]),(xe,SH[1]+.6,SH[2]),.3,24),rod((xe,yl-.1,SH[2]),(xe,yl-.24,SH[2]),.44,6)]
sp=[pipe([A(xe+.47*math.cos(t),yl+.24+.075*t/math.pi,SH[2]+.47*math.sin(t)) for t in np.linspace(-math.pi/2,4.5*math.pi,26)],.055,5,1,raw=True),rod((xe+.47*0,yl+.24-.02,SH[2]-.47),(xe+.52,yl+.1,SH[2]-.62),.055,6)]
hub=rod((xe,yl+.05,SH[2]),(xe,yl+.85,SH[2]),.43,24)                                          # hub the spring sits on
col=rod((xe,SH[1]-.32,SH[2]),(xe,SH[1]+.6,SH[2]),.46,24)                                        # bush in the wall of the runner
import scene
mf=scene.lib_(scene.W+'base/live.blend',{'intake_manifold'})['intake_manifold']
from mathutils.bvhtree import BVHTree
mf.data.calc_loop_triangles();bv=BVHTree.FromPolygons([k.co[:] for k in mf.data.vertices],[k.vertices[:] for k in mf.data.loop_triangles])
wall=[bv.ray_cast((xe+i*.16,SH[1]-1.5,SH[2]+k*.16),(0,1,0),4)[0] for i in range(-4,5) for k in range(-4,5)]        # surface of the runner under the bush (bulges outwards)
mf=M.hull_points(np.array([w[:] for w in wall]+[(w[0],w[1]+2,w[2]) for w in wall],float))
sx=union([paint(union(sh),'steel'),paint(union(sp),'steel'),paint(hub,Z_),paint(col,'steel')]);sx=max(cut(sx,[mf]).decompose(),key=lambda s:s.volume())
a.append(sx)
# bracket: foot on the front edge of the flange, down in front of the runner, turned edge, bent round to the rod end of the can
yf=J[1];xp=q(2.5)[0]                                                                       # back of the sheet; face of the plate against the can
v=soft([(J[2]+.92,J[0]+.62),(J[2]+.92,J[0]-.7),(J[2]-.7,J[0]-.78),(za+2.75,xp-T),(za+.9,xp-T),(za+.9,xp+.55),(J[2]-1.9,J[0]+.62)],.3,.35)
sheet=ycut(v,yf-T,yf)
# the bend: quarter round edge at the outside, then the plate square to the rod
rc=.26;corner=A(xp-T,yf-T,0)
hz=(za-1.55,za+2.45)
# outline (x,y) of the bent strip
ts=np.linspace(0,math.pi/2,6)
ou=[(xp+.9,yf-T)]+[(xp-T+(rc+T)*(1-math.sin(t)),yf-T+(rc+T)*(1-math.cos(t))) for t in ts]+[(xp-T,ya+1.35)]
inn=[(xp,ya+1.35)]+[(xp+rc*(1-math.cos(t)),yf+rc*(1-math.sin(t))) for t in ts]+[(xp+.9,yf)]
bend=ou+inn;bend=prism(bend if m.CrossSection([bend]).area()>0 else bend[::-1],hz[1]-hz[0],(0,0,hz[0]),(0,0,1),(1,0,0))
pl=soft([(yf-T-1,za-1.0),(ya-.7,za-1.35),(ya+.7,za-1.35),(ya+1.3,za-.7),(ya+1.3,za+.75),(ya+.75,za+1.3),(yf+.35,za+2.4),(yf-T-1,za+2.4)],.3,.3)
bend=bend^xcut(pl,xp-1,xp+.6)
sheet=cut(sheet,[A_ for A_ in(M.cube((3,2,12)).translate((xp-3+.3,yf-1,za-6)),)])
low=ycut(soft([(za+.9,xp+.2),(za+2.9,xp+.2),(za+2.9,xp+1.2),(za+.9,xp+.9)],.02,.02),yf-T,yf)
br=[sheet,bend]
# turned edge on the engine side and a pressed bead down the middle
b0,b1=A(J[0]-.05,yf-T,J[2]-1.05),A(xp+.9,yf-T,za+1.9)
br.append(hull(ball(b0,.2,8),ball(b1,.2,8))^M.cube((9,.35,14)).translate((J[0]-8,yf-T-.1,J[2]-10)))
br=cut(union(br),[rod(B2-A(0,1,0),B2+A(0,1,0),.33,20),rod(q(2.45),q(3.2),.42,20)])
a.append(paint(br,K))
for y,z in((-.15,-1.05),(-.15,1.05),(.95,-.5),(.95,.5)):a.append(paint(rev([(0,-.05),(.21,-.05),(.18,.07),(.1,.12),(0,.12)],A(xp-T,ya+y,za+z),Xl,8),Z_))      # rivets
act=union(a)
print('triangles pieces',[[(k.num_tri(),[round(x,1) for x in k.bounding_box()]) for k in h.decompose()] for h in(valve,act)])
add('vtcs_valves',[valve,act],P)
s=[]
for b,d in((B1,Xl),(B2,Fr)):
    p=b+d*T;s+=[bolt(p,d,.5,washer=1.34),paint(rod(p+d*.02,b-d*.6,.29,14),'steel'),paint(rod(b-d*.59,b-d*.72,.29,14,.21),'steel')]
add('vtcs_valves_bolts',s,'zinc')
finish()
