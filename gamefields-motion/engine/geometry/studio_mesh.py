"""Import a versioned Gamefields Studio mesh and verify its GLB round trip."""
import argparse
import hashlib
import json
import math
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import bpy


def load_meshes(source, expected_sha256):
    data = source.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != expected_sha256:
        raise ValueError(f"SHA-256 mismatch: expected {expected_sha256}, got {digest}")
    return validate_meshes(json.loads(data))


def validate_meshes(meshes):
    if not isinstance(meshes, list) or not meshes:
        raise ValueError("Expected a non-empty Studio mesh list")
    names = set()
    for part in meshes:
        name = part["id"]
        if not isinstance(name, str) or not name or name in names:
            raise ValueError(f"Invalid or duplicate mesh id: {name!r}")
        names.add(name)
        vertices = part["v"]
        for field, width in (("v", 3), ("uv", 2)):
            rows = part[field]
            if not rows or any(
                len(row) != width or any(type(value) not in (int, float) or not math.isfinite(value) for value in row)
                for row in rows
            ):
                raise ValueError(f"{name}: invalid {field}")
        if len(part["uv"]) != len(vertices):
            raise ValueError(f"{name}: UV count differs from vertex count")
        faces = part["f"]
        if not faces or any(
            len(face) != 3 or len(set(face)) != 3
            or any(type(index) is not int or not 0 <= index < len(vertices) for index in face)
            for face in faces
        ):
            raise ValueError(f"{name}: invalid face indices")
    return meshes


def to_z_up(vertex):
    x, y, z = vertex
    return (x, -z, y)


def import_meshes(parts):
    for part in parts:
        name = part["id"]
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata([to_z_up(vertex) for vertex in part["v"]], [], part["f"])
        if mesh.validate():
            raise ValueError(f"{name}: Blender changed the source topology")
        mesh.update()
        uv_layer = mesh.uv_layers.new()
        for loop, uv in zip(mesh.loops, uv_layer.data, strict=True):
            uv.uv = part["uv"][loop.vertex_index]
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.scene.collection.objects.link(obj)
        obj["studio_group"] = part["group"]


def triangle_signature(points):
    # Cyclic rotations preserve the direction of the face normal.
    return min(points[i:] + points[:i] for i in range(3))


def validate_roundtrip(parts):
    from collections import Counter

    objects = {obj.name: obj for obj in bpy.context.scene.objects}
    if objects.keys() != {part["id"] for part in parts}:
        raise ValueError("GLB object IDs differ from source IDs")
    report = {}
    for part in parts:
        name = part["id"]
        obj = objects[name]
        mesh = obj.data
        uv_layer = mesh.uv_layers.active
        if obj.get("studio_group") != part["group"] or uv_layer is None:
            raise ValueError(f"{name}: GLB lost metadata or UVs")
        # Blender and GLB use float32. Compare positions and UVs at 10 µm
        # and permit the exporter to split vertices along mesh seams.
        def point(position, uv):
            return tuple(round(value, 5) for value in (*position, *uv))

        source = [point(to_z_up(v), uv) for v, uv in zip(part["v"], part["uv"], strict=True)]
        expected = Counter(triangle_signature(tuple(source[index] for index in face)) for face in part["f"])
        actual = Counter(
            triangle_signature(tuple(
                point(obj.matrix_world @ mesh.vertices[mesh.loops[index].vertex_index].co, uv_layer.data[index].uv)
                for index in face.loop_indices
            ))
            for face in mesh.polygons
        )
        if any(len(face.vertices) != 3 for face in mesh.polygons) or actual != expected:
            raise ValueError(f"{name}: GLB changed triangle geometry, winding or UVs")
        coordinates = list(zip(*(obj.matrix_world @ vertex.co for vertex in mesh.vertices)))
        report[name] = {
            "triangles": len(mesh.polygons),
            "bounds_blender_m": [[round(min(axis), 6), round(max(axis), 6)] for axis in coordinates],
        }
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--output", type=Path, required=True, help="Output .glb path")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if args.output.suffix.lower() != ".glb":
        parser.error("--output must end in .glb")
    parts = load_meshes(args.source, args.sha256)
    report = export_verified(parts, args.output)
    print(json.dumps({"source_sha256": args.sha256, "publishApproved": False, "meshes": report}))


def export_verified(parts, output, check=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    import_meshes(parts)
    with TemporaryDirectory(dir=output.parent) as temp_dir:
        candidate = Path(temp_dir) / output.name
        bpy.ops.export_scene.gltf(filepath=str(candidate), export_format="GLB", export_extras=True)
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.gltf(filepath=str(candidate))
        report = validate_roundtrip(parts)
        if check is not None:
            check(report)
        candidate.replace(output)
    return report


if __name__ == "__main__":
    main()
