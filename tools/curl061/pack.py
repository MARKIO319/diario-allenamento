"""Build offline WebP variants and the review sheet from the rendered keys."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

root = Path(__file__).resolve().parents[2]
out = root / "variants"
out.mkdir(exist_ok=True)
sheet = Image.new("RGB", (960, 1160), "#102a32")
draw = ImageDraw.Draw(sheet)
font = ImageFont.truetype("DejaVuSans.ttf", 21)


def caption(x, y, msg):
    draw.text((x + 16, y + 8), msg, font=font, fill="#f6fbfa")


for i, (src, label) in enumerate(
    [
        ("row.gif", "Rematore 32°  /  riferimento"),
        ("curlstand.webp", "Curl standard  /  0.6"),
    ]
):
    caption(i * 480, 0, label)
    img = Image.open(root / "media" / src).convert("RGB")
    sheet.paste(ImageOps.pad(img, (478, 232), color="#e9efef"), (480 * i, 42))
for i, (key, label) in enumerate([("male", "uomo"), ("female", "donna")]):
    frames = [
        Image.open(f"clean/{key}{j:02}.png")
        .convert("RGB")
        .resize((432, 540), Image.Resampling.LANCZOS)
        for j in range(21)
    ]
    target = out / f"curlstand-{label}.webp"
    frames[0].save(target, quality=87, method=5)
    loop = target.with_name(target.stem + "-loop.webp")
    frames[0].save(
        loop,
        save_all=True,
        append_images=frames[1:] + frames[-2:0:-1],
        duration=70,
        loop=0,
        quality=73,
        method=4,
        minimize_size=True,
    )
    y = 280 + i * 440
    caption(
        0,
        y,
        "Curl in piedi  /  " + label + "      •      partenza, flessione, punto alto",
    )
    with Image.open(loop) as anim:
        assert anim.n_frames == 40 and anim.info["loop"] == 0
        for j in range(anim.n_frames):
            anim.seek(j)
            anim.load()
            assert anim.info["duration"] == 70
            if j in (0, 10, 20):
                sheet.paste(anim.resize((318, 398)), (32 * j, y + 40))
    print(label, target.stat().st_size, loop.stat().st_size)
sheet.save(root / "confronto-061.jpg", quality=91, optimize=True)
