"""Firewall with cowl, tunnel for the gearbox, toe board and front floor: pressed sheet metal, one connected solid named body"""
from start import *
from mathutils.geometry import delaunay_2d_cdt
import pickle
CS=m3.CrossSection;JR=m3.JoinType.Round
F,B=FIRE_F,FIRE_R;T=.25;HW=70.0;RW=70.4                       # right edge of the wall reaches its weld seam at x -70.3
TX,TZ,TR,TN=TUN
# ---------------- flat shapes
def rect(x0,x1,z0,z1,r=0):
    c=CS.square((x1-x0-2*r,z1-z0-2*r)).translate((x0+r,z0+r));return c.offset(r,JR,2,20) if r else c
def disc(x,z,r,n=32):return CS.circle(r,n).translate((x,z))
def slot(a,b,r,n=16):return CS.batch_hull([disc(*a,r,n),disc(*b,r,n)])
def soft(c,r):return c.offset(-r,JR,2,24).offset(2*r,JR,2,24).offset(-r,JR,2,24)
def add(*c):return CS.batch_boolean(list(c),m3.OpType.Add)
# ---------------- pressed panel: outline with beads and embossed pads, each a shape with its height and the width of its shoulder
FR=np.array([0,.15,.36,.64,.85,1.]);HT=np.array([0,.012,.22,.78,.988,1.]);LM=4.7      # LM: longest edge of the mesh
def inside(c,p):
    """distance inside shape c (0 outside)"""
    k=np.zeros(len(p),bool);d=np.full(len(p),1e9)
    for q in c.to_polygons():
        a=np.array(q);b=np.roll(a,-1,0)
        for u,w in zip(a,b):
            e=w-u;L=e@e
            if L<1e-14:continue
            g=p-u;t=np.clip(g@e/L,0,1);d=np.minimum(d,np.hypot(*(g-t[:,None]*e).T))
            s=(u[1]>p[:,1])!=(w[1]>p[:,1])
            if s.any():k[s]^=p[s,0]<u[0]+(p[s,1]-u[1])*e[0]/e[1]
    return np.where(k,d,0)
def split(q,close=True):
    q=[np.array(a,float) for a in q];o=[]
    for a,b in zip(q,q[1:]+q[:1]):
        k=int(np.hypot(*(b-a))//LM)+1;o+=[a+(b-a)*i/k for i in range(k)]
    if not close:return o[:len(o)-(int(np.hypot(*(q[0]-q[-1]))//LM)+1)]+[q[-1]]
    return o
def mesh2(P,E,o):
    """even triangles inside outline o through the given points and edges"""
    p=np.array([tuple(v) for v in P]);x0,y0,x1,y1=o.bounds();g=4.3;G=np.array([(x0+(i+.5*(j%2))*g,y0+j*g*.87) for i in range(int((x1-x0)/g)+2) for j in range(int((y1-y0)/g/.87)+2)])
    e=np.array(E);a=p[e[:,0]];d=p[e[:,1]]-a;L=np.maximum((d*d).sum(1),1e-12);k=inside(o,G)>.8
    for i in np.nonzero(k)[0]:
        t=np.clip(((G[i]-a)*d).sum(1)/L,0,1);k[i]=np.hypot(*(G[i]-a-t[:,None]*d).T).min()>1.3
    P=list(P)+[V((float(x),float(y))) for x,y in G[k]]
    r=delaunay_2d_cdt(P,E,[],0,1e-5);p=np.array([tuple(v) for v in r[0]]);t=np.array(r[2]);return p,t[inside(o,p[t].mean(1))>1e-6]
class Panel:
    def __init__(s,outline,lv=FR):s.lv=lv;s.o=outline;s.f=[];s.br=[]
    def press(s,c,h,w=.9):
        if not c.is_empty():s.f.append((c,h,w))
        return s
    def height(s,p):
        z=np.zeros(len(p))
        for c,h,w in s.f:z+=h*np.interp(inside(c,p)/w,FR,HT)
        return z
    def tin(s):
        P=[];E=[]
        def ring(q,close=True):
            q=split(q,close);n=len(P);P.extend(V((float(x),float(y))) for x,y in q);k=len(q);E.extend((n+i,n+(i+1)%k) for i in range(k if close else k-1))
        for q in s.o.to_polygons():ring(q)
        for c,h,w in s.f:
            for f in s.lv:
                for q in c.offset(-w*float(f),JR,2,24).simplify(.012).to_polygons():
                    if len(q)>2:ring(q)
        x0,y0,x1,y1=s.o.bounds()
        for v in s.br:
            if y0+1e-3<v<y1-1e-3:ring([(x0-1,v),(x1+1,v)],False)
        return mesh2(P,E,s.o)
    def solid(s,m,back,flat=False):
        """m(u,v,h) -> points; back: function height -> height of the other face; flat: the other face gets a plain mesh"""
        p,t=s.tin();h=s.height(p);a=m(p[:,0],p[:,1],h);E={(x[i],x[(i+1)%3]) for x in t for i in range(3)};rim=[(i,j) for i,j in E if (j,i) not in E];n=len(p)
        if flat:
            u=sorted({i for e in rim for i in e});nr={i:k for k,i in enumerate(u)};P=[V(p[i].tolist()) for i in u];R=[(nr[i],nr[j]) for i,j in rim]
            x0,_,x1,_=s.o.bounds()
            pb=p[u]
            for v in s.br:
                q=sorted([k for k in range(len(u)) if abs(p[u[k]][1]-v)<1e-6],key=lambda k:p[u[k]][0])
                if len(q)>1:
                    l=split([p[u[q[0]]],p[u[q[-1]]]],False)[1:-1];k=len(P);P+=[V(z.tolist()) for z in l];c=[q[0]]+list(range(k,k+len(l)))+[q[-1]];R+=list(zip(c,c[1:]))
            pb,tb=mesh2(P,R,s.o);mp=[int(np.hypot(*(pb-p[i]).T).argmin()) for i in u];nb={i:n+mp[k] for k,i in enumerate(u)}
        else:pb,tb,nb=p,t,{i:i+n for i in range(n)}
        hb=back(s.height(pb));f=[tuple(x) for x in t]+[(x[0]+n,x[2]+n,x[1]+n) for x in tb]
        for i,j in rim:f+=[(j,i,nb[i]),(j,nb[i],nb[j])]
        v=np.vstack([a,m(pb[:,0],pb[:,1],hb)]);f=np.array(f);u=np.unique(f);k=np.zeros(len(v),int);k[u]=np.arange(len(u));v=v[u];f=k[f]
        if (np.cross(v[f[:,1]],v[f[:,2]])*v[f[:,0]]).sum()<0:f=f[:,::-1]
        g=M(m3.Mesh64(v,f.astype('uint64')));assert not g.is_empty(),g.status();return g
def along(pts):
    """map for a panel bent along a line in the y,z plane: v = way along the line, h = height off it to its left"""
    q=np.array(pts,float);s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];d=np.diff(q,axis=0);d/=np.hypot(*d.T)[:,None];n=np.c_[-d[:,1],d[:,0]]
    N=np.vstack([n[:1],n[:-1]+n[1:],n[-1:]]);N/=np.hypot(*N.T)[:,None];N/=np.r_[1,(N[1:-1]*n[1:]).sum(1),1][:,None]
    def m(u,v,h):
        u=np.asarray(u,float);y,z,ny,nz=[np.interp(v,s,c) for c in(q[:,0],q[:,1],N[:,0],N[:,1])];return np.stack([u,y+ny*h,z+nz*h],-1)
    return m,s
def bend(pts,k=5):
    """corners (y,z,radius) -> line with round bends"""
    o=[]
    for i,p in enumerate(pts):
        c=np.array(p[:2],float);r=p[2] if len(p)>2 else 0
        if not r:o.append(c);continue
        a=np.array(pts[i-1][:2])-c;b=np.array(pts[i+1][:2])-c;a/=np.linalg.norm(a);b/=np.linalg.norm(b)
        w=math.acos(np.clip(a@b,-1,1));L=r/math.tan(w/2);m=(a+b)/np.linalg.norm(a+b);C=c+m*r/math.sin(w/2);A=c+a*L-C;D=c+b*L-C;W=math.acos(np.clip(A@D/r/r,-1,1))
        for t in np.linspace(0,1,k):o.append(C+(A*math.sin((1-t)*W)+D*math.sin(t*W))/math.sin(W))
    return o
# ---------------- spot welds, plugs
N_=pickle.load(open(ROOT+'/work/neigh.pkl','rb')) if os.path.exists(ROOT+'/work/neigh.pkl') else {}
CLOUD=[v[t].mean(1) for n,(v,t) in N_.items() if n not in('body','subframe','engine_mounts','steering_gear')]+[v for n,(v,t) in N_.items() if n not in('body','subframe','engine_mounts','steering_gear')]
CLOUD=np.vstack(CLOUD) if CLOUD else np.zeros((0,3));CLOUD=CLOUD[(CLOUD[:,1]>53)&(CLOUD[:,1]<84)]
def free(p,r):return not len(CLOUD) or np.linalg.norm(CLOUD-np.array(p,float),axis=1).min()>r
def spot(p,d,m='body'):
    p=np.array(p,float);d=np.array(d,float)/np.linalg.norm(d);return paint(rod(p-d*.08,p+d*.04,.3,8,.22),m)
def plug(p,d,r):
    return paint(rev([(0,-.45),(r*.86,-.45),(r*.86,0),(r*1.14,0),(r*1.14,.06),(r*1.02,.15),(r*.62,.17),(r*.52,.09),(0,.09)],p,d,20),'rubber')
FW=(0,-1,0)
# ---------------- places on the wall where a neighbour's plate lies flat: x0,x1,z0,z1. No bead, weld or plug inside
def around(i,x0,x1,z0,z1):p=at('body.'+i);return(p.x+x0,p.x+x1,p.z+z0,p.z+z1)
PADS=dict(abs=around('abs_unit_body_bracket',-5.7,8.7,-4.9,10.0),fuse=around('fuse_box_bracket',-5.2,5.1,-1.6,2.6),washer=around('washer_tank',-2.1,2.1,-7.6,2.8),clutch=around('clutch_master_cylinder',-4.1,4.1,-3.7,4.0),booster=around('brake_booster',-5.2,5.2,-4.6,4.6))
def clear(x,z,r):return all(not(a-r<x<b+r and c-r<z<d+r) for a,b,c,d in PADS.values())
# ---------------- recess behind the pump motor of the ABS unit
MX,MZ=-49.9,-15.15                                             # axis of the motor
RC=4.75;RD=3.8;RL=.36                                          # wall of the recess from the axis, its depth, bend at its mouth
def recess():
    """(cup behind the wall, cutter): round like the motor, drawn in at the stud of the bracket"""
    p=at('body.abs_unit_body_bracket_bolts.3');c=disc(MX,MZ,RC+RL,88)-disc(p.x,p.z,.9,40)
    q=np.array(max(soft(c,.9).to_polygons(),key=len))-(MX,MZ);e=np.roll(q,-1,0)-q;th=np.arange(88)*2*math.pi/88;R=[]
    for t in th:                                               # radius of the outline in every direction
        d=np.array([math.cos(t),math.sin(t)]);D=d[0]*e[:,1]-d[1]*e[:,0];D=np.where(abs(D)<1e-12,1e-12,D)
        k=(q[:,0]*e[:,1]-q[:,1]*e[:,0])/D;u=(q[:,0]*d[1]-q[:,1]*d[0])/D;R.append(k[(u>=-1e-9)&(u<=1+1e-9)&(k>0)].max())
    R=np.array(R);ring=lambda y,o,f=1.:[(MX+(r-o)*f*math.cos(t),F+y,MZ+(r-o)*f*math.sin(t)) for r,t in zip(R,th)]
    a=np.linspace(0,math.pi/2,5);b=.8;o0=RL;o1=RL+.2
    inn=[(-.3,0)]+[(RL*math.sin(t),RL*(1-math.cos(t))) for t in a]+[(RD-b+b*math.sin(t),o1+b*(1-math.cos(t))) for t in a]
    inn=[p for i,p in enumerate(inn) if i!=1 or p[0]>1e-9]
    inn.insert(1,(0,0))
    rd=lambda y,r:[(MX+r*math.cos(t),F+y,MZ+r*math.sin(t)) for t in th]
    k=[ring(y,o) for y,o in inn]+[rd(RD,2.55),rd(RD+.05,2.42),rd(RD+.2,2.22),rd(RD+.25,2.05)]
    out=[ring(1.5,o0-.7),ring(2.02,o0-.7),ring(2.1,o0-.5),ring(2.4,o0-.29)]+[ring(RD-b+(b+T)*math.sin(t),o1-T+(b+T)*(1-math.cos(t))) for t in a]+[rd(RD+T,2.75),rd(RD+T+.25,2.35)]
    return loft(out),loft(k)
# ================ wall
def wall():
    P=[]                                                       # what stays at y 55.4: the places where parts sit
    ring=lambda i,r:P.append(disc(at(i).x,at(i).z,r))
    P.append(disc(*[at('body.brake_booster')[k] for k in(0,2)],10.2,48))
    def seat(i,m=1.0,mz=None):
        p=at(i);w,h=size(i);mz=m if mz is None else mz;P.append(rect(p.x-w/2-m,p.x+w/2+m,p.z-h/2-mz,p.z+h/2+mz))
    P.extend(rect(*q) for k,q in PADS.items() if k!='booster');seat('body.brake_pipe_joint',1.0,1.2);seat('body.brake_pipe_rear_fittings',1.0,1.2);seat('body.clutch_hose_fittings',1.1,1.3)
    for i,r in(('engine_harness',4.4),('accelerator_cable',2.0),('heater_hose_supply',3.1),('heater_hose_return',3.1),('ac_cooler_pipe_1',2.4),('ac_cooler_pipe_2',2.7),('canister_vapor_pipe',1.9),('fuel_feed_hose_rear_fittings',1.9),('washer_hose',1.8)):ring('body.'+i,r)
    P+=[rect(-80,80,-60,-45.0),disc(TX,TZ,TR+2.3,72),rect(45.4,80,-60,-27.5),rect(-80,-45.4,-60,-25.5),rect(62.0,80,-60,0),rect(55,64,-29,-17),rect(-36.3,-32.5,-60,-40),rect(-31.5,-27.7,-60,-42.7),rect(-38.7,-33,-60,-42),rect(-80,-67.2,-60,0)]
    out=rect(-RW,HW,-47,-3.2);keep=soft(add(*P),.9);low=soft(rect(-80,80,-60,2)-keep,.8)
    w=Panel(out);w.press(low,-.55,1.0)
    arch=disc(TX,TZ,TR+4.6,72)
    mid=soft(rect(-22.6,25.4,-39.2,-12.6)-arch-keep.offset(1.3,JR,2,24),1.2);w.press(mid,-.8,.95)
    bead=lambda a,b,r=1.0,h=-.5,wd=.75:w.press(slot(a,b,r)^low.offset(-1.15,JR,2,24),h,wd)
    for a_,b_ in(((-41.2,-24),(-41.2,-43)),((-37.6,-36.5),(-37.6,-9.6)),((-33.9,-20.8),(-33.9,-9.6)),((-33.9,-30.5),(-33.9,-35.6)),((-41,-6.6),(-20.6,-6.6)),((-7.2,-7.8),(11.6,-7.8)),((29.2,-42.4),(29.2,-23.2)),((33.4,-42.4),(33.4,-25.2)),((37.6,-42.4),(37.6,-25.2)),((33.4,-9.4),(38.8,-9.4)),((37.4,-13.4),(37.4,-16.6)),((46,-6.7),(58.6,-6.7)),((-61,-18.4),(-61,-22.6)),((-64.4,-18.4),(-64.4,-22.6)),((-29,-10),(-21,-10))):bead(a_,b_)
    for s in(1,-1):                                            # below the shelf: crossed flat fields
        w.press(rect(*sorted((s*52.4,s*60.4)),-41.5,-32.2,1.6),-.45,.9)
    g=w.solid(lambda u,v,h:np.stack([u,F-h,v],-1),lambda h:0*h-(B-F),True)
    c=[];a=[]
    # tunnel mouth: hole with a rolled edge
    c.append(loft([[(TX+r*math.cos(t),y,TZ+r*math.sin(t)) for t in np.arange(TN)*2*math.pi/TN] for r,y in[(r+.12,y) for r,y in MOUTH+[(TR,B+1)]]]))
    # brake booster: way through for the push rod and for its four studs, nuts on the rear face
    b=at('body.brake_booster');thru=lambda p,r,n:c.append(rod((p.x,F-.5,p.z),(p.x,B+.5,p.z),r,n));thru(b,1.8,40)
    for i in(1,2,3,4):thru(at(f'body.brake_booster_nuts.{i}'),.45,24)
    # clutch master cylinder: its end goes through, the studs belong to its nuts
    thru(at('body.clutch_master_cylinder.spigot'),1.43,64)
    def hole(i,r):p=at('body.'+i);q=(p.x,F,p.z);c.append(rod((p.x,F+1.7,p.z),(p.x,F-.5,p.z),r,24));a.append(paint(rod((p.x,F+1.72,p.z),(p.x,F+1.64,p.z),r+.03,24),'bore'))
    for i in(1,2):hole(f'clutch_master_cylinder_nuts.{i}',.43);hole(f'fuse_box_bracket_bolts.{i}',.32);hole(f'abs_unit_body_bracket_bolts.{i}',.32)
    hole('abs_unit_body_bracket_bolts.3',.42);hole('washer_tank_bolt.1',.32)
    for i in(1,2):hole(f'brake_pipe_joint_bolts.{i}',.32)
    p=at('body.washer_tank_bolt.1');c.append(rod((p.x,F+1.7,p.z),(p.x,F+.9,p.z),.4,24))      # wider behind the thread: this bolt is longer
    q,k=recess();g=union([g,q]);c.append(k)
    # grommets: rubber ring in a real hole, the line ends in it
    for i,e,r in(('engine_harness',0,3.5),('accelerator_cable',0,1.1),('heater_hose_supply',0,2.2),('heater_hose_return',0,2.2),('ac_cooler_pipe_1',1,1.6),('ac_cooler_pipe_2',1,1.9)):
        p,d=ends_of(i)[e];p=V((p.x,F,p.z));o=REG[i]['od']/2+.02;y=p.y;hp='heater' in i
        q,l=csg.bore(p,FW,r*.8,1.75);c.append(q);a.append(l)
        i0=.7 if hp else o
        a.append(paint(rev([(r*.86,-1.72),(r*.86,-.1),(r,-.06),(r+.06,.1),(r,.33),(r*.9,.44),(r*.8,.58),(max(r*.62,i0+.16),.62),(i0+.12,.68),(i0,.66),(i0,-1.72)],p,FW,24),'rubber'))
        if hp:
            dd=axis('body.'+i);s=V((p.x,55.6,p.z));a.append(paint(rev([(.5,-1.2),(.74,-1.2),(.74,2.1),(.8,2.25),(.7,2.5),(.56,2.5),(.5,2.4)],s,dd,20),'steel'));a.append(paint(rod(s+V((0,.9,.1)),s+V((0,-1.5,-.18)),.6,14),'bore'))
    for i,r,dp in(('canister_vapor_pipe_fittings',.86,.1),('washer_hose_fittings',.86,.1),('fuel_feed_hose_rear_fittings',.72,1.2)):
        q,l=csg.bore((at('body.'+i).x,F,at('body.'+i).z),FW,r,dp);c.append(q);a.append(l)
    # small holes with rubber plugs, weld nuts
    for x,z,r in((-26.4,-15.8,.9),(-44.2,-23.75,.7) ,(27.4,-37.2,.0),(42.4,-34.4,1.1),(-19.6,-33.6,.0),(59.6,-23.2,.8)):
        if r:
            h=float(w.height(np.array([(x,z)]))[0]);p=(x,F-h,z)
            if free(p,r+.5) and clear(x,z,r+.3):a.append(plug(p,FW,r))
    for x in np.arange(-66,67,4.4):                            # welds along the lower edge and round the mouth
        if x<TX-TR-3 or x>TX+TR+3:
            if free((x,F,-46.1),.5):a.append(spot((x,F,-46.1),FW))
    for t in np.radians(np.arange(12,170,12.5)):
        p=(TX+(TR+1.45)*math.cos(t),F,TZ+(TR+1.45)*math.sin(t))
        if free(p,.4):a.append(spot(p,FW))
    for x,z0,z1 in((64.4,-43,-6),(-68.6,-43,-6)):
        for z in np.arange(z0,z1,4.6):
            if free((x,F,z),.4) and clear(x,z,.4):a.append(spot((x,F,z),FW))
    return g,c,a,w,mid
MOUTH=[(TR+.75,F-.02),(TR+.72,F),(TR+.44,F+.07),(TR+.2,F+.22),(TR+.06,F+.44),(TR,F+.75)]
def insulation(mid):
    """felt pad in the recessed middle, held by push clips"""
    o=mid.offset(-1.15,JR,2,24);p=Panel(o,(0,.36,.64,1));b=o.bounds()
    p.press(rect(-90,90,-90,90)^o,.28,.55)
    for x in(-17.5,-9.8,-2.1,5.6,13.3,20.6):p.press(slot((x,-60),(x,0),.42)^o.offset(-1.3,JR,2,24),-.3,.4)
    p.press(slot((-60,-18.4),(60,-18.4),.42)^o.offset(-1.3,JR,2,24),0,.4)
    g=paint(p.solid(lambda u,v,h:np.stack([u,F+.62-h,v],-1),lambda h:0*h-.85,True),'dark');a=[g]
    for x,z in((-13.6,-15.4),(1.8,-15.4),(17.2,-15.4),(1.8,-27.4),(-13.6,-30.2),(17.2,-29.4),(-19.2,-36.6),(22.6,-36.2)):
        if inside(o,np.array([(x,z)]))[0]>.9:a.append(paint(rev([(0,-.6),(.3,-.6),(.3,0),(1.0,0),(1.02,.07),(.8,.16),(.42,.2),(.36,.12),(0,.12)],(x,F+.34,z),FW,18),'plastic'))
    return a
# ================ cowl: front lip, shelf, riser and seal flange
CZ,CY,CT=-2.5,62.2,2.0                                         # top of the shelf, face of the riser, top of the seal flange
def cowl():
    ln=bend([(F,-3.72),(F,CZ,.36),(CY,CZ,.55),(CY,CT,.5),(64.6,CT)]);m,s=along(ln)
    vs=lambda y:float(s[5]+y-(F+.36));L=s[-1];vr=lambda z:float(s[10]+z-(CZ+.55))   # way along the line: shelf at y, riser at z
    c=Panel(rect(-HW,HW,0,L),(0,.36,.64,1));c.br=list(s[1:-1])
    for x0,x1,y0,y1 in((-60.5,-46.5,58.0,60.6),(-43.5,-25,58.6,60.6),(-15.6,3.4,58.6,60.6),(10.8,17.6,58.6,60.6),(25,44,58.6,60.6),(47.4,60.6,58.0,60.6)):c.press(rect(x0,x1,vs(y0),vs(y1),1.0),-.27,.6)
    for x0,x1 in((-60,-42),(-38,-22),(-18,-2),(2,18),(22,38),(42,60)):c.press(rect(x0,x1,vr(-1.3),vr(.7),.75),-.24,.5)
    for q in(1,-1):c.press(rect(*sorted((q*63,q*80)),-2,L+2),-.02,.12)        # end pieces lie one sheet lower
    ck=at('body.clutch_pipe_fittings');c.press(rect(ck.x-1.3,ck.x+1.3,-1,float(s[1]+.12)),-.06,.35)
    g=[c.solid(m,lambda h:0*h-.34,True)]
    i=.3;g.append(prism([(y,z) for y,z in((F+i,-3.72),(F+i,CZ-i),(CY+i,CZ-i),(CY+i,CT-i),(64.3,CT-i),(64.3,-3.9),(B-.1,-3.9),(B-.1,-3.72))],2*HW,(-HW,0,0),(1,0,0),(0,1,0)))
    g.append(prism([(64.26,CT-.3),(64.6,CT-.3),(64.6,-1.2),(64.42,-3.0),(64.26,-3.9)],2*HW,(-HW,0,0),(1,0,0),(0,1,0)))
    a=[];k=[]
    for y,z,h in((63.5,CT,0),):                                # seal: foot, bulb with a hollow end, drawn in at both ends
        rg=[]
        for x,f in((-66.6,.35),(-66.4,.75),(-66,1),(66,1),(66.4,.75),(66.6,.35)):
            rg.append([(x,y+f*u,z-.06+(w+.06)*(.4+.6*f)) for u,w in[(-.62,-.06),(.62,-.06),(.62,.12),(.36,.24),(.38,.42)]+[(.56*math.cos(t),.74+.5*math.sin(t)) for t in np.linspace(-.35,math.pi+.35,8)]+[(-.38,.42),(-.36,.24),(-.62,.12)]])
        a.append(paint(loft(rg),'rubber'))
    for x in(-52,-31,-8,13,32,53):                             # drain slots at the foot of the riser
        o=[(x+e*1.5,y) for e in(-1,1) for y in(61.05,)];n=prism(CS.batch_hull([disc(*o[0],.3,12),disc(*o[1],.3,12)]).to_polygons()[0],2,(0,0,CZ-1.1),(0,0,1),(1,0,0))
        k.append(n);a.append(paint(M.cube((3.8,.8,.12)).translate((x-1.9,60.65,CZ-1.16)),'bore'))
    hc=at('body.hood_release_cable_fittings.2')
    q,l=csg.bore((hc.x,CY,hc.z),FW,.62,.08);k.append(q);a.append(l)
    for x,y,r in((-44.9,59.7,.85),(45.7,59.7,.85),(20.6,60.2,.7),(-62.0,57.2,.6)):
        if free((x,y,CZ),r+.3):a.append(plug((x,y,CZ),(0,0,1),r))
    for x in np.arange(-61,62,4.4):
        for p,d in(((x,F,-3.27),FW),((x,CY,1.12),FW),((x,57.4,CZ),(0,0,1))):
            if free(p,.42):a.append(spot(p,d))
    for q in(1,-1):
        for y in(57.0,59.0,60.8):
            if free((q*63.9,y,CZ-.02),.4):a.append(spot((q*63.9,y,CZ-.02),(0,0,1)))
        a.append(prism([(57.9,CZ-.15),(58.1,CZ+.2),(61.4,1.1),(CY+.15,1.35),(CY+.15,CZ-.15)],.26,(q*62.4-.13,0,0),(1,0,0),(0,1,0)))    # gusset of the end piece
        a.append(prism([(58.2,CZ-.1),(CY+.1,CZ-.1),(CY+.1,CZ+.16),(58.2,CZ+.16)],.9,(q*62.4-(.9 if q>0 else 0),0,0),(1,0,0),(0,1,0)))
    # sealer drawn along the seam of cowl and wall
    X=np.arange(-61.6,61.61,.95);rg=[]
    for j,x in enumerate(X):r=.2+(.04 if j%2 else 0);rg.append([(x,F+.3+.04*math.sin(x*.9)+r*math.cos(t),-3.9+.03*math.sin(x*1.7)+r*math.sin(t)) for t in np.arange(5)*math.pi*2/5])
    a.append(paint(loft(rg),'body'))
    return g,k,a
# ================ tunnel, toe board, floor
LX,LL=TX-TR,25.1                                               # inner faces of the tunnel's side walls
floorline=[(F,rail(F)[2]),(60.5,rail(60.5)[2],2.2),(80,rail(80)[2])]
FM_,FS=along(bend(floorline,6));VE=FS[-1]
def ztop(y):
    q=np.array(bend(floorline,6));return float(np.interp(y,q[:,0],q[:,1]))+T/ (1.0 if y>61 else .862)
def section(y,rr,rib,fl):
    """inside of the tunnel at y, right foot to left foot, in x,z"""
    zf=ztop(y);k=max(0,min(1,(y-57)/9));k=k*k*(3-2*k);zs=max(-46.97+3.67*k,zf+.3);u=max(0,(y-60)/20);R=TR-.9*u+rr;zc=TZ
    p=[(LX-1.75,zf),(LX-.9,zf)]
    ra=.6;p+=[(LX-ra+ra*math.cos(t),zf+ra+ra*math.sin(t)) for t in np.linspace(-math.pi/2,0,5)]
    cx=TX;a0=math.pi;a1=math.asin(min(.95,(zs+.0-zc)/R))
    arc=[(cx+R*math.cos(t),zc+R*math.sin(t)) for t in np.linspace(a0,a1+.12,22)]
    arc=[(min(x,x) ,max(z,zf+ra)) for x,z in arc]
    if zf+ra>zc:arc=[(x,z) for x,z in arc]
    p+=arc
    h=zs-zf;rc=min(1.3,h*.45);rf=min(.6,h*.4);xe=cx+R*math.cos(a1)
    p+=[(xe+(LL-rc-xe)*t,zs) for t in(.12,.3,.5,.75,1)]
    p+=[(LL-rc+rc*math.sin(t),zs-rc+rc*math.cos(t)) for t in np.linspace(0,math.pi/2,6)[1:]]
    p+=[(LL+rf-rf*math.cos(t),zf+rf-rf*math.sin(t)) for t in np.linspace(0,math.pi/2,5)]+[(LL+.9+.02,zf),(LL+1.75,zf)]
    p=np.array(p);d=np.gradient(p,axis=0);d/=np.maximum(np.hypot(*d.T),1e-9)[:,None];n=np.c_[-d[:,1],d[:,0]]
    hh=np.clip((p[:,1]-zf-.9)/1.6,0,1);hh=hh*hh*(3-2*hh)
    e=np.clip((p[:,1]-zf)/.5,0,1)
    return p+n*(rib*hh+fl*e)[:,None]
def tunnel():
    rows=[]
    ys=[(y,r-TR,0,0) for r,y in MOUTH[1:]]
    y=57.0
    def rib(y):
        o=0
        for c in(62.2,66.4,70.6,74.8):
            t=abs(y-c)/1.05
            if t<1:o=max(o,.42*(.5+.5*math.cos(math.pi*t)))
        return o
    Y_=sorted(set([57.0,58.4,60.0,64.3,68.5,72.7,76.6,78.4]+[round(c+d,3) for c in(62.2,66.4,70.6,74.8) for d in(-1.05,-.6,-.25,.25,.6,1.05)]))
    ys+=[(y,0,rib(y),0) for y in Y_]+[(79.1,0,0,0),(79.45,0,0,.1),(79.65,0,0,.3),(79.74,0,0,.62),(79.75,0,0,1.0)]
    rows=[[(x,y,z) for x,z in section(y,rr,rb,fl)] for y,rr,rb,fl in ys]
    a=np.array(rows);return sheet2(a,T)
def sheet2(a,t):
    """grid of points thickened to the outside of the tunnel (away from its middle line)"""
    g=sheet(a,t);h=sheet(a,-t);return g if g.bounding_box()[5]>h.bounding_box()[5] else h
def floor():
    g=[];a=[]
    for s,x0,x1 in((-1,-HW+1.0,LX-.02),(1,LL+.02,HW-1.0)):
        p=Panel(rect(x0,x1,0,VE-1.0),(0,.36,.64,1));p.br=list(FS[1:-1]);v=lambda y:float(VE-(80-y))
        o=(lambda u:s*u)
        def bd(xa,xb,y,r=.95,h=.5):p.press(slot((s*xa,v(y)),(s*xb,v(y)),r),h,.7)
        for y in(63.8,67.6,75.2):bd(50,65.2,y)
        bd(50,54.2,71.4);bd(61.4,65.2,71.4)
        if s<0:
            for y in(63.8,67.6,71.4,75.2):bd(16,23.6,y)
        for x in(15.6,20,24)*(s<0)+(49.6,54.4,59.2,64):p.press(slot((s*x,2.4),(s*x,4.6),.8),.4,.6)
        p.press(slot((s*36.2,v(64.6)),(s*36.2,v(75.4)),1.9),.42,.7)      # bead between the rail's flanges
        g.append(p.solid(FM_,lambda h:h+T))
        # drain plug, spot welds over the rail
        c=FM_(np.array([s*57.8]),np.array([v(71.4)]),np.array([T]))[0];a+=[plug(c,(0,0,1),1.5),paint(rev([(0,0),(1.2,0),(1.35,.1),(1.2,.3),(0,.3)],c-np.array([0,0,T+.22]),(0,0,1),20),'rubber')]
        for x in(27.9,44.8):
            for y in np.arange(62.6,79,4):q=FM_(np.array([s*x]),np.array([v(y)]),np.array([T]))[0];a.append(spot(q,(0,0,1),'bodydk'))
        # rolled edge: along the sill, round the corner, along the rear edge up to the tunnel
        R=2.6;xe=LX-.05 if s<0 else LL+.05;path=[(HW,0.02,1,0)]+[(HW,q,1,0) for q in FS[1:-1]]+[(HW,VE-R,1,0)]
        path+=[(HW-R+R*math.cos(t),VE-R+R*math.sin(t),math.cos(t),math.sin(t)) for t in np.linspace(0,math.pi/2,6)[1:]]+[(abs(xe)+(0 if s<0 else 0),VE,0,1)]
        pr=[(1.35,0),(.85,0),(.52,.07),(.24,.27),(.06,.56),(0,.9),(0,1.38),(.1,1.5),(.3,1.5),(.42,1.38),(.42,1.0),(.3,.92),(.3,.72),(.42,.5),(.62,.33),(.85,T),(1.35,T)]
        rg=[]
        for x,vv,nx,nv in path:
            q=np.array([(x-nx*d,vv-nv*d,h) for d,h in pr]);rg.append(FM_(s*q[:,0],q[:,1],q[:,2]))
        g.append(loft(rg))
        # wall's lower edge closed down on the toe board
        g.append(prism([(F+.02,-47.0),(F+.3,-46.8),(B,-46.8),(B,ztop(B)-.1)],abs(x1-x0)+1.0,(min(x0,x1)-(1 if s<0 else 0),0,0),(1,0,0),(0,1,0)))
    for x0,x1 in((LX-1.5,LX-.02),(LL+.02,LL+1.5)):                 # tabs that close the corners of floor and tunnel at the rear edge
        g.append(prism([(79.6,ztop(80)-.1),(80,ztop(80)-.1),(80,-48.72),(79.9,-48.6),(79.7,-48.6),(79.6,-48.7)],x1-x0,(x0,0,0),(1,0,0),(0,1,0)))
    for x,q in((LX,-1),(LL,1)):                                # sealer in the groove under the bend of the tunnel's feet
        sec=lambda y:[(x+q*a_,y,ztop(y)+b_) for a_,b_ in((.03,-.06),(.03,.4),(.14,.24),(.32,.1),(.55,-.06))]
        g.append(loft([sec(y) for y in(58.6,59.6,60.1,60.6,61.2,79.9)]))
    for y in np.arange(63.2,79,4.2):
        for x in(LX-1.35,LL+1.35):
            a.append(spot((x,y,ztop(y)+T),(0,0,1),'bodydk'))
    return g,a
# ================ all in one
W,wc,wa,wp,mid=wall();cg,ck,ca=cowl();fg,fa=floor()
print('free check cloud',len(CLOUD))
g=union([paint(cut(W,wc),'body')]+[paint(q,'body') for q in cg]+[paint(tunnel(),'bodydk')]+[paint(q,'bodydk') for q in fg])
g=cut(g,ck);g=union([g]+wa+ca+fa+insulation(mid));print('PARTS',dict(wall=cut(W,wc).num_tri(),cowl=[q.num_tri() for q in cg],floor=[q.num_tri() for q in fg],wa=sum(q.num_tri() for q in wa),ca=sum(q.num_tri() for q in ca),fa=sum(q.num_tri() for q in fa),pad=[q.num_tri() for q in insulation(mid)][:2],tun=tunnel().num_tri()));print('TRIS',g.num_tri(),'solids',[round(q.volume(),2) for q in g.decompose()][:9])

def even(o,ang=36):
    """flat areas meshed anew with even triangles, no edge over LM: the baked shading needs that and slivers cost triangles"""
    me=o.data;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.dissolve_degenerate(bm,dist=.002,edges=bm.edges[:])
    bmesh.ops.dissolve_limit(bm,angle_limit=.004,use_dissolve_boundaries=False,verts=bm.verts[:],edges=bm.edges[:],delimit={'MATERIAL'})
    for e in[e for e in bm.edges if e.calc_length()>LM]:
        a,b=e.verts;k=int(e.calc_length()//LM)+1;x=a;n_=e
        for j in range(k-1):n_,x2=bmesh.utils.edge_split(n_,x,1/(k-j));n_=next(q for q in x2.link_edges if q.other_vert(x2) is not x);x=x2
    V_=[v.co.copy() for v in bm.verts];bm.verts.index_update();F_=[];Mt=[]
    for f in bm.faces:
        ix=[v.index for v in f.verts];mt=f.material_index
        if len(ix)==3:F_.append(ix);Mt.append(mt);continue
        n=f.normal;ax=max(range(3),key=lambda i:abs(n[i]));R=csg.basis(n);p=np.array([V_[i] for i in ix]);c0=p.mean(0);q=(p-c0)@R
        ok=False
        if f.calc_area()>12 and len(set(ix))==len(ix):
            k=len(ix);c=CS([[(float(a),float(b)) for a,b in q[:,:2]]]);G=[]
            if not c.is_empty():
                pt,t=mesh2([V((float(a),float(b))) for a,b in q[:,:2]],[(i,(i+1)%k) for i in range(k)],c)
                d=np.hypot(*(pt[:,None]-q[None,:,:2]).transpose(2,0,1));near=d.argmin(1);mp=[]
                used=np.unique(t);cr=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0];ar=.5*abs(cr(pt[t[:,1]]-pt[t[:,0]],pt[t[:,2]]-pt[t[:,0]])).sum();h={}
                for x in t:
                    for i in range(3):h[(x[i],x[(i+1)%3])]=1
                rim=[e_ for e_ in h if (e_[1],e_[0]) not in h]
                if abs(ar-f.calc_area())<.01*ar and len(rim)==k and len(set(near[[e_[0] for e_ in rim]]))==k:
                    ok=True;m_={}
                    for i in used:
                        if d[i,near[i]]<1e-4:m_[i]=ix[near[i]]
                        else:m_[i]=len(V_);V_.append(V(c0+R@np.array([pt[i][0],pt[i][1],0.])))
                    s_=cr(pt[t[0][1]]-pt[t[0][0]],pt[t[0][2]]-pt[t[0][0]])
                    for x in t:F_.append([m_[i] for i in(x if s_>0 else x[::-1])]);Mt.append(mt)
        if not ok:
            for x in f_tris(f):F_.append(x);Mt.append(mt)
    bm.free();ms=list(me.materials);nw=bpy.data.meshes.new(me.name);nw.from_pydata(V_,[],F_);nw.update()
    for m_ in ms:nw.materials.append(m_)
    nw.polygons.foreach_set('material_index',Mt);nw.polygons.foreach_set('use_smooth',[True]*len(F_));nw.set_sharp_from_angle(angle=math.radians(ang));o.data=nw;print('EVEN',len(F_));return o
def f_tris(f):
    from mathutils.geometry import tessellate_polygon
    vs=[v.index for v in f.verts];n=len(vs)
    if n==4:
        a,b,c,d=[v.co for v in f.verts];k=(a-c).length<(b-d).length;x=((0,1,2),(0,2,3)) if k else((0,1,3),(1,2,3))
        if all((f.verts[j].co-f.verts[i].co).cross(f.verts[l].co-f.verts[i].co).dot(f.normal)>0 for i,j,l in x):return[[vs[i] for i in q] for q in x]
    t=bmesh.new();w=[t.verts.new(v.co) for v in f.verts];t.verts.index_update();t.faces.new(w).normal_update();bmesh.ops.triangulate(t,faces=t.faces[:],quad_method='BEAUTY',ngon_method='BEAUTY');o=[[vs[v.index] for v in q.verts] for q in t.faces];t.free();return o
def true(o):
    """faces of the wall exactly on their planes after the simplifying; behind the washer tank and the ABS bracket .0025 deeper: the cast ear is not quite flat, and the plate runs over the edge of the recess"""
    me=o.data;n=len(me.vertices);v=np.empty(n*3,'f');me.vertices.foreach_get('co',v);v=v.reshape(-1,3)
    for y in(F,B):v[abs(v[:,1]-y)<.0015,1]=y
    for q in('washer','abs'):x0,x1,z0,z1=PADS[q];k=(v[:,1]==np.float32(F))&(v[:,0]>x0-.4)&(v[:,0]<x1+.4)&(v[:,2]>z0-.4)&(v[:,2]<z1+.4);v[k,1]=F+.0025
    me.vertices.foreach_set('co',v.ravel());me.update();return o
g=g.simplify(.003);save('firewall',[true(even(make('body',g,'body')))])
