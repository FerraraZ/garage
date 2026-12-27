"""A delivered .blend points at textures on its maker's disk. Take ours by name and pack them in: python3 pack_tex.py FILE.blend ..."""
import bpy,sys,os
X='/mnt/project-files/garage-app/model-src/model/tex/'
for f in sys.argv[1:]:
    bpy.ops.wm.open_mainfile(filepath=f);bpy.context.preferences.filepaths.save_version=0;n=0;bad=[]
    for i in bpy.data.images:
        if i.packed_file or i.source!='FILE':continue
        p=X+os.path.basename(i.filepath.replace('\\','/'))
        if os.path.exists(p):i.filepath=p;i.reload();i.pack();n+=1
        else:bad.append(i.filepath)
    if n:bpy.ops.wm.save_mainfile()
    print(os.path.basename(f),n,'packed','MISSING '+str(bad) if bad else '')
