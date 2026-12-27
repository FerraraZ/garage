"""python3 model/x_roof_pic.py OUT.jpg 'eye s,v,w' 'target s,v,w' fov [open=1] [only=a,b] [hide=a,b] [explode=1] [res=1000] [car=1] [side=_r]; latch axes unless car=1. opened by the same poses as notes.json"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,math,json,numpy as np
from mathutils import Vector as V,Matrix
RT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1:];out,e,t,fov=A[:4];K=dict(a.split('=',1) for a in A[4:])
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
with bpy.data.libraries.load(RT+'/work/x_roof.blend') as(a,b):b.objects=a.objects
N=json.load(open(RT+'/work/frame.json'));C0=V(N['origin']);R=Matrix([[N['s'][i],N['v'][i],N['w'][i]] for i in range(3)])
loc=(lambda p:V(p)) if 'car' in K else (lambda p:C0+R@V(p))
F=lambda x:[float(q) for q in x.split(',')]
only=K.get('only','').split(',') if 'only' in K else None;hide=K.get('hide','').split(',') if 'hide' in K else []
O={}
for o in b.objects:
    n=o.name;tw=n.endswith('_r');bn=n[:-2] if tw else n
    if (only and not any(bn=='roof_'+q for q in only)) or any(bn=='roof_'+q for q in hide) or (only and tw):continue
    s.collection.objects.link(o);O[n]=o
bpy.context.view_layer.update()
def turn(o,piv,axis,deg,mv):o.matrix_world=Matrix.Translation(V(mv))@Matrix.Translation(V(piv))@Matrix.Rotation(math.radians(deg),4,V(axis))@Matrix.Translation(-V(piv))@o.matrix_world
if 'open' in K:
    for p in json.load(open(RT+'/work/notes.json'))['open_pose']:
        for n in p['parts']:
            if n in O:turn(O[n],p['pivot'],p['axis'],p['deg'],p['move'])
if 'explode' in K:
    for n,m in json.loads(K['explode']).items():
        if 'roof_'+n in O:O['roof_'+n].matrix_world=Matrix.Translation(R@V(m))@O['roof_'+n].matrix_world
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=int(K.get('spp',20));s.cycles.use_denoising=True;s.cycles.max_bounces=4
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes['Background'].inputs[0].default_value=(.9,.93,1,1);nt.nodes['Background'].inputs[1].default_value=float(K.get('amb',.55))
lp=nt.nodes.new('ShaderNodeLightPath');bg=nt.nodes.new('ShaderNodeBackground');bg.inputs[0].default_value=(.8,.8,.82,1);mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(lp.outputs[0],mx.inputs[0]);nt.links.new(nt.nodes['Background'].outputs[0],mx.inputs[1]);nt.links.new(bg.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],nt.nodes['World Output'].inputs[0])
E_,T=loc(F(e)),loc(F(t));D=(E_-T);q=D.to_track_quat('Z','Y');k=D.length
for off,en in(((-.7,.6,.5),70),((.9,.3,.3),35),((0,-.8,.4),18)):
    l=bpy.data.lights.new('l','AREA');l.energy=en*k*k*.9*float(K.get('key',.4));l.size=k*.35;ob=bpy.data.objects.new('l',l);ob.location=T+q@(V(off)*k);ob.rotation_euler=(T-ob.location).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(ob)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co;co.matrix_world=Matrix.LocRotScale(E_,q,None);cam.lens_unit='FOV';cam.angle=math.radians(float(fov));cam.clip_start=.1;cam.clip_end=2000
if 'up' in K:
    z=D.normalized();x=V(F(K['up'])).cross(z).normalized();co.matrix_world=Matrix.LocRotScale(E_,Matrix((x,z.cross(x),z)).transposed().to_quaternion(),None)
r=int(K.get('res',1000));s.render.resolution_x=r;s.render.resolution_y=r*3//4;s.view_settings.view_transform='AgX';s.view_settings.exposure=float(K.get('exp',.2));s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=92;s.render.filepath=os.path.abspath(out);bpy.ops.render.render(write_still=True)
