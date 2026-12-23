"""Check timing and channel ownership without media or Blender."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from acting_score import MOUTH, blink_plan, score


class NaturalActing(unittest.TestCase):
    def setUp(self):
        self.spec=dict(actor='Mae',first=1,last=96,beats=[
            dict(frame=1,intent='listen',look=[0,0]),
            dict(frame=24,intent='surprise',look=[1,0]),
            dict(frame=56,intent='relief',look=[-.5,0])])

    def test_authored_blinks_override(self):
        self.assertEqual(blink_plan(self.spec,24),[58])
        for frames in ([],[13,79]):
            plan=list(score(dict(self.spec,blinks=frames),24))
            self.assertEqual([f for f,e,_ in plan if e['blinkL']==1],frames)

    def test_surprise_releases(self):
        natural=list(score(self.spec,24))
        old=list(score(dict(self.spec,acting_style='legacy'),24))
        for key in ('raiseL','raiseR','jawOpen'):
            self.assertLess(natural[49][1][key],natural[30][1][key]*.6)
            self.assertEqual(old[49][1][key],old[40][1][key])

    def test_glance_returns_to_target(self):
        plain=list(score(self.spec,24))
        glance=dict(frame=6,delta=[.25,-.1],hold=.25)
        focused=list(score(dict(self.spec,glances=[glance]),24))
        self.assertGreater(focused[9][1]['gazeX'],plain[9][1]['gazeX'])
        self.assertEqual(plain[17:],focused[17:])
        self.assertEqual([b for _,_,b in plain],[b for _,_,b in focused])

    def test_speech_controls_untouched(self):
        cues=[dict(start=i/4,end=(i+1)/4,value=c) for i,c in enumerate('ADFX')]
        spec=dict(self.spec,speech_first=30,accents=[39])
        normal=list(score(spec,24,cues))
        old=list(score(dict(spec,acting_style='legacy'),24,cues))
        for (_,a,_),(_,b,_) in zip(normal[29:53],old[29:53]):
            self.assertEqual([a[k] for k in MOUTH],[b[k] for k in MOUTH])
        unmarked=list(score(dict(spec,accents=[]),24,cues))
        self.assertGreater(normal[37][1]['raiseL'],unmarked[37][1]['raiseL'])

    def test_reject_invalid_direction(self):
        for options in (dict(accents=[100]),dict(glances=[dict(frame=93,delta=[.2,0])]),
                        dict(glances=[dict(frame=12,delta=[1,0])]),dict(acting_style='typo')):
            with self.assertRaises(ValueError):
                list(score(dict(self.spec,**options),24))
