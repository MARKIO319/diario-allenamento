"""Encode only complete sequences. Original curl variants remain byte-identical."""

from pathlib import Path
from PIL import Image
import oidn as od
import numpy as np
import sys

root = Path(__file__).resolve().parents[2]
src = Path("frames063")
dst = Path("clean063")
dst.mkdir(exist_ok=True)
device = od.NewDevice()
od.CommitDevice(device)
filters = {}


def clean(path):
    output = dst / path.name
    if not output.exists() or output.stat().st_mtime < path.stat().st_mtime:
        img = Image.open(path).convert("RGB")
        w, h = img.size
        if img.size not in filters:
            f = od.NewFilter(device, "RT")
            a = np.empty((h, w, 3), dtype="f")
            b = np.empty_like(a)
            for label, arr in [("color", a), ("output", b)]:
                od.SetSharedFilterImage(f, label, arr, od.FORMAT_FLOAT3, w, h)
            od.CommitFilter(f)
            filters[img.size] = f, a, b
        f, a, b = filters[img.size]
        a[:] = np.asarray(img, dtype="f") / 255
        od.ExecuteFilter(f)
        Image.fromarray(np.uint8(255 * np.clip(b * 0.98 + a * 0.02, 0, 1))).save(
            output, compress_level=1
        )
    return Image.open(output).convert("RGB")


def order(name):
    if name in ("side", "plank"):
        return [0]
    seq = list(range(0, 33, 2)) + list(range(30, 0, -2))
    if name == "deadbug":
        seq += [0] + [32 + i for i in seq[1:]]
    return seq


def encode(name, style):
    if name == "curlstand" and style != "base":
        return
    keys = order(name)
    frames = {k: clean(src / f"{name}-{style}{k:02}.png") for k in sorted(set(keys))}
    prefix = root / ("media/" + name if style == "base" else f"variants/{name}-{style}")
    seq = [frames[k] for k in keys]
    seq[0].save(str(prefix) + ".webp", quality=86, method=5)
    if len(seq) > 1:
        seq[0].save(
            str(prefix) + "-loop.webp",
            save_all=True,
            append_images=seq[1:],
            loop=0,
            duration=88,
            quality=73,
            minimize_size=True,
            method=4,
        )
    print(name, style, flush=True)


if __name__ == "__main__":
    for name in sys.argv[2:]:
        encode(name, sys.argv[1])
