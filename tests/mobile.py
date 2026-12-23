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


def finish_timer():
    page.evaluate('timerEnd=Date.now()')
    page.wait_for_function("timer.classList.contains('hidden') && clock.textContent==='00:00'")


def saved():
    page.wait_for_function('!dirty')
    page.evaluate('queue')
    assert not page.evaluate('dirty')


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
    webkit = 'webkit' in sys.argv
    browser = pw.webkit.launch() if webkit else pw.chromium.launch(executable_path=shutil.which('chromium'))
    context = browser.new_context(viewport={'width':375,'height':812},is_mobile=True,has_touch=True)
    page = context.new_page()
    page.set_default_timeout(9000)
    errors = []
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.add_init_script("""window.tones=0;
        const original=OscillatorNode.prototype.start;
        OscillatorNode.prototype.start=function(...args){
          const result=original.apply(this,args);window.tones++;return result;
        }""")
    page.goto(url)
    page.wait_for_selector('#week')
    page.wait_for_function("offlineStatus.textContent.includes('installate')",timeout=30000)
    server.shutdown()
    server.server_close()
    if not webkit:
        context.set_offline(True)
    page.goto(url+'index.html')
    page.wait_for_selector('#week')
    page.emulate_media(reduced_motion='reduce')
    models=set('row pressa deadbug side plank affondi abductor adductor laterali y rdl curlleg curlstand curlincline pushdown crunch'.split())
    assert set(page.evaluate('Object.keys(mediaMap.models)'))==models
    page.select_option('#day','1')
    seen=set()
    times=[]
    decoded=set()
    def choose(value):
        page.tap('#settingsTab')
        picker=page.locator('#settings [data-model]')
        assert picker.locator('option').all_text_contents()==['Base 3D','Uomo','Donna','Schema 2D']
        picker.select_option(value)
        page.tap('#planTab')
        assert not page.locator('#plan [data-model]').count()

    for choice in ['standard','uomo','donna','gif']:
        choose(choice)
        for day in range(5):
            page.select_option('#day',str(day))
            for card in page.locator('details[data-e]').all():
                key=card.get_attribute('data-e')
                expected={'hip1':['hip'],'hip3':['hip'],'crunchl':[],'tavolo':[],
                          'biceps':['curlstand','curlincline'],'triceps':['french','pushdown']}.get(key,[key])
                assert card.locator('.demo').evaluate_all('cards=>cards.map(c=>c.dataset.media)')==expected
                assert not card.locator('select').count()
                if not expected:
                    assert not card.locator('img').count()
                    continue
                card.locator('summary').click()
                page.wait_for_function('key=>state.open===key',arg=key)
                for asset in expected:
                    seen.add(asset)
                    demo=card.locator(f'[data-media="{asset}"]')
                    img=demo.locator('img')
                    play=demo.locator('[data-play]')
                    static=asset in ('plank','side')
                    assert play.count()==int(not static)
                    img.evaluate("i=>i.loading='eager'")
                    def verify(path):
                        assert img.get_attribute('src')==path,(asset,path,img.get_attribute('src'))
                        duration=img.evaluate("""async i=>{const t=performance.now();await i.decode();
                            if(!i.naturalWidth)throw Error(i.src);return performance.now()-t}""")
                        decoded.add(path)
                        times.append(duration)
                    if asset in models and choice!='gif':
                        prefix='media/'+asset if choice=='standard' else f'variants/{asset}-{choice}'
                        verify(prefix+'.webp')
                        if not static:
                            play.tap()
                            verify(prefix+'-loop.webp')
                            play.tap()
                            verify(prefix+'.webp')
                    else:
                        if asset not in models:
                            assert 'da confermare' in demo.locator('[data-caption]').inner_text()
                        if not static:
                            assert not img.is_visible()
                            play.tap()
                        verify('media/'+asset+'.gif')
                        if not static:
                            play.tap()
                            assert not img.is_visible()
                    if asset=='curlstand' and choice=='donna':
                        saved()
                        before=page.evaluate('state')
                        page.evaluate("localStorage.setItem('meso.demo.model.curlstand','uomo')")
                        page.reload()
                        page.wait_for_selector('#week')
                        verify('variants/curlstand-donna.webp')
                        assert card.locator('[data-media=curlincline] img').get_attribute('src')=='variants/curlincline-donna.webp'
                        fail="i=>i.dispatchEvent(new Event('error'))"
                        img.evaluate(fail)
                        verify('media/curlstand.webp')
                        assert 'Base 3D' in demo.locator('[data-caption]').inner_text()
                        img.evaluate(fail)
                        play.tap()
                        verify('media/curlstand.gif')
                        img.evaluate(fail)
                        assert not img.is_visible() and not play.is_visible()
                        assert 'istruzioni' in demo.locator('[data-caption]').inner_text()
                        assert page.evaluate('preferred')=='donna'
                        choose('uomo')
                        verify('variants/curlstand-uomo.webp')
                        choose('donna')
                        verify('variants/curlstand-donna.webp')
                        assert page.evaluate('state')==before
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                card.locator('summary').click()
                page.wait_for_function("!state.open")
            saved()
    choose('standard')
    assert decoded=={str(p) for d in ['variants','media'] for p in Path(d).iterdir() if p.suffix in ('.gif','.webp')}
    print('Decodifica offline',len(decoded),'p95 ms',sorted(times)[int(len(times)*.95)],'max',max(times))
    assert seen=={path.stem for path in Path('media').glob('*.gif')}
    page.select_option('#day','0')
    page.wait_for_function('!state.open')
    panel = page.locator('#exerciseList details')
    first = panel.first
    checks = first.locator('[data-field=done]')
    loads = first.locator('[data-field=kg]')
    first.locator('summary').tap()
    for width in [320,375,430]:
        page.set_viewport_size({'width':width,'height':812})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert checks.first.bounding_box()['height']>=44
    first.locator('[data-rest]').tap()
    assert page.inner_text('#clock')=='01:30'
    finish_timer()
    assert page.evaluate('tones')==0
    page.click('#settingsTab')
    assert not page.is_checked('#sound')
    page.tap('#sound')
    page.click('#planTab')
    loads.first.fill('17,5')
    loads.nth(1).fill('8')
    checks.first.tap()
    page.wait_for_function("audioContext?.state==='running'")
    finish_timer()
    assert page.evaluate('tones')==1
    page.evaluate('startTimer(4)')
    page.wait_for_function("timer.classList.contains('hidden')")
    assert page.evaluate('tones')==5
    checks.nth(1).tap()
    assert first.evaluate('d=>d.open')
    checks.last.tap()
    assert not first.evaluate('d=>d.open')
    assert panel.nth(1).evaluate("d=>d.open && d.querySelector('summary')===document.activeElement")
    assert page.inner_text('#clock')=='01:30'
    saved()
    page.reload()
    page.wait_for_selector('#week')
    assert not page.is_visible('#timer')
    assert panel.nth(1).evaluate('d=>d.open')
    assert page.evaluate('soundEnabled')
    first.locator('summary').tap()
    checks.first.tap()
    assert first.evaluate('d=>d.open') and not page.is_visible('#timer')
    assert loads.first.input_value()=='17,5'
    checks.first.tap()
    page.tap('#stop')
    page.select_option('#week','3')
    first.locator('summary').tap()
    assert '17,5 kg · settimana 1' in first.inner_text()
    assert loads.first.input_value()==''
    loads.first.fill('20')
    first.locator('[data-prev]').tap()
    assert loads.first.input_value()=='20' and loads.nth(1).input_value()=='8'
    page.click('#settingsTab')
    page.tap('#sound')
    page.click('#planTab')
    page.select_option('#day','2')
    page.evaluate("""window.starts=[];const originalTimer=startTimer;
      startTimer=s=>{starts.push(s);originalTimer(s)};void 0""")
    pair = page.locator('details[data-e=biceps]')
    pair.locator('summary').tap()
    parts = pair.locator('[data-field=done]')
    for i in range(6):
        parts.nth(i).tap()
        assert pair.evaluate('d=>d.open')==(i<5)
        assert page.evaluate('starts.length')==(i+1)//2,(i,page.evaluate('starts'),parts.nth(i).is_checked())
    finish_timer()
    assert page.evaluate('tones')==0
    for day in ['3','4']:
        page.select_option('#day',day)
        last = panel.last
        last.locator('summary').tap()
        for box in last.locator('[data-field=done]').all():
            box.tap()
        assert not last.evaluate('d=>d.open')
        assert page.input_value('#day')==day and page.evaluate("session().completed===''")
        first.locator('summary').tap()
        for box in first.locator('[data-field=done]').all():
            box.tap()
        middle = panel.nth(1)
        assert middle.evaluate('d=>d.open')
        for box in middle.locator('[data-field=done]').all():
            box.tap()
        assert page.evaluate("!state.open && !session().completed")
    saved()
    page.reload()
    page.wait_for_selector('#week')
    assert page.locator('details[open]').count()==0
    assert not page.is_visible('#timer')
    # Riproduzione impedita dal browser. Il conto alla rovescia deve funzionare.
    page.evaluate('window.AudioContext=window.webkitAudioContext=undefined')
    page.tap('#settingsTab')
    page.tap('#sound')
    assert 'non disponibile' in page.inner_text('#soundStatus')
    page.tap('#planTab')
    first.locator('summary').tap()
    first.locator('[data-rest]').tap()
    assert page.inner_text('#clock')=='01:00'
    finish_timer()
    assert page.evaluate('tones')==0
    page.tap('#finish')
    saved()
    page.tap('#histTab')
    page.locator('[data-load="meso1:3:4"]').tap()
    assert page.locator('details[open]').count()==0
    assert 'SESSIONE ARCHIVIATA' in page.inner_text('#plan')
    page.evaluate("""()=>{
      const notes=[];
      let note,now=10000;
      Date.now=()=>now;
      audioContext={state:'running',currentTime:0,
        createOscillator(){
          note={frequency:{},connect(){},disconnect(){},start(){notes.push(this)},
                stop(t){if(t)this.duration=t;else this.cut=true}};
          return note;
        },
        createGain(){return {connect(){},disconnect(){},gain:{setValueAtTime(){},
          linearRampToValueAtTime(v){if(v)note.peak=v}}}}
      };
      function check(ok){if(!ok)throw Error(JSON.stringify(notes))}
      function at(ms){now=timerEnd-ms;tickTimer?.();tickTimer?.()}
      startTimer(5);
      for(const left of [3,2,1,0]){
        at(left*1000);
        check(notes.length===4-left && clock.textContent==='00:0'+left);
        check(timer.classList.contains('hidden')===(left===0));
      }
      check(notes.slice(0,3).every(n=>n.duration<notes[3].duration &&
        n.peak<notes[3].peak && n.frequency.value!==notes[3].frequency.value));
      startTimer(4);
      check(notes[3].cut);
      const stale=tickTimer;
      at(3000);stopTimer();stale();
      check(notes.length===5 && notes[4].cut);
      startTimer(5);const old=tickTimer;startTimer(8);at(2000);old();
      check(notes.length===6);
      at(-2000);check(notes.length===6 && !tickTimer && timer.classList.contains('hidden'));
      startTimer(5);
      Object.defineProperty(document,'hidden',{configurable:true,value:true});
      at(3000);now=timerEnd-1000;
      delete document.hidden;
      document.dispatchEvent(new Event('visibilitychange'));at(950);
      check(notes.length===6);
      at(0);check(notes.length===7);
      soundEnabled=false;startTimer(3);at(2000);at(1000);at(0);
      check(notes.length===7 && timer.classList.contains('hidden'));
    }""")
    assert not errors,errors
    print(browser.browser_type.name,'OK')
    browser.close()
    server.shutdown()
