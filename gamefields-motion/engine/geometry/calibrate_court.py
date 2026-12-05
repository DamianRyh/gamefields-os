"""Assemble and measure the pinned GF-PILOT-001 Studio court in Blender."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from studio_mesh import export_verified, validate_meshes


def measure(meshes, surface):
    floor_x, floor_y, floor_z = meshes["floor"]["bounds_blender_m"]
    slab_z = meshes["surface-body"]["bounds_blender_m"][2]
    rim_x, rim_y, rim_z = meshes["sport-0-basketball-rim"]["bounds_blender_m"]
    plate = [round(axis[1] - axis[0], 6) for axis in (floor_x, floor_y)]
    center = [round(sum(axis) / 2, 6) for axis in (rim_x, rim_y)]
    height = round(rim_z[1] - floor_z[1], 6)
    if plate != [surface["length"], surface["width"]] or floor_z != [0.0, 0.0]:
        raise ValueError("Surface extent differs from pinned Studio layout")
    if slab_z != [-0.2, 0.0] or not math.isclose(height, 3.05, abs_tol=1e-6):
        raise ValueError("Unexpected slab or rim height")
    if center != [0.0, 3.425]:
        raise ValueError(f"Unexpected rim placement in Blender: {center}")
    return {
        "plate_m": plate,
        "slab_thickness_m": 0.2,
        "playing_field_catalog_m": [surface["fieldLength"], surface["fieldWidth"]],
        "rim_xy_blender_m": center,
        "rim_top_above_floor_m": height,
        "rim_center_to_near_plate_edge_horizontal_m": round(floor_y[1] - center[1], 6),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if args.output.suffix.lower() != ".glb":
        parser.error("--output must end in .glb")

    motion = HERE.parents[1]
    studio = motion.parent / "integrations/studio/canvas-editor"
    data = json.loads(subprocess.check_output([
        "node", str(HERE / "studio_court.mjs"), str(studio),
        str(motion / "scenes/GF-PILOT-001.json"),
    ]))
    measurements = {}

    def check(meshes):
        measurements.update(measure(meshes, data["surface"]))

    meshes = export_verified(validate_meshes(data["parts"]), args.output, check)
    print(json.dumps({
        "pilot": "GF-PILOT-001",
        "source": data["config"],
        "conceptOnly": data["conceptOnly"],
        "publishApproved": False,
        "measurements": measurements,
        "parts": len(meshes),
        "triangles": sum(part["triangles"] for part in meshes.values()),
    }))


if __name__ == "__main__":
    main()
