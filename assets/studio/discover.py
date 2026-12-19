"""Optional live catalog searches. No credentials, local images or story prompts are sent."""
from urllib.request import Request,urlopen
from urllib.parse import urlencode,quote
import json,sys,argparse
def fetch(url):
 with urlopen(Request(url,headers={'User-Agent':'ZelvaLibrary/1.0 (Blender and Three.js asset search)'}),timeout=35) as r:
  return json.load(r)
a=argparse.ArgumentParser();a.add_argument('provider',choices=['poly','ambient']);a.add_argument('query');a.add_argument('--type',choices=['model','material','hdri']);a.add_argument('--files',action='store_true')
args=a.parse_args()
if args.provider=='poly':
 print('Powered by Poly Haven · https://polyhaven.com · CC0')
 if args.files:
  data=fetch('https://api.polyhaven.com/files/'+quote(args.query,safe=''))
  for key,ext in [('Diffuse','jpg'),('nor_gl','jpg'),('Rough','jpg'),('hdri','hdr'),('gltf','gltf')]:
   item=data.get(key,{}).get('1k',{}).get(ext)
   if item:print(key,item['url'],*(i['url'] for i in item.get('include',{}).values()),sep='\n')
 else:
  data=fetch('https://api.polyhaven.com/assets')
  for k,v in data.items():
   if args.type and v.get('type')!={'hdri':0,'material':1,'model':2}[args.type]:continue
   text=' '.join([k,v.get('name',''),str(v.get('tags',''))]).lower()
   if all(t in text for t in args.query.lower().split()):print(k,'https://polyhaven.com/a/'+k)
else:
 print('ambientCG · https://ambientcg.com · CC0')
 params={'q':args.query,'limit':12,'include':'downloads'}
 if args.type:params['type']=args.type
 data=fetch('https://ambientcg.com/api/v3/assets?'+urlencode(params))
 for a in data['assets']:
  print(a['id'],'https://ambientcg.com/view?id='+a['id'])
  if args.files:
   for f in a.get('downloads',[]):
    if f['attributes'].startswith('1K'):print(f['attributes'],f['url'])
