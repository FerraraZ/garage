"""Cast bracket between the side of the engine block and the A/C compressor. x+ is the compressor side; outlines are given as (y, z)."""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
G_='ac_compressor_bracket';start(G_)
from scene import lib_
Xv=np.array((1.,0,0));Yv=np.array((0,1.,0));Zv=np.array((0,0,1.))
BB=[at(f'engine_block.{G_}_bolts.{k}') for k in(1,2,3,4)];SEAT=at(f'{G_}.bolts.1')[0]            # block bolts, face under their heads
CB=[at(f'{G_}.ac_compressor_bolts.{k}') for k in(1,2,3,4)];HEAD=20.9   # under the heads of the compressor; front top, front bottom, rear top, rear bottom
XF=CB[0][0];XW=BB[0][0];XR=XF-.15                                                                # compressor lugs, wall of the block, top of the ribs
X0=10.62;N=lib_('/home/user/w/base/live.blend',['engine_block','oil_pan']);BL=csg.solid(N['engine_block']);PAN=csg.solid(N['oil_pan'])
yz=lambda b:np.array((b[1],b[2]))
def slab(d,q,x0,x1,rd):
    a=d+rd;b=np.abs(q[:,0]-(x0+x1)/2)-(x1-x0)/2+rd;return np.minimum(np.maximum(a,b),0)+np.hypot(np.maximum(a,0),np.maximum(b,0))-rd
def plate(P,x0,x1,r=.3,rd=.08):
    P=np.array(P,float);return lambda q:slab(poly2(q[:,1:].astype(float),P)-r,q,x0,x1,rd)            # outline P grown by r with round corners
def rib(ps,w,x0,x1,rd=.1):
    def f(q):
        o=np.full(len(q),1e9)
        for a,b in zip(ps[:-1],ps[1:]):a=np.array(a,float);d=np.array(b,float)-a;t=np.clip((q[:,1:]-a)@d/(d@d),0,1);o=np.minimum(o,np.linalg.norm(q[:,1:]-a-t[:,None]*d,axis=1)-w/2)
        return slab(o,q,x0,x1,rd)
    return f
def boss(b,r,x0,x1,dr=.14,rd=.05):return f_rev([(-1,x0),(r+dr,x0),(r,x1),(-1,x1)],(0,b[1],b[2]),Xv,rd)
def bracket():
    ft,fb,rt,rb=CB
    out=[(-2.25,-41.3),(-1.5,-40.95),(3.9,-40.6),(10.9,-40.6),(11.1,-41.0),(11.1,-44.0),(10.8,-44.25),(4.8,-44.25),(3.0,-44.0),(1.95,-45.0),(1.95,-47.9),(3.1,-48.75),(7.0,-48.75),(8.15,-49.9),(7.4,-50.8),(-1.4,-50.8),(-2.25,-50.2)]
    win=[[(-.35,-44.05),(1.05,-44.3),(1.05,-45.3),(-.35,-45.3)],[(-.35,-46.9),(1.05,-46.9),(1.05,-47.9),(-.35,-47.9)],[(1.15,-41.85),(3.0,-41.75),(2.9,-42.9),(1.15,-42.9)],[(.95,-49.55),(4.9,-49.75),(5.1,-49.95),(.95,-49.95)]]
    items=[(plate(out,X0,X0+.52),.01)]
    items+=[(plate(w,X0-1,X0+2,.38,.02),-.12) for w in win]
    r=[rib([(-1.5,-40.9),(3.3,-40.62)],.42,X0,XR),rib([(-2.32,-41.9),(-2.32,-50.0)],.42,X0,XR),rib([(-1.4,-50.92),(7.3,-50.92)],.42,X0,XR),
       rib([(1.98,-45.0),(1.98,-47.9),(3.0,-48.72),(6.9,-48.72)],.4,X0,XR),rib([(-2.2,-46.1),(1.98,-46.1)],.42,X0,XR),rib([(-1.0,-43.4),(1.7,-43.55),(1.98,-45.0)],.4,X0,XR),
       rib([(-1.0,-48.75),(2.6,-48.68)],.4,X0,XR),
       rib([(3.65,-40.7),(3.3,-43.55),(1.7,-43.55)],.38,X0,XR-.1),rib([yz(rt),(9.35,-42.5)],.42,X0,XR-.5),rib([(8.75,-42.5),(11.1,-42.5)],.3,X0,XR-.9)]
    items+=[(f,.22) for f in r]
    items+=[(boss(b,1.1,X0-.35,XF+.3),.35) for b in CB]+[(boss(b,1.02,X0-.3,SEAT+.3),.2) for b in BB]
    g=field(items,(XW-.35,-3.1,-51.7),(XF+.5,12.0,-39.8),.185,.07)
    foot=prism(np.array([(y,z) for y,z in((4.5,-40.45),(10.9,-40.45),(11.25,-40.8),(11.25,-44.1),(10.9,-44.45),(4.5,-44.45))]),.5,(XW-.2,0,0),Xv,Yv) # pad on the wall
    zone=M.cube((3,8,4.3)).translate((XW-.4,4.5,-44.62));g=union([g,foot])
    sh=lambda s,d:union([s.translate(tuple(v)) for v in((0,0,0),(d,0,0),(0,-d,0),(0,0,d),(0,0,-d))])
    g=union([M.batch_boolean([g,zone],csg.m.OpType.Intersect),g-zone-sh(BL,.12)])
    g=cut(g,[BL,sh(PAN,.12)])
    # machined faces, holes
    c=[X(XF,XF+2,b[1],b[2],1.6,8) for b in CB]+[X(SEAT,SEAT+3,b[1],b[2],1.07,30) for b in BB]
    c+=[X(5,15,b[1],b[2],.385,18) for b in CB]+[X(5,15,b[1],b[2],.52,20) for b in BB]
    g=cut(g,c);g=max(g.decompose(),key=lambda s:s.volume())
    o=[paint(g,'cast')]
    for b in CB:o.append(paint(X(XF-.05,XF+.003,b[1],b[2],1.07,28)-X(5,15,b[1],b[2],.385,18),'alu'))
    for b in BB:o.append(paint(X(SEAT-.05,SEAT+.003,b[1],b[2],1.02,28)-X(5,15,b[1],b[2],.52,20),'alu'))
    return o
add(G_,bracket(),'cast',40,.08)
def head(b,r=.8):
    p=(SEAT,b[1],b[2]);hx=M.batch_boolean([X(SEAT+.1,SEAT+.94,b[1],b[2],r,6),rev([(0,0),(r*1.02,0),(r*1.02,.8),(r*.86,.94),(0,.94)],p,Xv,12)],csg.m.OpType.Intersect)
    return paint(union([rev([(0,0),(.98,0),(1.0,.05),(.98,.12),(.78,.28),(0,.28)],p,Xv,18),hx])-X(SEAT+.84,SEAT+2,b[1],b[2],.42,8),'zinc')
add(G_+'_bolts',[union([head(b),paint(X(SEAT+.05,XW-.8,b[1],b[2],.5,10),'steel'),thread((XW-.75,b[1],b[2]),(XW-1.8,b[1],b[2]),.5,.35,'steel',8)]) for b in BB],'zinc')
def long_(b):
    """the long shank; its head is part of the compressor"""
    y,z=b[1],b[2];return union([paint(X(XF+.3,HEAD-.05,y,z,.4,10),'steel'),thread((XF+.35,y,z),(X0,y,z),.38,.6,'steel',8)])
add('ac_compressor_bolts',[long_(b) for b in CB],'steel')
finish()
