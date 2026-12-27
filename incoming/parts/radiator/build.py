"""Radiator: welded aluminium top and bottom tank, core with tubes and fins, side plates, hose necks, filler neck, overflow nipple,
pads for the cooling fans; the two upper brackets with rubber insulators and their nuts; drain plug.
All places on neighbours come from the joints; the rest is drawn round them. cm, x+ driver's side, y+ rear, z+ up"""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('radiator')
A3=lambda *v:np.array(v,float)
UX,UY,UZ=A3(1,0,0),A3(0,1,0),A3(0,0,1)
box=lambda lo,hi:M.cube(tuple(float(b-a) for a,b in zip(lo,hi))).translate(tuple(float(a) for a in lo))
rrect=lambda w,h,r,n=16:disc_outline([(s*(w/2-r),t*(h/2-r),r) for s in(-1,1) for t in(-1,1)],n)
RM=[at(f'radiator_mounts.radiator.{i}') for i in(1,2)];BM=[at(f'body.radiator_mounts.{i}') for i in(1,2)]
ZT=RM[0][2];XL,XR=-37.2,33.4
def bead(ps,w=.2,h=.16,n=UZ,rip=.27,k=6,closed=False,seed=1):
    """weld seam: overlapping scales along the line ps, w half width, h height, n = out of the metal (vector or function of the point)"""
    q=[A3(*p) for p in ps];q=q+[q[0]] if closed else q
    s=np.r_[0,np.cumsum([np.linalg.norm(b-a) for a,b in zip(q,q[1:])])];N=max(2,int(s[-1]/rip));Q=np.array(q);g=np.random.default_rng(seed)
    P=lambda t:A3(*[np.interp(t,s,Q[:,i]) for i in range(3)]);R=[]
    for i in range(N):
        for f,z in((.05,.86),(.75,1.03)):
            t=(i+f)*s[-1]/N;c=P(t);d=P(min(t+.2,s[-1]))-P(max(t-.2,0));d/=np.linalg.norm(d)
            m_=n(c) if callable(n) else n;m_=m_-d*(m_@d);m_/=np.linalg.norm(m_);x=np.cross(d,m_);j=1+g.uniform(-.06,.06)
            a=np.linspace(0,2*math.pi,k,endpoint=False)+math.pi/k
            R.append([c+x*w*z*j*math.cos(b)+m_*h*z*j*math.sin(b)+d*(.09*math.sin(b)) for b in a])
    return paint(loft(R),'weld')
def seam(a,b,r=.13):return rod(a,b,r,8)
g=[];H=[]                                                                                        # solids, holes
# ---------------- top tank: folded sheet, flat top, both long edges bent down
YR,YF,ZB=-24.1,-31.2,ZT-6.4                                                                    # rear and front wall, bottom
CH=.9
def arc(c,r,a0,a1,n=4):return [(c[0]+r*math.cos(t),c[1]+r*math.sin(t)) for t in np.radians(np.linspace(a0,a1,n))]
prof=[(YF,ZB)]+[(YF,ZT-.75)]+arc((YF+.75,ZT-.75),.75,165,90,5)+arc((YR-CH-.2,ZT-.35),.35,90,45,3)+arc((YR-.35,ZT-CH-.35),.35,45,0,3)+[(YR,ZB)]
yz=lambda pts,x0,x1:prism([(z,-y) for y,z in pts],x1-x0,A3(x0,0,0),UX,UZ)                         # outline (y, z) drawn along x
yz=lambda pts,x0,x1:M.extrude(cs(pts),x1-x0).transform(np.c_[UY,UZ,UX,A3(x0,0,0)])
g.append(yz(prof,XL+.12,XR-.12))
for x0,x1 in((XL,XL+.35),(XR-.35,XR)):                                                          # end plates, let in a little below the skin
    c=cs(prof).offset(-.14,m.JoinType.Round,2,8);g.append(c.extrude(x1-x0).transform(np.c_[UY,UZ,UX,A3(x0,0,0)]))
edge=lambda x,o=.02:[(x,y,z) for y,z in cs(prof).offset(-o,m.JoinType.Round,2,8).to_polygons()[0]]
for x in(XL+.1,XR-.1):
    e=[(x,YF,ZT-3)]+[(x,y,z) for y,z in prof[1:-1]]+[(x,YR,ZT-3)];g.append(bead(e,.14,.1,lambda c:c-A3(c[0],-27.6,ZT-4),.4,seed=5))
# fold behind the top: a step down to a sloping strip, left open round the upper hose
LG=[(YR-.7,ZT-1.75),(YR-.7,ZT-.42),(YR+.62,ZT-.85),(YR+.74,ZT-.93),(YR+.76,ZT-1.05),(YR+.7,ZT-1.17),(YR-.06,ZT-1.75)]
hx=at('radiator.upper_radiator_hose')[0]
for x0,x1 in((XL+.14,hx-2.75),(hx+2.75,XR-.14)):g.append(yz(LG,x0,x1))
# swage beside the passenger's side end, closed by a cross seam
xs=XL+5.75;xe=XL+7.1
g[0]=cut(g[0],[M.hull_points(np.array([(x,y,z) for y in(YF-1,YR+1) for x,z in((xs,ZT),(xe-.25,ZT-.3),(xe,ZT-.3),(xe+.05,ZT+.6),(xs,ZT+.6))]))])
def across(x,z0=0):return [(x,YF+.02,ZT-1.0),(x,YF+.1,ZT-.5),(x,YF+.5,ZT-.06+z0),(x,YF+.9,ZT+z0),(x,YR-CH-.25,ZT+z0),(x,YR-CH*.5-.05,ZT-CH*.5),(x,YR-.02,ZT-CH-.2),(x,YR,ZT-CH-1.0)]
out=lambda c:UZ if c[2]>ZT-.35 else (UY if c[1]>-26 else -UY)+UZ*(.8 if c[2]>ZT-CH else 0)
g.append(bead(across(xe,-.08),.2,.15,out,.25,seed=2));g.append(bead(across(4.5),.25,.12,out,.25,seed=3))
# long seams: front fold, tank to header plate
g+=[seam((XL+.2,YF+.02,ZT-1.0),(XR-.2,YF+.02,ZT-1.0),.12)]
HP=.32
for z0,z1,yr in((ZB-HP,ZB,YR+.1),(-54.0,-54.0+HP,-24.75)):                                       # header plates
    g.append(prism(rrect(-31.35*-1+yr,XR-XL-.3,.35),z1-z0,((XL+XR)/2,(yr-31.35)/2,z0),UZ,UY,.06))
g+=[seam((XL+.4,y,ZB-.02),(XR-.4,y,ZB-.02),.15) for y in(YF,YR)]
# ---------------- bottom tank
BR,BF,BT,BB=-24.5,-31.0,-54.0,-59.4
pb=[(BF,BT+.1),(BF,BB+.9)]+arc((BF+.9,BB+.9),.9,180,270,6)+arc((BR-.9,BB+.9),.9,270,360,6)+[(BR,BT-.25),(BR-.25,BT+.1)]
g.append(yz(pb,XL+.3,XR-.3))
for x in(XL+.35,XR-.35):g.append(bead([(x,y,z) for y,z in pb[1:-1]],.14,.1,lambda c:c-A3(c[0],-27.7,-56.5),.45,seed=6))
g+=[seam((XL+.5,y,BT),(XR-.5,y,BT),.15) for y in(BF-.05,)]
for x in(XL+4,XR-4):g+=[rod((x,-27.7,BB+.2),(x,-27.7,BB-.65),.62,20),rod((x,-27.7,BB-.65),(x,-27.7,BB-.9),.62,20,.45),rod((x,-27.7,BB+.1),(x,-27.7,BB-.14),.95,20,.66)]
# ---------------- core: fins in the texture, flat tubes in two rows standing proud of them, side plates
C0,C1=XL+1.75,XR-1.75;YC0,YC1=-30.15,-25.35;Z0,Z1=BT+HP-.02,ZB-HP+.02
core=paint(box((C0-.1,YC0+.14,Z0-.02),(C1+.1,YC1-.14,Z1+.02)),'fins');nt=70
tube=[]
for x in np.linspace(C0+.35,C1-.35,nt):
    for s,ya,yb in((-1,YC0,YC0+.9),(1,YC1-.9,YC1)):
        o=[(x-.1,ya),(x+.1,ya),(x+.1,yb-.08),(x+.04,yb),(x-.04,yb),(x-.1,yb-.08)] if s>0 else [(x-.1,yb),(x-.1,ya+.08),(x-.04,ya),(x+.04,ya),(x+.1,ya+.08),(x+.1,yb)]
        tube.append(cs(o).extrude(Z1-Z0).translate((0,0,Z0)))
g+=[core,paint(union(tube),'tank')]
for s,x in((-1,C0),(1,C1)):                                                                     # U-shaped side plates with pressed ribs and holes
    w=box(*[(min(x,x+s*.22),YC0-.25,Z0-.1),(max(x,x+s*.22),YC1+.25,Z1+.1)]);f=[box((min(x,x+s*.95),min(y,y+t*.2),Z0-.1),(max(x,x+s*.95),max(y,y+t*.2),Z1+.1)) for y,t in((YC0-.25,1),(YC1+.25,-1))]
    g+=[w,*f]+[hull(rod((x+s*.15,yy,Z0+1.5),(x+s*.36,yy,Z0+1.5),.35,12,.22),rod((x+s*.15,yy,Z1-1.5),(x+s*.36,yy,Z1-1.5),.35,12,.22)) for yy in(-28.9,-26.6)]
    for z in(-27,-49):H.append(rod((x+s*.1,-27.75,z),(x+s*1.3,-27.75,z),.32,14))
# ---------------- hose necks
def neck(i,r,back,L):
    p,d=at(i),axis(i);q=lambda s:p+d*s
    H.append(paint(rod(q(-1.5),q(L+1),r-.2,40),'bore'))
    return rev([(0,-back),(r,-back),(r,L-.75),(r+.05,L-.6),(r+.05,L-.35),(r-.04,L-.05),(r-.08,L),(0,L)],p,d,48)
UH,LH='radiator.upper_radiator_hose','radiator.lower_radiator_hose';u,ud=at(UH),axis(UH);l,ld=at(LH),axis(LH)
g+=[neck(UH,size(UH)/2-.46,2.2,2.9),neck(LH,size(LH)/2-.44,2.2,2.6)]
lw=l+ld*((BR-l[1])/ld[1]);g.append(bead([lw+1.68*(UX*math.cos(a)+UZ*math.sin(a)) for a in np.linspace(0,2*math.pi,30,endpoint=False)],.22,.18,lambda c:(c-lw)+UY*1.6,.32,closed=True,seed=8))
# the upper neck shows through the tank top: a barrel of pipe in a frame of weld
hw,ya,yb=1.5,-27.35,-24.75;ar=[(u[0]+hw*math.sin(t),ZT-.02+.3*(math.cos(t*.9)-math.cos(1.35))/(1-math.cos(1.35))) for t in np.linspace(-1.5,1.5,13)]
g.append(cs([(u[0]-hw,ZT-.6)]+ar+[(u[0]+hw,ZT-.6)][::1]).extrude(yb-ya).transform(np.c_[UX,UZ,-UY,A3(0,yb,0)]))
fr=[(u[0]-hw-.05,ya-.05,ZT),(u[0]+hw+.15,ya+.1,ZT),(u[0]+hw+.05,yb-.05,ZT),(u[0]-hw+.05,yb+.0,ZT)]
fr=[A3(*q) for q in fr]
for k in range(4):g+=[bead([fr[k],fr[(k+1)%4]],.36,.24,UZ,.3,k=8,seed=40+k),paint(M.sphere(.44,18).scale((1,1,.58)).translate(tuple(fr[k])),'weld')]
# ---------------- posts on the rear edge of the top tank
for i,x in enumerate((-33.3,-9.0,2.3,26.9)):
    a,b=A3(x,YR-1.3,ZT-.62),A3(x,YR+2.45,ZT-.4);d=(b-a)/np.linalg.norm(b-a)
    g.append(rod(a,b-d*.06,.52,24));g.append(rod(b-d*.07,b,.52,24,.46))
    k,li=bore(b,d,.24,1.4);H.append(k);g.append(li)
    if i==2:g.append(paint(rod(b-d*1.0,b+d*.28,.2,12),'zinc'))
    c=a+d*.6;x2=np.cross(d,UX)
    g.append(bead([c+.6*(UX*math.cos(t)+x2*math.sin(t))-d*.42*math.sin(t) for t in np.linspace(0,2*math.pi,20,endpoint=False)],.23,.2,lambda p,c=c,d=d:(p-c)+d*.5,.33,closed=True,seed=20+i))
# ---------------- eight pads for the cooling fans, each with a threaded hole
for i in range(1,9):
    k=f'radiator.cooling_fans.{i}';p,n=at(k),axis(k);w,h=size(k);dp=.75 if i<5 else .4
    g.append(prism(rrect(h+.12,w+.16,.22,12),dp,p-n*dp,n,A3(0,-n[2],n[1])))
    H.append(rod(p-n*1.3,p+n*.5,.3,16));g.append(paint(rod(p-n*1.5,p-n*.06,.34,16),'bore'));H.append(paint(rod(p-n*.08,p+n*.1,.34,16,.4),'tank'))
# ---------------- filler neck under the cap, overflow nipple
cp=A3(-2.7,-28.3,ZT)
g.append(rev([(0,-.4),(1.95,-.4),(1.95,.1),(1.72,.22),(1.72,1.55),(1.92,1.65),(1.92,1.8),(1.84,1.88),(1.42,1.88),(1.36,1.8),(1.36,.95),(.95,.85),(.95,0),(0,0)],cp,UZ,48))
g.append(bead([cp+A3(1.98*math.cos(t),1.98*math.sin(t),.0) for t in np.linspace(0,2*math.pi,32,endpoint=False)],.2,.16,UZ,.34,closed=True,seed=9))
o,od=at('radiator.overflow_hose'),axis('radiator.overflow_hose');xo=o[0]+.38
g.append(hull(rod(o-od*.03,o-od*.36,.5,20),box((o[0]+.05,o[1]-.5,ZT-.1),(xo-.02,o[1]+.5,ZT+.1))))
g.append(hull(box((o[0]+.1,o[1]-.42,ZT-.1),(cp[0]-1.5,o[1]+.42,ZT+.25)),box((o[0]+.1,o[1]-.25,ZT-.1),(cp[0]-1.5,o[1]+.25,ZT+.36))))
g.append(rev([(0,-.2),(.4,-.2),(.4,1.55),(.45,1.65),(.4,1.95),(.36,2.1),(0,2.1)],o,od,20));H.append(paint(rod(o+od*.8,o+od*3,.24,14),'bore'))
# ---------------- pins for the upper insulators, boss for the drain plug
for p in RM:g.append(rev([(0,-.3),(.38,-.3),(.38,1.72),(.24,1.86),(0,1.86)],A3(p[0],p[1],ZT),UZ,20))
dp,dd=at('radiator.drain_plug'),axis('radiator.drain_plug')
g.append(rev([(0,-1.4),(1.42,-1.4),(1.42,BR-dp[1]+.02),(1.3,BR-dp[1]+.16),(1.3,-.08),(1.22,0),(0,0)],dp,dd,36));H.append(paint(rod(dp-dd*1.3,dp+dd,.8,28),'bore'))
# ---------------- raised maker's name on the top
F='/home/user/w/src2/model/fonts/orbitron.ttf'
def lean(s,a=.3):return s.transform(np.array([[1,a,0,0],[0,1,0,0],[0,0,1,0]],float))
def word(s,x0,x1,y0,y1,z,t=.14):
    q=text(s,(0,0,0),UZ,UY,1.5,'tank',t+.05,F);b=q.bounding_box();q=q.translate((-b[0],-b[1],0)).scale(((x1-x0)/(b[3]-b[0]),(y1-y0)/(b[4]-b[1]),1));return lean(q).translate((x0,y0,z-.05))
g+=[word('M',6.4,8.4,-29.3,-27.55,ZT),word('ISHIMOTO',8.75,18.4,-29.3,-27.95,ZT),lean(box((0,0,-.05),(12.0,.17,.14))).translate((6.93,-27.55,ZT))]
# label on the rear slope
dn_=A3(0,1.32,-.43);dn_/=np.linalg.norm(dn_);nl=np.cross(UX,dn_);LH_=1.2
c=A3(-.2,YR-.03,0);c[2]=ZT-.42-.43/1.32*(c[1]-YR+.7);off=c+nl*.03
lab=paint(prism(rrect(LH_,8.4,.05,4),.15,off-nl*.15,nl,dn_),'stick')
body=cut(union(g+[lab]),H)
parts=sorted(body.decompose(),key=lambda s:-s.volume());print('loose bits',[(round(q.volume(),3),[round(x,1) for x in q.bounding_box()]) for q in parts[1:]][:8])
ob=add('radiator',body,'tank',ang=34,tol=.004)
me=ob.data;uv=me.uv_layers['UVMap'].data;k=[i for i,q in enumerate(me.materials) if q.name.startswith('stick')][0]
for f in me.polygons:
    if f.material_index!=k:continue
    for j in f.loop_indices:p=me.vertices[me.loops[j].vertex_index].co;uv[j].uv=((p.x-c[0]+4.2)/8.4,((A3(*p)-off)@dn_+LH_/2)/LH_)
# ---------------- upper brackets: pressed steel with a round raised rim, rubber insulator let into the rear end
PT,LV=.3,-14.36                                                                                  # sheet, underside over the insulator
def bracket(p,b,yf,clip):
    """p: middle of the insulator on the tank, b: stud in the body, yf: front end"""
    W2=2.62;ox=p[0];yc=p[1]
    def outl(o):
        w=W2-o;return np.array([(ox+w,yf+o*.0),(ox+w,yc)]+[(ox+w*math.cos(t),yc+w*math.sin(t)) for t in np.linspace(0,math.pi,29)[1:-1]]+[(ox-w,yc),(ox-w,yf+o*.0)])
    lay=lambda o0,o1,z0,z1:hull_l(outl(o0),outl(o1),z0,z1)
    def hull_l(a,c,z0,z1):return M.hull_points(np.r_[np.c_[a,np.full(len(a),z0)],np.c_[c,np.full(len(c),z1)]])
    s=[lay(.0,.0,0,.34),lay(0,.05,.34,.5),lay(.05,.17,.5,.62),lay(.17,.32,.62,.67)]
    c=[lay(.62,.55,PT+.02,.48),lay(.55,.45,.48,.6),lay(.45,.32,.6,.7),lay(.74,.62,PT,PT+.03)]
    c=[q+q.translate((0,-3,0)) for q in c]                                                       # the front end is open
    f=cut(union(s),c+[Z(-1,2,ox,yc,1.72,40),Z(-1,2,b[0],b[1],.45,20)])
    # stud end: corners cut round
    cx=[cut(box((ox+s_*W2-(1.0 if s_>0 else 0),yf-.1,-1),(ox+s_*W2+(0 if s_>0 else 1.0),yf+.9,2)),[Z(-2,3,ox+s_*(W2-.9),yf+.9,.9,24)]) for s_ in(-1,1)]
    f=cut(f,cx)
    sy=yc-3.6;f=cut(f,[prism(rrect(.95,.95,.12,10),3,(ox,sy,-1),UZ,UY)])
    # bend: low seat at the stud, up over the edge of the body panel, level at the insulator
    lo=b[2];ks=[(yf-1,lo),(-35.05,lo),(-34.96,lo+.03),(-34.87,lo+.12),(-34.8,lo+.25),(-34.44,LV-.24),(-34.35,LV-.11),(-34.22,LV-.03),(-34.05,LV),(0,LV)];P=[]
    for (y0,z0),(y1,z1) in zip(ks,ks[1:]):
        q=f^box((ox-9,y0,-3),(ox+9,y1,4));a=(z1-z0)/(y1-y0);T=np.eye(4)[:3];T[2,1]=a;T[2,3]=z0-a*y0;P.append(q.transform(T))
    f=union(P)
    lip=rev([(1.72,.0),(1.95,.0),(1.95,PT+.02),(1.86,PT+.1),(1.72,PT+.1)],A3(ox,yc,LV),UZ,40)
    z=lambda v:v-ZT
    rub=paint(rev([(.4,0),(1.5,0),(1.6,.09),(1.6,.42),(1.42,.55),(1.42,.72),(1.7,.85),(2.0,.95),(2.08,1.05),(2.08,z(LV)+.01),(1.73,z(LV)+.01),(1.73,z(LV)+PT+.02),(1.84,z(LV)+PT+.1),(1.8,z(LV)+PT+.24),(1.62,z(LV)+PT+.28),(1.46,z(LV)+PT+.18),(1.1,z(LV)-.22),(.98,z(LV)-.24),(.88,z(LV)-.05),(.84,z(LV)+.34),(.74,z(LV)+.42),(.4,z(LV)+.42)],A3(ox,yc,ZT),UZ,40),'rubbersh')
    a=[f,lip,rub]
    if clip:                                                                                     # yellow wire holder pushed into the square hole
        e=lambda lo_,hi_,r=.06:hull(*[ball((x,y,zz),r,8) for x in(lo_[0]+r,hi_[0]-r) for y in(lo_[1]+r,hi_[1]-r) for zz in(lo_[2]+r,hi_[2]-r)])
        t=LV+PT;w=[box((ox-.45,sy-.45,LV-.2),(ox+.45,sy+.45,t+.1)),e((ox-1.05,sy-1.15,t-.03),(ox+1.05,sy+1.15,t+.14)),e((ox-1.05,sy+.75,t),(ox+1.05,sy+1.15,t+.5)),e((ox+.7,sy-1.15,t),(ox+1.05,sy+1.1,t+.42)),
           e((ox-1.35,sy-.2,t+.05),(ox+.3,sy+.12,t+.62)),e((ox-1.45,sy-.2,t+.5),(ox+.1,sy+.42,t+.68)),e((ox-1.35,sy-1.12,t+.05),(ox-.1,sy-.82,t+.48))]
        a.append(paint(union(w),'yellow'))
    return union(a)
fr_=[BM[0][1]-1.3,BM[1][1]-1.2]
add('radiator_mounts',[bracket(RM[0],BM[0],fr_[0],0),bracket(RM[1],BM[1],fr_[1],1)],'metalblk',ang=40,tol=.003)
# ---------------- nuts on the studs of the body
N=[]
for b in BM:t=b+UZ*PT;N+=[nut(t,UZ,.75,.4,'steel'),paint(rod(b-UZ*1.2,t+UZ*.95,.4,16),'steel')]
add('radiator_mounts_nuts',N,'steel')
# ---------------- drain plug
q=lambda s:dp+dd*s
pl=[paint(rev([(0,0),(1.0,0),(1.03,.04),(1.03,.2),(1.0,.24),(0,.24)],dp,dd,32),'rubbersh'),rev([(0,.2),(.96,.2),(1.0,.26),(1.0,.42),(.94,.5),(0,.5)],dp,dd,36),rod(q(.45),q(1.18),.84,6),rod(q(1.18),q(1.27),.84,6,.74),thread(q(-1.2),q(.1),.77,.16,'alu',18)]
add('radiator_drain_plug',cut(union(pl),[paint(rod(q(.75),q(1.6),.36,6),'dark')]),'alu')
finish()
