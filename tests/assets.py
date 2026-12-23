"""Eseguire dalla radice dopo ogni modifica agli asset."""
from pathlib import Path
import json
import hashlib

paths = ['index.html','archive.js','manifest.webmanifest','icon-192.png','icon-512.png']
paths += sorted(str(p) for p in Path('media').glob('*.gif'))
assert len(paths) == 28
paths += ["media-map.js"] + sorted(str(p) for p in Path("media").glob("*.webp"))
paths += sorted(str(p) for p in Path("variants").glob("*.webp"))
assert len(paths)==119
paths.append("apple-touch-icon.png")
paths.append("stats.js")
paths += sorted(str(p) for p in Path('icons').iterdir() if p.suffix in ('.png','.svg'))
paths += sorted(str(p) for p in Path('.').glob('*.webmanifest') if p.name!='manifest.webmanifest')
assert len(paths)==146
assets = {p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in paths}
manifest = json.dumps(assets, indent=2)
sw = Path('sw.js')
body = sw.read_text().split('// Worker\n',1)[1]
# Anche una modifica della sola logica del worker deve isolare la cache candidata.
version = hashlib.sha256((manifest+'\n'+body).encode()).hexdigest()[:16]
sw.write_text(f"const VERSION = '{version}';\nconst ASSETS = {manifest};\n// Worker\n"+body)
