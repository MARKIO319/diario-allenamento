"""Misura JS + layout sincrono su due origini di test con worker escluso."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from tempfile import TemporaryDirectory
import statistics,sys,subprocess
from playwright.sync_api import sync_playwright

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):pass

fixture="""async()=>{
 const progression=Array.from({length:52},()=>({sets:6,target:1}));
 const days=Array.from({length:14},(_,d)=>({name:'Test '+d,id:'d'+d,
   exercises:[0,1].map(i=>({name:'Test '+i,variant:'A',id:'x'+d+'_'+i,difficulty:'1',
     unit:'reps',load:'optional',rest:0,instructions:'Test',progression}))}));
 const plan={format:'diario-scheda',schema:1,id:'bench',title:'Test',weeks:52,days};
 const data={...fresh(),program:'bench'};
 for(let w=1;w<=52;w++)for(let d=0;d<14;d++){
   const date=new Date(2020,0,w*14+d).toISOString(),sets={};
   for(const e of days[d].exercises)for(let i=0;i<6;i++)sets[e.id+':'+i+':0']={done:true,kg:'1',reps:'1'};
   data.sessions['bench:'+w+':'+d]={date,completed:date,notes:'',sets};
 }
 await changeBook(b=>addCycle(active(b),plan,data));render();
}"""
sample="""()=>{
 const start=performance.now();showTab('history');void document.body.offsetHeight;
 const first=performance.now();
 for(let i=0;i<12;i++){
   $('fromWeek').value=i+1;$('fromWeek').dispatchEvent(new Event('change'));void document.body.offsetHeight;
 }
 const filters=performance.now()-first;
 const nodes=$('history').querySelectorAll('*').length;
 showTab('plan');void document.body.offsetHeight;
 return [first-start,filters,nodes]
}"""
with TemporaryDirectory() as tmp,sync_playwright() as pw:
    b=pw.webkit.launch() if 'webkit' in sys.argv else pw.chromium.launch(executable_path='/usr/bin/chromium')
    for v in ['v0.9-published','work']:
        for name in ['archive.js','stats.js','media-map.js','apple-touch-icon.png','index.html']:
            (Path(tmp)/name).write_bytes(Path(name).read_bytes() if v=='work' else subprocess.check_output(['git','show',v+':'+name]))
        srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=tmp))
        Thread(target=srv.serve_forever,daemon=True).start()
        p=b.new_page(viewport={'width':375,'height':812},service_workers='block',is_mobile=True)
        p.goto(f'http://127.0.0.1:{srv.server_port}/index.html')
        p.wait_for_selector('#week')
        print(v,'img src',p.locator('details:not([open]) img[src]').count())
        p.evaluate(fixture)
        before=p.evaluate('JSON.stringify(state)')
        p.evaluate(sample)
        results=[p.evaluate(sample) for _ in range(7)]
        print(v,'median history ms, 12 filters ms, history nodes',*[round(statistics.median(x),1) for x in zip(*results)])
        p.click('#histTab')
        p.click('#results summary')
        p.wait_for_selector('#results tbody tr')
        assert p.locator('#results tbody tr').count()==312
        p.click('#results summary')
        while p.locator('#moreHistory:visible').count():p.click('#moreHistory')
        assert p.locator('[data-load]').count()==728 and before==p.evaluate('JSON.stringify(state)')
        p.locator('[data-load]').last.click()
        assert p.input_value('#week')=='1' and p.input_value('#day')=='0'
        srv.shutdown()
        p.close()
        if 'baseline' in sys.argv:break
    b.close()
