# MES Forma — Blender 2.80 model generator
# Run from Blender 2.80: Scripting > Open > Run Script.
# Input: Images/MES-Iran-Outline.svg (same repository)
# Output: MES-3D-Brand.blend beside this script.

import bpy
import os
import math
from mathutils import Vector

# --------------------------- Configuration ---------------------------
MAP_SVG = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "MES-Iran-Outline.svg")
OUTPUT_BLEND = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "MES-3D-Brand.blend")

MAP_WIDTH = 12.0
MAP_DEPTH = 0.34
MAP_BEVEL = 0.10
TEXT_EXTRUDE = 0.16
TEXT_BEVEL = 0.025

# --------------------------- Scene setup -----------------------------
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

for datablocks in (bpy.data.curves, bpy.data.meshes, bpy.data.materials,
                   bpy.data.cameras, bpy.data.lights):
    # Keep datablocks cleanup conservative for Blender 2.80 compatibility.
    pass

def material(name, color, metallic=0.0, roughness=0.35):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (color[0], color[1], color[2], 1.0)
    mat.metallic = metallic
    mat.roughness = roughness
    return mat

mat_map = material("MES | Graphite enamel", (0.025, 0.055, 0.10), 0.55, 0.28)
mat_edge = material("MES | Titanium", (0.42, 0.52, 0.60), 0.82, 0.24)
mat_cyan = material("MES | Electric cyan", (0.015, 0.42, 0.82), 0.65, 0.22)
mat_copper = material("MES | Copper traces", (0.72, 0.30, 0.10), 0.78, 0.23)
mat_text = material("MES | Satin silver lettering", (0.72, 0.80, 0.86), 0.82, 0.20)

# --------------------------- Iran silhouette ------------------------
if not os.path.isfile(MAP_SVG):
    raise RuntimeError("Cannot find input SVG: " + MAP_SVG)

bpy.ops.import_curve.svg(filepath=MAP_SVG)
imported = [o for o in bpy.context.selected_objects if o.type == 'CURVE']
if not imported:
    raise RuntimeError("The SVG importer did not create curve objects.")

# Scale the imported outline uniformly to a known width and center it.
bpy.context.view_layer.objects.active = imported[0]
bpy.ops.object.select_all(action='DESELECT')
for obj in imported:
    obj.select = True
bpy.context.scene.objects.active = imported[0]
bpy.ops.object.join()
iran = bpy.context.scene.objects.active
iran.name = "MES_Iran_Raised_Base"
iran.data.name = "MES_Iran_Outline_Curve"
iran.data.dimensions = '2D'
iran.data.fill_mode = 'BOTH'
iran.data.extrude = MAP_DEPTH
iran.data.bevel_depth = MAP_BEVEL
iran.data.bevel_resolution = 3

# Apply uniform scale using the actual imported SVG dimensions.
bpy.context.view_layer.update()
if iran.dimensions.x <= 0 or iran.dimensions.y <= 0:
    raise RuntimeError("Imported SVG has invalid dimensions.")
scale = MAP_WIDTH / iran.dimensions.x
iran.scale = (scale, scale, scale)
bpy.context.view_layer.update()
iran.location.x -= iran.dimensions.x * 0.5
iran.location.y -= iran.dimensions.y * 0.5
iran.location.z = 0.0
iran.data.materials.append(mat_map)

# Convert the extruded curve to mesh so it can be exported to mesh formats.
bpy.ops.object.select_all(action='DESELECT')
iran.select = True
bpy.context.view_layer.objects.active = iran
bpy.ops.object.convert(target='MESH')
iran = bpy.context.object
iran.name = "MES_Iran_Extruded_Mesh"

# --------------------------- Raised 3D typography -------------------
def add_text(name, body, location, size, material_ref, align='CENTER'):
    curve = bpy.data.curves.new(name + "_Geometry", type='FONT')
    curve.body = body
    curve.align_x = align
    curve.align_y = 'CENTER'
    curve.size = size
    curve.extrude = TEXT_EXTRUDE
    curve.bevel_depth = TEXT_BEVEL
    curve.bevel_resolution = 3
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.data.materials.append(material_ref)
    return obj

# Main acronym and complete brand name are separate raised solids.
add_text("MES_Main_Letters", "MES", (0.0, 0.25, MAP_DEPTH + 0.12),
         2.35, mat_text)
add_text("MES_Brand_Line_1", "MEMAR ELECTRONIC", (0.0, -1.15, MAP_DEPTH + 0.12),
         0.66, mat_text)
add_text("MES_Brand_Line_2", "SANAT (MES)", (0.0, -1.95, MAP_DEPTH + 0.12),
         0.68, mat_cyan)

# --------------------------- Raised PCB routes ----------------------
def add_trace(name, points, radius=0.045, mat=mat_copper):
    curve = bpy.data.curves.new(name + "_Path", type='CURVE')
    curve.dimensions = '3D'
    curve.resolution_u = 2
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    spline = curve.splines.new('POLY')
    spline.points.add(len(points) - 1)
    for p, co in zip(spline.points, points):
        p.co = (co[0], co[1], MAP_DEPTH + 0.055, 1.0)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.scene.objects.link(obj)
    obj.data.materials.append(mat)
    return obj

# Decorative routes are deliberately placed around the lettering zone.
# Adjust these coordinates after inspecting the first Blender preview.
add_trace("PCB_Trace_Left", [(-4.3, 1.5), (-3.5, 1.5), (-3.0, 1.0),
                             (-2.4, 1.0), (-2.0, 0.6)])
add_trace("PCB_Trace_Right", [(4.3, 1.3), (3.6, 1.3), (3.1, 0.8),
                              (2.7, 0.8), (2.3, 0.4)])
add_trace("PCB_Trace_Lower", [(-3.8, -2.7), (-3.0, -2.7), (-2.5, -2.3),
                              (2.5, -2.3), (3.1, -2.7), (3.8, -2.7)])

# Small raised circular terminal pads.
def add_pad(name, location, radius=0.12):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius,
        depth=0.10, location=(location[0], location[1], MAP_DEPTH + 0.08))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat_copper)
    bevel = obj.modifiers.new("Soft machined edge", 'BEVEL')
    bevel.width = 0.035
    bevel.segments = 3
    obj.modifiers.new("Weighted corner normals", 'WEIGHTED_NORMAL')
    return obj

for i, xy in enumerate([(-4.3, 1.5), (4.3, 1.3), (-3.8, -2.7), (3.8, -2.7)]):
    add_pad("PCB_Terminal_%02d" % (i + 1), xy)

# --------------------------- Camera and lighting --------------------
bpy.ops.object.camera_add(location=(0.0, -13.5, 15.5))
camera = bpy.context.object
camera.name = "MES_Presentation_Camera"
target = Vector((0.0, 0.0, 0.0))
direction = target - camera.location
camera.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
camera.data.lens = 48
bpy.context.scene.camera = camera

def area_light(name, location, energy, size):
    bpy.ops.object.light_add(type='AREA', location=location)
    lamp = bpy.context.object
    lamp.name = name
    lamp.data.energy = energy
    lamp.data.size = size
    lamp.rotation_euler = (Vector((0, 0, 0)) - lamp.location).to_track_quat('-Z', 'Y').to_euler()

area_light("MES_Key_Light", (1.0, -5.0, 10.0), 1500, 7.0)
area_light("MES_Fill_Light", (-7.0, 2.0, 6.0), 900, 6.0)
area_light("MES_Rim_Light", (5.0, 5.0, 8.0), 1200, 5.0)

scene = bpy.context.scene
scene.render.engine = 'BLENDER_WORKBENCH'
scene.render.resolution_x = 1280
scene.render.resolution_y = 960
scene.render.resolution_percentage = 75
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                     "MES-3D-Preview.png")
scene.world.color = (0.018, 0.025, 0.04)

# Save editable native project. Rendering is optional on older hardware.
bpy.ops.wm.save_as_mainfile(filepath=OUTPUT_BLEND)
print("MES 3D scene saved:", OUTPUT_BLEND)
print("Next: inspect text fit and refine PCB routes against the official logo.")
