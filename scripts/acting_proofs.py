"""Sample facial acting in Blender using the project's trusted compiled ink renderer."""
from pathlib import Path
import sys,bpy,ctypes as c,numpy as np,math
from mathutils import Vector,Quaternion
sys.path.insert(0,str(Path(__file__).resolve().parent))
from acting_cast import CAST,pose,POSES,co
path,lib,out,mode=sys.argv[sys.argv.index('--')+1:]
out=Path(out)
out.mkdir(exist_ok=True,parents=True)
lib=c.CDLL(str(Path(lib).resolve()))
fp=c.c_void_p;ii=c.c_int
lib.setup.argtypes=[ii,ii,fp,fp,ii]
lib.mesh.argtypes=[ii,ii,fp,fp,fp,fp,fp]
lib.finish.argtypes=[fp]
def weights(i,t):
    def ease(a,b):
        x=min(1,max(0,(t-a)/(b-a)))
        return x*x*(3-2*x)
    a,b=[('doubt','relief'),('resolve','hurt'),('hurt','resolve'),('surprise','relief'),('doubt','surprise')][i%5]
    k=ease(8,28)*(1-ease(44,63))
    j=ease(49,80)
    d={n:x*k for n,x in POSES[a].items()}
    for n,x in POSES[b].items():d[n]=d.get(n,0)+j*x
    for key,delay in [('blinkL',0),('blinkR',.5)]:
        d[key]=ease(41+delay,44+delay)*(1-ease(45+delay,50+delay))
    d['lookR' if i%2 else 'lookL']=.62*ease(6,10)*(1-ease(47,52))
    d['lookDown']=.6*(1-ease(4,9))+.36*ease(78,90)*(i%2)
    return d,(-.23+.37*ease(11,37)-.12*j)*(-1 if i%2 else 1),.11-.12*ease(7,29)+.07*math.sin(j*math.pi)
def render(i,name):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(str(Path(path)/(name+'-v1.blend'))) as (a,b):b.collections=[name+'-v1']
    col=b.collections[0]
    s=bpy.context.scene
    s.collection.children.link(col)
    objs=list(col.all_objects)
    rig=next(o for o in objs if o.type=='ARMATURE')
    face=next(o for o in objs if o.name.startswith('Face_and_hands'))
    keys=face.data.shape_keys.key_blocks
    p=co(keys[0].data);e=p[np.linalg.norm(co(keys['blinkL'].data)-p,axis=1)>.0005].mean(0)
    bpy.context.view_layer.update()
    center=face.matrix_world@Vector((0,e[1],e[2]))
    assert len(rig.data.bones)==52 and len(keys)==27
    w,h=(500,600) if mode=='sheet' else (1080,1920)
    image=np.empty((h,w,4),np.uint8)
    cache={}
    for t in ([26] if mode=='sheet' else range(96)):
        controls,yaw,tilt=weights(i,t)
        pose(objs,controls)
        for n,wgt in [('Head',.68),('Neck',.32)]:
            bone=rig.pose.bones[n]
            q=bone.bone.matrix_local.to_quaternion()
            bone.rotation_quaternion=q.inverted()@Quaternion((0,0,1),yaw*wgt)@Quaternion((1,0,0),tilt*wgt)@q
        bpy.context.view_layer.update()
        g=bpy.context.evaluated_depsgraph_get()
        distance=.76 if mode=='sheet' else 1.18-.19*t/95
        side=.12*math.cos(i*1.8+t/90)
        eye=center+Vector((side,-distance,.018))
        direction=(center+Vector((0,0,-.038 if mode=='sheet' else -.066))-eye).normalized()
        right=direction.cross(Vector((0,0,1))).normalized()
        up=right.cross(direction)
        cam=np.array([*eye,*right,*up,*direction,1.59,distance,.17,0,1]+[10]*24,'f')
        light=np.array([*(center+Vector((-.29,-.31,.20)))],'f')
        lib.setup(w,h,cam.ctypes.data,light.ctypes.data,1)
        for o in objs:
            if o.type!='MESH' or o.hide_render:continue
            ob=o.evaluated_get(g);mesh=ob.data;M=ob.matrix_world
            if o not in cache:
                mesh.calc_loop_triangles()
                if not mesh.loop_triangles:continue
                idx=np.empty(len(mesh.loop_triangles)*3,np.int32)
                mesh.loop_triangles.foreach_get('vertices',idx)
                pal=[]
                for m in mesh.materials:
                    a=[int(max(0,min(1,x))**(1/2.2)*255) for x in m.diffuse_color[:3]]
                    tag=3 if m.name.startswith('Brass') else 1 if 'Skin' in m.name else 7
                    pal.append(tag<<24|a[0]<<16|a[1]<<8|a[2])
                colors=np.array([pal[f.material_index] if pal else 0x777777 for f in mesh.loop_triangles],np.int32)
                cache[o]=idx,colors
            idx,colors=cache[o]
            pos=co(mesh.vertices);normal=np.empty_like(pos)
            mesh.vertices.foreach_get('normal',normal.ravel())
            mat=np.array([*list(M)[:3],*list(M.to_3x3().inverted_safe().transposed().to_4x4())[:3]],'f')
            assert len(pos)<500000 and idx.max()<len(pos)
            lib.mesh(len(pos),len(colors),*[a.ctypes.data for a in (mat,pos,normal,idx,colors)])
        lib.finish(image.ctypes.data)
        image.tofile(out/f'{name}-{t:03d}.raw')
    print('PROOF',name,flush=True)
for i,row in enumerate(CAST if mode=='sheet' else CAST[:5]):
    render(i,row['name'])
