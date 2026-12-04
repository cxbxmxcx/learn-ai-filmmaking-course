import bpy, os, math
from mathutils import Vector

# ---- SET THIS ------------------------------------------------------
OUT_DIR = r"C:\greybox_renders"          # set this to a folder of yours
# --------------------------------------------------------------------

# Camera table: location, look-at point, focal length (mm).
# Car table: centre, nose-down tilt in degrees. Tweak these to reframe.
ROWS = {
    "row25_takeoff": dict(
        cam=(14.0, 1.0, 9.5), look=(-2.0, 2.0, 12.5), lens=28,
        car=(-2.5, -2.5, 12.7), tilt=0),
    "row26_air": dict(
        cam=(6.0, -32.0, 11.0), look=(6.0, 0.0, 10.0), lens=28,
        car=(6.0, 0.0, 12.6), tilt=8),
    "row27_landing": dict(
        cam=(36.0, 3.0, 9.6), look=(15.0, 2.0, 10.2), lens=28,
        car=(17.0, -2.5, 10.4), tilt=6),
}

GREY_GROUND = (0.18, 0.18, 0.18, 1)
GREY_A      = (0.50, 0.50, 0.50, 1)   # takeoff car park
GREY_B      = (0.62, 0.62, 0.62, 1)   # landing car park
GREY_WALL   = (0.40, 0.40, 0.40, 1)   # parapets and kerbs
ORANGE      = (1.00, 0.35, 0.02, 1)

scene = bpy.context.scene

# Clear the scene
for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)

# One shared unit cube mesh, scaled per object
cube = bpy.data.meshes.new("UnitCube")
v = [(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]
f = [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)]
cube.from_pydata(v, [], f)
cube.update()

def box(name, center, dims, color):
    ob = bpy.data.objects.new(name, cube)
    ob.location = center
    ob.scale = dims
    ob.color = color
    scene.collection.objects.link(ob)
    return ob

# Ground (the gap floor)
box("Ground", (0, 0, -0.1), (160, 90, 0.2), GREY_GROUND)

# Car park A: takeoff, open top deck at z=12, x from -36 to 0
box("ParkA", (-18, 0, 6), (36, 20, 12), GREY_A)
box("A_kerb", (-0.2, 0, 12.15), (0.4, 20, 0.3), GREY_WALL)
box("A_side1", (-18, 9.8, 12.45), (36, 0.4, 0.9), GREY_WALL)
box("A_side2", (-18, -9.8, 12.45), (36, 0.4, 0.9), GREY_WALL)
box("A_back", (-35.8, 0, 12.45), (0.4, 20, 0.9), GREY_WALL)

# Car park B: landing, open roof at z=9 (one level lower), x from 12 to 44
box("ParkB", (28, 0, 4.5), (32, 20, 9), GREY_B)
box("B_kerb", (12.2, 0, 9.15), (0.4, 20, 0.3), GREY_WALL)
box("B_side1", (28, 9.8, 9.45), (32, 0.4, 0.9), GREY_WALL)
box("B_side2", (28, -9.8, 9.45), (32, 0.4, 0.9), GREY_WALL)
box("B_far", (43.8, 0, 9.45), (0.4, 20, 0.9), GREY_WALL)

# The gap is x = 0 to 12 (12 m), open down to the ground.

# Car: plain orange box, 4.0 x 1.8 x 1.4 m, nose towards +x
car = box("Car", (0, 0, 0), (4.0, 1.8, 1.4), ORANGE)

# Cameras, one per row
cams = {}
for name, r in ROWS.items():
    cd = bpy.data.cameras.new(name)
    cd.lens = r["lens"]
    cd.clip_end = 500
    co = bpy.data.objects.new(name, cd)
    scene.collection.objects.link(co)
    co.location = r["cam"]
    d = Vector(r["look"]) - Vector(r["cam"])
    co.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cams[name] = co

# Render settings: plain grey, Workbench
scene.render.engine = 'BLENDER_WORKBENCH'
scene.render.resolution_x = 1672
scene.render.resolution_y = 941
scene.render.resolution_percentage = 100
scene.render.film_transparent = False
scene.render.image_settings.file_format = 'PNG'
scene.view_settings.view_transform = 'Standard'
sh = scene.display.shading
sh.light = 'STUDIO'
sh.color_type = 'OBJECT'
sh.show_shadows = True
sh.show_cavity = False
world = bpy.data.worlds.new("GreyWorld")
world.color = (0.35, 0.35, 0.38)
scene.world = world

os.makedirs(OUT_DIR, exist_ok=True)

for name, r in ROWS.items():
    car.location = r["car"]
    car.rotation_euler = (0, math.radians(r["tilt"]), 0)  # + = nose down
    scene.camera = cams[name]
    scene.render.filepath = os.path.join(OUT_DIR, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("Wrote", scene.render.filepath)
