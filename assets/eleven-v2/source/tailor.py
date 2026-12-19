"""Generate the original walking costume in metres. Right-handed Y-up, facing +Z.
The head, face and gait are directed at runtime. Requires NumPy."""
from pathlib import Path
from math import pi,sin,cos
import numpy as np,struct,json
D=dict(asset=dict(version='2.0',generator='Oriole • Tailor'),scene=0,scenes=[dict(nodes=[0,1])],nodes=[dict(name='Tailored coat',skin=0,mesh=0)],meshes=[dict(primitives=[])],materials=[],bufferViews=[],accessors=[])
blob=bytearray()
def data(arr,kind,typ):
 a=np.asarray(arr,dtype={5123:'<u2',5126:'<f4'}[kind]);b=a.tobytes()
 v=len(D['bufferViews']);D['bufferViews'].append(dict(buffer=0,byteLength=len(b),byteOffset=len(blob)))
 acc=dict(bufferView=v,componentType=kind,count=len(a),type=typ)
 if typ=='VEC3':acc.update(min=a.min(axis=0).tolist(),max=a.max(axis=0).tolist())
 D['accessors'].append(acc);blob.extend(b+b'\0'*(-len(b)%4));return v
bind=[];names={}
def bone(name,x,y,z,parent=None):
 loc=np.array([x,y,z],float);i=len(bind)
 local=loc.copy()
 if parent:
  p=names[parent];D['nodes'][p+1].setdefault('children',[]).append(i+1)
  local+=bind[p][12:15]
 D['nodes'].append(dict(name=name,translation=local.tolist()))
 mat=np.eye(4);mat[3,:3]=-loc;bind.append(mat.flatten());names[name]=i
bone('pelvis',0,-1.55,0);bone('spine',0,-1.29,0,'pelvis');bone('neck',0,-.37,0,'spine')
for s,n in [(-1,'L'),(1,'R')]:
 bone('thigh'+n,s*.274,-1.55,0,'pelvis');bone('knee'+n,s*.274,-2.59,0,'thigh'+n)
 bone('shoe'+n,s*.274,-3.46,0,'knee'+n)
 bone('arm'+n,s*.643,-.679,0,'spine');bone('elbow'+n,s*.74,-1.386,0,'arm'+n)
 bone('wrist'+n,s*.755,-2.036,.04,'elbow'+n)
D['skins']=[dict(joints=list(range(1,len(bind)+1)),skeleton=1,inverseBindMatrices=data(bind,5126,'MAT4'))]
store={}
def piece(name,color,rows,anchor,hinge=None,height=0,N=28):
 # Each row gives centre height, half-width, depth, lateral and fore-aft offsets
 xyz,joints,weights,faces=store.setdefault((name,color),([],[],[],[]))
 for j,row in enumerate(rows):
  y,w,d,x,z=(list(row)+[0,0])[:5]
  a=0 if not hinge else min(1,max(0,.5+(height-y)/.23))
  for i in range(N):
   t=2*pi*i/N;k=len(xyz);r=k+1 if i<N-1 else k-N+1
   xyz.append([x+w*sin(t),y,z+d*cos(t)])
   joints.append([names[anchor],names.get(hinge,0),0,0]);weights.append([1-a,a,0,0])
   if j:faces.extend([(k-N,r-N,r),(k-N,r,k)])
  if j in (0,len(rows)-1):
   for i in range(1,N-1):
    b=len(xyz)-N;faces.append([b,b+i+1,b+i] if j==0 else [b,b+i,b+i+1])
coat=('Herringbone',0x55604e);trim=('Welt',0x293438);wool=('Wool',0x433744);shoe=('Leather',0x241d29);skin=('Skin',0xd78162)
piece(*coat,[(-1.98,.705,.423),(-1.96,.707,.422),(-1.65,.666,.393),(-1.37,.638,.373),(-1.12,.651,.388),(-.83,.713,.351),(-.68,.7,.326),(-.583,.605,.27),(-.472,.278,.191),(-.458,.174,.168)],'spine','pelvis',-1.46)
piece(*trim,[(-1.98,.707,.424),(-1.956,.709,.427)],'pelvis')
piece('Collar',0x838572,[(-.607,.501,.288),(-.56,.435,.274),(-.442,.29,.224),(-.385,.279,.203)],'spine')
piece(*skin,[(-.465,.166,.176),(-.25,.15,.16)],'neck')
piece(*trim,[(-1.96,.009,.012,0,-.424),(-1.65,.009,.012,0,-.393),(-1.37,.009,.012,0,-.373),(-1.12,.009,.012,0,-.388),(-.83,.009,.012,0,-.351),(-.68,.009,.012,0,-.326),(-.583,.009,.012,0,-.27)],'spine','pelvis',-1.46)
for s,n in [(-1,'L'),(1,'R')]:
 x=s*.274
 piece(*wool,[(y,w,d,x,z) for y,w,d,z in [(-3.47,.156,.165,0),(-3.433,.182,.192,0),(-3.38,.151,.168,0),(-3.29,.17,.187,.01),(-3.12,.155,.167,-.02),(-2.84,.191,.197,-.015),(-2.66,.17,.182,.01),(-2.6,.19,.212,.024),(-2.52,.192,.207,.02),(-2.23,.229,.24,0),(-1.76,.262,.278,0),(-1.52,.245,.263,0)]],'thigh'+n,'knee'+n,-2.59)
 piece(*shoe,[(-3.645,.172,.299,x,.088),(-3.58,.184,.334,x,.109),(-3.522,.173,.323,x,.101),(-3.483,.161,.267,x,.059),(-3.4,.139,.161,x,0),(-3.353,.128,.158,x,0)],'shoe'+n)
 piece(*trim,[(-3.665,.177,.31,x,.087),(-3.614,.185,.34,x,.11)],'shoe'+n)
 piece(*coat,[(y,w,d,s*u,z) for y,w,d,u,z in [(-2.057,.132,.14,.755,.04),(-1.971,.141,.16,.756,.03),(-1.63,.16,.174,.754,.016),(-1.5,.145,.154,.746,0),(-1.45,.171,.172,.745,-.01),(-1.38,.163,.191,.74,0),(-1.31,.174,.182,.739,0),(-.9,.185,.234,.685,0),(-.74,.18,.221,.653,0),(-.619,.14,.159,.611,0),(-.557,.045,.05,.575,0)]],'arm'+n,'elbow'+n,-1.386)
 piece(*trim,[(-2.047,.139,.148,s*.755,.04),(-2.018,.142,.15,s*.755,.04)],'elbow'+n)
 piece(*skin,[(-2.272,.068,.096,s*.755,.06),(-2.18,.088,.121,s*.755,.04),(-1.976,.059,.074,s*.755,.04)],'wrist'+n)
 for j in range(4):
  z=j*.052-.041;piece(*skin,[(-2.399+abs(j-2)*.025,.026,.017,s*.714,z+.025),(-2.316,.042,.027,s*.749,z),(-2.21,.062,.031,s*.758,z)],'wrist'+n,N=10)
for (name,color),(p,j,w,f) in store.items():
 c=[(((color>>h)&255)/255)**2.2 for h in [16,8,0]]+[1]
 mat=len(D['materials']);D['materials'].append(dict(name=name,pbrMetallicRoughness=dict(baseColorFactor=c,metallicFactor=0,roughnessFactor=.74)))
 p=np.array(p);f=np.array(f);n=np.zeros_like(p)
 a,b,d=p[f].transpose((1,0,2));v=np.cross(b-a,d-a)
 for k in range(3):np.add.at(n,f[:,k],v)
 n/=np.maximum(.00000001,np.linalg.norm(n,axis=1,keepdims=True))
 attr=dict(POSITION=data(p,5126,'VEC3'),NORMAL=data(n,5126,'VEC3'),JOINTS_0=data(j,5123,'VEC4'),WEIGHTS_0=data(w,5126,'VEC4'))
 D['meshes'][0]['primitives'].append(dict(attributes=attr,indices=data(f.flatten(),5123,'SCALAR'),material=mat))
D['buffers']=[dict(byteLength=len(blob))]
js=json.dumps(D,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
out=Path(__file__).resolve().parents[1]/'assets/tom.glb'
out.write_bytes(struct.pack('<4s4I',b'glTF',2,28+len(js)+len(blob),len(js),0x4e4f534a)+js+struct.pack('<II',len(blob),0x004e4942)+blob)
print(out,len(blob))
