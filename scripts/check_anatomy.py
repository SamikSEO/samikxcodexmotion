"""Blender-only anatomy regression. Changes stay in memory."""
import sys
from pathlib import Path
import bpy
import numpy as np
from mathutils import Quaternion

sys.path.insert(0,str(Path(__file__).resolve().parent))
from portraits import CAST,verified
from performance import anatomy,character,coords,sculpt


def evaluated(obj):
    return coords(obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices)


for name in CAST:
    bpy.ops.wm.open_mainfile(filepath=str(verified(name)),load_ui=False,use_scripts=False)
    scene=bpy.context.scene
    group=bpy.data.collections[CAST[name]['collection']]
    rig,skin=character(group)
    suit=next(o for o in group.all_objects if o.name.startswith('Wardrobe'))
    protected={g.index for g in skin.vertex_groups if g.name=='Head' or
               ('Hand' in g.name and g.name.endswith('3'))}
    ids=[v.index for v in skin.data.vertices if any(g.group in protected and g.weight>0 for g in v.groups)]
    assert len(ids)>1000
    sculpt(group)
    samples={}
    for f in (1,35,72):
        scene.frame_set(f)
        samples[f]=(evaluated(skin),evaluated(suit))
    assert anatomy(group)==32
    for f,pair in samples.items():
        scene.frame_set(f)
        for obj,base,cap in zip((skin,suit),pair,(.00281,.00601)):
            delta=np.linalg.norm(evaluated(obj)-base,axis=1)
            assert 1e-6<delta.max()<cap,(name,obj.name,f,delta.max())
            if obj==skin:
                assert delta[ids].max()<1e-6
            assert all(c.is_valid for c in obj.data.shape_keys.animation_data.drivers)
    # Verify a pure roll produces no bulge and actual bends engage both knees.
    rig.animation_data_clear()
    for side in ('Left','Right'):
        leg=rig.pose.bones[side+'Leg']
        key=suit.data.shape_keys.key_blocks['Anatomy_'+side+'Knee']
        for axis,active in [((0,1,0),False),((1,0,0),True)]:
            leg.rotation_quaternion=Quaternion(axis,1.)
            bpy.context.view_layer.update()
            assert key.value>.2 if active else key.value<1e-5
    print('PASS',name,flush=True)
