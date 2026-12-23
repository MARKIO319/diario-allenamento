"""Profili con dati sintetici su due dispositivi isolati."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,sys,copy

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

def upload(x,field='sheet',error=False):
    raw=x if isinstance(x,bytes) else json.dumps(x).encode()
    p.set_input_files('#'+field,dict(name='test.json',mimeType='application/json',buffer=raw))
    idle()
    if error:
        assert 'non riuscita' in p.inner_text('#message'),p.inner_text('#message')
        assert not p.locator('#confirmImport').count()
    else:
        p.wait_for_selector('#confirmImport')

def idle():
    p.wait_for_function("!document.querySelector('main').inert && !dirty")
def click(id):
    p.click('#'+id)
    idle()
def backup(id):
    with p.expect_download() as d: click(id)
    return json.loads(d.value.path().read_bytes())
def select(id,val):
    p.select_option('#'+id,val)
    idle()
def launch(persistent=False):
    c=pw.chromium.launch_persistent_context('',executable_path='/usr/bin/chromium',viewport={'width':375,'height':812},is_mobile=True,has_touch=True) if persistent else b.new_context(viewport={'width':375,'height':812},is_mobile=True,has_touch=True)
    page=c.new_page()
    page.set_default_timeout(12000)
    page.on('dialog',lambda d:d.accept())
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url)
    page.wait_for_selector('#week')
    page.wait_for_function("offlineStatus.textContent.includes('installate')",timeout=60000)
    return page

step=dict(sets=1,target=5)
ex=dict(id='test',name='Test',variant='A',difficulty='1',load='optional',rest=0,
        unit='seconds',instructions='Test',progression=[step,step])
plan=dict(id='test1',format='diario-scheda',schema=1,title='Test',weeks=2,
          days=[dict(id='d',name='<img src=x>',exercises=[ex,dict(ex,id='testB',unit='reps',load='none')])])
errors=[]
with sync_playwright() as pw:
    server=ThreadingHTTPServer(('127.0.0.1',0),Quiet)
    Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/index.html'
    webkit='webkit' in sys.argv
    b=pw.webkit.launch() if webkit else pw.chromium.launch(executable_path='/usr/bin/chromium')
    p=launch(not webkit)
    other=launch()
    if not webkit:
        cd=p.context.new_cdp_session(p)
        print('Installabilità',cd.send('Page.getInstallabilityErrors'))
        assert not cd.send('Page.getInstallabilityErrors')['installabilityErrors']
    server.shutdown()
    server.server_close()
    p.reload()
    p.wait_for_selector('#week')
    p.fill('#notes','origine è')
    idle()
    legacy=p.evaluate('state')
    first=p.evaluate('profile.id')
    click('dataTab')
    if not webkit:
        p.evaluate('window.scrollTo(0,0)')
        p.screenshot(path='/tmp/profili.png')
    click('create')
    assert p.evaluate('!state && !cycle && !profile.cycles.length')
    pid=p.evaluate('profile.id')
    p.fill('#profileName','Test à')
    click('rename')
    for bad in [b'{',b'\xff',dict(plan,weeks=True),dict(plan,id='meso1'),dict(plan,extra=1),
                dict(plan,days=plan['days']*2),dict(plan,days=[dict(plan['days'][0],exercises=[ex,ex])]),
                json.dumps(plan).replace('"id": "test1"', '"id":"x","id":"test1"').encode()]:
        upload(bad,error=True)
    upload(plan)
    assert p.evaluate('state===null')
    click('confirmImport')
    upload(plan,error=True)
    click('planTab')
    assert not p.locator('#plan img').count()
    assert p.locator('[data-field=kg]').last.is_disabled()
    p.locator('summary').first.click()
    p.locator('[data-field=kg]').first.fill('23')
    p.locator('[data-field=reps]').first.fill('6')
    p.locator('[data-field=done]').first.check()
    p.fill('#notes','test2')
    idle()
    select('week','2')
    assert '23 kg' in p.locator('.previous').text_content()
    click('dataTab')
    upload(dict(plan,id='test2'))
    click('confirmImport')
    assert p.evaluate('!prev(all[0][0],0,0) && !session().notes')
    select('cycles','test1')
    one=backup('export')
    assert one['data']['id']==pid and 'origine' not in json.dumps(one)
    full=backup('exportAll')
    assert full['data']['profiles'][0]['cycles'][0]['data']==legacy
    select('profiles',first)
    upload(one,'import',True)
    upload(plan)
    click('confirmImport')
    assert not p.evaluate('session().notes')
    select('profiles',pid)
    p.fill('#profileName','Cambio')
    click('rename')
    before=p.evaluate('library')
    upload(dict(one,sha256=''),'import',True)
    upload(one,'import')
    p.evaluate("""()=>{const put=IDBObjectStore.prototype.put;
        IDBObjectStore.prototype.put=function(...args){
          IDBObjectStore.prototype.put=put;this.transaction.abort()
        }}""")
    click('confirmImport')
    assert p.evaluate('library')==before and 'non riuscita' in p.inner_text('#message')
    p.reload()
    p.wait_for_selector('#week')
    assert p.evaluate('library')==before
    click('dataTab')
    upload(one,'import')
    click('confirmImport')
    assert p.evaluate('profile')==one['data']
    click('undo')
    click('confirmImport')
    assert p.evaluate('library')==before
    select('profiles',first)
    assert p.is_disabled('#undo')
    select('profiles',pid)
    undo_state=p.evaluate('recovery')
    upload(one,'import')
    p.evaluate('()=>{IDBObjectStore.prototype.put=function(){this.transaction.abort()}}')
    click('confirmImport')
    assert p.evaluate('transact().then(r=>r.copies)')==undo_state
    p.reload()
    p.wait_for_selector('#week')
    click('dataTab')
    for x in [legacy,p.evaluate("async data=>({format:'diario-meso',schema:2,data,sha256:await digest(data)})",legacy)]:
        upload(x,'import')
        click('confirmImport')
        assert p.evaluate('state')==legacy
    p=other
    click('dataTab')
    upload(one,'import')
    click('confirmImport')
    assert p.evaluate('profile')==one['data']
    previous=p.evaluate('library')
    upload(full,'import')
    click('confirmImport')
    assert p.evaluate('library')==full['data']
    assert backup('exportAll')==full
    click('undoAll')
    click('confirmImport')
    assert p.evaluate('library')==previous
    assert not errors,errors
    print('OK profili, cicli, collisioni, migrazione backup, trasferimento, rollback e recupero offline')
    b.close()
