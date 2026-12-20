"""Search the installed Zelva integrations or expand a local shader include."""
from pathlib import Path
import sys,json,re,argparse,os
if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
from integrate import HOME, ROOT
def items(only='list'):
 for mode,file in [('astra','cases'),('resource','resources')]:
  data=HOME/'awesome-gpt-6.3-astra/data'/(file+'.jsonl')
  if only not in ('list',mode) or not data.is_file():continue
  for row in data.read_text(encoding='utf-8-sig').splitlines():
   r=json.loads(row)
   title=' '.join([r['title']['en'],r['category'],*r.get('stack',[]),*r.get('shares',[]),r['id']])
   yield mode,title,r.get('post') or r.get('url')

 for src,d,pattern in [('shot','video-shotcraft/references/shots','*/*.md'),('style','lemo-opuscar/styles','*/STYLE.md'),('pipeline','OpenMontage/pipeline_defs','*.yaml'),('shader','lygia','**/*.glsl')]:
  if only not in ('list',src):continue
  if src=='style' and not (HOME/d).is_dir():
   for card in json.loads((ROOT/'assets/lemo/catalogue.json').read_bytes()):
    yield src,card['slug']+' '+card['en'],card['line']
   continue
  for f in sorted((HOME/d).glob(pattern)):
   if '_template' in f.parts or f.name=='ATTRIBUTION.md':continue
   yield src,f.relative_to(HOME/d).as_posix(),str(f)
 index=HOME/'awesome-opus5-5-videos/data/videos.json'
 if only not in ('list','reference') or not index.exists():return
 for rec in json.loads(index.read_bytes()):
  yield 'reference',' '.join([rec['slug'],rec['category'],*rec.get('tech_tags',[])]),rec['post_url']
def resolve(path,stack=()):
 root=(HOME/'lygia').resolve()
 p=path.resolve()
 if not p.is_relative_to(root) or p.suffix!='.glsl':raise ValueError('Expected a local LYGIA GLSL file')
 if p in stack:return ''
 def replace(m):
  q=m.group(1)
  return resolve(root/q[6:] if q.startswith('lygia/') else p.parent/q,stack+(p,))
 return re.sub(r'(?m)^[ \t]*#include\s+["<]([^">]+)[">][^\n]*',replace,p.read_text(encoding='utf8'))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('action',choices=['astra','resource','list','shot','style','reference','pipeline','shader','expand']);ap.add_argument('terms',nargs='*');ap.add_argument('--limit',type=int,default=8);ap.add_argument('--output',type=Path)
 a=ap.parse_args()
 if a.action=='expand':
  if not a.output or len(a.terms)!=1:ap.error('provide relative shader path and --output')
  with a.output.open('x',encoding='utf8') as f:f.write(resolve(HOME/'lygia'/a.terms[0]))
 elif a.action=='list':
  from collections import Counter
  print(dict(Counter(x[0] for x in items())))
 else:
  n=0
  for kind,title,link in items(a.action):
   if kind==a.action and all(t.lower() in title.lower() for t in a.terms):
    print(title,'|',link);n+=1
    if n>=a.limit:break
