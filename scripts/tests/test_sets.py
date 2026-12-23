"""Offline tests for location routing in Studio and chat editions."""
import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from set_catalog import CARDS,LOOKS,ORIGINAL,select
from scene_direction import choose


class Stages(unittest.TestCase):
    def test_all_locations(self):
        self.assertEqual(len(CARDS),12)
        for name in CARDS:
            for light in LOOKS:
                card=select('',name,light)
                self.assertEqual((card['place'],card['look']),(name,light))
                self.assertEqual(card['source'],'bundled' if name in ORIGINAL else 'procedural')

    def test_set_routing(self):
        for brief,name in [('clockmaker repairs watches','watchshop'),('a baker kneads bread','bakery'),
            ('an astronomer watches stars through a telescope','observatory'),('a librarian returns books','library'),
            ('train station farewell','station'),('nursery seedlings','greenhouse'),('a boat at the quay','harbor'),
            ('fruit stall at a market','market')]:
            result=choose(brief)
            self.assertEqual(result['physical_set']['place'],name)
            self.assertEqual(len(result['candidates']),3)

    def test_time(self):
        for text,look in [('morning','sunrise'),('noon','day'),('overcast','rain'),('midnight','night')]:
            self.assertEqual(select('bakery '+text)['look'],look)

    def test_no_forced_location(self):
        self.assertIsNone(select('distant lunar crater'))
        self.assertEqual(choose('a baker in the library',place='library')['physical_set']['place'],'library')
        with self.assertRaises(ValueError):
            select('anything','missing')
