"""Pictures of one group:   python kit/pic.py GROUP close [OBJECT]      4 views of your parts alone   -> groups/GROUP/close.jpg
                            python kit/pic.py GROUP car "ex,ey,ez,tx,ty,tz,fov" [hide,prefixes] [OUT.jpg]   in the car, eye and target in cm -> groups/GROUP/car.jpg
                            python kit/pic.py GROUP old ...                 same as car but with the old part (for comparison) -> old.jpg
Then look at the picture with Read. 10-25 s each."""
import sys,math,os;a=sys.argv[1:];g,mode=a[:2];sys.path.insert(0,'/home/user/w/kit');import scene;from scene import *
from mathutils import Vector as V
s=bpy.context.scene;R=W+f'groups/{g}/'
if mode=='close':
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    U=lib_(R+g+'.blend');U={n:o for n,o in U.items() if len(a)<3 or n==a[2]}
    for o in U.values():s.collection.objects.link(o)
elif mode=='car':U,_=objs(g,everything=True)
else:
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    U=lib_(W+'base/live.blend')
    for o in U.values():s.collection.objects.link(o)
T=W+'src2/model/tex/'
for i in bpy.data.images:
    b=os.path.basename(i.filepath)
    if b and not i.packed_file and os.path.exists(T+b):i.filepath=T+b
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=14;s.cycles.use_denoising=True;s.cycles.max_bounces=4;s.render.threads_mode='FIXED';s.render.threads=2
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.8,.87,1,1);bg.inputs[1].default_value=.8
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='JPEG'
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co;c.clip_start=.2;c.clip_end=2000;Ls=[]
for e in(2.7,1.8):
    l=bpy.data.lights.new('l','SUN');l.energy=e;l.angle=.25;q=bpy.data.objects.new('l',l);s.collection.objects.link(q);Ls.append(q)
def shot(eye,tgt,fov,res,out):
    c.angle=math.radians(fov);co.location=V(eye);co.rotation_euler=(V(eye)-V(tgt)).to_track_quat('Z','Y').to_euler();M=co.rotation_euler.to_matrix()
    for q,d in zip(Ls,((-1,1.3,1.2),(1.2,.2,.7))):q.rotation_euler=(M@V(d)).to_track_quat('Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=res;s.render.filepath=out;bpy.ops.render.render(write_still=True)
if mode=='close':
    from PIL import Image
    B=[o.matrix_world@V(q) for o in U.values() for q in o.bound_box];lo=V([min(q[i] for q in B) for i in range(3)]);hi=V([max(q[i] for q in B) for i in range(3)]);m=(lo+hi)/2;r=(hi-lo).length/2;im=Image.new('RGB',(1300,1300))
    for k,d in enumerate(((-.6,-1,.7),(1,-.5,.9),(.6,1,.5),(-1,.3,-.5))):
        d=V(d).normalized();f=f'{R}_c{k}.jpg';shot(m+d*(r/math.sin(math.radians(15))*.86),m,30,(646,646),f);im.paste(Image.open(f),(k%2*654,k//2*654));os.remove(f)
    im.save(R+'close.jpg',quality=90);print(R+'close.jpg')
else:
    q=[float(x) for x in a[2].split(',')];h=[x for x in (a[3] if len(a)>3 else '').split(',') if x]
    for n,o in U.items():o.hide_render=any(n.startswith(x) for x in h)
    out=a[4] if len(a)>4 else R+mode+'.jpg';shot(q[:3],q[3:6],q[6],(1200,900),out);print(out)
