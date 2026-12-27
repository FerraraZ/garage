import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('power_steering_reservoir')
R='power_steering_reservoir';A3=lambda *a:np.array(a,float)
p0=at('body.'+R);n=axis('body.'+R);yv=A3(0,1,0);dn=np.cross(n,yv)          # foot plane on the frame rail; n points at the engine, dn down along the rail
F=lambda y,d=0,h=0:p0+yv*y+dn*d+n*h                                         # y along the rail, d down, h off the rail
iS=R+'.ps_suction_hose';iR='ps_reservoir_return_hose_fittings.hose'
cx,cy=39.7,-11.9;up=(0,0,1);DZ=6.5                                          # DZ: how much higher than the first version, clear of the frame rail
zr=-24.6+DZ                                                                   # root of the neck
zc=-21.9+DZ                                                                    # underside of the cap disc
arc=lambda c,r,a0,a1,k:[(c[0]+r*math.cos(math.radians(a0+(a1-a0)*i/k)),c[1]+r*math.sin(math.radians(a0+(a1-a0)*i/k))) for i in range(k+1)]
# ------------------------------------------------ bottle
z0=-33.25+DZ;zs=-26.75+DZ;rt=4.38;rb=4.22
dome=[(1.75+(rt-1.75)*math.cos(t)**.92,zs+(zr-.1-zs)*math.sin(t)) for t in np.linspace(0,math.pi/2*.97,9)]
wall=[(0,z0+.25),(rb-1.0,z0+.25),(rb-.85,z0)]+arc((rb-.5,z0+.5),.5,-90,0,4)+dome
bottle=rev(wall+[(1.5,zr-.02),(0,zr-.02)],(cx,cy,0),up,48)
# parting line of the blow mold: fine ridge in the plane across the engine bay axis, over wall and shoulder
o=.045;seam=rev([(0,z0+.4)]+[(rb+o,z0+.4)]+[(r+o,z+o*.6) for r,z in dome]+[(0,zr)],(cx,cy,0),up,48)^M.cube((.09,20,20),True).translate((cx,cy,-29+DZ))
neck=rev([(0,zr-.4),(1.86,zr-.4),(1.82,zr),(1.68,zr+.02),(1.66,zr+.2),(1.46,zr+.27),(1.4,zr+.4),(1.38,zc-.8),(1.58,zc-.66),(1.6,zc-.2),(1.5,zc-.12),(1.2,zc-.12),(1.2,zc+.1),(0,zc+.1)],(cx,cy,0),up,30)
# ------------------------------------------------ foot: pad flat on the step beside the rail, stiffened plate, ribbed arm over the rail to the bottle
hb=(at('body.'+R+'_bolts.2')-at('body.'+R+'_bolts.1'))[1]/2                 # half the distance of the two bolts
slot=lambda a,r:disc_outline([(-a,0,r),(a,0,r)],18)
pad=prism(slot(hb,.55),.4,F(0),n,yv)
plate=prism(slot(hb,.8),.42,F(0,0,.14),n,yv,.05)
boss=[rev([(0,.1),(.83,.1),(.8,.9),(.75,.96),(0,.96)],F(s*hb),n,24) for s in(-1,1)]
xf=p0[0]-.35;xb=cx+2.7;zw=p0[2]+.1;K=9
def flank(ya,yb,sag):                                                       # way of a rib from the plate to the bottle, seen from above
    return [(xf+(xb-xf)*t,ya+(yb-ya)*t*t*(3-2*t)+sag*math.sin(math.pi*t)) for t in np.linspace(0,1,K)]
top=lambda t:p0[2]+.66+2.7*t**2.1                                           # upper edge of the ribs, climbs to the bottle
def rib(way,lo,w):
    r=[]
    for k,(x,y) in enumerate(way):
        a,b=way[max(k-1,0)],way[min(k+1,K-1)];q=np.array([-(b[1]-a[1]),b[0]-a[0]]);q/=np.linalg.norm(q);u=q*w/2;t=k/(K-1);l=min(lo+.5*t*t,zw)                  # lower edge ends above the rounded foot of the bottle
        r.append([(x-u[0],y-u[1],l),(x+u[0],y+u[1],l),(x+u[0],y+u[1],top(t)),(x-u[0],y-u[1],top(t))])
    return loft(r)
W1=flank(p0[1]-3.55,cy-2.95,.25);W2=flank(p0[1]+3.55,cy+2.95,-.25);W3=flank(p0[1]-.35,cy+.05,0)
webs=[M.extrude(cs(W1+W2[::-1]),.3).translate((0,0,zw-.15))]+[rib(w,lo,t) for w,lo,t in((W1,zw-.62,.28),(W2,zw-.62,.28),(W3,zw-.05,.22))]
webs+=[pipe([(x,y,top(k/(K-1))) for k,(x,y) in enumerate(w)],.2,8,raw=True) for w in(W1,W2)]          # rounded rim
core=prism([(-3.7,-.5),(3.7,-.5),(3.7,.5),(-3.7,.5)],.4,F(0,0,.2),n,yv)
# ------------------------------------------------ sockets with the two pipe stubs
def socket(p,d,s0,s1,r,ro,flare):
    """boss round a pipe stub of radius r that starts s0 before the mouth p of its hose; the boss ends s1 before it"""
    q=lambda s:p+d*s
    b=rev([(0,s0-1.5),(ro+flare,s0-1.5),(ro+.05,s0+.35),(ro,s1-.3),(ro+.09,s1-.26),(ro+.09,s1-.06),(ro+.03,s1),(0,s1)],p,d,24)
    return b,paint(rev([(0,s0-.02),(r+.012,s0-.02),(r+.012,s1-.08),(r+.09,s1+.01),(r+.09,s1+.5),(0,s1+.5)],p,d,24),'plastic')
ps,ds=at(iS),axis(iS);pr,dr=at(iR),axis(iR)
b1,c1=socket(ps,ds,-1.4,-.2,.72,1.02,.45);b2,c2=socket(pr,dr,-2.5,-.45,.545,.84,.12)
# ------------------------------------------------ dipstick cap
rc=2.12;c0=(cx,cy,zc)
disc=rev([(0,0),(rc-.1,0),(rc,.07),(rc,.46),(rc-.05,.5),(rc-.16,.5),(rc-.22,.4),(0,.4)],c0,up,48)
skirt=rev([(0,-.02),(0,.1),(1.72,.1),(1.72,-.02)][::-1],c0,up,32)
tab=az=lambda pts,h,z,b=0:prism(pts,h,(cx,cy,z),up,(1,0,0),b)
lug=tab([(-.52,-rc-.12),(.52,-rc-.12),(.52,-rc+.5),(-.52,-rc+.5)],.3,zc+.04,.05)
notch=tab([(-.52,-rc-.5),(.52,-rc-.5),(.52,-rc+.3),(-.52,-rc+.3)],.6,zc+.34)
zh=zc+1.9                                                                   # top of the grip
def grip(k=0):
    a,w,t=1.68-k,1.2-k,.88-k
    side=[(t+(w-t)*(1-math.cos(math.pi*abs(u)))/2,(a-.42)*u) for u in np.linspace(-1,1,9)]
    end=[(w-.03,a-.3),(w-.13,a-.19)]+[(x,a-.17*(x/w)**2) for x in np.linspace(w-.28,-(w-.28),5)]+[(-(w-.13),a-.19),(-(w-.03),a-.3)]
    half=side+end;return half+[(-x,y) for x,y in side[::-1]]+[(-x,-y) for x,y in end]
lay=lambda k,z:[(cx+x,cy+y,z) for x,y in grip(k)]
plate_=loft([lay(.07,zh-.42),lay(0,zh-.35),lay(0,zh-.08),lay(.09,zh)])
stem=[loft([[(cx+x*f,cy+y*g,z) for x,y in disc_outline([(a*.5,b*.75,.2) for a in(-1,1) for b in(-1,1)],12)] for z,f,g in((zc+.3,1.25,1.2),(zc+.5,1.05,1.05),(zc+.75,1,1),(zh-.75,1,1),(zh-.5,1.12,1.15),(zh-.3,1.3,1.35))])]
stem.append(az([(-.12,-1.38),(.12,-1.38),(.12,1.38),(-.12,1.38)],zh-.35-zc-.36,zc+.36))
let=[text(s,(cx,cy+y,zh),up,(0,1,0),.34,'plastic',.035) for s,y in(('FLUID',1.2),('ATF',-1.22))]
cap=paint(cut(union([disc,skirt]),[notch])+lug,'dome');hand=paint(union([plate_]+stem),'plastic')
# ------------------------------------------------ steel sleeves in the foot
sl=[];holes=[]
for s in(-1,1):
    holes.append(rod(F(s*hb,0,-.5),F(s*hb,0,2.5),.5,20));sl.append(paint(rod(F(s*hb),F(s*hb,0,.96),.52,20)-rod(F(s*hb,0,-1),F(s*hb,0,2),.33,16),'zinc'))
tank=union([bottle,seam,neck,pad,plate,core,b1,b2]+boss+webs)
seat=[rev([(0,.96),(.95,.96),(.95,2.2),(0,2.2)],F(s*hb),n,24) for s in(-1,1)]
tank=cut(tank,holes+[c1,c2]+seat)
add(R,[tank]+sl+[cap,hand]+let,'plastic',tol=.008)
B=[]
for s in(-1,1):
    q=F(s*hb,0,.96);B+=[bolt(q,n,.54,washer=1.3),paint(rod(q+n*.05,F(s*hb,0,-.9),.295,14),'zinc'),paint(rod(F(s*hb,0,-.85),F(s*hb,0,-1.15),.295,14,.22),'zinc')]
add(R+'_bolts',B,'zinc',tol=.008)
# ------------------------------------------------ the two hoses, finished by src/model/sys_oil_ps_ac.py
HOSE=[h+e for h in('ps_suction_hose','ps_reservoir_return_hose') for e in('','_clamps','_fittings')]
with bpy.data.libraries.load(f'/home/user/w/groups/{R}/src/work/sys_oil_ps_ac.blend') as(src_,dst):dst.objects=list(HOSE)
for o in dst.objects:
    lib.col.objects.link(o);assert o.name in HOSE,o.name
    for sl in o.material_slots:sl.material=MATS[sl.material.name.split('.')[0]]
    print(o.name,{k:o[k] for k in('sys','line','role')},sum(len(p.vertices)-2 for p in o.data.polygons),'triangles')
finish()
