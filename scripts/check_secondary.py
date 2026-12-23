"""Run in background Blender with factory startup. No files saved or frames rendered."""
import sys
from pathlib import Path
import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from performance import FABRICS, bake_panel, cloth, dynamics
from portraits import CAST, verified

from secondary_motion import simulate, weights

track = np.repeat(np.eye(4)[None], 144, axis=0)
guide = np.zeros((3, 3))
def response(wind=(0, 0, 0)):
    return simulate(track, guide, 1/24, True, 0, wind)[0]

assert not response().any()
assert response((1, 0, 0))[-1, 2, 0] > 0
track[5:, 0, 3] = .12
motion = response()
assert motion[5, 2, 0] < 0 and np.linalg.norm(motion[-1]) < 1e-6
assert np.linalg.norm(motion, axis=2).max() <= 1
assert np.array_equal(response(), motion)
for hair in (True, False):
    w = weights(np.array([[0., 0., 1.65], [0., -.18, 1.32]]), hair)
    assert not w[0].any() and w[1, 2] == 1
print('PASS guide response', flush=True)

for fabric in FABRICS:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=10, y_subdivisions=10, size=1)
    panel = bpy.context.object
    pins = [v.index for v in panel.data.vertices if v.co.x < -.45]
    panel.vertex_groups.new(name='Pins').add(pins, 1, 'REPLACE')
    bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, -1.22))
    body = bpy.context.object
    mod = cloth(panel, 'Pins', [body], 1, 18, fabric)
    bake_panel(panel, mod)
    bpy.context.scene.frame_set(18)
    ev = panel.evaluated_get(bpy.context.evaluated_depsgraph_get())
    heights = np.array([v.co.z for v in ev.data.vertices])
    assert -.23 < heights.min() < -.05 and abs(heights[pins]).max() < .001, heights
    print('PASS', fabric, heights.min(), flush=True)

for name in CAST:
    bpy.ops.wm.open_mainfile(filepath=str(verified(name)), load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    group = bpy.data.collections[CAST[name]['collection']]
    count = dynamics(group, scene.frame_start, scene.frame_end)
    peaks = {}
    for frame in (8, 24, 42, 66):
        scene.frame_set(frame)
        for obj in group.all_objects:
            if obj.type != 'MESH' or not obj.data.shape_keys:
                continue
            values = [abs(k.value) for k in obj.data.shape_keys.key_blocks if k.name.startswith('Follow_')]
            if values:
                assert np.isfinite(values).all() and max(values) <= 1
                peaks[obj.name] = max(peaks.get(obj.name, 0), max(values))
    assert len(peaks) == count and min(peaks.values()) > 0, (name, peaks)
    print('PASS', name, count, flush=True)
