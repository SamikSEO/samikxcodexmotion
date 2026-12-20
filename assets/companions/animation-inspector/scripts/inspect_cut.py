import json,sys,math
from pathlib import Path
data=json.loads(Path(sys.argv[1]).read_text(encoding='utf8'));fps=data['fps'];issues=[];last=None
def flag(i,n):issues.append([i,n])
for i,r in enumerate(data['frames']):
 if r['frame']!=i:flag(i,'frame gap')
 if r.get('cut'):last=None
 if not 0<r['vfov']<170:flag(i,'invalid lens')
 if last:
  if math.dist(r['camera'],last['camera'])*fps>data.get('max_speed',12):flag(i,'camera speed')
  if abs(r['vfov']-last['vfov'])>5:flag(i,'lens jump')
 for name,pt in r.get('planted',{}).items():
  if last and name in last.get('planted',{}) and math.dist(pt,last['planted'][name])>.007:flag(i,name+' sliding')
 for name,d in r.get('gaps',{}).items():
  if d<-.003:flag(i,name+' penetration')
  if d>.012:flag(i,name+' detached')
 for name,xy in r.get('anchors',{}).items():
  if not all(0<=x<=1 for x in xy):flag(i,name+' outside frame')
 last=r
for event in data.get('sync',[]):
 if abs(event['frame']-event['seconds']*fps)>1:flag(event['frame'],'sync '+event['name'])
if not last:flag(0,'empty')
print(json.dumps(dict(frames=len(data['frames']),issues=issues)))
sys.exit(int(bool(issues)))
