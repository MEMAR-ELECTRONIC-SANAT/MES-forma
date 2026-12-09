# MES Forma — Blender 2.80 3D brand scene generator
# Run in Blender 2.80: Scripting workspace > Open > Run Script.
# Keep the repository folder structure intact.
# Input: ../Images/MES-Iran-Outline.svg
# Output: MES-3D-Brand.blend (beside this script)

import bpy
import os
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
MAP_SVG = os.path.normpath(os.path.join(HERE, "..", "Images", "MES-Iran-Outline.svg"))
OUTPUT_BLEND = os.path.join(HERE, "MES-3D-Brand.blend")

# Dimensions are in Blender units; 12 units = 120 mm when exported at 10 mm/unit.
MAP_WIDTH = 12.0
MAP_DEPTH = 0.42
MAP_BEVEL = 0.075
LETTER_EXTRUDE = 0.18
LETTER_BEVEL = 0.025
TEXT_Z = MAP_DEPTH + 0.10
TRACE_Z = MAP_DEPTH + 0.055

# Clear scene.
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

def make_material(name, rgb, metallic, roughness):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (rgb[0], rgb[1], rgb[2], 1.0)
    if hasattr(mat, "metallic"):
        mat.metallic = metallic
        mat.roughness = roughness
    return mat

MAT_GRAPHITE = make_material("MES | Graphite enamel", (0.025, 0.055, 0.10), 0.55, 0.28)
MAT_SILVER = make_material("MES | Brushed titanium", (0.62, 0.72, 0.80), 0.82, 0.22)
MAT_CYAN = make_material("MES | MES electric blue", (0.015, 0.38, 0.78), 0.68, 0.22)
MAT_COPPER = make_material("MES | Copper PCB", (0.72, 0.30, 0.10), 0.80, 0.24)

# Import the standalone Iran vector.
if not os.path.isfile(MAP_SVG):
    raise RuntimeError("Iran outline SVG not found: " + MAP_SVG)

bpy.ops.object.select_all(action='DESELECT')
bpy.ops.import_curve.svg(filepath=MAP_SVG)
curves = [o for o in bpy.context.selected_objects if o.type == 'CURVE']
if not curves:
    raise RuntimeError("SVG import produced no curve objects.")

bpy.ops.object.select_all(action='DESELECT')
for obj in curves:
    obj.select = True
bpy.context.view_layer.objects.active = curves[0]
if len(curves) > 1:
    bpy.ops.object.join()
iran = bpy.context.view_layer.objects.active
iran.name = "MES_Iran_Raised_Base"
iran.data.name = "MES_Iran_Outline"
iran.data.dimensions = '2D'
iran.data.fill_mode = 'BOTH'
iran.data.extrude = MAP_DEPTH
iran.data.bevel_depth = MAP_BEVEL
iran.data.bevel_resolution = 3

bpy.context.view_layer.update()
if iran.dimensions.x <= 0.0:
    raise RuntimeError("Imported Iran outline has zero width.")
factor = MAP_WIDTH / iran.dimensions.x
iran.scale = (factor, factor, factor)
bpy.context.view_layer.update()
# Center using the evaluated dimensions and object origin.
iran.location.x = -iran.dimensions.x * 0.5
iran.location.y = -iran.dimensions.y * 0.5
iran.location.z = 0.0
iran.data.materials.append(MAT_GRAPHITE)

# Convert the base to a mesh. Keep bevel geometry on the outer edge.
bpy.ops.object.select_all(action='DESELECT')
iran.select = True
bpy.context.view_layer.objects.active = iran
bpy.ops.object.convert(target='MESH')
iran = bpy.context.object
iran.name = "MES_Iran_Extruded_Mesh"

# Create raised text, then fit each line to a maximum width.
def add_raised_text(name, body, y, nominal_size, mat, max_width):
    data = bpy.data.curves.new(name + "_Font", type='FONT')
    data.body = body
    data.align_x = 'CENTER'
    data.align_y = 'CENTER'
    data.size = nominal_size
    data.extrude = LETTER_EXTRUDE
    data.bevel_depth = LETTER_BEVEL
    data.bevel_resolution = 3
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.location = (0.0, y, TEXT_Z)
    obj.data.materials.append(mat)
    bpy.context.view_layer.update()
    if obj.dimensions.x > max_width:
        k = max_width / obj.dimensions.x
        obj.scale = (k, k, k)
    return obj

# Layout uses the central/lower region of the Iran silhouette.
# The complete legal brand wording is represented as raised geometry.
add_raised_text("MES_Large_Raised_Letters", "MES", 1.10, 2.55, MAT_SILVER, 7.2)
add_raised_text("MES_Brand_Raised_Line_1", "MEMAR ELECTRONIC", -1.05, 0.78, MAT_SILVER, 8.6)
add_raised_text("MES_Brand_Raised_Line_2", "SANAT (MES)", -1.92, 0.78, MAT_CYAN, 6.2)

# Raised PCB tracks around the typography. These are separate editable curves.
def add_trace(name, points, radius=0.045):
    data = bpy.data.curves.new(name + "_Curve", type='CURVE')
    data.dimensions = '3D'
    data.resolution_u = 2
    data.bevel_depth = radius
    data.bevel_resolution = 3
    spline = data.splines.new('POLY')
    spline.points.add(len(points) - 1)
    for point, xy in zip(spline.points, points):
        point.co = (xy[0], xy[1], TRACE_Z, 1.0)
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(MAT_COPPER)
    return obj

add_trace("PCB_Trace_West", [(-4.65, 2.70), (-3.95, 2.70), (-3.55, 2.30),
                             (-3.05, 2.30), (-2.70, 1.95)])
add_trace("PCB_Trace_East", [(4.65, 2.45), (3.95, 2.45), (3.55, 2.05),
                             (3.05, 2.05), (2.70, 1.72)])
add_trace("PCB_Trace_South_West", [(-4.25, -2.80), (-3.55, -2.80),
                                   (-3.15, -2.42), (-2.75, -2.42)])
add_trace("PCB_Trace_South_East", [(4.25, -2.80), (3.55, -2.80),
                                   (3.15, -2.42), (2.75, -2.42)])

def add_terminal(name, xy, radius=0.12):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=0.12,
        location=(xy[0], xy[1], TRACE_Z + 0.025))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(MAT_COPPER)
    bevel = obj.modifiers.new("Terminal edge radius", 'BEVEL')
    bevel.width = 0.025
    bevel.segments = 3
    obj.modifiers.new("Terminal normals", 'WEIGHTED_NORMAL')
    return obj

for index, xy in enumerate([(-4.65, 2.70), (4.65, 2.45),
                            (-4.25, -2.80), (4.25, -2.80)]):
    add_terminal("PCB_Terminal_%02d" % (index + 1), xy)

# Camera and lights are included for a later rendered preview.
bpy.ops.object.camera_add(location=(0.0, -13.5, 15.5))
camera = bpy.context.object
camera.name = "MES_Presentation_Camera"
direction = Vector((0.0, 0.0, 0.0)) - camera.location
camera.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
camera.data.lens = 48
bpy.context.scene.camera = camera

def add_area_light(name, location, energy, size):
    bpy.ops.object.light_add(type='AREA', location=location)
    light = bpy.context.object
    light.name = name
    light.data.energy = energy
    light.data.shape = 'DISK'
    light.data.size = size
    light.rotation_euler = (Vector((0.0, 0.0, 0.0)) - light.location).to_track_quat('-Z', 'Y').to_euler()

add_area_light("MES_Key_Light", (1.0, -5.0, 10.0), 1400, 7.0)
add_area_light("MES_Fill_Light", (-7.0, 2.0, 6.0), 850, 6.0)
add_area_light("MES_Rim_Light", (5.0, 5.0, 8.0), 1100, 5.0)

scene = bpy.context.scene
scene.render.engine = 'BLENDER_WORKBENCH'
scene.render.resolution_x = 1280
scene.render.resolution_y = 960
scene.render.resolution_percentage = 60
scene.display.shading.light = 'STUDIO'
scene.display.shading.color_type = 'MATERIAL'
scene.display.shading.show_shadows = True
scene.display.shading.show_cavity = True
scene.display.shading.cavity_type = 'BOTH'
scene.display.shading.curvature_ridge_factor = 1.3
scene.display.shading.curvature_valley_factor = 1.0
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = os.path.join(HERE, "MES-3D-Preview.png")

# Save the editable scene; no automatic render on low-resource computers.
bpy.ops.wm.save_as_mainfile(filepath=OUTPUT_BLEND)
print("MES 3D scene saved:", OUTPUT_BLEND)
print("Base, raised lettering, and PCB routes are separate editable objects.")
