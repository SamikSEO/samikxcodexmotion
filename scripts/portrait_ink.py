"""Ink pass for a working copy of a Portrait study. No automatic encoding."""
from pathlib import Path
import sys,ctypes as c
import bpy,numpy as np

def co(block):
    data=np.empty((len(block),3),np.float32)
    block.foreach_get('co',data.ravel())
    return data

library,folder,first,last=sys.argv[sys.argv.index('--')+1:]
s=bpy.context.scene
camera=s.camera
objs=list(s.objects)
if not camera or not s.frame_start<=int(first)<=int(last)<=s.frame_end:
    raise ValueError('Missing camera or invalid frame range')
lib=c.CDLL(str(Path(library).resolve(strict=True)))
fp=c.c_void_p;ii=c.c_int
lib.setup.argtypes=[ii,ii,fp,fp,ii]
lib.mesh.argtypes=[ii,ii,fp,fp,fp,fp,fp]
lib.finish.argtypes=[fp]
lib.setup.restype=lib.mesh.restype=lib.finish.restype=None
out=Path(folder)
out.mkdir(parents=True,exist_ok=False)
w,h=1080,1920
image=np.empty((h,w,4),np.uint8)
for t in range(int(first),int(last)+1):
    s.frame_set(t)
    g=bpy.context.evaluated_depsgraph_get()
    cache={}
    M=camera.matrix_world
    eye=M.translation;right=M.col[0].xyz;up=M.col[1].xyz;direction=-M.col[2].xyz
    cam=np.array([*eye,*right,*up,*direction,48/36,-eye.y-.15,.07,0,3]+[10]*24,'f')
    light=np.array([-.27,-.46,1.85,.37,.11,1.59],'f')
    lib.setup(w,h,cam.ctypes.data,light.ctypes.data,2)

    for o in objs:
        if o.type!='MESH' or o.hide_render:continue
        # The opaque CPU pass would turn transparent greenhouse glazing into walls.
        if o.active_material and o.active_material.name.startswith('Stage glass'):continue
        ob=o.evaluated_get(g);mesh=ob.data;M=ob.matrix_world
        if o not in cache:
            mesh.calc_loop_triangles()
            if not mesh.loop_triangles:continue
            idx=np.empty(len(mesh.loop_triangles)*3,np.int32)
            mesh.loop_triangles.foreach_get('vertices',idx)
            pal=[]
            for m in mesh.materials:
                a=[int(max(0,min(1,x))**(1/2.2)*255) for x in m.diffuse_color[:3]]
                tag=3 if m.name.startswith('Brass') else 1 if 'Skin' in m.name else 5 if m.name.startswith(('Window','Glint','Mantle','Strand','Light','Auburn','Coffee','Ruby','Sun')) else 2 if m.name.startswith(('Oak','Walnut')) else 7
                if m.name.startswith('Stage brass'):tag=3
                if m.name.startswith(('Stage oak','Stage pine','Stage dark')):tag=2
                if m.name.startswith(('Stage sky','Stage fire')):tag=5
                pal.append(tag<<24|a[0]<<16|a[1]<<8|a[2])
            colors=np.array([pal[f.material_index] if pal else 0x777777 for f in mesh.loop_triangles],np.int32)
            cache[o]=idx,colors
        idx,colors=cache[o]
        pos=co(mesh.vertices);normal=np.empty_like(pos)
        mesh.vertices.foreach_get('normal',normal.ravel())
        mat=np.array([*list(M)[:3],*list(M.to_3x3().inverted_safe().transposed().to_4x4())[:3]],'f')
        if len(pos)>=500000 or idx.min()<0 or idx.max()>=len(pos):raise ValueError('Mesh outside ink capacity')
        lib.mesh(len(pos),len(colors),*[a.ctypes.data for a in (mat,pos,normal,idx,colors)])
    lib.finish(image.ctypes.data)
    image.tofile(out/f'{w}-{t:03d}.raw')
