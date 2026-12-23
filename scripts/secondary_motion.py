"""Portrait secondary motion. World-space accelerations in Blender units per second squared."""
import math
import numpy as np

FABRICS = {
    # mass per vertex, tension, shear, bending, air damping
    'silk': (.055, 12, 4, .06, 1.4),
    'linen': (.12, 22, 9, .35, 2),
    'wool': (.20, 28, 12, .85, 3),
    'leather': (.28, 45, 24, 3, 4),
}


def weights(p, hair):
    # Fixed attachment coordinates keep painted detail aligned with adjacent locks.
    u = ((1.613-p[:, 2])/.19 if hair else (-p[:, 1]-.078)/.076)
    t = np.clip(u, 0, 1)[:, None]*3
    return np.maximum(0, 1-abs(t-np.arange(1, 4))).astype('f')


def simulate(matrices, guides, dt, hair, delay, wind):
    """Integrate three coupled masses relative to a fixed root and authored rest pose."""
    if dt <= 0 or not np.isfinite(matrices).all() or not np.isfinite(wind).all():
        raise ValueError('Invalid time, transform or wind')
    linear = matrices[:, :3, :3]
    track = guides @ linear.transpose(0, 2, 1) + matrices[:, None, :3, 3]
    force = np.broadcast_to(np.asarray(wind, float), track.shape).copy()
    force[2:] -= np.diff(track, n=2, axis=0)/dt**2
    omega = (18 + np.clip(delay, 0, 8)) if hair else 32
    stiffness = omega**2
    steps = max(4, math.ceil(dt*omega*8))
    h = dt/steps
    x = np.zeros((3, 3))
    velocity = x.copy()
    # Stronger restoring force near the attachment, free end at the tip.
    K = stiffness*np.array([[4., -1., 0.], [-1., 3., -1.], [0., -1., 1.7]])
    limits = np.array([.18, .55, 1.])[:, None]
    radius = .019 if hair else .004
    result = np.zeros_like(track, dtype=float)
    for i in range(1, len(track)):
        for _ in range(steps):
            velocity += h*(force[i] - K@x - 1.45*omega*velocity)
            x += h*velocity
        local = x@np.linalg.inv(linear[i]).T/radius
        result[i] = local/np.sqrt(1+((local/limits)**2).sum(axis=1, keepdims=True))
    if not np.isfinite(result).all():
        raise ValueError('Unstable guide motion')
    return result, radius


def bake_guides(bpy, group, start, end, wind):
    scene = bpy.context.scene
    targets = []
    for obj in group.all_objects:
        hair = 'delay' in obj
        if obj.type != 'MESH' or not (hair or (
                obj.parent_bone == 'Spine2' and obj.name.startswith(('Scarf', 'Collar')))):
            continue
        keys = obj.data.shape_keys
        if keys and any(k.name.startswith(('Inertia', 'Follow_')) for k in keys.key_blocks):
            raise ValueError('Rebuild from unbaked source')
        p = np.empty((len(obj.data.vertices), 3), 'f')
        (keys.key_blocks[0].data if keys else obj.data.vertices).foreach_get('co', p.ravel())
        w = weights(p, hair)
        if w.any():
            targets.append((obj, hair, p, w, []))
    if not targets or end-start < 2:
        raise ValueError('Need Portrait secondary meshes and at least three frames')
    original = scene.frame_current
    try:
        for f in range(start, end+1):
            scene.frame_set(f)
            for obj, _, _, _, matrices in targets:
                matrices.append(np.array(obj.matrix_world))
        for obj, hair, p, w, matrices in targets:
            guides = np.tile(p.mean(axis=0), (3, 1))
            for j in range(3):
                if w[:, j].any():
                    guides[j] = np.average(p, weights=w[:, j], axis=0)
            motion, radius = simulate(np.array(matrices), guides,
                                      scene.render.fps_base/scene.render.fps,
                                      hair, float(obj.get('delay', 0)), wind)
            if not obj.data.shape_keys:
                obj.shape_key_add(name='Basis')
            for j in range(3):
                if not w[:, j].any():
                    continue
                for axis, label in enumerate('XYZ'):
                    k = obj.shape_key_add(name=f'Follow_{j+1}{label}', from_mix=False)
                    q = p.copy()
                    q[:, axis] += radius*w[:, j]
                    k.data.foreach_set('co', q.ravel())
                    k.slider_min = -1
                    for f, value in enumerate(motion[:, j, axis], start):
                        k.value = float(value)
                        k.keyframe_insert('value', frame=f)
    finally:
        scene.frame_set(original)
    return len(targets)
