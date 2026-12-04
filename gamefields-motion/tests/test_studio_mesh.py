"""Integration test against the canonical Studio asset using Blender."""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
IMPORTER = REPO / "gamefields-motion/engine/geometry/studio_mesh.py"
ASSET = Path(os.environ.get(
    "GAMEFIELDS_STUDIO_HOOP",
    REPO / "integrations/studio/canvas-editor/public/sport-equipment/basketball-hoop.json",
)).resolve()
SHA256 = "1d9fca5942b25c7531f9cb07551998f966798ba605a1a1545be0ff7d0f0deb4f"


class TestStudioMesh(unittest.TestCase):
    def run_import(self, output, digest):
        return subprocess.run(
            ["blender", "-b", "-t", "2", "--python-exit-code", "1",
             "--python", str(IMPORTER), "--", str(ASSET),
             "--sha256", digest, "--output", str(output)],
            text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60,
        )

    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as path:
            output = Path(path) / "hoop.glb"
            result = self.run_import(output, SHA256)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertTrue(output.read_bytes().startswith(b"glTF"))
            report = json.loads(next(line for line in result.stdout.splitlines() if line.startswith("{")))
        self.assertEqual(report["source_sha256"], SHA256)
        self.assertIs(report["publishApproved"], False)
        meshes = report["meshes"]
        self.assertEqual(len(meshes), 21)
        self.assertEqual(sum(part["triangles"] for part in meshes.values()), 1008)
        self.assertEqual(meshes["basketball-rim"]["bounds_blender_m"][2], [3.014, 3.05])
        self.assertEqual(meshes["basketball-board"]["bounds_blender_m"][1:], [[-0.9, 0.9], [2.9, 3.95]])

    def test_digest_mismatch_keeps_existing_output(self):
        with tempfile.TemporaryDirectory() as path:
            output = Path(path) / "hoop.glb"
            output.write_bytes(b"previous output")
            result = self.run_import(output, "0" * 64)
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertIn("SHA-256 mismatch", result.stdout)
            self.assertEqual(output.read_bytes(), b"previous output")


if __name__ == "__main__":
    unittest.main()
