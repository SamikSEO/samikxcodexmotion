"""No host, network, or media generation required."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import studio_gate as gate


class Studio(unittest.TestCase):
    def setUp(self):
        self.job=json.loads((gate.ROOT/'references/studio-gate.md').read_text('utf8').split(
            '```json')[1].split('```')[0])
        self.row=dict(first=1,last=72,flags=[9,35],peak_motion_lag_s=0,motion_samples=72)
        self.report=dict(job=self.job,inputs={'candidate':'abc','scene':'unchanged'},shots=[self.row])
        self.notes=dict(fingerprint=gate.fingerprint(self.report),reviewer='unit test fixture',
                        decision='PASS',unresolved=[],shots=[dict(first=1,decision='PASS',
                        reviewed_flags=[9,35],**{k:'test observation for '+k for k in gate.AREAS})])

    def test_contract_example(self):
        gate.validate(self.job)

    def test_no_lower_tier(self):
        for edition in ('Lite','Universal','studio',''):
            with self.assertRaises(ValueError):
                gate.validate(dict(self.job,edition=edition))

    def test_no_reduced_quality(self):
        for k,v in [('width',540),('height',960),('fps',12),('frames',73)]:
            with self.assertRaises(ValueError):
                gate.validate(dict(self.job,**{k:v}))

    def test_missing_shot_and_contact(self):
        for k,v in [('first',2),('actors',[]),('holds',[])]:
            st=dict(self.job['shots'][0],**{k:v})
            with self.assertRaises(ValueError):
                gate.validate(dict(self.job,shots=[st]))

    def test_silent_speaker(self):
        self.job['shots'][0]['actors'][0]['speaking']=True
        with self.assertRaises(ValueError):
            gate.validate(self.job)

    def test_unresolved_review(self):
        for key,value in [('decision','HOLD'),('reviewer',''),('unresolved',['broken pose']),('shots',[])]:
            with self.assertRaises(ValueError):
                gate.review(self.report,dict(self.notes,**{key:value}))

    def test_missing_flags_or_checks(self):
        for key,value in [('reviewed_flags',[9]),('identity',''),('lighting_ink',''),('decision','HOLD')]:
            notes=copy.deepcopy(self.notes)
            notes['shots'][0][key]=value
            with self.assertRaises(ValueError):
                gate.review(self.report,notes)

    def test_modified_candidate(self):
        gate.review(self.report,self.notes)
        self.report['inputs']['candidate']='changed'
        with self.assertRaises(ValueError):
            gate.review(self.report,self.notes)

    def test_stale_preflight(self):
        before=copy.deepcopy(self.report)
        del before['inputs']['candidate']
        for f in ['flags','peak_motion_lag_s','motion_samples']:
            del before['shots'][0][f]
        receipt=dict(status='SCENE CHECKED',fingerprint=gate.fingerprint(before))
        gate.check_receipt(self.report,receipt)
        self.report['inputs']['scene']='altered'
        with self.assertRaises(ValueError):
            gate.check_receipt(self.report,receipt)

    def test_hold_never_writes(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)
            job=path/'job.json'
            job.write_text('{}')
            output=path/'final.mp4'
            with patch.object(sys,'argv',['gate','release',str(job),'--output',str(output)]):
                with self.assertRaises(ValueError):
                    gate.main()
            self.assertFalse(output.exists())

    def test_bad_frame_timing(self):
        streams=dict(streams=[dict(codec_type='video',width=1080,height=1920,avg_frame_rate='24/1')])
        frames=[dict(width=1080,height=1920,best_effort_timestamp_time=i/24) for i in range(72)]
        frames[7]['best_effort_timestamp_time']=0
        with patch.object(gate,'run',side_effect=[json.dumps(streams),json.dumps(dict(frames=frames))]):
            with self.assertRaisesRegex(ValueError,'timing'):
                gate.probe('test',self.job,dict(ffprobe='mock'))

    def test_staged_release_with_inert_bytes(self):
        # Exercise the file boundary without generating or approving any media.
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            job,receipt,notes,src,out=[root/k for k in ('job.json','receipt.json','notes.json','source.bin','out.bin')]
            self.job['candidate']=src.name
            job.write_text(json.dumps(self.job))
            before=copy.deepcopy(self.report)
            del before['inputs']['candidate']
            for k in ['flags','peak_motion_lag_s','motion_samples']:
                del before['shots'][0][k]
            receipt.write_text(json.dumps(dict(status='SCENE CHECKED',fingerprint=gate.fingerprint(before))))
            src.write_bytes(b'unit test fixture only')
            self.report['inputs']['candidate']=gate.digest(src)
            self.notes['fingerprint']=gate.fingerprint(self.report)
            notes.write_text(json.dumps(self.notes))
            argv=['gate','release',str(job),'--receipt',str(receipt),'--review',str(notes),'--output',str(out)]
            with patch.object(sys,'argv',argv), patch.object(gate,'evaluate',return_value=self.report), patch('builtins.print'):
                self.assertEqual(gate.main(),0)
                self.assertEqual(out.read_bytes(),src.read_bytes())
                with self.assertRaises(ValueError):
                    gate.main()
