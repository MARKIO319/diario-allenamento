"""Migrazioni dirette con transazione interrotta e dati sintetici."""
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
    for version in [1,2]:
        c=b.new_context(service_workers='block')
        p=c.new_page()
        p.set_default_timeout(25000)
        p.on('pageerror',lambda e:print(e))
        p.goto(url)
        p.wait_for_selector('#week')
        p.evaluate("""async()=>{
          session().notes='Prova è';session().completed=new Date().toISOString();
          Object.assign(Object.values(session().sets)[0],{kg:'17',done:true,reps:'8'});
          save();await queue
        }""")
        data=p.evaluate('state')
        c.close()
        c=b.new_context(service_workers='block')
        p=c.new_page()
        p.set_default_timeout(25000)
        p.goto(url+'manifest.webmanifest')
        p.evaluate("""([v,x])=>new Promise(resolve=>{
          const r=indexedDB.open('DiarioMeso',v);
          localStorage.setItem('meso.diario.v1',JSON.stringify({...x,updated:1}));
          r.onupgradeneeded=()=>{
            r.result.createObjectStore('state').put(x,'meso.diario.v1');
            if(v===2){
              const s=r.result.createObjectStore('safety');
              s.put(3,'revision');s.put(x,'previous');s.put(new Date().toISOString(),'export')
            }
          };r.onsuccess=()=>{r.result.close();resolve()}
        })""",[version,data])
        p.add_init_script("""if(!sessionStorage.failed){
          const add=IDBObjectStore.prototype.add;
          IDBObjectStore.prototype.add=function(x,k){
            if(k==='root'){sessionStorage.failed=1;this.transaction.abort();return}
            return add.call(this,x,k)
          }
        }""")
        p.goto(url)
        p.wait_for_selector('#status.warn')
        assert p.evaluate("""()=>new Promise(resolve=>{
          const r=indexedDB.open('DiarioMeso');
          r.onsuccess=()=>{resolve(r.result.version);r.result.close()}
        })""")==version
        p.reload()
        p.wait_for_selector('#week')
        assert p.evaluate('state')==data
        assert p.evaluate("()=>new Promise(resolve=>{const r=db.transaction('state').objectStore('state').get(key);r.onsuccess=()=>resolve(r.result)})")==data
        if version==2:
            assert p.evaluate('recovery[profile.id].cycles[0].data')==data
        pid=p.evaluate('profile.id')
        p.reload()
        p.wait_for_selector('#week')
        assert p.evaluate('profile.id')==pid
        p.evaluate("""async()=>{await changeBook(book=>{
          const n=makeProfile('Test');book.profiles.push(n);book.active=n.id
        })}""")
        assert p.evaluate('state===null && !profile.cycles.length && library.profiles.length===2')
        assert p.evaluate('library.profiles[0].cycles[0].data')==data
        c.close()
        print('OK rollback, migrazione, riapertura e isolamento DB',version)
    b.close()
    server.shutdown()
