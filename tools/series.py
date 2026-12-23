"""Altre scene della 0.6. Stesso modello, luci e sistema metrico del pilot."""

import sys, os

sys.path.insert(0, os.path.dirname(__file__))
from pilot import *
from pathlib import Path

sc.render.resolution_x = 520
sc.render.resolution_y = 312
sc.cycles.samples = 3


def dumbbell(c, axis):
    rod(c - 0.13 * axis, c + 0.13 * axis, 0.016, steel)
    for side in [-axis, axis]:
        rod(c + 0.072 * side, c + 0.119 * side, 0.071, base)
        rod(c + 0.119 * side, c + 0.123 * side, 0.031, accent)


def bench(h, t):
    front = X * t.z - Z * t.x
    bar(h - 0.14 * t - 0.149 * front, h + 0.85 * t - 0.149 * front, 0.33, 0.067, base)
    bar(h - 0.095 * X - 0.13 * Z, h + 0.26 * X - 0.13 * Z, 0.35, 0.06, base)
    bar(-0.72 * X + 0.012 * Z, 0.46 * X + 0.012 * Z, 0.08, 0.06, steel)
    for x in [-0.69, 0.43]:
        rod(x * X - 0.32 * Y + 0.01 * Z, x * X + 0.32 * Y + 0.01 * Z, 0.03, steel)
    bar(0.14 * X, h - 0.16 * Z, 0.06, 0.06, steel)
    bar(-0.6 * X, h + 0.36 * t - 0.18 * front, 0.06, 0.06, steel)


def gym(name, u):
    h = Z * 0.974
    t = Z
    camera = V((3, -6, 1.2))
    target = 0.95 * Z
    scale = 3.37
    if name == "curlincline":
        t = (Z - X).normalized()
        h = 0.603 * Z
        bench(h, t)
        target = 0.81 * Z - 0.055 * X
        scale = 2.98
    if name == "rdl":
        t = X * sin(1.07 * u) + Z * cos(1.07 * u)
        angle = 0.09 + 0.625 * u
        k = 0.086 * Z + 0.445 * Z * cos(0.09) + 0.445 * X * sin(0.09)
        h = k + 0.445 * (Z * cos(angle) - X * sin(angle))
        camera = V((1.7, -6, 1.05))
    if name == "laterali":
        camera = V((6, -1.85, 1.2))
    s = body(h, t, Y, X * t.z - Z * t.x)
    for sign in [-1, 1]:
        y = Y * sign
        a = h + 0.098 * y
        l = 0.086 * Z + 0.135 * y
        knee = 0.529 * Z + 0.04 * X + 0.122 * y
        if name == "curlincline":
            knee = 0.52 * Z + 0.435 * X + 0.135 * y
            l += 0.515 * X
        if name == "rdl":
            knee = k + 0.117 * y
        leg(a, knee, l, X, -Z)
        shoulder = s + 0.2 * y
        if name == "laterali":
            angle = 0.12 + 1.415 * u
            v = 0.985 * y + 0.173 * X
            elbow = shoulder + 0.305 * (v * sin(angle) - Z * cos(angle))
            fore = (v * sin(angle - 0.1) - Z * cos(angle - 0.1) + X * 0.16).normalized()
            axis = (X - 0.17 * y).normalized()
        elif name == "rdl":
            elbow = shoulder - 0.3 * Z + 0.047 * y
            fore = (y * 0.08 - Z).normalized()
            axis = X
        else:
            elbow = shoulder - 0.3 * Z + 0.072 * y
            angle = 0.17 + (2.26 if name == "curlincline" else 2.02) * u
            fore = X * sin(angle) - Z * cos(angle)
            axis = (
                Y * cos(1.24 * (1 - u))
                + sign * (X * cos(angle) + Z * sin(angle)) * sin(1.24 * (1 - u))
            ).normalized()
        wrist = elbow + 0.253 * fore
        arm(shoulder, elbow, wrist, fore, True)
        dumbbell(wrist + 0.05 * fore, axis)
    return target, camera, scale


def plank(u):
    bar(-1.29 * X - 0.01 * Z, 1.11 * X - 0.01 * Z, 0.85, 0.02, steel)
    t = (-X + 0.103 * Z).normalized()
    h = 0.302 * Z
    s = body(h, t, Y, -Z)
    for y in [Y, -Y]:
        a = h + y * 0.094
        l = a - 0.89 * t
        leg(a, a - 0.444 * t, l, -Z, X)
        shoulder = s + 0.19 * y
        elbow = shoulder - Z * (shoulder.z - 0.044)
        arm(shoulder, elbow, elbow - 0.26 * X - 0.017 * Z, -X)
    return -0.025 * X + 0.28 * Z, V((-1.6, -6, 1.6)), 2.45


def supported(h, t):
    s = body(h, t, Y, X * t.z - Z * t.x)
    for y in [Y, -Y]:
        shoulder = s + y * 0.2
        elbow = shoulder - 0.30 * Z - 0.04 * X + 0.07 * y
        grip = elbow + 0.224 * X - 0.198 * Z
        arm(shoulder, elbow, grip - 0.05 * X, X, True)
        rod(grip - 0.09 * X, grip + 0.11 * X, 0.02, base)
        rod(grip - 0.09 * X, grip - 0.09 * X - 0.19 * Z, 0.021, steel)
    bar(h - 0.17 * X - 0.137 * Z, h + 0.265 * X - 0.137 * Z, 0.47, 0.08, base)
    bar(h - 0.15 * X, h - 0.15 * X + 0.67 * t, 0.38, 0.075, base)
    bar(h - 0.19 * Z, h - 0.19 * Z - 0.42 * Z, 0.14, 0.14, steel)
    bar(-0.37 * X + 0.01 * Z, 0.59 * X + 0.01 * Z, 0.34, 0.06, steel)
    bar(-0.21 * X + 0.03 * Z, h - 0.23 * X + 0.46 * t, 0.11, 0.12, steel)


def hips(name, u):
    h = 0.644 * Z
    supported(h, (-0.17 * X + Z).normalized())
    inside = name == "adductor"
    angle = 0.145 + 0.68 * (1 - u if inside else u)
    for y in [Y, -Y]:
        axis = cos(angle) * X + sin(angle) * y
        transverse = cos(angle) * y - sin(angle) * X
        a = h + 0.103 * y
        k = a + 0.44 * axis
        l = k + 0.127 * axis - 0.427 * Z
        leg(a, k, l, axis, -Z)
        pad = a + 0.355 * axis + (-1 if inside else 1) * 0.108 * transverse
        rod(pad - 0.09 * Z, pad + 0.103 * Z, 0.048, base)
        rod(pad - 0.10 * Z, pad - 0.286 * Z, 0.022, steel)
        rod(a - 0.286 * Z, pad - 0.286 * Z, 0.035, steel)
        rod(a - 0.286 * Z, l - 0.13 * Z, 0.031, steel)
        rod(
            l - 0.103 * Z + 0.055 * axis - 0.09 * transverse,
            l - 0.103 * Z + 0.055 * axis + 0.09 * transverse,
            0.026,
            base,
        )
        rod(a - 0.29 * Z, a - 0.17 * Z, 0.05, accent)
    return 0.748 * Z + 0.08 * X, V((6, -1.9, 3.9)), 3.27


def prone(u):
    t = (-X - 0.12 * Z).normalized()
    h = 0.891 * Z
    s = body(h, t, Y, V((0.12, 0, -1)).normalized())
    bar(h - 0.132 * Z, h - 0.132 * Z + 0.59 * t, 0.378, 0.07, base)
    bar(h - 0.132 * Z, h - 0.19 * Z + 0.376 * X, 0.37, 0.07, base)
    bar(-0.77 * X + 0.017 * Z, 0.82 * X + 0.017 * Z, 0.40, 0.067, steel)
    for x in [-0.46, 0.23]:
        bar(x * X, x * X + (0.7 if x > 0 else 0.666) * Z, 0.084, 0.08, steel)
    theta = -0.169 + 1.83 * u
    axis = cos(theta) * X + sin(theta) * Z
    normal = -sin(theta) * X + cos(theta) * Z
    for y in [Y, -Y]:
        a = h + y * 0.099
        k = a + 0.44 * X - 0.075 * Z
        ankle = k + 0.445 * axis
        leg(a, k, ankle, -normal, axis)
        shoulder = s + 0.20 * y
        elbow = shoulder - 0.18 * X - 0.225 * Z + 0.086 * y
        arm(shoulder, elbow, elbow - 0.24 * X + 0.08 * Z, -X, True)
        grip = elbow - 0.29 * X + 0.08 * Z
        rod(grip - 0.06 * Z, grip + 0.09 * Z, 0.021, base)
        rod(grip - 0.06 * Z, -0.46 * X + 0.61 * Z, 0.018, steel)
    pivot = k + 0.099 * Y
    roller = pivot + 0.348 * axis + 0.105 * normal
    rod(roller - 0.203 * Y, roller + 0.203 * Y, 0.062, base)
    rod(roller - 0.267 * Y, roller + 0.20 * Y, 0.019, steel)
    rod(pivot - 0.255 * Y, roller - 0.255 * Y, 0.025, steel)
    rod(pivot - 0.28 * Y, pivot - 0.218 * Y, 0.051, accent)
    rod(pivot - 0.25 * Y, 0.57 * X - 0.19 * Y + 0.044 * Z, 0.038, steel)
    return -0.056 * X + 0.686 * Z, V((1.61, -6, 1.76)), 2.55


def rope(u):
    h = 0.974 * Z
    t = (0.13 * X + Z).normalized()
    s = body(h, t, Y, X * t.z - Z * t.x)
    pulley = 0.65 * X + 2.122 * Z
    end = 0.54 * X + 0.01 * Z
    bar(end - 0.46 * X, end + 0.36 * X, 0.18, 0.06, steel)
    bar(0.802 * X, 0.802 * X + 2.20 * Z, 0.106, 0.09, steel)
    bar(pulley, pulley + 0.19 * X, 0.063, 0.058, steel)
    rod(pulley - 0.038 * Y, pulley + 0.038 * Y, 0.058, base)
    rod(pulley - 0.042 * Y, pulley + 0.042 * Y, 0.02, accent)
    for y in [Y, -Y]:
        leg(
            h + 0.098 * y, 0.53 * Z + 0.046 * X + 0.11 * y, 0.086 * Z + 0.123 * y, X, -Z
        )
        a = s + 0.201 * y
        e = a + 0.014 * X - 0.301 * Z
        angle = 1.68 - 1.46 * u
        fore = (sin(angle) * X - cos(angle) * Z + y * (-0.32 + 0.46 * u)).normalized()
        w = e + 0.252 * fore
        arm(a, e, w, fore, True)
        hand = w + 0.048 * fore
        mid = hand - hand.y * Y
        anchor = pulley - 0.055 * X
        knot = mid + (anchor - mid).normalized() * sqrt(0.346**2 - hand.y**2)
        rod(hand, knot, 0.015, base)
        ell(hand - 0.043 * (knot - hand).normalized(), (0.033, 0.033, 0.033), base)
    rod(knot, anchor, 0.005, base)
    ell(knot, (0.026, 0.026, 0.026), steel)
    return 0.31 * X + 1.088 * Z, V((3.4, -6, 1)), 3.96


def lunge(u):
    shin = 0.1 + 0.17 * u
    thigh = 0.1 + 1.4 * u
    k = 0.086 * Z + 0.445 * (X * sin(shin) + Z * cos(shin))
    h = k + 0.445 * (-X * sin(thigh) + Z * cos(thigh))
    t = (Z + 0.112 * u * X).normalized()
    s = body(h, t, Y, V((t.z, 0, -t.x)))
    leg(h + 0.107 * Y, k + 0.115 * Y, 0.086 * Z + 0.12 * Y, X, -Z)
    # Arco del piede posteriore. Il ginocchio si ottiene per intersezione dei due raggi.
    v = sin(min(1, u / 0.72) * pi / 2)
    foot = -0.783 * v * X + (0.086 + 0.117 * v + 0.08 * sin(v * pi)) * Z
    delta = h - foot
    assert delta.length < 0.89
    lift = sqrt(0.445**2 - delta.length_squared / 4)
    knee = (foot + h) / 2 + lift * V((delta.z, 0, -delta.x)).normalized()
    theta = 1.29 * v
    leg(
        h - 0.107 * Y,
        knee - 0.115 * Y,
        foot - 0.12 * Y,
        X * cos(theta) - Z * sin(theta),
        -X * sin(theta) - Z * cos(theta),
    )
    for y in (Y, -Y):
        shoulder = s + 0.204 * y
        elbow = shoulder + 0.13 * X - 0.265 * Z + 0.034 * y
        wrist = elbow + 0.087 * X + 0.185 * Z - 0.153 * y
        arm(shoulder, elbow, wrist, (Z - y).normalized(), True)
    return -0.223 * X + 0.94 * Z, V((1.42, -6, 1.2)), 3.42


def raise_y(u):
    t = X * 0.5 + Z * sqrt(0.75)
    normal = Z * 0.5 - X * sqrt(0.75)
    h = 0.91 * Z
    s = body(h, t, Y, -normal)
    bar(
        h - 0.144 * normal - 0.14 * t,
        h - 0.144 * normal + 0.545 * t,
        0.295,
        0.057,
        base,
    )
    bar(-0.57 * X + 0.01 * Z, 0.73 * X + 0.01 * Z, 0.126, 0.06, steel)
    bar(0.07 * X, h - 0.185 * normal, 0.08, 0.08, steel)
    bar(0.67 * X, h - 0.173 * normal + 0.34 * t, 0.074, 0.068, steel)
    for y in (Y, -Y):
        leg(
            h + 0.1 * y,
            0.52 * Z - 0.203 * X + 0.21 * y,
            0.086 * Z - 0.301 * X + 0.254 * y,
            X,
            -Z,
        )
        shoulder = s + 0.193 * y
        # Movimento continuo dal basso alla Y, sul lato esterno della panca.
        goal = 0.55 * t + sqrt(1 - 0.55**2) * y
        start = (-Z + 0.125 * y).normalized()
        theta = math.acos(goal.dot(start))
        v = (start * sin(theta * (1 - u)) + goal * sin(theta * u)) / sin(theta)
        wrist = shoulder + 0.561 * v
        # Asse normale al piano dell'arco e centrato nella presa chiusa.
        axis = start.cross(goal).normalized() * y.dot(Y)
        arm(shoulder, shoulder + 0.303 * v, wrist, v, True)
        dumbbell(wrist + 0.05 * v, axis)
    return 0.065 * X + 0.94 * Z, V((-6.8, -0.55, 2.25)), 3.8


def crunch(u):
    bar(-1.13 * X - 0.01 * Z, 0.98 * X - 0.01 * Z, 0.87, 0.02, steel)
    h = 0.126 * Z
    for y in (Y, -Y):
        leg(
            h + 0.1 * y,
            0.343 * X + 0.124 * y + 0.408 * Z,
            0.652 * X + 0.129 * y + 0.086 * Z,
            X,
            -Z,
        )
    start = set(sc.objects)
    s = body(h, -X, Y, Z)
    plate = s + 0.147 * X + 0.14 * Z
    rod(plate - 0.019 * Z, plate + 0.019 * Z, 0.13, base)
    rod(plate + 0.019 * Z, plate + 0.022 * Z, 0.045, accent)
    rod(plate + 0.022 * Z, plate + 0.023 * Z, 0.021, steel)
    for y in (Y, -Y):
        a = s + 0.197 * y
        elbow = a + 0.264 * X + 0.144 * y + 0.016 * Z
        direction = (plate + 0.102 * y + 0.021 * Z - elbow).normalized()
        arm(a, elbow, elbow + 0.251 * direction, direction, True)
    # Curvatura graduale del tratto toracico, anca e lombi restano fermi.
    from mathutils import Matrix

    angle = 0.415 * u
    for o in set(sc.objects) - start:
        if o.type != "MESH":
            continue
        if o.location.length < 0.0001:
            for vertex in o.data.vertices:
                d = -vertex.co.x
                if d <= 0.145:
                    continue
                fraction = min(1, (d - 0.145) / 0.125)
                pivot = h - 0.145 * X
                vertex.co = pivot + Matrix.Rotation(angle * fraction, 3, "Y") @ (
                    vertex.co - pivot
                )
        else:
            pivot = h - 0.145 * X
            o.location = pivot + Matrix.Rotation(angle, 3, "Y") @ (o.location - pivot)
            o.rotation_euler = (
                Matrix.Rotation(angle, 3, "Y") @ o.rotation_euler.to_matrix()
            ).to_euler()
    return -0.027 * X + 0.31 * Z, V((-1.23, -6, 2.33)), 2.17


def render(name, i):
    for o in list(sc.objects):
        b.data.objects.remove(o, do_unlink=True)
    bar(-12 * X - 0.06 * Z, 12 * X - 0.06 * Z, 24, 0.08, foam)
    u = (1 - cos(pi * i / 14)) / 2
    if name == "plank":
        return plank(u)
    if name in ("abductor", "adductor"):
        return hips(name, u)
    if name == "curlleg":
        return prone(u)
    if name == "pushdown":
        return rope(u)
    if name == "affondi":
        return lunge(u)
    if name == "y":
        return raise_y(u)
    if name == "crunch":
        return crunch(u)
    return gym(name, u)


def run():
    args = sys.argv[sys.argv.index("--") + 1 :]
    for name in args[1:]:
        keys = (
            [0] if name == "plank" else [0, 7, 14] if args[0] == "proof" else range(15)
        )
        for i in keys:
            path = Path(f"/tmp/frames/{name}{i:02}.png")
            if args[0] == "fill" and path.exists():
                continue
            target, camera, scale = render(name, i)
            shoot(name, i, target, camera, scale)


if __name__ == "__main__":
    run()
