"""Read-only Blender evaluation for studio_gate. Never renders or saves the scene."""
import bpy, sys, json, math
import numpy as np
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree


sys.path.insert(0,str(Path(__file__).resolve().parent))
from acting_score import MOUTH


def mouth_keys(face, actor):
    keys = face.data.shape_keys.key_blocks
    for name in MOUTH:
        key = keys.get(actor.get('jaw','jawOpen') if name=='jawOpen' else name)
        require(key is not None and not key.mute, 'Missing or muted speech control '+name)
        coords = np.empty(len(key.data)*3, np.float32)
        base = np.empty_like(coords)
        key.data.foreach_get('co',coords)
        key.relative_key.data.foreach_get('co',base)
        require(np.max(np.abs(coords-base))>1e-7, 'Empty speech shape '+name)


def require(test, reason):
    if not test:
        raise ValueError(reason)


def vertices(o, dg):
    ev=o.evaluated_get(dg)
    p=np.empty((len(ev.data.vertices),3),np.float32)
    ev.data.vertices.foreach_get('co',p.ravel())
    m=np.array(ev.matrix_world)
    return p@m[:3,:3].T+m[:3,3]


def audit(scene,job):
    s=scene
    r=s.render
    if job.get('ink_queue'):
        require(s.frame_start==1, 'Queued ink production requires a one-based scene')
    require((r.resolution_x,r.resolution_y,r.resolution_percentage)==(job['width'],job['height'],100),
            'Wrong camera raster or reduced render scale')
    require(not r.use_border and r.pixel_aspect_x==r.pixel_aspect_y and s.frame_step==1,
            'Crop, non-square pixels or skipped frames')
    require(abs(r.fps/r.fps_base-job['fps'])<.0001 and s.frame_end-s.frame_start+1==job['frames'],
            'Blender timebase or range differs from brief')
    require(all(Path(bpy.path.abspath(lib.filepath)).is_file()
                for lib in bpy.data.libraries), 'Missing Blender library')
    for image in bpy.data.images:
        if image.source=='FILE' and image.filepath and not image.packed_file:
            require(Path(bpy.path.abspath(image.filepath,library=image.library)).is_file(),
                    'Missing texture '+image.name)
    evidence=[]
    unit=s.unit_settings.scale_length
    for shot in job['shots']:
        actors=[]
        for a in shot['actors']:
            rig=s.objects[a['rig']]
            require(rig.type=='ARMATURE' and len(rig.data.bones)>0,'Missing rig')
            face=s.objects[a['face']]
            require(face.type=='MESH' and not face.hide_render,'Missing visible face mesh')
            tracks={key:[] for key in a['controls']}
            if a['speaking']:
                mouth_keys(face,a)
                for key in MOUTH:
                    tracks.setdefault(a.get('jaw','jawOpen') if key=='jawOpen' else key,[])
            actors.append((rig,face,tracks,a))
        pads=[]
        for hold in shot['holds']:
            obj=s.objects[hold['mesh']]
            prop=s.objects[hold['prop']]
            require(obj.type==prop.type=='MESH' and obj!=prop and not prop.hide_render,'Invalid contact surfaces')
            for label in hold['groups']:
                idx=obj.vertex_groups[label].index
                ids=[v.index for v in obj.data.vertices if any(g.group==idx and g.weight>.48 for g in v.groups)]
                require(ids,'No weighted vertices for '+label)
                pads.append((obj,prop,ids,hold,label))
        worst=0.
        checks=0
        for frame in range(shot['first'],shot['last']+1):
            s.frame_set(s.frame_start+frame-1)
            dg=bpy.context.evaluated_depsgraph_get()
            require(s.camera and not s.camera.hide_render and np.isfinite(np.array(s.camera.matrix_world)).all(),
                    'Invalid camera at '+str(frame))
            for rig,face,tracks,a in actors:
                for key in tracks:
                    block=face.data.shape_keys.key_blocks[key]
                    if a['speaking'] and (key in MOUTH or key==a.get('jaw')):
                        require(not block.mute,'Muted mouth key at frame '+str(frame))
                    value=block.value
                    require(math.isfinite(value),'Invalid face value')
                    tracks[key].append(value)
            meshes={}
            trees={}
            for obj,prop,ids,hold,label in pads:
                if not hold['first']<=frame<=hold['last']:
                    continue
                if obj not in meshes:
                    meshes[obj]=vertices(obj,dg)
                    require(len(meshes[obj])==len(obj.data.vertices),'Contact topology changed')
                if prop not in trees:
                    ev=prop.evaluated_get(dg)
                    trees[prop]=BVHTree.FromPolygons(vertices(prop,dg),[list(f.vertices) for f in ev.data.polygons])
                distances=[]
                for point in meshes[obj][ids]:
                    hit,normal,_,dist=trees[prop].find_nearest(Vector(point))
                    distances.append(dist if (Vector(point)-hit).dot(normal)>=-1e-6 else -dist)
                error=abs(min(distances))*unit*1000
                require(math.isfinite(error) and error<=1.,f'{label} frame {frame} contact {error:.3f} mm')
                worst=max(worst,error)
                checks+=1
        ranges=[]
        for rig,face,tracks,a in actors:
            span={key:round(max(v)-min(v),6) for key,v in tracks.items()}
            if a['acting']:
                require(any(v>.01 for v in span.values()),'Flat facial performance on '+face.name)
            if a['speaking']:
                require(span.get(a.get('jaw','jawOpen'),0)>.02,'Flat or missing speaking jaw on '+face.name)
            ranges.append(span)
        mouths={face.name:{k:tracks[a.get('jaw','jawOpen') if k=='jawOpen' else k] for k in MOUTH}
                for _,face,tracks,a in actors if a['speaking']}
        evidence.append(dict(mouth_tracks=mouths,first=shot['first'],last=shot['last'],face_ranges=ranges,
                             contact_samples=checks,max_error_mm=round(worst,4)))
    return evidence


if __name__=='__main__':
    config,dest=sys.argv[sys.argv.index('--')+1:]
    result=audit(bpy.context.scene,json.loads(Path(config).read_text('utf-8-sig')))
    Path(dest).write_text(json.dumps(result,allow_nan=False),encoding='utf8')
