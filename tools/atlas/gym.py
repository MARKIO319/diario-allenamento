"""Retarget the atlas paths to the original curl studio in Blender."""

import sys, os, json, math
from pathlib import Path
import numpy as np
import bpy
from mathutils import Vector, Matrix

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from skin import Model

style, keys, *names = sys.argv[sys.argv.index("--") + 1 :]
# Import the actual pilot studio and UV meshes without running its frame loop.
sys.argv = [sys.argv[0], "--", "female" if style == "donna" else "male"]
import render as studio

sc = studio.sc
sc.render.use_persistent_data = True
sc.cycles.samples = int(os.getenv("SAMPLES", "2"))
sc.render.resolution_percentage = 100
m = Model(style, cycles=True)
if style == "base":
    studio.meshes[0].materials[0] = studio.material("neutral", (0.39, 0.45, 0.48))
cam = studio.cam
pad = studio.material("pad", (0.025, 0.058, 0.072))
edge = studio.material("trim", (0.6, 0.135, 0.023))
rack = studio.material("brushed", (0.135, 0.166, 0.185), metal=0.55)
mat = studio.material("mat", (0.04, 0.087, 0.102))
# Clear the edge of the mat and the athlete's feet in landscape views.
background = []
for obj in sc.objects:
    if (
        obj.type == "MESH"
        and obj.location.y > 7
        and obj.location.y < 12
        and obj.location.z >= 0.18
    ):
        background.append((obj, obj.location.x))
# Cover the shoulder beneath the short sleeve even in deep flexion.
skin = studio.meshes[0]
skin.materials.append(studio.mats[1])
for face in skin.polygons:
    x, y, z = m.v[face.vertices[0]]
    if 1.38 < abs(x) < 2.59 and 4.8 < y < 6.14:
        face.material_index = 1
out = Path("frames063")
out.mkdir(exist_ok=True)
# Retain the same topology and material for each prop throughout the set.
original = studio.cylinder
cache = []


def cylinder(c, d, r, length, material):
    global index
    if index == len(cache):
        cache.append((original(c, d, r, length, material), length))
    obj, initial = cache[index]
    index += 1
    obj.location = c
    obj.rotation_euler = Vector(d).to_track_quat("Z", "Y").to_euler()
    obj.scale.z = length / initial
    return obj


studio.cylinder = cylinder


def place(name, i):
    global index
    index = 0
    data = json.loads(Path(f"poses/{name}{i:02}.json").read_text())
    target, direction, scale = data["camera"]
    target = np.array(target)
    vertical = name in [
        "curlstand",
        "pushdown",
        "laterali",
        "rdl",
        "affondi",
        "curlincline",
        "y",
        "abductor",
        "adductor",
    ]
    if vertical:
        sc.render.resolution_x, sc.render.resolution_y = 352, 440
        scale = {
            "laterali": 2.1,
            "y": 2.18,
            "pushdown": 2.12,
            "curlincline": 1.79,
            "abductor": 1.95,
            "adductor": 1.95,
        }.get(name, 1.81)
    else:
        sc.render.resolution_x, sc.render.resolution_y = 440, 308
        scale = {"row": 2.32, "curlleg": 2.28, "deadbug": 2.7}.get(name, scale)
    angle = math.atan2(-47, 38) - math.atan2(direction[1], direction[0])
    R = np.array(Matrix.Rotation(angle, 3, "Z"))

    def world(p):
        return (np.asarray(p) - target * [1, 1, 0]) @ R.T * 10

    dest = world(target)
    unit = R @ np.array(direction) / np.linalg.norm(direction)
    cam.location = (
        dest
        + unit
        * scale
        * 10
        * max(1, sc.render.resolution_y / sc.render.resolution_x)
        * cam.data.lens
        / 36
    )
    cam.rotation_euler = Vector(-unit).to_track_quat("-Z", "Y").to_euler()
    cam.data.dof.focus_distance = (Vector(dest) - cam.location).length
    cam.data.dof.aperture_fstop = 1.65
    u = (1 - math.cos(math.pi * i / 32)) / 2
    if name == "crunch":
        # Keep the plate and grip together, above the T-shirt.
        lift = np.array([math.sin(0.415 * u), 0, math.cos(0.415 * u)]) * 0.022
        for part in data["props"][1:]:
            part[0] = part[0] + lift
            part[1] = part[1] + lift
        for arm in data["arms"]:
            arm[2] = arm[2] + lift
    v = m.pose(data, name, u)
    for mesh, (fit, _, _) in zip(studio.meshes, m.parts):
        mesh.vertices.foreach_set("co", world(fit(v)).astype("f").ravel())
        mesh.update()
    props = []
    for a, b, w, h, color in data["props"][
        : len(data["props"]) - 5 * len(data["weights"])
    ]:
        a, b = world(a), world(b)
        axis = Vector(b - a)
        c = (a + b) / 2
        material = edge if color[0] > 0.9 else rack if color[0] > 0.2 else pad
        if name == "crunch" and not h and w > 0.1:
            material = studio.rubber
        if h:
            if h <= 0.021:
                material = mat
                c[2] += 0.03
            if index == len(cache):
                cache.append(
                    (
                        studio.box(c, (10 * h, 10 * w, axis.length), material, 0.055),
                        axis.length,
                    )
                )
            ob, initial = cache[index]
            index += 1
            ob.location = c
            ob.scale.z = axis.length / initial
            y = Vector(R[:, 1])
            z = axis.normalized()
            ob.rotation_euler = (
                Matrix([y.cross(z).normalized(), y, z]).transposed().to_euler()
            )
        else:
            ob = studio.cylinder(c, axis, w * 10, axis.length, material)
        props.append(ob)
    for center, d in data["weights"]:
        props.extend(studio.weight(world(center), R @ d))
    return props


for name in names:
    for obj, x in background:
        obj.location.x = x + (
            10
            if name in ("plank", "side", "deadbug", "pressa", "curlleg", "crunch")
            else 4.3
        )
    for i in map(int, keys.split(",")):
        path = out / f"{name}-{style}{i:02}.png"
        if (
            (name == "curlstand" and style != "base")
            or path.exists()
            or not Path(f"poses/{name}{i:02}.json").exists()
        ):
            continue
        props = place(name, i)
        sc.render.filepath = str(path.resolve())
        bpy.ops.render.render(write_still=True)
    for ob, _ in cache:
        bpy.data.objects.remove(ob, do_unlink=True)
    cache.clear()
