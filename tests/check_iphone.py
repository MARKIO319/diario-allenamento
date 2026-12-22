"""Verifica in profilo vuoto. Non usare mai l'origine di produzione."""
import re
import shutil
import sys
from playwright.sync_api import sync_playwright
from iphone import files

url = sys.argv[1]
if url != 'http://127.0.0.1:8765/' and not re.fullmatch(r'https://[a-z0-9-]+\.trycloudflare\.com/',url):
    raise ValueError('Origine non ammessa')
with sync_playwright() as pw:
    ctx = pw.chromium.launch_persistent_context('',executable_path=shutil.which('chromium'))
    page = ctx.new_page()
    page.goto(url)
    assert page.url == url and page.evaluate('isSecureContext')
    page.wait_for_selector('#week')
    page.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert page.evaluate("async()=> (await navigator.serviceWorker.ready).scope")==url
    for path,(mime,body) in files.items():
        response = ctx.request.get(url+path[1:],max_redirects=0)
        assert response.status==200 and response.body()==body,path
        assert response.headers['content-type'].split(';')[0]==mime.split(';')[0],path
    dev = ctx.new_cdp_session(page)
    assert not dev.send('Page.getAppManifest')['errors']
    assert not dev.send('Page.getInstallabilityErrors')['installabilityErrors']
    page.fill('#notes','Test offline')
    page.evaluate('queue')
    assert page.evaluate("db.name==='DiarioMeso' && db.version===1 && storage.includes('salvato') && !storage.includes('alternativo')")
    ctx.set_offline(True)
    page.goto(url+'index.html')
    page.wait_for_selector('#week')
    assert page.input_value('#notes')=='Test offline'
    assert page.evaluate("""async()=>{const cache=await caches.open('meso-diario-v3');
      const paths=await cache.keys();
      const gifs=paths.filter(r=>r.url.endsWith('.gif'));
      await Promise.all(gifs.map(r=>{const img=new Image();img.src=r.url;return img.decode()}));
      return gifs.length===23 && paths.length===28}""")
    print('Baseline OK',url)
    ctx.close()
