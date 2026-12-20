"""Compare ordered shot states and hash linked local GLBs. Each shot supplies full state for visible subjects."""
import json,hashlib,sys
from pathlib import Path
p=Path(sys.argv[1]);shots=json.loads(p.read_text(encoding='utf8'))['shots']
seen={};issues=[];previous=0
for shot in shots:
 name=shot['id']
 if shot['first']!=previous or shot['until']<=shot['first']:issues.append([name,'timeline'])
 previous=shot['until']
 for who,state in shot['subjects'].items():
  if 'file' in state:state['sha256']=hashlib.sha256((p.parent/state['file']).read_bytes()).hexdigest()
  old=seen.get(who,state)
  for key in sorted(set(old)|set(state)):
   if key=='file':continue
   if old.get(key)!=state.get(key) and not shot.get('changes',{}).get(who+'.'+key):
    issues.append([name,who,key,old.get(key),state.get(key)])
  seen[who]=state
print(json.dumps(dict(shots=len(shots),last=seen,issues=issues),indent=2))
sys.exit(int(bool(issues)))
