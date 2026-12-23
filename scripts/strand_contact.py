"""Discrete capsule contacts on the actual Portrait filament meshes."""
import bpy
import numpy as np
from mathutils import Vector, geometry
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree


def closest(a, b, c, d):
    def project(p, x, y):
        v = y-x
        return x + v*min(1., max(0., (p-x).dot(v)/max(v.length_squared, 1e-16)))
    pair = geometry.intersect_line_line(a, b, c, d)
    if pair:
        x, y = pair
        if (x-a).dot(x-b) <= 0 and (y-c).dot(y-d) <= 0:
            return x, y
    return min(((a, project(a,c,d)), (b, project(b,c,d)),
                (project(c,a,b), c), (project(d,a,b), d)),
               key=lambda xy: (xy[0]-xy[1]).length_squared)


def separate(paths, radii, surfaces, iterations=5):
    """Project intersecting segments apart. Keep the first cross-section fixed."""
    hits = 0
    for _ in range(iterations):
        before = hits
        segments = []
        for i, path in enumerate(paths):
            for j in range(1, len(path)):
                p = path[j]
                r = radii[i][j]
                for tree in surfaces:
                    point, normal, _, dist = tree.find_nearest(p, .012)
                    if point is None:
                        continue
                    gap = (p-point).dot(normal)
                    if gap < r:
                        p += normal*(r-gap)
                        hits += 1
                a = path[j-1]
                segments.append((i, j, (a+p)*.5, (a-p).length*.5+max(r, radii[i][j-1])))
        tree = KDTree(len(segments))
        for k, (_, _, mid, _) in enumerate(segments):
            tree.insert(mid, k)
        tree.balance()
        reach = max(s[3] for s in segments)
        for k, (i, j, mid, size) in enumerate(segments):
            for _, l, dist in tree.find_range(mid, size+reach):
                h, m, _, other = segments[l]
                if l <= k or i == h or dist > size+other:
                    continue
                a,b = paths[i][j-1:j+1]
                c,d = paths[h][m-1:m+1]
                x,y = closest(a,b,c,d)
                delta = x-y
                limit = max(radii[i][j-1:j+1])+max(radii[h][m-1:m+1])
                if delta.length >= limit-1e-7:
                    continue
                direction = delta if delta.length > 1e-7 else (b-a).cross(d-c)
                if direction.length < 1e-10:
                    direction = (b-a).orthogonal()
                push = direction.normalized()*((limit-delta.length)*.505)
                if j > 1:
                    a += push
                b += push
                if m > 1:
                    c -= push
                d -= push
                hits += 1
        if hits == before:
            break
    return hits


def world(obj, graph):
    ev = obj.evaluated_get(graph)
    p = np.empty((len(ev.data.vertices), 3), 'f')
    ev.data.vertices.foreach_get('co', p.ravel())
    mat = np.array(ev.matrix_world)
    return p@mat[:3,:3].T + mat[:3,3], mat, ev


def contacts(group, first, last):
    scene = bpy.context.scene
    strands = sorted((o for o in group.all_objects if 'delay' in o and
                      o.name.startswith(('Ink strand', 'Filament'))), key=lambda o:o.name)
    bodies = [o for o in group.all_objects if o.name.startswith(('Face_and_hands','Wardrobe'))
              or o.get('pattern')]
    if not strands or not bodies or last < first:
        raise ValueError('Missing Portrait filaments, collision surfaces or frames')
    for o in strands:
        if len(o.data.vertices)%10 or tuple(o.data.polygons[0].vertices)!=(0,1,11,10):
            raise ValueError('Unsupported filament topology '+o.name)
        if any(k.name.startswith('Contact_') for k in o.data.shape_keys.key_blocks):
            raise ValueError('Rebuild from the pre-contact copy')
    changes = []
    total = 0
    original = scene.frame_current
    try:
        for f in range(first, last+1):
            scene.frame_set(f)
            graph = bpy.context.evaluated_depsgraph_get()
            surfaces = []
            for body in bodies:
                p, _, ev = world(body, graph)
                surfaces.append(BVHTree.FromPolygons(p, [list(poly.vertices) for poly in ev.data.polygons]))
            paths, radii, data = [], [], []
            for o in strands:
                p, mat, _ = world(o, graph)
                rings = p.reshape(-1,10,3)
                center = rings.mean(axis=1)
                paths.append(list(map(Vector, center)))
                radii.append(np.linalg.norm(rings-center[:,None,:], axis=2).max(axis=1)+.00005)
                data.append((center, mat))
            total += separate(paths, radii, surfaces)
            for o, path, (center, mat) in zip(strands, paths, data):
                delta = (np.array(path)-center)@np.linalg.inv(mat[:3,:3]).T
                delta[0] = 0
                peak = np.linalg.norm(delta, axis=1).max()
                if not np.isfinite(peak) or peak > .03:
                    raise ValueError(f'Inspect excessive contact displacement {o.name} frame {f}')
                if peak > 1e-7:
                    changes.append((o, f, delta))
        # Add only after sampling so correction keys cannot leak into the next solve.
        for o, f, delta in changes:
            key = o.shape_key_add(name=f'Contact_{f}', from_mix=False)
            q = np.empty((len(key.data),3), 'f')
            key.relative_key.data.foreach_get('co', q.ravel())
            q += np.repeat(delta, 10, axis=0)
            key.data.foreach_set('co', q.ravel())
            for at, value in ((f-1,0), (f,1), (f+1,0)):
                key.value = value
                key.keyframe_insert('value', frame=at)
    finally:
        scene.frame_set(original)
    return len(strands), total, len(changes)
