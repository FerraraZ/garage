import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('small_brackets')
A=lambda *p:np.array(p,float);ex,ey,ez=A(1,0,0),A(0,1,0),A(0,0,1);unit=lambda v:np.array(v,float)/np.linalg.norm(v)
ONLY=sys.argv[1:]
sys.path.insert(0,'/home/user/w/groups/small_brackets');from neigh import tree,under
def ext(pts,p,U,W_,N,h,r=0,ri=0):
    """flat outline (a,b) in the plane p+aU+bW, thickness h along N; r rounds outer corners, ri inner ones"""
    c=cs(pts)
    if r:c=c.offset(-r,m.JoinType.Miter,2).offset(r,m.JoinType.Round,2,20)
    if ri:c=c.offset(ri,m.JoinType.Miter,2).offset(-ri,m.JoinType.Round,2,20)
    return c.extrude(h).transform(np.c_[U,W_,N,p])
def bend(c,d1,d2,r,t,ax,l,n=7):
    """quarter of a bent sheet: centre line starts at c along ax, from direction d1 to d2 (square), inner radius r"""
    a=np.linspace(0,math.pi/2,n);o=[((r+t)*math.cos(k),(r+t)*math.sin(k)) for k in a]+[(r*math.cos(k),r*math.sin(k)) for k in a[::-1]]
    e=.004;o=[(r+t,-e),*o[:n],(-e,r+t),(-e,r),*o[n:],(r,-e)]
    return cs(o).extrude(l).transform(np.c_[d1,d2,ax,c])
def shank(p,d,l,r,up=.02):
    """bolt shank from the seat p (head side) l deep, pointed end"""
    d=unit(d);return paint(union([rod(p+d*up,p-d*(l-.12),r,14),rod(p-d*(l-.13),p-d*l,r,14,r*.7)]),'steel')
rect=lambda a0,a1,b0,b1:[(a0,b0),(a1,b0),(a1,b1),(a0,b1)]
circ=lambda x,y,r,n=28:[(x+r*math.cos(2*math.pi*k/n),y+r*math.sin(2*math.pi*k/n)) for k in range(n)]
def rounded(p,r,k=6):
    p=[np.array(q,float) for q in p];o=[p[0]]
    for a,b,c in zip(p,p[1:],p[2:]):
        u,v=unit(a-b),unit(c-b);w=math.acos(np.clip(u@v,-1,1));t=r/math.tan(w/2);s=b+u*t;e=b+v*t;ce=b+unit(u+v)*r/math.sin(w/2)
        a0=math.atan2(*(s-ce)[::-1]);a1=math.atan2(*(e-ce)[::-1]);da=(a1-a0+math.pi)%(2*math.pi)-math.pi
        o+=[ce+r*A(math.cos(a0+da*i/k),math.sin(a0+da*i/k)) for i in range(k+1)]
    return np.array(o+[p[-1]])
def strip(L,lo,hi):
    t=np.gradient(L,axis=0);seg=np.diff(L,axis=0);seg/=np.linalg.norm(seg,axis=1)[:,None]
    nn=np.stack([-seg[:,1],seg[:,0]],1);mi=np.vstack([nn[:1],nn[:-1]+nn[1:],nn[-1:]]);mi/=np.linalg.norm(mi,axis=1)[:,None]
    co=np.r_[1,[mi[i]@nn[i] for i in range(1,len(nn))],1];mi/=co[:,None]
    return np.vstack([L+mi*lo,(L+mi*hi)[::-1]])
def bead(a,b,r,n,sink):
    """pressed stiffening bead from a to b on a face with normal n"""
    return hull(ball(a-n*sink,r,12),ball(b-n*sink,r,12))
# ================================================= front bracket: zinc stamping on the frame rail, aluminium joint block bolted to it
def front():
    F,FB,B=at('body.front_bracket'),at('front_bracket.bolts.1'),at('front_bracket.bolts.2');n=unit(axis('front_bracket.bolts.2'));T=.25;R=.3
    e2=unit(np.cross(n,ex));e2=e2 if e2[2]>0 else -e2                     # in the tab, up and rearward
    EAR=.95;S=B-n*EAR                                                      # seat of the block on the tab, under the bolt
    xw=-36.95;loc=lambda a,b,h=0:S+ex*(a-B[0])+e2*b+n*h                    # a = car x
    # tab under the block
    tab=ext(disc_outline([(B[0]+.1,-.15,1.75),(xw+T+R+.3,.0,.3),(xw+T+R+.3,2.9,.3),(-33.4,2.6,.6)],36),A(0,S[1],S[2])-n*T,ex,e2,n,T)
    tab=tab.trim_by_plane((1.,0.,0.),xw+T+R)
    b1=bend(loc(xw+T+R,-.3,-T-R),n,-ex,R,T,e2,3.2)
    # upright side: hangs from the bend, follows the slope of the tab, goes down to the rail
    q=lambda b:loc(0,b,-T-R);z0=F[2];yb=(F[1]-1.55,F[1]+1.55)
    side=ext([(q(-.3)[1],q(-.3)[2]),(q(2.9)[1],q(2.9)[2]),(yb[1],-19.6),(yb[1],z0+T+R),(yb[0],z0+T+R),(yb[0],-22.6),(q(-.3)[1],-20.3)],A(xw,0,0),ey,ez,ex,T,0,.4)
    b2=bend(A(xw-R,yb[0],z0+T+R),ex,-ez,R,T,ey,yb[1]-yb[0])
    foot=ext(rect(FB[0]-1.65,xw-R,*yb),A(0,0,z0),ex,ey,ez,T).trim_by_plane((1.,0.,0.),FB[0]-1.65)
    fo=cs(rect(FB[0]-1.65,xw-R+3,*yb)).offset(-.7,m.JoinType.Miter,2).offset(.7,m.JoinType.Round,2,24).extrude(2).translate((0,0,z0-1))
    foot=foot^fo
    z=[tab,b1,side,b2,foot]
    for y in(yb[0]+.55,yb[1]-.55):z.append(hull(ball((xw-1.05,y,z0+T-.1),.2,12),ball((xw+.1,y,z0+T+1.05),.2,12),ball((xw-.1,y,z0+T+.1),.2,12)).trim_by_plane((0.,0.,1.),z0+.01).trim_by_plane((-1.,0.,0.),-(xw+T-.01)))   # pressed corner beads
    hole=rod(FB-ez,FB+ez,.46,20)
    slot=hull(*[X(xw-1,xw+1,y,zz,.5,20) for y,zz in((F[1],-22.9),(F[1],-20.6))])                              # opening in the upright
    zn=cut(union(z),[hole,slot,rod(S-n*2,S+n*.3,.33,18)])
    wn=paint(rod(S-n*(T+.62),S-n*(T-.05),.6,6),'zinc')                                                          # weld nut under the tab
    zn=paint(zn,'zinc')
    # block: ear under the bolt, body behind it with the service port
    k=lambda a,b,h,rr,g:hull(*[ball(loc(x,y,z_),rr,12) for x in(a[0]+rr,a[1]-rr) for y in(b[0]+rr,b[1]-rr) for z_ in(h[0]+rr,h[1]-rr)]) if g else None
    def lug(o,h0,h1,bv=.12):
        c=lambda s,h:m.CrossSection([(float(x),float(y)) for x,y in o]).offset(s,m.JoinType.Round,2,16).extrude(.001).transform(np.c_[ex,e2,n,loc(0,0,h)])
        return hull(c(0,h0),c(0,h1-bv),c(-bv,h1-.001))
    ear=lug(disc_outline([(B[0],0,1.12),(-35.3,2.3,.4),(-33.6,2.3,.4)],32),0,EAR)
    zb=-16.35;yf=loc(0,1.45,EAR)[1];yr=loc(0,3.15,0)[1]
    sec=lambda o,rr:m.CrossSection([(float(x),float(y)) for x,y in rect(-36.25+o,-32.1-o,yf+o,yr-o)]).offset(-rr,m.JoinType.Miter,2).offset(rr,m.JoinType.Round,2,20)
    foot_=ext(rect(-36.25,-32.1,1.05,3.25),loc(0,0,0)*A(0,1,1),ex,e2,n,.02,.35)
    body=hull(foot_,sec(0,.35).extrude(.01).translate((0,0,zb-.16)),sec(.13,.3).extrude(.01).translate((0,0,zb-.01)))
    fil=hull(ext(rect(-35.35,-33.65,.95,1.6),loc(0,0,EAR-.05)*A(0,1,1),ex,e2,n,.02,.2),ext(rect(-35.2,-33.8,1.35,1.6),loc(0,0,EAR+.45)*A(0,1,1),ex,e2,n,.02,.1))
    step=ext(rect(-32.9,-32.0,yf-.2,yf+.55),A(0,0,zb-.5),ex,ey,ez,2)                    # milled step beside the port
    P=A(-34.35,(yf+yr)/2+.12,zb)
    top=-14.75;h=top-P[2]
    neck=[rod(P-ez*.5,P+ez*.14,1.0,30),rod(P+ez*.13,P+ez*.26,1.0,30,.88),rod(P+ez*.2,P+ez*(h-1.0),.72,24),rod(P-ez*.3,P+ez*(h-.9),.6,20)]
    blk=cut(union([ear,body,fil]+neck),[step,rod(S-n*.5,B+n*.6,.33,18)])
    blk=paint(blk,'alu')
    c0=P+ez*(h-1.15);H=1.15
    kn=lambda r,k,n_=48:[(r*(1-(k if i%4 in(0,3) else 0))*math.cos(2*math.pi*i/n_),r*(1-(k if i%4 in(0,3) else 0))*math.sin(2*math.pi*i/n_)) for i in range(n_)]
    cap=[cs(kn(1.0,.07)).extrude(H-.32).translate(tuple(c0+ez*.1)),rod(c0,c0+ez*.14,1.02,32),rev([(0,H-.3),(.98,H-.3),(.97,H-.18),(.86,H-.05),(.7,H),(0,H)],c0,ez,36)]
    cap=[paint(union(cap),'wirered'),text('H',c0+ez*(H-.01),ez,(0,1,0),.85,'markw',.03)]
    sh=[shank(FB+ez*T,ez,T+1.3,.4),bolt(FB+ez*T,ez,.68,washer=1.36),shank(B,n,EAR+T+.75,.3),bolt(B,n,.55,washer=1.36)]
    add('front_bracket',[zn,wn,blk]+cap,'zinc');add('front_bracket_bolts',sh,'zinc')
# ================================================= duct bracket: upright strip with a turned edge, leg on the inner fender, arm under the duct
def duct():
    M_='barpaint';F=at('body.duct_bracket');n=unit(axis('body.duct_bracket'));T=.25;zt=-11.8;LIP=.55
    D_=at('duct_bracket.fresh_air_duct');DB=at('duct_bracket.bolts.3.seat')
    xl=52.35                                                                 # inner face of the leg
    E,D=(48.1,-6.4),(xl+.12,-6.4)
    path=[(48.2,-10.9),E,D,(xl+.12,-.7),(54.3,-.7),(54.3,1.6)]
    # plan line with round corners
    L=rounded(path,.55)[::-1]
    wall=cs(strip(L,-T/2,T/2)).extrude(5).translate((0,0,zt-5))
    # height of the strip along its length, cut in side view
    s1=ext([(-12,-14.4),(-6.7,-15.9),(-5.6,-16.8),(-.6,-16.8),(.2,-14.6),(3,-13.9),(3,-10),(-12,-10)],A(40,0,0),ey,ez,ex,20,0,.6)
    wall=wall^s1
    lip=cs(strip(L,-T/2,-T/2+LIP)).extrude(.2).translate((0,0,zt-.2))
    g=[wall,lip]
    # leg down to the ridge of the inner fender: same sheet as the long piece of the strip, set over to the slope at the bottom
    zf=F[2];yc=F[1]
    leg=ext([(-6.0,-15),(-5.2,-18),(yc-1.35,-21.5),(yc-1.35,-23.4),(yc+1.35,-23.4),(yc+1.35,-21.5),(-.95,-17),(-.95,-15)],A(xl-.005,0,0),ey,ez,ex,T,0,1.2)
    v=unit(np.cross(n,ey));v=v if v[2]>0 else -v
    pad=ext(rect(-2.15,2.15,-.68,1.0),A(F[0],yc,zf),ey,v,n,T,.6)
    g+=[leg,pad]
    for s_ in(-1,):
        a=[(yc-1.35,-23.45),(yc+1.35,-23.45)]
        lo=[F+v*.75+ey*(y-yc) for y in(yc-1.35,yc+1.35)]
        pts=[tuple(A(xl+dx,y,-23.35)) for dx in(-.005,T-.005) for y in(yc-1.35,yc+1.35)]+[tuple(q+n*h) for q in lo for h in(0,T)]
        g.append(M.hull_points(np.array(pts)))
    for y in(yc-.72,yc+.72):g.append(bead(A(xl+T,y,-22.6),A(xl+T,y+(.35 if y<yc else 0),-14.6),.26,ex,.1))     # pressed beads down the leg
    # arm: turns flat, runs back under the duct, ends in a round pad
    za=DB[2]                                                                   # underside of the arm end
    arm=[]
    ribbon=[(-.1,zt-T),(.9,zt-T),(1.7,zt-T+.05),(2.9,zt+.75),(3.9,za-.45),(4.7,za)]
    ce=spline([A(0,y,z) for y,z in ribbon],5);t=np.gradient(ce,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];nn=np.stack([-t[:,2]*0,-t[:,2],t[:,1]],1)
    lo=[(p[1],p[2]) for p in ce];hi=[(p[1]+q[1]*T,p[2]+q[2]*T) for p,q in zip(ce,nn)]
    arm=[cs(lo+hi[::-1]).extrude(1.55).transform(np.c_[ey,ez,ex,A(54.18,0,0)])]
    arm.append(ext(disc_outline([(D_[0],D_[1],1.25),(54.58,4.4,.4),(55.33,4.4,.4)],32),A(0,0,za),ex,ey,ez,T))
    arm.append(ext([(54.2,-1.0),(54.7,-1.0),(55.73,.45),(55.73,.6),(54.2,.6)],A(0,0,zt-T),ex,ey,ez,T))
    g+=arm
    g=cut(union(g),[rod(at(f'duct_bracket.bolts.{k}')-n,at(f'duct_bracket.bolts.{k}')+n,.34,18) for k in(1,2)]+[rod(DB-ez,DB+ez*3,.34,18),Y(-13,5,0,0,.01)]
        +[hull(X(51,54,-2.0-1.9,-13.6,.4,18),X(51,54,-2.0-.9,-13.6,.4,18)),X(46,50,-9.7,-12.95,.36,18)])
    g=paint(g,M_)
    # rubber cushion, shaped by the duct that lies on it
    t=tree('fresh_air_duct');N=12;R_=1.15;rings=[]
    zb=za+T-.01;top=[]
    vs=[(D_[0],D_[1])]+[(D_[0]+R_*r*math.cos(2*math.pi*k/24),D_[1]+R_*r*math.sin(2*math.pi*k/24)) for r in(.35,.7,1) for k in range(24)]
    zz=[under(t,x,y) for x,y in vs];P=[(x,y,z) for (x,y),z in zip(vs,zz)]+[(x,y,zb) for x,y in vs[-24:]]+[(D_[0],D_[1],zb)]
    f=[(0,1+k,1+(k+1)%24) for k in range(24)]
    for r in(0,1,2):
        for k in range(24):
            a,b=1+r*24+k,1+r*24+(k+1)%24;c,d=a+24,b+24;f+=[(a,c,d),(a,d,b)]
    for k in range(24):f.append((97,73+(k+1)%24,73+k))
    cu=M(m.Mesh64(np.array(P,float),np.array(f,'uint64')));assert not cu.is_empty(),cu.status()
    print('cushion top',round(min(zz),2),round(max(zz),2),'bottom',round(zb,2))
    cu=paint(cut(cu,[rod(DB-ez,DB+ez*3,.34,18)]),'rubber')
    add('duct_bracket',[g,cu],M_)
    b=[]
    for k in(1,2):p=at(f'duct_bracket.bolts.{k}.seat');b+=[shank(p,n,T+.9,.3),bolt(p,n,.5,washer=1.32)]
    b+=[shank(DB,-ez,abs(zz[0]-za)+.6,.3),bolt(DB,-ez,.5,washer=1.32)]
    add('duct_bracket_bolts',b,'zinc')
# ================================================= A/C joint bracket: stamped channel on the fender floor, both pipe joints lie on it
def ac():
    T=.2;F=[at(f'body.ac_joint_bracket.{k}') for k in(1,2)];y0,y1=1.68,3.5
    hl=under(tree('ac_cooler_pipe_1_fittings'),-62.4,2.9);hr=under(tree('ac_cooler_pipe_2_fittings'),-56.4,2.9);hr+=.03;print('blocks lie at',round(hl,3),round(hr,3))
    x=[F[0][0]-.75,F[0][0]+.8,-63.75,-60.8,-58.3,-55.35,F[1][0]-.68,F[1][0]+.6]
    zl,zr=F[0][2],F[1][2]
    u=T/2
    c=[(x[0],zl+u),(x[1]+.1,zl+u),(x[2]+.05,hl-u),(x[3]-.02,hl-u),(x[3]+.33,hl-.35-u),(x[4]-.33,hl-.35-u),(x[4]+.02,hr-u),(x[5]-.05,hr-u),(x[6]-.07,zr+u),(x[7],zr+u)]
    g=cs(strip(rounded(c,.2,4),-u,u)).extrude(y1-y0).transform(np.c_[ex,ez,ey,A(0,y0,0)])
    plan=cs(rect(x[0],x[7],y0,y1)).offset(-.45,m.JoinType.Miter,2).offset(.45,m.JoinType.Round,2,20).extrude(10).translate((0,0,-32))
    parts=[g^plan]
    for y in(y0,y1-T):                                                         # turned-down long edges
        parts.append(ext([(x[2]+.1,hl-.05),(x[2]+.35,hl-.75),(x[5]-.35,hr-.75),(x[5]-.05,hr-.05),(x[4],hr-.05),(x[4]-.35,hr-.38),(x[3]+.35,hl-.42),(x[3],hl-.05)],A(0,y,0),ex,ez,ey,T,0,0))
    for px_,z_ in((-60.55,hl),(-58.62,hr)):                                     # upright stops beside the joints
        parts.append(ext(rect(2.0,3.0,z_-.6,z_+.75),A(px_-.09,0,0),ey,ez,ex,.18,.25))
    g=cut(union(parts),[rod(f-ez,f+ez,.29,16) for f in F]+[Z(-27,-25,-59.6,2.5,.42,20)])
    add('ac_joint_bracket',g,'steel')
    b=[]
    for f in F:b+=[shank(f+ez*T,ez,T+.8,.25),bolt(f+ez*T,ez,.4,washer=1.3)]
    add('ac_joint_bracket_bolts',b,'zinc')
front();duct();ac();finish()
