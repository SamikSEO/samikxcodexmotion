"""Start a fresh Blender shot from a Studio52 GLB or Rigify humanoid."""
import argparse
import json
from pathlib import Path
import sys
import bpy
from mathutils import Vector

def options():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--studio", type=Path, help="Self-contained Studio52 character GLB")
    mode.add_argument("--rigify", action="store_true", help="Create a metarig and controls without a mesh")
    p.add_argument("--fps", type=int, default=24)
    p.add_argument("--frames", type=int, default=120)
    a = p.parse_args(sys.argv[sys.argv.index("--")+1:])
    a.output = a.output.resolve()
    if a.output.suffix.lower() != ".blend" or a.output.exists() or a.output.with_suffix(".json").exists():
        p.error("Choose a new .blend and adjacent .json path")
    if a.studio and (a.studio.suffix.lower() != ".glb" or not a.studio.is_file()):
        p.error("Provide a local Studio52 GLB")
    if not (1 <= a.fps <= 240 and a.frames > 0):
        p.error("Use positive frames and 1–240 fps")
    return a

def controller(name, point, radius):
    obj = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(obj)
    obj.empty_display_type = 'SPHERE'
    obj.empty_display_size = radius
    obj.location = point
    obj.show_in_front = True
    return obj

def add_limb(rig, side, joint, end):
    bones = rig.pose.bones
    bone = bones[side + joint]
    mat = rig.matrix_world
    goal = controller("Goal." + side + end, mat @ bone.tail, .04)
    ik = bone.constraints.new('IK')
    ik.name = 'Plant or grip | animate influence'
    ik.chain_count = 2
    ik.use_stretch = False
    ik.target = goal
    ik.influence = 0.0
    marker = controller("Contact." + side + end, mat @ bones[side+end].head, .015)
    keep = marker.matrix_world.copy()
    keep.translation = mat @ bones[side+end].head
    marker.parent = rig
    marker.parent_type = 'BONE'
    marker.parent_bone = side+end
    bpy.context.view_layer.update()
    marker.matrix_world = keep
    return goal.name

def build():
    args = options()
    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError("Run only in a fresh background process with --factory-startup")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.render.fps = args.fps
    scene.frame_start = 1
    scene.frame_end = args.frames
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1920
    scene.render.resolution_percentage = 100
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = 8
    scene.cycles.use_denoising = True
    devices = bpy.context.preferences.addons['cycles'].preferences
    devices.refresh_devices()
    report = dict(blender=bpy.app.version_string, devices=[(d.type,d.name) for d in devices.devices],
                  fps=args.fps,frames=args.frames,goals=[],source='Rigify metarig')
    if args.rigify:
        bpy.ops.preferences.addon_enable(module='rigify')
        bpy.ops.object.armature_human_metarig_add()
        bpy.ops.pose.rigify_generate()
        rig = bpy.context.object
        assert 'hand_ik.L' in rig.pose.bones and 'foot_ik.R' in rig.pose.bones
        report['next'] = 'Fit metarig to mesh, regenerate, bind deformation bones and check weights.'
    else:
        bpy.ops.import_scene.gltf(filepath=str(args.studio.resolve()))
        report['source'] = args.studio.name
        rig = next(o for o in scene.objects if o.type == 'ARMATURE' and 'LeftForeArm' in o.pose.bones)
        # Keep imported actions as data. Start a new pose without an active clip or NLA contribution.
        for obj in list(scene.objects):
            if obj.animation_data:
                if obj.animation_data.action:
                    obj.animation_data.action.use_fake_user = True
                obj.animation_data.action = None
                obj.animation_data.use_nla = False
        for bone in rig.pose.bones:
            bone.matrix_basis.identity()
        bpy.context.view_layer.update()
        for side in ('Left','Right'):
            for limb,tip in [('ForeArm','Hand'),('Leg','Foot')]:
                report['goals'].append(add_limb(rig,side,limb,tip))
        report['next'] = 'IK initially off. Match targets to wrists and ankles, set contact markers, tune poles and key influence.'
    meshes = [ob for ob in scene.objects if ob.type=='MESH' and ob.find_armature()==rig]
    report['skinned_meshes'] = len(meshes)
    report['bones'] = len(rig.data.bones)
    report['face_keys'] = sorted({k.name for ob in meshes if ob.data.shape_keys for k in ob.data.shape_keys.key_blocks[1:]})
    report['finger_bones'] = sum(any(d in b.name.lower() for d in ('thumb','index','middle','ring','pinky')) for b in rig.pose.bones)
    if args.studio:
        assert meshes and report['finger_bones'] >= 30 and report['face_keys'], 'Expected skinned Studio52 actor with fingers and morph targets'
    rig.show_in_front = True
    scene.frame_set(1)
    bpy.context.view_layer.update()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(args.output))
    args.output.with_suffix('.json').write_text(json.dumps(report,indent=2),encoding='utf8')
    print(json.dumps(report))

if __name__ == '__main__':
    build()
