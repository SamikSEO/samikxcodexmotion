import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
from mathutils import Matrix
stats=json.loads((D/'dimensions.json').read_bytes())
def surface(name,scale):
 m=mat(name,'ffffff');tree=m.node_tree;b=tree.nodes.get('Principled BSDF')
 for key,slot in [('base','Base Color'),('normal','Normal'),('rough','Roughness')]:
  n=tree.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(str(L/'surfaces'/name/(key+'.jpg')),check_existing=True)
  if key!='base':n.image.colorspace_settings.name='Non-Color'
  link=n.outputs[0]
  if key=='normal':
   nm=tree.nodes.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=.64;tree.links.new(link,nm.inputs['Color']);link=nm.outputs['Normal']
  tree.links.new(link,b.inputs[slot])
 m['tile']=scale
 return m
def cube(n,p,d,m,r=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=bpy.context.object;o.name=n;o.scale=d
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 o.data.materials.append(m)
 if 'tile' in m:
  u=o.data.uv_layers.active.data
  for f in o.data.polygons:
   a,b=[k for k in range(3) if abs(f.normal[k])<.6]
   for idx in f.loop_indices:
    q=o.data.vertices[o.data.loops[idx].vertex_index].co;u[idx].uv=(q[a]/m['tile'],q[b]/m['tile'])
 if r:
  bevel=o.modifiers.new('Rounded edges','BEVEL');bevel.width=r;bevel.segments=3
  o.modifiers.new('Face normals','WEIGHTED_NORMAL')
 return o
def rod(p,r,h,m):
 bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=r,depth=h,location=p);o=bpy.context.object;o.data.materials.append(m);return o
def lamp(p,c,e,dist):
 bpy.ops.object.light_add(type='POINT',location=p)
 o=bpy.context.object;o.data.energy=e;o.data.color=c;o.data.shadow_soft_size=.23;o.data.use_custom_distance=True;o.data.cutoff_distance=dist
def prop(n,x,y,z=0,yaw=0,scale=1):
 if n not in cache:
  bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(L/'props'/(n+'.glb')))
  parts=[o for o in bpy.context.selected_objects if o.type=='MESH'];cache[n]=[(o.data,o.matrix_world.copy()) for o in parts]
  for o in list(bpy.context.selected_objects):bpy.data.objects.remove(o,do_unlink=True)
 root=empty(n,(x,y,z));root.rotation_euler.z=yaw;root.scale=(scale,)*3
 for me,m in cache[n]:
  o=bpy.data.objects.new(n+' detail',me);bpy.context.collection.objects.link(o);o.parent=root;o.matrix_local=m
 return z+stats[n][2]*scale
def word(text,p,size,m):
 bpy.ops.object.text_add(location=p,rotation=(pi/2,0,0));o=bpy.context.object;o.name='Sign '+text
 o.data.body=text;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.size=size;o.data.extrude=.009;o.data.bevel_depth=.002;o.data.materials.append(m)
 bpy.ops.object.convert(target='MESH')
def window(x,y,w,b,h):
 cube('Glazing',(x,y,b+h*.5),(w,.052,h),glass)
 for k in [-1,0,1]:
  cube('Mullion',(x+w*k/2,y-.05,b+h*.5),(.058,.12,h+.07),wood,.006)
 for k in [0,.7,1]:
  cube('Sash',(x,y-.065,b+h*k),(w+.15,.145,.056),wood,.008)
 cube('Sill',(x,y-.13,b),(w+.28,.28,.081),sill,.012)
def door(x,y):
 cube('Painted door',(x,y,1.145),(1.1,.118,2.29),ink,.022)
 for z in [.52,1.59]:
  cube('Raised panel',(x,y-.077,z),(.858,.035,.86 if z<1 else 1.082),wood,.019)
  cube('Panel center',(x,y-.102,z),(.785,.02,.78 if z<1 else .988),ink,.008)
 for k in [-1,1]:cube('Door trim',(x+k*.594,y,1.184),(.083,.174,2.37),wood,.012)
 cube('Lintel',(x,y,2.335),(1.28,.18,.106),wood,.012)
 cube('Lever',(x+.349,y-.154,1.053),(.19,.081,.036),gold,.015)
def glow(m,c,f):
 b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=f
def setup(id):
 global cache,glass,wood,gold,ink,sill,panel,lit,red
 reset();cache={};random.seed(7)
 glass=mat('Frosted panes','7595aa',.16,.32);glow(glass,(.52,.73,.98),1.3 if id!='street' else .08)
 wood=mat('Walnut','784636',.42);ink=mat('Lacquer','164348',.37);gold=mat('Brass','ca8b41',.24,.7);sill=mat('Linen','f2dcac');panel=mat('Wainscot','27565a');lit=mat('Opal glass','fff3b6');glow(lit,(1,.67,.32),3)
 red=mat('Canvas','a43836')
def room(id):
 floor=surface('wood_floor_deck' if id!='cafe' else 'Ground111',2.65)
 wall=surface('blue_plaster_wall' if id=='flat' else 'clay_plaster',2.7)
 cube('Floor',(0,0,-.09),(8.2,7,.18),floor)
 cube('Back wall',(0,3.51,1.78),(8.3,.19,3.56),wall)
 for sign in [-1,1]:
  cube('Side wall',(sign*4.09,0,1.78),(.18,7,3.56),wall)
  cube('Side base',(sign*3.966,0,.136),(.071,7,.272),wood,.008)
  cube('Crown',(sign*3.936,0,3.42),(.127,7,.16),sill,.01)
 cube('Wainscot',(0,3.38,.467),(8,.079,.934),panel)
 for i in range(-8,9):cube('Stile',(i*.487,3.309,.467),(.04,.072,.924),ink,.005)
 for z in [.108,.936,3.43]:cube('Rail',(0,3.298,z),(8,.126,.102),wood,.009)
 door(3.04,3.205)
 lamp((-.91,-.52,2.91),(1,.79,.63),320,8);lamp((1.71,2.28,2.21),(.64,.78,1),175,5)
 if id!='classroom':
  window(-.42,3.3,2.97,1.011,2.071)
  for x in [-2.03,1.193]:
   for i in range(7):rod((x+.055*(i-3),3.11+.044*cos(i*2),1.877),.074,2.61,red)
 if id=='flat':
  prop('Sofa_01',-.48,2.33,scale=1.26)
  cube('Rug',(-.39,1.06,.008),(3.37,2.274,.016),red,.007)
  for i in [-1,1]:cube('Rug border',(-.39+i*1.584,1.06,.018),(.034,2.201,.005),sill)
  top=prop('CoffeeTable_01',-.42,.93,.016,scale=.78);prop('alarm_clock_01',-.18,.895,top,-.32)
  prop('wooden_bookshelf_worn',-3.13,2.792);prop('vintage_cabinet_01',-3.459,.49,0,pi/2)
  prop('potted_plant_01',1.32,2.697);prop('potted_plant_01',3.459,-1.88,scale=1.25)
  cube('Writing desk',(3.463,.073,.744),(.773,1.834,.071),wood,.019)
  for y in [-.731,.877]:
   for x in [3.174,3.743]:cube('Desk leg',(x,y,.358),(.061,.716*.1,.716),wood,.009)
  prop('desk_lamp_arm_01',3.498,.59,.78,-pi/2,.68)
  prop('SchoolChair_01',2.736,-.132,0,pi/2)
 elif id=='classroom':
  cube('Board frame',(-.71,3.22,1.873),(4.371,.172,1.792),wood,.028)
  cube('Chalkboard',(-.71,3.117,1.873),(4.23,.063,1.65),ink,.017)
  cube('Chalk tray',(-.71,3.045,1.059),(4.29,.2,.046),sill,.007)
  for i in range(4):cube('Chalk',(-1+i*.154,3.015,1.098),(.089,.018,.018),sill)
  prop('wooden_bookshelf_worn',-3.572,1.634,0,pi/2)
  for j in range(3):
   for i in [-2.31,-.96,1.12,2.47]:
    y=1.03-j*1.483;prop('SchoolDesk_01',i,y,0,pi,.879);prop('SchoolChair_01',i,y-.561,0,pi)
  lamp((-3,-.246,2.74),(.59,.72,1),255,7)
 else:
  prop('potted_plant_01',-3.446,2.74,scale=1.25)
  cube('Counter',(-1.655,1.878,.502),(3.87,.83,1.004),ink,.031)
  cube('Countertop',(-1.655,1.878,1.035),(4.038,.98,.096),wood,.019)
  for j in range(18):cube('Fluting',(-3.472+j*.214,1.439,.499),(.021,.04,.921),gold,.009)
  for x in [-2.92,-1.618,-.318]:
   rod((x,1.804,3.042),.012,1.064,ink);rod((x,1.804,2.47),.206,.168,gold);rod((x,1.804,2.379),.158,.029,lit)
   lamp((x,1.804,2.113),(1,.552,.274),36,3)
  for x,y in [(-2.48,-.887),(2.3,-1.58),(2.34,.723)]:
   rod((x,y,.754),.519,.078,wood);rod((x,y,.381),.066,.762,ink);rod((x,y,.032),.318,.062,gold)
   for i in [-1,1]:prop('SchoolChair_01',x+i*.827,y,0,-i*pi/2)
   rod((x,y,.88),.073,.18,sill)
def street():
 brick=surface('brick_wall_001',2.47);road=surface('asphalt_02',3.08);walk=surface('cobblestone_01',1.94)
 cube('Road',(0,-3.1,-.24),(21,7.1,.18),road);cube('Walk',(0,2.293,-.151),(21,4,.302),walk)
 for x in range(-10,11):
  cube('Curb',(x,.28,-.067),(.992,.254,.15),sill,.01)
  if x%2==0:cube('Road markings',(x,-2.58,-.145),(1.29,.074,.007),sill)
 for j,x in enumerate([-6,0,6]):
  m=[ink,red,wood][j]
  cube('Brick frontage',(x,4.175,4.41),(6,.348,8.82),brick)
  for h in [3.42,6.14,8.8]:cube('Cornice',(x,3.88,h),(6,.371,.208),sill,.023)
  for z in [3.88,6.57]:
   for k in [-1,0,1]:window(x+1.889*k,3.951,1.156,z,1.771)
  door(x+1.948,3.841);window(x-.792,3.92,3.699,.529,1.675)
  cube('Shop fascia',(x,3.755,2.973),(5.85,.346,.657),m,.037)
  word(['P A R C E L S','B A K E R Y','B O O K S'][j],(x,3.562,2.986),.421,sill)
  for i in range(14):
   cube('Awning stripe',(x-2.6+.273*i,3.401,2.475),(.274,1.061,.067),m if i%2 else sill).rotation_euler.x=.29
  prop('street_lamp_01',x-2.557,.838);lamp((x-2.557,.773,3.365),(1,.674,.342),155,5)
  lamp((x-.83,3.023,2.06),(1,.633,.311),119,4)
 prop('painted_wooden_bench',-.765,1.447,scale=1.22);prop('fire_hydrant',2.448,.921);prop('metal_trash_can',-4.626,1.35);prop('potted_plant_01',1.313,3.399)
for id in ['flat','classroom','cafe','street']:
 setup(id)
 if id=='street':street()
 else:room(id)
 save('environments',id)

