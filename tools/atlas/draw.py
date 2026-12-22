from skin import *
import moderngl as gl, json
from PIL import ImageDraw

ctx = gl.create_standalone_context(backend="egl")
ctx.enable(gl.DEPTH_TEST)
shader = ctx.program(
    vertex_shader="""#version 330
in vec3 p,n,c; out vec3 normal,col;
void main(){gl_Position=vec4(p,1);normal=n;col=c/255.;}""",
    fragment_shader="""#version 330
in vec3 normal,col;out vec4 result;
void main(){
vec3 N=normalize(normal);
float light=.68+.44*dot(N,normalize(vec3(-.45,.75,.6)))+.18*max(N.x,0);
float rim=.12*pow(1.-abs(N.z),3.);
result=vec4(col*light+rim+.16*pow(max(dot(N,normalize(vec3(-.3,.5,1))),0.),24.),1.);
}""",
)


def geo(p, f, rgb):
    p = np.asarray(p)
    f = np.asarray(f)
    a, b, c = p[f].transpose(1, 0, 2)
    norm = np.cross(b - a, c - a)
    n = np.stack(
        [np.bincount(f.flatten(), np.repeat(t, 3), minlength=len(p)) for t in norm.T], 1
    )
    return np.hstack((p, n, np.broadcast_to(rgb, p.shape))), f


def prop(a, b, w, h, color):
    a, b = map(np.array, (a, b))
    v = unit(b - a)
    B = frame(v, Y if abs(v @ Y) < 0.95 else X)
    n = 4 if h else 20
    angles = (np.arange(n) + 0.5) * 2 * np.pi / n
    r = np.outer(np.cos(angles), B[:, 0]) * (h / 2**0.5 if h else w) + np.outer(
        np.sin(angles), B[:, 2]
    ) * (w / 2**0.5 if h else w)
    p = np.vstack((r + a, r + b, r + a, r + b, a, b))
    f = []
    for i in range(n):
        j = (i + 1) % n
        f.extend(
            [
                [i, i + n, j],
                [j, i + n, j + n],
                [2 * n + j, 2 * n + i, 4 * n],
                [3 * n + i, 3 * n + j, 4 * n + 1],
            ]
        )
    return geo(p, f, np.array(color) ** 0.5 * 223)


def view(name, data):
    target, camera, scale = data["camera"]
    z = unit(np.array(camera))
    x = unit(np.cross(Z, z))
    y = np.cross(z, x)
    width, height = 480, 300
    if name in [
        "curlstand",
        "curlincline",
        "pushdown",
        "affondi",
        "rdl",
        "laterali",
        "y",
        "abductor",
        "adductor",
        "row",
        "curlleg",
    ]:
        width, height = 396, 456
        scale = {
            "curlstand": 1.46,
            "curlincline": 1.85,
            "pushdown": 2.07,
            "affondi": 1.85,
            "rdl": 1.86,
            "laterali": 2.06,
            "y": 2.17,
            "abductor": 1.94,
            "adductor": 1.94,
            "row": 2.05,
            "curlleg": 2.25,
        }[name]
        if name == "curlstand":
            scale = 1.83
    if name in ["row", "curlleg"]:
        width, height = 456, 366
    return width, height, scale, np.array(target), np.stack([x, y, z], 1)


def render(name, i, m):
    data = json.loads(Path(f"poses/{name}{i:02}.json").read_text())
    w, h, s, t, R = view(name, data)
    v = m.pose(data, name, (1 - np.cos(np.pi * i / 16)) / 2)
    parts = [geo(fit(v), f, c) for fit, f, c in m.parts] + [
        prop(*p) for p in data["props"]
    ]
    vertices = []
    faces = []
    offset = 0
    for a, b in parts:
        vertices.append(a)
        faces.append(b + offset)
        offset += len(a)
    a = np.vstack(vertices)
    b = np.vstack(faces)
    a[:, :3] = (a[:, :3] - t) @ R * [2 / s, 2 * w / h / s, -0.3]
    a[:, 3:6] = a[:, 3:6] @ R
    fb = ctx.simple_framebuffer((2 * w, 2 * h))
    fb.use()
    fb.clear(0.855, 0.875, 0.882, 1)
    vb = ctx.buffer(a.astype("f"))
    ib = ctx.buffer(b.astype("i"))
    vao = ctx.vertex_array(shader, [(vb, "3f 3f 3f", "p", "n", "c")], ib)
    vao.render()
    img = Image.frombytes("RGB", fb.size, fb.read()).transpose(
        Image.Transpose.FLIP_TOP_BOTTOM
    )
    for ob in [vao, ib, vb, fb]:
        ob.release()
    return img.resize((w, h), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    for style in sys.argv[1].split(","):
        m = Model(style)
        for name in sys.argv[3:]:
            print(style, name, flush=True)
            for i in map(int, sys.argv[2].split(",")):
                if Path(f"poses/{name}{i:02}.json").exists():
                    render(name, i, m).save(f"{name}-{style}{i:02}.png")
