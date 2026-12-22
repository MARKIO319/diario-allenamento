"""Tavola di confronto dai file WebP distribuiti. Nessun dato utente."""

from PIL import Image, ImageDraw, ImageFont
import json
from pathlib import Path

data = json.loads(Path("media-map.js").read_text().split(" = ", 1)[1].rstrip(";\n"))
models = data["models"]
canvas = Image.new("RGB", (1200, 1850), "#112e39")
draw = ImageDraw.Draw(canvas)
font = lambda size: ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size
)
draw.text(
    (22, 14),
    "DIARIO ALLENAMENTO    /    0.6     •     PROVINO 3D",
    fill="#a7eadf",
    font=font(27),
)
draw.text(
    (22, 59),
    "Partenza e posizione finale     ·     Le due tenute sono statiche",
    fill="white",
    font=font(22),
)
for i, key in enumerate(
    "pressa affondi abductor adductor laterali y rdl curlleg curlstand curlincline pushdown crunch deadbug plank side".split()
):
    x = 18 + 588 * (i % 2)
    y = 110 + 215 * (i // 2)
    draw.text((x, y), f"{i+1:02d}    {models[key]}", fill="#f6faf9", font=font(21))
    animated = Path(f"media/{key}-loop.webp")
    if not animated.exists():
        src = Image.open(f"media/{key}.webp")
        canvas.paste(src.resize((280, 168)), (x + 140, y + 34))
        continue
    with Image.open(animated) as im:
        for col, frame in enumerate([0, im.n_frames // 2 if key != "deadbug" else 20]):
            im.seek(frame)
            canvas.paste(im.convert("RGB").resize((280, 168)), (x + col * 284, y + 34))
draw.text((608, 1650), "Verifica richiesta", fill="#a7eadf", font=font(25))
draw.multiline_text(
    (608, 1705),
    "Appoggi e attrezzi\nAmpiezza del gesto\nLeggibilità su iPhone",
    fill="white",
    font=font(21),
    spacing=9,
)
canvas.save("anteprima.jpg", quality=89)
