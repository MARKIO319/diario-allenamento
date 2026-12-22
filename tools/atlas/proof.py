"""Create a comparative contact sheet and verify every compressed loop."""

from PIL import Image, ImageDraw, ImageFont, ImageOps
import json
from pathlib import Path

models = json.loads(Path("media-map.js").read_text().split(" = ", 1)[1].rstrip(";\n"))[
    "models"
]
keys = ["row", "curlstand", "pressa", "deadbug", "side", "pushdown"] + [
    k
    for k in models
    if k not in ["row", "curlstand", "pressa", "deadbug", "side", "pushdown"]
]
sheet = Image.new("RGB", (1120, 54 + len(keys) * 238), "#112d36")
draw = ImageDraw.Draw(sheet)
font = ImageFont.truetype("DejaVuSans.ttf", 22)
for j, label in enumerate(["Uomo", "Donna", "Base 3D", "Schema 2D"]):
    draw.text((280 * j + 12, 13), label, font=font, fill="#fbf7ef")
for i, key in enumerate(keys):
    y = i * 238 + 54
    draw.text((12, y), models[key], font=font, fill="#93e9cf")
    for j, style in enumerate(["uomo", "donna", "base", "gif"]):
        static = key in ("side", "plank")
        suffix = ".webp" if static else "-loop.webp"
        path = (
            "media/" + key + ".gif"
            if j == 3
            else (
                "media/" + key + suffix
                if j == 2
                else "variants/" + key + "-" + style + suffix
            )
        )
        with Image.open(path) as a:
            if j < 3:
                assert a.n_frames == (
                    1 if static else 128 if key == "deadbug" else 64
                ), path
                if not static:
                    assert a.info["loop"] == 0
                    for k in range(a.n_frames):
                        a.seek(k)
                        a.load()
                        assert a.info["duration"] == 45
            a.seek(0 if static else a.n_frames // (4 if key == "deadbug" else 2))
            sheet.paste(
                ImageOps.pad(a.convert("RGB"), (278, 196), color="#dadfe1"),
                (280 * j, y + 33),
            )
sheet.save("confronto-062.jpg", quality=89, optimize=True)
