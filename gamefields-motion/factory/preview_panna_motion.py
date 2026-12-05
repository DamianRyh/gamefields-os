"""Measure Panna Court and render two diagnostic rolls using the Studio meshes."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "engine/geometry"))
from studio_mesh import import_meshes, load_meshes

STUDIO = HERE.parents[1] / "integrations/studio/canvas-editor"
MODEL = STUDIO / "public/arenas/panna-court-web.glb"
MODEL_SHA = "aa3abeff234ba6cd08dca4a656b4f36bebbee7c3df86b3ead1a5399ffbb6eb10"
FLOOR_SHA = "2748b094b3affdc5e9757c71558eadbe21cdcfeb1ea4f547b6fa15eec85627de"
RADIUS = 0.10
FRAMES = 48


def geometry_tree(objects):
    points, faces = [], []
    for obj in objects:
        offset = len(points)
        points.extend(obj.matrix_world @ vertex.co for vertex in obj.data.vertices)
        faces.extend(tuple(offset + i for i in face.vertices) for face in obj.data.polygons)
    return BVHTree.FromPolygons(points, faces)


def measure_goal(goal, header, floor_z):
    corners = [goal.matrix_world @ Vector(corner) for corner in goal.bound_box]
    center_x = (min(v.x for v in corners) + max(v.x for v in corners)) / 2
    front = min((v.y for v in corners), key=abs)
    direction = math.copysign(1, front)
    origin = Vector((center_x, front + direction * 0.025, floor_z + RADIUS))
    tree = geometry_tree([goal])
    widths = [tree.ray_cast(origin, Vector((side, 0, 0)))[3] for side in (-1, 1)]
    header_corners = [header.matrix_world @ Vector(corner) for corner in header.bound_box]
    header_y = (min(v.y for v in header_corners) + max(v.y for v in header_corners)) / 2
    height = geometry_tree([header]).ray_cast(Vector((center_x, header_y, floor_z)), Vector((0, 0, 1)))[3]
    if height is None or any(width is None for width in widths):
        raise ValueError(f"{goal.name}: could not measure the front opening")
    return origin, {
        "source_id": goal["sourceId"],
        "plane_y_m": origin.y,
        "width_at_ball_center_m": sum(widths),
        "header_plane_y_m": header_y,
        "height_under_header_m": height,
    }


def insert_roll(ball, goal, origin, start_frame, structure):
    direction = math.copysign(1, origin.y)
    start_y, end_y = origin.y - direction * 2.0, origin.y + direction * 0.16
    # Certify the straight segment conservatively: distance to the mesh can
    # shrink by at most half the sample spacing between adjacent samples.
    steps = 432
    minimum = min(
        structure.find_nearest(Vector((origin.x, start_y + (end_y - start_y) * step / steps, origin.z)))[3]
        for step in range(steps + 1)
    )
    clearance = minimum - abs(end_y - start_y) / (2 * steps) - RADIUS
    if clearance <= 0:
        raise ValueError(f"{goal.name}: path intersects structure")
    for frame, y in ((start_frame, start_y), (start_frame + FRAMES - 1, end_y)):
        ball.location = (origin.x, y, origin.z)
        ball.rotation_euler.x = -(y - start_y) / RADIUS
        ball.keyframe_insert(data_path="location", frame=frame)
        ball.keyframe_insert(data_path="rotation_euler", frame=frame)
    return clearance


def aim_camera(scene, origin, start_frame):
    direction = math.copysign(1, origin.y)
    bpy.ops.object.camera_add(location=(4.5, -direction * 3.5, 6.4))
    camera = bpy.context.object
    target = Vector((0, direction * 0.3, 0.10))
    camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 11.5
    marker = scene.timeline_markers.new(f"Goal at Y={origin.y:.2f}", frame=start_frame)
    marker.camera = camera


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frames", type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if hashlib.sha256(MODEL.read_bytes()).hexdigest() != MODEL_SHA:
        raise ValueError("Panna Court GLB SHA-256 mismatch")
    floor_parts = load_meshes(STUDIO / "components/assets-blender/p1-surface.json", FLOOR_SHA)
    args.frames.mkdir(parents=True, exist_ok=True)
    if any(args.frames.iterdir()):
        parser.error("--frames must be empty")

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(MODEL))
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    structure_objects = [obj for obj in scene.objects if obj.type == "MESH"]
    goals = sorted((obj for obj in structure_objects if obj.get("group") == "goals"), key=lambda obj: obj.name)
    if len(structure_objects) != 142 or len(goals) != 2:
        raise ValueError("Expected 142 Studio parts including two goal frames")
    import_meshes(floor_parts)
    bpy.context.view_layer.update()
    structure = geometry_tree(structure_objects)
    floor = scene.objects["floor"]
    floor_z = max((floor.matrix_world @ v.co).z for v in floor.data.vertices)
    floor.color = (0.32, 0.41, 0.27, 1)
    scene.objects["floor-edge"].color = (0.20, 0.22, 0.18, 1)
    for obj in structure_objects:
        obj.color = (0.28, 0.32, 0.38, 1) if obj.get("group") == "panels" else (0.10, 0.12, 0.15, 1)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=RADIUS)
    ball = bpy.context.object
    ball.name = "Diagnostic panna ball"
    ball.color = (1.0, 0.59, 0.055, 1.0)
    for polygon in ball.data.polygons:
        polygon.use_smooth = True

    report = []
    for index, goal in enumerate(goals):
        side = goal["sourceId"].split("_")[2]
        header = next(obj for obj in structure_objects if obj.get("sourceId") == f"K4_header_{side}_frame_body")
        origin, measurement = measure_goal(goal, header, floor_z)
        start = 1 + index * FRAMES
        measurement["minimum_structure_clearance_m"] = insert_roll(ball, goal, origin, start, structure)
        aim_camera(scene, origin, start)
        report.append(measurement)
    for curve in ball.animation_data.action.fcurves:
        for key in curve.keyframe_points:
            key.interpolation = "LINEAR"

    scene.frame_start, scene.frame_end = 1, FRAMES * 2
    scene.frame_set(1)
    scene.render.fps = 30
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.render.resolution_x, scene.render.resolution_y = 960, 540
    scene.render.resolution_percentage = 100
    scene.display.shading.color_type = "OBJECT"
    scene.display.render_aa = "FXAA"
    scene.display.shading.show_shadows = False
    scene.display.shading.show_cavity = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(args.frames.resolve() / "frame-")
    print(json.dumps({"pilot": "GF-PILOT-002", "floor_top_m": floor_z, "goals": report,
                      "ball_diameter_m": 2 * RADIUS, "publishApproved": False}), flush=True)
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    main()
