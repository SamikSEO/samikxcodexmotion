"""Offline checks. Never fetch data, change preferences or render."""
from pathlib import Path
import sys, unittest, tempfile
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import cinematic, motion_setup, render_schedule
from render_schedule import GIB

class Portable(unittest.TestCase):
    def test_master(self):
        self.assertTrue(cinematic.portable().is_file())
    def test_missing_library_no_download(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(motion_setup,'git',side_effect=AssertionError):
            with self.assertRaises(FileNotFoundError):
                motion_setup.prepare(Path(tmp))
            self.assertEqual(list(Path(tmp).iterdir()),[])
    def test_wrong_revision(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(motion_setup,'git',return_value="wrong"):
            with self.assertRaises(ValueError):
                motion_setup.check(Path(tmp))
    def test_preserve_quality(self):
        for ram in (None,3*GIB,12*GIB,32*GIB):
            for threads in (1,8,32):
                s=render_schedule.schedule(1,1560,threads,ram,25*GIB)
                self.assertEqual((s["width"],s["height"],s["fps"],s["parallel_jobs"]),(1080,1920,24,1))
                self.assertEqual([f for a,b in s["batches"] for f in range(a,b+1)],list(range(1,1561)))
        slow=render_schedule.schedule(10,14,4,8*GIB,30*GIB,seconds=160)
        self.assertEqual(len(slow["batches"]),5)
    def test_resource_hold(self):
        for ram,space in [(GIB,40*GIB),(8*GIB,5*GIB)]:
            s=render_schedule.schedule(1,1560,4,ram,space)
            self.assertTrue(s["holds"])
            self.assertFalse(s["batches"])
if __name__=='__main__':
    unittest.main()
