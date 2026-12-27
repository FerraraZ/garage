"""Move a dashboard job 9 cm rearward (world y +9.0, app z -0.9). Run once per job, on a private copy, never on the delivered folder.

  python3 shift.py data DATA_FOLDER [CONST,..]  every absolute point in its .js files: at, from, anchor, pivot, label, and these constants
  python3 shift.py joints anchors.json [NAME]  joints with an absolute place whose parts begin with NAME (default: all)
  b.sh next-tools/shift.py -- blend FILE.blend [NAME]   the objects that begin with NAME (default: all)

Directions (axis, move, dir) and joints placed on another joint stay as they are. Lists what it can't decide.
"""
import sys,re,json,glob
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
what,path=a[:2];name=a[2] if len(a)>2 else ''
import os;Y=float(os.environ.get("SHIFT","9.0"));N=r'-?\d*\.?\d+'
if what=='data':
    if (mark:=path+'/.shifted') in glob.glob(path+'/.*'): sys.exit('already shifted')
    n=0;also=''.join('|'+x for x in name.split(',') if x)
    for f in sorted(glob.glob(path+'/*.js')):
        t=open(f).read()
        def go(m):
            global n;n+=1
            return f'{m[1]}{round(float(m[2])-Y/10,4):g}{m[3]}'
        t=re.sub(rf'(\b(?:at|from|anchor|pivot|label{also}) ?[:=] ?\[ ?{N}, ?{N}, ?)({N})( ?\])',go,t);open(f,'w').write(t)
        for i,l in enumerate(t.split('\n'),1):
            for m in re.finditer(rf'(\w+)( ?[:=] ?|\()(?:[^\[\]]*, ?)?\[ ?{N}, ?{N}, ?{N} ?\]',l):
                if m[1] not in('at','from','anchor','pivot','label','axis','move',*name.split(',')):print(f'LOOK {f}:{i} {m[0][:90]}')
    open(mark,'w').write('y +9.0 cm\n');print(n,'points moved')
elif what=='joints':
    j=json.load(open(path));n=0
    for k,v in j.items():
        if not isinstance(v,dict) or v.get('on'):continue
        if not(v['a'].startswith(name) or v['b'].startswith(name)):continue
        v['at'][1]=round(v['at'][1]+Y,4);n+=1
    json.dump(j,open(path,'w'),indent=1);print(n,'joints moved')
else:
    import bpy,mathutils
    bpy.ops.wm.open_mainfile(filepath=path);M=mathutils.Matrix.Translation((0,Y,0));n=0
    for o in bpy.data.objects:
        if o.parent is None and o.name.startswith(name):o.matrix_basis=M@o.matrix_basis;n+=1  # matrix_world is empty in a file without a scene
    bpy.ops.wm.save_mainfile();print(n,'objects moved')
