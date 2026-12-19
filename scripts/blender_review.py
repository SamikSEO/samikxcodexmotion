"""Sample evaluated Blender transforms for animation-inspector. Read-only."""
import bpy
import sys
import json
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view

args = sys.argv[sys.argv.index('--')+1:]
if len(args) != 2:
    raise ValueError('Expected review configuration JSON and new measurement JSON')
config = json.loads(Path(args[0]).read_text(encoding='utf-8-sig'))
out = Path(args[1])
s = bpy.context.scene
frames = []
unit = s.unit_settings.scale_length
fps = s.render.fps/s.render.fps_base
for i in range(s.frame_end-s.frame_start+1):
    s.frame_set(i+s.frame_start)
    dg = bpy.context.evaluated_depsgraph_get()
    if not s.camera:
        raise ValueError("The scene must have an active camera")
    cam = s.camera.evaluated_get(dg)
    if cam.data.type != 'PERSP':
        raise ValueError('This checker requires perspective lenses')
    def xyz(name):
        return s.objects[name].evaluated_get(dg).matrix_world.translation.copy()
    def active(a):
        return a.get('first',0)<=i<a.get('until',s.frame_end-s.frame_start+1)
    corners = cam.data.view_frame(scene=s)
    from math import degrees, atan2
    angles = [atan2(v.y,-v.z) for v in corners]
    r = dict(frame=i,cut=i in config.get('cuts',[]),camera=list(cam.matrix_world.translation*unit),
             vfov=degrees(max(angles)-min(angles)),planted={},gaps={},anchors={})
    for item in config.get('plants',[]):
        if active(item):
            r['planted'][item['marker']] = list(xyz(item['marker'])*unit)
    for item in config.get('contacts',[]):
        if active(item):
            # Coincident point distance only. Signed mesh penetration needs a separate check.
            r['gaps'][item['name']] = (xyz(item['a'])-xyz(item['b'])).length*unit
    for item in config.get('anchors',[]):
        if active(item):
            pos=world_to_camera_view(s,cam,xyz(item['marker']))
            r['anchors'][item['marker']] = [pos.x,1-pos.y] if pos.z>0 else [-1,-1]
    frames.append(r)
with out.open('x',encoding='utf8') as f:
    json.dump(dict(fps=fps,frames=frames,sync=config.get('sync',[])),f)
print('Sampled',len(frames),'frames at',fps,'fps')

