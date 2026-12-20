"""Samik local cast and motion lookup. Blender commands follow --."""
from pathlib import Path
import sys, os, re
ROOT=Path(os.getenv("SAMIK_MOTION",Path.home()/"Documents/Codex/SamikMotion"))
LIB=ROOT/"Creator"
CAST=LIB/"Cast"
def catalogue():
    base=ROOT/"cmu"
    index=base/"cmu-mocap-index-text.txt"
    labels={}
    for line in index.read_text(encoding="latin1").splitlines():
        m=re.match(r"^\s*(\d+_\d+)\s+(.+)",line)
        if m: labels[m[1]]=m[2].strip()
    return {f.stem:(f,labels.get(f.stem,"")) for f in sorted((base/"data").rglob("*.bvh"))}
def key(name):
    if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]{0,60}-v[0-9]+",name):
        raise ValueError("Use a versioned cast name like Pavel-v1")
    return CAST/(name+".blend")
def run(cmd="status",*args):
    if cmd in ("status","find","source"):
        clips=catalogue()
        if cmd=="status":
            print("CMU clips",len(clips),"labelled",sum(bool(x[1]) for x in clips.values()))
            print("Cast",sorted(x.stem for x in CAST.glob("*.blend")))
            print("Motion assets",sorted(x.stem for x in (LIB/"Motions").glob("*.blend")))
            for pattern in ["capture/Scripts/python.exe","capture/Lib/site-packages/freemocap","capture/Lib/site-packages/mediapipe","Rhubarb*/rhubarb.exe","models/*.task"]:
                print(pattern,[str(f) for f in ROOT.glob(pattern)] or "MISSING")
            if not clips: raise RuntimeError("Empty CMU library")
            return
        if cmd=="find":
            for i,(path,label) in clips.items():
                if all(w.lower() in (i+" "+label).lower() for w in args): print(i,label,path)
            return
        import bpy
        for clip in args:
            path,label=clips[clip]
            out=LIB/"Motions"/("CMU-"+clip+".blend")
            out.parent.mkdir(parents=True,exist_ok=True)
            if out.exists(): raise FileExistsError(out)
            bpy.context.scene.render.fps=24
            bpy.context.scene.render.fps_base=1
            bpy.ops.import_anim.bvh(filepath=str(path),use_fps_scale=True,global_scale=0.0564444444)
            rig=bpy.context.object
            action=rig.animation_data.action
            action.name="CMU "+clip+" "+label[:36]
            action.asset_mark()
            action.asset_data.description=label+" | CMU source skeleton, retarget first"
            rig.name="CMU-"+clip
            rig.asset_mark()
            assert action.frame_range[1]>action.frame_range[0]
            bpy.data.libraries.write(str(out),{rig,action},fake_user=True,compress=True)
            print(out,action.frame_range[:])
        return
    import bpy
    if cmd=="verify":
        import addon_utils
        print("Creator",bpy.context.preferences.filepaths.asset_libraries["Samik Creator"].path)
        for module in ("bl_ext.user_default.mpfb","rokoko"):
            print(module,addon_utils.check(module))
            assert addon_utils.check(module)[1]
        assert bpy.ops.import_anim.bvh.poll()
        return
    name=args[0]
    path=key(name)
    if cmd=="publish":
        CAST.mkdir(parents=True,exist_ok=True)
        if path.exists(): raise FileExistsError(path)
        col=bpy.data.collections[name]
        if not any(o.type=="ARMATURE" for o in col.all_objects): raise ValueError("Missing rig")
        if any(o.parent and o.parent not in col.all_objects[:] for o in col.all_objects): raise ValueError("External parent")
        col.asset_mark()
        bpy.ops.file.pack_all()
        bpy.data.libraries.write(str(path),{col},fake_user=True,compress=True)
    elif cmd=="load":
        if name in bpy.data.collections: raise ValueError("Cast already present")
        with bpy.data.libraries.load(str(path),link=False) as (src,dst):
            assert name in src.collections
            dst.collections=[name]
        bpy.context.scene.collection.children.link(dst.collections[0])
        print("Loaded",name,len(dst.collections[0].all_objects))
    else: raise ValueError(cmd)
if __name__=="__main__":
    run(*sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:])
