"""Build deterministic Claude upload and standalone assistant instructions offline."""
from pathlib import Path
import json, zipfile, hashlib, sys
from set_catalog import CARDS

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'editions'
NAME='samikxcodexmotion-lite'
def read(path):
    return (ROOT/path).read_text(encoding='utf8').strip()

def build():
    cast=json.loads(read('assets/acting/portraits/index.json'))
    scenes=json.loads(read('assets/lemo/catalogue.json'))
    if len(cast)!=20 or len(scenes)!=99:raise ValueError('Review catalogue revisions')
    people='\n'.join(f"- {name}, {row['role']} — {row['habit']}." for name,row in cast.items())
    flow=read('references/flow-first.md')
    example=flow[flow.index('### Worked example'):flow.index('## On upload')].strip()
    guide=read('editions/direction.md')
    guide+='\n\n## Location cards\n\nThese are planning references. The editable geometry is in Studio. Choose one matching the brief, or design a custom location.\n\n'
    guide+='\n'.join(f'- **{name}** — {layout} Detail: {detail}. Sound: {sound}.' for name,(_,layout,detail,sound) in CARDS.items())
    front="""---
name: samikxcodexmotion-lite
description: Use for SamikXCodexmotion Lite, cinematic animation planning, Google Flow character sheets, scene and ambience prompts, shot lists, acting direction, or visual continuity review. Produces creative briefs and production handoffs in chat.
---

# SamikXCodexmotion Lite

Use the following workflow with the user's brief. Read [scenic choices](resources/scenes.md) before writing Flow prompts. Use one suitable direction or design an original scene when none fits. Use [the character profiles](resources/cast.md) and inspect [the cast sheet](resources/cast.jpg) when choosing a returning actor. Use [the worked example](resources/flow.md) for prompt structure. Resolve these paths from this skill folder.

"""
    files={'SKILL.md':front+guide,'resources/cast.md':'# Character profiles\n\n'+people,
           'resources/flow.md':example,'resources/cast.jpg':(ROOT/'assets/acting/portraits/cast.jpg').read_bytes(),
           'resources/scenes.md':'# Lemo scenic references\n\nUse the scene ideas as visual references. Verify factual claims separately. Credits and terms are in LICENSE.txt.\n\n'+'\n'.join(
               f"- {s['en']} ({s['category_en']}) — {s['line']} Suggested uses: {', '.join(s['uses'])}." for s in scenes),
           'resources/LICENSE.txt':read('assets/lemo/LICENSE.txt')}
    universal="""# SamikXCodexmotion Universal

Use this guide for my animation brief. Work in the current conversation, in my language. Follow the host's capabilities and permissions. No plugins or local files are required for the planning workflow.

## Scene selection

Choose a visual approach before prompting. For a domestic dilemma, try dawn side light over a worn kitchen table. For a discovery, isolate evidence under a task light and reveal the observer in reflection. For a public choice, use overlapping street depth, rain reflections and a clear path between actors. Adapt or replace these choices to fit the story.

"""
    standalone=universal+guide+'\n\n## Optional character profiles\n\n'+people+'\n\n'+example+'\n'
    data={}
    for key,value in files.items():
        data[NAME+'/'+key]=(value+'\n').encode('utf8') if isinstance(value,str) else value
    archive=OUT/'samikxcodexmotion-lite.zip'
    doc=OUT/'SamikXCodexmotion-Universal.md'
    start=ROOT/'AI-START-HERE.md'
    instructions=read('editions/setup-guide.md')+'\n\n'+standalone[standalone.index('## Scene selection'):]
    if '--check' not in sys.argv:
        with zipfile.ZipFile(archive,'w') as z:
            for k,v in data.items():
                item=zipfile.ZipInfo(k)
                item.external_attr=0o100644<<16
                z.writestr(item,v,compress_type=zipfile.ZIP_DEFLATED)
        doc.write_bytes(standalone.encode('utf8'))
        start.write_bytes(instructions.encode('utf8'))
    with zipfile.ZipFile(archive) as z:
        if z.testzip() or z.namelist()!=list(data) or any(z.read(k)!=v for k,v in data.items()):
            raise ValueError('Stale or damaged Lite package')
    if doc.read_text(encoding='utf8')!=standalone:raise ValueError('Stale Universal guide')
    if start.read_text(encoding='utf8')!=instructions:raise ValueError('Stale assistant setup guide')
    for path in [archive,doc,start]:
        print(path.name,path.stat().st_size,hashlib.sha256(path.read_bytes()).hexdigest())

if __name__=='__main__':
    build()
