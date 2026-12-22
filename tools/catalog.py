from pathlib import Path
import json
import re
from PIL import Image

out = Path("media")
sources = json.loads(Path("tools/references.json").read_text())
plan = Path("index.html").read_text()
titles = dict(re.findall(r"E\('([^']+)','([^']+)'", plan))
titles.update(
    re.findall(r"\['(curlstand|curlincline|french|pushdown)','([^']+)'", plan)
)
titles["hip"] = titles["hip1"]
pending = {
    "hip": "Servono i riferimenti reali della macchina per il buco 1 e le posizioni N/T.",
    "shoulder": "Attrezzo e presa della pressa sopra la testa non indicati.",
    "lat": "Presa neutra nota. Da confermare larghezza e significato di 2″ giù, tempo o fermo.",
    "pulley": "Verificare la geometria della trazybar e le impugnature per gomiti alti.",
    "hyper": "Da distinguere panca inclinata e orizzontale e confermare la posizione del disco.",
    "slanci": "Da confermare direzione della diagonale e orientamento rispetto al cavo.",
    "french": "Da confermare attrezzo e presa sulla panca.",
    "crunchl": "Variante da confermare con la trainer.",
    "tavolo": "Variante da confermare con la trainer.",
}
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
            source=(
                (
                    "tools/pilot.py"
                    if path.stem.split("-")[0] in ("pressa", "side", "deadbug")
                    else "tools/series.py"
                )
                if pilot
                else "v0.5-verified"
            ),
            license=(
                "originale, diritti riservati"
                if pilot
                else "preesistente, licenza non verificata"
            ),
            review=(
                "controllo visivo, da validare con trainer"
                if pilot
                else (
                    "riferimento"
                    if path.stem == "row"
                    else "schema in attesa" if path.stem in pending else "fallback"
                )
            ),
        )
data = dict(
    exercises=catalog,
    assets=files,
    models={key: titles[key] for key in sources},
    references=sources,
    pending=pending,
    variants=titles,
)
Path("media-map.js").write_text(
    "const mediaMap = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
)

assert set(catalog) == set(re.findall(r"E\('([^']+)'", plan))
assert set(sources) == {p.stem for p in out.glob("*.webp") if "-loop" not in p.name}
rows = [
    "# Inventario 0.6",
    "",
    "Le fonti riguardano la tecnica. I rendering sono originali, con diritti riservati. Le GIF provengono da v0.5-verified, licenza esterna non accertata. Nessuna certificazione professionale. Dimensioni in byte dei file compressi.",
    "",
    "| ID | Variante | GIF | WebP posa | WebP ciclo | Stato |",
    "|---|---|---:|---:|---:|---|",
]
for key in sorted(set(sources) | set(pending) | {"row"}):

    def size(suffix):
        return files.get(key + suffix, {}).get("bytes", "—")

    label = pending.get(key, "Riferimento conservato")
    if key in sources:
        label = f"[3D da validare]({sources[key]})"
    rows.append(
        f"| {key} | {titles[key]} | {size('.gif')} | {size('.webp')} | {size('-loop.webp')} | {label} |"
    )
Path("INVENTARIO.md").write_text("\n".join(rows) + "\n")
