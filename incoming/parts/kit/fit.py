"""Fit check of one group:  python kit/fit.py GROUP     (python = /home/user/w/venv/bin/python, about 10-20 s)
Uses groups/GROUP/GROUP.blend and groups/GROUP/anchors.json (only new or changed joints; null removes one). Prints one line per problem, then a summary.
Contact places (pads) are measured again by this script, but at, dir and size stay yours: contact must lie round `at`, over `size`."""
import sys,os,json,re,time;t0=time.time()
g=sys.argv[1];sys.path.insert(0,'/home/user/w/kit');import scene;from scene import *
sys.argv=['x'];os.chdir('/home/user/w/src2')
import joints as J,anchors;from joints import *
WW='/home/user/w/'
deltas(g);cfg=json.load(open(WW+f'groups/{g}/group.json'));U,mine=objs(g,1.0);P={}
for n,o in U.items():P[n]=Part(o);P[n].name=n
F=[];say=lambda k,i,x,t:F.append((k,i,x,t));SETS=re.compile(r'(bolts|screws|nuts|studs|clips|clamps|pins|fittings|washers|springs|seals|grommets)$')
JT=anchors.JOINTS;ends=line_table();mj={i:j for i,j in JT.items() if (j['a'] in mine or j['b'] in mine) and not datum(j)}
for n in cfg['objects']:
    if n not in mine:say('MISSING',n,0,'object is not in the blend')
tris=0
for n in sorted(mine):
    p=P[n];w=p.weld();tr=w[p.t];tr=tr[(tr[:,0]!=tr[:,1])&(tr[:,1]!=tr[:,2])&(tr[:,0]!=tr[:,2])];tris+=len(p.t)
    e=np.sort(np.concatenate([tr[:,:2],tr[:,1:],tr[:,[0,2]]]),1);_,c=np.unique(e,axis=0,return_counts=True);op=int((c%2==1).sum())
    if op:say('OPEN MESH',n,op,f'{op} open edges')
    k=len(np.unique(p.islands()));want=cfg.get('pieces',{}).get(n,1)
    if k!=want and not SETS.search(n):say('LOOSE PIECES',n,k,f'{k} separate pieces, should be {want}')
    if not any(n in(j['a'],j['b']) for j in mj.values()):say('NO JOINT',n,0,'part has no joint')
delta={}
clouds={}
def cl(a,b):
    if (a,b) not in clouds:clouds[a,b]=cloud_of(P[a],P[b])
    return clouds[a,b]
def fps(C,k=8):
    C=np.unique(np.round(C,2),axis=0);i=[int(((C-C.mean(0))**2).sum(1).argmax())];d=((C-C[i[0]])**2).sum(1)
    while len(i)<min(k,len(C)):m_=int(d.argmax());i.append(m_);d=np.minimum(d,((C-C[m_])**2).sum(1))
    return C[i]
OWN={k for k,v in json.load(open(WW+f'groups/{g}/anchors.json')).items() if v and v.get('pads')}
full=lambda j,k:part_of(P,j,k)
for i,j in mj.items():
    if j['a'] not in P or j['b'] not in P:say('APART',i,9,f"{j['a']} or {j['b']} does not exist near your part");continue
    A,B=full(j,'a'),full(j,'b');X,Y_=cl(j['a'],j['b']);C=np.concatenate([X,Y_]);p=anchors.at(i);d=anchors.axis(i);w,h=two(j['size']);pads_old=j.pop('pads',None);own=j.get('open') is None and pads_old is None and j['type']=='face'
    if j['type'] in('face','rest'):j.pop('sink',None)
    n_mount=False
    if (pads_old is not None or j.get('open') is False or j['type'] in('rest','weld','plug','thread')) and j['type'] not in('nipple','clamp'):
        # contact sampled over the size of the joint, both surfaces within .06
        if pads_old and i in OWN:           # contact places were measured on the finished parts: at least 70 % must touch (tighter than the face test)
            gp=[gap_at(A,B,p+type(p)(tuple(q)),.6) for q in pads_old];ok=sum(x<=.13 for x in gp)/len(gp)
            if ok<.7:say("APART",i,max(gp),f'only {ok:.0%} of the measured contact places touch')
            continue
        u,v=axes(d);S=[]
        round_=not isinstance(j['size'],(list,tuple))
        for a in np.linspace(-.5,.5,11):
            for b in np.linspace(-.5,.5,11):
                if round_ and a*a+b*b>.25:continue
                q=p+u*(a*w)+v*(b*h);S.append(gap_at(A,B,q,.5)<=.06)
        cov=sum(S)/len(S);R=max(w,h)/2+.35;c=C[((C-np.array(p))**2).sum(1)<=R*R] if len(C) else C
        if j['type']=='face':
            k=0;pts=[]
            for a in np.linspace(-.5,.5,11):
                for b in np.linspace(-.5,.5,11):
                    if round_ and a*a+b*b>.25:continue
                    q=p+u*(a*w)+v*(b*h);ha,hb=near(A,q,.3),near(B,q,.3)
                    if ha and hb and ha[1]<=.08 and hb[1]<=.08 and abs(ha[2].dot(d))>.9 and abs(hb[2].dot(d))>.9:pts.append(np.array(q))
            cov=len(pts)/len(S);c=np.array(pts) if len(pts)>2 else c[:0]
            if cov<.3:say('POOR CONTACT',i,cov,f'only {cov:.0%} of the {w:g} x {h:g} contact face at {f3(p)} has both flat faces on each other (30% needed)')
        if len(c)<1:say('APART',i,gap_at(A,B,p,3),f"no contact at {f3(p)} between {j['a']} and {j['b']}");delta[i]=j;continue
        j['pads']=[[round(float(x),2) for x in q-np.array(p)] for q in fps(c)];j['open']=j.get('open')
        if j['open'] is None:j.pop('open')
    if j.get('line'):j['_line_part']=next((k for k in(j['b'],j['a']) if P[k].role=='line' and j['line'].split(':')[0] in P[k].lines),j['b'])
    r=test(i,A,B,C,ends);j.pop('_line_part',None);delta[i]=j
    if j['type'] in('face','rest') and len(X):
        x=X[covered([i],X)]
        if len(x):
            s,who=sink(A,B,x);lim=.06 if j['type']=='face' else .15
            if s>lim:r.append(('CUTTING IN',s,f'{who} is {s:.2f} deep in the other part (at most {lim})'))
    for k,x,t in r:say(k,i,x,t)
known=defaultdict(list)
for i,j in JT.items():
    if not datum(j):known[frozenset((j['a'],j['b']))].append(i)
L=sorted(P)
for a in sorted(mine):
    for b in L:
        if b==a or (b in mine and b<a) or (P[a].lo>P[b].hi+.05).any() or (P[b].lo>P[a].hi+.05).any():continue
        ids=known.get(frozenset((a,b)),[]);X,Y_=cloud_of(P[a],P[b],.05)
        if ids:
            o=X[~covered(ids,X)] if len(X) else X;o=o[~allowed(a,b,o)] if len(o) else o
            if len(o):
                s,who=sink(P[a],P[b],o)
                if s>.05:say('CUTTING IN',f'{a} x {b}',s,f'{who} reaches in at {f3(o.mean(0))}, away from their joint')
        else:
            C=np.concatenate([X,Y_]);C=C[~allowed(a,b,C)] if len(C) else C
            if len(C):
                s,who=sink(P[a],P[b],C) if len(X) else (0,'');say('TOUCHES',f'{a} x {b}',s,f'they touch at {f3(C.mean(0))} without a joint'+(f', {who} is {s:.2f} deep' if s else ''))
# what holds each part
E=defaultdict(set)
for i,j in mj.items():
    solid=lambda n:n in P and P[n].role=='solid'
    if j['b'] in mine and j['type'] in('face','bore','weld','rest','plug','thread') and solid(j['a']):
        by=j.get('by')
        if j['type']=='thread' or SETS.search(j['b']):E[j['a']].add(j['b']);E[j['b']].add(j['a']);continue
        if not by:say('NO BY',i,0,'say what holds it: "by": ["x_bolts"], "itself", "weld" or "rests"');continue
        if by=='rests':continue
        if isinstance(by,list):
            for f_ in by:
                if f_ not in P:say('NO BY',i,0,f'fastener part {f_} does not exist')
                elif not any(x['type']=='thread' and f_ in(x['a'],x['b']) for x in JT.values()):say('NO BY',i,0,f'{f_} has no thread joint')
        E[j['a']].add(j['b']);E[j['b']].add(j['a'])
    elif j['a'] in mine and j['b'] in mine:E[j['a']].add(j['b']);E[j['b']].add(j['a'])
up={n for n in E if n not in mine};st=list(up)
while st:
    for m_ in E[st.pop()]:
        if m_ not in up:up.add(m_);st.append(m_)
for n in sorted(mine-up):say('NOT HELD',n,0,'no holding joint leads from it to the body, the engine or a part already on them')
old=sum(OBJ[n]['tris'] for n in cfg.get('replaces',[])+cfg['objects'] if n in OBJ)
if tris>cfg['budget']:say('TOO HEAVY',g,tris,f"{tris} triangles, budget {cfg['budget']}")
for k,i,x,t in F:print(f'{k} | {i} | {x:.2f} | {t}')
json.dump({i:j for i,j in delta.items()},open(WW+f'groups/{g}/measured.json','w'),indent=1)
print(f"-- {g}: {len(F)} problem(s), {len(mj)} joints, {tris} triangles (before {old}, budget {cfg['budget']}), {time.time()-t0:.0f} s");sys.stdout.flush();os._exit(bool(F))
