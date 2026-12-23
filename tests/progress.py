"""Statistiche e suggerimento offline, solo misure fittizie."""
import re,sys,json
from threading import Thread
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):pass

def idle():
    p.wait_for_function("!dirty && !document.querySelector('main').inert")
def click(id):
    p.click('#'+id)
    idle()
def select(id,v):
    p.select_option('#'+id,str(v))
    idle()
def export(id,kind,ext='json'):
    with p.expect_download() as d:click(id)
    file=d.value
    assert re.fullmatch(r'Diario-v0\.8-'+kind+r'-\d{4}-\d\d-\d\d_\d\d-\d\d-\d\d(-\d+)?\.'+ext,file.suggested_filename),file.suggested_filename
    if ext=='json':
        data=json.loads(file.path().read_bytes())
        assert data['schema']==3
        p.evaluate('async x=>{await unpack(x)}',data)
        assert 'weekly' not in data['data']

with sync_playwright() as pw:
    server=ThreadingHTTPServer(('127.0.0.1',0),Quiet)
    Thread(target=server.serve_forever,daemon=True).start()
    webkit='webkit' in sys.argv
    b=pw.webkit.launch() if webkit else pw.chromium.launch(executable_path='/usr/bin/chromium')
    p=b.new_page(viewport={'width':375,'height':812},is_mobile=True,has_touch=True)
    p.set_default_timeout(45000)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('dialog',lambda d:d.accept())
    p.goto(f'http://127.0.0.1:{server.server_port}/index.html')
    p.wait_for_function("offlineStatus.textContent.includes('installate')",timeout=65000)
    server.shutdown()
    server.server_close()
    p.reload()
    p.wait_for_selector('#week')
    click('histTab')
    assert 'Nessuna misura' in p.inner_text('#results')
    click('planTab')
    p.evaluate("""async()=>{
      const d=new Date(2026,11,23,12,30,15);
      check(fileName('profilo',d)==='Diario-v0.8-profilo-2026-12-23_12-30-15.json');
      check(fileName('profilo',d).endsWith('-2.json'));
      for(const v of ['', '   ','12x','-3','10+2','NaN','1e2'])check(measure(v,'kg')===null);
      check(measure('0','kg')===0&&measure('1,25','kg')===1.25);
      check(measure('3.5','rip.')===null);
      for(let w=1;w<=7;w++){
        state.week=w;render();
        const e=all[0][0];
        for(let i=0;i<3;i++)Object.assign(record(e,i),{done:true,kg:String([20,22.5,25,25,27.5,30,32.5][w-1]-i),reps:'6'});
        session().completed=new Date().toISOString();
      }
      state.week=1;state.day=4;render();
      Object.assign(record(all[4][0],0),{done:true,reps:'35'});
      state.day=2;render();
      const pair=all[2].find(e=>e.id==='biceps');
      Object.assign(record(pair,0,0),{done:true,kg:'2,5'});
      Object.assign(record(pair,0,1),{done:true,kg:'4'});
      Object.assign(record(pair,1,0),{done:false,kg:'400'});
      save();await queue;
      const ts=tracks(cycle);
      check(ts.find(t=>t.e.id==='plank').unit==='s');
      check(ts.filter(t=>t.e===pair).map(t=>weeklyPoints(cycle,t,1,1,'kg')[0].value).join()==='2.5,4');
    }""")
    before=p.evaluate('library')
    click('histTab')
    assert '+12,5 kg' in p.inner_text('#results')
    assert p.locator('#totals strong').all_text_contents()==['7','2','24']
    assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
    if not webkit:
        p.evaluate('scrollTo(0,0)')
        p.screenshot(path='/tmp/stats08.png')
    select('fromWeek',5)
    assert p.locator('.plot').count()==3 and '+5 kg' in p.inner_text('#results')
    select('toWeek',5)
    assert 'seconda settimana' in p.inner_text('#results')
    select('metric','sets')
    assert '3 serie' in p.inner_text('#results')
    select('metric','actual')
    assert '6 rip.' in p.inner_text('#results')
    assert p.evaluate('library')==before
    click('planTab')
    assert not p.locator('#later').count()
    click('finish')
    assert '2 su 3' in p.inner_text('#weekly')
    p.reload()
    p.wait_for_selector('#later')
    click('later')
    click('finish')
    assert not p.locator('#later').count()
    select('week',2)
    click('finish')
    select('week',1)
    assert not p.locator('#later').count()
    select('week',2)
    p.wait_for_selector('#later')
    pid=p.evaluate('profile.id')
    click('dataTab')
    click('create')
    assert not p.locator('#later').count() and not p.locator('#stats').count()
    p.evaluate("""async()=>{
      const ex={id:'x',name:'Test',variant:'A',difficulty:'1',unit:'seconds',load:'optional',rest:0,instructions:'Test',progression:[{sets:1,target:1}]};
      await applyEdit(b=>{
        for(const [id,edit] of [['a',{}],['b',{}],['c',{unit:'reps'}],['d',{variant:'B'}],['e',{difficulty:'2'}],['f',{load:'none'}]]){
          addCycle(active(b),{format:'diario-scheda',schema:1,id,title:id,weeks:1,days:[{id:'d',name:'Test',exercises:[{...ex,...edit}]}]})
        }
      })
    }""")
    for cid,n in [('a',10),('b',15)]:
        select('cycles',cid)
        assert not p.locator('#later').count()
        click('planTab')
        p.locator('summary').first.click()
        p.fill('[data-field=reps]',str(n))
        p.check('[data-field=done]')
        idle()
        p.wait_for_selector('#later')
        click('dataTab')
    click('histTab')
    assert p.locator('#versus option').count()==2
    select('versus',0)
    assert '+5 s' in p.inner_text('#results')
    select('metric','kg')
    assert not p.locator('.plot').count()
    click('dataTab')
    export('export','profilo')
    export('csv','serie','csv')
    select('profiles',pid)
    p.wait_for_selector('#weeklyExport')
    export('weeklyExport','archivio')
    assert not p.locator('#later').count()
    assert 'Archivio mai' not in p.inner_text('#lastExport')
    p.reload()
    p.wait_for_selector('#week')
    assert not p.locator('#later').count()
    assert not errors,errors
    print('OK offline · grafici, periodi, misure, confronti, profili, avvisi e nomi download')
    b.close()
