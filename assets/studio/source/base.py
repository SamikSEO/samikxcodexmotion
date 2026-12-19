import numpy as np, gzip,json
from pathlib import Path
from collections import defaultdict, Counter
P=[];groups=defaultdict(list)
for s in open('mh/base.obj'):
 if s.startswith('v '): P.append(list(map(float,s.split()[1:4])))
 if s.startswith('g '):g=s.split()[1]
 if s.startswith('f '):groups[g].append([int(k.split('/')[0])-1 for k in s.split()[1:]])
P=np.array(P)/10.
rig=json.load(open('mh/rig.mixamo.json'))['bones']
weights=json.load(open('mh/weights.mixamo.json'))['weights']
def target(key):
 d=np.zeros_like(P)
 for s in gzip.open('mh/'+key+'.target.gz','rt'):
  if not s[0].isdigit():continue
  i,*xyz=s.split();d[int(i)]=np.array(xyz,dtype=float)/10
 return d
def verts(g):return sorted(set(i for f in groups[g] for i in f))
def form(sex='male',ancestry='caucasian',age='young'):
 return P+target(ancestry+'-'+sex+'-'+age)+target('universal-'+sex+'-'+age+'-averagemuscle-averageweight')
if __name__=='__main__':
 v=form()
 for name in ['body','helper-tights','helper-l-eye','helper-hair','joint-l-eye','helper-upper-teeth','helper-l-eyelashes-1']:
  x=v[verts(name)];print(name,len(x),x.min(0).round(4),x.max(0).round(4))
 print(Counter(b[k]['strategy'] for b in rig.values() for k in ('head','tail')))
 print(rig['mixamorig:LeftArm'])
 print([(a,v[a],P[a]) for a in (823,7530)])
 print(len(weights),len(rig),set(weights)-set(rig))
 print('weights',len(set(verts('helper-tights'))-set(i for w in weights.values() for i,r in w)))
 print([s for s in groups if 'brow' in s or 'lash' in s])
 print('extents',P.min(0),P.max(0))
 for j in ['eye-left-closure','mouth-open','eyebrows-left-up','mouth-corner-puller']:
  a=target(j);print(j,a.min(0),a.max(0),v[np.linalg.norm(a,axis=1)>.003].mean(0))
