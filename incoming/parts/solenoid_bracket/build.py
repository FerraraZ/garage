import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('solenoid_bracket')
A=lambda *p:np.array(p,float);Zu=A(0,0,1.);unit=lambda v:np.array(v,float)/np.linalg.norm(v)
P,K='plastic','metalblk'
S,SN=at('valve_cover.solenoid_bracket'),axis('valve_cover.solenoid_bracket')
n1,d1=at('solenoid_bracket.wastegate_valve_hose'),axis('solenoid_bracket.wastegate_valve_hose')
n2,d2=at('solenoid_bracket.wastegate_vent_hose'),axis('solenoid_bracket.wastegate_vent_hose')
pc,pd=at('solenoid_bracket.wastegate_valve_lead_fittings'),axis('solenoid_bracket.wastegate_valve_lead_fittings')
BO=at('solenoid_bracket.bolts.1')
def rr(a0,a1,b0,b1,r,n=3):
    o=[]
    for cx,cy,t in((a1-r,b0+r,-90),(a1-r,b1-r,0),(a0+r,b1-r,90),(a0+r,b0+r,180)):
        o+=[(cx+r*math.cos(math.radians(t+90*k/n)),cy+r*math.sin(math.radians(t+90*k/n))) for k in range(n+1)]
    return o
def box(p,ax,up,l,h,w,r=.1,bev=0):
    """rounded bar from p along ax, length l, h along up, w across"""
    return prism(rr(-h/2,h/2,-w/2,w/2,r),l,p,ax,up,bev)
# frame of the coil: ax to the ports, fr to the front
ax=unit((d2[0],d2[1],0));fr=np.cross(ax,Zu);R=.84;T=.16
C=n2-ax*((n2[0]-.98)/ax[0])+fr*.32;C[2]=S[2]-1.7           # right end of the coil on its axis
q=lambda s,f=0,h=0:C+ax*s+fr*f+Zu*h
L=2.95
# ================================================= coil in its steel can: rolled ends, flat on top under the bracket
pr=[(0,0),(R-.12,0),(R-.03,.04),(R,.12),(R,.26),(R-.05,.31),(R-.05,L-.31),(R,L-.26),(R,L-.12),(R-.03,L-.04),(R-.12,L),(0,L)]
coil=[paint(rev(pr,q(-L),ax,40),'bodydk')]
dot=paint(rod(q(-1.15)+unit(fr*.93+Zu*.36)*(R-.12),q(-1.15)+unit(fr*.93+Zu*.36)*(R-.035),.19,16),'markw')
# ================================================= valve head with its two ports
hd=[rev([(0,-.05),(R-.02,-.05),(R-.02,.09),(R-.1,.13),(0,.13)],q(0),ax,36)]
hd+=[box(q(.1,0,.73),ax,Zu,1.36,2.28,1.36,.16,.05)]                                    # tall block
hd+=[box(q(.24,0,.73),ax,Zu,.14,2.4,1.48,.18),box(q(1.16,0,.73),ax,Zu,.14,2.4,1.48,.18)]          # welded cover flanges
for f in(-.36,.36):hd.append(box(q(.45,f,1.7),ax,Zu,.75,.44,.1,.03))                  # ribs on the roof
for f in(-1,1):                                                                          # snap legs over the rolled edge of the can
    hd.append(box(q(-.42,f*(R-.02),0),ax,Zu,.8,.5,.14,.04));hd.append(box(q(-.42,f*(R+.03),0),ax,Zu,.14,.5,.2,.04))
def port(p,d,back,r=.415):
    g=[rod(p-d*back,p-d*.12,.62,24,.56),rod(p-d*.14,p-d*.03,.56,24,.5)]
    g.append(rev([(0,-.1),(r+.02,-.1),(r,.15),(r,.5),(r+.035,.56),(r+.035,.62),(r-.03,.8),(r-.03,1.1),(r+.035,1.16),(r-.08,1.36),(0,1.36)],p,d,20))
    return g
hd+=port(n1,d1,.62)+port(n2,d2,.75)
dr=[rod(p+d*.2,p+d*1.6,.24,16) for p,d in((n1,d1),(n2,d2))]          # bores of the ports
ln=[paint(rod(p+d*.18,p+d*.24,.26,16),'bore') for p,d in((n1,d1),(n2,d2))]
hd=cut(union(hd),dr)
# ================================================= terminal housing: from the closed end of the coil forward to the connector
e=q(-L);xc=pc[0]+.035;zc=pc[2]+.01;W_,H_=1.69,1.33;w=.13
sh=box(A(xc,pc[1]+1.62,zc),pd,Zu,1.6,H_+2*w,W_+2*w,.2)
end=rev([(0,-.34),(R-.2,-.34),(R-.08,-.26),(R-.04,-.1),(R-.04,.06),(0,.06)],e,ax,36)
ya=pc[1]+1.45
arm=hull(box(A(xc,ya-.02,zc),(0,1,0),Zu,.05,1.2,1.5,.15),box(A(xc+.22,e[1]-.05,zc-.12),(0,1,0),Zu,.05,1.05,1.05,.15))
arm=union([arm,hull(box(A(xc+.2,e[1]-.3,zc-.12),(0,1,0),Zu,.35,1.05,1.05,.15),box(e-ax*.3+Zu*.1,ax,Zu,.2,1.0,.9,.15))])
tx=[box(A(xc,pc[1]+.62,zc),pd,Zu,.12,H_+2*w+.1,W_+2*w+.1,.22),box(A(xc,pc[1]+1.62,zc),pd,Zu,.12,H_+2*w+.06,W_+2*w+.06,.2)]
for x in(-.62,.62):tx.append(box(A(xc+x,pc[1]+1.5,zc+H_/2+w),pd,Zu,.95,.12,.09,.03))                      # guide ribs for the lock
tx.append(hull(box(A(xc,pc[1]+.4,zc+H_/2+w),pd,Zu,.05,.2,.5,.04),box(A(xc,pc[1]+.12,zc+H_/2+w),pd,Zu,.03,.06,.5,.02)))      # lock nose
hole=box(A(xc,pc[1]+.36,zc),pd,Zu,2,H_,W_,.1);liner=paint(box(A(xc,pc[1]+.39,zc),pd,Zu,.04,H_+.06,W_+.06,.1),'bore')
con=union([paint(cut(union([sh,arm,end]+tx),[hole]),P),liner]+[paint(box(A(xc+x,pc[1]+.4,zc),pd,Zu,.24,.2,.07,.02),'brass') for x in(-.3,.3)])
# ================================================= stamped bracket: tab flat on the cover, bend, shelf over the coil with turned-down edges
u=unit(np.cross(Zu,SN));u=u if u[0]>0 else -u;v=np.cross(u,SN);v=v if v[2]>0 else -v
tb=lambda a,b,h=0:S+u*a+v*b+SN*h                                                       # on the tab: right, up, out
b0=float((BO-S)@u);bz=float((BO-S)@v)
zs=q(0,0,R-.03)[2]                                                                       # underside of the shelf
drop=S[2]-zs;rb=.24
arcp=lambda r:[(-drop+T+rb-r*math.cos(t),T+rb-r*math.sin(t)) for t in np.linspace(math.pi/2,0,7)]     # (up, out)
prof=[(1.6,0),(1.6,T)]+arcp(rb)+[(-drop+T,.5),(-drop,.5)]+arcp(rb+T)[::-1]
aw=(-1.35,3.05)
bent=prism([(a,b) for a,b in prof],aw[1]-aw[0],S+u*aw[0],u,v)
# prism() measures across as d x up: turn it to the front where needed
if np.cross(u,v)@SN<0:bent=prism([(a,-b) for a,b in prof],aw[1]-aw[0],S+u*aw[0],u,v)
rt=.8
tabcut=prism([(y,-x if np.cross(SN,v)@u<0 else x) for x,y in disc_outline([(b0,bz,rt),(b0-.2,-1.2,.9),(b0+.42,-1.35,.9)],28)],3,S-SN*1,SN,v)
bent=bent^tabcut
# plan of the shelf: s along the coil, f to the front
F1=.6
back=[S+SN*(T+rb+.05)+u*a for a in(b0+1.32,b0-1.1)]
bk=[(float((p-C)@ax),float((p-C)@fr)) for p in back]
pl=[(-L-.2,F1),(-.12,F1),(-.12,-.1),(-.3,-.35)]+bk
pz=lambda pts,h,z,bev=0:prism([(s,f) for s,f in pts] ,h,(C[0],C[1],z),(0,0,1),ax,bev)
sg=np.cross(Zu,ax)@fr;pl_=[(s,f*sg) for s,f in pl]
shelf=(m.CrossSection([pl_ if m.CrossSection([pl_]).area()>0 else pl_[::-1]]).offset(-.1,m.JoinType.Round,2,12).offset(.1,m.JoinType.Round,2,12)).to_polygons()[0]
shelf=pz([tuple(k) for k in shelf],T,zs)
# turned-down front edge, cut out in an arc over the middle of the coil; short one at the right
def lip(p,along,out,l,h):
    r=.12;o=[(-r-.1,T),(0,T)]+[(( r+T)*math.sin(t),(r+T)*math.cos(t)-r) for t in np.linspace(0,math.pi/2,5)][1:]+[(r+T,-h),(r,-h)]+[(r*math.sin(t),r*math.cos(t)-r) for t in np.linspace(math.pi/2,0,4)]+[(-r-.1,0)]
    c=np.cross(along,out);return prism([(a,b*(1 if c[2]>0 else -1)) for a,b in o],l,p,along,out)
fl=lip(q(-L-.18,F1-.1,0)*A(1,1,0)+Zu*zs,ax,fr,L+.05,.36)
s0=-L/2+.1
arc_=rod(q(s0,F1-.4,-.32)*A(1,1,0)+Zu*(zs-.62),q(s0,F1+.6,0)*A(1,1,0)+Zu*(zs-.62),.58,28)
fl=cut(fl,[arc_]);
br=[bent,shelf,fl]
em=lambda s,f,h:q(s,f)*A(1,1,0)+Zu*(zs+T+h)
br.append(hull(rod(em(s0-.38,-.02,-.05),em(s0-.38,-.02,.09),.36,20,.24),rod(em(s0+.38,-.02,-.05),em(s0+.38,-.02,.09),.36,20,.24)))     # pressed pad
br=cut(union(br),[rod(BO-SN*.6,BO+SN*(T+1),.33,20)])
g=union([paint(hd,P),con]+coil+[dot]+ln)
g=union([g,paint(br,K)])
add('solenoid_bracket',g,P)
b=BO+SN*T
add('solenoid_bracket_bolts',[bolt(b,SN,.55,washer=1.34),paint(rod(b+SN*.02,BO-SN*.55,.29,14),'steel'),paint(rod(BO-SN*.54,BO-SN*.68,.29,14,.21),'steel')],'zinc')
finish()
