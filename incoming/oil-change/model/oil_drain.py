"""Oil change parts: oil_drain_plug, oil_drain_washer, oil_filter_stud, and the drain hole in the oil pan.
The plug is on the passenger side. The manual (6301, 6306, 1925) gives the torque but doesn't draw the plug: the side comes from repair
guides for 1999-2005 cars, the exact place is an estimate. Both sets of parts use the one seat, joint oil_pan.oil_drain_washer."""
import csg,anchors as A
from mathutils import Vector as V
from csg import X,M,union,cut,thread,paint
WASHER=.15                       # washer thickness
def seat():return tuple(A.at('oil_pan.oil_drain_washer'))
def hole():
    x,y,z=seat();return X(x-.01,x+3.2,y,z,.72,28)
def pocket():
    """our pan is wider than the seat: the plug sits in a round pocket"""
    x,y,z=seat();return X(x,x-4,y,z,1.75,48,2.05)
def parts():
    """name -> solid with painted faces"""
    x,y,z=seat();f=x-WASHER
    washer=paint(X(x,f,y,z,1.12,40)-X(x+1,f-1,y,z,.73,40),'alu')
    plug=union([paint(union([X(f,f-.22,y,z,1.2,40),X(f-.2,f-.36,y,z,1.2,40,1.02),X(f-.2,f-1.0,y,z,.98,6),X(f-1.0,f-1.12,y,z,.98,6,.84)])-X(f-.98,f-1.3,y,z,.5,20,.62),'zinc'),
                thread((f-.1,y,z),(f+2.0,y,z),.69,.15,'zinc',24)])
    # the threaded pipe that carries the oil cooler and the filter, page 6304
    c=A.at('oil_cooler.oil_filter');stud=thread((c.x+1.5,c.y,c.z),(c.x-1.6,c.y,c.z),.8,.15,'steel',28)-X(c.x+1.6,c.x-1.7,c.y,c.z,.52,24)
    return dict(oil_drain_plug=plug,oil_drain_washer=washer,oil_filter_stud=stud)
def blade():
    """upper 7 cm of the dipstick blade, inside its tube, so the tube isn't empty when the dipstick is pulled. Follows the line from the mouth down"""
    c=A.at('dipstick_tube.dipstick');d=V((-.16,.49,-.85)).normalized();return csg.prism([(0,-.22),(0,.22),(7.6,.22),(7.6,-.22)],.1,c-d*.6,d.cross(V((1,0,0))).normalized(),d)
def swap_side(p,mid=.8):
    """Astra's pan (a Part of astra_fix): the old plug and its boss change sides, the plug comes off, the seat gets its hole"""
    x,y,z=seat();box=p.paint(M.cube((10,8.6,20)).translate((mid+4.5,29.8,-70)),'cast');flip=lambda g:g.translate((-mid,0,0)).mirror((1,0,0)).translate((mid,0,0))
    old=flip(box);R,L=p.g^box,p.g^old
    p.g=union([cut(p.g,[box,old]),flip(R),flip(L)])
    p.g=cut(p.g,[p.paint(X(x+.01,x-4,y,z,2.4,48),'cast'),p.paint(hole(),'cast')]);p.weld()
