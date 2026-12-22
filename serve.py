from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json,secrets,socket,time
key='?key='+secrets.token_urlsafe(18)
state=None
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args): pass
 def send(self,data,mime):
  self.send_response(200)
  self.send_header('Content-Type',mime)
  self.send_header('Cache-Control','no-store')
  self.end_headers()
  self.wfile.write(data)
 def do_GET(self):
  if self.path=='/'+key:self.send(Path(__file__).with_name('index.html').read_bytes(),'text/html; charset=utf-8')
  elif self.path=='/state'+key:self.send(json.dumps([state,time.time()*1000]).encode(),'application/json')
  else:self.send_error(404)
 def do_POST(self):
  global state
  if self.path!='/state'+key:return self.send_error(403)
  try:
   n=int(self.headers['Content-Length'])
   if not 0<n<200000:return self.send_error(413)
   data,stamp=json.loads(self.rfile.read(n))
   data['offset']=stamp-time.time()*1000
   state=data
  except Exception:return self.send_error(400)
  self.send(b'ok','text/plain')
try:
 with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as sock:
  sock.connect(('192.0.2.1',80))
  ip=sock.getsockname()[0]
except OSError:ip=socket.gethostbyname(socket.gethostname())
print('Phone: http://'+ip+':8765/'+key,'\nDesktop: http://localhost:8765/'+key+'#display',flush=True)
ThreadingHTTPServer(('',8765),Handler).serve_forever()
