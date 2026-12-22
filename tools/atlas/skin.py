import numpy as np, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "curl061"))
from rig import Human, garment, unit, rotation, X, Y, Z


def frame(y, z):
    y = unit(y)
    x = unit(np.cross(y, z))
    return np.column_stack([x, y, np.cross(x, y)])


def attach(a, b, c, d, h, k):
    v, w = b - a, d - c
    return (
        frame(w, k)
        @ np.diag([0.107, np.linalg.norm(w) / np.linalg.norm(v), 0.107])
        @ frame(v, h).T
    )


def tri(faces):
    return np.array(
        [
            [face[0], face[j], face[j + 1]]
            for face in faces
            for j in range(1, len(face) - 1)
        ],
        dtype=np.int32,
    )


class Model:
    def __init__(self, style, cycles=False):
        self.style = style
        sex = "female" if style == "donna" else "male"
        m = Human(sex)
        if style == "base":
            f = Human("female")
            m.v = (m.v + f.v) / 2
            m.joints = {k: (v + f.joints[k]) / 2 for k, v in m.joints.items()}
        self.v = m.v
        self.j = m.joints
        self.closed, self.handles = m.pose(0)
        self.weights = {}
        for k, w in m.weights.items():
            if not w:
                continue
            a = np.array(w)
            self.weights[k] = a[:, 0].astype(int), a[:, 1, None]
        hair = "ponytail01" if style == "donna" else "short01"
        items = [
            "clothes/male_casualsuit06",
            "clothes/shoes06",
            "eyes/low-poly",
            "eyebrows/eyebrow001",
            "hair/" + hair,
        ]
        g = [garment(i, m.v) for i in items]
        hide = set.union(*(x[3] for x in g))
        faces = [f for f in m.groups["body"] if not all(i in hide for i, j in f)]
        self.parts = []
        for i, (fit, uv, faces, _) in enumerate([(lambda p: p, m.uv, faces, None)] + g):
            idx = tri(faces)
            colors = [
                [226, 167, 129],
                [29, 111, 124],
                [45, 47, 54],
                [64, 51, 46],
                [65, 47, 39],
                [71, 47, 37],
            ]
            if style == "base":
                colors[0] = [174, 194, 202]
                colors[5] = [67, 84, 93]
            rgb = np.tile(np.array(colors[i], float), (len(fit(m.v)), 1))
            if i == 1:
                rgb[2822:] = [39, 48, 63]
            if not cycles and i in (0, 1, 5):
                from PIL import Image
                file = [
                    f"skins/young_caucasian_{sex}/young_lightskinned_{sex}_diffuse.png",
                    "clothes/male_casualsuit06/male_casualsuit06_ao.png",
                    None,
                    None,
                    None,
                    f"hair/{hair}/{hair}_diffuse.png",
                ][i]
                im = np.asarray(Image.open(Path("core") / file).convert("RGB"))
                a, b = idx.reshape(-1, 2).T
                x, y = (uv[b] * (np.array(im.shape[1::-1]) - 1)).astype(int).T
                tex = im[-1 - y, x]
                if i == 0 and style != "base":
                    rgb[a] = 0.86 * tex + 0.14 * rgb[a]
                elif i == 1:
                    rgb[a] *= 0.32 + 0.68 * tex / 255
                else:
                    rgb[a] *= 0.72 + 0.28 * tex / 255
            offset = fit(0 * m.v)

            def dress(v, fit=fit, offset=offset):
                result = fit(v) - offset
                for k in range(3):
                    result += (fit(self.rot[:, :, k]) - offset) * offset[:, k, None]
                return result

            self.parts.append((dress if i else fit, idx[:, :, 0], rgb))

    def pose(self, data, name, u):
        h, t, width, front = np.array(data["body"])
        T = frame(t, front)
        origin = (self.j["l-upper-leg"] + self.j["r-upper-leg"]) / 2
        scale = 0.545 / (self.j["l-shoulder"][1] - origin[1])
        rest = (
            (self.v - origin) @ np.diag([0.105, scale, 0.108]) @ T.T
            + h
            - 0.017 * unit(front)
        )
        if name == "crunch":
            pivot = h - 0.145 * X
            ratio = np.clip((-rest[:, 0] - 0.145) / 0.125, 0, 1)
            r = 0.415 * u * ratio
            x, y, z = (rest - pivot).T
            rest = pivot + np.stack(
                [x * np.cos(r) + z * np.sin(r), y, z * np.cos(r) - x * np.sin(r)], 1
            )
        base = T @ np.diag([0.105, scale, 0.108])
        self.rot = np.tile(base, (len(rest), 1, 1))
        posed = rest.copy()
        for side, sign in enumerate([1, -1]):
            suffix = [".L", ".R"][side]
            j = lambda k: self.j[["l-", "r-"][side] + k]
            pick = lambda part: max(
                data[part], key=lambda a: sign * np.dot(width, a[0] - h)
            )
            hip, knee, ankle, toe, sole = np.array(pick("legs"))
            a, e, w, d, grip = pick("arms")
            a, e, w, d = map(np.array, (a, e, w, d))
            H, K, L, A, E, W = [
                j(k)
                for k in ("upper-leg", "knee", "ankle", "shoulder", "elbow", "hand")
            ]
            lateral = np.cross(-sole, toe)
            transforms = {}

            def put(keys, R, p, q, source=self.v):
                for k in keys:
                    transforms[k] = (source, R, p, q)

            put(
                ["upperleg01", "upperleg02"],
                attach(H, K, hip, knee, X, lateral),
                H,
                hip,
            )
            put(
                ["lowerleg01", "lowerleg02"],
                attach(K, L, knee, ankle, X, lateral),
                K,
                knee,
            )
            put(
                ["foot", "toe"],
                frame(-sole, toe) @ np.diag([0.098, 0.103, 0.095]),
                L,
                ankle,
            )
            axis = unit(width)
            if data["weights"]:
                center, axis = map(
                    np.array,
                    min(data["weights"], key=lambda pair: np.linalg.norm(pair[0] - w)),
                )
            else:
                center = w + 0.05 * d
            if name in ("row", "rdl", "laterali"):
                axis = sign * axis
            if name in ("plank", "side"):
                axis = Y if name == "plank" else X
            if name == "pushdown":
                axis = sign * unit(np.cross(width, d))
            if name in ("abductor", "adductor", "curlleg"):
                axis = Z
            if name in ("y", "side", "affondi"):
                axis = front
            if abs(unit(axis) @ unit(d)) > 0.94:
                axis = width if abs(width @ unit(d)) < 0.9 else Z
            arm_hint = front if name in ("laterali", "y") else width
            put(
                ["upperarm01", "upperarm02"],
                attach(A, E, a, e, Z if name in ("laterali", "y") else X, arm_hint),
                A,
                a,
            )
            put(
                ["lowerarm01", "lowerarm02"],
                attach(
                    E,
                    W,
                    e,
                    w,
                    X,
                    arm_hint if name not in ("laterali", "y", "affondi") else axis,
                ),
                E,
                e,
            )
            if grip:
                c, ax = self.handles[side]
                direction = unit(
                    np.array([sign * 0.036, -np.cos(0.415), np.sin(0.415)])
                )
                palm = frame(d, axis) @ frame(direction, ax).T * 0.102
                put(["finger", "metacarpal", "wrist"], palm, c, center, self.closed)
            else:
                put(
                    ["finger", "metacarpal", "wrist"],
                    frame(d, axis) @ frame(j("finger-3-1") - W, X).T * 0.1,
                    W,
                    w,
                )
            for key, (idx, wt) in self.weights.items():
                if not key.endswith(suffix):
                    continue
                k = key.split(".")[0]
                if k.startswith(("toe", "finger", "metacarpal")):
                    k = k.rstrip("0123456789-")
                if k not in transforms:
                    continue
                source, R, p, q = transforms[k]
                self.rot[idx] += wt[:, :, None] * (R - base)
                posed[idx] += wt * ((source[idx] - p) @ R.T + q - rest[idx])
        return posed
