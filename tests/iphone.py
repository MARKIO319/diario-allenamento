"""Serve esclusivamente gli asset pubblici del commit di collaudo."""
import subprocess
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ref = 'refs/remotes/origin/collaudo-iphone'
commit = subprocess.check_output(['git','rev-parse',ref],text=True).strip()
paths = subprocess.check_output(['git','ls-tree','-r','--name-only',commit],text=True).splitlines()
types = {'.html':'text/html; charset=utf-8','.js':'text/javascript',
         '.webmanifest':'application/manifest+json','.gif':'image/gif','.png':'image/png'}
allowed = {'index.html','sw.js','archive.js','manifest.webmanifest','icon-192.png','icon-512.png'}
files = {}
for path in paths:
    if path in allowed or (Path(path).parent == Path('media') and path.endswith('.gif')):
        files['/'+path] = (types[Path(path).suffix],subprocess.check_output(['git','show',commit+':'+path]))
files['/'] = files['/index.html']


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        entry = files.get(self.path.split('?')[0])
        if not entry:
            self.send_error(404)
            return
        mime,body = entry
        self.send_response(200)
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.end_headers()
        self.wfile.write(body)

    def log_message(self,*args):
        pass


if __name__ == '__main__':
    print('Collaudo',commit,flush=True)
    ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
