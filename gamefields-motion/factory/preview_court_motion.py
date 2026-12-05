"""Render a diagnostic basketball bounce on the calibrated Studio court."""
import argparse
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

FPS = 30
CYCLES = 3
GRAVITY = 9.81
RADIUS = 0.12


def configure_camera(scene):
    bpy.ops.object.camera_add(location=(11, -16, 16))
    camera = bpy.context.object
    camera.rotation_euler = (Vector((0, 0, 0.5)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 26
    scene.camera = camera


def animate_ball(floor_z, rim_center):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=RADIUS)
    ball = bpy.context.object
    ball.name = "Diagnostic basketball"
    ball.color = (1.0, 0.24, 0.035, 1)
    for polygon in ball.data.polygons:
        polygon.use_smooth = True

    # A one-second ballistic arc between floor contacts at each whole second.
    # This repeatable diagnostic uses ideal elastic impacts.
    for index in range(FPS * CYCLES + 1):
        phase = (index % FPS) / FPS
        height = GRAVITY * phase * (1 - phase) / 2
        ball.location = (rim_center.x + 0.8, rim_center.y - 1.4, floor_z + RADIUS + height)
        ball.keyframe_insert(data_path="location", frame=index + 1)
    for curve in ball.animation_data.action.fcurves:
        for key in curve.keyframe_points:
            key.interpolation = "LINEAR"
    return ball


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--court", type=Path, required=True)
    parser.add_argument("--frames", type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    args.frames.mkdir(parents=True, exist_ok=True)
    if any(args.frames.iterdir()):
        parser.error("--frames must be empty")

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(args.court.resolve()))
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    bpy.context.view_layer.update()
    floor = scene.objects["floor"]
    rim = scene.objects["sport-0-basketball-rim"]
    floor_z = max((floor.matrix_world @ vertex.co).z for vertex in floor.data.vertices)
    rim_center = sum((rim.matrix_world @ Vector(corner) for corner in rim.bound_box), Vector()) / 8
    for obj in scene.objects:
        group = obj.get("studio_group")
        obj.color = {
            "floor": (0.18, 0.32, 0.56, 1),
            "surface-edge": (0.11, 0.14, 0.19, 1),
            "equipment-rim": (0.92, 0.30, 0.14, 1),
            "equipment-board": (0.84, 0.86, 0.89, 1),
            "equipment-net": (0.76, 0.79, 0.81, 1),
        }.get(group, (0.29, 0.32, 0.36, 1))

    ball = animate_ball(floor_z, rim_center)
    heights = []
    for frame in range(1, FPS * CYCLES + 2):
        scene.frame_set(frame)
        heights.append(ball.location.z - RADIUS - floor_z)
    if (min(heights) < -1e-6 or
            not math.isclose(max(heights), GRAVITY / 8, abs_tol=1e-6) or
            not math.isclose(heights[0], heights[-1], abs_tol=1e-6)):
        raise ValueError("Invalid floor contact, apex or loop position")

    configure_camera(scene)
    scene.frame_start = 1
    scene.frame_end = FPS * CYCLES
    scene.render.fps = FPS
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.render.resolution_x = 960
    scene.render.resolution_y = 540
    scene.render.resolution_percentage = 100
    scene.display.shading.color_type = "OBJECT"
    scene.display.shading.show_shadows = True
    scene.display.shading.show_cavity = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(args.frames.resolve() / "frame-")
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    main()
