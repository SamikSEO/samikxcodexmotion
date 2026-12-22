"""Offline timing and speech checks. No render, media or external tools."""
import unittest, sys, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from acting_score import score, cue_track, PROFILES


class Acting(unittest.TestCase):
    def setUp(self):
        self.spec=dict(first=1,last=72,actor='Mae',blinks=[24],protect=[[20,30]],
            beats=[dict(frame=4,intent='surprise',look=[1,0]),
                   dict(frame=34,intent='relief',look=[-1,.6])])

    def test_cast(self):
        index=Path(__file__).resolve().parents[2]/'assets/acting/portraits/index.json'
        self.assertEqual(set(PROFILES),set(json.loads(index.read_text('utf8'))))
        self.assertEqual(len(set(PROFILES.values())),20)

    def test_gaze_leads(self):
        frames=list(score(self.spec,24))
        self.assertGreater(frames[5][1]['gazeX'],.9)
        self.assertEqual(frames[5][2]['Head'][2],0.)
        self.assertGreater(frames[15][2]['Head'][2],0.)
        self.assertLess(frames[15][1]['gazeX'],.6)

    def test_eye_safety(self):
        for _,e,_ in score(self.spec,24):
            self.assertTrue(-1<=e['gazeX']<=1 and -1<=e['gazeY']<=1)
        _,e,_=list(score(self.spec,24))[23]
        self.assertEqual(e['gazeX'],0)
        self.assertEqual(e['irisClose'],1)

    def test_protection(self):
        for f,_,b in score(self.spec,24):
            if 20<=f<=30:
                for n in ['LeftShoulder','RightShoulder','Spine2']:
                    self.assertFalse(any(b[n]))

    def test_closure_and_pause(self):
        track=cue_track([dict(start=0,end=.01,value='A'),dict(start=.01,end=.18,value='D'),
                         dict(start=.4,end=.6,value='F')],24,6,72)
        self.assertEqual(track[6]['jawOpen'],0)
        self.assertGreater(track[6]['press'],.8)
        self.assertEqual(track[12]['jawOpen'],0)
        self.assertGreater(track[17]['purse'],.7)

    def test_invalid_cues(self):
        with self.assertRaises(ValueError):
            cue_track([dict(start=0,end=1,value='B'),dict(start=.5,end=.7,value='D')],24,1,72)
        with self.assertRaises(ValueError):
            list(score(dict(self.spec,beats=self.spec['beats'][::-1]),24))

    def test_rate(self):
        doubled=dict(self.spec,last=143,blinks=[47],protect=[[39,59]],
                     beats=[dict(b,frame=b['frame']*2-1) for b in self.spec['beats']])
        for a,b in zip(score(self.spec,24),list(score(doubled,48))[::2]):
            self.assertEqual(a[1:],b[1:])

    def test_illustrated_asymmetry(self):
        f=list(score(self.spec,24))
        self.assertGreater(f[12][1]['archL'],f[12][1]['archR'])
        self.assertGreater(f[-1][1]['smileL'],f[-1][1]['smileR'])
