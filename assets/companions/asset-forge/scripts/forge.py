"""Make a project-local palette variation without losing skins, morphs or clips."""
from pathlib import Path
import argparse,sys,json,re,struct,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'samikxcodexmotion/assets/studio'))
if not (Path(sys.path[0])/'shelf.py').exists():
 sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'assets/studio'))
import shelf
p=argparse.ArgumentParser();p.add_argument('id');p.add_argument('output',type=Path);p.add_argument('colors',nargs='*');p.add_argument('--list',action='store_true');a=p.parse_args()
b=shelf.get(a.id);n=int.from_bytes(b[12:16],'little');g=json.loads(b[20:20+n]);mats=g['materials']
if a.list:print([m.get('name') for m in mats]);sys.exit()
for arg in a.colors:
 name,h=arg.split('=',1)
 if not re.fullmatch('[0-9a-fA-F]{6}',h):p.error('Use Material=RRGGBB')
 selected=[m for m in mats if m.get('name')==name]
 if not selected:p.error('No material '+name)
 for m in selected:
  q=m.setdefault('pbrMetallicRoughness',{});v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
  q['baseColorFactor']=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]+[q.get('baseColorFactor',[1]*4)[3]]
out=shelf.pack(json.dumps(g,separators=(',',':')).encode(),b[n+28:])
a.output.parent.mkdir(parents=True,exist_ok=True)
with a.output.open('xb') as f:f.write(out)
print(json.dumps(dict(asset=a.id,changes=a.colors,sha256=hashlib.sha256(out).hexdigest(),path=str(a.output))))
