"""Small Blender background-mode smoke test.

This deliberately creates a simple stylised environment blockout. It is not a
final episode scene, character model, or culturally approved Yoruba set.
Run with Blender in background mode and pass an output path as argv after '--'.
"""
import bpy
import math
import os
import sys
from mathutils import Vector

def output_path():
    args = sys.argv
    if "--" in args:
        extra = args[args.index("--") + 1:]
        if extra:
            return os.path.abspath(extra[0])
    return os.path.abspath("renders/african_legends_smoke_test.mp4")

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

def material(name, color, roughness=0.8):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.roughness = roughness
    return mat

earth = material("Warm earth", (0.30, 0.12, 0.055))
wall = material("Clay walls", (0.55, 0.27, 0.12))
roof = material("Thatched roof", (0.20, 0.075, 0.025))
leaf = material("Deep green foliage", (0.08, 0.22, 0.08))
gold = material("Warm sunlight", (0.95, 0.55, 0.20))

bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
ground = bpy.context.object
ground.name = "Environment ground"
ground.data.materials.append(earth)

def cube(name, loc, scale, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    return obj

# Simple village blockout: house masses and pitched roof silhouettes.
for x, y in [(-4, 4), (4, 6), (-5, -3), (5, -4)]:
    cube("House clay wall blockout", (x, y, 1.25), (3.0, 2.6, 2.5), wall)
    roof_obj = cube("Roof mass blockout", (x, y, 2.85), (3.5, 3.0, 0.45), roof)
    roof_obj.rotation_euler[1] = math.radians(8)

# Trees as trunk plus stylised canopy clusters.
for x, y in [(-8, 0), (8, 1)]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.28, depth=3.2, location=(x, y, 1.6))
    trunk = bpy.context.object
    trunk.name = "Tree trunk blockout"
    trunk.data.materials.append(roof)
    for dx, dy, dz, radius in [(0, 0, 3.4, 1.5), (0.8, 0, 3.2, 1.1), (-0.8, 0.1, 3.1, 1.0)]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=radius,
                                             location=(x+dx, y+dy, dz))
        canopy = bpy.context.object
        canopy.name = "Tree canopy blockout"
        canopy.data.materials.append(leaf)

# Market table and simple produce placeholders.
cube("Market table", (0, 1.5, 0.8), (3.0, 1.0, 0.18), roof)
for i in range(5):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.22,
                                         location=(-1.0 + i*0.48, 1.5, 1.05))
    bpy.context.object.name = "Fruit placeholder"
    bpy.context.object.data.materials.append(gold)

# Camera animation: smooth forward tracking through the settlement.
bpy.ops.object.camera_add(location=(0, -13, 5.0))
camera = bpy.context.object
camera.name = "Tracking camera"
bpy.context.scene.camera = camera
camera.data.lens = 32
for frame, y in [(1, -13), (72, -5)]:
    camera.location.y = y
    camera.rotation_euler = (math.radians(76), 0, 0)
    camera.keyframe_insert(data_path="location", frame=frame)
    camera.keyframe_insert(data_path="rotation_euler", frame=frame)

# Lighting.
bpy.ops.object.light_add(type="AREA", location=(0, -4, 12))
key = bpy.context.object
key.name = "Large soft key"
key.data.energy = 1800
key.data.shape = "DISK"
key.data.size = 10
key.rotation_euler = (math.radians(20), 0, math.radians(15))

scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.render.resolution_x = 540
scene.render.resolution_y = 960
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 72
scene.world.color = (0.08, 0.08, 0.08)
scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.filepath = output_path()
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.camera.data.dof.use_dof = False

# Use linear interpolation for a predictable smoke-test camera move.
for obj in bpy.data.objects:
    if obj.animation_data and obj.animation_data.action:
        for fc in obj.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"

os.makedirs(os.path.dirname(scene.render.filepath) or ".", exist_ok=True)
print("Configured African Legends smoke-test scene:", scene.render.filepath)
bpy.ops.render.render(animation=True)
