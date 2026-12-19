import bpy,sys,os,json,math,random
from pathlib import Path
from mathutils import Vector,Quaternion
from math import pi,cos,sin
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
L=D/'library'
def reset():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.context.preferences.filepaths.save_version=0
 bpy.context.scene.render.fps=24
 bpy.context.scene.unit_settings.system='METRIC'
def save(kind,name,native=True,anim=False):
 p=L/kind/name;p.parent.mkdir(parents=True,exist_ok=True)
 if native:
  bpy.ops.file.pack_all()
  bpy.ops.wm.save_as_mainfile(filepath=str(p)+'.blend',compress=True)
 bpy.ops.export_scene.gltf(filepath=str(p)+'.glb',export_format='GLB',export_yup=True,export_animations=anim,export_animation_mode='NLA_TRACKS',export_morph=True,export_lights=True,export_extras=True,export_force_sampling=True,export_materials='EXPORT',export_image_format='AUTO')
def bounds(objs):
 bpy.context.view_layer.update()
 P=[o.matrix_world@Vector(c) for o in objs if o.type=='MESH' for c in o.bound_box]
 return [Vector(fn(p[k] for p in P) for k in range(3)) for fn in (min,max)]
def mat(name,color,rough=.66,metal=0.):
 m=bpy.data.materials.new(name);m.use_nodes=True
 b=m.node_tree.nodes.get('Principled BSDF')
 c=tuple((int(color[i:i+2],16)/255.)**2.2 for i in (0,2,4))+(1.,)
 b.inputs['Base Color'].default_value=c;m.diffuse_color=c
 b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
 return m
def empty(n,p):
 o=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(o);o.location=p;o.empty_display_size=.15;return o
