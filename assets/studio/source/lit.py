import json,struct
from pathlib import Path
def unpack(b):
 n=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+n]),b[28+n:]
def pack(j,data):
 js=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode()
 js+=b' '*(-len(js)%4);data+=b'\0'*(-len(data)%4)
 return struct.pack('<4s4I',b'glTF',2,len(js)+len(data)+28,len(js),0x4e4f534a)+js+struct.pack('<II',len(data),0x004e4942)+data
if __name__=='__main__':
 for p in Path('library/environments').glob('*.glb'):
  g,b=unpack(p.read_bytes());a=g['extensions']['KHR_lights_punctual']['lights']
  if a[0]['intensity']>1000:
   for e in a:e['intensity']/=683
   p.write_bytes(pack(g,b))

