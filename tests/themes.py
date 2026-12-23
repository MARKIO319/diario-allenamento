"""Temi e testo su viewport mobili. Avvio online e riapertura a server spento."""
import sys
from threading import Thread
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):pass

audit=r"""()=>{
  const rgb=s=>s.match(/[\d.]+/g).slice(0,3).map(Number);
  function lum(s){
    const [r,g,b]=rgb(s).map(v=>v/255).map(v=>v<=0.04045?v/12.92:((v+0.055)/1.055)**2.4);
    return .2126*r+.7152*g+.0722*b;
  }
  function bg(el){
    const c=getComputedStyle(el).backgroundColor;
    return c.startsWith('rgba')?bg(el.parentElement):c;
  }
  function ratio(a,b){
    const x=lum(a),y=lum(b);
    return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);
  }
  let min=21;
  check(document.documentElement.scrollWidth<=innerWidth,'Overflow '+innerWidth);
  for(const el of document.querySelectorAll('main *')){
    if(!el.getClientRects().length||el.disabled||el.tagName==='OPTION')continue;
    const rect=el.getBoundingClientRect();
    if(el.matches('button,input,summary,textarea,select')){
      check(rect.height>=43.99 && rect.width>=43.99,'Tap '+el.outerHTML.slice(0,100));
      check(rect.left>=-1 && rect.right<=innerWidth+1,'Fuori pagina '+el.tagName);
    }
    if(el.matches('.rail i,.progress span'))check(ratio(bg(el),bg(el.parentElement))>=3);
    if(!el.matches('input:not([type=checkbox]),textarea,select')&&
       !Array.from(el.childNodes).some(n=>n.nodeType===3&&n.textContent.trim()))continue;
    const c=ratio(getComputedStyle(el).color,bg(el));
    check(c>=4.5,'Contrasto '+c+' '+el.outerHTML.slice(0,80));
    min=Math.min(min,c);
  }
  return min
}"""
def verify():
    values.append(p.evaluate(audit))

def theme(name):
    p.wait_for_function('x=>document.documentElement.dataset.theme===x',arg=name,timeout=3000)

with sync_playwright() as pw:
    server=ThreadingHTTPServer(('127.0.0.1',0),Quiet)
    Thread(target=server.serve_forever,daemon=True).start()
    wk='webkit' in sys.argv
    b=pw.webkit.launch() if wk else pw.chromium.launch(executable_path='/usr/bin/chromium')
    p=b.new_page(viewport={'width':375,'height':812},is_mobile=True,has_touch=True,color_scheme='dark')
    errors=[];values=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.set_default_timeout(15000)
    p.goto(f'http://127.0.0.1:{server.server_port}/index.html')
    p.wait_for_selector('#week')
    p.wait_for_function("offlineStatus.textContent.includes('installate')",timeout=60000)
    server.shutdown()
    server.server_close()
    theme('dark')
    p.emulate_media(color_scheme='light')
    theme('light')
    p.click('#settingsTab')
    assert p.input_value('#theme')=='auto'
    p.select_option('#theme','dark')
    p.check('#largeText')
    p.reload()
    p.wait_for_selector('#week')
    theme('dark')
    assert p.evaluate("document.documentElement.classList.contains('large')")
    assert not p.locator('details img[src]').count()
    panel=p.locator('details[data-e=pressa]')
    panel.locator('summary').click()
    p.wait_for_selector('[data-media=pressa] img[src]')
    panel.locator('[data-play]').click()
    p.emulate_media(reduced_motion='reduce')
    p.wait_for_selector('[data-media=pressa][data-mode=still]')
    panel.locator('summary').click()
    p.wait_for_function('!state.open&&!dirty')
    p.evaluate("""async()=>{
      for(let w=1;w<=4;w++){
        state.week=w;render();
        Object.assign(record(all[0][0],0),{done:true,kg:String(10+w),reps:'6'});
      }
      save();await queue;
    }""")
    panel.locator('summary').click()
    p.wait_for_function("state.open==='pressa'&&!dirty")
    before=p.evaluate('library')
    for width in [320,375,430]:
        p.set_viewport_size({'width':width,'height':812})
        for mode in ['light','dark']:
            for large in [False,True]:
                p.click('#settingsTab')
                p.select_option('#theme',mode)
                theme(mode)
                p.set_checked('#largeText',large)
                verify()
                p.click('#dataTab')
                p.set_input_files('#import',dict(name='test.json',mimeType='application/json',buffer=b'{'))
                p.wait_for_function("document.getElementById('message').textContent.includes('non riuscita')")
                verify()
                p.click('#planTab')
                verify()
                assert p.is_visible('details[open] [data-field=kg]')
                p.evaluate("startTimer(60)")
                verify()
                p.click('#stop')
                p.click('#histTab')
                verify()
                if width==375 and not large and not wk:
                    p.evaluate('window.scrollTo(0,0)')
                    p.screenshot(path='/tmp/09-'+mode+'.png')
                p.click('#results summary')
                p.wait_for_selector('#results table')
                verify()
                p.click('#histTab')
                assert p.is_visible('#results table')
    assert before==p.evaluate('library')
    p.click('#settingsTab')
    p.select_option('#theme','auto')
    p.emulate_media(color_scheme='dark')
    theme('dark')
    p.reload()
    p.wait_for_selector('#week')
    theme('dark')
    p.emulate_media(color_scheme='light')
    theme('light')
    assert not errors,errors
    print('OK temi, 320/375/430, dimensioni, offline, timer, errori e grafici. Contrasto minimo',min(values))
    b.close()
