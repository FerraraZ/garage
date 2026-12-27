"""shared: whole live car + accepted groups + one group on top. objs(group, near=cm) -> {name: object}, mine"""
import bpy,sys,os,glob,json,re
sys.path.insert(0,'/home/user/w/src2/model')
W='/home/user/w/'
OBJ=json.load(open(W+'kit/objects.json'))
def deltas(g):
    import anchors
    for f in sorted(glob.glob(W+'accepted/*/anchors.json'))+[W+f'groups/{g}/anchors.json']:
        if os.path.exists(f) and not (f.startswith(W+'accepted/'+g+'/')):
            for k,v in json.load(open(f)).items():
                if v is None:anchors.JOINTS.pop(k,None)
                else:anchors.JOINTS[k]=v
def lib_(f,names=None):
    with bpy.data.libraries.load(f) as(a,b):b.objects=[n for n in a.objects if names is None or n in names]
    r={}
    for o in b.objects:
        if o and o.type=='MESH' and len(o.data.polygons):r[re.sub(r'\.\d+$','',o.name)]=o
    return r
def objs(g,near=1.0,everything=False):
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    mine=lib_(W+f'groups/{g}/{g}.blend');import mathutils
    lo=[min(min((o.matrix_world@mathutils.Vector(q))[i] for q in o.bound_box) for o in mine.values())-near for i in range(3)];hi=[max(max((o.matrix_world@mathutils.Vector(q))[i] for q in o.bound_box) for o in mine.values())+near for i in range(3)]
    old=set(json.load(open(W+f'groups/{g}/group.json')).get('replaces',[]))
    use={n for n,d in OBJ.items() if n not in mine and n not in old and (everything or all(d['lo'][i]<=hi[i] and d['hi'][i]>=lo[i] for i in range(3)))}
    acc={}
    for f in sorted(glob.glob(W+'accepted/*/*.blend')):
        if f.split('/')[-2]!=g:
            acc.update(lib_(f))
    U=lib_(W+'base/live.blend',use-set(acc));U.update({n:o for n,o in acc.items() if n not in mine});U.update(mine)
    for n,o in U.items():
        if o.name not in bpy.context.scene.collection.objects:bpy.context.scene.collection.objects.link(o)
        o['nm']=n
    return U,set(mine)
