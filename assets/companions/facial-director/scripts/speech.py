import sys,subprocess,json,math
from pathlib import Path
home=Path.home()/'AppData/Local/CodexVideoTools/zelva-integrations/capture-models'
import shutil,os
root=Path(os.getenv('SAMIK_MOTION',Path.home()/'Documents/Codex/SamikMotion'))
exe=shutil.which('rhubarb') or next(root.glob('Rhubarb*/rhubarb.exe'),None) or next(home.rglob('rhubarb.exe'),None)
if not exe:raise SystemExit('Install Rhubarb on PATH')
args=[str(exe),'-f','json','--quiet','-r','phonetic' if '--phonetic' in sys.argv else 'pocketSphinx',sys.argv[1]]
import tempfile
with tempfile.TemporaryDirectory() as td:
 p=Path(td)/'cues.json'
 subprocess.run(args[:3]+['-o',str(p)]+args[4:],check=True,stderr=subprocess.PIPE)
 data=json.loads(p.read_bytes())
weights=dict(A=(0,0),B=(.13,0),C=(.46,0),D=(.84,0),E=(.38,.54),F=(.18,.89),G=(.08,.11),H=(.29,0),X=(0,0))
fps=float(sys.argv[3]);assert fps>0
rows=[dict(jawOpen=0,purse=0) for i in range(math.ceil(fps*data['metadata']['duration']))]
for cue in data['mouthCues']:
 jaw,purse=weights[cue['value']]
 for i in range(round(cue['start']*fps),min(len(rows),round(cue['end']*fps))):rows[i]=dict(jawOpen=jaw,purse=purse)
with Path(sys.argv[2]).open('x') as f:json.dump(dict(fps=fps,frames=rows,cues=data['mouthCues']),f)
print(len(rows),'frames',len(data['mouthCues']),'cues')
