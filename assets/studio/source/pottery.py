"""Turned forms in metres. Profiles run from the foot to the lip, then return inside."""
from math import sin,cos,pi,hypot
import struct
# height, base radius unit, open, silhouette (radius, height)
profiles={
'vase':(.33,.11,1,[(.56,0),(.55,.06),(.89,.23),(1,.41),(.95,.52),(.42,.77),(.32,.87),(.36,.96),(.49,1)]),
'carafe':(.29,.084,1,[(.76,0),(.92,.05),(1,.25),(.93,.39),(.34,.63),(.26,.8),(.45,.96),(.45,1)]),
'bottle':(.31,.049,1,[(.91,0),(1,.034),(1,.59),(.92,.68),(.36,.78),(.32,.939),(.41,.95),(.41,1)]),
'planter':(.32,.205,1,[(.73,0),(.73,.084),(.81,.11),(.95,.79),(1,.813),(1,.957),(.96,1)]),
'bowl':(.092,.13,1,[(.38,0),(.39,.09),(.46,.15),(.76,.42),(.94,.72),(1,1)]),
'cup':(.102,.049,1,[(.69,0),(.71,.07),(.83,.09),(.92,.56),(.97,.94),(1,1)]),
'plate':(.027,.14,1,[(.51,0),(.54,.12),(.68,.17),(.96,.8),(1,.94),(.995,1)]),
'jar':(.188,.092,0,[(.81,0),(.96,.045),(1,.12),(1,.69),(.88,.78),(.87,.802),(.98,.81),(.946,.858),(.29,.918),(.24,.98),(.18,1)]),
'urn':(.495,.157,0,[(.73,0),(.75,.07),(.39,.174),(.91,.37),(1,.57),(.92,.734),(.65,.818),(.72,.84),(.72,.873),(.31,.934),(.13,.941),(.16,.98),(.1,1)]),
'goblet':(.195,.052,1,[(1,0),(.98,.026),(.28,.074),(.102,.121),(.102,.458),(.26,.49),(.78,.6),(.98,.784),(.91,.95),(.914,1)]),
'candlestick':(.24,.068,1,[(1,0),(.99,.044),(.67,.07),(.68,.101),(.16,.162),(.19,.66),(.36,.71),(.19,.78),(.6,.875),(.646,.925),(.3,.938),(.3,1)]),
'pedestal':(.96,.213,0,[(1,0),(1,.039),(.85,.06),(.84,.09),(.58,.126),(.57,.865),(.74,.91),(.79,.93),(1,.951),(1,1)]),
'stool':(.46,.224,0,[(.822,0),(.9,.046),(.81,.134),(.44,.454),(.439,.56),(.92,.84),(1,.886),(.99,.979),(.92,1)]),
'side-table':(.558,.318,0,[(.69,0),(.74,.031),(.33,.104),(.113,.152),(.102,.54),(.16,.81),(.48,.9),(1,.917),(1,.986),(.97,1)]),
'drum':(.42,.227,0,[(.92,0),(1,.035),(1,.102),(.923,.122),(.94,.879),(1,.895),(1,.974),(.948,1)]),
'finial':(.204,.072,0,[(1,0),(1,.083),(.52,.15),(.33,.28),(.86,.4),(1,.553),(.9,.743),(.5,.89),(.15,.96),(.087,1)]),
'chess-pawn':(.062,.018,0,[(1,0),(1,.092),(.92,.164),(.52,.26),(.319,.536),(.61,.58),(.62,.627),(.34,.642),(.63,.72),(.73,.822),(.61,.92),(.09,1)]),
'inkwell':(.089,.058,1,[(.947,0),(1,.066),(1,.34),(.75,.64),(.5,.691),(.5,.87),(.635,.903),(.634,1)])}
def turn(name,k):
 H,R,opened,rows=profiles[name];H*=.82+.094*(k%5);R*=.956+.038*(k%5)
 facet=k//5;N=[64,72,96][facet];wave=[0,12,24][facet]
 ring=[(.00001,0)]+[(r*R,h*H) for r,h in rows];lip=ring[-1]
 if opened:
  t=min(R*.068,H*.12)
  inner=[(max(r-t,.002),h) for r,h in reversed(ring) if h>H*(.51 if name=='goblet' else .93 if name=='candlestick' else .11)]
  ring+=[(lip[0]-t*.5,H+t*.21)]+inner+[(.00001,inner[-1][1])]
 else:ring.append((.00001,H))
 verts=[];norms=[];ix=[[],[]]
 for i,(r,h) in enumerate(ring):
  r0,h0=ring[max(0,i-1)];r1,h1=ring[min(i+1,len(ring)-1)]
  for j in range(N):
   a=2*pi*j/N;f=1+facet*.022*sin(wave*a);df=facet*.022*wave*cos(wave*a)
   verts.append((r*f*cos(a),h,r*f*sin(a)))
   x,y,z=(h1-h0)*(cos(a)+df/f*sin(a)),-(r1-r0)*f,(h1-h0)*(sin(a)-df/f*cos(a))
   mag=hypot(x,y,z) or 1;norms.append((x/mag,y/mag,z/mag))
   if i:
    p=i*N+j;q=i*N+(j+1)%N;ix[int(i in (2,len(rows),len(rows)+1))].extend([p-N,p,q,q,q-N,p-N])
 j={'asset':{'version':'2.0','generator':'Zelva / Turned forms'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0,'name':name}],'materials':[{'name':s,'pbrMetallicRoughness':{}} for s in ['Body','Band']],'bufferViews':[],'accessors':[],'meshes':[{'name':name,'primitives':[{'attributes':{'POSITION':0,'NORMAL':1},'material':n,'indices':n+2} for n in range(2)]}]}
 b=bytearray()
 for i,a in enumerate([verts,norms,*ix]):
  payload=b''.join(struct.pack('<3f',*p) for p in a) if i<2 else struct.pack('<%dH'%len(a),*a)
  j['bufferViews'].append({'buffer':0,'byteOffset':len(b),'byteLength':len(payload),'target':34962 if i<2 else 34963})
  b.extend(payload);b.extend(b'\0'*(-len(b)%4))
  j['accessors'].append({'componentType':5126 if i<2 else 5123,'bufferView':i,'count':len(a),'type':'VEC3' if i<2 else 'SCALAR'})
 j['accessors'][0].update(min=list(map(min,zip(*verts))),max=list(map(max,zip(*verts))))
 j['buffers']=[dict(byteLength=len(b))]
 return j,bytes(b)
