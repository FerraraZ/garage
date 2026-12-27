"""Puts the new body into a copy of model-src: python3 body/integrate.py COPY"""
import json,re,sys,os,shutil,subprocess
W=sys.argv[1];S='/mnt/project-files/garage-app/model-src';H='/root/m'
subprocess.run(['python3',H+'/body/merge3.py',S,W],check=True)
L=lambda p:json.load(open(p))
# lines: only the way between the ends changes; one line per entry as in the file
mine={x['id']:x for x in L(H+'/spec/lines.json')};t=open(S+'/spec/lines.json').read();n=0
for d in json.loads(t):
    m=mine[d['id']]
    if m==d:continue
    assert {**d,'path':m['path']}==m,d['id'];k=t.index(f'"id": "{d["id"]}"');a=t.index('"path":',k)+7;e=json.JSONDecoder().raw_decode(t[a:].lstrip());a+=len(t[a:])-len(t[a:].lstrip())
    t=t[:a]+json.dumps(m['path'])+t[a+e[1]:];n+=1
open(W+'/spec/lines.json','w').write(t);assert {x['id']:x for x in L(W+'/spec/lines.json')}=={k:{**v} for k,v in mine.items()};print('lines changed',n)
# solids.py: the old body, crossmember, engine mounts and steering gear go; parts/body.blend comes in
s=open(S+'/model/solids.py').read()
def drop(a,b):
    global s
    i=s.index(a);j=s.index(b,i)+len(b);s=s[:i]+s[j:]
drop("def emount():","group('engine_mounts',emount)\n")
drop("def firewall():","group('steering_gear',lambda:(steer(),[box('g',(x,10.4,-58.4),(3,6.4,4.4),'castdk',.4) for x in(-24,20)]))\n")
a="for n_,o_ in drive.add(lib.col,MATS).items():globals()['D_'+n_]=o_"
i=s.index(a);j=s.index('\n',i)+1
s=s[:j]+"drive.structure(lib.col,MATS)                                                # body panels, frame rails, crossmember, engine mounts, steering gear (scripts in body/)\n"+s[j:]
# small brackets that stood on the old rail height: legs end on the new rail top (z -27.5) with a flat foot
for a,b in((",box('k',(-43.9,7.4,-30),(3,.5,14.8),'zinc',.1)",",box('k',(-43.9,7.4,-25.05),(3,.5,4.9),'zinc',.1),box('k',(-43.9,7.4,-27.3),(3,2.5,.4),'zinc',.1)"),
 ("box('d',(-42,15.5,-29.6),(.5,3,16),'zinc',.1)","box('d',(-42,15.5,-24.55),(.5,3,5.9),'zinc',.1);box('d',(-42,15.5,-27.3),(2.5,3,.4),'zinc',.1)"),
 ("tube('l',[(-35.6,-12.6,-26.6),(-37.4,-12.6,-30.5),(-40.6,-12.6,-34.6),(-42.6,-12.6,-37.6)],.55,'zinc',12,flat=1.6)","tube('l',[(-35.6,-12.6,-26.0),(-37.2,-12.6,-26.9),(-39.4,-12.6,-27.22),(-43.4,-12.6,-27.22)],.28,'zinc',12,flat=3.2)"),
 ("box('l',(-35.6,-12.6,-22.6),(1.2,1.6,10),'castdk',.2)","box('l',(-35.6,-12.6,-22.0),(1.2,1.6,8.6),'castdk',.2)")):
    assert a in s,a;s=s.replace(a,b)
open(W+'/model/solids.py','w').write(s)
d=open(S+'/model/drive.py').read();k=d.index('def inlet_pipe(ob):')
d=d[:k]+'''def structure(col,mats):
    """the car round the engine: parts/body.blend, built by body/*.py on the shared outline model/body_if.py"""
    with bpy.data.libraries.load(f'{A.ROOT}/parts/body.blend') as(a,b):b.objects=list(a.objects)
    for o in b.objects:
        o.name=o.name.split('.')[0];o['finished']=True;o['sys']='solids';col.objects.link(o)
        for s in o.material_slots:s.material=mats[s.material.name.split('.')[0]]
'''+d[k:]
open(W+'/model/drive.py','w').write(d)
sa=open(S+'/model/sys_air.py').read();ma=open(H+'/model/sys_air.py').read()
old=[l for l in sa.split('\n') if l.strip().startswith("bare('air_pipe_5'")][0];new=[l for l in ma.split('\n') if l.strip().startswith("bare('air_pipe_5'")][0]
open(W+'/model/sys_air.py','w').write(sa.replace(old,new))
for f in('sys_oil_ps_ac',):assert open(S+f'/model/{f}.py').read()==open(H+f'/model/{f}.py').read()
shutil.copy(H+'/model/body_if.py',W+'/model/')
os.makedirs(W+'/body',exist_ok=True)
for f in 'start crossmember engine_mounts steering_gear frame_rails inner_fenders strut_towers firewall radiator_support'.split():shutil.copy(H+f'/body/{f}.py',W+'/body/')

# the register of finished parts
R=L(S+'/spec/solids.json');U=dict(body=['Firewall, cowl, floor and gearbox tunnel','seen'],frame_rail_left=['Front frame rail, driver\'s side','manual'],inner_fender_left=['Inner fender, driver\'s side','seen'],strut_tower_left=['Strut tower, driver\'s side','seen'],strut_bracket_left=['Strut bar bracket, driver\'s side','seen'],
 radiator_support=['Radiator support, upper','seen'],radiator_lower_support=['Radiator support, lower','estimate'],radiator_support_bolts=['Radiator support bolts','estimate'],subframe=['Front crossmember','manual'],front_crossbar=['Front crossbar','manual'],crossmember_nuts=['Crossmember nuts','manual'],crossmember_bolts=['Crossmember bolts','manual'],
 engine_mount_left=['Engine mount, driver\'s side','manual'],engine_mount_bolts=['Engine mount bracket bolts','manual'],engine_mount_nuts=['Engine mount nuts','manual'],steering_gear=['Steering gear','manual'],steering_gear_clamps=['Steering gear clamps','manual'],steering_gear_bolts=['Steering gear clamp bolts','manual'])
R.pop('engine_mounts')
for k,(n,c) in U.items():
    for a,b in((k,n),(k.replace('_left','_right'),n.replace("driver's","passenger's"))):R[a]=dict(name=b,page=4536 if a in('subframe','front_crossbar','crossmember_nuts','crossmember_bolts') else 6301 if 'engine_mount' in a else 5101 if 'steering' in a else None,confidence=c)
json.dump(R,open(W+'/spec/solids.json','w'),indent=1,ensure_ascii=False)

# holes pressed into the panels are open on purpose
E=L(S+'/spec/open_ends.json')
E.update({'body tube end':'pressed holes and grommet seats of the firewall and cowl','frame_rail_left tube end':'pressed access holes and drain holes of the rail','frame_rail_right tube end':'pressed access holes and drain holes of the rail'})
json.dump(E,open(W+'/spec/open_ends.json','w'),indent=1)
# shoulders and heads that lie on the part they hold, a few hundredths beside the joint
C=L(S+'/spec/allowed_contacts.json')
C['contacts']+=json.load(open(H+'/body/contacts.json'))
json.dump(C,open(W+'/spec/allowed_contacts.json','w'),indent=1)
