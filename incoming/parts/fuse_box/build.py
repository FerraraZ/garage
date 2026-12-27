import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('fuse_box')
FONT='/home/user/w/src2/model/fonts/michroma.ttf'
def rr(a0,a1,b0,b1,r,n=5):
    """rounded rectangle; r one radius or four: (lo,lo) (hi,lo) (hi,hi) (lo,hi)"""
    r=[r]*4 if np.isscalar(r) else r;P=[]
    for (x,y,s),q in zip(((a0,b0,2),(a1,b0,3),(a1,b1,0),(a0,b1,1)),r):
        cx=x+(q if s in(1,2) else -q);cy=y+(q if s in(2,3) else -q)
        P+=[(cx+q*math.cos(math.pi/2*(s+i/n)),cy+q*math.sin(math.pi/2*(s+i/n))) for i in range(n+1)]
    return P
def ax(q,h,x,bev=0):return prism(q,h,(x,0,0),(1,0,0),(0,1,0),bev)      # outline (y,z), along +x
def ay(q,h,y,bev=0):return prism([(x,z) for x,z in q],h,(0,y,0),(0,-1,0),(1,0,0),bev)     # outline (x,z), from y to the front
def az(q,h,z,bev=0):return prism(q,h,(0,0,z),(0,0,1),(1,0,0),bev)      # outline (x,y), up
def shell(rings,n=5):
    """stack of rounded rectangles ((x0,x1,y0,y1), radius, z)"""
    return loft([[(x,y,z) for x,y in rr(*b,r,n)] for b,r,z in rings])
def grow(b,g):return(b[0]-g,b[1]+g,b[2]-g,b[3]+g)
def mix(a,b,t):return tuple(p+(q-p)*t for p,q in zip(a,b))
def sheet(pts,t,rad=.35,n=4):
    """section of a bent sheet: middle line through pts, thickness t, rounded bends"""
    pts=[np.array(p,float) for p in pts];L=[pts[0]]
    for a,b,c in zip(pts[:-2],pts[1:-1],pts[2:]):
        u=(a-b)/np.linalg.norm(a-b);v=(c-b)/np.linalg.norm(c-b)
        h=math.acos(np.clip(u@v,-1,1))/2;k=rad/math.tan(h);p,q=b+u*k,b+v*k
        for i in range(n+1):s=i/n;L.append(p*(1-s)**2+2*b*s*(1-s)+q*s*s)
    L.append(pts[-1]);L=np.array(L);T=np.gradient(L,axis=0)
    T[0]=L[1]-L[0];T[-1]=L[-1]-L[-2];T/=np.linalg.norm(T,axis=1)[:,None];N=np.c_[-T[:,1],T[:,0]]*t/2
    return np.r_[L+N,(L-N)[::-1]].tolist()
wall=at('body.fuse_box' if 'body.fuse_box' in anchors.JOINTS else 'body.fuse_box_bracket');WY,WZ,WX=float(wall[1]),float(wall[2]),float(wall[0])
hp=at('fuse_box.front_harness_right_fittings');hx,hy,hz=(float(v) for v in hp)
# main measures, read off photo 0223 with its camera
Z0=-6.0                                      # printed face
top=(-69.35,-62.7,42.1,53.3)                 # printed face with its rounded edge
rim=(-69.55,-62.05,41.65,53.75)              # wall of the cover where it meets the rim
ZR=-8.55                                     # upper edge of the rim
body_=(-69.1,-62.45,42.15,53.35);ZB=-13.4    # lower housing
SX,SY=-69.35,40.0                            # stud
# ------------------------------------------------ cover
R=[]
for g,z in((1,0),(.6,.03),(.28,.17),(.08,.42),(0,.8)):R.append(((top[0]+.3*g,top[1]-.24*g,top[2]+.48*g,top[3]-.3*g),.62-.34*g,Z0-.4*z))
for t in(.5,1):R.append((mix(top,rim,t),.62+.13*t,Z0-.32+(ZR-Z0+.32)*t))
R.append((rim,.75,ZR-.4))
cover=[shell(R[::-1])]
def band(g,z0,z1,b=.07):return shell([(grow(rim,g-b),.95,z0),(grow(rim,g),1.0,z0+b),(grow(rim,g),1.0,z1-b),(grow(rim,g-b),.95,z1)])
cover+=[band(.3,ZR-.34,ZR)]
hous=[band(.17,ZR-.44,ZR-.3,.02),band(.27,ZR-.82,ZR-.42)]
# fine ribs on the cover above the latch
for x in(-66.9,-65.35):cover.append(ax([(rim[2]+.12,ZR+.62),(rim[2]-.26,ZR-.05),(rim[2]-.26,ZR-.2),(rim[2]+.4,ZR-.2)],.09,x-.045))
# hinge: two hooks of the cover over the rim at the rear
for x in(-67.6,-64.0):
    cover+=[az(rr(x-.75,x+.75,rim[3]-.2,rim[3]+.62,(.05,.05,.2,.2),3),.16,ZR-.17),ay(rr(x-.75,x+.75,ZR-1.15,ZR-.02,.12,2),.16,rim[3]+.62)]
    hous+=[X(x-.95,x+.95,rim[3]+.3,ZR-.72,.13,12),ax([(rim[3]-.2,ZR-.45),(rim[3]+.42,ZR-.55),(rim[3]+.42,ZR-.88),(rim[3]-.5,ZR-1.5)],.14,x-1.05),ax([(rim[3]-.2,ZR-.45),(rim[3]+.42,ZR-.55),(rim[3]+.42,ZR-.88),(rim[3]-.5,ZR-1.5)],.14,x+.91)]
# ------------------------------------------------ latch on the front face
yf=rim[2]-.3;xl,xr=-68.45,-62.95
for x in(xl,xr):
    hous.append(ax([(yf+.25,-7.95),(yf-.05,-7.88),(yf-.2,-7.98),(yf-.66,-9.75),(yf-.62,-9.93),(yf-.3,-9.98),(rim[2]+.7,-9.98),(rim[2]+.7,-9.3),(rim[2]-.1,-9.1)],.19,x-.095,.03))
hous+=[ax(rr(yf-.6,yf-.38,-9.84,-9.62,.05,2),xr-xl,xl),ax(rr(yf-.6,rim[2]+.6,-9.93,-9.79,.03,1),xr-xl,xl)]       # cross bar and floor
# tongue of the cover between the posts: grip with grooves on top, three pads, window with the catch
ti,te=xl+.24,xr-.24
tong=[ax([(rim[2]+.3,ZR-.03),(yf-.12,ZR-.03),(yf-.3,ZR-.12),(yf-.3,ZR-.26),(rim[2]+.3,ZR-.26)],te-ti,ti),
      ax([(yf-.05,ZR-.1),(yf-.19,ZR-.1),(yf-.32,-9.5),(yf-.18,-9.5)],te-ti,ti),
      ax(rr(yf-.47,yf-.16,-9.52,-9.34,.05,2),te-ti,ti)]
w3=(te-ti)/3
for i in range(3):
    a=ti+w3*i+.12;tong.append(ax([(yf-.1,-8.98),(yf-.33,-8.98),(yf-.42,-9.06),(yf-.42,-9.2),(yf-.1,-9.24)],w3-.24,a))
cover+=tong
for i in(0,1):hous.append(ax([(rim[2]+.3,-9.22),(yf-.3,-9.5),(yf-.35,-9.62),(rim[2]+.3,-9.75)],.12,ti+w3*(i+1)-.06))
# ------------------------------------------------ lower housing
hb=lambda g:(body_[0]-g,body_[1]+g,body_[2]-g,body_[3]+g)
hous.append(shell([(hb(-.22),.55,ZB),(hb(-.12),.62,ZB+.1),(hb(0),.7,-9.6),(hb(.1),.75,ZR-.6)]))
for y in np.arange(43.9,53,1.9):
    for x,s in((body_[0],-1),(body_[1],1)):
        hous.append(ax([(y-.07,-9.2),(y+.07,-9.2),(y+.07,-12.4),(y-.07,-12.4)],.75,x-(.5 if s<0 else .25)) ^ ay([(x+s*.36,-9),(x+s*.36,-9.7),(x+s*.02,-12.3),(x-s*.6,-12.3),(x-s*.6,-9)],20,56))
for x in(-67.0,-65.7,-64.4):                                             # front, right of the mounting tab
    hous.append(ax([(body_[2]+.3,-9.5),(body_[2]-.38,-9.5),(body_[2]-.34,-10.1),(body_[2]+.03,-12.3),(body_[2]+.3,-12.3)],.14,x-.07))
for x in(-67.6,-65.8,-64.0):hous.append(ax([(body_[3]-.3,-9.5),(body_[3]+.3,-9.5),(body_[3]+.28,-10.2),(body_[3]-.02,-12.3),(body_[3]-.3,-12.3)],.14,x-.07))
hous.append(shell([(hb(.0),.7,-12.72),(hb(.08),.74,-12.66),(hb(.08),.74,-12.5),(hb(.02),.72,-12.42)]))      # bead round the bottom
# floor cover with its screws, wire outlet
hous.append(shell([((-68.6,-62.95,42.7,49.05),.5,ZB-.24),((-68.7,-62.85,42.6,49.15),.55,ZB-.16),((-68.7,-62.85,42.6,49.15),.55,ZB+.1)]))
scr=[]
for x,y in((-68.2,43.1),(-63.35,43.1),(-63.35,48.65),(-68.2,48.65)):scr.append(paint(rod((x,y,ZB-.1),(x,y,ZB-.36),.3,10,.24)-rod((x,y,ZB-.27),(x,y,ZB-.5),.13,6),'steel'))
hous.append(rev([(0,0),(2.32,0),(2.3,.14),(2.12,.2),(1.95,.36),(1.95,.6),(2.08,.7),(2.08,1.0),(2.05,-(hz-ZB)),(2.4,-(hz-ZB)+.3),(0,-(hz-ZB)+.3)][::1],(hx,hy,hz),(0,0,1),28))
for a in range(0,360,60):
    e=math.radians(a+30);c,s=math.cos(e),math.sin(e);p=np.array([hx,hy,0])
    hous.append(hull(*[rod(p+(c*r,s*r,z),p+(c*r,s*r,z+.06),.06,4) for r,z in((1.7,hz+.25),(2.2,hz+.25),(1.7,ZB-.3),(2.75 if abs(s)<.9 else 2.45,ZB-.3))]))
# snap pegs that go through the shelf of the bracket
T=.2;pegs=[(-67.7,51.4),(-63.7,51.4)]
for x,y in pegs:
    g=rev([(0,.2),(.34,.2),(.34,-T-.03),(.47,-T-.09),(.44,-T-.2),(.24,-T-.55),(0,-T-.55)],(x,y,ZB),(0,0,1),12)
    hous.append(g-ax(rr(y-.07,y+.07,ZB-1,ZB-.06,.03,1),2,x-1))
# steel mounting tab, held in a pocket of the housing
zt=-10.2;tt=.15
hous.append(ay(rr(-69.05,-67.55,zt-.42,zt+.2,.1,2),.75,body_[2]+.3,.04))
tab=[az([(-70.0,39.75),(-69.7,39.3),(-69.0,39.3),(-68.65,39.65),(-68.4,40.6),(-67.8,41.0),(-67.8,42.5),(-68.85,42.5),(-68.85,41.35),(-70.0,40.75)],tt,zt-tt)]
tab.append(ax([(41.0,zt-.02),(42.3,zt-.02),(42.3,zt+.1),(41.15,zt+.07)],.35,-68.5))          # bead
tab=paint(cut(union(tab),[Z(zt-1,zt+1,SX,SY,.36,20)]),'zinc')
# ------------------------------------------------ print on the cover
pr=[];LW=.075;H=.02;BOLD=.028;import manifold3d as m_;zp=Z0
def frame_(x0,x1,y0,y1,r=.13,n=2,w=LW):pr.append(az(rr(x0,x1,y0,y1,r,n),H,zp-H)-az(rr(x0+w,x1-w,y0+w,y1-w,max(r-w,.03),n),1,zp-.5))
def txt(s,x,y,h,up=(0,1,0),w=None):
    g=text(s,(0,0,0),(0,0,1),(0,1,0),h,'markw',H).project().offset(BOLD*h,m_.JoinType.Miter,2,0).simplify((.03 if h>.25 else .055)*h).extrude(H).translate((0,0,-H))
    if w:b=g.bounding_box();g=g.scale((w/(b[3]-b[0]),1,1))
    b=g.bounding_box();g=g.translate((-(b[0]+b[3])/2,-(b[1]+b[4])/2,0))
    if up[0]:g=g.rotate((0,0,-90))
    pr.append(g.translate((x,y,zp)))
_t=text
def text(s,p,n,up,h,mat,d):return _t(s,p,n,up,h,mat,d,FONT)
xb0,xb1=-68.7,-66.27;big=[('FAN','40A',.55),('BLOWER','30A',1.35),('IG KEY','60A',1.1),('MAIN','100A',.8),('FUEL INJ','30A',1.45),('HEAD','40A',.85)]
for i,(a,b,w) in enumerate(big):
    c=52.0-i*1.68;frame_(xb0,xb1,c-.69,c+.69);txt(b,(xb0+xb1)/2,c-.2,.5,w=1.5 if len(b)>3 else 1.22);txt(a,(xb0+xb1)/2,c+.41,.17,w=w)
xs=(-66.12,-65.24,-64.36,-63.48)
for i,(a,b) in enumerate((('BTN 1','30A'),('BTN 2','20A'),('ABS','20A'))):
    frame_(xs[i],xs[i+1]-.03,50.55,52.3);c=(xs[i]+xs[i+1])/2
    txt(b,c-.17,51.42,.3,(1,0,0),.85);txt(a,c+.23,51.42,.15,(1,0,0),.75)
frame_(xs[2],xs[3]-.03,48.72,50.45);c=(xs[2]+xs[3])/2;txt('15A',c-.17,49.58,.3,(1,0,0),.85);txt('STOP',c+.23,49.58,.15,(1,0,0),.75)
frame_(-66.12,-64.4,47.2,50.2,.24,3);frame_(-66.12,-64.4,43.55,46.55,.24,3)
txt('EGI  MAIN',-65.3,45.05,.34,(1,0,0),2.35)
txt('MAIN FUSE BLOCK',-63.28,48.4,.19,(1,0,0),5.6);txt('12V',-63.72,44.55,.17,(1,0,0),.8)
# outline along the front, the cut corner and the right edge
seg=[((-69.0,42.68),(-64.05,42.68)),((-64.05,42.68),(-63.0,43.9)),((-63.0,43.9),(-63.0,52.85))]
for a,b in seg:pr.append(hull(rod((*a,zp-H),(*a,zp),.036,6),rod((*b,zp-H),(*b,zp),.036,6)))
pr=paint(union(pr),'markw');print('print',pr.num_tri(),'cover',union(cover).num_tri(),'housing',union(hous).num_tri())
box=paint(union(cover+hous),'plastic');box=box-pr          # the print lies flush in the face, like paint
add('fuse_box',[box,tab,pr]+scr,'plastic',tol=.003)
# ------------------------------------------------ bracket: plate on the wall, shelf under the box, arm to the stud
ym=WY-T/2;zs=ZB-T/2;xw=-70.35                                        # middle planes of the sheet
A=prism(sheet([(ym,-10.4),(ym,zs),(49.4,zs)],T,.45),30,(-80,0,0),(1,0,0),(0,1,0))
pl=[(-68.3,-10.9),(-67.9,-10.6),(-65.9,-10.6),(-65.4,-11.3),(-62.6,-11.3),(-62.1,-10.6),(-60.1,-10.6),(-59.7,-10.9),(-59.7,-13.3),(-60.6,-14),(-68.3,-14)]
mask=[ay(pl,1.2,WY+.3),az([(-71,49.2),(-69.3,49.2),(-68.9,49.5),(-62.7,49.5),(-62.2,50.0),(-62.2,52.4),(-60.4,54.4),(-60.4,54.6),(-71,54.6)],1,ZB-.9)]
br=[A^union(mask)]
B=prism([(x,z) for x,z in sheet([(xw,-9.8),(xw,zs),(-68.0,zs)],T,.4)],60,(0,60,0),(0,-1,0),(1,0,0))
arm=[(39.75,-11.5),(39.55,-11.3),(39.55,-10.72),(41.75,-10.72),(42.1,-10.9),(43.3,-11.9),(54.6,-11.9),(54.6,-13.8),(42.6,-13.8),(41.0,-12.2)]
arm_l=[(-72,39),(-69.55,39),(-69.55,49.2),(-68.5,49.6),(-68.5,54.6),(-72,54.6)]
br.append(B^ax(arm,10,-72)^az(arm_l,10,-18))
zpa=zt-tt                                                            # seat of the tab
C=prism([(x,z) for x,z in sheet([(xw,-12.4),(xw,zpa-T/2),(-68.5,zpa-T/2)],T,.32)],60,(0,60,0),(0,-1,0),(1,0,0))
br.append(C^union([ax([(39.55,-11.3),(39.2,-10.4),(39.2,-9),(41.75,-9),(41.75,-12),(41.0,-12)],3,-71)])^az([(-71,39.55),(-70.0,39.55),(-69.65,39.2),(-69.0,39.2),(-68.6,39.6),(-68.6,41.3),(-69,41.7),(-71,41.7)],9,-15))
br+=[pipe([(xw-.05,42.6,-12.75),(xw-.05,43.4,-12.85),(xw-.05,50,-12.85),(xw-.05,53.6,-12.85)],.16,6,1)]      # bead along the arm
br+=[ax([(WY-T/2,-13.45),(WY-T/2,-12.2),(WY-1.05,ZB-.05),(WY-1.05,-13.55)],T,x) for x in(-68.3,-64.1)]            # gussets in the bend
W2=[np.array([WX+s*2.9,WY-T,WZ]) for s in(-1,1)]
br=cut(union(br),[Z(-15,-12,x,y,.4,18) for x,y in pegs]+[rod(q-(0,1,0),q+(0,1,0),.34,18) for q in W2]+[Z(-15,-12,-65.7,52.3,.55,20)])
stud=[thread((SX,SY,zpa+.6),(SX,SY,-7.95),.3,.2,n=10),paint(rod((SX,SY,zpa-.15),(SX,SY,zpa+.65),.27,14),'steel'),paint(Z(zpa-T-.16,zpa-T+.04,SX,SY,.52,18,.55),'steel')]
add('fuse_box_bracket',[paint(br,'zinc')]+stud,'zinc')
n=np.array([SX,SY,zt]);u=np.array([0,0,1.])
nt=union([rod(n,n+u*.13,.78,24),rod(n+u*.11,n+u*.24,.74,24,.6),rod(n+u*.12,n+u*.78,.6,6),rod(n+u*.78,n+u*.88,.6,6,.5)])-rod(n-u,n+u*2,.302,14)
add('fuse_box_nut',[paint(nt,'zinc')],'zinc')
d=np.array([0,-1.,0]);bs=[]
for q in W2:bs+=[bolt(q,d,.55),paint(rod(q+d*.02,q-d*1.3,.3,14,.27),'steel')]
add('fuse_box_bracket_bolts',bs,'zinc')
finish()
# ------------------------------------------------ joints
J={'body.fuse_box':None}
def j(i,a,b,t,p,d,s,**k):J[i]=dict(a=a,b=b,type=t,on='',at=[round(float(v),3) for v in p],dir=[float(v) for v in d],size=s,src='estimate',**k)
BR='fuse_box_bracket'
j('body.'+BR,'body',BR,'face',wall,(0,-1,0),[8.0,2.0],open=False,by=[BR+'_bolts'])
for i,q in enumerate(W2,1):
    j(f'body.{BR}_bolts.{i}','body',BR+'_bolts','thread',(q[0],WY,q[2]),d,.6);j(f'{BR}.bolts.{i}',BR,BR+'_bolts','thread',q,d,1.3)
j('fuse_box_bracket.fuse_box.1',BR,'fuse_box','face',(SX,SY,zpa),u,[1.1,1.1],open=False,by=['fuse_box_nut'])
j('fuse_box_bracket.fuse_box.2',BR,'fuse_box','face',(-65.7,51.35,ZB),u,[5.6,3.0],open=False,by='itself')
j('fuse_box_bracket.fuse_box_nut',BR,'fuse_box_nut','thread',(SX,SY,zt+.4),u,.6)
j('fuse_box.fuse_box_nut','fuse_box','fuse_box_nut','thread',n,u,1.4)
for i,q in json.load(open('/home/user/w/src2/spec/anchors.json')).items():
    if q['a']=='fuse_box':
        e=dict(q);e['on']='';e['at']=[round(float(v),3) for v in anchors.at(i)];e.pop('pads',None);e['by']='itself';J[i]=e
json.dump(J,open('/home/user/w/groups/fuse_box/anchors.json','w'),indent=1)
