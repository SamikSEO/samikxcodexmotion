"""Validate stage data in memory. Never render or write a project."""
from pathlib import Path
import sys,bpy,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stage_library import stage,SETS,LOOKS,ORIGINAL
from mathutils import Vector

for place in SETS:
    for look in LOOKS:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        s=bpy.context.scene
        g=stage(place,look)
        bpy.context.view_layer.update()
        meshes=[o for o in g.objects if o.type=='MESH']
        lamps=[o for o in g.objects if o.type=='LIGHT']
        assert len(lamps)==3 and all(l.data.energy>0 for l in lamps)
        assert len(meshes)>20 and g['place']==place and g['look']==look
        assert not s.camera
        if place not in ORIGINAL:
            assert all(o.active_material and o.active_material.use_nodes for o in meshes)
            assert all(all(math.isfinite(x) and x>0 for x in o.dimensions) for o in meshes if not o.name.startswith('Sail'))
            assert not bpy.data.libraries
            dg=bpy.context.evaluated_depsgraph_get()
            for x in [-.59,0,.59]:
                for y in [-.6,0,.6]:
                    hit,pos,*_=s.ray_cast(dg,Vector((x,y,2.1)),Vector((0,0,-1)),distance=2.15)
                    assert hit and abs(pos.z)<.02,(place,x,y,pos)
                for z in [.5,1.2,1.72]:
                    assert not s.ray_cast(dg,Vector((x,-3,z)),Vector((0,1,0)),distance=3.5)[0],place
        print('PASS',place,look,len(meshes),flush=True)
