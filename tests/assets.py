"""Eseguire dalla radice dopo ogni modifica agli asset."""
from pathlib import Path
import json
import hashlib

paths = ['index.html','archive.js','manifest.webmanifest','icon-192.png','icon-512.png']
paths += sorted(str(p) for p in Path('media').glob('*.gif'))
assert len(paths) == 28
paths += ["media-map.js"] + sorted(str(p) for p in Path("media").glob("*.webp"))
assert len(paths) == 57
paths += [f'variants/curlstand-{model}{suffix}.webp'
          for model in ['uomo','donna'] for suffix in ['','-loop']]
assert len(paths) == 61
assets = {p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in paths}
manifest = json.dumps(assets, indent=2)
version = hashlib.sha256(manifest.encode()).hexdigest()[:16]
sw = Path('sw.js')
body = sw.read_text().split('// Worker\n',1)[1]
sw.write_text(f"const VERSION = '{version}';\nconst ASSETS = {manifest};\n// Worker\n"+body)
