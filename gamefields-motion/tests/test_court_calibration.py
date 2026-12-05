"""Exercise the actual Studio equipment loader and Blender GLB exporter."""
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

MOTION = Path(__file__).resolve().parents[1]


class TestCourtCalibration(unittest.TestCase):
    def test_pilot_court_roundtrip(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "court.glb"
            result = subprocess.run(
                ["blender", "-b", "-t", "2", "--python-exit-code", "1",
                 "--python", str(MOTION / "engine/geometry/calibrate_court.py"),
                 "--", "--output", str(output)],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60,
            )
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertEqual(output.read_bytes()[:4], b"glTF")

        report = json.loads(next(line for line in result.stdout.splitlines() if line.startswith("{")))
        self.assertIs(report["conceptOnly"], True)
        self.assertIs(report["publishApproved"], False)
        self.assertEqual((report["parts"], report["triangles"]), (23, 1020))
        self.assertEqual(report["measurements"], {
            "plate_m": [18.0, 14.0],
            "slab_thickness_m": 0.2,
            "playing_field_catalog_m": [15, 11],
            "rim_xy_blender_m": [0.0, 3.425],
            "rim_top_above_floor_m": 3.05,
            "rim_center_to_near_plate_edge_horizontal_m": 3.575,
        })


if __name__ == "__main__":
    unittest.main()
