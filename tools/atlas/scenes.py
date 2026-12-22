"""Export the original motion paths in metres, independently of the renderer."""

import os, sys, json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pilot, series
from pilot import V, X, Y, Z, cos, sin, pi
from mathutils import Matrix

names = "row curlstand laterali curlincline rdl plank side pressa deadbug affondi y pushdown curlleg crunch abductor adductor".split()


def body(h, t, width, front):
    data["body"] = [h, t, width, front]
    return h + 0.545 * t


def arm(a, e, w, d, grip=False):
    data["arms"].append([a, e, w, d, grip])


def leg(*args):
    data["legs"].append(args)


def prop(a, b, w, h, m, *args):
    if w < 10:
        data["props"].append([a, b, w, h, list(m.diffuse_color)[:3]])


def rod(a, b, r, m):
    prop(a, b, r, 0, m)


def ell(c, r, m, *args):
    rod(c - 0.02 * Z, c + 0.02 * Z, r[0], m)


def weight(c, d):
    data["weights"].append([c, d])
    series.dumbbell_original(c, d)


def shot(n, i, *args):
    data["camera"] = args


series.dumbbell_original = series.dumbbell
series.dumbbell = weight
for mod in (pilot, series):
    mod.body = body
    mod.arm = arm
    mod.leg = leg
    mod.bar = prop
    mod.rod = rod
    mod.ell = ell
    mod.shoot = shot


def row(u):
    t = X * cos(32 * pi / 180) + Z * sin(32 * pi / 180)
    normal = Z * t.x - X * t.z
    h = 0.831 * Z
    s = body(h, t, Y, -normal)
    p = h - 0.135 * normal
    prop(p - 0.17 * t, p + 0.55 * t, 0.295, 0.06, pilot.base)
    prop(-0.48 * X + 0.03 * Z, 0.64 * X + 0.03 * Z, 0.36, 0.06, pilot.steel)
    for k in [-0.08, 0.43]:
        prop((p + k * t).x * X, p + k * t, 0.065, 0.065, pilot.steel)
    for y in [Y, -Y]:
        leg(
            h + 0.105 * y,
            -0.234 * X + 0.46 * Z + 0.19 * y,
            -0.44 * X + 0.086 * Z + 0.24 * y,
            X,
            -Z,
        )
        a = s + 0.205 * y
        theta = 1.54 * u
        e = a - 0.303 * (sin(theta) * X + cos(theta) * Z) + 0.034 * y
        v = (0.22 * u * X - Z).normalized()
        w = e + 0.253 * v
        arm(a, e, w, v, True)
        weight(w + 0.05 * v, (X + 0.22 * u * Z).normalized())
    return 0.11 * X + 0.675 * Z, V((2, -6, 1.5)), 2.45


out = Path("poses")
out.mkdir(exist_ok=True)
for name in names:
    for i in range(1 if name in ["plank", "side"] else 65 if name == "deadbug" else 33):
        data = dict(arms=[], legs=[], props=[], weights=[])
        u = (1 - cos(pi * i / 32)) / 2
        if name == "row":
            data["camera"] = row(u)
        elif name in ["pressa", "deadbug", "side"]:
            pilot.scene(
                name,
                (
                    i / 2
                    if name != "deadbug"
                    else i * 0.625 if i <= 32 else 40 + (i - 32) * 0.625
                ),
            )
        else:
            data["camera"] = series.render(name, i * 14 / 32)
        if name == "side":
            for legpath in data["legs"]:
                legpath[2].z -= 0.028
        if name == "crunch":
            R = Matrix.Rotation(0.415 * u, 3, "Y")
            p = data["body"][0] - 0.145 * X

            def turn(v):
                return p + R @ (v - p)

            for a in data["arms"]:
                a[:3] = [turn(v) for v in a[:3]]
                a[3] = R @ a[3]
            for a in data["props"][1:]:
                a[:2] = [turn(v) for v in a[:2]]
        (out / f"{name}{i:02}.json").write_text(json.dumps(data, default=list))
