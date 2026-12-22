import sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy as b
from rig import *
from mathutils import Vector

b.ops.wm.read_factory_settings(use_empty=True)
sc = b.context.scene
sc.render.engine = "CYCLES"
sc.cycles.samples = int(os.getenv("SAMPLES", "5"))
sc.cycles.use_denoising = False
sc.cycles.max_bounces = 3
sc.cycles.transparent_max_bounces = 8
sc.render.resolution_x = 480
sc.render.resolution_y = 600
sc.render.resolution_percentage = 100
sc.world = b.data.worlds.new("gym")
sc.world.color = (0.22, 0.23, 0.26)
sc.view_settings.look = "AgX - Medium High Contrast"


def material(name, color, tex=None, alpha=False, metal=0, rough=0.55, grain=0):
    m = b.data.materials.new(name)
    m.use_nodes = True
    nodes = m.node_tree.nodes
    link = m.node_tree.links.new
    bs = nodes.get("Principled BSDF")
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Metallic"].default_value = metal
    bs.inputs["Base Color"].default_value = (*color, 1)
    if tex:
        t = nodes.new("ShaderNodeTexImage")
        t.image = b.data.images.load(str(Path(tex).absolute()))
        mix = nodes.new("ShaderNodeMixRGB")
        mix.blend_type = "MULTIPLY"
        mix.inputs[0].default_value = 1
        mix.inputs[2].default_value = (*color, 1)
        link(t.outputs[0], mix.inputs[1])
        link(mix.outputs[0], bs.inputs["Base Color"])
        if alpha:
            link(t.outputs[1], bs.inputs["Alpha"])
    if grain:
        noise = nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = grain
        bump = nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.25
        bump.inputs["Distance"].default_value = 0.012
        link(noise.outputs[0], bump.inputs["Height"])
        link(bump.outputs[0], bs.inputs["Normal"])
    return m


def add(o, m, bevel=0):
    o.data.materials.append(m)
    if bevel:
        mod = o.modifiers.new("edges", "BEVEL")
        mod.width = bevel
        mod.segments = 3
    return o


def box(c, d, m, bevel=0.02):
    b.ops.mesh.primitive_cube_add(size=1, location=c)
    o = b.context.object
    o.dimensions = d
    b.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return add(o, m, bevel)


def cylinder(c, d, r, length, m):
    b.ops.mesh.primitive_cylinder_add(vertices=40, radius=r, depth=length, location=c)
    o = b.context.object
    o.rotation_euler = Vector(d).to_track_quat("Z", "Y").to_euler()
    return add(o, m, min(0.035, r * 0.15, length * 0.19))


rubber = material("rubber", (0.016, 0.02, 0.026), rough=0.42)
silver = material("chrome", (0.39, 0.415, 0.46), metal=0.84, rough=0.29)
iron = material("steel", (0.045, 0.056, 0.069), metal=0.48, rough=0.4)
wall = material("panel", (0.29, 0.3, 0.32), grain=58)
floor = material("tile", (0.083, 0.089, 0.104), grain=100)


def weight(c, d):
    objects = [cylinder(c, d, 0.15, 2.64, silver)]
    for sign in [-1, 1]:
        for depth, r, length, mat in [
            (1.01, 0.68, 0.55, rubber),
            (1.287, 0.565, 0.034, iron),
            (1.32, 0.236, 0.046, silver),
            (1.35, 0.151, 0.013, rubber),
            (0.713, 0.24, 0.08, iron),
        ]:
            objects.append(cylinder(c + sign * d * depth, d, r, length, mat))
    return objects


for i in range(-3, 4):
    for j in [-1, 0, 1, 2]:
        box((i * 9, j * 9, -0.12), (8.98, 8.98, 0.24), floor)
for i in range(-5, 5):
    box((i * 6, 14.5, 10), (5.98, 0.3, 26), wall)
box((0, 14, 0.44), (65, 0.45, 0.85), iron)
for x in [1.8, 15]:
    box((x, 9.5, 4.5), (0.53, 0.56, 9), iron)
    box((x, 9.5, 0.19), (0.7, 4, 0.35), rubber)
for z in [2.2, 5.2, 8.2]:
    box((8.4, 9.45, z - 0.73), (14, 1.85, 0.29), iron)
    for i in range(6):
        weight(np.array([2.84 + i * 2.19, 9.2, z]), Y)


def light(c, power, size, col):
    b.ops.object.light_add(type="AREA", location=c)
    o = b.context.object
    o.data.energy = power
    o.data.size = size
    o.data.color = col
    o.rotation_euler = (
        (Vector((0, 0, 10)) - o.location).to_track_quat("-Z", "Y").to_euler()
    )


light((-10, -10, 23), 4100, 10, (1, 0.91, 0.81))
light((9, -8, 17), 1700, 9, (0.81, 0.89, 1))
light((-3, 7, 21), 2450, 8, (0.92, 0.95, 1))
b.ops.object.camera_add(location=(38, -47, 12))
cam = b.context.object
sc.camera = cam
cam.rotation_euler = (
    (Vector((0, -0.5, 9.1)) - cam.location).to_track_quat("-Z", "Y").to_euler()
)
cam.data.lens = 101
cam.data.dof.use_dof = True
cam.data.dof.focus_distance = (Vector((0, -0.5, 9.1)) - cam.location).length
cam.data.dof.aperture_fstop = 0.65
args = sys.argv[sys.argv.index("--") + 1 :]
sex = args[0]
person = Human(sex)
hair = "short01" if sex == "male" else "ponytail01"
items = [
    "clothes/male_casualsuit06",
    "clothes/shoes06",
    "eyes/low-poly",
    "eyebrows/eyebrow001",
    "hair/" + hair,
]
g = [garment(i, person.v) for i in items]
hide = set.union(*(x[3] for x in g))
bodyfaces = [f for f in person.groups["body"] if not all(i in hide for i, j in f)]
g.insert(0, (lambda p: p, person.uv, bodyfaces, set()))
bottom = g[2][0](person.v)[:, 1].min()
factor = 17.8 / (person.v[:13380, 1].max() - bottom)


def world(v):
    return (v[..., [0, 2, 1]] * [1, -1, 1] - [0, 0, bottom]) * factor


mats = [
    material(
        "skin",
        (1, 0.93, 0.91),
        f"core/skins/young_caucasian_{sex}/young_lightskinned_{sex}_diffuse.png",
    ),
    material(
        "shirt",
        (0.025, 0.102, 0.12),
        "core/clothes/male_casualsuit06/male_casualsuit06_ao.png",
        grain=170,
    ),
    material("shoes", (0.45, 0.42, 0.38), "core/clothes/shoes06/shoes06_diffuse.png"),
    material("eye", (1, 1, 1), "core/eyes/materials/brown_eye.png"),
    material(
        "brow", (0.3, 0.19, 0.13), "core/eyebrows/eyebrow001/eyebrow001.png", True
    ),
    material("hair", (0.45, 0.32, 0.26), f"core/hair/{hair}/{hair}_diffuse.png", True),
]
pants = material("sport", (0.024, 0.028, 0.04), grain=190)
meshes = []
for n, (fit, uv, faces, mask) in enumerate(g):
    verts = fit(person.v)
    mesh = b.data.meshes.new(str(n))
    mesh.from_pydata(world(verts).tolist(), [], [[i for i, j in f] for f in faces])
    ob = b.data.objects.new("athlete", mesh)
    sc.collection.objects.link(ob)
    add(ob, mats[n])
    if n == 1:
        mesh.materials.append(pants)
    layer = mesh.uv_layers.new()
    for poly, f in zip(mesh.polygons, faces):
        poly.use_smooth = True
        if n == 1 and f[0][0] >= 2822:
            poly.material_index = 1
        for index, (_, j) in zip(poly.loop_indices, f):
            layer.data[index].uv = uv[j]
    if n in [0, 1]:
        mod = ob.modifiers.new("smooth", "SUBSURF")
        mod.render_levels = 1
    meshes.append(mesh)
for frame in map(int, args[1:]):
    u = (1 - cos(pi * frame / 20)) / 2
    v, handles = person.pose(u)
    for mesh, (fit, uv, faces, mask) in zip(meshes, g):
        mesh.vertices.foreach_set("co", np.asarray(world(fit(v)), dtype="f").ravel())
        mesh.update()
    props = []
    for c, d in handles:
        props += weight(world(c), d[[0, 2, 1]] * [1, -1, 1])
    sc.render.filepath = os.path.abspath(f"raw/{sex}{frame:02}.png")
    b.ops.render.render(write_still=True)
    for prop in props:
        b.data.objects.remove(prop, do_unlink=True)
