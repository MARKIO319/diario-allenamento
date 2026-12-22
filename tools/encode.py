"""Codifica i cicli aggiuntivi da 15 pose effettive e ritorno simmetrico."""

from pathlib import Path
from PIL import Image, ImageFilter
import sys

for name in sys.argv[1:]:
    frames = []
    for i in range(1 if name == "plank" else 15):
        with Image.open(f"/tmp/frames/{name}{i:02}.png") as im:
            frame = im.convert("RGB").filter(ImageFilter.GaussianBlur(0.76))
            frames.append(frame.resize((460, 276), Image.Resampling.LANCZOS))
    out = Path("media")
    frames[0].save(out / f"{name}.webp", quality=82)
    if len(frames) > 1:
        frames[0].save(
            out / f"{name}-loop.webp",
            save_all=True,
            append_images=frames[1:] + frames[-2:0:-1],
            loop=0,
            duration=110 if name == "affondi" else 100,
            quality=72,
            method=4,
            minimize_size=True,
        )
