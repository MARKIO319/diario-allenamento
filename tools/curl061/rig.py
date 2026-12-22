"""Render-only procedural posing of MakeHuman CC0 topology in decimetres."""

import numpy as np, json, gzip, math
from pathlib import Path
from math import sin, cos, pi

D = Path("d")


def obj(path):
    v = []
    uv = []
    groups = {}
    g = "mesh"
    for row in open(path, errors="replace"):
        p = row.split()
        if not p:
            continue
        if p[0] == "v":
            v.append(list(map(float, p[1:4])))
        if p[0] == "vt":
            uv.append(list(map(float, p[1:3])))
        if p[0] == "g":
            g = p[1]
        if p[0] == "f":
            groups.setdefault(g, []).append(
                [tuple(int(i) - 1 for i in pair.split("/")[:2]) for pair in p[1:]]
            )
    return np.array(v), np.array(uv), groups


def unit(x):
    return x / np.linalg.norm(x)


def rotation(axis, angle):
    x, y, z = unit(axis)
    K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + sin(angle) * K + (1 - cos(angle)) * (K @ K)


def align(a, b):
    a, b = unit(a), unit(b)
    return rotation(np.cross(a, b), math.acos(np.clip(a @ b, -1, 1)))


X, Y, Z = np.eye(3)


class Human:
    def __init__(self, sex):
        self.sex = sex
        self.v, self.uv, self.groups = obj(D / "3dobjs/base.obj")
        for target, amount in [
            ("caucasian-" + sex + "-young", 0.67),
            ("african-" + sex + "-young", 0.18),
            ("asian-" + sex + "-young", 0.15),
            (
                "universal-" + sex + "-young-maxmuscle-averageweight",
                0.85 if sex == "male" else 0.59,
            ),
        ]:
            t = np.loadtxt(D / ("targets/macrodetails/" + target + ".target.gz"))
            self.v[t[:, 0].astype(int)] += t[:, 1:] * amount
        self.joints = {
            key[6:]: self.v[np.unique(np.array(f)[:, :, 0])].mean(0)
            for key, f in self.groups.items()
            if key.startswith("joint-")
        }
        self.weights = json.loads(
            (D / "rigs/standard/weights.default.json").read_text()
        )["weights"]

    def pose(self, u):
        verts = self.v
        result = verts.copy()
        handles = []
        for sign, label, side in [(1, "l-", ".L"), (-1, "r-", ".R")]:

            def joint(name):
                return self.joints[label + name]

            A, E, W = [joint(k) for k in ["shoulder", "elbow", "hand"]]
            e = A + unit(0.24 * sign * X - Y + 0.146 * Z) * np.linalg.norm(E - A)
            upper = align(E - A, e - A)
            theta = 0.415 + 1.75 * u
            down = -Y * cos(theta) + Z * sin(theta)
            front = Z * cos(theta) + Y * sin(theta)
            direction = unit(down + 0.036 * sign * X)
            w = e + direction * np.linalg.norm(W - E)
            axis = unit(np.cross(direction, front)) * -sign
            out = unit(joint("finger-2-1") - joint("finger-5-1"))
            longitudinal = unit(joint("finger-3-1") - W)
            normal = unit(np.cross(out, longitudinal))
            out = np.cross(longitudinal, normal)
            hand = np.column_stack(
                [axis, direction, np.cross(axis, direction)]
            ) @ np.array([out, longitudinal, normal])
            lower = align(upper @ (W - E), direction) @ upper

            def transform(rot, origin, target):
                return rot, target - rot @ origin

            def apply(trans, p):
                return trans[0] @ p + trans[1]

            fore = transform(lower, E, e)
            palm = transform(hand, W, w)
            transforms = {
                "upperarm01": transform(upper, A, A),
                "upperarm02": transform(upper, A, A),
                "lowerarm01": fore,
                "lowerarm02": transform(hand, W, w),
                "wrist": palm,
            }
            grip = w + direction * 0.855 + front * 0.218
            handles.append((grip, axis))
            for n in range(1, 6):
                transforms["metacarpal" + str(n)] = palm
                parent = palm
                for j in range(1, 4):
                    start = joint(f"finger-{n}-{j}")
                    end = joint(f"finger-{n}-{j+1}")
                    pivot = apply(parent, start)
                    if n == 1:
                        goal = [
                            direction * 0.44 + front * 0.72 + axis * 0.15,
                            direction * 0.86 - axis * 0.36 + front * 0.2,
                            direction * 0.31 - axis * 0.85 - front * 0.2,
                        ][j - 1]
                    else:
                        bend = [0.72, 2.04, 3.25][j - 1]
                        goal = (
                            direction * cos(bend)
                            + front * sin(bend)
                            + axis * 0.026 * (3 - n)
                        )
                    rot = align(parent[0] @ (end - start), goal) @ parent[0]
                    parent = transform(rot, start, pivot)
                    transforms[f"finger{n}-{j}"] = parent
            for key, (rot, delta) in transforms.items():
                if key + side not in self.weights:
                    continue
                weights = np.array(self.weights[key + side])
                idx = weights[:, 0].astype(int)
                result[idx] += weights[:, 1:] * (
                    verts[idx] @ rot.T + delta - verts[idx]
                )
        return result, handles


def garment(folder, rest):
    path = Path("core") / folder
    config = next(path.glob("*.mhclo")).read_text()
    assert "CC0" in config
    v, uv, g = obj(next(path.glob("*.obj")))
    scale = np.ones(3)
    for line in config.splitlines():
        if "_scale " in line:
            key, i, j, ref = line.split()
            k = "xyz".index(key[0])
            scale[k] = abs(rest[int(i), k] - rest[int(j), k]) / float(ref)
    rows = [
        r
        for r in config.split("verts 0")[1].strip().splitlines()
        if r.strip() and r.strip()[0].isdigit()
    ][: len(v)]
    data = np.array(
        [
            (
                [float(x) for x in r.split()]
                if len(r.split()) > 1
                else [int(r), 0, 0, 1, 0, 0, 0, 0, 0]
            )
            for r in rows
        ]
    )
    mask = set()
    if "delete_verts" in config:
        seq = config.split("delete_verts")[1].split()
        for i, k in enumerate(seq):
            if k == "-":
                mask.update(range(int(seq[i - 1]), int(seq[i + 1]) + 1))
            elif k.isdigit():
                mask.add(int(k))

    def fit(pos):
        return (pos[data[:, :3].astype(int)] * data[:, 3:6, None]).sum(1) + data[
            :, 6:9
        ] * scale

    return fit, uv, sum(g.values(), []), mask
