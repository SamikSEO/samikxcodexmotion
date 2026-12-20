"""Blender background validation of packaged character data. No image generation."""
import sys
from pathlib import Path
import bpy
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portraits import CAST, verified

def check(name):
    path = verified(name)
    bpy.ops.wm.open_mainfile(filepath=str(path), load_ui=False, use_scripts=False)
    s = bpy.context.scene
    assert not bpy.data.libraries and not bpy.data.texts
    assert (s.frame_start,s.frame_end,s.render.fps)==(1,72,24)
    assert (s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage)==(1080,1920,100)
    group = bpy.data.collections[CAST[name]['collection']]
    objs = list(group.all_objects)
    assert len(objs)==CAST[name]['objects'] and s.camera not in objs and s.camera.animation_data
    rig, = [o for o in objs if o.type=='ARMATURE']
    assert len(rig.data.bones)==52 and rig.animation_data
    face = next(o for o in objs if o.name.startswith('Face_and_hands'))
    assert 'jawOpen' in face.data.shape_keys.key_blocks
    keys = [o.data.shape_keys.key_blocks for o in objs if getattr(o.data,'shape_keys',None)]
    controls = [next(k[label] for k in keys if label in k) for label in ('close','irisClose','strain','jawOpen','fan','sway')]
    values=[]
    groups=[]
    for side in ['Left','Right']:
        for digit in ['Index','Middle','Ring','Pinky']:
            idx=face.vertex_groups[side+'Hand'+digit+'3'].index
            ids=[v.index for v in face.data.vertices if any(g.group==idx and g.weight>.48 for g in v.groups)]
            assert ids
            groups.append(ids)
    gaps=[]
    for f in range(1,73):
        s.frame_set(f)
        values.append([k.value for k in controls])
        if 20<=f<=28:
            mesh=face.evaluated_get(bpy.context.evaluated_depsgraph_get())
            p=np.empty((len(mesh.data.vertices),3),np.float32)
            mesh.data.vertices.foreach_get('co',p.ravel())
            y=p@np.array(mesh.matrix_world[1][:3])+mesh.matrix_world[1][3]
            gaps.extend(abs(y[ids].max()+.455)*1000 for ids in groups)
    assert np.all(np.ptp(values,axis=0)>.01), (name,np.ptp(values,axis=0))
    assert np.isfinite(gaps).all() and max(gaps)<1, (name,max(gaps))
    print('PASS',name,'peak plane deviation mm',round(float(max(gaps)),3),flush=True)

args = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
for actor in args or CAST:
    check(actor)
