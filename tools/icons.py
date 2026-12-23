"""Rigenera soltanto i pacchetti alternativi dalla radice del progetto."""
from pathlib import Path
import json,shutil
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=shutil.which('chromium'))
    page=browser.new_page()
    for key in ['premium','diario','performance','movimento','calisthenics']:
        manifest=json.loads(Path('manifest.webmanifest').read_text())
        svg=Path(f'icons/{key}.svg').read_text()
        for size in (180,192,512):
            page.set_viewport_size({'width':size,'height':size})
            page.set_content('<style>body{margin:0}svg{width:100%;height:100%}</style>'+svg)
            page.screenshot(path=f'icons/{key}-{size}.png')
        for icon in manifest['icons']:
            icon['src']=icon['src'].replace('icon-',f'icons/{key}-')
        Path(f'{key}.webmanifest').write_text(json.dumps(manifest,indent=2)+'\n')
    browser.close()
