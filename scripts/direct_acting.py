"""Bake directed Portrait performances in an independent Blender shot."""
import bpy, sys, json, math
import numpy as np
from mathutils import Euler
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from acting_score import score
from performance import character,coords


def make_controls(group):
    eyes=arches=0
    for o in group.all_objects:
        sk=getattr(o.data,'shape_keys',None)
        if not sk:
            continue
        keys=sk.key_blocks
        if 'irisClose' in keys:
            p=coords(keys[0].data)
            for label,axis,limit in [('gazeX',0,.0036),('gazeY',2,.0023)]:
                if label not in keys:
                    q=p.copy()
                    q[:,axis]+=limit
                    k=o.shape_key_add(name=label,from_mix=False)
                    k.slider_min=-1
                    k.data.foreach_set('co',q.ravel())
            eyes+=1
        if 'strain' in keys:
            p=coords(keys[0].data)
            name='archL' if p[:,0].mean()>0 else 'archR'
            if name not in keys:
                q=p.copy()
                q[:,2]+=.006
                k=o.shape_key_add(name=name,from_mix=False)
                k.slider_min=-1
                k.data.foreach_set('co',q.ravel())
            arches+=1
    if eyes<2 or arches!=2:
        raise ValueError('Use the Portrait eye and brow topology')


def direct(scene,group,spec,cues=()):
    rig,face=character(group)
    if rig.get('directed_take'):
        raise ValueError('Use the original blocked shot, not an already directed take')
    fps=scene.render.fps/scene.render.fps_base
    if spec['first']!=scene.frame_start or spec['last']!=scene.frame_end:
        raise ValueError('Work on a single shot covering the entire Blender frame range')
    plan=list(score(spec,fps,cues))
    make_controls(group)
    targets=[]
    for o in group.all_objects:
        sk=getattr(o.data,'shape_keys',None)
        if not sk:
            continue
        for k in sk.key_blocks:
            if k.name in plan[0][1]:
                # Separate brow motion is already in archL and archR.
                targets.append((k,'zero' if k.name=='lift' else k.name))
    bones=rig.pose.bones
    names=list(plan[0][2])
    if spec.get('preserve_torso'):
        names=['Head','Neck']
    for name in names:
        if bones[name].rotation_mode!='QUATERNION' or bones[name].constraints:
            raise ValueError('Use unconstrained baked quaternion controls for '+name)
    baseline={}
    protected={}
    hands=('LeftHand','RightHand')
    for f,_,_ in plan:
        scene.frame_set(f)
        baseline[f]={n:bones[n].rotation_quaternion.copy() for n in names}
        if any(a<=f<=b for a,b in spec.get('protect',[])):
            protected[f]=[(rig.matrix_world@bones[n].matrix).copy() for n in hands]
    previous={}
    for f,expression,body in plan:
        scene.frame_set(f)
        for n in names:
            bone=bones[n]
            rest=bone.bone.matrix_local.to_quaternion()
            q=rest.inverted()@Euler(body[n],'XYZ').to_quaternion()@rest@baseline[f][n]
            q.normalize()
            if n in previous and previous[n].dot(q)<0:
                q.negate()
            previous[n]=q.copy()
            bone.rotation_quaternion=q
            bone.keyframe_insert('rotation_quaternion',frame=f,group='Directed acting')
        for k,name in targets:
            k.value=expression.get(name,0.)
            k.keyframe_insert('value',frame=f)
    error=0.
    for f,expr,_ in plan:
        scene.frame_set(f)
        for k,label in targets:
            if abs(k.value-expr.get(label,0))>.0001:
                raise ValueError(f'Conflicting animation at {f}: {label}')
        for n,original in zip(hands,protected.get(f,[])):
            evaluated=rig.matrix_world@bones[n].matrix
            error=max(error,(original.translation-evaluated.translation).length*scene.unit_settings.scale_length*1000)
            if abs(original.to_quaternion().dot(evaluated.to_quaternion()))<.999999:
                raise ValueError('Protected wrist orientation changed')
        if not all(math.isfinite(x) for x in bones['Head'].matrix.translation):
            raise ValueError('Invalid head pose')
    if error>.1:
        raise ValueError(f'Protected wrist moved {error:.4f} mm')
    rig['directed_take']=json.dumps(spec,ensure_ascii=True)
    scene.frame_set(scene.frame_start)
    return dict(actor=spec['actor'],frames=len(plan),protected_frames=len(protected),
                wrist_delta_mm=round(error,5),speech_cues=len(cues),controls=len(targets))


def main():
    job,out=map(Path,sys.argv[sys.argv.index('--')+1:])
    if out.suffix!='.blend' or out.exists():
        raise FileExistsError('Choose a fresh .blend output')
    data=json.loads(job.read_text('utf-8-sig'))
    if not data['performers']:
        raise ValueError('Empty cast')
    for spec in data['performers']:
        cues=[]
        if 'speech' in spec:
            speech=json.loads((job.parent/spec['speech']).read_text('utf-8-sig'))
            cues=speech.get('mouthCues') or speech.get('cues')
            if not cues:
                raise ValueError('Provide Rhubarb JSON or a companion cue file')
        group=bpy.data.collections[spec.get('collection',spec['actor']+'-Portrait')]
        print('ACTING',direct(bpy.context.scene,group,spec,cues),flush=True)
    out.parent.mkdir(parents=True,exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out.resolve()),compress=True)

if __name__=='__main__':
    main()
