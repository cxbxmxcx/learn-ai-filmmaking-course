import bpy, os, math
from mathutils import Vector

# ---- SET THIS ------------------------------------------------------
OUT_DIR = r"C:\greybox_renders"          # set this to a folder of yours
# --------------------------------------------------------------------
# Car faces +Y. Camera looks +Y, so screen left = -X (driver), right = +X.

CAM_LOC  = (0.0, -1.2, 1.25)   # moved back and up by hand: the seat backs filled the frame
CAM_LOOK = (0.1, 1.0, 0.95)
CAM_LENS = 22

TRIM  = (0.40, 0.40, 0.40, 1)
DASH  = (0.30, 0.30, 0.30, 1)
SEAT  = (0.45, 0.45, 0.45, 1)
FLOOR = (0.35, 0.35, 0.35, 1)
GROUND= (0.18, 0.18, 0.18, 1)
ROSA  = (0.78, 0.78, 0.78, 1)
VIC   = (0.55, 0.55, 0.55, 1)

scene = bpy.context.scene
for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)

cube = bpy.data.meshes.new("UnitCube")
v = [(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]
f = [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)]
cube.from_pydata(v, [], f); cube.update()

def box(name, c, dims, color, rot=(0, 0, 0)):
    ob = bpy.data.objects.new(name, cube)
    ob.location = c
    ob.scale = dims
    ob.rotation_euler = rot
    ob.color = color
    scene.collection.objects.link(ob)
    return ob

def limb(name, p0, p1, t, color):
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    return box(name, (p0 + p1) / 2, (t, t, d.length), color,
               d.to_track_quat('Z', 'Y').to_euler())

def torus(name, c, R, r, rot, color, seg=28, ring=8):
    verts, faces = [], []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for j in range(ring):
            b = 2 * math.pi * j / ring
            verts.append(((R + r*math.cos(b)) * math.cos(a),
                          (R + r*math.cos(b)) * math.sin(a),
                          r * math.sin(b)))
    for i in range(seg):
        for j in range(ring):
            a0, a1 = i*ring + j, ((i+1) % seg)*ring + j
            b0, b1 = i*ring + (j+1) % ring, ((i+1) % seg)*ring + (j+1) % ring
            faces.append((a0, a1, b1, b0))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces); me.update()
    ob = bpy.data.objects.new(name, me)
    ob.location = c; ob.rotation_euler = rot; ob.color = color
    scene.collection.objects.link(ob)

def doll(p, color, hips, neck, head, rot, sh_l, el_l, hd_l, sh_r, el_r, hd_r,
         hp_l, kn_l, ft_l, hp_r, kn_r, ft_r):
    H, N = Vector(hips), Vector(neck)
    box(p+"_pelvis", H, (0.34, 0.2, 0.16), color, rot)
    box(p+"_torso", (H + N) / 2, (0.34, 0.2, 0.5), color, rot)
    box(p+"_head", head, (0.2, 0.2, 0.22), color, rot)
    for tag, a, b, c in (("armL", sh_l, el_l, hd_l), ("armR", sh_r, el_r, hd_r)):
        limb(p+"_"+tag+"1", a, b, 0.07, color)
        limb(p+"_"+tag+"2", b, c, 0.06, color)
        box(p+"_hand_"+tag, c, (0.1, 0.1, 0.04), color)
    for tag, a, b, c in (("legL", hp_l, kn_l, ft_l), ("legR", hp_r, kn_r, ft_r)):
        limb(p+"_"+tag+"1", a, b, 0.12, color)
        limb(p+"_"+tag+"2", b, c, 0.10, color)

# ---- Car interior ---------------------------------------------------
box("Ground", (0, 0, -0.05), (30, 30, 0.1), GROUND)
box("Floor", (0, 0.4, 0.25), (1.7, 2.4, 0.05), FLOOR)
box("Dashboard", (0, 1.25, 0.8), (1.7, 0.3, 0.3), DASH)
box("Console", (0, 0.5, 0.4), (0.18, 0.9, 0.3), SEAT)
for tag, x in (("L", -0.4), ("R", 0.4)):
    box("SeatBase"+tag, (x, 0.5, 0.5), (0.5, 0.5, 0.12), SEAT)
    box("SeatBack"+tag, (x, 0.27, 0.76), (0.5, 0.1, 0.45), SEAT)
    box("Headrest"+tag, (x, 0.27, 1.02), (0.22, 0.1, 0.12), SEAT)
for tag, x in (("L", -0.8), ("R", 0.8)):
    box("Apillar"+tag, (x, 1.35, 1.2), (0.06, 0.06, 0.55), TRIM)
box("Header", (0, 1.35, 1.48), (1.66, 0.06, 0.06), TRIM)
box("Roof", (0, 0.15, 1.53), (1.7, 2.5, 0.05), TRIM)          # added by hand: the first repaint had no roof, because we hadn't built one
box("DoorLeftClosed", (-0.82, 0.7, 0.8), (0.05, 1.1, 0.7), TRIM)
# Passenger door open: hinge at the front (0.8, 1.3), swung out 70 degrees
th = math.radians(70)
hinge = Vector((0.8, 1.3))
mid = hinge + 0.5 * Vector((math.sin(th), -math.cos(th)))
box("DoorRightOpen", (mid.x, mid.y, 0.8), (0.05, 1.0, 0.7), TRIM, (0, 0, th))
# Steering wheel (left) and column
torus("Wheel", (-0.4, 0.92, 1.0), 0.18, 0.018, (math.radians(70), 0, 0), DASH)
limb("Column", (-0.4, 0.92, 1.0), (-0.4, 1.15, 0.78), 0.05, DASH)

# ---- Rosa: driver, turned right, both hands flat on Vic's left shoulder
doll("Rosa", ROSA,
     hips=(-0.4, 0.5, 0.62), neck=(-0.3, 0.52, 1.12), head=(-0.27, 0.54, 1.27),
     rot=(0, 0, math.radians(-55)),
     sh_l=(-0.398, 0.659, 1.12), el_l=(0.0, 0.72, 0.97), hd_l=(0.48, 0.53, 1.16),
     sh_r=(-0.202, 0.381, 1.12), el_r=(0.1, 0.35, 0.95), hd_r=(0.43, 0.47, 1.16),
     hp_l=(-0.5, 0.5, 0.62), kn_l=(-0.5, 0.9, 0.65), ft_l=(-0.5, 0.95, 0.3),
     hp_r=(-0.3, 0.5, 0.62), kn_r=(-0.3, 0.88, 0.66), ft_r=(-0.3, 0.95, 0.3))

# ---- Vic: passenger, tipping out of the open door at the right
lean = (0, math.radians(25), 0)
doll("Vic", VIC,
     hips=(0.4, 0.5, 0.62), neck=(0.61, 0.5, 1.07), head=(0.70, 0.5, 1.25),
     rot=lean,
     sh_l=(0.456, 0.5, 1.14), el_l=(0.45, 0.62, 0.85), hd_l=(0.5, 0.8, 0.7),
     sh_r=(0.764, 0.5, 1.0), el_r=(1.0, 0.45, 0.9), hd_r=(1.1, 0.55, 0.6),
     hp_l=(0.3, 0.5, 0.62), kn_l=(0.9, 0.75, 0.6), ft_l=(1.2, 0.75, 0.35),
     hp_r=(0.5, 0.5, 0.62), kn_r=(1.0, 0.55, 0.55), ft_r=(1.3, 0.55, 0.3))

# ---- Camera ---------------------------------------------------------
cd = bpy.data.cameras.new("Row31")
cd.lens = CAM_LENS; cd.clip_start = 0.05; cd.clip_end = 200
cam = bpy.data.objects.new("Row31", cd)
scene.collection.objects.link(cam)
cam.location = CAM_LOC
cam.rotation_euler = (Vector(CAM_LOOK) - Vector(CAM_LOC)).to_track_quat('-Z', 'Y').to_euler()
scene.camera = cam

# ---- Render: plain grey, Workbench -----------------------------------
scene.render.engine = 'BLENDER_WORKBENCH'
scene.render.resolution_x = 1672
scene.render.resolution_y = 941
scene.render.resolution_percentage = 100
scene.render.film_transparent = False
scene.render.image_settings.file_format = 'PNG'
scene.view_settings.view_transform = 'Standard'
sh = scene.display.shading
sh.light = 'STUDIO'; sh.color_type = 'OBJECT'
sh.show_shadows = True; sh.show_cavity = False
world = bpy.data.worlds.new("GreyWorld")
world.color = (0.35, 0.35, 0.38)
scene.world = world

os.makedirs(OUT_DIR, exist_ok=True)
scene.render.filepath = os.path.join(OUT_DIR, "row31_blocking.png")
bpy.ops.render.render(write_still=True)
print("Wrote", scene.render.filepath)
