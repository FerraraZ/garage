import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('pulsation_damper')
A=lambda *p:np.array(p,float);Zu=A(0,0,1.);F=A(0,-1.,0)
def unit(v):return v/np.linalg.norm(v)
def ay(q,h,y,bev=0):return prism(q,h,(0,y,0),(0,-1,0),(1,0,0),bev)     # outline (x,z), from y to the front
def az(q,h,z,bev=0):return prism(q,h,(0,0,z),(0,0,1),(1,0,0),bev)      # outline (x,y), up
def ax(q,h,x,bev=0):return prism(q,h,(x,0,0),(1,0,0),(0,1,0),bev)      # outline (y,z), along +x
def fillet(q,r,n=4):
    """outline with rounded corners; r one radius or one per corner"""
    q=[A(*p) for p in q];N=len(q);r=[r]*N if np.isscalar(r) else r;o=[]
    for i in range(N):
        if r[i]<=0:o.append(tuple(q[i]));continue
        a,b,c=q[i-1],q[i],q[(i+1)%N];u,v=unit(a-b),unit(c-b);t=math.acos(max(-1,min(1,u@v)));l=min(r[i]/math.tan(t/2),.49*np.linalg.norm(a-b),.49*np.linalg.norm(c-b));R=l*math.tan(t/2)
        m_=b+unit(u+v)*R/math.sin(t/2);s=b+u*l-m_;e=b+v*l-m_;w=math.acos(max(-1,min(1,(s@e)/(R*R))))
        for k in range(n+1):f=k/n;o.append(tuple(m_+(s*math.sin((1-f)*w)+e*math.sin(f*w))/math.sin(w)))
    return o
foot=at('body.pulsation_damper');B=at('pulsation_damper_stay.bolt');ZR=float(foot[2]);YP=float(B[1])            # YP: back of the plate, face of the stay
hA,fA,dA=at('pulsation_damper.fuel_feed_hose_front'),at('pulsation_damper.fuel_feed_hose_front_fittings'),axis('pulsation_damper.fuel_feed_hose_front_fittings')
hB,fB,dB=at('pulsation_damper.fuel_feed_hose_rear'),at('pulsation_damper.fuel_feed_hose_rear_fittings'),axis('pulsation_damper.fuel_feed_hose_rear_fittings')
T=.2;C=A(-36.45,YP-T,-21.75)                      # middle of the housing on the front of the plate
Z='zinc'
# ================================================= damper: housing, crimp of the diaphragm, spring cap with its adjuster
hs=paint(rev([(0,-.05),(1.42,-.05),(1.42,.05),(1.35,.12),(1.35,2.55),(1.42,2.72),(1.6,2.8),(1.6,2.9),(0,2.9)],C,F,48),Z)
cr=paint(rev([(0,2.78),(1.86,2.78),(1.95,2.85),(1.95,3.2),(1.88,3.3),(1.68,3.32),(1.66,3.22),(1.5,3.2),(0,3.2)],C,F,56),Z)
gr=paint(rev([(0,2.95),(1.97,2.95),(1.985,3.0),(1.97,3.05),(0,3.05)],C,F,56),'steel')
cp=paint(rev([(0,3.1),(1.52,3.1),(1.5,3.3),(1.44,3.38),(1.4,4.2),(1.3,4.42),(1.08,4.6),(.86,4.68),(.62,4.68),(.58,4.62),(0,4.62)],C,F,48),Z)
scr=paint(rev([(0,4.5),(.42,4.5),(.42,4.74),(.36,4.8),(.27,4.8),(.27,5.15),(.22,5.22),(0,5.22)],C,F,24)-place(M.cube((.09,.6,.2),True),C+F*5.24,F),'steel')
# ================================================= pipes with the bead for the quick connectors
def tube(ps,p,d,h,low,tip,n=18):
    """fuel pipe: way ps, straight end through the connector (axis p,d) from low to tip, thin end inside the plastic hose h"""
    q=lambda k:p+d*k;c=np.array(spline(ps,7));c=np.vstack([c,q(tip)])
    a=[pipe(c,.4,n,raw=True)]
    k=low;a.append(rev([(0,-.17),(.4,-.17),(.56,-.1),(.6,-.03),(.6,.03),(.56,.1),(.4,.17),(0,.17)],q(k),d,24))
    return a
kA=(C[2]+1.0-fA[2])/dA[2];rA=fA+dA*kA                                  # A stands straight in the housing, in line with its connector
tA=tube([rA,fA-dA*3.0,fA-dA*1.6],fA,dA,hA,-1.45,-.72)
yb=YP+.86;tB=tube([A(C[0],YP-T-.6,C[2]),A(C[0],YP-T,C[2]),A(C[0],YP+.35,C[2]),A(C[0],yb-.23,C[2]+.24),A(C[0],yb,C[2]+.85),A(C[0]-.02,yb,C[2]+2.4),fB-dB*1.3,fB-dB*.9],fB,dB,hB,-.72,-.2)
ds=axis('pulsation_damper.fuel_feed_hose_rear');tB+=[hull(ball(fB-dB*.25,.27,10),ball(hB-ds*.05,.27,10)),rod(hB-ds*.05,hB+ds*.5,.29,14)]      # thin end in the hose
col=[rev([(0,-.2),(.64,-.2),(.6,.06),(.46,.16),(0,.16)],rA+dA*.36,dA,24)]                         # brazed collars
col.append(rev([(0,-.05),(.72,-.05),(.72,.1),(.5,.24),(0,.24)],A(C[0],YP,C[2]),-F,24))
S=paint(union(tA+tB+col),'steel')
# ================================================= stamped plate
x0,x1=C[0]-1.35,float(B[0])+.98;zt,zb=float(B[2])+.95,C[2]-1.55
o=fillet([(x0,zb),(x1,zb),(x1,zt),(x1-1.75,zt),(x1-2.0,zt-.55),(C[0]+.55,zt-.55),(C[0]+.3,zt-.15),(C[0]-.85,zt-.15),(x0,C[2]+.7)],[.4,.45,.35,.3,.2,.2,.25,.3,.5])
pl=[ay(o,T,YP,.03)]
pl.append(ax([(YP-.02,zb+.14),(YP-.02,zb),(YP-.55,zb-.0),(YP-.6,zb+.05),(YP-.6,zb+.15),(YP-.55,zb+T),(YP-T-.1,zb+T),(YP-T,zb+T+.1)],2.75,x0+.45))      # folded lower edge
pl.append(hull(ball((x1-1.05,YP-T,C[2]-.95),.1,8),ball((C[0]+1.5,YP-T,C[2]-1.12),.1,8)))
L=B+A(.0,0,-1.75)                                 # locating hole under the bolt
slot=lambda y0,y1,r,e:hull(Y(y0,y1,L[0],L[2]-e,r,14),Y(y0,y1,L[0],L[2]+e,r,14))
pl=cut(union(pl),[Y(YP-1,YP+.1,B[0],B[2],.36,18),slot(YP-1,YP+.1,.3,.12)])
bores=[rod(fA-dA*2,fA+dA*.5,.27,12),rod(fB-dB*1.4,fB-dB*.25,.2,12),hull(ball(fB-dB*.25,.2,10),ball(hB-ds*.05,.2,10)),rod(hB-ds*.05,hB+ds*.8,.2,12)]
add('pulsation_damper',[cut(union([hs,cr,gr,cp,scr,paint(pl,Z),S]),bores)],Z)
# ================================================= upright stay on the rail with the weld nut
D_='bodydk';t=.22;xa,xb=float(foot[0])-2.3,float(foot[0])+2.3
w=fillet([(xa,ZR+.0),(xb,ZR+.0),(xb+.45,ZR+1.15),(x1-1.95,ZR+1.6),(x1-.15,ZR+2.4),(x1-.15,zt-.1),(x1-1.75,zt-.1),(x1-1.75,C[2]-1.75),(C[0]-.5,ZR+3.55),(xa+1.2,ZR+3.0),(xa,ZR+1.3)],[0,0,.5,.8,.7,.5,.4,.7,1.5,1.0,.6])
st=[ay(w,t,YP+t)]
ft=az(fillet([(xa,YP+t-.02),(xa,foot[1]-.75),(xb,foot[1]-.75),(xb,YP+t-.02)],[0,.45,.45,0]),t,ZR)
st.append(ft)
fil=lambda x:ax([(YP+.05,ZR+.1),(foot[1]-.45,ZR+.1),(foot[1]-.45,ZR+t),(YP+.05,ZR+.95)],.22,x)                    # pressed gussets
st+=[fil(xa+.9),fil(xb-1.12),Y(YP+t-.03,YP+.03,0,0,.01,3).translate((float(foot[0]),0,ZR+.5))]
bead=hull(ball((xa+1.0,YP+.0+t,ZR+1.8),.16,8),ball((C[0]-.4,YP+t,ZR+2.55),.16,8));st.append(bead)
st.append(rod((L[0],YP+.1,L[2]),(L[0],YP-T-.12,L[2]),.22,14,.17))                                                 # locating pin
n0=B-F*t;nut_=union([rod(n0+F*.03,n0-F*.52,.6,6),rod(n0+F*.03,n0-F*.1,.72,18)])
spots=[rod((x,foot[1]-.1,ZR+t-.03),(x,foot[1]-.1,ZR+t+.02),.24,12) for x in(xa+.5,float(foot[0]),xb-.5)]              # spot welds
add('pulsation_damper_stay',[cut(union(st+spots+[paint(nut_,'steel')]),[rod(B+F*.5,B-F*1.5,.31,16)])],D_)
p=B+F*T;add('pulsation_damper_bolt',[bolt(p,F,.56,washer=1.4),paint(rod(p-F*.02,B-F*.95,.3,14),'steel'),paint(rod(B-F*.94,B-F*1.08,.3,14,.22),'steel')],'zinc')
finish()
