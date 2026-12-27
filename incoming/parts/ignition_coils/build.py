import sys,os,json;sys.path.insert(0,'/home/user/w/kit')
from kit import *
import csg
R_='/home/user/w/groups/ignition_coils/'
J1=['valve_cover.ignition_coils.%d'%i for i in(1,2,3,4)];F=float(at(J1[0])[2])          # F = floor of the valley, all four seats lie in it
CP=[at(J1[1]),at(J1[3])];LP=[at(J1[0]),at(J1[2])];WX=float(LP[0][0])                    # coils, lead boots, middle of the plug wells
DEEP='short' not in sys.argv                                                            # "short": without the caps in the wells, for a cover without wells
HEAD=[(.8,8.1),(.8,17.1),(.8,26.1),(.8,35.1)]                                           # middle of the plug wells in the cylinder head
TOP=[(WX,8.07),(WX,17.07),(WX,26.72),(WX,35.67)];LOW=-11.4                              # middle of the wells in the valve cover; lower end of the caps
start('ignition_coils')
UP=np.array((0,0,1.));P=lambda g:paint(g,'plastic');K=lambda g:paint(g,'rubber')
def rr(c,n=12):return disc_outline(c,n)
def sect(c,v0,v1,o,bev=.06,n=16):
    """section given as rounded corners (x, z, radius), from v0 to v1 along the car, beside the point o"""
    return prism(rr([(z,x,r) for x,z,r in c],n),v1-v0,(o[0],o[1]+v0,0),(0,1,0),(0,0,1),bev)
def cap(i,top,coil):
    """plug cap in well i: collar, grips, neck, sleeve over the spark plug. It leans a little where the wells of cover and head are not in one line"""
    if not DEEP:return []
    q1=np.array((*HEAD[i],LOW));q0=np.array((*TOP[i],F-.65));d=(q0-q1)/np.linalg.norm(q0-q1);L=(F-.3-LOW)/d[2];e=q1+d*L
    pr=[(0,0),(.82,0),(.88,.08),(.88,2.1),(.76,2.3),(.55,2.5),(.55,L-3.2),(.64,L-3.0),(.64,L-1.0),(.66,L-.8),(.6,L),(0,L)]
    g=[K(union([rev(pr,q1,d,14),hull(rod(e-d*.25,e,.6,20),Z(F-.02,F+.12,top[0],top[1],.6,20))])-rod(q1-d*.2,q1+d*1.6,.52,12)),paint(rod(q1+d*1.5,q1+d*1.62,.55,18),'bore')]
    x=np.cross((0,1.,0),d);x/=np.linalg.norm(x);y=np.cross(d,x)
    for b in np.arange(8)*math.pi/4:
        w=(x*math.cos(b)+y*math.sin(b))*.63;g.append(K(rod(q1+d*(L-2.95)+w,q1+d*(L-1.05)+w,.08,6)))
    return g
TX,TZ=-.45,-.48                                                                         # the tower that the lead is pushed on
LR,CLX,CLZ=.295,1.72,.36                                                                # lead radius, and where the holder on the coil carries the other lead
BO=[(1.47,-3.5),(1.47,2.28)]                                                            # bolts, from the middle of the seat
def bolt_at(c):return [np.array((x,c[1]+v,F)) for x,v in BO]
T=.42                                                                                   # thickness of the foot
def coil(c,wi):
    o=(0.,float(c[1]));g=[];z0=F+T-.03
    # foot: flat plate with two round ears, wall edge all round
    foot=rr([(-3.05,-.57,.35),(-3.05,1.4,.35),(2.5,-.57,.35),(2.5,1.4,.35)]);pl=lambda q,h,z,b:prism([(a,-b_) for a,b_ in q],h,(o[0],o[1],z),UP,(0,1,0),b)
    g.append(P(union([pl(foot,T,F,.05)]+[pl(rr([(v,x,.72),(v*.8,.6,.6)],28),T,F,.05) for x,v in BO])))
    g.append(P(pl(rr([(-2.7,-.5,.25),(-2.7,.85,.25),(2.3,-.5,.25),(2.3,.85,.25)]),T+.22,F,.06)))
    # wound body with cast resin inside, a parting line round it
    B=[(-.9,-3.0,.1),(1.4,-3.0,.1),(-.72,.02,.42),(.6,.05,.38),(1.12,-1.05,.3),(1.2,-2.0,.25)]
    body=[sect(B,-1.0,1.55,o,.1),sect([(x*1.0+(.07 if x>0 else -.07),z+.07 if z>-2.5 else z,r) for x,z,r in B],-1.32,-.78,o,.07),sect([(x+(.035 if x>0 else -.035),z+.035 if z>-2.5 else z,r) for x,z,r in B],.62,.76,o,.03)]
    # shoulder down to the tower
    t=np.array((TX,o[1],TZ));sh=hull(sect([(-.9,-2.4,.1),(1.2,-2.4,.1),(-.72,.0,.4),(.5,.0,.36),(1.0,-1.1,.3)],1.35,1.6,o,.08),Y(o[1]+1.6,o[1]+2.35,TX,TZ,.86,32),Y(o[1]+1.9,o[1]+2.3,TX+.1,-1.3,.5,16))
    body+=[sh,Y(o[1]+2.3,o[1]+2.62,TX,TZ,.8,32,.76),Y(o[1]+2.5,o[1]+3.4,TX,TZ,.66,28)]
    body.append(hull(Y(o[1]+1.4,o[1]+2.5,TX+.3,-1.2,.2,10),Z(F+.3,F+.5,.0,o[1]+1.4,.2,10),Z(F+.3,F+.5,.0,o[1]+2.3,.2,10)))         # web under the tower
    for v in(-.45,.3,1.05):body.append(hull(*[rod((x,o[1]+v-.07,z),(x,o[1]+v+.07,z),.06,8) for x,z in((1.1,-1.5),(1.72,F+T),(1.0,F+T))]))   # side ribs
    g.append(P(union(body)))
    # iron core in front, stacked sheets with a bright cut edge
    k=o[1];lam=[P(sect([(.35,-2.95,.1),(1.32,-2.95,.1),(.35,-.42,.18),(1.02,-.42,.18),(1.32,-1.2,.15)],-2.02,-1.2,o,.05))]
    for i in range(6):lam.append(paint(sect([(.4,-2.8,.04),(1.38,-2.8,.04),(.4,-.36,.1),(.98,-.36,.1),(1.38,-1.15,.1)],-1.98+i*.12,-1.91+i*.12,o,0,8),'metalblk'))
    lam.append(paint(prism(rr([(-.36,-1.42,.07),(-1.12,-1.42,.07)][:0] or [(.3,-1.36,.08),(.98,-1.36,.08)],8),.1,(0,k,-.27),UP,(1,0,0),.03),'steel'));g+=lam
    # socket for the wire connector
    so=sect([(-1.0,-1.78,.2),(-.02,-1.78,.2),(-1.0,.02,.2),(-.02,.02,.2)],-2.0,-1.1,o,.05);g.append(P(so))
    g+=plug_(o)
    # holder for the lead that passes by
    y0,y1=o[1]-1.24,o[1]-.84;h=union([Y(y0,y1,CLX,CLZ,LR+.13,24),hull(Y(y0,y1,.75,.2,.17,10),Y(y0,y1,CLX-.1,CLZ-.3,.14,10))])
    g.append(P(h-Y(y0-1,y1+1,CLX,CLZ,LR-.012,20)-prism([(-.05,0),(.05,0),(.05,2),(-.05,2)],2,(CLX,y0-.5,CLZ),(0,1,0),(1,0,-1))))
    # rubber boot of the lead on the tower
    pr=[(0,0),(.78,0),(.93,.05),(.98,.13),(.98,.42),(.92,.52),(.86,.6),(.82,.95),(.79,1.05),(.76,2.6),(.7,3.3),(.68,3.45),(.77,3.52),(.79,3.6),(.79,3.8),(.74,3.88),(.52,3.95),(.44,4.05),(.41,4.4),(.36,4.46),(0,4.46)]
    g.append(K(rev(pr,(TX,o[1]+BV,TZ),(-.02,1,0),26)))
    for s in(-1,1):g.append(K(hull(Y(o[1]+BV+.5,o[1]+BV+.6,TX+s*.84,TZ,.09,8),Y(o[1]+BV+3.3,o[1]+BV+3.4,TX+s*.66-.06,TZ,.06,8))))
    g=union(g);hl=[]
    for q in bolt_at(c):hl.append(Z(F-.5,F+1.2,q[0],q[1],.345,20));hl.append(Z(F+T,F+1.7,q[0],q[1],.76,28))
    g=cut(g,hl);sl=[paint(Z(F,F+T+.03,q[0],q[1],.45,20)-Z(F-.5,F+1.2,q[0],q[1],.335,20),'zinc') for q in bolt_at(c)]
    return [g]+sl+cap(wi,TOP[wi],True)
BV=2.68;QX,QZ=-.51,-.95                                                                 # start of that boot; middle of the wire connector
def plug_(o):
    a,b=-4.35,-1.62;q=lambda w,h,r,v0,v1,bev=.04,dx=0,dz=0:sect([(QX+dx+s*(w/2-r),QZ+dz+t*(h/2-r),r) for s in(-1,1) for t in(-1,1)],v0,v1,o,bev,8);G_=lambda g:paint(g,'grey')
    g=union([q(1.26,1.68,.16,a,b),q(1.34,1.5,.14,-3.0,-1.75),hull(q(.62,.2,.08,-3.9,-1.7,.03,0,.8),q(.8,.2,.08,-3.9,-1.7,.03,0,.7))])
    rl=[q(.16,.5,.05,-3.75,-1.9,.03,s*.72,.25) for s in(-1,1)]+[q(.13,.3,.04,-3.55,-2.2,.03,s*.7,-.42) for s in(-1,1)]                        # guide rails on both sides
    lt=[q(.5,.12,.05,-4.1,-2.1,.03,0,.95),q(.62,.16,.06,-4.15,-3.75,.04,0,.95),q(.14,.24,.05,-3.7,-2.0,.02,.36,.85),q(.14,.24,.05,-3.7,-2.0,.02,-.36,.85)]   # latch
    c=[];ce=[]
    for s in(-1,1):
        for i in range(4):
            z=.57-i*.38;c.append(q(.46,.29,.05,a-.2,a+.5,0,s*.285,z));ce.append(paint(q(.5,.33,.05,a+.45,a+.52,0,s*.285,z),'bore'))
    return [G_(cut(union([g]+rl+lt),c))]+ce+[paint(q(.3,.07,.03,-3.62,-3.38,.01,0,1.005),'markw')]
def lead_boot(p,i):
    pr=[(0,0),(1.4,0),(1.45,.05),(1.45,.2),(1.36,.3),(1.36,.5),(1.33,.56),(1.33,.86),(1.27,.93),(1.08,.97),(1.06,1.1),(1.19,1.15),(1.2,1.5),(1.14,1.58),(.96,1.62),(.95,1.82),(1.05,1.88),(1.09,1.95),(1.06,2.82),(1.0,2.95),(.88,3.0),(.52,3.0),(.46,3.06),(.44,3.2),(.38,3.26),(0,3.26)]
    b=at('valve_cover.bolts.1');return [K(rev(pr,p,UP,32)-Z(F-1,F+1.4,b[0],b[1],1.22,28))]+cap(i,(p[0],(p[1]+TOP[i][1])/2),False)

G=[]
for c,l in zip(CP,(1,3)):G+=coil(c,l)
for p,l in zip(LP,(0,2)):G+=lead_boot(p,l)
# high-tension leads: first coil to plug 3, second coil round the back and forward to plug 1
Le=lambda ps,k=5:paint(pipe(ps,LR,12,k),'grey');E=[np.array((TX-.085,c[1]+BV+4.3,TZ)) for c in CP];a,b=LP
G.append(Le([E[0],E[0]+(0,.5,.02),(-.62,b[1]-1.2,-.3),(-.6,b[1]+1.0,-.05),(-.25,b[1]+2.4,.05),(.38,b[1]+2.75,.08),(.85,b[1]+1.95,.12),(b[0],b[1]+.75,.17),(b[0],b[1]+.12,-.12),(b[0],b[1],-.45)]))
c1,c2=CP;G.append(Le([E[1],E[1]+(0,.5,.05),(-.3,c2[1]+8.7,-.15),(.7,c2[1]+10.4,.1),(2.4,c2[1]+11.0,.2),(4.0,c2[1]+10.3,.2),(4.65,c2[1]+8.6,.2),(4.2,c2[1]+6.3,.25),(3.1,c2[1]+3.0,.5),(2.0,c2[1]+.6,.42),(CLX,c2[1]-1.04,CLZ),(1.7,c2[1]-3,-.18),(1.68,c2[1]-4.6,-.18),(1.64,b[1]+1.3,.22),(1.62,b[1]-2,.4),(1.68,c1[1]+3,.4),(CLX,c1[1]-1.04,CLZ),(1.6,c1[1]-3,.42),(1.3,a[1]+3.2,.46),(1.08,a[1]+1.0,.22),(a[0],a[1]+.15,-.12),(a[0]-.03,a[1]-.05,-.45)]))
# wire loom: joint with the engine harness, one long run beside the coils, two tails to the connectors
JH=at('ignition_coils.ignition_harness_branch');JF=at('ignition_coils.ignition_harness_branch_fittings')
N=np.array((.93,-.363,0));N/=np.linalg.norm(N);TT=np.cross(UP,N);m0=JF+TT*-.09;m0[2]=JH[2]
bx=lambda w,h,s0,s1,r,bev,dz=0:prism(rr([(i*(h/2-r),k*(w/2-r),r) for i in(-1,1) for k in(-1,1)],8),s1-s0,m0+N*s0+UP*dz,N,UP,bev)
G.append(P(union([bx(1.34,.86,-.2,.5,.08,.03),bx(1.56,1.3,.235,1.5,.16,.05),bx(1.68,1.42,.75,.95,.18,.04),bx(1.0,.9,1.45,1.8,.2,.08),bx(.6,.16,.3,1.2,.05,.03,.7)])))
def tape(ps,r,k=8,n=10,mat='tapeblk',w=.84):
    q=spline(ps,k);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];s=np.arange(0,L[-1],w/3);q=np.stack([np.interp(s,L,q[:,i]) for i in range(3)],1)
    return paint(pipe(q,lambda t:r*(1+.05*(1 if round(t*(len(q)-1))%3==0 else -.4)),n,1,True),mat)
RX,RZ=2.74,-1.92;e=m0+N*1.6
G.append(paint(pipe([e-N*.3,e+N*.35,(2.72,e[1]-1.3,-1.8),(RX,c2[1]+5.5,RZ),(RX,c2[1]+2,RZ),(RX,c2[1]-3,RZ),(RX,b[1]+1,RZ),(RX,c1[1]+4,RZ),(RX,c1[1],RZ),(RX,c1[1]-3.4,RZ),(2.62,c1[1]-4.9,-1.98),(1.9,c1[1]-6.05,-1.9),(.85,c1[1]-6.0,-1.6),(.0,c1[1]-5.3,-1.35),(-.3,c1[1]-4.5,-1.15),(-.32,c1[1]-3.8,-1.1)],.33,12,4),'tapeblk'))
G.append(tape([(RX,c2[1]-2.6,RZ),(2.62,c2[1]-4.4,-1.85),(1.9,c2[1]-5.55,-1.75),(.85,c2[1]-5.65,-1.5),(.0,c2[1]-5.2,-1.35),(-.3,c2[1]-4.5,-1.15),(-.32,c2[1]-3.8,-1.1)],.27))
for c in CP:G.append(paint(rod((RX,c[1]-2.9,RZ),(RX,c[1]-1.9,RZ),.41,16),'tapeblk'))
add('ignition_coils',G,'plastic',36,.009)
S=[]
for c in CP:
    for q in bolt_at(c):
        s=q+UP*T;S+=[bolt(s+UP*.03,(0,0,1),.54,mat='steel'),paint(union([Z(F-.8,s[2]+.06,q[0],q[1],.3,16),Z(F-.95,F-.8,q[0],q[1],.22,16,.3)]),'steel')]
add('ignition_coils_bolts',S,'steel')
finish()
A={}
def j(i,a,b,t,p,d,s,**k):A[i]={'a':a,'b':b,'type':t,'on':'','at':[round(float(x),3) for x in p],'dir':[float(x) for x in d],'size':s,**k}
old={i:dict(anchors.JOINTS[i]) for i in J1};n='ignition_coils'
for i,k in enumerate(J1):
    e=old[k];x=dict(open=False) if i%2 else {}
    j(k,'valve_cover',n,e['type'],at(k),(0,0,1),e['size'],src='estimate',by=[n+'_bolts'] if i%2 else 'itself',**x)
i=0
for c in CP:
    for q in bolt_at(c):
        i+=1;j(f'valve_cover.{n}_bolts.{i}','valve_cover',n+'_bolts','thread',q,(0,0,1),.6,src='photo');j(f'{n}.bolts.{i}',n,n+'_bolts','thread',q+UP*T,(0,0,1),1.5,src='photo')
json.dump(A,open(R_+'anchors.json','w'),indent=1)
