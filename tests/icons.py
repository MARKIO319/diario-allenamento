"""Python + Playwright. Argomento facoltativo webkit per il secondo motore."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import shutil
import sys
from playwright.sync_api import sync_playwright


class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args):
        pass


with TemporaryDirectory() as tmp, sync_playwright() as pw:
    site = Path(tmp)/'diario-allenamento'
    site.mkdir()
    for f in ['index.html','archive.js','stats.js','media-map.js','sw.js','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png']:
        shutil.copy(f,site)
    for m in Path('.').glob('*.webmanifest'):shutil.copy(m,site)
    shutil.copytree('icons',site/'icons')
    shutil.copytree('variants',site/'variants')
    shutil.copytree('media',site/'media')
    server = ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=tmp))
    Thread(target=server.serve_forever,daemon=True).start()
    url = f'http://127.0.0.1:{server.server_port}/diario-allenamento/'
    webkit='webkit' in sys.argv
    engine=pw.webkit if webkit else pw.chromium
    ctx=engine.launch_persistent_context('',executable_path=None if webkit else shutil.which('chromium'),
        viewport={'width':375,'height':812},is_mobile=True,has_touch=True)
    p=ctx.new_page()
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    if not webkit:cdp=ctx.new_cdp_session(p)
    p.goto(url)
    p.wait_for_function("offlineStatus.textContent.includes('installate')",timeout=90000)
    assert p.evaluate('async()=> (await (await caches.open((await caches.keys())[0])).keys()).length')==146
    before=p.evaluate('state')
    p.click('#dataTab')
    assert p.is_visible('#exportAll') and not p.locator('#data #theme').count()
    p.click('#settingsTab')
    assert p.locator('[data-icon]').count()==6 and p.is_visible('#sound')
    assert p.is_visible('#theme') and p.is_visible('#settings [data-model]')
    def check(key):
        p.wait_for_selector('[data-icon='+key+'][aria-pressed=true]')
        assert p.locator('[data-icon][aria-pressed=true]').count()==1
        expected='apple-touch-icon.png' if key=='classic' else 'icons/'+key+'-180.png'
        assert p.get_attribute('[rel=apple-touch-icon]','href')==expected
        assert p.get_attribute('#appIcon','src')==expected
        p.evaluate('appIcon.decode()')
        assert p.evaluate('state')==before
    check('classic')
    for key in ['movimento','calisthenics','diario','premium','performance','classic']:
        p.click('[data-icon='+key+']')
        check(key)
        p.goto(url+'index.html')
        p.click('#settingsTab')
        check(key)
        if not webkit:
            result=cdp.send('Page.getAppManifest')
            assert result['url']==url+('manifest' if key=='classic' else key)+'.webmanifest',result
            assert not cdp.send('Page.getInstallabilityErrors')['installabilityErrors']
        print(key,'OK')
    server.shutdown()
    server.server_close()
    if not webkit:ctx.set_offline(True)
    for key in ['premium','performance','diario','classic','movimento','calisthenics']:
        p.click('[data-icon='+key+']')
        check(key)
        p.reload()
        p.click('#settingsTab')
        check(key)
        if not webkit and key in ('movimento','calisthenics'):
            p.select_option('#theme','light' if key=='movimento' else 'dark')
            p.screenshot(path='/tmp/'+key+'.png',full_page=True)
    p.evaluate("""()=>{const f=window.fetch; window.fetch=(url,...args)=>
        url==='premium.webmanifest'?Promise.reject(Error('offline')):f(url,...args)}""")
    p.click('[data-icon=premium]')
    check('classic')
    assert 'non disponibile' in p.inner_text('#iconStatus')
    p.evaluate("localStorage.setItem('diario.icon','../invalid')")
    p.reload()
    p.click('#settingsTab')
    check('classic')
    assert not errors,errors
    print('OK offline, persistenza e fallback')
    ctx.close()
