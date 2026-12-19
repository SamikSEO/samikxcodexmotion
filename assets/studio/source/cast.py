import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
os.chdir(D)
from base import *
# Original palettes, body recipes and grooming. Coordinates from MPFB are X, height, forward.
cast=[
 ('Mira','female','asian',.05,1.63,'b25453','22385a','dc936c','261d2a','bob'),
 ('Jonah','male','african',.19,1.87,'397572','282838','94513b','251e28','curls'),
 ('Inez','female','caucasian',.86,1.58,'624566','283a43','dda382','cdb6a4','bun'),
 ('Ellis','male','caucasian',.97,1.76,'4c624b','34334a','d48c68','dad0b5','classic'),
 ('Anika','female','african',.28,1.73,'de8d38','25313c','ad6142','341d26','crown'),
 ('Ravi','male','asian',.37,1.79,'395484','493737','c58053','261e27','quiff')]
def xyz(q):return (float(q[0]),-float(q[2]),float(q[1]))
def point(r):
 a=r['vertex_indices'] if r['strategy']=='MEAN' else verts(r['cube_name'])
 return Vector(xyz(v[a].mean(0)))
def make_rig():
 data=bpy.data.armatures.new('Studio52');o=bpy.data.objects.new('Studio52',data);bpy.context.collection.objects.link(o)
 bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
 for n,b in rig.items():
  a=data.edit_bones.new(n.split(':')[-1]);a.head=point(b['head']);a.tail=point(b['tail']);a.roll=b['roll']
 for n,b in rig.items():
  if b['parent']:data.edit_bones[n.split(':')[-1]].parent=data.edit_bones[b['parent'].split(':')[-1]]
 bpy.ops.object.mode_set(mode='OBJECT')
 return o
def skinned(name,pos,faces,materials,ids,indices=None,bone=None):
 me=bpy.data.meshes.new(name);me.from_pydata([xyz(q) for q in pos],[],faces);me.update()
 o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
 for m in materials:me.materials.append(m)
 for poly,k in zip(me.polygons,ids):poly.use_smooth=True;poly.material_index=k
 if bone:o.vertex_groups.new(name=bone).add(list(range(len(pos))),1,'REPLACE')
 else:
  lookup={key:i for i,key in enumerate(indices)}
  for n,w in weights.items():
   vg=o.vertex_groups.new(name=n.split(':')[-1])
   for j,a in w:
    if j in lookup:vg.add([lookup[j]],a,'REPLACE')
  missing=[u.index for u in me.vertices if not u.groups]
  if missing:o.vertex_groups['Head'].add(missing,1,'REPLACE')
 o.modifiers.new('Studio52','ARMATURE').object=arm;o.parent=arm
 return o
def unroll(faces):
 ix=sorted({i for f in faces for i in f});lookup={v:i for i,v in enumerate(ix)}
 return ix,[[lookup[i] for i in f] for f in faces]
def shape(o,name,pos):
 key=o.shape_key_add(name=name,from_mix=False)
 key.data.foreach_set('co',np.array([xyz(q) for q in pos],dtype=np.float32).ravel())
def features(o,ix):
 o.shape_key_add(name='Basis',from_mix=False)
 for name,parts in {'blinkL':['eye-left-closure'],'blinkR':['eye-right-closure'],'jawOpen':['mouth-open'],'smile':['mouth-corner-puller'],'purse':['mouth-pursing'],'frown':['mouth-depression'],'browUp':['eyebrows-left-up','eyebrows-right-up'],'browDown':['eyebrows-left-down','eyebrows-right-down']}.items():
  d=sum(target(p) for p in parts)*scale*1.11
  shape(o,name,v[ix]+d[ix])
def mesh_body():
 faces=[];slots=[]
 for f in groups['body']:
  x,y,z=v[f].mean(0)
  if y<neck-.058*H and abs(x)<wrist-.035*H:continue
  if y<neck-.058*H and y<hip:continue
  faces.append(f)
  slots.append(1 if abs(x)<wrist-.035*H and (y<neck-.021 or (abs(x)>.091 and y<neck+.012)) else 0)
 ix,ff=unroll(faces)
 o=skinned('Face_and_hands',v[ix],ff,[skin,jacket],slots,ix);features(o,ix)
 # A continuous, fully clothed silhouette. Expand the shell along its normals.
 faces=[f for f in groups['helper-tights'] if v[f,1].mean()<neck+.002]
 ix,ff=unroll(faces);ids=[]
 for f in faces:
  x,y,z=v[f].mean(0);x=abs(x)
  m=0 if y>hip+.034*H or x>.172*H else 1
  if y<ankle+.02*H:m=2
  elif abs(y-hip-.038*H)<.009*H and x<.15*H:m=3
  elif y>neck-.023*H:m=0
  elif x>wrist-.022*H:m=0
  elif y>hip+.05*H and x<.009*H and z>spine_z:m=0
  ids.append(m)
 coat=skinned('Wardrobe',v[ix],ff,[jacket,pants,shoes,trim,lining],ids,ix)
 me=coat.data
 norms=[u.normal.copy() for u in me.vertices]
 for u,no in zip(me.vertices,norms):
  z=u.co.z;w=.006 if z>neck-.03 else (.009 if z<ankle+.035 else .015)
  u.co+=no*w;u.co.z=max(0,u.co.z)
  if z>neck-.039 and abs(u.co.x)<.145:
   u.co.z=min(u.co.z,neck-.012)
 me.update()
 for g in ['helper-upper-teeth','helper-lower-teeth']:
  ix,ff=unroll(groups[g]);tooth=skinned(g[7:],v[ix],ff,[white],[0]*len(ff),bone='Head')
  if 'lower' in g:
   tooth.shape_key_add(name='Basis')
   shape(tooth,'jawOpen',v[ix]+np.array([0,-.022,-.015])*scale)
def ell(name,c,r,m,bone='Head',rot=0,N=20,B=12):
 # single-pole ellipsoids for locks and hard costume details
 pts=[];fs=[]
 for j in range(B+1):
  a=pi*j/B
  for i in range(N):
   u=2*pi*i/N;x,y,z=r[0]*sin(a)*cos(u),r[1]*cos(a),r[2]*sin(a)*sin(u)
   pts.append(c+np.array([x*cos(rot)-y*sin(rot),x*sin(rot)+y*cos(rot),z]))
   if j:
    k=j*N+i;l=j*N+(i+1)%N;fs.append([k-N,l-N,l,k])
 return skinned(name,pts,fs,[m],[0]*len(fs),bone=bone)
def detail():
 rng=random.Random(name)
 for side,sg in [('l',1),('r',-1)]:
  eye=v[verts('helper-'+side+'-eye')];c=eye.mean(0)
  r=np.ptp(eye,axis=0)*.50
  ell('Eye_'+side,c,r,white)
  ell('Iris_'+side,c+[0,0,r[2]*.947],[.0074,.0074,.00148],iris)
  ell('Pupil_'+side,c+[0,0,r[2]*1.015],[.0044,.0044,.00126],ink)
  ell('Catchlight_'+side,c+[-.002,.0026,r[2]*1.09],[.00143]*3,white,N=10,B=6)
  guide=v[verts('body')]
  def front(x,y):
   b=guide[(abs(guide[:,0]-x)<.007)&(abs(guide[:,1]-y)<.006),2]
   return max(b) if len(b) else c[2]+r[2]
  x=c[0];y=c[1]+r[1]*1.28
  z=front(x,y)
  brow=ell('Brow_'+side,np.array([x,y,z]),[.023,.0041,.006],hair if style!='classic' else trim,rot=sg*.112)
  brow.shape_key_add(name='Basis')
  for key,dy in [('browUp',.006),('browDown',-.005)]:
   block=brow.shape_key_add(name=key,from_mix=False)
   for p in block.data:p.co.z+=dy
  if style in ('bob','bun','crown'):
   ear=guide[(guide[:,1]>c[1]-.057)&(guide[:,1]<c[1]-.005)&(guide[:,0]*sg>0)]
   pt=ear[np.argmax(ear[:,0]*sg)]
   ell('Stud_'+side,pt+[0,-.018,.005],[.005]*3,brass)
  if style=='classic':
   ell('Moustache_'+side,np.array([sg*.014,lip_y+.008,lip_z+.003]),[.019,.0075,.009],hair,rot=-sg*.31)
 h=v[verts('body')];top=h[:,1].max()
 crown=h[h[:,1]>eye_y-.016]
 cx=(crown.max(0)+crown.min(0))*.5;rx=np.ptp(crown,axis=0)[0]*.478;rz=np.ptp(crown,axis=0)[2]*.5
 if style=='classic':
  for side in [-1,1]:ell('Temple',cx+[side*rx*.83,-.019,-.018],[.023,.059,.068],hair)
  ell('Nape',cx+[0,-.017,-.055],[rx*.94,.061,rz*.64],hair)
 else:
  ell('Hair_cap',cx+[0,.018,-.008],[rx*1.02,top-cx[1]-.004,rz*.99],hair)
  for i in range(12):
   a=i*2*pi/12
   ell('Lock',cx+[rx*.78*sin(a),.031+.012*sin(a),rz*.76*cos(a)-.004],[.034,.038,.037],hair,rot=.34)
 if style in ('bob','bun'):
  ell('Fringe',cx+[-.026,.029,rz*.75],[.072,.028,.037],hair,rot=.38)
  if style=='bob':
   for side in [-1,1]:ell('Bob',cx+[side*rx*.86,-.058,-.011],[.036,.114,.082],hair,rot=side*.1)
   ell('Back',cx+[0,-.058,-.069],[rx,.119,.063],hair)
  else:ell('Chignon',cx+[0,.041,-.113],[.069,.061,.061],hair)
 if style in ('curls','crown'):
  K=1.22 if style=='crown' else .94
  for j in range(36):
   a=j*2.39996;t=(j+.5)/36;w=math.sqrt(1-t*t)
   ell('Curl',cx+[K*rx*w*sin(a),.018+K*.071*t,K*rz*w*cos(a)-.013],np.array([.033,.031,.033])*K*rng.uniform(.81,1.22),hair,N=12,B=8)
 if style=='quiff':
  for i in range(4):ell('Sweep',cx+[-.04+.022*i,.066,.048],[.039,.046,.064],hair,rot=.68)
 # fitted folded knit collar
 ns=v[verts('helper-tights')];band=ns[(abs(ns[:,1]-neck)<.022)&(abs(ns[:,0])<.093)]
 center=band[:,2].mean() if len(band) else .02
 pts=[];fs=[]
 for j,(height,r) in enumerate([(-.056,.125),(-.048,.131),(-.025,.113),(-.008,.095),(-.005,.072),(-.019,.041)]):
  for i in range(32):
   a=i*pi/16
   pts.append([r*sin(a),neck+height,center+r*cos(a)])
   if j:
    k=j*32+i;l=j*32+(i+1)%32;fs.append([k-32,l-32,l,k])
 skinned('Folded_collar',pts,fs,[trim],[0]*len(fs),bone='Neck')
 # Attach accessories to the same bones. Their mesh nodes can be enabled per look.
 def tube(name,path,r,material,bone='Head',n=10):
  from mathutils import Vector
  pts=[];fs=[]
  for i,pt in enumerate(path):
   tangent=Vector(path[min(i+1,len(path)-1)])-Vector(path[max(i-1,0)])
   t=tangent.normalized();a=t.cross(Vector((0,0,1)))
   if a.length<.01:a=t.cross(Vector((0,1,0)))
   a.normalize();b=t.cross(a)
   for j in range(n):
    angle=j*2*pi/n;pts.append(Vector(pt)+r*(cos(angle)*a+sin(angle)*b))
    if i:
     k=i*n+j;l=i*n+(j+1)%n;fs.append([k-n,l-n,l,k])
  return skinned(name,pts,fs,[material],[0]*len(fs),bone=bone)
 ey=v[verts('helper-l-eye')].mean(0);front=ey[2]+.043
 for s in (-1,1):
  tube('OpticRing',[(s*ey[0]+.029*cos(a*pi/24),ey[1]+.025*sin(a*pi/24),front) for a in range(49)],.0026,ink)
  tube('OpticArm',[(s*(ey[0]+.028),ey[1]+.004,front),(s*.084,ey[1]+.008,front-.015),(s*.084,ey[1],ey[2]-.055)],.0025,brass)
 tube('OpticBridge',[(-.012,ey[1]+.004,front),(0,ey[1]+.008,front+.006),(.012,ey[1]+.004,front)],.0028,brass)
 hx=top+.025 if style!='crown' else top+.062
 hat=mat('Felt','3e4347')
 ell('HatBrim',np.array([0,hx-.014,cx[2]]),[.164,.013,.176],hat)
 ell('HatCrown',np.array([0,hx+.012,cx[2]]),[.127,.096,.128],hat)
 ell('HatRibbon',np.array([0,hx+.006,cx[2]]),[.13,.022,.131],trim)
 for i in range(3):
  ell('ScarfFold',np.array([0,neck-.025+.02*i,center]),[.133-.009*i,.032,.128-.009*i],lining,'Neck',rot=.063*(i-1))
 ell('ScarfEnd',np.array([.069,neck-.113,center+.119]),[.051,.13,.032],lining,'Spine2',rot=.227)


 # Collar and buttons follow the upper spine.
 for j in range(3):
  y=neck-.060-j*.048; pts=v[verts('helper-tights')]
  z=max(pts[(abs(pts[:,0])<.056)&(abs(pts[:,1]-y)<.033),2],default=spine_z+.078)
  ell('Button',np.array([0,y,z+.012]),[.007,.007,.005],brass,'Spine2',N=10,B=6)

def clips():
 anim=arm.animation_data_create()
 for label,seconds in [('Idle',3),('Nod',1.5),('Look',2),('Greet',2)]:
  for frame in range(0,round(seconds*24)+1,3):
   phase=frame/(seconds*24)
   nod=sin(pi*phase)**2;wave=sin(phase*2*pi)
   def pose(n,axis=None,angle=0,aim=None,up=None):
    p=arm.pose.bones[n];q=p.bone.matrix_local.to_quaternion()
    turn=Quaternion(axis,angle) if axis else Quaternion()
    if aim:turn=(q@Vector((0,1,0))).rotation_difference(Vector(aim).normalized())
    p.rotation_quaternion=q.inverted()@(up.inverted() if up else Quaternion())@turn@q
    p.keyframe_insert(data_path='rotation_quaternion',frame=frame)
    return turn
   pose('Spine2',(1,0,0),.021*wave)
   pose('Head',(1,0,0),.24*nod if label=='Nod' else -.016*wave)
   pose('Neck',(0,0,1),.72*nod if label=='Look' else -.055*nod)
   for side,k in [('Left',1),('Right',-1)]:
    w=nod if side=='Right' and label=='Greet' else 0
    a=pose(side+'Arm',aim=(k*(.24+.51*w),-.015-.36*w,-1+.74*w))
    b=pose(side+'ForeArm',aim=(k*(.068+.29*w+.32*w*math.sin(6*pi*phase)),-.241-.46*w,-1+1.92*w),up=a)
    pose(side+'Hand',up=b,aim=(k*(.034+.22*w),-.158-.14*w,-1+2.02*w))
    a=pose(side+'UpLeg',aim=(k*.063,-.052,-1))
    b=pose(side+'Leg',aim=(k*.015,.049,-1),up=a)
    pose(side+'Foot',up=b)
  act=anim.action;act.name=label;anim.action=None
  track=anim.nla_tracks.new();track.name=label;strip=track.strips.new(label,0,act);strip.name=label;track.mute=label!='Idle'
 bpy.context.scene.frame_start=0;bpy.context.scene.frame_end=72;bpy.context.scene.frame_set(0)
for name,sex,base,age,H,coat,pant,tone,hue,style in cast:
 if '--' in sys.argv and name not in sys.argv[sys.argv.index('--')+1:]:continue
 reset();v=(1-age)*form(sex,base,'young')+age*form(sex,base,'old')
 ground=v[verts('helper-tights'),1].min();v[:,1]-=ground
 scale=H/v[verts('body'),1].max();v*=scale
 neck=v[verts('joint-neck'),1].mean();eye_y=v[verts('joint-l-eye'),1].mean()
 center=np.array([0,neck,v[verts('joint-head'),2].mean()])
 v+=(v-center)*np.clip((v[:,1]-neck+.025)/.07,0,1)[:,None]*np.array([.154,.115,.123])
 wrist=v[verts('joint-l-hand'),0].mean();hip=point(rig['mixamorig:Hips']['head']).z;ankle=v[verts('joint-l-ankle'),1].mean()
 spine_z=v[verts('joint-spine-1'),2].mean()
 lip_y=v[verts('helper-upper-teeth'),1].min()+.003
 t=v[verts('body')];lip_z=max(t[(abs(t[:,1]-lip_y)<.007)&(abs(t[:,0])<.016),2],default=.18)
 skin=mat('Skin',tone);hair=mat('Hair',hue);ink=mat('Ink','1c1424');iris=mat('Iris','614032' if name!='Ellis' else '526569')
 jacket=mat('Coat',coat);pants=mat('Trousers',pant);shoes=mat('Boots','352331',.37);trim=mat('Trim','533747');lining=mat('Placket','352434')
 lips=mat('Lips','ac5149' if sex=='female' else '925246');white=mat('Ivory','fff3dc');brass=mat('Brass','e3ac55',.32,.7)
 arm=make_rig();mesh_body();detail();clips()
 arm['actor']=name;arm['style']=style
 print('BUILD',name,neck,lip_y,lip_z,flush=True)
 for obj in bpy.context.scene.objects:
  if obj.name.startswith(('Optic','Hat','Scarf')):obj.hide_set(True);obj.hide_render=True
 save('characters',name,True,True)



