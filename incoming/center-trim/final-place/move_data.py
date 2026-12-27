"""points of the job steps (views, pivots, labels, anchors): live app data (first model +9 cm) -> final place.  python3 move_data.py DATA_FOLDER   run once on a fresh copy"""
import re,sys,json,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));H=os.path.dirname(os.path.abspath(__file__))+'/';import place
D=sys.argv[1].rstrip('/');I=json.load(open(H+'interface.json'));place.G['mirror']=np.array(I['mirror_switch']['move_from_first'])
if os.path.exists(D+'/.moved'):sys.exit('already moved')
N=r'-?\d*\.?\d+';V=rf'\[ ?{N}, ?{N}, ?{N} ?\]'
num=lambda s:np.array([float(x) for x in re.findall(N,s)])
fmt=lambda v:'['+', '.join(f'{round(float(x),3)+0:g}' for x in v)+']'
def pt(g,v):p=np.array(place.G[g])@np.array([v[0]*10,-v[2]*10-9,v[1]*10,1]);return np.array([p[0],p[2],-p[1]])/10
def dr(g,v):p=np.array(place.G[g])[:3,:3]@np.array([v[0],-v[2],v[1]]);return np.array([p[0],p[2],-p[1]])
def view(m,g):
    f,a=num(m[1]),num(m[2]);b=pt(g,a);return f'from: {fmt(b+f-a)}, at: {fmt(b)}'
def line(l,g):
    l=re.sub(rf'from: ({V}), at: ({V})',lambda m:view(m,g),l)
    return re.sub(rf'\b(pivot|label|anchor): ({V})',lambda m:f'{m[1]}: {fmt(pt(g,num(m[2])))}',l)
C={'dashFront':'panel','dashLow':'panel','dashLowR':'panel','dashFoot':'panel','dashSide':'panel','dashOff':'panel','dashSwitchView':'panel','dashLighterView':'panel','dashKeyAt':'panel','dashConsoleAll':'console_front','dashKnob':'console_front','dashSwitchHole':'switch','dashBox':'lid','dashScrewL':'console_front','dashScrewR':'console_front','dashLidAt':'lid'}
P={'dash_shift_boot':'boot','dash_shift_knob':'boot','dash_shift_lever':'boot','dash_console_screws_bin':'lid','dash_console':'console_front','dash_console_screw_switch':'switch','dash_upper':'center','dash_lower':'center','dash_glovebox':'center','dash_airbag_door':'center','dash_lower_panel':'center'}
def rw(f,fn):
    t=open(f'{D}/{f}').read();u=fn(t);assert u!=t,f;open(f'{D}/{f}','w').write(u)
def dash(t):
    o=[]
    for l in t.split('\n'):
        if l.startswith('const dash') and 'dashTo' not in l:
            ps=re.split(r'(?=\bdash[A-Z]\w* = )',l);l=''.join(line(p,C[p.split(' ')[0]]) if p.split(' ')[0] in C else p for p in ps)
            if l.startswith('const dashKeyAt'):l=re.sub(rf'axis: {V}','axis: [0, 0.1736, -0.9848]',l)
        elif l.startswith('const dashTo'):l=l.replace('0.375 * n, -0.927 * n','0.1736 * n, -0.9848 * n')
        else:
            p=(re.search(r"part: '(\w+)'",l) or re.search(r"\('(\w+)'",l) or [0,''])[1]
            l=line(l,P.get(p,'panel') if 'gauge cluster' not in l else 'cluster')
        o.append(l)
    return '\n'.join(o)
rw('dash/procedures.js',dash);rw('dash/jobs.js',dash);rw('dash/parts.js',lambda t:dash(t).replace('dashOut = [0, 0.375, -0.927]','dashOut = [0, 0.1736, -0.9848]').replace('axis: [0.053, 1, -0.1]','axis: [-0.037, 0.986, 0.165]'))
def vents(t):return '\n'.join(line(l,'end_l' if 'vent_l_' in l else 'end_r' if 'vent_r_' in l else 'center') for l in t.split('\n'))
for f in('procedures','checks','parts','jobs'):rw(f'vents/{f}.js',vents)
for f in('procedures','checks','parts','jobs'):rw(f'conlock/{f}.js',lambda t:'\n'.join(line(l,'lid') for l in t.split('\n')))
near=lambda m,g,c:np.linalg.norm(num(m)-np.array(c))<.35
def only(g,c):
    def fn(t):
        t=re.sub(rf'from: ({V}), at: ({V})',lambda m:view(m,g) if near(m[2],g,c) else m[0],t)
        return re.sub(rf'\b(pivot|label|anchor): ({V})',lambda m:f'{m[1]}: {fmt(pt(g,num(m[2])))}' if near(m[2],g,c) else m[0],t)
    return fn
for f in('procedures','checks','parts'):rw(f'mirrors/{f}.js',only('mirror',(1.85,-1.28,-8.45)))
for f in('procedures','checks'):rw(f'windows/{f}.js',only('switch',(0,-2.7,-11.6)))
def radio(t):return re.sub(rf'from: ({V}), at: ({V})',lambda m:view(m,'panel') if abs(num(m[2])[0])<.6 and -9.4<num(m[2])[2]<-8.7 else m[0],t)
rw('speakers/procedures.js',radio)
PLUG="view: { from: [1.5, 1.5, -13.6], at: [0.29, -0.95, -10.5] }, seeThrough: ['dash_radio', 'dash_radio_trim', 'dash_center_frame', 'dash_center_panel_cut', 'dash_upper', 'dash_lower', 'dash_heater_panel']"
rw('speakers/checks.js',lambda t:'\n'.join(re.sub(rf'view: {{ from: {V}, at: {V} }}',lambda m:PLUG,l) if "part: 'dash_radio_plug'" in l and 'view: {' in l else radio(l) for l in t.split('\n')))
# set by hand on the new surfaces
S={'dash_upper':[-1.4,.9,-10.55],'dash_glovebox':[-3.3,-.91,-10.63],'dash_airbag_door':[-3.39,.15,-10.51],'dash_lower_panel':[3.1,-1.36,-10.32],'dash_shift_lever':[-.01,-2.05,-12.19],'dash_shift_boot':[.27,-2.39,-12.93]}
def hand(t):
    o=[]
    for l in t.split('\n'):
        m=re.search(r"\('(\w+)'",l)
        if m and m[1] in S:l=re.sub(rf'anchor: {V}',f'anchor: {fmt(S[m[1]])}',l)
        o.append(l)
    return '\n'.join(o)
rw('dash/parts.js',hand)
def hand2(t):
    o=[]
    for l in t.split('\n'):
        if "part: 'dash_shift_lever'" in l:l=re.sub(rf'label: {V}','label: [-0.01, -2.07, -12.18]',l)
        for n,b in(("part: 'dash_lower_panel'",[3.6,-1.45,-9.9]),("part: 'dash_lower_panel_screw'",[3.55,-1.9,-9.32])):
            if n in l:l=re.sub(rf'from: ({V}), at: ({V})',lambda m:f"from: {fmt(np.array(b)+num(m[1])-num(m[2]))}, at: {fmt(b)}",l)
        o.append(l)
    return '\n'.join(o)
rw('dash/procedures.js',hand2)
# the lever is steeper now: ways that go past it
def ways(t):
    for a,b in(('const dashConsolePath = [[0, 0.35, -0.1], [0, 3.6, -0.5]]','const dashConsolePath = [[0, 0.1, -0.1], [0, 1.0, -0.1], [0, 3.6, -0.4]]'),
        ("['dash_transceiver', 'dash_transceiver_bracket', 'dash_transceiver_cable'], 0.7)","['dash_transceiver', 'dash_transceiver_bracket', 'dash_transceiver_cable'], 0.32)"),
        ("out: [dashTo(0.4), dashTo(2.4)] }, removes: ['dash_transceiver'","out: [[0, 0.08, -0.32], [0, 0.85, -0.36], [0, 1.8, -2.4]] }, removes: ['dash_transceiver'")):
        assert t.count(a)==1,a;t=t.replace(a,b)
    return t
rw('dash/procedures.js',ways)
rw('dash/parts.js',lambda t:re.sub(r"(  \.\.\.dash\('dash_shift_lever', .*\n)",r"\1  ...dash('dash_shift_dust_boot', 'Shift lever dust boot', { anchor: [0.2, -3.75, -12.2], specs: [['Location', 'On the transmission, under the console']] }),\n  ...dash('dash_shift_lever_bolts', 'Shift lever bolts', { axis: [0, 1, 0], anchor: [0.275, -3.8, -12.19], specs: [['Quantity', '3'], ['Torque', '70–95 in-lb']] }),\n",t))
rw('dash/details.js',lambda t:t.replace("  dash_shift_lever: {","  dash_shift_dust_boot: { does: 'Keeps dirt out of the transmission where the shift lever goes in.' },\n  dash_shift_lever_bolts: { does: 'Hold the shift lever and its dust boot on the transmission.' },\n  dash_shift_lever: {"))
open(D+'/.moved','w').write('final place\n')
