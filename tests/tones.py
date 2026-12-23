from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
with sync_playwright() as pw:
 srv=ThreadingHTTPServer(('127.0.0.1',0),Quiet)
 Thread(target=srv.serve_forever,daemon=True).start()
 b=pw.webkit.launch()
 p=b.new_page(is_mobile=True,has_touch=True,viewport={'width':375,'height':812},service_workers='block')
 p.add_init_script("""window.starts=[];
 const play=OscillatorNode.prototype.start;
 OscillatorNode.prototype.start=function(...args){
 const result=play.apply(this,args);
 starts.push([this.frequency.value,Math.round(timerEnd-Date.now())]);return result
 }""")
 p.goto(f'http://127.0.0.1:{srv.server_port}/index.html')
 p.wait_for_selector('#week')
 p.tap('#settingsTab')
 p.tap('#sound')
 p.wait_for_function("audioContext?.state==='running'")
 for m in ['auto','light','dark']:
  p.select_option('#theme',m)
  p.tap('#planTab')
  p.evaluate('()=>{starts.length=0;startTimer(4)}')
  p.wait_for_function("timer.classList.contains('hidden')")
  data=p.evaluate('starts')
  print(m,data)
  assert [x[0] for x in data]==[660,660,660,960]
  p.tap('#settingsTab')
 b.close()
 srv.shutdown()
