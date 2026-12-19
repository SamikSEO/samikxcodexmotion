"""Offline GLB archive. Python 3.10+, standard library only."""
from pathlib import Path
import argparse,hashlib,json,sqlite3,struct,zlib,os,re,sys
ROOT=Path(__file__).resolve().parent
PERSONAL=Path(os.getenv('ZELVA_CUSTOM',str(Path.home()/'Documents'/'Codex'/'Zelva custom assets')))
def connect():
 return sqlite3.connect((ROOT/'shelf.sqlite').as_uri()+'?mode=ro',uri=True)
def readbin(path):
 with path.open('rb') as f:
  sig,v,total,n,chunk=struct.unpack('<4s4I',f.read(20))
  if sig!=b'glTF' or v!=2 or chunk!=0x4e4f534a or total!=path.stat().st_size:raise ValueError(f'Invalid GLB {path}')
  js=json.loads(f.read(n));l,t=struct.unpack('<II',f.read(8));data=f.read()
  if t!=0x004e4942 or len(data)!=l:raise ValueError('Invalid buffer')
  if any('uri' in a for k in ['buffers','images'] for a in js.get(k,[])):raise ValueError('Embed all textures and buffers before saving')
  return js,data
def from_buffer(db,key):
 path,data,checksum=db.execute('select location,data,sha256 from buffers where id=?',(key,)).fetchone()
 buf=readbin(ROOT/path)[1] if path else zlib.decompress(data)
 if hashlib.sha256(buf).hexdigest()!=checksum:raise ValueError(f'Shared geometry changed for {key}. Restore this master or use an unmodified library.')
 return buf
def pack(header,buf):
 header+=b' '*(-len(header)%4)
 return struct.pack('<4s4I',b'glTF',2,len(header)+len(buf)+28,len(header),0x4e4f534a)+header+struct.pack('<II',len(buf),0x004e4942)+buf
def file_for(name):
 if not re.fullmatch('U-[A-Z0-9_-]{1,80}',name):raise ValueError('Use U- followed by letters, numbers or hyphens')
 return PERSONAL/(name+'.glb')
def get(name):
 name=name.upper()
 if name.startswith('U-'):return file_for(name).read_bytes()
 with connect() as db:
  r=db.execute('select header,buffer from library where id=?',(name,)).fetchone()
  if r is None:raise KeyError(name)
  return pack(zlib.decompress(r[0]),from_buffer(db,r[1]))
def search(words):
 terms=' '.join(words).lower().split()
 for p in sorted(PERSONAL.glob('U-*.json')):
  rec=json.loads(p.read_text(encoding='utf8'))
  if all(w in str(rec).lower() for w in terms):yield (rec['id'],rec['label'],'custom')
 with connect() as db:
  for r in db.execute('select id,family,options,kind from library order by id'):
   words=(' '.join(r[:3])+' '+{'C':'character actor rigged','E':'environment location','P':'prop object'}[r[3]]).lower()
   if all(w in words for w in terms):yield r[:3]
def validate():
 with connect() as db:
  assert db.execute('pragma integrity_check').fetchone()[0]=='ok'
  n=0
  for key, in db.execute('select id from buffers'):
   buf=from_buffer(db,key)
   for id,header in db.execute('select id,header from library where buffer=?',(key,)):
    g=json.loads(zlib.decompress(header));n+=1
    assert g['asset']['version']=='2.0' and g['meshes'] and g['scenes'][0]['nodes']
    assert 0<=len(buf)-g['buffers'][0]['byteLength']<4,id
    assert all(a.get('byteOffset',0)+a['byteLength']<=len(buf) for a in g['bufferViews']),id
    if id[0]=='C':
     assert len(g['skins'][0]['joints'])==52 and len(g['animations'])==4
     assert any(len(m.get('extras',{}).get('targetNames',[]))==8 for m in g['meshes'])
  assert n==10000
  print(n,'GLB headers, buffer ranges and shared data verified')
def main():
 p=argparse.ArgumentParser();s=p.add_subparsers(dest='action',required=True)
 a=s.add_parser('find');a.add_argument('terms',nargs='*');a.add_argument('--limit',type=int,default=12)
 a=s.add_parser('export');a.add_argument('id');a.add_argument('dest',type=Path)
 a=s.add_parser('keep');a.add_argument('id');a.add_argument('file',type=Path);a.add_argument('label');a.add_argument('--source',required=True)
 a=s.add_parser('check');args=p.parse_args()
 if args.action=='check':validate()
 elif args.action=='find':
  import itertools
  for row in itertools.islice(search(args.terms),args.limit):print(' | '.join(row))
 elif args.action=='export':
  b=get(args.id);args.dest.parent.mkdir(parents=True,exist_ok=True)
  with args.dest.open('xb') as f:f.write(b)
  print(args.dest,len(b))
 else:
  name=args.id.upper();dest=file_for(name);PERSONAL.mkdir(exist_ok=True,parents=True)
  readbin(args.file);data=args.file.read_bytes()
  with dest.open('xb') as f:f.write(data)
  with dest.with_suffix('.json').open('x',encoding='utf8') as f:json.dump(dict(id=name,label=args.label,source=args.source,sha256=hashlib.sha256(data).hexdigest()),f,indent=2)
  print(dest)
if __name__=='__main__':main()
