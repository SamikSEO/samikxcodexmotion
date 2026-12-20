"""Blender background builder for versioned Studio52 performance rigs."""
import bpy, numpy as np, sys, csv, json, tempfile, hashlib, argparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'assets/studio'))
import shelf
CAST=list(csv.DictReader((ROOT/'assets/acting/cast.csv').read_text('utf8').splitlines()))
POSES={
 'neutral':{},'doubt':{'raiseL':.51,'lowerR':.27,'press':.4,'squintR':.18},
 'relief':{'cheekL':.48,'cheekR':.42,'smileL':.54,'smileR':.37,'jawOpen':.09},
 'hurt':{'innerBrow':.55,'frownL':.4,'frownR':.48,'lowerLip':.17},
 'resolve':{'lowerL':.36,'lowerR':.43,'press':.55,'squintL':.21},
 'surprise':{'raiseL':.69,'raiseR':.62,'jawOpen':.34,'purse':.22},
 'blink':{'blinkL':1,'blinkR':1},'halfBlink':{'blinkL':.49,'blinkR':.43},
 'A':{'press':.68},'B':{'jawOpen':.12,'stretch':.25},'C':{'jawOpen':.4,'stretch':.19},
 'D':{'jawOpen':.75,'lowerLip':.17},'E':{'jawOpen':.37,'purse':.47},
 'F':{'jawOpen':.15,'purse':.83},'G':{'jawOpen':.08,'lipBite':.66},
 'H':{'jawOpen':.24,'upperLip':.12},'X':{}
}
def co(block):
    data=np.empty((len(block),3),np.float32)
    block.foreach_get('co',data.ravel())
    return data
def pose(objects,weights,frame=None):
    if isinstance(weights,str):weights=POSES[weights]
    for o in objects:
        keys=getattr(o.data,'shape_keys',None)
        if keys:
            for k in keys.key_blocks[1:]:
                k.value=min(1,max(0,weights.get(k.name,0)))
                if frame is not None:k.keyframe_insert(data_path="value",frame=frame)
def build(row,path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with tempfile.TemporaryDirectory() as tmp:
        src=Path(tmp)/'source.glb'
        src.write_bytes(shelf.get(row['id']))
        bpy.ops.import_scene.gltf(filepath=str(src))
    scene=bpy.context.scene
    scene.render.fps=24
    rig=next(o for o in scene.objects if o.type=='ARMATURE')
    assert len(rig.data.bones)==52
    rig.animation_data_clear()
    for b in rig.pose.bones:b.matrix_basis.identity()
    objs=list(scene.objects)
    face=next(o for o in objs if o.name.startswith('Face_and_hands'))
    keys=face.data.shape_keys.key_blocks
    base=co(keys[0].data)
    def center(k):
        delta=np.linalg.norm(co(keys[k].data)-base,axis=1)
        return base[delta>.0005].mean(0)
    lip=center('purse')
    eye=center('blinkL')
    assert eye[2]>lip[2] and eye[0]>0
    params={n:float(row[n]) for n in ('jaw','chin','nose','cheek','brow','width')}
    def field(x,y,z,a,b,c,dx,dy,dz):
        return np.exp(-(((x-a)/dx)**2+((y-b)/dy)**2+((z-c)/dz)**2))
    def warp(points):
        p=points.copy()
        x,y,z=points.T
        u=y-lip[1];v=z-lip[2]
        jaw=field(x,u,v,0,.04,-.029,.10,.085,.035)
        cheek=field(abs(x),u,v,.049,.016,.028,.024,.035,.028)
        nose=field(x,u,v,0,-.011,.032,.015,.034,.018)
        brow=field(x,y,z,0,eye[1]-.009,eye[2]+.022,.08,.04,.011)
        p[:,0]+=x*jaw*params['jaw']+np.sign(x)*cheek*params['cheek']
        p[:,1]-=nose*params['nose']
        p[:,2]+=brow*params['brow']-jaw*params['chin']
        return p
    for o in objs:
        if o.type!='MESH' or not o.data.vertices:continue
        sk=o.data.shape_keys
        if sk:
            sk.animation_data_clear()
            for k in sk.key_blocks:k.data.foreach_set('co',warp(co(k.data)).ravel())
            o.data.vertices.foreach_set('co',co(sk.key_blocks[0].data).ravel())
        else:
            o.data.vertices.foreach_set('co',warp(co(o.data.vertices)).ravel())
        if o.name.startswith('Hat'):
            pts=co(o.data.vertices)
            pts[:,2]-=.033
            o.data.vertices.foreach_set('co',pts.ravel())
        o.data.update()
    def add(o,name,delta):
        if not np.isfinite(delta).all():raise ValueError(name)
        sk=o.data.shape_keys
        if not sk:o.shape_key_add(name='Basis',from_mix=False)
        a=co(o.data.shape_keys.key_blocks[0].data)
        k=o.shape_key_add(name=name,from_mix=False)
        k.data.foreach_set('co',(a+delta).astype('f').ravel())
    for o in [face]+[ob for ob in objs if ob.name.startswith('Brow')]:
        sk=o.data.shape_keys.key_blocks
        p=co(sk[0].data)
        x,y,z=p.T
        mid=np.exp(-(x/.033)**2)
        for original,new in [('browUp','raise'),('browDown','lower'),('smile','smile'),('frown','frown')]:
            if original not in sk:continue
            delta=co(sk[original].data)-p
            for sign,side in [(1,'L'),(-1,'R')]:
                mask=np.clip(.5+sign*x/.018,0,1)
                if mask.max()>.01:add(o,new+side,delta*mask[:,None])
            if original=='browUp':add(o,'innerBrow',delta*mid[:,None])
    p=co(keys[0].data)
    x,y,z=p.T
    u=y-lip[1];v=z-lip[2]
    mouth=field(x,u,v,0,-.012,0,.039,.025,.014)
    for sign,side in [(1,'L'),(-1,'R')]:
        cheek=field(x,u,v,sign*.044,.015,.035,.024,.038,.026)
        add(face,'cheek'+side,cheek[:,None]*[sign*.001,-.002,.004])
        add(face,'squint'+side,(co(keys['blink'+side].data)-p)*.38+cheek[:,None]*[0,0,.002])
    add(face,'stretch',np.column_stack((x*.22*mouth,x*0,x*0)))
    add(face,'press',np.column_stack((x*0,-.001*mouth,-v*.32*mouth)))
    for name,level,forward,height in [('upperLip',.006,.001,.0025),('lowerLip',-.006,.001,-.003),('lipBite',-.007,.003,.003)]:
        add(face,name,(mouth*np.exp(-((v-level)/.006)**2))[:,None]*[0,forward,height])
    for o in objs:
        if o.name.startswith(('Iris','Pupil','Catchlight')):
            n=len(o.data.vertices)
            for label,axis in [('lookL',(.004,0,0)),('lookR',(-.004,0,0)),('lookUp',(0,0,.003)),('lookDown',(0,0,-.003))]:
                add(o,label,np.tile(axis,(n,1)))
    pose(objs,{})
    name=row['name']+'-v1'
    rig.name=name+' | Studio52'
    rig.scale.x*=params['width']
    rig['role']=row['role'];rig['acting_note']=row['habit']
    col=bpy.data.collections.new(name)
    scene.collection.children.link(col)
    for o in objs:
        if o.type=='MESH' and not o.parent and not o.data.materials:continue
        col.objects.link(o)
    col.asset_mark()
    col.asset_data.description=row['role']+' | '+row['habit']
    # Evaluate actual deformation, including the jaw, at neutral and speech extremes.
    def evaluated():
        bpy.context.view_layer.update()
        return co(face.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices)
    rest=evaluated()
    tests={}
    for label in ('doubt','D','relief','blink','G'):
        pose(objs,label)
        d=np.linalg.norm(evaluated()-rest,axis=1)
        if not np.isfinite(d).all() or d.max()<.0001:raise RuntimeError((label,d.max()))
        tests[label]=round(float(d.max()),6)
    pose(objs,{})
    assert len(col.all_objects)>3
    bpy.data.libraries.write(str(path),{col},fake_user=True,compress=True)
    return dict(name=name,source=row['id'],bones=len(rig.data.bones),face_keys=len(keys)-1,
                displacement_m=tests,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),art_review='pending')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('destination',type=Path)
    parser.add_argument('--actor',choices=[a['name'] for a in CAST])
    args=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    dest=args.destination.resolve()
    dest.mkdir(exist_ok=True,parents=True)
    for actor in CAST:
        if args.actor and actor['name']!=args.actor:continue
        path=dest/(actor['name']+'-v1.blend')
        if path.exists() or path.with_suffix('.json').exists():raise FileExistsError(path)
        result=build(actor,path)
        path.with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
        print('BUILT',result,flush=True)
