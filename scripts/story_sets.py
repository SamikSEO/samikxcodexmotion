"""Original, self-contained Blender environments. Metres, +Z up, camera from -Y."""
import bpy,bmesh,math,random
from mathutils import Vector
from math import sin,cos,pi,tau

COLORS=dict(oak='935238',pine='b98252',dark='432c28',cream='eddfb9',paper='ffe6b4',
    brass='cb8841',iron='32454a',tile='567979',plaster='c7b599',coal='242333',
    berry='ae4030',leaf='466737',lime='849746',terracotta='b35b3f',stone='827c76',
    crust='ce8039',sea='367484',sky='bad8dd',glass='a5cdca',fire='ff9c48',ink='192235')


def build(group,place,look):
    mats={}
    meshes={}
    rng=random.Random(place)
    def material(tag):
        if tag in mats:return mats[tag]
        color=COLORS[tag]
        if tag=='sky':
            color={'night':'182642','sunrise':'ffba80','rain':'829dac'}.get(look,color)
        m=bpy.data.materials.new('Stage '+tag)
        m.use_nodes=True
        rgb=tuple((int(color[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
        m.diffuse_color=rgb
        tree=m.node_tree
        bs=tree.nodes.get('Principled BSDF')
        bs.inputs['Base Color'].default_value=rgb
        bs.inputs['Roughness'].default_value=.29 if tag in ('brass','sea','glass') else .68
        if tag in ('brass','iron'):bs.inputs['Metallic'].default_value=.76
        if tag in ('fire','sky'):
            bs.inputs['Emission Color'].default_value=rgb
            bs.inputs['Emission Strength'].default_value=2.5 if tag=='fire' else .7
        if tag=='glass':
            bs.inputs['Alpha'].default_value=.14
            bs.inputs['Transmission Weight'].default_value=.65
        if tag in ('oak','pine','dark','stone','sea','crust','terracotta','plaster','tile'):
            nodes=tree.nodes
            coord=nodes.new('ShaderNodeTexCoord')
            scale=nodes.new('ShaderNodeVectorMath')
            scale.operation='MULTIPLY'
            scale.inputs[1].default_value=(1,13,6) if tag in ('oak','pine','dark') else (3,3,3)
            noise=nodes.new('ShaderNodeTexNoise')
            noise.inputs['Scale'].default_value=5
            bump=nodes.new('ShaderNodeBump')
            bump.inputs['Strength'].default_value=.28
            bump.inputs['Distance'].default_value=.009 if tag!='sea' else .07
            for a,b in [(coord.outputs['Object'],scale.inputs[0]),(scale.outputs[0],noise.inputs['Vector']),
                        (noise.outputs['Fac'],bump.inputs['Height']),(bump.outputs[0],bs.inputs['Normal'])]:
                tree.links.new(a,b)
        mats[tag]=m
        return m

    def obj(label,p,d,tag,kind='box',rot=(0,0,0)):
        key=(kind,tag,tuple(round(v,6) for v in d))
        if key not in meshes:
            bm=bmesh.new()
            if kind=='box':bmesh.ops.create_cube(bm,size=1)
            elif kind=='sphere':bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=12,radius=.5)
            else:bmesh.ops.create_cone(bm,cap_ends=True,segments=32,radius1=.5,
                        radius2=.5 if kind=='tube' else .31,depth=1)
            bmesh.ops.scale(bm,vec=Vector(d),verts=bm.verts[:])
            mesh=bpy.data.meshes.new(label)
            bm.to_mesh(mesh)
            bm.free()
            mesh.materials.append(material(tag))
            for f in mesh.polygons:
                f.use_smooth=kind=='sphere' or kind=='tube' and abs(f.normal.z)<.5
            meshes[key]=mesh
        o=bpy.data.objects.new(label,meshes[key])
        group.objects.link(o)
        o.location=p
        o.rotation_euler=rot
        if kind=='box' and min(d)>.015:
            mod=o.modifiers.new('Edge catch','BEVEL')
            mod.width=min(.008,min(d)*.09)
            mod.segments=2
        return o

    def ball(n,p,d,t):return obj(n,p,d,t,'sphere')
    def rod(n,a,b,r,t):
        a,b=Vector(a),Vector(b)
        v=b-a
        return obj(n,(a+b)/2,(2*r,2*r,v.length),t,'tube',v.to_track_quat('Z','Y').to_euler())
    def ring(n,p,r,w,t,vertical=False):
        vertices=[]
        faces=[]
        for i in range(48):
            a=i*tau/48
            for j in range(8):
                b=j*tau/8
                x,y,z=(r+w*cos(b))*cos(a),(r+w*cos(b))*sin(a),w*sin(b)
                vertices.append((x,-z,y) if vertical else (x,y,z))
                k=i*8+j
                h=i*8+(j+1)%8
                faces.append((k,(k+8)%384,(h+8)%384,h))
        mesh=bpy.data.meshes.new(n)
        mesh.from_pydata(vertices,[],faces)
        mesh.materials.append(material(t))
        for poly in mesh.polygons:poly.use_smooth=True
        o=bpy.data.objects.new(n,mesh)
        group.objects.link(o)
        o.location=p
    def table(x,y,w,h,depth=.78):
        obj('Work surface',(x,y,h-.045),(w,depth,.09),'oak')
        for i in [-1,1]:
            for j in [-1,1]:
                obj('Turned support',(x+i*(w/2-.12),y+j*(depth/2-.08),(h-.09)/2),(.09,.09,h-.09),'dark')
    def clock(x,y,z,r):
        for t,radius,offset in [('dark',r+.04,0),('cream',r,.05)]:
            rod('Clock case',(x,y-offset,z),(x,y-offset-.06,z),radius,t)
        ring('Brass bezel',(x,y-.12,z),r,.014,'brass',True)
        for i in range(12):
            a=i*pi/6
            rod('Hour mark',(x+.79*r*sin(a),y-.122,z+.79*r*cos(a)),
                (x+.94*r*sin(a),y-.122,z+.94*r*cos(a)),.009,'ink')
        for dx,dz in [(-.46,.27),(.26,.68)]:
            rod('Clock hand',(x,y-.14,z),(x+r*dx,y-.14,z+r*dz),.012,'ink')
        ball('Pivot',(x,y-.16,z),(.05,.05,.05),'brass')
    def window(x):
        obj('Sky beyond window',(x,3.6,2),(2.3,.04,2.2),'sky')
        for i in range(-2,3):obj('Mullion',(x+i*.54,3.5,2),(.045,.08,2.16),'dark')
        for i in range(-1,2):obj('Sash',(x,3.49,2+i*1.06),(2.25,.08,.055),'dark')
        obj('Sill',(x,3.39,.91),(2.42,.34,.09),'pine')
    def loaf(x,y,z):
        ball('Loaf',(x,y,z+.092),(.43,.24,.2),'crust')
        for i in [-1,0,1]:
            obj('Scoring',(x+i*.08,y,z+.19-.008*abs(i)),(.015,.106,.01),'paper',rot=(0,0,-.4))

    if place in ('station','market','bakery','greenhouse'):
        for j in range(11):
            for i in range(-5,6):
                obj('Paver',(i*.84,-4+j*.78,-.049),(.836,.776,.098),'tile' if place=='bakery' else 'stone')
    else:
        for j in range(34):
            obj('Board',(0,-4+j*.24,-.05),(8,.237,.1),rng.choice(['pine','oak']) if place!='observatory' else 'dark')
    if place in ('library','watchshop','bakery'):
        wx=0 if place=='library' else -1.48
        for side in [-1,1]:
            obj('Wall return',(side*4,0,1.9),(.16,7.6,3.8),'plaster')
            width=4-side*wx-1.13
            obj('Window surround',(side*(4-width/2),3.64,1.9),(width,.16,3.8),'plaster')
        for z,h in [(.45,.9),(3.45,.7)]:obj('Lintel',(wx,3.64,z),(2.26,.16,h),'plaster')
        window(wx)
        for i in range(-2,3):obj('Rafter',(i*1.6,0,3.61),(.16,7.6,.22),'dark')
        table(0,1.65,2.72,.94)
        for x in [-1.15,1.15]:
            rod('Lamp cable',(x,1.65,3.65),(x,1.65,2.47),.011,'iron')
            obj('Pendant',(x,1.65,2.41),(.38,.38,.18),'brass','cone')
            ball('Lamp',(x,1.65,2.31),(.113,.113,.13),'fire')

    if place=='watchshop':
        for x,z,r in [(.25,2.3,.39),(1.45,2.01,.57),(2.68,2.52,.36),(.49,1.35,.29)]:
            clock(x,3.46,z,r)
        for i in range(6):
            for j in range(4):
                x=.22+i*.55
                obj('Parts drawer',(x,3.2,.16+j*.22),(.536,.55,.214),'oak')
                ball('Knob',(x,2.9,.16+j*.22),(.054,.06,.054),'brass')
        for x,y,r in [(-.48,1.63,.12),(-.17,1.55,.09),(.42,1.55,.065)]:
            ring('Gear rim',(x,y,.957),r,.014,'brass')
            for i in range(18):
                a=i*tau/18
                obj('Tooth',(x+r*cos(a),y+r*sin(a),.957),(.046,.017,.025),'brass',rot=(0,0,a))
                if i%3==0:rod('Spoke',(x,y,.957),(x+r*cos(a),y+r*sin(a),.957),.009,'brass')
    elif place=='library':
        for side in [-1,1]:
            x=side*2.55
            obj('Bookcase back',(x,3.42,1.7),(2.55,.1,3.4),'dark')
            for a in [-1,0,1]:obj('Stile',(x+1.23*a,3.22,1.7),(.055,.42,3.4),'oak')
            for j in range(8):
                z=.11+.45*j
                obj('Shelf',(x,3.19,z),(2.52,.49,.052),'oak')
                if j==7:break
                for k in range(22):
                    h=rng.uniform(.24,.396)
                    u=x-1.14+.105*k+(.075 if k>=11 else 0)
                    obj('Volume',(u,3.13,z+.026+h/2),(.096,.28,h),rng.choice(['berry','iron','tile','dark','pine']))
                    obj('Gilding',(u,2.987,z+.09),(.083,.007,.015),'brass')
        for a in [-1,1]:obj('Pages',(.146*a,1.56,.977),(.29,.35,.036),'paper',rot=(0,-a*.12,0))
        rod('Reading lamp',(.75,1.7,.94),(.75,1.7,1.44),.026,'brass')
        obj('Lamp shade',(.75,1.7,1.46),(.42,.26,.18),'tile','cone')
    elif place=='bakery':
        obj('Oven',(1.64,3.04,1.25),(2.48,1.04,2.5),'terracotta')
        obj('Firebox',(1.64,2.49,1.24),(1.45,.09,.79),'coal')
        for i in range(13):
            a=i*pi/12
            obj('Arch brick',(1.64+.85*cos(a),2.39,1.26+.51*sin(a)),(.29,.23,.18),'oak',rot=(0,-a,0))
        for i in range(6):ball('Embers',(1.2+.17*i,2.414,.98),(.18,.09,.09+.14*rng.random()),'fire')
        for z in [.46,.92,1.38]:
            obj('Bread rack',(-2.8,2.69,z),(1.76,.56,.06),'oak')
            for j in range(3):loaf(-3.35+j*.55,2.64,z+.03)
        for x in [-3.62,-1.98]:obj('Rack upright',(x,2.82,.81),(.08,.08,1.62),'iron')
        loaf(-.58,1.56,.94)
        rod('Rolling pin',(.1,1.53,1),(.73,1.53,1),.06,'pine')
        rod('Handles',(-.02,1.53,1),(.86,1.53,1),.025,'dark')
    elif place=='station':
        for x in [-3.5,-1.92,1.92,3.5]:
            rod('Column',(x,2,0),(x,2,3.4),.084,'iron')
            for a in [-1,1]:rod('Gusset',(x,2,2.75),(x+.57*a,2,3.37),.036,'iron')
        obj('Canopy',(0,1.6,3.52),(9,4,.18),'tile')
        obj('Beam',(0,2,3.36),(9,.19,.19),'iron')
        rod('Hanger',(0,2,3.4),(0,2,2.92),.036,'iron')
        clock(0,2,2.61,.35)
        table(0,1.93,2.62,.47,.54)
        for j in range(3):obj('Bench rail',(0,2.17,.6+.14*j),(2.62,.065,.12),'oak')
        for x in [-1.16,1.16]:obj('Bench back',(x,2.2,.72),(.065,.052,.54),'iron')
        obj('Safety stripe',(0,3.76,.004),(9,.13,.008),'cream')
        obj('Track bed',(0,5.85,-.65),(28,3.3,.23),'stone')
        for i in range(-20,21):obj('Sleeper',(i*.59,5.85,-.47),(.21,2.5,.14),'dark')
        for y in [5.13,6.57]:obj('Track',(0,y,-.34),(28,.075,.125),'iron')
        for i in range(-6,7):
            h=rng.uniform(2.4,5)
            obj('Distant block',(i*2.2,12,h/2-.65),(2.15,3,h),'tile')
    elif place=='greenhouse':
        for y in range(-4,5):
            for a in [-1,1]:
                rod('Rib',(a*3,y,0),(a*3,y,3),.043,'iron')
                rod('Roof rib',(a*3,y,3),(0,y,4.4),.043,'iron')
        for a in [-1,1]:
            obj('Pane',(3*a,0,1.5),(.018,8,3),'glass')
            obj('Roof',(1.5*a,0,3.7),(3.31,8,.018),'glass',rot=(0,a*.4366,0))
            for y in [-2,0,2]:
                table(a*2.11,y,1.7,.79,1.94)
                for j in range(4):
                    x=a*(1.79+.54*(j%2))
                    u=y-.49+.96*(j//2)
                    obj('Pot',(x,u,1.01),(.4,.4,.44),'terracotta','cone',(pi,0,0))
                    ring('Pot rim',(x,u,1.21),.19,.021,'terracotta')
                    for k in range(6):
                        angle=tau*k/6+.27*j
                        tip=(x+.21*cos(angle),u+.21*sin(angle),rng.uniform(1.43,1.98))
                        rod('Stem',(x,u,1.23),tip,.008,'leaf')
                        o=ball('Leaf',tip,(.15,.044,.36),rng.choice(['leaf','lime']))
                        o.rotation_euler=(.66,0,angle)
        obj('End glass',(0,4,1.5),(6,.02,3),'glass')
        for x in range(-3,4):rod('End rail',(x,4,0),(x,4,3),.034,'iron')
        for i in range(18):ball('Hedge',(rng.uniform(-6,6),5+rng.random(),.77),(2,1.5,2.6*rng.random()+1),'leaf')
    elif place=='harbor':
        obj('Water',(0,9,-.61),(75,44,.12),'sea')
        for side in [-1,1]:
            for i in range(5):
                y=-3+i*1.56
                rod('Pier pile',(side*3.51,y,-1.5),(side*3.51,y,.87),.15,'dark')
                ring('Rope binding',(side*3.51,y,.71),.152,.022,'cream')
                if i and side>0:
                    for k in range(10):
                        def sag(t):return (3.51,y-1.56+t*1.56,.72-.17*sin(t*pi))
                        rod('Hawser',sag(k/10),sag((k+1)/10),.021,'cream')
        for i in range(7):ring('Coil',(-3.03,1.66,.03),.13+.036*i,.018,'paper')
        ball('Hull',(.68,7,-.36),(5.7,1.9,1.04),'berry')
        rod('Mast',(.68,7,.04),(.68,7,4.5),.044,'dark')
        for a in [-1,1]:
            mesh=bpy.data.meshes.new('Sail')
            mesh.from_pydata([(.68+a*.08,7,.38),(.68+a*2.17,7,.38),(.68+a*.08,7,4.22 if a==1 else 3.48)],[],[(0,1,2)])
            mesh.materials.append(material('cream'))
            group.objects.link(bpy.data.objects.new('Sail',mesh))
        for i in range(13):ball('Headland',(-32+5*i,25,-.5),(9,7,rng.uniform(3,9)),'tile')
    elif place=='market':
        for x in [-2.6,2.6]:
            for y in [1.33,3.5]:rod('Post',(x,y,0),(x,y,2.67+.16*y),.058,'oak')
        for i in range(17):
            t='berry' if i%2 else 'cream'
            x=-2.56+.32*i
            obj('Canvas',(x,2.4,3.06),(.32,2.57,.027),t,rot=(.16,0,0))
            obj('Valance',(x,1.14,2.72),(.32,.03,.3),t)
        table(0,1.93,5.13,.8,1.12)
        for i in range(5):
            x=-2+i
            obj('Crate floor',(x,1.92,.835),(.95,.87,.07),'pine')
            for side in [-1,1]:
                for z in [.93,1.047]:
                    obj('Slat',(x,1.92+side*.425,z),(.95,.035,.095),'oak')
                    obj('Slat',(x+.457*side,1.92,z),(.035,.83,.095),'pine')
            for j in range(25):
                px=x-.335+.168*(j%5)
                py=1.61+.153*(j//5)
                pz=1.04+.062*sin(j*.7)**2
                ball('Apple',(px,py,pz),(.159,.147,.147),'lime' if i==2 and j==7 else ['berry','crust','berry','lime','berry'][i])
                rod('Apple stem',(px,py,pz+.05),(px+.013,py,pz+.099),.007,'dark')
                ball('Fruit base',(px,py,.935),(.155,.15,.15),'berry')
    elif place=='observatory':
        for j in range(23):
            a=pi*j/22
            x,y=3.54*cos(a),3.54*sin(a)
            obj('Gallery',(x,y,.76),(.52,.16,1.52),'iron',rot=(0,0,a-pi/2))
            if 5<=j<=8:continue
            rod('Cupola rib',(x,y,1.5),(.25*x,.25*y,4.3),.047,'brass')
            obj('Cupola',(x*.625,y*.625,2.9),(.55,.05,3.85),'ink',rot=(.759,0,a-pi/2))
        for x,y in [(.53,1.26),(1.94,1.46),(1.11,2.73)]:
            rod('Tripod',(x,y,0),(1.24,1.95,1.48),.043,'oak')
        ball('Mount',(1.24,1.95,1.52),(.32,.32,.34),'brass')
        v=Vector((.18,.76,.64)).normalized()
        def shaft(t):return Vector((1.24,1.95,1.67))+t*v
        for a,b,r,t in [(-1,-.65,.046,'iron'),(-.65,.46,.12,'brass'),(.46,1.31,.175,'tile'),(1.31,1.43,.2,'brass')]:
            rod('Telescope',shaft(a),shaft(b),r,t)
        table(-1.56,1.9,1.48,.93,1.28)
        rod('Axis',(-1.56,1.9,.93),(-1.56,1.9,1.43),.024,'brass')
        ball('Sun',(-1.56,1.9,1.43),(.19,.19,.19),'fire')
        for i in range(4):
            r=.21+.099*i
            ring('Orbit',(-1.56,1.9,1.43),r,.009,'brass')
            ball('Planet',(-1.56+r*cos(i*2),1.9+r*sin(i*2),1.43),(.089,.089,.089),['tile','berry','pine','cream'][i])
    else:raise ValueError(place)
