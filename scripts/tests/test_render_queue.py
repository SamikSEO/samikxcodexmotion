"""Exercise the queue with byte fixtures only. Never start Blender."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import render_queue as q


class Recovery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.job = dict(width=2, height=2, frames=5, fps=24)
        self.calls = []
        for name, value in [('render_queue.available_ram', 8*q.GIB),
                            ('render_queue.shutil.disk_usage', type('Disk',(),{'free':9*q.GIB})),
                            ('render_queue.os.cpu_count', 8), ('builtins.print', None)]:
            p = patch(name, return_value=value)
            p.start()
            self.addCleanup(p.stop)

    def worker(self, stage, a, b, threads):
        self.calls.append((a,b,threads))
        (stage/'images').mkdir()
        meta = {}
        for n in range(a,b+1):
            q.raw(stage,n).write_bytes(bytes([n])*16)
            meta[str(n)] = dict(cam=[n]*41, lights=[[0,0,1]])
        q.atomic(stage/'images.json', meta)

    def queue(self, worker=None, **kwargs):
        q.run_queue(self.root,self.job,'rev',worker or self.worker,lambda:None,**kwargs)

    def test_crash_then_restart(self):
        def crash(stage,a,b,threads):
            self.worker(stage,a,b,threads)
            if a == 1 and b > 2 or a > 2:
                raise subprocess.CalledProcessError(1,'fixture')
        with self.assertRaises(subprocess.CalledProcessError):
            self.queue(crash, retries=1)
        self.assertEqual(self.calls[:2],[(1,5,4),(1,2,2)])
        self.assertFalse((self.root/'complete.json').exists())
        self.calls.clear()
        self.queue()
        self.assertEqual(self.calls,[(3,5,4)])
        q.verify_complete(self.root,self.job,'rev')
        self.calls.clear()
        self.queue()
        self.assertFalse(self.calls)

    def test_corruption_repair(self):
        self.queue()
        q.raw(self.root,2).write_bytes(b'x'*16)
        (self.root/'checks/4.json').write_text('{')
        with self.assertRaises(ValueError):
            q.verify_complete(self.root,self.job,'rev')
        self.calls.clear()
        self.queue()
        self.assertEqual(self.calls,[(2,2,4),(4,4,4)])
        self.assertFalse(any(q.scan(self.root,self.job,'new revision').values()))
        q.verify_complete(self.root,self.job,'rev')

    def test_incomplete_batch_rejected(self):
        def partial(stage,a,b,t):
            self.worker(stage,a,b,t)
            q.raw(stage,b).write_bytes(b'x')
        with self.assertRaises(ValueError):
            self.queue(partial,retries=0)
        self.assertFalse(any(q.scan(self.root,self.job,'rev').values()))

    def test_invalid_metadata(self):
        def broken(stage,a,b,t):
            self.worker(stage,a,b,t)
            (stage/'images.json').write_text(json.dumps({'1':dict(cam=[0]*41,lights=[[1,2]])}))
        with self.assertRaises(ValueError):
            self.queue(broken,retries=0)
        self.assertFalse(any(q.scan(self.root,self.job,'rev').values()))

    def test_holds(self):
        for ram in (None,q.GIB,3*q.GIB):
            with patch.object(q,'available_ram',return_value=ram),self.assertRaises(ValueError):
                self.queue(peak=3*q.GIB)
        with patch.object(q.shutil.disk_usage.return_value,'free',q.GIB),self.assertRaises(ValueError):
            self.queue()
        self.assertFalse(self.calls)

    def test_wait_and_adapt(self):
        with patch.object(q,'available_ram',side_effect=[q.GIB,2*q.GIB,8*q.GIB]),patch.object(q.time,'sleep') as wait:
            self.queue(wait=15)
            self.assertTrue(wait.called)
        self.assertEqual(self.calls,[(1,1,1),(2,5,4)])

    def test_interruption(self):
        def interrupt(*args):
            self.worker(*args)
            raise KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):
            self.queue(interrupt)
        self.assertFalse(any(q.scan(self.root,self.job,'rev').values()))

    def test_lock(self):
        with q.exclusive(self.root):
            with self.assertRaises(OSError),q.exclusive(self.root):
                self.fail('Concurrent writer')
        with q.exclusive(self.root):
            pass

    def test_receipt_to_worker_and_input_drift(self):
        from types import SimpleNamespace
        job = self.root/'job.json'
        config = json.loads((q.HERE.parent/'references/studio-gate.md').read_text('utf8').split(
            '```json')[1].split('```')[0])
        config.update(ink_queue=True, frames=2, dependencies=['render_scene.py','ink.dll','images.json'])
        config['shots'][0]['last'] = 2
        config['shots'][0]['holds'] = []
        config['shots'][0]['no_holds'] = 'No holds in this fixture'
        config['shots'] = config['shots'][:1]
        config['shots'][0]['reference'] = 'reference'
        config['scene'] = 'fixture.blend'
        q.atomic(job,config)
        files = {'0':'reference','scene':'fixture.blend','dependency0':'render_scene.py',
                 'dependency1':'ink.dll','dependency2':'images.json'}
        for name in files.values():
            (self.root/name).write_bytes(b'fixture')
        q.atomic(self.root/'images.json',{str(n):dict(cam=[0]*41, lights=[]) for n in (1,2)})
        evidence = dict(job=config,tools={},inputs={k:q.digest(self.root/v) for k,v in files.items()},
                        policy={'render_queue.py':q.digest(q.HERE/'render_queue.py')})
        key = q.fingerprint(evidence)
        receipt = dict(evidence=evidence, status='SCENE CHECKED',fingerprint=key)
        args = SimpleNamespace(peak_gib=0,seconds_per_frame=None,wait_seconds=0)

        def launch(cmd,cwd):
            from unittest.mock import MagicMock
            self.assertEqual(cmd[-3:],['--','1','2'])
            self.assertIn('--disable-autoexec',cmd)
            (cwd/'images').mkdir()
            for n in (1,2):
                with q.raw(cwd,n).open('wb') as f:
                    f.truncate(config['width']*config['height']*4)
            proc = MagicMock()
            proc.__enter__.return_value.returncode = 0
            return proc

        with patch.object(q,'tools',return_value=({'blender':sys.executable},{})), \
             patch.object(q.subprocess,'Popen',side_effect=launch) as popen:
            q.execute(job,receipt,args)
            q.verify_complete(q.layout(job,key),config,key)
            (self.root/'ink.dll').write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError,'input changed'):
                q.execute(job,receipt,args)
            self.assertEqual(popen.call_count,1)
