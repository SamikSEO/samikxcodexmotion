"""Append a bundled set with adjustable cinematic lighting to a Blender project."""
import bpy,sys,math
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]/'assets/studio/environments'
sys.path.insert(0,str(Path(__file__).resolve().parent))
from set_catalog import CARDS,ORIGINAL,select
from story_sets import build
LOOKS={
 'sunrise':((1,.53,.29),650,(.48,.69,1),160),
 'day':((1,.91,.77),850,(.64,.79,1),290),
 'rain':((.47,.65,1),410,(1,.57,.27),155),
 'night':((.36,.54,1),230,(1,.43,.17),105)}
SETS=tuple(CARDS)

def stage(place,look,focus=(0,0,1.5),root=ROOT):
    if place not in SETS:raise ValueError(place)
    key,power,fill,bounce=LOOKS[look]
    scene=bpy.context.scene
    group=bpy.data.collections.new(place+' | '+look)
    scene.collection.children.link(group)
    card=select('',place,look)
    for field in ('place','look','layout','detail','sound'):
        group[field]=card[field]
    if place in ORIGINAL:
        with bpy.data.libraries.load(str(root/(place+'.blend')),link=False) as (a,b):
            b.objects=list(a.objects)
        for obj in b.objects:
            if obj.type not in ('CAMERA','LIGHT'):group.objects.link(obj)
    else:
        build(group,place,look)
    for label,color,energy,offset,size in [
        ('Key',key,power,(-2,-2,3),3),('Bounce',fill,bounce,(2,-1,1),4),
        ('Rim',key,power*.6,(1,2,2.4),1.5)]:
        lamp=bpy.data.lights.new(label,'AREA')
        lamp.energy=energy
        lamp.color=color
        lamp.shape='DISK'
        lamp.size=size
        ob=bpy.data.objects.new(label,lamp)
        group.objects.link(ob)
        ob.location=Vector(focus)+Vector(offset)
        ob.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
    return group

if __name__=='__main__':
    place,look,path=sys.argv[sys.argv.index('--')+1:]
    dest=Path(path).resolve()
    if dest.exists() or dest.suffix!='.blend':raise ValueError('Use a fresh .blend')
    stage(place,look)
    bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
