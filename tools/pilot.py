"""Blender 4.3, eseguire con blender -b -t 2 -P tools/pilot.py -- pressa 0 6 12."""

import math, sys, bpy
from mathutils import Vector as V
from math import sin, cos, pi, sqrt

b = bpy
b.ops.wm.read_factory_settings(use_empty=True)
sc = b.context.scene
sc.render.engine = "CYCLES"
sc.cycles.samples = 4
sc.cycles.use_denoising = False
sc.cycles.max_bounces = 2
sc.render.resolution_x = 640
sc.render.resolution_y = 384
sc.render.resolution_percentage = 100
sc.world = b.data.worlds.new("Studio")
sc.world.color = (0.67, 0.73, 0.79)
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
X, Y, Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))


def mat(rgb):
    m = b.data.materials.new("finish")
    m.diffuse_color = (*rgb, 1)
    return m


skin = mat((0.54, 0.255, 0.145))
hair = mat((0.035, 0.017, 0.014))
kit = mat((0.018, 0.235, 0.25))
navy = mat((0.023, 0.047, 0.093))
foam = mat((0.83, 0.87, 0.9))
base = mat((0.058, 0.084, 0.107))
steel = mat((0.27, 0.34, 0.4))
accent = mat((0.96, 0.32, 0.065))


def finish(m):
    o = b.context.object
    o.data.materials.append(m)
    return o


def ell(c, r, m, along=Z):
    b.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, location=c)
    o = finish(m)
    o.scale = r
    o.rotation_euler = along.to_track_quat("Z", "Y").to_euler()
    b.ops.object.shade_smooth()


def bar(a, d, w, h, m, rounding=0.012):
    v = d - a
    b.ops.mesh.primitive_cube_add(size=1, location=(a + d) / 2)
    o = finish(m)
    o.dimensions = (h, w, v.length)
    b.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.rotation_euler = (
        __import__("mathutils")
        .Matrix([Y.cross(v).normalized(), Y, v.normalized()])
        .transposed()
        .to_euler()
    )
    mod = o.modifiers.new("edge", "BEVEL")
    mod.width = rounding
    mod.segments = 3


def rod(a, d, r, m):
    v = d - a
    b.ops.mesh.primitive_cylinder_add(
        vertices=40, radius=r, depth=v.length, location=(a + d) / 2
    )
    o = finish(m)
    o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
    bevel = o.modifiers.new("rim", "BEVEL")
    bevel.width = 0.004
    bevel.segments = 2


def form(a, d, profile, m, width=Y):
    v = d - a
    f = v.cross(width).normalized()
    w = f.cross(v).normalized()
    points = []
    faces = []
    n = 20
    for j, (t, r, h) in enumerate(profile):
        for i in range(n):
            k = 2 * pi * i / n
            points.append(a + t * v + r * cos(k) * w + h * sin(k) * f)
            if j:
                l = (j - 1) * n + i
                q = (j - 1) * n + (i + 1) % n
                faces.append((l, q, q + n, l + n))
    faces += [list(reversed(range(n))), list(range(len(points) - n, len(points)))]
    mesh = b.data.meshes.new("contour")
    mesh.from_pydata(points, [], faces)
    o = b.data.objects.new("form", mesh)
    sc.collection.objects.link(o)
    mesh.materials.append(m)
    for poly in mesh.polygons:
        poly.use_smooth = True
    sub = o.modifiers.new("shape", "SUBSURF")
    sub.levels = sub.render_levels = 2


def limb(a, d, r, m, p):
    form(
        a,
        d,
        [(t, r * k, r * k * 1.06) for t, k in p],
        m,
        X if abs((d - a).normalized().y) > 0.95 else Y,
    )


def arm(a, e, w, tip, gripping=False):
    limb(a, e, 0.054, skin, [(0, 0.77), (0.32, 1), (0.57, 1), (0.95, 0.68), (1.1, 0.5)])
    limb(
        a,
        e,
        0.065,
        kit,
        [(-0.19, 0.2), (-0.14, 0.8), (0.09, 1.1), (0.43, 0.94), (0.44, 0.94)],
    )
    limb(
        e,
        w,
        0.043,
        skin,
        [(-0.12, 0.34), (0, 0.9), (0.26, 1.12), (0.7, 0.74), (1.04, 0.53)],
    )
    if gripping:
        ell(w + tip * 0.048, (0.045, 0.045, 0.064), skin, tip)
        return
    ell(w + tip * 0.05, (0.035, 0.024, 0.066), skin, tip)
    for i in range(4):
        lateral = Y if abs(tip.y) < 0.9 else X
        ell(
            w + tip * 0.117 + lateral * (i - 1.5) * 0.015,
            (0.009, 0.01, 0.038 - 0.004 * abs(i - 1)),
            skin,
            tip,
        )
    ell(w + tip * 0.061 + Z * 0.018, (0.017, 0.016, 0.041), skin, tip)


def leg(a, k, l, toe, sole):
    limb(
        a,
        k,
        0.088,
        navy,
        [
            (-0.2, 0.42),
            (-0.1, 0.97),
            (0.23, 1.1),
            (0.68, 0.83),
            (0.95, 0.58),
            (1.1, 0.41),
        ],
    )
    limb(
        k,
        l,
        0.06,
        navy,
        [(-0.1, 0.42), (0, 0.92), (0.32, 1.03), (0.68, 0.68), (1.02, 0.46)],
    )
    limb(k, l, 0.035, foam, [(0.81, 1.05), (0.82, 1.05), (1.05, 0.86)])
    for offset, thick, m in [(0.047, 0.054, base), (0.093, 0.013, foam)]:
        form(
            l + sole * offset,
            l + sole * offset + toe * 0.21,
            [
                (-0.35, 0.026, thick * 0.7),
                (-0.29, 0.049, thick),
                (0, 0.05, thick * 1.25),
                (0.48, 0.047, thick * 0.76),
                (0.85, 0.059, thick * 0.65),
                (1, 0.045, thick * 0.5),
                (1.03, 0.01, thick * 0.3),
            ],
            m,
            Y if abs(toe.y) < 0.8 else Z,
        )
    for i in range(3):
        ell(
            l + toe * (0.06 + i * 0.019) + sole * (0.006 + i * 0.003),
            (0.006, 0.036, 0.006),
            foam,
        )


def body(h, t, width, front):
    s = h + t * 0.545
    form(
        h,
        s,
        [
            (-0.18, 0.1, 0.078),
            (-0.08, 0.186, 0.127),
            (0.18, 0.177, 0.12),
            (0.3, 0.147, 0.101),
        ],
        navy,
        width,
    )
    form(
        h,
        s,
        [
            (0.13, 0.168, 0.121),
            (0.19, 0.168, 0.116),
            (0.39, 0.144, 0.1),
            (0.74, 0.195, 0.129),
            (0.96, 0.214, 0.123),
            (1.04, 0.171, 0.092),
            (1.09, 0.07, 0.061),
        ],
        kit,
        width,
    )
    ell(s + t * 0.068, (0.062, 0.061, 0.114), skin, t)
    c = s + t * 0.202 - front * 0.018
    ell(c, (0.09, 0.097, 0.126), skin, t)
    ell(c + t * 0.044 - front * 0.019, (0.096, 0.099, 0.096), hair, t)
    ell(c + front * 0.095 - t * 0.023, (0.015, 0.02, 0.025), skin, t)
    for sign in (-1, 1):
        ell(c + sign * width * 0.086, (0.014, 0.018, 0.026), skin, t)
        ell(c + front * 0.092 + width * 0.034 * sign, (0.006, 0.006, 0.006), hair)
        ell(
            c + front * 0.089 + width * 0.034 * sign + t * 0.013,
            (0.004, 0.004, 0.019),
            hair,
            width,
        )
    ell(c + front * 0.085 - t * 0.053, (0.003, 0.003, 0.018), hair, width)
    return s


def scene(name, frame):
    for o in list(sc.objects):
        b.data.objects.remove(o, do_unlink=True)
    bar(-12 * X - 0.06 * Z, 12 * X - 0.06 * Z, 24, 0.08, foam)
    if name != "pressa":
        bar(-1.4 * X - 0.01 * Z, 1.26 * X - 0.01 * Z, 0.84, 0.02, steel)
    if name == "deadbug":
        h = 0.126 * Z
        s = body(h, -X, Y, Z)
        for sign in [-1, 1]:
            u = (1 - cos(frame * pi / 20)) / 2
            if (frame < 40) != (sign == 1):
                u = 0
            a = h + Y * 0.093 * sign
            k = a + 0.448 * (X * sin(1.46 * u) + Z * cos(1.46 * u))
            l = k + 0.445 * (X * cos(0.15 * u) - Z * sin(0.15 * u))
            leg(a, k, l, Z, X)
            shoulder = s - Y * 0.197 * sign
            v = Z * cos(1.59 * u) - X * sin(1.59 * u)
            arm(shoulder, shoulder + 0.303 * v, shoulder + 0.56 * v, v)
        target = -0.17 * X + 0.34 * Z
        camera = V((1.15, -6, 5.2))
        scale = 2.87
    if name == "side":
        t = (-X + 0.286 * Z).normalized()
        width = V((t.z, 0, -t.x))
        h = 0.38 * Z
        s = body(h, t, width, -Y)
        for sign in [-1, 1]:
            a = h + width * sign * 0.085
            l = h - t * 0.89 + width * 0.053 * sign
            leg(a, (a + l) / 2, l, -Y, -t)
        shoulder = s - width * 0.19
        elbow = shoulder - Z * (shoulder.z - 0.044)
        arm(shoulder, elbow, elbow - 0.26 * Y - 0.017 * Z, -Y)
        shoulder = s + width * 0.19
        arm(shoulder, shoulder - t * 0.305, shoulder - t * 0.555 - width * 0.004, -t)
        target = Z * 0.36 + 0.03 * X
        camera = V((-1.6, -6, 1.5))
        scale = 2.24
    if name == "pressa":
        h = Z * 0.44 - X * 0.36
        v = (X + Z).normalized()
        t = (-X + Z).normalized()
        s = body(h, t, Y, v)
        length = 0.746 + 0.13 * cos(frame * pi / 16)
        l = h + v * length - t * 0.105
        board = l + v * 0.1
        bar(h - 0.12 * t - 0.15 * v, h + 0.84 * t - 0.15 * v, 0.44, 0.07, base)
        bar(h - 0.09 * v - 0.14 * t, h + 0.29 * v - 0.14 * t, 0.44, 0.064, base)
        for sign in [-1, 1]:
            y = Y * sign
            a = h + y * 0.108
            ankle = l + y * 0.139
            midpoint = (a + ankle) / 2
            knee = midpoint + V((a.z - ankle.z, 0, ankle.x - a.x)).normalized() * sqrt(
                0.45**2 - ((a - ankle).length / 2) ** 2
            )
            leg(a, knee, ankle, t, v)
            grip = h + y * 0.287 + v * 0.065
            shoulder = s + y * 0.201
            arm(shoulder, h + 0.276 * t + y * 0.278 - 0.045 * v, grip, t * -1, True)
            rod(grip - 0.145 * t, grip + 0.13 * t, 0.022, base)
            bar(grip - 0.14 * t, grip - 0.14 * t - 0.19 * v, 0.04, 0.04, steel)
            foot = Z * 0.027 + y * 0.345
            bar(foot - 0.91 * X, foot + 1.09 * X, 0.08, 0.06, base)
            bar(foot - 0.68 * X, h + 0.36 * t - 0.19 * v + y * 0.2, 0.06, 0.06, steel)
            start = h - 0.435 * t + 0.09 * v + y * 0.343
            bar(start, foot + 0.015 * X, 0.066, 0.063, base)
            bar(foot - 0.36 * X, h - 0.13 * t - 0.15 * v + y * 0.19, 0.07, 0.06, base)
            bar(start, start + 1.12 * v, 0.069, 0.08, steel)
            bar(start + 1.09 * v, foot + 0.97 * X, 0.063, 0.06, base)
            rod(start + t * 0.064, start + t * 0.064 + v * 1.09, 0.019, foam)
            hub = start + v * (length + 0.085)
            bar(
                hub - v * 0.112 + t * 0.063,
                hub + v * 0.105 + t * 0.063,
                0.097,
                0.086,
                base,
            )
            bar(hub + t * 0.07, board + y * 0.307 + v * 0.026, 0.058, 0.062, base)
            rod(hub + t * 0.113, hub + t * 0.113 + y * 0.22, 0.025, steel)
            rod(hub + t * 0.113 + y * 0.057, hub + t * 0.113 + y * 0.123, 0.154, base)
            rod(hub + t * 0.113 + y * 0.123, hub + t * 0.113 + y * 0.132, 0.065, accent)
        bar(
            board - 0.174 * t + 0.022 * v,
            board + 0.335 * t + 0.022 * v,
            0.67,
            0.044,
            base,
        )
        for i in range(15):
            pos = board + t * (i * 0.033 - 0.15)
            rod(pos - Y * 0.32, pos + Y * 0.32, 0.003, steel)
        target = Z * 0.69 - 0.01 * X
        camera = V((-2.05, -6, 1.75))
        scale = 2.62
    shoot(name,frame,target,camera,scale)

def shoot(name,frame,target,camera,scale):
    b.ops.object.camera_add(location=target + camera)
    sc.camera = b.context.object
    sc.camera.rotation_euler = (-camera).to_track_quat("-Z", "Y").to_euler()
    sc.camera.data.type = "ORTHO"
    sc.camera.data.ortho_scale = scale
    b.ops.object.light_add(type="AREA", location=(-2, -3, 5))
    b.context.object.data.energy = 530
    b.context.object.data.size = 3
    sc.render.filepath = f"/tmp/frames/{name}{frame:02}.png"
    b.ops.render.render(write_still=True)


if __name__=="__main__":
    args = sys.argv[sys.argv.index("--") + 1 :]
    for f in args[1:]:
        scene(args[0], int(f))
