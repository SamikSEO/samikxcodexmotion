"""Blender Portrait rig tools. Work on independent project copies only."""
import bpy,math,numpy as np
from mathutils import Vector,Quaternion
from mathutils.bvhtree import BVHTree

def coords(block):
    p=np.empty((len(block),3),'f')
    block.foreach_get('co',p.ravel())
    return p

def character(group):
    rig,=[o for o in group.all_objects if o.type=='ARMATURE']
    face=next(o for o in group.all_objects if o.name.startswith('Face_and_hands'))
    return rig,face

def sculpt(group):
    """Add muscle-region correctives driven by combinations of existing face shapes."""
    _,face=character(group)
    keys=face.data.shape_keys.key_blocks
    p=coords(keys[0].data)
    x,y,z=p.T
    def add(name,delta,a,b):
        if name in keys:raise ValueError('Already sculpted '+name)
        k=face.shape_key_add(name=name,from_mix=False)
        k.data.foreach_set('co',np.ascontiguousarray(p+delta,dtype='f').ravel())
        driver=k.driver_add('value').driver
        for label,source in [('a',a),('b',b)]:
            var=driver.variables.new()
            var.name=label
            target=var.targets[0]
            target.id_type='KEY'
            target.id=face.data.shape_keys
            target.data_path=keys[source].path_from_id('value')
        driver.expression='min(1,max(0,a*(0.45+0.75*b)))'
    for side,sg in [('L',1),('R',-1)]:
        def region(cx,cz,w,h):
            return np.exp(-((sg*x-cx)/w)**2-((z-cz)/h)**2)*np.clip((-y-.095)/.045,0,1)
        for label,a,b,mask,offset in [
          ('Zygomatic', 'smile'+side,'cheek'+side,region(.042,1.491,.025,.021),(.002,-.0024,.004)),
          ('Orbicularis','squint'+side,'cheek'+side,region(.038,1.516,.023,.010),(.0004,-.001,.002)),
          ('Corrugator','lower'+side,'innerBrow',region(.015,1.564,.014,.017),(-.0018,-.001,-.002)),
          ('Masseter','press','lower'+side,region(.064,1.465,.019,.026),(.0026,-.001,.0006)),
          ('MouthCorner','frown'+side,'press',region(.022,1.467,.012,.014),(.0004,0,-.0024)),
          ('Mentalis','purse','press',region(.009,1.444,.015,.014),(-.0005,-.0017,.0015))]:
            add(label+side,mask[:,None]*[offset[0]*sg,*offset[1:]],a,b)

def dynamics(group,start,end):
    """Bake damped inertial displacement of hair and collar meshes after body animation."""
    s=bpy.context.scene
    rig,_=character(group)
    targets=[]
    for o in group.all_objects:
        hair='delay' in o
        if not hair and not (o.parent_bone=='Spine2' and o.name.startswith(('Scarf','Collar'))):continue
        if o.type!='MESH':continue
        p=coords(o.data.vertices)
        if not o.data.shape_keys:o.shape_key_add(name='Basis')
        if 'InertiaX' in o.data.shape_keys.key_blocks:raise ValueError('Use an unbaked copy')
        mask=np.clip((1.613-p[:,2])/.19,0,1)**2 if hair else np.clip((-p[:,1]-.078)/.076,0,1)**2
        layers=[]
        for j,axis in enumerate('XYZ'):
            k=o.shape_key_add(name='Inertia'+axis,from_mix=False)
            k.slider_min=-1
            q=p.copy()
            q[:,j]+=mask*(.019 if hair else .004)
            k.data.foreach_set('co',q.ravel())
            layers.append(k)
        targets.append((o,hair,layers,Vector(p.mean(0)),Vector(),Vector(),[]))
    dt=s.render.fps_base/s.render.fps
    for frame in range(start,end+1):
        s.frame_set(frame)
        for o,hair,layers,center,x,v,hist in targets:
            m=o.matrix_world
            hist.append(m@center)
            if len(hist)>2:
                acc=m.to_3x3().inverted_safe()@((hist[-1]-2*hist[-2]+hist[-3])/(dt*dt))
                hist.pop(0)
                w=17+float(o.get('delay',0)) if hair else 26
                steps=max(6,math.ceil(w*dt*6))
                for _ in range(steps):
                    v+=(-acc-x*(w*w)-v*(1.25*w))*(dt/steps)
                    x+=v*(dt/steps)
            for j,k in enumerate(layers):
                k.value=math.tanh(x[j]/(.019 if hair else .004))
                k.keyframe_insert('value',frame=frame)
    s.frame_set(start)
    return len(targets)

def grip(group,prop,start,end,sides=('Left','Right'),digits=('Index','Middle','Ring','Pinky'),limit=.001):
    """Small angular corrections at distal joints. Requires a blocked near-contact pose."""
    s=bpy.context.scene
    rig,face=character(group)
    ids={}
    for side in sides:
        for digit in digits:
            n=side+'Hand'+digit+'3'
            idx=face.vertex_groups[n].index
            ids[n]=[v.index for v in face.data.vertices if any(g.group==idx and g.weight>.48 for g in v.groups)]
            if not ids[n]:raise ValueError(n+' missing pad weights')
    def world(obj):
        ev=obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
        m=np.array(ev.matrix_world)
        return coords(ev.data.vertices)@m[:3,:3].T+m[:3,3]
    def residual(n,p):
        near=[]
        for pt in p[ids[n]]:
            hit,no,_,dist=tree.find_nearest(Vector(pt))
            near.append(dist if (Vector(pt)-hit).dot(no)>=-1e-6 else -dist)
        return min(near)*s.unit_settings.scale_length
    def surface():
        ev=prop.evaluated_get(bpy.context.evaluated_depsgraph_get())
        return BVHTree.FromPolygons(world(prop),[list(f.vertices) for f in ev.data.polygons])
    poses={}
    for f in range(start,end+1):
        s.frame_set(f)
        poses[f]={n:rig.pose.bones[n].rotation_quaternion.copy() for n in ids}
    results=[]
    for f,pose in poses.items():
        s.frame_set(f)
        tree=surface()
        for n,q in pose.items():
            b=rig.pose.bones[n]
            if b.rotation_mode!='QUATERNION':raise ValueError(n)
            b.rotation_quaternion=q
        for n,q in pose.items():
            b=rig.pose.bones[n]
            def measure(rot):
                b.rotation_quaternion=rot
                bpy.context.view_layer.update()
                return residual(n,world(face))
            err=measure(q)
            if abs(err)>.012:raise ValueError(f'Block {n} closer at {f}: {err*1000:.2f} mm')
            best=q.copy()
            for step in (.16,.08,.04,.02,.01):
                if abs(err)<=limit:break
                base=best.copy()
                for axis in ((1,0,0),(0,0,1)):
                    for sign in (-1,1):
                        rot=base@Quaternion(axis,step*sign)
                        trial=measure(rot)
                        if abs(trial)<abs(err):best,err=rot,trial
            b.rotation_quaternion=best
            b.keyframe_insert('rotation_quaternion',frame=f)
        s.frame_set(f)
        p=world(face)
        results.append({n:round(residual(n,p)*1000,4) for n in ids})
    worst=max(abs(v) for r in results for v in r.values())
    if worst>limit*1000:raise ValueError(f'Unresolved pad gap or penetration {worst} mm. Refine wrist or proximal joints.')
    return results

def cloth(panel,pin_group,colliders,start,end):
    """Simulate a separate subdivided garment panel after its armature modifier."""
    if panel.type!='MESH' or len(panel.data.vertices)<16 or panel.modifiers.get('Fabric'):
        raise ValueError('Use a fresh subdivided garment panel')
    idx=panel.vertex_groups[pin_group].index
    weights=[sum(g.weight for g in v.groups if g.group==idx) for v in panel.data.vertices]
    if max(weights)<.5 or min(weights)>.1:raise ValueError('Pin roots and leave free vertices')
    for ob in colliders:
        if ob==panel:raise ValueError('Separate collider required')
        if not any(m.type=='COLLISION' for m in ob.modifiers):
            ob.modifiers.new('Body collision','COLLISION')
    mod=panel.modifiers.new('Fabric','CLOTH')
    cfg=mod.settings
    cfg.quality=8
    cfg.mass=.18
    cfg.vertex_group_mass=pin_group
    cfg.bending_stiffness=.45
    cfg.air_damping=2
    mod.collision_settings.use_collision=True
    mod.collision_settings.distance_min=.004
    mod.collision_settings.use_self_collision=True
    mod.collision_settings.self_distance_min=.004
    mod.point_cache.frame_start=start
    mod.point_cache.frame_end=end
    return mod

if __name__=='__main__':
    import sys,argparse
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('collection')
    p.add_argument('output',type=Path)
    p.add_argument('--prop')
    p.add_argument('--hold',type=int,nargs=2)
    p.add_argument('--side',choices=['Left','Right','both'],default='both')
    p.add_argument('--skip-face',action='store_true')
    p.add_argument('--skip-dynamics',action='store_true')
    args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
    if args.output.exists() or args.output.suffix!='.blend':p.error('Choose a new .blend')
    if bool(args.prop)!=bool(args.hold):p.error('Specify prop and hold together')
    s=bpy.context.scene
    g=bpy.data.collections[args.collection]
    if not args.skip_face:sculpt(g)
    if args.prop:
        if not s.frame_start<=args.hold[0]<=args.hold[1]<=s.frame_end:p.error('Invalid hold')
        print(grip(g,s.objects[args.prop],*args.hold,sides=('Left','Right') if args.side=='both' else (args.side,)))
    if not args.skip_dynamics:dynamics(g,s.frame_start,s.frame_end)
    bpy.ops.wm.save_as_mainfile(filepath=str(args.output.resolve()),compress=True)
