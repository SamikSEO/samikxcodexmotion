"""In-memory Blender checks. Run with factory startup and autoexec disabled."""
import sys
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from performance import contacts, cloth, create_panel, bake_panel, dynamics, coords, PATTERNS
from portraits import CAST, verified
from strand_contact import separate, closest

paths = [[Vector(p) for p in row] for row in [
    [(-2,0,0), (-1,0,0), (1,0,0)], [(0,-2,0), (0,-1,0), (0,1,0)]]]
roots = [path[0].copy() for path in paths]
assert separate(paths, [[.01]*3]*2, []) > 0
a, b = closest(*paths[0][1:], *paths[1][1:])
assert (a-b).length >= .02 and [path[0] for path in paths] == roots
plane = BVHTree.FromPolygons([(-1,-1,0),(1,-1,0),(0,1,0)], [(0,1,2)])
paths = [[Vector((0,0,.02)), Vector((0,0,-.002))]]
assert separate(paths, [[.001]*2], [plane]) and paths[0][1].z >= .00099

for index, name in enumerate(CAST):
    bpy.ops.wm.open_mainfile(filepath=str(verified(name)), load_ui=False, use_scripts=False)
    group = bpy.data.collections[CAST[name]['collection']]
    scene = bpy.context.scene
    scene.frame_set(1)
    end = 72 if name == 'Mae' else 6
    dynamics(group, 1, end)
    pattern = tuple(PATTERNS)[index%3]
    panel, body = create_panel(group, pattern, 'linen')
    assert panel.data.uv_layers and panel.vertex_groups['Pins'].weight(0) == 1
    mod = cloth(panel, 'Pins', [body], 1, end)
    bake_panel(panel, mod)
    count, hits, keys = contacts(group, 1, end)
    assert count > 0
    for frame in (1, end//2, end):
        scene.frame_set(frame)
        ev = panel.evaluated_get(bpy.context.evaluated_depsgraph_get())
        p = coords(ev.data.vertices)
        assert np.isfinite(p).all() and np.abs(p).max() < 2
        for obj in group.all_objects:
            if 'delay' not in obj:
                continue
            blocks = obj.data.shape_keys.key_blocks
            for key in blocks:
                if key.name.startswith('Contact_'):
                    assert key.value == int(key.name == f'Contact_{frame}')
                    assert np.array_equal(coords(key.data)[:10], coords(blocks[0].data)[:10])
    print('PASS', name, pattern, end, count, hits, keys, flush=True)
