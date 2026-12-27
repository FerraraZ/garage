"""Fresh-air duct: blow-moulded pipe from the port of the air cleaner case up over the bend to the open mouth, closed resonator pushed into its collar, lug with rubber grommet, bolt.
All places on neighbours come from the joints. cm, x+ driver's side, y+ rear, z+ up"""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
from scipy.interpolate import splprep,splev
start('fresh_air_duct')
A3=lambda *v:np.array(v,float);unit=lambda v:np.array(v,float)/np.linalg.norm(v);Z3=A3(0,0,1)
WALL=.28
port=at('air_box.fresh_air_duct');lug=at('body.fresh_air_duct')
# ---------------- port of the case: socket of radius SR round DC along DD, 1.45 deep, its rim lower on the side where the duct bends up
DD=unit((.76,.46,.46));DC=port+DD*.55;SR=4.43;RB=basis(DD,(0,0,1));FIT=SR-.035
def smooth(ps,s,n,w=None):
    t,_=splprep(np.array(ps,float).T,s=s,k=3,w=w);p=np.array(splev(np.linspace(0,1,1500),t)).T;L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
    q=np.linspace(0,L[-1],n);return np.c_[[np.interp(q,L,p[:,i]) for i in range(3)]].T,q
def frames(p,x0):
    """tangents and a cross axis carried along without twist"""
    T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];X=[];x=np.array(x0,float)
    for t in T:x=unit(x-t*(x@t));X.append(x)
    return T,np.array(X)
def rounds(p,T,X,r,n):
    a=np.arange(n)*2*math.pi/n;Y_=np.cross(T,X);return [c+k*(np.cos(a)[:,None]*x+np.sin(a)[:,None]*y) for c,x,y,k in zip(p,X,Y_,r)]
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
# ---------------- middle line: straight out of the port, then up, over the bend and down to the mouth
way=[DC+DD*.6,DC+DD*1.1,(46.55,.1,-16.3),(47.35,.25,-13.6),(47.9,1.0,-10.6),(48.85,2.5,-7.9),(50.7,4.35,-6.2),(53.1,5.45,-5.3),(55.4,5.05,-5.25),(57.3,3.3,-5.85),(58.15,.6,-6.85),(58.35,-2.0,-8.2),(58.5,-4.5,-9.75),(58.62,-6.85,-11.3)]
N=34;c,s=smooth(way,.35,N,[12,8]+[1]*11+[4]);LEN=s[-1];T,Xf=frames(c,RB[:,0])
rad=lambda s:4.15-.72*ss(s/4.2)+.12*np.exp(-((s-9.5)/3.5)**2)-.2*ss((s-10)/6)+.24*ss((s-(LEN-1.5))/1.5)
n=40;turn=lambda h,r:[DC+DD*h+v for v in (r*(np.cos(np.arange(n)*2*math.pi/n)[:,None]*RB[:,0]+np.sin(np.arange(n)*2*math.pi/n)[:,None]*RB[:,1]),)][0]
prof=[(-1.38,FIT-.14),(-1.24,FIT),(-.82,FIT),(.05,4.32)]
use=[i for i in range(N) if i not in(1,3)]      # wide spacing where the pipe turns out of the port, so the inner side of the turn stays smooth
outer=loft([turn(*q) for q in prof]+rounds(c[use],T[use],Xf[use],rad(s)[use],n))
ci=np.r_[c[:-1],[c[-1]+T[-1]*.4]];pick=[0,2,4,5,6,8,10,12,14,15,16,17,18,19,20,21,22,24,26,28,31,33]
m_=18;ti=np.arange(m_)*2*math.pi/m_;tin=lambda h,r:DC+DD*h+r*(np.cos(ti)[:,None]*RB[:,0]+np.sin(ti)[:,None]*RB[:,1])
inner=loft([tin(-1.6,FIT-.14-WALL+.06),tin(-.82,FIT-WALL),tin(.05,4.32-WALL)]+rounds(ci[pick],T[pick],Xf[pick],(rad(s)-WALL)[pick],m_))
def bead(k,h,w,m=n):
    """moulded ring round the pipe at station k"""
    i=int(np.argmin(abs(s-k)));o=np.array([np.interp(k,s,c[:,j]) for j in range(3)]);r=float(rad(k));R=basis(T[i]);a=np.arange(m)*2*math.pi/m;e=np.cos(a)[:,None]*R[:,0]+np.sin(a)[:,None]*R[:,1]
    return loft([o+T[i]*z+e*(r+q) for z,q in(((-w,-.15),(-w,.0),(-w*.45,h),(w*.45,h),(w,.0),(w,-.15)))])
# stop collar: follows the rim of the socket and lies on it
def collar():
    t=np.arange(n)*2*math.pi/n;h=-.1-.68*np.cos(t-math.radians(15));e=np.cos(t)[:,None]*RB[:,0]+np.sin(t)[:,None]*RB[:,1]
    return loft([DC+(h+z)[:,None]*DD+e*r for z,r in((.015,3.95),(.015,4.92),(.09,5.0),(.27,5.0),(.35,4.9),(.42,3.95))])
seal=rev([(FIT-.1,-1.12),(FIT+.02,-1.05),(FIT+.02,-.95),(FIT-.1,-.88)],DC,DD,n)
body=[outer,collar(),seal,bead(LEN-.22,.13,.2)]
# ---------------- resonator: collar on the bend, two tubes side by side with a web, closed flat end
q0=[(52.35,5.6,-5.2),(51.85,8.0,-4.35),(51.55,10.4,-3.5),(51.52,13,-3.05),(51.55,15.6,-2.9),(51.6,18.4,-2.8)]+[(53.72-2.12*math.cos(a),18.75+2.12*math.sin(a),-2.8) for a in np.radians([30,60,90,120,150])]+[(55.84,18.4,-2.85),(55.78,15.6,-3.1),(55.7,13,-3.45),(55.6,10.45,-3.8)]
cr,sr=smooth(q0,.02,30);LR=sr[-1];Tr,Xr=frames(cr,(1,0,0));RT=1.98;n2=24
end=lambda s:np.where(LR-s<.75,-.75*(1-np.sqrt(np.clip(1-(1-(LR-s)/.75)**2,0,1))),0)
keep=[i for i in range(30) if LR-sr[i]>.9];sx=np.r_[sr[keep],LR-.75,LR-.45,LR-.2,LR-.06,LR]
at_=lambda s,F:np.c_[[np.interp(s,sr,F[:,i]) for i in range(3)]].T
def tr(s):t=at_(s,Tr);return t/np.linalg.norm(t,axis=-1)[...,None]
def xr(s):x=at_(s,Xr);t=tr(s);x=x-t*(x*t).sum(1)[:,None];return x/np.linalg.norm(x,axis=1)[:,None]
res=loft(rounds(at_(sx,cr),tr(sx),xr(sx),RT+end(sx),n2))
sk=np.array([1.2,2.4,3.1,3.8,4.6,5.55,5.72,5.74]);rk=np.array([2.62,2.68,2.47,2.36,2.34,2.32,2.24,1.9])
neck=loft(rounds(at_(sk,cr),tr(sk),xr(sk),rk,n2))
near=lambda y,side:(lambda k:cr[k])(min((i for i in range(30) if (sr[i]>LR/2)==side),key=lambda i:abs(cr[i][1]-y)))
web=[]
for y in(11.6,14,16.4,18.4):a,b=near(y,0),near(y,1);web.append((a+(b-a)*.3,a+(b-a)*.7))
web=[M.hull_points(np.array([v+Z3*z for p in(web[i],web[i+1]) for v in p for z in(-.17,.17)])) for i in range(3)]
e_=cr[-1];et=Tr[-1];ex=unit(np.cross(et,Z3));lid=[hull(rod(e_-ex*1.22-et*.2,e_-ex*1.22+et*.1,.09,8),rod(e_+ex*1.22-et*.2,e_+ex*1.22+et*.1,.09,8))]      # pinch seam across the closed end
body+=[res,neck,*web,*lid]
# push rivet that holds the resonator in the collar
k=np.array([4.75]);pc=at_(k,cr)[0];pt=tr(k)[0];up=unit(Z3-pt*(Z3@pt));up=unit(up-.12*unit(np.cross(pt,up)))
riv=paint(rev([(0,1.8),(.62,1.8),(.62,2.37),(.55,2.46),(.33,2.52),(.3,2.46),(.0,2.46)],pc,up,20),'steel')
# ---------------- lug: flat ear with turned-up edges from the outer side of the bend to the grommet on the body
g0=1.42;G=lug+Z3*g0;TH=.4
ear=[prism(disc_outline([(0,0,1.62),(-(lug[0]-61.6),0,1.45)],30),TH,G,Z3,(1,0,0),.06)]
def slab(a,b,w0,w1,z0,z1,ends=((0,0),(0,0))):return M.hull_points(np.array([(p[0],p[1]+u*w,z+dz) for p,w,dd in((a,w0,ends[0]),(b,w1,ends[1])) for u in(-1,1) for z,dz in((z0,dd[0]),(z1,dd[1]))]))
gz=G[2]
ear.append(slab(A3(61.7,lug[1],0),A3(58.2,lug[1]-1.3,0),1.44,1.7,gz,gz+TH,((0,0),(-.55,.0))))
for u in(-1,1):                                                                                # upright edges, run out into the pipe
    a=A3(64.1,lug[1]+u*1.38,0);b=A3(61.6,lug[1]+u*1.34,0);d=A3(58.2,lug[1]-1.3+u*1.6,0)
    pt3=lambda p,z0,z1:Z(z0,z1,p[0],p[1],.11,8)
    ear+=[hull(pt3(a,gz+.1,gz+TH+.05),pt3(b,gz+.1,gz+TH+.5)),hull(pt3(b,gz+.1,gz+TH+.5),pt3(d,gz-.4,gz+TH+.55))]
ear=cut(union(ear),[Z(gz-1,gz+2,lug[0],lug[1],.78,28)])
body.append(ear)
# ---------------- maker's marks near the mouth: raised frame and letters laid on the round of the pipe
def lay(g,s0,off=0.):
    """bends a flat relief (x across, y back along the pipe, z height) onto the upper side of the pipe round station s0"""
    def f(v):
        v=np.array(v);k=s0-v[:,1];o=np.c_[[np.interp(k,s,c[:,i]) for i in range(3)]].T;t=np.c_[[np.interp(k,s,T[:,i]) for i in range(3)]].T;t/=np.linalg.norm(t,axis=1)[:,None]
        w=np.array([-.1,-.35,1.])-t*(t@np.array([-.1,-.35,1.]))[:,None];w/=np.linalg.norm(w,axis=1)[:,None];x=np.cross(w,t);x*=np.sign(x[:,:1]);r=rad(k);a=v[:,0]/r
        return o+(r+v[:,2])[:,None]*(np.cos(a)[:,None]*w+np.sin(a)[:,None]*x)
    return g.warp_batch(f)
MK=LEN-2.7;bar=lambda x0,y0,x1,y1:lay(M.cube((x1-x0,y1-y0,.12)).translate((x0,y0,-.08)).refine_to_length(.9),MK)
w,h,b=1.45,.98,.06
marks=[bar(-w,h-b,w,h),bar(-w,-h,-w+b,h),bar(w-b,-h,w,h)]
for tx,y,hh in(('>PP<',.47,.42),('BP6J',-.4,.86)):marks.append(lay(text(tx,(0,y,-.02),(0,0,1),(0,1,0),hh,'rubbersh',.07).simplify(.02),MK))
# ---------------- together, then hollow
shell=cut(union(body+marks),[paint(inner,'bore')])
grom=[paint(rev([(.5,.015),(.97,.015),(1.03,.1),(1.03,g0-.09),(.97,g0-.015),(.7,g0-.015),(.7,g0+TH+.015),(1.0,g0+TH+.015),(1.1,g0+TH+.1),(1.1,g0+TH+.3),(1.0,g0+TH+.38),(.5,g0+TH+.38)],lug,Z3,22),'dark')]
TOP=g0+TH+.42
grom+=[paint(rev([(.34,0),(.98,0),(.98,.06),(.55,.06),(.55,TOP-.08),(.92,TOP-.08),(.92,TOP),(.34,TOP)],lug,Z3,20),'zinc')]
# the rubber is squeezed on the ear all round its hole
grom.append(paint(rev([(.6,g0-.05),(.8,g0-.05),(.8,g0+TH+.05),(.6,g0+TH+.05)],lug,Z3,16),'dark'))
o=add('fresh_air_duct',union([shell,riv,*grom]),'rubbersh',ang=46,tol=.012)
o['lines']='fresh_air_duct,fresh_air_duct_resonator';o['line']='fresh_air_duct';o['role']='line';o['sys']='air'
hd=lug+Z3*TOP;b=add('fresh_air_duct_bolt',[bolt(hd,Z3,.58,washer=1.45),rod(lug-Z3*1.2,hd+Z3*.1,.3,14)],'zinc');b['sys']='air'
finish()
