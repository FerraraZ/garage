import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
import anchors as an_
start('xenon')
JP='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf';SB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf';SR='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf';BI='/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf'
def rr(a0,a1,b0,b1,r,n=5):
    P=[]
    for x,y,s in((a0,b0,2),(a1,b0,3),(a1,b1,0),(a0,b1,1)):
        cx=x+(r if s in(1,2) else -r);cy=y+(r if s in(2,3) else -r);P+=[(cx+r*math.cos(math.pi/2*(s+i/n)),cy+r*math.sin(math.pi/2*(s+i/n))) for i in range(n+1)]
    return P
def box(w,d,z0,z1,r=.3,draft=0,bev=.1,k=3,n=5,o=0,low=0):
    """rounded box standing on z0, walls leaning in by draft, top edge rounded with radius bev, o = larger on all sides"""
    L=[]
    if low:L.append((z0,low-o))
    L.append((z0+low,-o))
    for i in range(k+1):t=math.pi/2*i/k;L.append((z1-bev+bev*math.sin(t),draft-o+bev*(1-math.cos(t))))
    return loft([[(x,y,z) for x,y in rr(e,w-e,e,d-e,max(.02,r-e),n)] for z,e in L])
def fl(pts,z0,z1):return prism(pts,z1-z0,(0,0,z0),(0,0,1),(1,0,0))
# ------------------------------------------------ print, laid flush into the label: reading right = -x, reading up = -y
def glyphs(s,font,res):
    """letter outlines (2D) of a text, 1 unit = em"""
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=1;c.fill_mode='NONE';c.resolution_u=2 if res<.02 else 1;c.font=bpy.data.fonts.load(font,check_existing=True)
    o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    N={}
    for e in me.edges:
        a,b=e.vertices;N.setdefault(a,[]).append(b);N.setdefault(b,[]).append(a)
    P=[];seen=set()
    for i in N:
        if i in seen:continue
        l=[i];seen.add(i)
        while True:
            k=[q for q in N[l[-1]] if q not in seen]
            if not k:break
            l.append(k[0]);seen.add(k[0])
        P.append([(me.vertices[q].co.x,me.vertices[q].co.y) for q in l])
    area=lambda q:sum(q[i-1][0]*q[i][1]-q[i][0]*q[i-1][1] for i in range(len(q)))
    def inside(p,q):return sum((a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0] for a,b in zip(q,q[-1:]+q[:-1]))%2
    for i,q in enumerate(P):
        if (area(q)>0)==bool(sum(inside(q[0],r) for k,r in enumerate(P) if k!=i)%2):P[i]=q[::-1]
    return csg.m.CrossSection(P).simplify(res)
class Label:
    """reading coordinates u (0..U right), v (0..V down) on a label whose reading top left corner is at local (x,y)"""
    def __init__(s,x,y,w,d,U,V_,top,mat):s.o=(x,y);s.k=(w/U,d/V_);s.t=top;s.d=.07;s.g=paint(fl([s.P(0,0),s.P(U,0),s.P(U,V_),s.P(0,V_)],top-s.d,top),mat)
    def P(s,u,v):return (s.o[0]-u*s.k[0],s.o[1]+v*s.k[1])
    def lay(s,g,mat):g=paint(g,mat);s.g=union([s.g-g,g])
    def poly(s,pts,mat):s.lay(fl([s.P(*p) for p in pts],s.t-s.d,s.t),mat)
    def bar(s,u0,u1,v0,v1,mat):s.poly([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],mat)
    def text(s,t,u0,u1,v,h,mat,font=SB,res=.02,skew=0):
        """t squeezed between u0 and u1, middle of the letters at v, letters h high (cm)"""
        g=glyphs(t,font,res);x0,y0,x1,y1=g.bounds();sx=(u1-u0)*s.k[0]/(x1-x0);sy=h/(y1-y0);px,py=s.P(u0,v);k=skew*sy
        g=g.extrude(s.d).transform(np.array([[-sx,-k,0,px+sx*x0+k*(y0+y1)/2],[0,-sy,0,py+sy*(y0+y1)/2],[0,0,1,s.t-s.d]],float));s.lay(g,mat)
# ------------------------------------------------ frames: plate frame lies on the body flange, w = 0 is the painted sheet
JS=json.load(open('/home/user/w/src2/spec/anchors.json'));O=np.array(JS['body.xenon_ballast']['at'])-np.array([0,0,.03]);sl=.0181;c_,s_=math.cos(sl),math.sin(sl)
F0=np.array([[1,0,0,O[0]],[0,c_,-s_,O[1]],[0,s_,c_,O[2]]]);F0[:,3]-=F0[:,:3]@np.array([O[0],O[1],0])       # x and y keep their car numbers
def frame(x,y,w,yaw):
    a=math.radians(yaw);R=np.array([[math.cos(a),-math.sin(a),0,x],[math.sin(a),math.cos(a),0,y],[0,0,1,w],[0,0,0,1]]);return F0@R
pt=lambda F,*p:F[:,:3]@np.array(p,float)+F[:,3]
vec=lambda F,*p:F[:,:3]@np.array(p,float)
TOP=1.12;TH=.2                         # upper side of the plate above the body, sheet thickness
FB=frame(58.35,21.85,TOP,5);BW,BD,BH=8.2,7.5,3.5
FI=frame(59.85,13.2,TOP,-8);IW,ID,IH=5.9,4.7,2.75
put=lambda n,g,m_:add(n,g,m_,ang=40 if n in('xenon_ballast','xenon_igniter') else 50,tol=.013)
# ------------------------------------------------ small parts
def screw(p,n,r=.47):
    """pan head with cross recess and washer; p on the part, shank through the sheet"""
    p=np.array(p);q=lambda h:p+np.array(n)*h;w=paint(rev([(0,0),(.66,0),(.62,.08),(0,.08)],p,n,12),'metalblk')
    h=rev([(0,.07),(r,.07),(r,.16),(r*.75,.31),(0,.355)],p,n,12);u=basis(n)
    X=[place(M.cube((r*1.05,.1,.5),True),q(.42),n,u[:,k]) for k in(0,1)]
    return [w,paint(h-union(X),'steel'),paint(rod(q(.1),q(-.46),.2,5),'steel')]
def grommet(p,d,r,L,rc,mat='plastic'):
    """ribbed strain relief: flange on the wall at p, tapering along d to the cable"""
    pr=[(0,-.3),(r*.72,-.3),(r*.72,0),(r*1.12,0),(r*1.1,.14)];k=3
    for i in range(k):
        t=.16+(L-.26)*i/k;R=r*(1.0-.36*i/k);s=(L-.26)/k;pr+=[(R*.8,t+s*.12),(R,t+s*.3),(R*.98,t+s*.95)]
    pr+=[(rc+.03,L),(0,L)];return paint(rev(pr,p,d,12),mat)
def hexbolt(p,d,r,l):
    q=lambda h:np.array(p)+np.array(d)*h;return [paint(union([rev([(0,-.02),(r*1.5,-.02),(r*1.5,.08),(0,.12)],p,d,14),rev([(0,.1),(r,.1),(r,.42),(r*.8,.52),(0,.52)],p,d,6),rod(q(0),q(-l),.3,6)]),'clamp')]
# ------------------------------------------------ ballast
rec=.05;LT=BH-rec
bal=[box(BW,BD,.24,BH,.32,.07,.13,2,4),box(BW,BD,.0,.2,.36,0,.04,1,3,.07),box(BW,BD,.1,.4,.3,0,.02,1,3,-.05)]
sx,rx=4.6,3.0                         # screw lobes: front, rear
def lobe(x,y,s):
    h=csg.disc_outline([(x,y+s*.95,.82)],16);b=y-s*.4;o=[(x-1.75,b),(x-1.75,y),(x-1.35,y+s*.12),(x-.95,y+s*.45),(x-.72,y+s*.95),(x+.72,y+s*.95),(x+.95,y+s*.45),(x+1.35,y+s*.12),(x+1.75,y),(x+1.75,b)]
    return union([fl(h,0,.16),fl(o if s>0 else o[::-1],0,.16)])
bal+=[lobe(sx,0,-1),lobe(rx,BD,1)]
fins=[]
for i in range(6):y=1.0+i*1.09;fins.append(hull(fl([(BW-.3,y-.1),(BW+.13,y-.1),(BW+.13,y+.1),(BW-.3,y+.1)],.35,.4),fl([(BW-.4,y-.07),(BW+.05,y-.07),(BW+.05,y+.07),(BW-.4,y+.07)],BH-.62,BH-.55)))
for i in range(6):x=1.0+i*1.22;fins.append(hull(fl([(x-.1,BD-.3),(x+.1,BD-.3),(x+.1,BD+.13),(x-.1,BD+.13)],.35,.4),fl([(x-.07,BD-.4),(x+.07,BD-.4),(x+.07,BD+.05),(x-.07,BD+.05)],BH-.62,BH-.55)))
bal+=fins
lx0,lx1,ly0,ly1=.5,BW-.55,.92,BD-.36
C=[fl(rr(lx0-.06,lx1+.06,ly0-.06,ly1+.06,.1,2),LT,BH+1)]
G1,G2=(1.75,0,1.05),(6.45,0,1.15)       # cable outlets in the front wall
holes=[(sx,-.95),(rx,BD+.95)]
C+=[Z(-1,1,x,y,.24,8) for x,y in holes]+[Y(-1,.5,g[0],g[2],.53,10) for g in(G1,G2)]
L=Label(lx1,ly0,lx1-lx0,ly1-ly0,1300,1000,LT+.02,'dark')
L.bar(0,1300,15,165,'blue')
L.text('High Intensity Discharge System',95,1185,72,.33,'dark',SB,.04);L.text('Electronic Module',450,895,130,.27,'dark',SB,.04)
def words(v,h,mat,*W):
    for a,b in W:L.bar(a,b,v-h,v+h,mat)
words(198,7,'markw',(135,430),(442,665),(725,1205))      # lines too small to read
for y in(308,370,432,543):L.bar(85,925,y-2,y+2,'grey')
ROW=[(280,('Part No',435,580)),(340,('9-16V',700,862)),(402,('35W',745,862))]
for y,*r in ROW:
    for t,a,b in r:L.text(t,a,b,y,.17,'markw',SB,.05)
for y,*W in((280,(110,262),(274,400),(725,862)),(340,(110,285),(325,420)),(402,(110,285),(325,455)),(460,(110,232),(290,410),(435,640),(675,862)),(518,(110,195),(230,300),(615,735),(747,862)),(588,(110,420),(432,545),(565,780),(792,968))):words(y,8,'markw',*W)
L.bar(945,1272,275,565,'markw');L.bar(957,1260,287,553,'dark')
el=lambda cx,cy,rx_,ry,n,f=lambda i:1,a0=0:[(cx+rx_*f(i)*math.cos(a0+2*math.pi*i/n),cy+ry*f(i)*math.sin(a0+2*math.pi*i/n)) for i in range(n)]
L.poly([(max(960,min(1257,x)),max(290,min(550,y))) for x,y in el(1108,405,165,128,22,lambda i:(1,.78)[i%2])],'blue');L.poly(el(1108,405,105,95,20,lambda i:(1,.38,.62,.36)[i%4],.3),'markw')
L.poly([(62,790),(72,800),(228,738),(332,675),(322,672),(205,716)],'wirered');L.poly([(165,664),(195,690),(238,782),(222,786),(182,712)],'wirered')
L.text('enonic',240,812,768,.25,'markw',BI,.018,.25)
for cx in(925,1140):
    R=.36;r_=.235;kx,ky=L.k;A=[math.radians(q) for q in range(75,286,26)]
    L.poly([(cx+R/kx*math.cos(q)+20,716+R/ky*math.sin(q)) for q in A]+[(cx+r_/kx*math.cos(q)+20,716+r_/ky*math.sin(q)) for q in A[::-1]],'markw');L.bar(cx-32,cx+26,707,725,'markw')
L.poly([(838,918),(1006,918),(922,808)],'markw');L.poly([(866,905),(978,905),(922,832)],'dark');L.poly([(928,846),(904,878),(921,876),(912,900),(940,868),(923,870)],'markw')
L.poly(el(1160,865,82,60,18),'markw');L.poly(el(1160,865,64,46,18),'dark');L.poly([(1108,828),(1122,820),(1214,900),(1200,910)],'markw');L.poly([(1150,828),(1172,826),(1180,900),(1142,900)],'markw')
L.text('WARNING: High Voltage',65,815,860,.21,'wirered',SB,.065);words(918,13,'wirered',(65,200),(270,650))
ballast=[cut(union(bal),C),L.g]
liner=[paint(Y(.44,.52,g[0],g[2],.56,10),'bore') for g in(G1,G2)]
put('xenon_ballast',union(ballast+liner).transform(FB),'grey')
# ------------------------------------------------ igniter
PATH={l['id']:l['path'] for l in json.load(open('/home/user/w/src2/spec/lines.json')) if l['id'].startswith('xenon_igniter')}
inv=lambda F,p:F[:,:3].T@(np.array(p)-F[:,3])
ign=[box(IW,ID,0,IH-.44,.32,.02,.05,1,3,0,.05),box(IW,ID,IH-.5,IH,.36,0,.13,2,4,.05,.06)]
CI=[];late=[];holes_i=[];pins=[]
for i in(1,2):
    p=at(f'xenon_igniter.lead_{i}');u=p-np.array(PATH[f'xenon_igniter_lead_{i}'][0]);u/=np.linalg.norm(u);r=p+u*.31      # rear face of the rubber boot
    q=inv(FI,p);y=-.62;x,z=q[0],q[2];col=lambda e:rr(x-.94+e,x+.94-e,z-.98+e,z+.94-e*.6,.28-e*.5,3)
    ign.append(loft([[(a,.3,b) for a,b in col(0)],[(a,y+.08,b) for a,b in col(.03)],[(a,y,b) for a,b in col(.1)]]))
    ign.append(rev([(0,-.05),(.92,-.05),(.92,.08),(.87,.13),(0,.13)],(x,y,z),(0,-1,0),18))
    holes_i.append(rod(r,r-u*3,.8,18));pins+=[paint(rod(r+u*.08,r,.84,16),'bore'),paint(rod(r+u*.05,p-u*.12,.2,5),'brass')]
for x in(.9,1.9):ign.append(hull(fl([(x-.07,ID-.2),(x+.07,ID-.2),(x+.07,ID+.12),(x-.07,ID+.12)],.3,.35),fl([(x-.07,ID-.2),(x+.07,ID-.2),(x+.07,ID+.05),(x-.07,ID+.05)],IH-.62,IH-.56)))      # ribs, rear wall
tf,tr=2.3,3.75                         # screw tabs: front between the sockets, rear
def quad(x,a,b,s,e):y=(a+b)/2;l,h=sorted((y-s*.1,y+s*e));return [(x-.06,l),(x+.06,l),(x+.06,h),(x-.06,h)]
def tab(x,y,s,L_):
    o=[(x-.78,y-s*.4),(x-.62,y+s*.2),(x-.62,y+s*L_)]+[(x-.62*math.cos(a),y+s*(L_+.62*math.sin(a))) for a in np.linspace(.3,math.pi-.3,7)]+[(x+.62,y+s*L_),(x+.62,y+s*.2),(x+.78,y-s*.4)]
    o=o[::-1] if s>0 else o;return union([fl(o,0,.22)]+[hull(fl(quad(x+k*.66,y-.1,y+.1,s,.75),.1,.24),fl(quad(x+k*.66,y-.1,y+.1,s,.05),.2,.75)) for k in(-1,1)])
ign+=[tab(tf,0,-1,1.62),tab(tr,ID,1,.95)]
si=[(tf,-1.62,.22),(tr,ID+.95,.22)]
CI+=[Z(-1,1,x,y,.24,8) for x,y,_ in si]
GI=(4.95,ID,1.0);CI.append(Y(ID-.4,ID+1,GI[0],GI[2],.42,10))
ex0,ex1,ey0,ey1=.42,IW-.42,.38,ID-.4;CI.append(fl(rr(ex0-.05,ex1+.05,ey0-.05,ey1+.05,.12,2),IH-.05,IH+1))
W_=ex1-ex0;D_=ey1-ey0;K=Label(ex1,ey0,W_,D_,W_,D_,IH-.03,'dark')       # reading coordinates in cm, from the right edge: r()
r_=lambda q:W_-q
K.bar(0,W_,0,D_,'yellow');K.bar(.05,W_-.05,.93,D_-.05,'dark');dv=2.86;K.bar(r_(dv)-.03,r_(dv)+.03,.9,D_-.05,'markw')
K.text('CAUTION',r_(3.42),r_(1.4),.3,.27,'dark',SB,.015);K.text('警告',r_(2.9),r_(1.95),.68,.27,'dark',JP,.055)
K.poly(el(r_(1.42),2.17,.74,.72,26),'wirered');g=lambda *P:[(r_(1.42)+a*.62,2.17+b*.62) for a,b in P]
K.poly(g((.62,-.72),(-.02,-.62),(-.5,.02),(-.2,.02),(-.55,.72),(.6,.08),(.18,.02),(.68,-.42),(.3,-.42)),'yellow')
K.text('High',r_(4.55),r_(3.3),1.72,.36,'markw',SB,.04);K.text('Voltage',r_(4.98),r_(3.02),2.32,.38,'markw',SB,.04)
ig=union([cut(union(ign),CI),K.g]).transform(FI);ig=cut(ig,holes_i)
# lead from the ballast, moulded in at the igniter, ribbed relief at the ballast
def cable(ps,r=.27,n=10,k=2):return paint(pipe(ps,r,n,k),'dark')
b2=pt(FB,*G2);db=vec(FB,0,-1,0);i2=pt(FI,*GI);di=vec(FI,0,1,0);dn=np.array([.1,0,-.35]);d2=(db+dn)/np.linalg.norm(db+dn)
hv=[grommet(b2,db,.66,1.15,.27),cable([b2+db*.4,b2+db*1.1,b2+db*1.75+np.array([.25,0,-.1]),i2+di*1.5+np.array([.25,.1,.0]),i2+di*.8,i2-di*.3]),grommet(i2,di,.5,.85,.27)]
put('xenon_igniter',[ig]+pins+hv,'plastic')
# ------------------------------------------------ plate that carries both boxes: one pressed sheet, joggled down to the body flange
def sheet(ps,t):
    """bent sheet: the line of its lower side (x, w) as an outline of thickness t"""
    p=np.array(ps,float);d=np.gradient(p,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];return [tuple(q) for q in p]+[tuple(q) for q in (p+np.c_[-d[:,1],d[:,0]]*t)[::-1]]
arc=lambda cx,cy,r,a,b,n=3:[(cx+r*math.cos(math.radians(a+(b-a)*i/n)),cy+r*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
XJ=66.42;lo=TOP-TH;FX=70.55;Y0,Y1=10.25,30.6
prof=sheet([(56,lo),(60,lo)]+arc(XJ-.42,lo-.22,.22,90,15)+arc(XJ+.22,.4,.4,195,270)+[(68,0),(75,0)],TH)
pl=prism([(a,b) for a,b in prof],30,(0,40,0),(0,-1,0),(1,0,0))
def round_(P,r,n=3):
    """outline with rounded corners, r per corner"""
    P=[np.array(p[:2],float) for p in P];o=[]
    for i,p in enumerate(P):
        a=P[i-1]-p;b=P[(i+1)%len(P)]-p;a/=np.linalg.norm(a);b/=np.linalg.norm(b);w=math.acos(np.clip(a@b,-1,1));R=r[i] if not np.isscalar(r) else r;t=R/math.tan(w/2);c=p+(a+b)/np.linalg.norm(a+b)*R/math.sin(w/2)
        s,e=p+a*t-c,p+b*t-c;A=math.atan2(s[1],s[0]);B=math.atan2(e[1],e[0]);D=(B-A+math.pi)%(2*math.pi)-math.pi;o+=[(c[0]+R*math.cos(A+D*k/n),c[1]+R*math.sin(A+D*k/n)) for k in range(n+1)]
    return o
OUT=[(58.1,Y0),(64.75,Y0),(65.95,12.6),(FX,12.6),(FX,18.0),(FX-1.4,19.4),(FX-1.4,25.6),(FX,27.0),(FX,Y1+1.6),(66.1,Y1+1.6),(65.6,Y1),(57.3,Y1),(57.3,13.2)]
pl=pl^fl(round_(OUT,[.6,.8,.6,.9,.9,.8,.8,.9,.9,.5,.5,.7,.9]),-1,3)
hx=(61.2,18.95);RB=[(68.55,15.2),(68.55,29.4)]
ad=[]
# turned down front edge, upright edge on the left beside the ballast
ad+=[prism(rr(58.75,63.0,lo-.62,TOP-.02,.12,1),TH,(0,Y0+TH,0),(0,-1,0),(1,0,0))]
e=[(23.4,lo+.02),(29.6,lo+.02),(29.6,TOP+.35),(28.7,TOP+1.75),(24.9,TOP+1.75),(23.4,TOP+.3)]
ad+=[prism(round_(e,[.02,.02,.3,.5,.5,.3],4),TH,(57.3,0,0),(1,0,0),(0,1,0))]
above=prism([(a,b+.05) for a,b in prof[:len(prof)//2]]+[(75,4),(56,4)],30,(0,40,0),(0,-1,0),(1,0,0))
for y in(14.3,21.5,28.4):ad.append(hull(ball((XJ-.75,y,TOP-.4),.44,8),ball((XJ+.75,y,-.2),.44,8))^above)        # pressed gussets across the joggle
# welded sleeve that stands on the inner panel under the third bolt
at7=np.array([0,0,-7.0]);wb=float(inv(F0,[hx[0],hx[1],-7.0])[2])
ad+=[Z(wb,lo+.05,*hx,.85,14)]
cp=[Z(-3,4,*hx,.36,8)]+[Z(-3,4,*q,.36,8) for q in RB]+[Z(-3,4,67.85,24.8,1.3,18)]+[fl(rr(60.2,64.4,24.2,28.4,.8,3),lo-1,TOP+1)]
SCR=[pt(FB,sx,-.95,0),pt(FB,rx,BD+.95,0),pt(FI,*si[0][:2],0),pt(FI,*si[1][:2],0)]
N0=vec(F0,0,0,1)
plate=cut(union([pl]+ad).transform(F0),[Z(-3,4,*hx,.36,8).transform(F0)]+[c.transform(F0) for c in cp]+[rod(q-N0,q+N0,.23,6) for q in SCR])
put('xenon_bracket',plate,'clamp')
# ------------------------------------------------ fasteners
B=[]
BP=[(pt(F0,*q,TH),1.0) for q in RB]+[(pt(F0,*hx,TOP),TOP-wb+.8)]
for q,l in BP:B+=hexbolt(q,N0,.62,l)
put('xenon_bracket_bolts',B,'steel')
NB=N0;put('xenon_ballast_screws',[x for q in SCR[:2] for x in screw(q+N0*.16,N0)],'steel')
put('xenon_igniter_screws',[x for q in SCR[2:] for x in screw(q+N0*.22,N0,.44)],'steel')
# ------------------------------------------------ supply lead of the ballast, taped to the front harness
FL=[np.array(q) for q in next(l['path'] for l in json.load(open('/home/user/w/src2/spec/lines.json')) if l['id']=='front_harness_left')]
fs=spline(FL,8);kk=int(np.argmin(np.abs(fs[:,1]-1.6)));T1=fs[kk];dt=fs[kk+1]-fs[kk-1];dt/=np.linalg.norm(dt);up=np.array([0,0,1.])-dt*dt[2];up/=np.linalg.norm(up)
b1=pt(FB,*G1);sid=np.cross(dt,up)
way=[b1+db*.4,b1+db*1.2,(59.75,18.9,-4.9),(59.45,15.4,-5.02),(59.1,12.6,-5.06),(59.0,10.35,-4.96),(59.3,9.35,-5.75),(60.5,7.2,-10.3),(61.5,4.4,-15.4),T1+up*1.22-dt*1.1,T1+up*1.2,T1+up*1.2+dt*.6]
ring=lambda r,h:rod(T1-dt*h,T1+dt*h,r,13)
tp=paint(cut(union([hull(ring(1.12,.95),rod(T1-dt*.95+up*1.2,T1+dt*.95+up*1.2,.36,8)),ring(1.16,.55)]),[ring(.975,2)]),'tapeblk')
put('xenon_ballast_lead',[grommet(b1,db,.62,1.3,.27),cable(way,.26,10,2),tp],'dark')
finish()
# ------------------------------------------------ joints
J={'body.xenon_ballast':None,'xenon_ballast.xenon_igniter':None}
def j(i,a,b,t,p,d,s,**k):J[i]=dict(a=a,b=b,type=t,on='',at=[round(float(v),3) for v in p],dir=[round(float(v),4) for v in d],size=s,src='estimate',**k)
BR='xenon_bracket'
j('body.xenon_bracket.1','body',BR,'face',pt(F0,68.4,22.3,0),N0,[3.4,17.0],open=False,by=[BR+'_bolts'])
j('body.xenon_bracket.2','body',BR,'face',(hx[0],pt(F0,*hx,wb)[1],-7.0),(0,0,1),1.7,open=False,by=[BR+'_bolts'])
for i,(q,l) in enumerate(BP,1):
    j(f'{BR}.bolts.{i}',BR,BR+'_bolts','thread',q,N0,1.7);j(f'body.{BR}_bolts.{i}','body',BR+'_bolts','thread',q-N0*(TH if i<3 else TOP-wb),N0,.6)
j(f'{BR}.xenon_ballast',BR,'xenon_ballast','face',pt(FB,BW/2-.3,BD/2,0),N0,[6.6,6.6],open=False,by=['xenon_ballast_screws'])
j(f'{BR}.xenon_igniter',BR,'xenon_igniter','face',pt(FI,IW/2,ID/2,0),N0,[5.0,4.0],open=False,by=['xenon_igniter_screws'])
for k,(n,h) in enumerate((('xenon_ballast',.16),('xenon_igniter',.22))):
    for i in(1,2):
        q=SCR[2*k+i-1];j(f'{n}.screws.{i}',n,n+'_screws','thread',q+N0*h,N0,1.3);j(f'{BR}.{n}_screws.{i}',BR,n+'_screws','thread',q,N0,.5)
j('xenon_ballast.xenon_igniter.lead','xenon_ballast','xenon_igniter','plug',b2,db,1.3,by='itself')
j('xenon_ballast.lead','xenon_ballast','xenon_ballast_lead','plug',b1,db,1.2,by='itself')
j('front_harness_left.xenon_ballast_lead','front_harness_left','xenon_ballast_lead','weld',T1,dt,1.9,by='itself')
for i,q in JS.items():
    if q['a']=='xenon_igniter':
        e=dict(q);e['on']='';e['at']=[round(float(v),3) for v in an_.at(i)];e.pop('pads',None);e['by']='itself';J[i]=e
json.dump(J,open('/home/user/w/groups/xenon/anchors.json','w'),indent=1)
