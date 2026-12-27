import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('charge_air_cooler')
CY=float(at('charge_air_cooler.air_hose_6')[1])                 # middle plane of core and necks
JT=m.JoinType.Round;R=lambda a:np.array(a,float)
def box(a,b):
    a,b=R(a),R(b);lo,hi=np.minimum(a,b),np.maximum(a,b);return M.cube(tuple(hi-lo)).translate(tuple(lo))
def fil(ps,r,n=5):
    """path with round bends"""
    ps=[R(p) for p in ps];o=[ps[0]]
    for a,b,c in zip(ps,ps[1:],ps[2:]):
        u=(a-b)/np.linalg.norm(a-b);v=(c-b)/np.linalg.norm(c-b);h=math.acos(np.clip(u@v,-1,1))/2;d=r/math.tan(h);w=(u+v)/np.linalg.norm(u+v);k=b+w*r/math.sin(h);s=b+u*d-k;e=b+v*d-k;f=math.pi-2*h
        o+=[k+(math.sin((1-i/n)*f)*s+math.sin(i/n*f)*e)/math.sin(f) for i in range(n+1)]
    return o+[ps[-1]]
def sheet(ps,t,x0,x1,r=.3,n=5):
    """bent sheet: middle line in (y,z), thickness t, square ends, from x0 to x1"""
    p=np.array(fil(ps,r,n));T=np.gradient(p,axis=0);T[0]=p[1]-p[0];T[-1]=p[-1]-p[-2];T/=np.linalg.norm(T,axis=1)[:,None];N=np.c_[-T[:,1],T[:,0]]*t/2
    return prism(np.r_[p+N,(p-N)[::-1]],x1-x0,(x0,0,0),(1,0,0),(0,1,0))
def xz(pts,y0,y1,bev=0):
    """outline in (x,z), extruded from y0 to y1"""
    return prism([(a,-b) for a,b in pts],y1-y0,(0,y0,0),(0,1,0),(1,0,0),bev)
def rnd(pts,r,n=20):return cs(pts).offset(-r,JT,2,n).offset(r,JT,2,n).to_polygons()[0]
def rect(cz,hy,hz,r,n=4):
    """rounded rectangle in (y,z)"""
    o=[]
    for k,(sy,sz) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        for i in range(n+1):a=math.pi/2*(k+i/n);o.append((CY+sy*(hy-r)+r*math.cos(a),cz+sz*(hz-r)+r*math.sin(a)))
    return o
def yz(pts,x0,x1,bev=0):return prism(pts,x1-x0,(x0,0,0),(1,0,0),(0,1,0),bev)

# ---------------- core: extruded tubes, folded fins, side plates
HX=8.0;TOP=-34.0;BOT=-54.0;MZ=(TOP+BOT)/2;HY=3.1;NF=14;TT=.42;PL=.32
x0,x1=-HX+.3,HX-.3;P=(TOP-BOT-2*PL-(NF-1)*TT)/NF
core=[]
def tube_bar(z):                                                # flat tube with a round nose front and rear
    h=TT/2
    return paint(yz([(CY-HY+h*.8*(1-math.cos(a)),z+h*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,4)]+[(CY+HY,z+h),(CY+HY,z-h)],x0,x1),'alu')
def fin(z0,z1,k=24,t=.06):                                     # one folded strip: a wave seen from the front, open down to the slab behind it
    L=x1-x0;p=L/k;w=[]
    for i in range(k):
        a=x0+i*p;w+=[(a,z0),(a+.5*p,z1)]
    w+=[(x1,z0)];w=np.array(w);h=t*math.hypot(1,2*(z1-z0)/p);k_=(z1-z0-h)/(z1-z0);w[:,1]=z0+(w[:,1]-z0)*k_;up=w+(0,h)
    return paint(xz(np.r_[w,up[::-1]],CY-HY+.1,CY-HY+1.25),'alu')
z=TOP-PL
for i in range(NF):
    core.append(fin(z-P+.004,z-.004));core.append(paint(box((x0,CY-HY+1.15,z+.02),(x1,CY+HY-.08,z-P-.02)),'fins'));z-=P
    if i<NF-1:core.append(tube_bar(z-TT/2));z-=TT
for s,zz in((1,TOP),(-1,BOT)):                                  # side plates with the bead drawn along the front edge
    g=yz([(CY-HY-.08,zz),(CY-HY-.08,zz-s*(PL+.12)),(CY-HY+.1,zz-s*(PL+.12)),(CY-HY+.1,zz-s*PL),(CY+HY,zz-s*PL),(CY+HY,zz)],x0,x1)
    sl=lambda y,r:hull(ball((-HX+1.1,y,zz+s*.02),r,8),ball((HX-1.1,y,zz+s*.02),r,8))
    core.append(paint(union([cut(g,[sl(CY-HY+.55,.17)]),sl(CY+.9,.14)]),'alu'))

# ---------------- end tanks: cast, drafted, header plate, weld seam, neck
def tank(s,j,pts,ribs):
    N=at(j);n=axis(j);nz=float(N[2]);out=rnd([(s*a,b) for a,b in pts],.95);hyx=lambda q:3.0-.085*(np.abs(q[:,0])-HX)
    pr=f_prism([(a,-b) for a,b in out],8,(0,CY-4,0),(0,1,0),(1,0,0))
    def body(q):a=pr(q);b=np.abs(q[:,1]-CY)-hyx(q);h=np.maximum(1.7-np.abs(a-b),0)/1.7;return np.maximum(a,b)+h*h*1.7*.25
    it=[(body,0),(f_chain([(s*10.5,CY,nz),(s*17.5,CY,nz)],[2.75,2.42]),1.5)]
    for a,b in ribs:                                            # cast ribs on the front face, from the flange towards the neck
        for f in(-1,):it.append((f_chain([(s*x_,CY+f*(3.0-.085*(x_-HX)+.02),z_) for x_,z_ in(a,b)],[.2,.17]),.35))
    g=field(it,(min(s*8.3,s*16.2),CY-4,BOT-.6),(max(s*8.3,s*16.2),CY+4,TOP+.6),.17,.04)
    e=N+n*2.35;q=lambda t:N+n*t
    L=float(abs(e[0])-15.6);neck=rev([(0,0),(2.5,0),(2.5,L-.62),(2.58,L-.42),(2.58,L-.22),(2.46,L),(0,L)],e-n*L,n,40)
    collar=rev([(0,-.2),(2.6,-.2),(2.6,.1),(2.5,.2),(0,.2)],e-n*(L-.2),n,40)
    seam=xz(cs(out).offset(.07,JT,2,16).to_polygons()[0],CY-.11,CY+.11)          # parting line of the casting
    seam=seam^box((s*8.4,CY-1,-60),(s*20,CY+1,-20))
    fl=[yz(rect(MZ,3.5,(TOP-BOT)/2+.42,.8),min(s*7.6,s*8.08),max(s*7.6,s*8.08),.07),yz(rect(MZ,3.38,(TOP-BOT)/2+.3,.75),min(s*8.02,s*8.55),max(s*8.02,s*8.55),.09)]
    lp=[(s*8.09,a,b) for a,b in rect(MZ,3.42,(TOP-BOT)/2+.34,.76)];lp+=lp[:2]
    wd=paint(pipe(lp,.1,5,raw=True),'weld')
    body_=paint(cut(union([g,neck,collar,seam,fl[1]]),[rod(q(-7),q(3),2.12,40),rod(q(1.95),q(2.4),2.12,40,2.3)]),'cast')
    return [body_,paint(fl[0],'alu'),wd]
TL=[(6.0,TOP-.35),(10.4,TOP-.35),(11.9,TOP-1.8),(13.7,-42.6),(14.6,-45),(14.6,-49.6),(13.0,-52.2),(11.0,BOT+.35),(6.0,BOT+.35)]
TR=[(6.0,TOP-.35),(11.6,TOP-.35),(13.6,TOP-2.6),(14.5,-39.4),(14.5,-44.8),(13.4,-49.6),(11.0,BOT+.35),(6.0,BOT+.35)]
tl=tank(1,'charge_air_cooler.air_hose_6',TL,[((8.5,-37.2),(13.0,-44.6)),((8.5,-41.6),(13.0,-45.8)),((8.5,-46.6),(13.0,-47.0)),((8.5,-51.4),(13.0,-48.3))])
tr=tank(-1,'charge_air_cooler.air_hose_7',TR,[((8.5,-37.0),(13.0,-40.6)),((8.5,-41.8),(13.0,-41.9)),((8.5,-46.6),(13.0,-43.2)),((8.5,-51.2),(13.0,-44.4))])

# ---------------- upper brackets: pressed plate on header and tank, flange up against the cross member, one hole
T=.25;SH=.3
def upper(j,s,tk):
    J=at(j);x,y,z=J;yf=y-1.05                                   # yf = middle of the upright plate
    pl=sheet([(yf,TOP-1.3),(yf,z-T/2),(y+.85,z-T/2)],T,min(x-s*1.5,x+s*4),max(x-s*1.5,x+s*4),.32)
    o=[(x-s*1.15,z+1),(x+s*1.15,z+1),(x+s*1.15,z-1.2),(x+s*2.35,TOP-.2),(x+s*2.35,TOP-1.2),(x-s*.45,TOP-1.2),(x-s*.45,TOP+.4),(x-s*1.15,z-1.2)]
    g=pl^xz(rnd(o,.3,16),y-5,y+5)
    r=lambda a,b:hull(box((a[0]-.11,yf,a[1]-.05),(a[0]+.11,yf+.75,a[1]+.05)),box((b[0]-.11,yf,b[1]-.05),(b[0]+.11,yf+.75,b[1]+.05)))
    lips=[r((x-s*1.04,z-.45),(x-s*1.04,z-1.3)),r((x-s*1.04,z-1.3),(x-s*.36,TOP+.3)),r((x+s*1.04,z-.45),(x+s*1.04,z-1.3)),r((x+s*1.04,z-1.3),(x+s*2.21,TOP-.2))]
    hole=Y(y-3,y,x+s*.75,TOP+2.6,.55,20)
    b=paint(cut(union([g]+lips),[Z(z-1,z+1,x,y,SH+.03,20),hole]),'alu')
    q=[(x-s*.3,yf-T/2-.02,TOP+.45),(x+s*.1,yf-T/2-.02,TOP+.44)]
    wd=paint(pipe(q,.11,6,2),'weld');tz=lambda a:(tk^Z(-60,-20,a,yf-T/2-.02,.03,6)).bounding_box()[5]
    wd2=paint(pipe([(a,yf-T/2-.02,tz(a)) for a in(x+s*.7,x+s*1.5,x+s*2.3)],.13,5,2),'weld')
    return [b,wd,wd2]
br=upper('body.charge_air_cooler.2',1,union(tl))+upper('body.charge_air_cooler.1',-1,union(tr))

# ---------------- lower lug over the neck, clamped to the stud of the stay
S=at('charge_air_cooler_stay.charge_air_cooler');sx,sy,sz=S
lug=prism([(12.0,sy+.1),(12.9,sy+.1),(sx-.5,sy-.95),(sx,sy-.95)]+[(sx+.95*math.sin(a),sy-.95*math.cos(a)) for a in np.linspace(0,math.pi,12)][1:]+[(sx-.5,sy+.95),(12.9,sy+1.9),(12.0,sy+1.9)],T,(0,0,sz-T),(0,0,1),(1,0,0),.03)
gus=xz([(12.2,sz-.1),(sx-1.0,sz-.1),(13.4,sz-2.2),(12.2,sz-2.2)],sy+.7,sy+.95)
lug=paint(cut(union([lug,gus]),[Z(sz-1,sz+1,sx,sy,SH+.03,20)]),'alu')
for n_,c_ in(('core',core),('tank',tl),('tank',tr),('bracket',br)):print(n_,union(c_).simplify(.006).num_tri())
cooler=add('charge_air_cooler',core+tl+tr+br+[lug],'alu',tol=.006)

# ---------------- two flange bolts M6
def bolt6(j):
    p=at(j);u=axis(j);return [bolt(p+u*T,u,.58),paint(rod(p+u*(T+.1),p-u*.1,SH-.01,14),'zinc'),paint(rod(p-u*.05,p-u*1.2,SH,12),'zinc')]
b=[union(bolt6(f'charge_air_cooler.bolts.{k}')) for k in(1,2)];add('charge_air_cooler_bolts',b,'zinc')

# ---------------- stay: beaded strap welded under the cross member, stud pointing down
B=at('body.charge_air_cooler_stay');bx,by,bz=B;w=.9;yb=by+1.05
st=sheet([(by-.95,bz-T/2),(yb,bz-T/2),(yb,sz+T/2),(sy-.95,sz+T/2)],T,bx-w,bx+w,.32)
rd=lambda d,r:hull(ball((bx,yb-T/2+d,bz-1.8),r,16),ball((bx,yb-T/2+d,sz+1.8),r,16))
sw=[paint(pipe([(bx+k*w,by-.8,bz-.09),(bx+k*w,by,bz-.09),(bx+k*w,by+.55,bz-.09)],.09,6,2),'weld') for k in(-1,1)]
stay=union([st,rd(.12,.36)])-rd(-.18,.42)
stud=union([paint(rod(S+R((0,0,.1)),S-R((0,0,.98)),SH,12),'zinc'),thread(S-R((0,0,.95)),S-R((0,0,1.5)),SH,mat='zinc',n=12)])
hd=paint(rod(S+R((0,0,T-.05)),S+R((0,0,T+.12)),.5,20,.42),'zinc')
add('charge_air_cooler_stay',[paint(stay,'metalblk'),stud,hd]+sw,'metalblk')

# ---------------- flange nut M6, tightened from below
p=at('charge_air_cooler_stay.nut');u=axis('charge_air_cooler_stay.nut');q=lambda h:p+u*h;r=.58
g=union([rod(q(0),q(.14),r*1.36,24),rod(q(.12),q(.24),r*1.28,24,r*1.0),rod(q(.12),q(.66),r,6),rod(q(.66),q(.74),r,6,r*.82)])-rod(q(-.1),q(1),SH-.02,14)-rod(q(.68),q(.8),SH-.02,14,SH+.1)
add('charge_air_cooler_nut',g,'zinc')
finish()
