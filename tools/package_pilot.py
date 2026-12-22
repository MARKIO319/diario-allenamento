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

import runpy
runpy.run_path("tools/catalog.py")
