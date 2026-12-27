"""Puts finished objects into a big .blend: same name = replaced, new name = added.   python3 next-tools/replace_in_blend.py BIG.blend NEW.blend [NEW2.blend ...]
Shared materials stay one copy, and a replaced object keeps its custom properties (bake order and so on)."""
import bpy,os,re,sys
base=lambda n:re.sub(r'\.\d{3}$','',n)
def load(f):
    with bpy.data.libraries.load(f) as(a,b):b.objects=list(a.objects)
    return [o for o in b.objects if o]
out,*src=sys.argv[1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
all_=load(out);by={o.name:o for o in all_};mats={m.name:m for m in bpy.data.materials}
for f in src:
    for o in load(f):
        name=base(o.name);old=by.get(name)
        if old:
            for k,v in old.items():
                if k not in o:o[k]=v
            assert not old.parent and not old.children,name+' has a parent or children'
            print('replaced',name,len(old.data.vertices),'->',len(o.data.vertices),'vertices');all_.remove(old);bpy.data.objects.remove(old)
        else:print('added',name,len(o.data.vertices),'vertices')
        o.name=name;by[name]=o;all_.append(o)
        for i,m in enumerate(o.data.materials):
            if m and base(m.name) in mats:o.data.materials[i]=mats[base(m.name)]
            elif m:mats[m.name]=m
bpy.data.libraries.write(out+'.new',set(all_),fake_user=True,compress=True);os.replace(out+'.new',out);print(len(all_),'objects')
