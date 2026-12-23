"""Offline checks with numeric fixtures. Never synthesize a voice or render media."""
import copy
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import dialogue_check as d
import studio_gate as gate


class Dialogue(unittest.TestCase):
    def setUp(self):
        self.cues = [dict(start=i/8,end=(i+1)/8,value=v) for i,v in enumerate('XADFEGCX')]
        target = d.cue_track(self.cues,24,11,34)
        self.tracks = {k:[target[f][k] for f in target] for k in d.MOUTH}
        self.voice = np.random.default_rng(20).normal(size=3*d.RATE)
        self.actor = dict(speaking=True,face='Mae',dialogue=[dict(first=11,wav='line.wav')])
        self.job = dict(shots=[dict(first=11,last=34,actors=[self.actor])],
                        dependencies=['line.wav'],fps=24)

    def check(self):
        return d.performance(self.cues,self.tracks,11,34,11,24,1)

    def test_actual_offset(self):
        result = self.check()
        self.assertEqual((result['first'],result['last'],result['seal_frames']),(11,34,3))

    def test_open_seal(self):
        self.tracks['jawOpen'][4] = .09
        with self.assertRaisesRegex(ValueError,'seal at frame 15'):
            self.check()

    def test_pause(self):
        self.tracks['jawOpen'][23] = .12
        with self.assertRaisesRegex(ValueError,'pause'):
            self.check()

    def test_wrong_lips_even_with_good_jaw(self):
        self.tracks['purse'] = [0]*24
        with self.assertRaisesRegex(ValueError,'purse'):
            self.check()

    def test_slipped_animation(self):
        for k,v in self.tracks.items():
            self.tracks[k] = v[-2:]+v[:-2]
        with self.assertRaises(ValueError):
            self.check()

    def test_voice_in_mix(self):
        mix = np.r_[np.zeros(d.RATE),self.voice*.4]+np.random.default_rng(1).normal(0,.1,4*d.RATE)
        peaks = d.alignment(self.voice,mix,25,24)
        self.assertEqual([m for m,_ in peaks],[0,0,0])

    def test_drift_and_wrong_track(self):
        drift = self.voice.copy()
        drift[-d.RATE:] = np.roll(drift[-d.RATE:],800)
        for bad in (drift,self.voice[::-1],np.zeros_like(self.voice)):
            with self.assertRaises(ValueError):
                d.alignment(self.voice,bad,1,24)

    def test_require_pinned_recording(self):
        self.assertEqual(len(list(d.lines(self.job))),1)
        self.job['dependencies'] = []
        with self.assertRaises(ValueError):
            list(d.lines(self.job))
        self.actor['dialogue'] = []
        with self.assertRaises(ValueError):
            list(d.lines(self.job))

    def test_recheck_evidence(self):
        shots = [dict(mouth_tracks={'Mae':self.tracks})]
        movie = np.r_[np.zeros(round(10*d.RATE/24)),self.voice[:d.RATE]]
        def decode(_,path):
            return movie if path=='candidate' else self.voice[:d.RATE]
        with patch.object(d,'pcm',side_effect=decode),patch.object(d,'recognize',return_value=self.cues):
            before = copy.deepcopy(shots)
            d.audit(self.job,Path('.'),before,None,None)
            d.audit(self.job,Path('.'),shots,None,None,'candidate')
        receipt = dict(status='SCENE CHECKED',fingerprint=gate.fingerprint(dict(inputs={},shots=before)))
        shots[0].update(flags=[],peak_motion_lag_s=0,motion_samples=24)
        report = dict(shots=shots,inputs={'candidate':'test'})
        gate.check_receipt(report,receipt)
        shots[0]['mouth_tracks']['Mae']['press'][4] = 0
        with self.assertRaises(ValueError):
            gate.check_receipt(report,receipt)
