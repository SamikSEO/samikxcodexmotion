"""Offline regression tests. No installations, downloads, rendering or API calls."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import fallback
import integrate

class Routing(unittest.TestCase):
    def route(self, need, blocked=(), tested=(), locked=()):
        result=fallback.plan([need], blocked, tested, locked, discover=lambda key: False)
        self.assertTrue(result["final_quality"].startswith("HOLD"))
        return result["routes"][0]["selected"]

    def test_all_integrations(self):
        self.assertFalse(set(integrate.ALL)-set(fallback.ROUTES))
        for need in fallback.ROUTES:
            self.assertEqual(self.route(need, tested=[need]),need)
            self.assertIsNone(self.route(need, [need], [need], [need]))

    def test_host_checks(self):
        with patch.object(integrate,"install",side_effect=AssertionError), \
             patch("subprocess.run",side_effect=AssertionError):
            self.assertFalse(fallback.probe("ae"))
            report=fallback.plan(["ae","montage","shaders"],["shaders","montage"],["blender"])
            self.assertEqual([x["selected"] for x in report["routes"]],
                             ["blender-compositor","blender-vse","blender-nodes"])

    def test_failed_routes(self):
        self.assertEqual(self.route("ae", ["ae","blender"],["blender-compositor","natron"]),"natron")
        self.assertIsNone(self.route("ae",["ae","blender","natron"]))
        self.assertEqual(self.route("lemo",["lemo","catalogue"],["original-direction"]),"original-direction")
        self.assertEqual(self.route("flow",["flow"],["approved-sheets"]),"approved-sheets")
        self.assertEqual(self.route("rhubarb",["rhubarb"],["blender"]),"manual-visemes")
        self.assertIsNone(self.route("blender",["blender"],["approved-3d-host"],["blender"]))

    def test_runtime_probe_failure(self):
        def broken(name):
            raise OSError(name)
        result=fallback.plan(["lemo"],confirmed=["original-direction"],discover=broken)
        self.assertEqual(result["routes"][0]["selected"],"original-direction")

if __name__=="__main__":
    unittest.main()
