"""Eseguire dalla radice con Python, Playwright e Chromium."""
import time
import json
import shutil
import subprocess
import tempfile
import threading
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

root = Path.cwd()
legacy = subprocess.check_output(['git','show','v0.3-verified:index.html']).decode()
html = Path('index.html').read_text()
assert 'el.onclick=()=>startTimer(+el.dataset.rest)' in html
assert "if(el.checked&&e.t&&j===Math.max(1,e.parts.length)-1)startTimer(e.t);" in html
assert subprocess.check_output(['git','show','v0.6.3-published:archive.js'])==subprocess.check_output(['git','show','v0.4-verified:archive.js'])
assert legacy.split('<script>')[1].split('function demo(e)')[0] in html


class Server(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,directory=tmp,**kwargs)

    def end_headers(self):
        self.send_header("Cache-Control","no-store")
        super().end_headers()

    def log_message(self,*args):
        pass


def visit(path=''):
    page = context.new_page()
    page.set_default_timeout(7000)
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.on('dialog',lambda dialog: dialog.accept())
    page.goto(url+path)
    page.wait_for_selector('#week')
    return page


def export(page):
    page.click('#dataTab')
    with page.expect_download() as download:
        page.click('#export')
    return json.loads(download.value.path().read_bytes())


def restore(page,data,message):
    page.evaluate("document.querySelector('#message').textContent=''")
    page.set_input_files('#import',dict(name='test.json',mimeType='application/json',
        buffer=data if isinstance(data,bytes) else json.dumps(data).encode()))
    page.wait_for_function("s=>document.querySelector('#message').textContent.includes(s)",arg=message)


with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    site = Path(tmp)/'diario-allenamento'
    site.mkdir()
    for path in ['sw.js','index.html']:
        (site/path).write_bytes(subprocess.check_output(['git','show','v0.3-verified:'+path]))
    for path in ['manifest.webmanifest','icon-192.png','icon-512.png']:
        (site/path).write_bytes(subprocess.check_output(['git','show','v0.6.3-published:'+path]))
    shutil.copytree('media',site/'media',ignore=shutil.ignore_patterns('*.webp'))
    def baseline(path):
        (site/path).write_bytes(subprocess.check_output(['git','show','v0.6.1-verified:'+str(path)]))
    baseline('media/row.gif')
    server = ThreadingHTTPServer(('127.0.0.1',0),Server)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url = f'http://127.0.0.1:{server.server_port}/diario-allenamento/'
    context = pw.chromium.launch_persistent_context('',executable_path=shutil.which('chromium'),viewport={'width':390,'height':844})
    errors = []
    p = visit()
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    p.locator('summary').first.click()
    kg = '[data-field=kg]'
    p.locator(kg).first.fill('12,5')
    p.fill('#notes','Test à è 🏋')
    p.evaluate('queue')
    old = export(p)
    assert old['version']==1
    print('0.3 OK')
    for path in ['archive.js','index.html','sw.js']:
        (site/path).write_bytes(subprocess.check_output(['git','show','v0.4-verified:'+path]))
    p.evaluate("""async()=>{const r=await navigator.serviceWorker.getRegistration();
        await r.update()}""")
    p.wait_for_function("async()=>!!(await navigator.serviceWorker.getRegistration()).waiting")
    assert '0.3' in p.inner_text('.footer')
    observer = context.new_page()
    observer.goto(url+'../')
    p.close()
    def wait_active(previous_cache):
        for _ in range(100):
            if observer.evaluate('''async ([url,key])=>{
                const reg=await navigator.serviceWorker.getRegistration(url);
                return reg?.active?.state==='activated' && !reg.waiting &&
                  !(await caches.keys()).includes(key);
            }''',[url,previous_cache]):
                return
            observer.wait_for_timeout(200)
        raise AssertionError('Worker non attivo')

    wait_active('meso-diario-v3')
    # Nessun client aperto durante il passaggio.
    p = visit('index.html')
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert '0.4' in p.inner_text('.footer')
    assert p.evaluate('db.version')==2
    assert p.evaluate("localStorage.getItem(key)===JSON.stringify(state)")
    assert p.locator(kg).first.input_value()=='12,5'
    previous = export(p)
    assert previous['schema']==2
    old_cache = p.evaluate('caches.keys().then(keys=>keys.find(k=>k.startsWith("diario-meso:")))')
    for path in ['archive.js','index.html','sw.js']:
        (site/path).write_bytes(subprocess.check_output(['git','show','v0.5-verified:'+path]))
    p.evaluate("async()=> (await navigator.serviceWorker.getRegistration()).update().then(()=>true)")
    p.wait_for_function("async()=>!!(await navigator.serviceWorker.getRegistration()).waiting")
    assert '0.4' in p.inner_text('.footer')
    p.close()
    wait_active(old_cache)
    p = visit()
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert '0.5' in p.inner_text('.footer')
    assert p.evaluate('db.version')==2
    assert p.evaluate('state')==previous['data']
    # Aggiornamento a cache vuota per la nuova versione, con la 0.5 attiva.
    def cache_info():
        return p.evaluate("""async()=>{
          const key=(await caches.keys()).find(k=>k.startsWith('diario-meso:'));
          const c=await caches.open(key), paths=await c.keys();
          const sizes=await Promise.all(paths.map(async r=>(await (await c.match(r)).arrayBuffer()).byteLength));
          return [key,paths.length,sizes.reduce((a,b)=>a+b,0)]
        }""")
    old_cache,n,baseline_bytes=cache_info()
    assert n==28
    for path in ['media-map.js','index.html','sw.js']:
        (site/path).write_bytes(subprocess.check_output(['git','show','v0.6-published:'+path]))
    for path in Path('media').glob('*.webp'):
        if not path.stem.startswith('row'):
            baseline(path)
    p.evaluate("async()=> (await navigator.serviceWorker.getRegistration()).update().then(()=>true)")
    p.wait_for_function("async()=>!!(await navigator.serviceWorker.getRegistration()).waiting")
    assert '0.5' in p.inner_text('.footer')
    p.close()
    wait_active(old_cache)
    p=visit('index.html')
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert '0.6' in p.inner_text('.footer')
    assert p.evaluate('state')==previous['data']
    key,n,new_bytes=cache_info()
    assert n==57 and key!=old_cache
    print('Cache 0.5 / 0.6',baseline_bytes,new_bytes)
    (site/'variants').mkdir()
    for path in Path('variants').glob('curlstand*.webp'):
        baseline(path)
    for path in ['index.html','sw.js']:
        baseline(path)
    start=time.monotonic()
    p.evaluate("async()=> (await navigator.serviceWorker.getRegistration()).update().then(()=>true)")
    p.wait_for_function("async()=>!!(await navigator.serviceWorker.getRegistration()).waiting")
    assert '0.6.1' not in p.inner_text('.footer')
    p.close()
    wait_active(key)
    p=visit('index.html')
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert '0.6.1' in p.inner_text('.footer')
    assert p.evaluate('state')==previous['data']
    latest,n,total=cache_info()
    assert n==61 and latest!=key
    print('Cache 0.6.1',total,'delta',total-new_bytes,'secondi',time.monotonic()-start)
    p.evaluate("localStorage.setItem('meso.demo.model','donna')")
    subprocess.run(['git','archive','--format=tar','v0.6.2-published','media','variants','media-map.js','index.html','sw.js'],
                   check=True,stdout=(Path(tmp)/'published.tar').open('wb'))
    subprocess.run(['tar','xf',str(Path(tmp)/'published.tar'),'-C',str(site)],check=True)
    start=time.monotonic()
    p.evaluate("async()=> (await navigator.serviceWorker.getRegistration()).update().then(()=>true)")
    p.wait_for_function("async()=>!!(await navigator.serviceWorker.getRegistration()).waiting")
    assert '0.6.1' in p.inner_text('.footer')
    p.close()
    wait_active(latest)
    p=visit('index.html')
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert '0.6.2' in p.inner_text('.footer')
    assert p.evaluate('state')==previous['data'] and p.evaluate('preferred')=='donna'
    current,n,payload=cache_info()
    assert n==119 and current!=latest
    print('Cache 0.6.2',payload,'delta',payload-total,'secondi',time.monotonic()-start)
    p.evaluate("localStorage.setItem('meso.demo.model.pressa','gif')")
    subprocess.run(['git','archive','--format=tar','v0.6.3-published','media','variants'],
                   check=True,stdout=(Path(tmp)/'published.tar').open('wb'))
    subprocess.run(['tar','xf',str(Path(tmp)/'published.tar'),'-C',str(site)],check=True)
    for path in ['index.html','media-map.js','sw.js']:
        (site/path).write_bytes(subprocess.check_output(['git','show','v0.6.3-published:'+path]))
    start=time.monotonic()
    p.evaluate("async()=> (await navigator.serviceWorker.getRegistration()).update().then(()=>true)")
    p.wait_for_function("async()=>!!(await navigator.serviceWorker.getRegistration()).waiting")
    assert '0.6.2' in p.inner_text('.footer')
    p.close()
    wait_active(current)
    p=visit('index.html')
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert '0.6.3' in p.inner_text('.footer')
    assert p.evaluate('state')==previous['data'] and p.evaluate('preferred')=='donna'
    assert p.locator('[data-media=pressa] img').get_attribute('src')=='variants/pressa-donna.webp'
    assert not p.locator('#plan [data-model]').count()
    final,n,size=cache_info()
    assert n==119 and final!=current
    print('Cache 0.6.3',size,'delta',size-payload,'secondi',time.monotonic()-start)
    p.click('#dataTab')
    restore(p,previous,'completato')
    p.click('#planTab')
    manifest = context.new_cdp_session(p)
    assert not manifest.send('Page.getAppManifest')['errors']
    issues = manifest.send('Page.getInstallabilityErrors')['installabilityErrors']
    assert not issues, issues
    context.set_offline(True)
    p.reload()
    p.wait_for_selector('#week')
    assert p.input_value('#notes')=='Test à è 🏋'
    assert p.evaluate("""async()=>{const paths=await (await caches.open((await caches.keys())
      .find(k=>k.startsWith('diario-meso:')))).keys();
      const gifs=paths.filter(r=>r.url.endsWith('.gif'));
      await Promise.all(gifs.map(r=>{const img=new Image();img.src=r.url;return img.decode()}));
      return gifs.length}""")==23
    print('Upgrade, persistenza e GIF offline OK')
    p.locator('[data-rest]').first.click()
    assert p.is_visible('#timer')
    p.click('#stop')
    p.locator('[data-field=done]').first.check()
    assert p.is_visible('#timer') and p.inner_text('#count').startswith('1/')
    p.click('#stop')
    p.fill('#notes','B')
    backup = export(p)
    assert backup['schema']==2
    p.wait_for_function("!document.querySelector('#lastExport').textContent.includes('nessuna')")
    failed = 'non riuscita'
    for bad in [b'{',b'\xff',{},dict(old,version=9),dict(old,sessions=[]),dict(old,week=8),
                dict(old,sessions={'__proto__':{}}),dict(backup,schema=3),dict(backup,sha256=''),
                dict(old,sessions={'meso1:1:0':dict(old['sessions']['meso1:1:0'],sets={})})]:
        restore(p,bad,failed)
    assert p.input_value('#notes')=='B'
    restore(p,old,'completato')
    assert p.input_value('#notes')=='Test à è 🏋'
    p.reload()
    p.click('#dataTab')
    assert 'nessuna' not in p.inner_text('#lastExport')
    p.click('#undo')
    p.wait_for_function("notes.value==='B'")
    # Simula spazio esaurito prima della copia.
    p.evaluate("""()=>{const put=IDBObjectStore.prototype.put;
        IDBObjectStore.prototype.put=function(...args){
          if(args[1]==='previous') throw new DOMException('test','QuotaExceededError');
          return put.apply(this,args);
        }}""")
    restore(p,old,failed)
    p.reload()
    p.wait_for_selector('#week')
    assert p.input_value('#notes')=='B'
    p.click('#dataTab')
    # Fallimento dopo l'accodamento della copia e della sostituzione.
    p.evaluate("""()=>{const put=IDBObjectStore.prototype.put;
        IDBObjectStore.prototype.put=function(...args){
          const result=put.apply(this,args);
          if(args[1]==='revision') this.transaction.abort();
          return result;
        }}""")
    restore(p,old,failed)
    p.reload()
    p.wait_for_selector('#week')
    assert p.input_value('#notes')=='B'
    assert p.evaluate("recovery.sessions['meso1:1:0'].notes")=='Test à è 🏋'
    p.click('#dataTab')
    restore(p,old,'completato')
    restore(p,backup,'completato')
    print('Timer, backup, rollback e recupero OK')
    other = visit()
    p.click('#planTab')
    p.fill('#notes','C')
    p.evaluate('queue')
    other.fill('#notes','D')
    other.evaluate('queue')
    assert other.evaluate('dirty')
    other.close()
    p.reload()
    p.wait_for_selector('#week')
    assert p.input_value('#notes')=='C'
    for w in range(1,8):
        p.select_option('#week',str(w))
        for d in range(5):
            p.select_option('#day',str(d))
            assert p.evaluate('!!validate(state)')
    p.evaluate('queue')
    assert not p.evaluate('dirty')
    context.set_offline(False)
    before=p.evaluate('state')
    for path in ['index.html','archive.js','sw.js','icon-192.png','icon-512.png','apple-touch-icon.png','manifest.webmanifest']:
        (site/path).write_bytes(subprocess.check_output(['git','show','v0.7-published:'+path]))
    p.evaluate("async()=> (await navigator.serviceWorker.getRegistration()).update().then(()=>true)")
    p.wait_for_function("async()=>!!(await navigator.serviceWorker.getRegistration()).waiting")
    p.close()
    wait_active(final)
    p=visit('index.html')
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert '0.7' in p.inner_text('.footer')
    assert p.evaluate('db.version')==3 and p.evaluate('state')==before
    assert p.evaluate('preferred')=='donna'
    new,n,total=cache_info()
    assert n==120 and new!=final
    print('Cache 0.7',total,'delta',total-size)
    for folder in ['media','variants']:
        shutil.copytree(folder,site/folder,dirs_exist_ok=True)
    for path in ['index.html','archive.js','stats.js','media-map.js','sw.js']:
        (site/path).write_bytes(subprocess.check_output(['git','show','v0.8-published:'+path]))
    p.evaluate("async()=> (await navigator.serviceWorker.getRegistration()).update().then(()=>true)")
    p.wait_for_function("async()=>!!(await navigator.serviceWorker.getRegistration()).waiting")
    p.close()
    wait_active(new)
    p=visit('index.html')
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert '0.8' in p.inner_text('.footer') and p.evaluate('state')==before
    current,n,total8=cache_info()
    assert n==121 and current!=new
    print('Cache 0.8',total8,'delta',total8-total)
    for path in ['index.html','stats.js','sw.js']:
        (site/path).write_bytes(subprocess.check_output(['git','show','v0.9-published:'+path]))
    p.evaluate("async()=> (await navigator.serviceWorker.getRegistration()).update().then(()=>true)")
    p.wait_for_function("async()=>!!(await navigator.serviceWorker.getRegistration()).waiting")
    p.close()
    wait_active(current)
    p=visit('index.html')
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert '0.9' in p.inner_text('.footer') and p.evaluate('state')==before
    updated,n,total9=cache_info()
    assert n==121 and updated!=current
    print('Cache 0.9',total9,'delta',total9-total8)
    for m in Path('.').glob('*.webmanifest'):shutil.copy(m,site)
    shutil.copytree('icons',site/'icons')
    previous=updated
    for path in ['index.html','stats.js','sw.js']:
        shutil.copy(path,site)
    p.evaluate("async()=> (await navigator.serviceWorker.getRegistration()).update().then(()=>true)")
    p.wait_for_function("async()=>!!(await navigator.serviceWorker.getRegistration()).waiting")
    p.close()
    wait_active(previous)
    p=visit('index.html')
    p.wait_for_function("offlineStatus.textContent.includes('installate')")
    assert '1.0' in p.inner_text('.footer') and p.evaluate('state')==before
    updated,n,total10=cache_info()
    assert n==146 and updated!=previous
    print('Cache 1.0',total10,'delta',total10-total9)
    # Origine distinta, avvio senza dati e migrazione da solo localStorage.
    for seed in [None,old,dict(old,version=99)]:
        isolated = context.browser.new_context() if context.browser else None
        if isolated is None:
            auxiliary = pw.chromium.launch(executable_path=shutil.which('chromium'))
            isolated = auxiliary.new_context()
        q = isolated.new_page()
        q.goto(url+'../')
        if seed:
            q.evaluate("data=>localStorage.setItem('meso.diario.v1',JSON.stringify(data))",arg=seed)
        q.goto(url)
        if seed and seed['version']==99:
            q.wait_for_function("document.querySelector('#status').classList.contains('warn')")
            assert q.evaluate("JSON.parse(localStorage.getItem(key)).version")==99
            assert q.is_disabled('#dataTab')
        else:
            q.wait_for_selector('#week')
            assert q.input_value('#notes')==('Test à è 🏋' if seed else '')
        isolated.close()
        if not context.browser:
            auxiliary.close()
    # Nuova build con un asset corrotto: il worker attivo deve sopravvivere.
    (site/'sw.js').write_text(Path('sw.js').read_text().replace('const VERSION = \'',"const VERSION = 'bad"))
    (site/'archive.js').write_text('// incomplete')
    p.evaluate("""async()=>{const reg=await navigator.serviceWorker.getRegistration();
        await reg.update()}""")
    p.wait_for_function("offlineStatus.textContent.includes('non riuscito')")
    assert p.evaluate("async key=>(await caches.keys()).filter(k=>k.startsWith('diario-meso:')).join()===key",updated)
    context.set_offline(True)
    p.reload()
    p.wait_for_selector('#week')
    assert p.evaluate("state.sessions['meso1:1:0'].notes")== 'C'
    assert not errors,errors
    print('Concorrenza, 21 giornate e 14 circuiti OK')
    context.close()
    server.shutdown()
