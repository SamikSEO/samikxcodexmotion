"""Blender regression: exercise every Portrait rig in memory. Never render or save."""
from pathlib import Path
import sys,bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from direct_acting import direct,character
from portraits import CAST,verified

for name in CAST:
    bpy.ops.wm.open_mainfile(filepath=str(verified(name)),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    group=bpy.data.collections[CAST[name]['collection']]
    rig,face=character(group)
    spec=dict(actor=name,first=1,last=72,protect=[[18,32]],blinks=[21,58],accents=[38],
              glances=[dict(frame=8,delta=[-.22,.12])],
              beats=[dict(frame=1,intent='listen',look=[0,0]),
                     dict(frame=7,intent='doubt',look=[.8,-.4]),
                     dict(frame=30,intent='surprise',look=[-.75,.5]),
                     dict(frame=46,intent='relief',look=[.2,.1])],speech_first=34)
    cues=[dict(start=0,end=.125,value='A'),dict(start=.125,end=.25,value='D'),
          dict(start=.25,end=.375,value='F'),dict(start=.375,end=.5,value='X')]
    summary=direct(s,group,spec,cues)
    keys=face.data.shape_keys.key_blocks
    for f,key,expected in [(21,'blinkL',1),(35,'jawOpen',0),(38,'jawOpen',.73),
                           (41,'purse',.84),(44,'jawOpen',0)]:
        s.frame_set(f)
        if abs(keys[key].value-expected)>.0001:
            raise ValueError((name,f,key,keys[key].value))
    s.frame_set(35)
    peak=keys['raiseL'].value+keys['raiseR'].value
    s.frame_set(45)
    if not peak>keys['raiseL'].value+keys['raiseR'].value:
        raise ValueError('Surprise did not release')
    s.frame_set(69)
    if abs(keys['smileL'].value-keys['smileR'].value)<.01:
        raise ValueError('Lost asymmetric response')
    print('PASS',summary,flush=True)
