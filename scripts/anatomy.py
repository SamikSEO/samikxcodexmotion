"""Pose-dependent Portrait contours. No rest mesh, animation or bone edits."""
import math
import numpy as np

DIGITS = ('Thumb','Index','Middle','Ring','Pinky')


def unit(v):
    length = np.linalg.norm(v)
    if not np.isfinite(length) or length < 1e-7:
        raise ValueError('Degenerate anatomical landmark')
    return v/length


def swing_driver(key, rig, joint, full_degrees):
    # Bone-local Y is the long axis. Remove twist from the quaternion so a
    # forearm roll does not look like a bent elbow. Zero response at rest.
    driver = key.driver_add('value').driver
    for name, channel in [('qw','ROT_W'),('qy','ROT_Y')]:
        var = driver.variables.new()
        var.type = 'TRANSFORMS'
        var.name = name
        target = var.targets[0]
        target.id = rig
        target.bone_target = joint
        target.transform_type = channel
        target.transform_space = 'LOCAL_SPACE'
        target.rotation_mode = 'QUATERNION'
    limit = math.sin(math.radians(full_degrees)/2)**2
    driver.expression = f'min(1,max(0,(1-qw*qw-qy*qy-0.00001)/{limit:.9f}))'


def surface(obj, rig):
    if (obj.data.users != 1 or obj.data.library or obj.library or
            not any(m.type=='ARMATURE' and m.object==rig for m in obj.modifiers)):
        raise ValueError('Use independent, local Portrait meshes bound to the same rig')
    if not np.allclose(np.array(rig.matrix_world.inverted() @ obj.matrix_world),
                       np.eye(4),atol=1e-5):
        raise ValueError('Portrait mesh and rest skeleton must share coordinates')
    keys = obj.data.shape_keys
    if keys and (not keys.use_relative or any(k.name.startswith('Anatomy_') for k in keys.key_blocks)):
        raise ValueError('Use a fresh relative-shape Portrait copy')
    vertices = obj.data.vertices
    p = np.empty((len(vertices),3),'f')
    (keys.key_blocks[0].data if keys else vertices).foreach_get('co',p.ravel())
    normal = np.empty_like(p)
    vertices.foreach_get('normal',normal.ravel())
    weights = {g.name:np.zeros(len(p)) for g in obj.vertex_groups}
    for v in vertices:
        for item in v.groups:
            weights[obj.vertex_groups[item.group].name][v.index] = item.weight
    return p,normal,weights


def build(rig, skin, suit):
    """Build bounded joint corrections from rest landmarks and painted weights."""
    skin_data = surface(skin,rig)
    suit_data = surface(suit,rig)
    bones = rig.data.bones
    def head(name):
        return np.array(bones[name].head_local)
    def axis(name):
        return unit(np.array(bones[name].tail_local)-head(name))
    pending = []
    def add(obj, label, joint, full, delta):
        if not np.isfinite(delta).all() or np.linalg.norm(delta,axis=1).max() < .00001:
            raise ValueError('Missing deformation region '+label)
        pending.append((obj,label,joint,full,delta))

    for side, sign in [('Left',1),('Right',-1)]:
        hand = side+'Hand'
        p, normal, w = skin_data
        # The palm plane follows the individual finger spread. Exclude distal
        # groups completely, including lightly painted contact-pad vertices.
        dorsal = unit(np.cross(head(hand+'Middle1')-head(hand),
                               head(hand+'Pinky1')-head(hand+'Index1')))
        if dorsal[0]*sign < 0:
            dorsal = -dorsal
        safe = (sum(w[hand+d+'3'] for d in DIGITS)==0) & (w['Head']==0)
        back = np.clip((normal@dorsal+.1)/.85,0,1)*safe
        for digit in DIGITS:
            stem = hand+digit
            for segment, width, height in [(1,.013,.0018),(2,.008,.00105)]:
                joint = stem+str(segment)
                around = np.linalg.norm(p-head(joint),axis=1)
                parent = hand if segment==1 else stem+'1'
                influence = np.minimum(1,w[parent]+w[joint])
                mask = np.exp(-(around/width)**2)*influence*back
                if segment==1 and digit!='Thumb':
                    # Taper an extensor ridge from the knuckle toward the wrist.
                    start = head(joint)
                    v = head(hand)-start
                    t = np.clip((p-start)@v/(v@v),0,1)
                    radius = np.linalg.norm(p-start-t[:,None]*v,axis=1)
                    mask += .32*np.sin(math.pi*t)*np.exp(-(radius/.014)**2)*w[hand]*back
                add(skin,joint,joint,65,normal*(mask*height)[:,None])
        wrist = np.linalg.norm(p-head(hand),axis=1)
        mask = np.exp(-(wrist/.035)**2)*(w[hand]+w[side+'ForeArm'])*back
        add(skin,hand,hand,60,normal*(mask*.0016)[:,None])

        p,normal,w = suit_data
        # Envelope fitted clothing over the skeletal landmarks. Deform only
        # the weighted surface, never the free cloth or opposite limb.
        for label, bone, parent, width, height, full in [
                ('Deltoid','Arm','Shoulder',.098,.005,90),
                ('Elbow','ForeArm','Arm',.069,.004,95),
                ('Hip','UpLeg','Hips',.12,.004,85),
                ('Knee','Leg','UpLeg',.091,.005,100)]:
            joint = side+bone
            parent = parent if parent=='Hips' else side+parent
            d = p-head(joint)
            mask = np.exp(-np.sum(d*d,axis=1)/width**2)*np.minimum(1,w[joint]+w[parent])
            outward = np.array([sign,0,0]) if label in ('Deltoid','Hip') else np.array([0,1 if label=='Elbow' else -1,0])
            mask *= np.clip(.45+.55*(normal@outward),0,1)
            add(suit,side+label,joint,full,normal*(mask*height)[:,None])
        upper = side+'Arm'
        offset = p-head(upper)
        length = bones[upper].length
        along = offset@axis(upper)/length
        belly = np.exp(-((along-.54)/.26)**2)*w[upper]*np.clip(-normal[:,1],0,1)
        add(suit,side+'Biceps',side+'ForeArm',105,normal*(belly*.004)[:,None])

    for obj,(p,_,_) in [(skin,skin_data),(suit,suit_data)]:
        layers = [row for row in pending if row[0]==obj]
        # Cap combined travel even if every nearby joint is fully bent.
        limit = .0028 if obj==skin else .006
        total = sum(np.linalg.norm(row[-1],axis=1) for row in layers)
        scale = limit/np.maximum(limit,total)
        if not obj.data.shape_keys:
            obj.shape_key_add(name='Basis',from_mix=False)
        for _,label,joint,full,delta in layers:
            key = obj.shape_key_add(name='Anatomy_'+label,from_mix=False)
            key.data.foreach_set('co',np.ascontiguousarray(p+delta*scale[:,None],dtype='f').ravel())
            swing_driver(key,rig,joint,full)
    return len(pending)
