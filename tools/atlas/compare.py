"""Read the published baseline from Git. Keep both versions at their true aspect."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageOps, ImageFont
import io, subprocess

sheet = Image.new("RGB", (1056, 1510), "#102a32")
draw = ImageDraw.Draw(sheet)
font = ImageFont.truetype("DejaVuSans.ttf", 23)
for j, label in enumerate(("0.6.2  /  prima", "0.6.3  /  palestra")):
    draw.text((j * 528 + 14, 12), label, font=font, fill="white")
for i, (name, title, model) in enumerate(
    [
        ("curlstand", "Curl in piedi", "uomo"),
        ("curlstand", "Curl in piedi", "donna"),
        ("row", "Rematore panca 32°", "uomo"),
        ("plank", "Plank", "uomo"),
    ]
):
    y = 54 + i * 364
    draw.text((14, y), title + "   ·   " + model, font=font, fill="#92e5d4")
    path = f"variants/{name}-{model}" + ("" if name == "plank" else "-loop") + ".webp"
    for j, src in enumerate(
        [
            io.BytesIO(
                subprocess.check_output(["git", "show", "v0.6.2-published:" + path])
            ),
            path,
        ]
    ):
        im = Image.open(src)
        for k in range(1 if name == "plank" else 2):
            im.seek(k * (im.n_frames // 2))
            w = 524 if name == "plank" else 261
            sheet.paste(
                ImageOps.pad(im.convert("RGB"), (w, 314), color="#203943"),
                (528 * j + k * 262, y + 36),
            )
sheet.save("confronto-063.jpg", quality=92, optimize=True)
