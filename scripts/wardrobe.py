"""Procedural outer panels for Portrait wardrobe rest geometry, in metres."""
import bpy
import math
from mathutils.bvhtree import BVHTree

# side, shoulder or waist height, length, upper and lower half widths, anchor, dye
PATTERNS = {
    'cape': (1, 1.30, .64, .155, .295, 'Spine2', (.12, .022, .035, 1)),
    'apron': (-1, 1.235, .62, .087, .205, 'Spine2', (.46, .36, .23, 1)),
    'overskirt': (-1, .982, .49, .144, .24, 'Hips', (.028, .09, .115, 1)),
}


def create_panel(group, pattern, fabric):
    side, top, length, neck, hem, bone, dye = PATTERNS[pattern]
    body = next(o for o in group.all_objects if o.name.startswith('Wardrobe'))
    arm = next(m.object for m in body.modifiers if m.type == 'ARMATURE')
    if bone not in arm.pose.bones or any(o.get('pattern') == pattern for o in group.all_objects):
        raise ValueError('Missing anchor or duplicate panel')
    tree = BVHTree.FromPolygons([v.co for v in body.data.vertices],
                                [list(f.vertices) for f in body.data.polygons])
    cols, rows = 20, 32
    verts, faces = [], []
    for j in range(rows+1):
        t = j/rows
        z = top - length*t
        width = neck + (hem-neck)*(t if pattern != 'apron' else min(t*2.3, 1))
        # Sample the torso only. Avoid fitting the cloth to protruding sleeves.
        samples = [tree.ray_cast((x, side, z), (0, -side, 0))[0]
                   for x in (-.09, -.045, 0, .045, .09)]
        depth = max([side*v.y for v in samples if v is not None] or [0])
        if j == 0 and depth <= 0:
            raise ValueError('Unrecognized torso geometry')
        depth = max(depth, .075 if side > 0 else .15)
        if j:
            depth = max(depth, previous-.005)
        previous = depth
        for i in range(cols+1):
            u = 2*i/cols-1
            fold = .008*t*math.sin(5*math.pi*u)
            verts.append((u*width, side*(depth+.014+.08*t+fold), z))
            if i and j:
                k = len(verts)-1
                quad = (k-cols-2, k-cols-1, k, k-1)
                faces.append(quad if side > 0 else quad[::-1])
    mesh = bpy.data.meshes.new(pattern)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    uv = mesh.uv_layers.new(name='Pattern')
    for loop in mesh.loops:
        row, col = divmod(loop.vertex_index, cols+1)
        uv.data[loop.index].uv = (col/cols, 1-row/rows)
    obj = bpy.data.objects.new('Studio '+pattern, mesh)
    group.objects.link(obj)
    obj['pattern'] = pattern
    obj['fabric'] = fabric
    obj.parent = body.parent
    obj.matrix_parent_inverse = body.matrix_parent_inverse.copy()
    obj.matrix_basis = body.matrix_basis.copy()
    obj.vertex_groups.new(name=bone).add(list(range(len(verts))), 1, 'REPLACE')
    pins = obj.vertex_groups.new(name='Pins')
    for j, weight in enumerate((1., .75, .35, .1)):
        pins.add(list(range(j*(cols+1), (j+1)*(cols+1))), weight, 'REPLACE')
    obj.modifiers.new('Anchor', 'ARMATURE').object = arm
    mat = bpy.data.materials.new(fabric+' '+pattern)
    mat.diffuse_color = dye
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value = dye
    shader.inputs['Roughness'].default_value = dict(silk=.32, linen=.72, wool=.86, leather=.44)[fabric]
    mesh.materials.append(mat)
    for poly in mesh.polygons:
        poly.use_smooth = True
    return obj, body
