"""PCV valve in its rubber grommet in the valve cover, and the one-way valve between the two evaporative hoses."""
import sys;sys.path.insert(0,'/home/user/w/kit')
from kit import *
start('small_valves')
unit=lambda v:np.array(v,float)/np.linalg.norm(v);I=lambda a,b:M.batch_boolean([a,b],csg.m.OpType.Intersect)
def pcv():
    H=at('pcv_valve.pcv_hose');h=axis('pcv_valve.pcv_hose');C=at('valve_cover.pcv_valve');n=axis('valve_cover.pcv_valve');R=size('valve_cover.pcv_valve')/2
    P=lambda s:H+h*s
    # grommet: lip on the socket, body in the bore, second lip under it
    g=rev([(0,-1.3),(R-.2,-1.3),(R-.03,-1.1),(R-.03,-.95),(R-.14,-.86),(R-.14,-.3),(R-.02,-.2),(R-.02,0),(1.5,0),(1.56,.06),(1.56,.2),(1.48,.25),(1.18,.27),(1.16,.62),(1.08,.68),(0,.68)],C,n,40)
    # valve: barrel in the grommet, crimped body of two steps, collar, nipple with barb
    v=rev([(0,-2.82),(.66,-2.82),(.78,-2.7),(.78,-.8),(1.2,-.76),(1.28,-.7),(1.28,-.6),(1.36,-.56),(1.36,-.5),(1.14,-.4),(1.14,-.2),(1.06,-.12),(.7,-.1),(.585,-.02),(.585,.85),(.6,.9),(.6,1.05),(.5,1.38),(0,1.38)],H,h,40)
    c,f=bore(P(1.38),h,.36,.8);c3,f3=bore(P(-2.82),-h,.5,.25)
    # retaining plate with a tab bent to the cover at the rear and one bent away from it at the front
    y=unit(np.array((0,1.,.22))-h*(h@np.array((0,1.,.22))));t=.12;s0=-.5;x=np.cross(h,y);fr=lambda a,b,s:P(s)+y*a+x*b
    tab=lambda r0,r1,w,a,b:hull(*[rod(fr(r,k*(w-q),a),fr(r,k*(w-q),b),q,10) for r,q in((r0,.05),(r1,.05)) for k in(-1,1)])
    pl=[rod(P(s0),P(s0+t),1.92,44),tab(.8,2.1,.75,s0,s0+t),tab(-.8,-2.05,.6,s0,s0+t)]
    def bent(r,w,dr,ds,l):                                                                       # round bend, then the straight tongue with round corners
        e=fr(r,0,s0+t/2);o=[]
        a=[e+y*dr*(.16*math.sin(k*math.pi/8))+h*ds*(.16*(1-math.cos(k*math.pi/8))) for k in range(5)];z=[w]*5
        for i in range(len(a)-1):
            o.append(hull(*[rod(a[j]-x*z[j],a[j]+x*z[j],t/2,8) for j in(i,i+1)]))
        q=.36;e=a[-1]+h*ds*(l-q);o.append(hull(rod(a[-1]-x*w,a[-1]+x*w,t/2,8),*[rod(e+x*k*(w-q)-y*t/2,e+x*k*(w-q)+y*t/2,q,20) for k in(-1,1)]))
        return union(o)
    pl+=[bent(2.1,.75,1,-1,.8),bent(-2.05,.6,-1,1,.6)]
    pl=union(pl);v=cut(v,[c,c3])
    return [paint(g,'rubber'),paint(v,'steel'),paint(pl,'steel'),f,f3]
def check():
    a=at('evap_check_valve.purge_check_valve_hose');da=axis('evap_check_valve.purge_check_valve_hose');b=at('evap_check_valve.purge_intake_hose');db=axis('evap_check_valve.purge_intake_hose')
    ra,rb=.385,.48;m_=(a+b)/2;d=unit(da-db);o=unit(da+db);c=m_-o*.2                                # d: through the valve, o: to the inside of its bend
    k=[rod(a-da*4,a-da*.015,3,8),rod(b-db*4,b-db*.015,3,8)]                                         # the two hose mouths limit the body
    q=lambda s:c+d*s
    clip=lambda g:I(I(g,k[0]),k[1])
    A=clip(rev([(0,.0),(.93,.0),(.93,.17),(.89,.22),(.84,.24),(.84,.42),(.74,.62),(0,.9)],c,d,36))
    B=clip(rev([(0,.01),(.96,.01),(1.0,-.03),(1.0,-.14),(.96,-.18),(.88,-.2),(.88,-.42),(.76,-.64),(0,-.9)],c,d,36))
    rb_=[clip(rod(c-d*.45+(np.cos(w)*o+np.sin(w)*np.cross(d,o))*.88,c-d*.1+(np.cos(w)*o+np.sin(w)*np.cross(d,o))*.88,.07,6)) for w in np.arange(12)*math.pi/6]
    def nip(p,n,r,l):return rev([(0,-.35),(r,-.35),(r,l-.42),(r+.03,l-.38),(r+.03,l-.28),(r-.07,l),(0,l)],p,n,20)
    def stub(g,hole,p,n,other):g=cut(g,[hole]);return union([g-rod(p-n*3,p-n*.02,2,8),I(g,other)])       # full outside the body, inside it only in its own half
    ca,fa=bore(a+da*.95,da,ra*.6,.5);cb,fb=bore(b+db*.95,db,rb*.6,.5)
    return [paint(union([B,stub(nip(b,db,rb,.95),cb,b,db,rod(c-d*4,c,3,8))]+rb_),'plastic'),paint(union([A,stub(nip(a,da,ra,.95),ca,a,da,rod(c,c+d*4,3,8))]),'cloud'),fa,fb]
add('pcv_valve',pcv(),'steel',36,.006)
add('evap_check_valve',check(),'plastic',36,.006)
finish()
