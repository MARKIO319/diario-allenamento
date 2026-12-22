"""Dalla radice con Pillow, dopo i render Blender descritti in PILOT.md."""

from pathlib import Path
from PIL import Image, ImageFilter
import json

out = Path("media")
frames = Path("/tmp/frames")


def sequence(name, keys, duration):
    images = []
    for k in keys:
        with Image.open(frames / f"{name}{k:02}.png") as im:
            clean = im.convert("RGB").filter(ImageFilter.GaussianBlur(0.83))
            images.append(clean.resize((520, 312), Image.Resampling.LANCZOS))
    images[0].save(out / f"{name}.webp", quality=86)
    if len(images) > 1:
        images[0].save(
            out / f"{name}-loop.webp",
            save_all=True,
            append_images=images[1:],
            duration=duration,
            quality=75,
            method=5,
            loop=0,
            minimize_size=True,
        )


sequence("pressa", list(range(17)) + list(range(15, 0, -1)), 100)
sequence(
    "deadbug",
    list(range(21))
    + list(range(19, 0, -1))
    + [0]
    + list(range(41, 61))
    + list(range(59, 40, -1)),
    100,
)
sequence("side", [0], 0)

catalog = {}
for path in sorted(out.glob("*.gif")):
    catalog[path.stem] = [path.stem]
del catalog["hip"]
catalog.update(hip1=["hip"], hip3=["hip"], crunchl=[], tavolo=[])
for group, parts in dict(
    biceps=["curlstand", "curlincline"], triceps=["french", "pushdown"]
).items():
    catalog[group] = parts
    for part in parts:
        del catalog[part]

files = {}
for path in sorted(out.iterdir()):
    if path.suffix not in (".gif", ".webp"):
        continue
    pilot = path.suffix == ".webp"
    with Image.open(path) as im:
        files[path.name] = dict(
            size=list(im.size),
            bytes=path.stat().st_size,
            frames=im.n_frames,
            format=im.format,
            animated=im.n_frames > 1,
            source="tools/pilot.py" if pilot else "v0.5-verified",
            license=(
                "originale, diritti riservati"
                if pilot
                else "preesistente, licenza non verificata"
            ),
            review=(
                "pilot da validare"
                if pilot
                else "riferimento" if path.stem == "row" else "schema"
            ),
        )
data = dict(
    exercises=catalog,
    assets=files,
    pilot={"pressa": "Leg press 45°", "deadbug": "Dead bug", "side": "Side plank"},
)
Path("media-map.js").write_text(
    "const mediaMap = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
)
