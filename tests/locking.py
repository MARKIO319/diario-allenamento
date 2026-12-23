"""Apertura bloccata, concorrenza e collisioni con checksum valido."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import sys
from playwright.sync_api import sync_playwright

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

with sync_playwright() as pw:
    server=ThreadingHTTPServer(('127.0.0.1',0),Quiet)
    Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/'
    b=pw.webkit.launch() if 'webkit' in sys.argv else pw.chromium.launch(executable_path='/usr/bin/chromium')
    c=b.new_context(service_workers='block')
    a=c.new_page()
    a.goto(url+'manifest.webmanifest')
    a.evaluate("""()=>new Promise(resolve=>{
        const r=indexedDB.open('DiarioMeso',1);
        r.onupgradeneeded=()=>r.result.createObjectStore('state');
        r.onsuccess=()=>{window.hold=r.result;resolve()}
    })""")
    p=c.new_page()
    p.goto(url)
    p.wait_for_function("document.querySelector('#status').textContent.includes('in attesa')")
    assert p.is_disabled('#dataTab')
    a.evaluate('hold.close()')
    p.wait_for_selector('#week')
    a.goto(url)
    a.wait_for_selector('#week')
    p.fill('#notes','A')
    p.evaluate('queue')
    a.fill('#notes','B')
    a.evaluate('queue')
    assert a.evaluate('dirty && session().notes==="B"')
    assert a.evaluate("transact().then(r=>active(r.book).cycles[0].data.sessions[sid()].notes)")=='A'
    p.evaluate("""async()=>{
      for(const mutate of [
        b=>b.profiles.push(b.profiles[0]),
        b=>active(b).cycles.push(cycle),
        b=>b.active='p-missing',
        b=>active(b).cycles[0].data.sessions[sid()].sets.invalid={},
        b=>active(b).cycles[0].data.sessions[sid()].notes=null
      ]){
        const book=structuredClone(library);
        mutate(book);
        const signed=await envelope('archive',book);
        let rejected=false;
        try{await unpack(signed)}catch{rejected=true}
        check(rejected)
      }
    }""")
    print('OK blocco e sblocco, concorrenza, collisioni e backup non validi con digest corretto')
    b.close()
    server.shutdown()
