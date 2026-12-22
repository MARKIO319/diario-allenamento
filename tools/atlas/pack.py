"""Encode rendered frames. Run from the temporary MakeHuman workspace."""

from pathlib import Path
from PIL import Image, ImageDraw
import json, sys, time

root = Path(__file__).resolve().parents[2]


def diagram(i):
    d = json.loads(Path(f"poses/row{i:02}.json").read_text())
    im = Image.new("RGB", (912, 732), "#edf4f4")
    draw = ImageDraw.Draw(im)

    def xy(p):
        return (round(405 + 455 * p[0]), round(666 - 455 * p[2]))

    def line(a, b, r, color):
        a, b = xy(a), xy(b)
        draw.line((a, b), color, r * 2)
        for x, y in [a, b]:
            draw.ellipse((x - r, y - r, x + r, y + r), color)

    for a, b, w, h, _ in d["props"][:4]:
        line(a, b, round(225 * h), "#789099")
    a, e, w, _, _ = d["arms"][1]
    h, k, l, *_ = d["legs"][1]
    line(h, k, 30, "#203445")
    line(k, l, 24, "#203445")
    line(l, [l[0] + 0.13, 0, 0], 20, "#334d5a")
    line(h, a, 48, "#157876")
    line(a, [a[0] + 0.177, 0, a[2] + 0.11], 27, "#be7953")
    line([a[0] + 0.177, 0, a[2] + 0.11], [a[0] + 0.18, 0, a[2] + 0.112], 51, "#d89569")
    c, axis = d["weights"][1]
    line(a, e, 21, "#11485b")
    line(e, c, 18, "#cc8358")
    line(e, e, 12, "#efb46e")
    line(
        [x - 0.11 * y for x, y in zip(c, axis)],
        [x + 0.11 * y for x, y in zip(c, axis)],
        9,
        "#233747",
    )
    for sign in (-1, 1):
        x, z = c[0] + sign * 0.09 * axis[0], c[2] + sign * 0.09 * axis[2]
        line([x, 0, z - 0.046], [x, 0, z + 0.046], 14, "#233747")
    return im.resize((456, 366), Image.Resampling.LANCZOS)


def loop(name):
    if name in ["plank", "side"]:
        return [0]
    order = list(range(33)) + list(range(31, 0, -1))
    if name == "deadbug":
        order += [0] + [i + 32 for i in order[1:]]
    return order


def pack(name, model):
    order = loop(name)
    frames = {}
    for i in sorted(set(order)):
        path = Path(f"{name}-{model}{i:02}.png")
        frames[i] = Image.open(path).convert("RGB")
    seq = [frames[i] for i in order]
    path = root / ("media/" + name if model == "base" else f"variants/{name}-{model}")
    seq[0].save(str(path) + ".webp", quality=85)
    if len(seq) > 1:
        seq[0].save(
            str(path) + "-loop.webp",
            save_all=True,
            append_images=seq[1:],
            duration=45,
            loop=0,
            quality=76,
            method=4,
            minimize_size=True,
        )
    if name == "row" and model == "base":
        pics = [diagram(i) for i in order[::2]]
        pics[0].save(
            root / "media/row.gif",
            save_all=True,
            append_images=pics[1:],
            duration=90,
            loop=0,
            optimize=True,
        )
    print(name, model, flush=True)


if __name__ == "__main__":
    for model in ["uomo", "donna", "base"]:
        for name in sys.argv[1:]:
            pack(name, model)
