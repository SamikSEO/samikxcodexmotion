"""Append one independent character to the current Blender scene. No render."""
import bpy,sys,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from portraits import CAST,verified

def append(actor, keep_action=False):
    src=verified(actor)
    name=CAST[actor]['collection']
    with bpy.data.libraries.load(str(src),link=False) as (available,request):
        if name not in available.collections:
            raise ValueError(name)
        request.collections=[name]
    group=request.collections[0]
    bpy.context.scene.collection.children.link(group)
    if len(group.all_objects)!=CAST[actor]['objects']:
        raise ValueError('Incomplete character')
    for o in group.all_objects:
        if o.type=='CAMERA':
            raise ValueError('Unexpected camera')
        if keep_action:
            continue
        o.animation_data_clear()
        if o.type=='ARMATURE':
            for b in o.pose.bones:
                b.matrix_basis.identity()
        keys=getattr(o.data,'shape_keys',None)
        if keys:
            keys.animation_data_clear()
            for k in keys.key_blocks[1:]:
                k.value=0
    bpy.context.view_layer.update()
    return group

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('actor',choices=CAST)
    ap.add_argument('output',type=Path)
    ap.add_argument('--keep-action',action='store_true')
    args=ap.parse_args(sys.argv[sys.argv.index('--')+1:])
    path=args.output.resolve()
    if path.suffix!='.blend' or path.exists():
        ap.error('Choose a fresh .blend path')
    append(args.actor,args.keep_action)
    path.parent.mkdir(parents=True,exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
