"""moved files of the jobs that hang on the dash: x_<key>.blend, anchors.json, <key>.glb.txt from the live ones.  python3 make_jobs.py SRC(model-src) APP OUT"""
import bpy,sys,json,base64,struct,shutil,os,numpy as np
from mathutils import Matrix
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));H=os.path.dirname(os.path.abspath(__file__))+'/';import place
S,A,O=sys.argv[1:4];
I=json.load(open(H+'interface.json'));place.G['mirror']=np.array(I['mirror_switch']['move_from_first'])
def grp(n):
    if n.startswith(('vent_cl','vent_cr')):return 'center'
    if n.startswith('vent_l'):return 'end_l'
    if n.startswith('vent_r'):return 'end_r'
    if n.startswith('conlock_'):return 'lid'
    if n.startswith('mirror_switch'):return 'mirror'
    if n.startswith('door_window_switch'):return 'switch'
B=Matrix.Translation((0,-9,0));Q=np.array([[1,0,0],[0,0,1],[0,-1,0.]])       # car -> app axes
def joints(key,d):
    R=json.load(open(f'{S}/jobs/{key}/anchors.json'));A=R.get('joints',R)
    for n,v in A.items():
        if not isinstance(v,dict) or 'a' not in v or v.get('on'):continue
        g=grp(v['b']) or grp(v['a'])
        if not g:continue
        m=np.array(place.G[g]);v['at']=[round(float(x),3) for x in (m@np.array([v['at'][0],v['at'][1]-9,v['at'][2],1]))[:3]]
        for q in('dir','axis','x','y','up'):
            if isinstance(v.get(q),list) and len(v[q])==3:v[q]=[round(float(x),4) for x in m[:3,:3]@np.array(v[q])]
    json.dump(R,open(d+'/anchors.json','w'),indent=1)
for key,f in(('vents','x_vents'),('conlock','x_conlock'),('mirrors','x_mirrors'),('windows','x_door')):
    d=f'{O}/{key}';os.makedirs(d,exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=f'{S}/jobs/{key}/{f}.blend');n=0;par={}
    for o in bpy.data.objects:
        g=grp(o.name)
        if g and o.parent and grp(o.parent.name):raise SystemExit('parented '+o.name)
        if g and o.type=='MESH':o.matrix_basis=B@o.matrix_basis;place.move(o,g);n+=1
    bpy.ops.wm.save_as_mainfile(filepath=f'{d}/{f}.blend',compress=True);joints(key,d)
    k2='door' if key=='windows' else key;b=base64.b64decode(open(f'{A}/model/{k2}.glb.txt').read());L=struct.unpack('<I',b[12:16])[0];G=json.loads(b[20:20+L]);m=0
    for x in G['nodes']:
        g=grp(x.get('name',''))
        if not g:continue
        assert 'matrix' not in x and 'rotation' not in x,x['name']
        M=np.array(place.G[g]);t=np.array(x['translation'])*10;w=M@np.array([t[0],-t[2]-9,t[1],1]);x['translation']=[round(float(v)/10,6) for v in(w[0],w[2],-w[1])]
        R=Q@M[:3,:3]@Q.T
        if abs(R-np.eye(3)).max()>1e-6:q=Matrix(R.tolist()).to_quaternion();x['rotation']=[q.x,q.y,q.z,q.w]
        m+=1
    j=json.dumps(G,separators=(',',':')).encode();j+=b' '*(-len(j)%4);r=b[20+L:]
    b=b[:8]+struct.pack('<I',20+len(j)+len(r))+struct.pack('<I',len(j))+b'JSON'+j+r
    open(f'{d}/{k2}.glb.txt','w').write(base64.b64encode(b).decode());print(key,n,'objects',m,'nodes',len(b))
