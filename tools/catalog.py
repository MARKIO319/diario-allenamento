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
    "crunchl": "La L indica anche e ginocchia a 90° o gambe tese verticali? Quale tratto si solleva?",
    "tavolo": "Quali appoggi, quale orientamento del tronco e quali angoli di anche e ginocchia?",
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
for path in sorted([*out.iterdir(), *Path("variants").glob("*.webp")]):
    if path.suffix not in (".gif", ".webp"):
        continue
    model = path.suffix == ".webp"
    new = model or path.stem == "row"
    with Image.open(path) as im:
        for i in range(im.n_frames):
            im.seek(i)
            im.load()
        files[path.name] = dict(
            size=list(im.size),
            bytes=path.stat().st_size,
            frames=im.n_frames,
            format=im.format,
            animated=im.n_frames > 1,
            source=(
                "tools/curl061"
                if path.name.startswith("curlstand-") and path.parent.name == "variants"
                else "tools/atlas" if new else "v0.5-verified"
            ),
            license=(
                ("render originale da componenti CC0" if model else "schema originale")
                if new
                else "preesistente, licenza non verificata"
            ),
            review=(
                "variante da chiarire"
                if path.stem in pending
                else "controllo visivo, da validare con trainer"
            ),
        )
assert len(files) == 113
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
    "# Inventario 0.6.3",
    "",
    "Byte compressi per modalità, posa e ciclo sommati. Le fonti descrivono i gesti generali. Gli angoli specifici seguono la scheda. [Metodo e diritti](ATLANTE.md).",
    "",
    "| ID | Variante | Copertura | Schema 2D | Base 3D | Uomo | Donna | Riferimento o domanda per la trainer |",
    "|---|---|---|---:|---:|---:|---:|---|",
]
for key in sorted(set(sources) | set(pending)):

    def total(tag):
        stem = key + tag
        return (
            sum(
                files.get(stem + s, {}).get("bytes", 0) for s in [".webp", "-loop.webp"]
            )
            or "—"
        )

    gif = files.get(key + ".gif", {}).get("bytes", "—")
    if key in sources:
        label = f"[Da validare]({sources[key]})"
        assert all(total(tag) != "—" for tag in ["", "-uomo", "-donna"])
    else:
        label = pending[key]
    coverage = 4 if key in sources else int(gif != "—")
    rows.append(
        f"| {key} | {titles[key]} | {coverage}/4 | {gif} | {total('')} | {total('-uomo')} | {total('-donna')} | {label} |"
    )
Path("INVENTARIO.md").write_text("\n".join(rows) + "\n")
