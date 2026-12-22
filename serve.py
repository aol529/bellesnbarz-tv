from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import ipaddress,json,os,platform,re,secrets,shutil,socket,subprocess,sys,threading,time
PORT=int(os.environ.get("PORT","8765"))  # set PORT=... to use another port

def config_dir():
 if os.name=='nt':return Path(os.environ.get('APPDATA',Path.home()))/'bellesnbarz-tv'
 if sys.platform=='darwin':return Path.home()/'Library'/'Application Support'/'bellesnbarz-tv'
 return Path(os.environ.get('XDG_CONFIG_HOME',Path.home()/'.config'))/'bellesnbarz-tv'

def remembered_key(new=False):
 # The same link every time, so the phone bookmark and the OBS Browser Source keep working.
 # python3 serve.py --new-link makes a new one (lost phone, or the link was shown on stream).
 f=config_dir()/'remote-key'
 if not new:
  try:
   k=f.read_text().strip()
   if re.fullmatch(r'[A-Za-z0-9_-]{20,}',k):return k
  except OSError:pass
 k=secrets.token_urlsafe(18)
 try:
  f.parent.mkdir(parents=True,exist_ok=True)
  f.write_text(k)
  os.chmod(f,0o600)
 except OSError:print('(Could not save the link, so it will change next time.)')
 return k

key='?key='+remembered_key('--new-link' in sys.argv)
state=None
phone=threading.Event()
opened=[]   # firewall rules this run added, removed again on Ctrl+C

class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args): pass
 def send(self,data,mime):
  self.send_response(200)
  self.send_header('Content-Type',mime)
  self.send_header('Cache-Control','no-store')
  self.end_headers()
  self.wfile.write(data)
 def seen(self):
  if not phone.is_set() and not ipaddress.ip_address(self.client_address[0]).is_loopback:
   phone.set();print('Phone connected from',self.client_address[0],flush=True)
 def do_GET(self):
  if self.path=='/'+key:self.seen();self.send(Path(__file__).with_name('index.html').read_bytes(),'text/html; charset=utf-8')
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
  self.seen();self.send(b'ok','text/plain')

def local_ip():
 try:
  with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as sock:
   sock.connect(('192.0.2.1',80))
   return sock.getsockname()[0]
 except OSError:return socket.gethostbyname(socket.gethostname())

def wifi_range(ip):
 # The home network this computer is on, e.g. 192.168.1.0/24, so the firewall opens to it only.
 try:
  out=subprocess.run(['ip','-4','-o','addr'],capture_output=True,text=True,timeout=3).stdout
  m=re.search(r'inet '+re.escape(ip)+r'/(\d+)',out)
  if m:return str(ipaddress.ip_network(ip+'/'+m.group(1),strict=False))
 except Exception:pass
 return str(ipaddress.ip_network(ip+'/24',strict=False))

def read(path):
 try:return Path(path).read_text()
 except OSError:return ''

def linux_firewall(net):
 """Returns (name, command that opens the port, command that closes it), or None."""
 rule=['from',net,'to','any','port',str(PORT),'proto','tcp']
 if shutil.which('ufw') and re.search(r'^ENABLED=yes',read('/etc/ufw/ufw.conf'),re.M):
  if re.search(r'dport '+str(PORT)+r'\b',read('/etc/ufw/user.rules')):return None
  return 'ufw',['sudo','ufw','allow',*rule],['sudo','ufw','delete','allow',*rule]
 if shutil.which('firewall-cmd') and subprocess.run(['systemctl','is-active','--quiet','firewalld']).returncode==0:
  # Runtime-only rule: firewalld forgets it on reboot even if Ctrl+C is missed.
  port=str(PORT)+'/tcp'
  return 'firewalld',['sudo','firewall-cmd','--add-port='+port],['sudo','firewall-cmd','--remove-port='+port]
 return None

def help_if_no_phone(ip):
 if phone.wait(20):return
 print('\nNo phone has connected yet. If the phone shows a blank page or "can\'t reach this page":',
  '\n - Phone and computer must be on the same Wi-Fi (not guest Wi-Fi, not mobile data).',flush=True)
 system=platform.system()
 if system=='Windows':
  print(' - Windows Firewall may be blocking it. If Windows asked about Python, choose Allow on private networks.',
   '\n   Otherwise open PowerShell as administrator and run:',
   '\n   New-NetFirewallRule -DisplayName "Belles n Barz TV" -Direction Inbound -Protocol TCP -LocalPort',PORT,'-Action Allow -Profile Private',
   '\n - Set your Wi-Fi to a Private network in Settings > Network.',flush=True)
 elif system=='Darwin':
  print(' - If macOS asked whether Python may accept incoming connections, choose Allow.',
   '\n   Or: System Settings > Network > Firewall > Options, allow Python.',flush=True)
 elif system=='Linux':
  fw=linux_firewall(wifi_range(ip))
  if not fw:return print(' - No blocking firewall found here. Check the phone link uses',ip,flush=True)
  name,allow,close=fw
  print(' - This computer\'s firewall (%s) is on and blocks phones.'%name,
   '\n   This opens port %d to your home Wi-Fi only (%s), not the internet:'%(PORT,wifi_range(ip)),
   '\n   '+' '.join(allow),flush=True)
  if not sys.stdin.isatty():return
  try:answer=input('   Open it now? It closes again when you stop with Ctrl+C. [y/N] ')
  except EOFError:return
  if answer.strip().lower() in ('y','yes') and subprocess.run(allow).returncode==0:
   opened.append(close);print('   Opened. Reload the page on the phone.',flush=True)

def close_firewall():
 for close in opened:
  # sudo -n: no password prompt on the way out; if it has expired, say how to close it.
  if subprocess.run(['sudo','-n',*close[1:]],capture_output=True).returncode==0:print('Closed port',PORT,'again.')
  else:print('To close port',PORT,'again run:',' '.join(close))

try:server=ThreadingHTTPServer(('',PORT),Handler)
except OSError as e:
 if e.errno not in (48,98,10048):raise   # "address already in use" on macOS, Linux, Windows
 sys.exit('\nPort %d is already in use. serve.py is probably still running in another window:'
  ' use that one, or stop it there with Ctrl+C and start again.\nTo run a second copy anyway: PORT=%d python3 serve.py'%(PORT,PORT+1))
ip=local_ip()
phone_link='http://'+ip+':%d/'%PORT+key
desktop_link='http://localhost:%d/'%PORT+key+'#display'
bar_link='http://localhost:%d/'%PORT+key+'#bar'
if os.name=='nt':os.system('')   # lets the Windows console draw the QR code
try:
 import qr
 print('\nScan with the phone camera, or open the Phone link in Chrome:\n'+qr.terminal(phone_link))
except Exception:pass
print('Phone:   '+phone_link,
 '\nDesktop: '+desktop_link,
 '\nBar:     '+bar_link,
 '\nCamera:  https://aol529.github.io/bellesnbarz-tv/cam.html  (phone camera: Browser Source 1920 x 1080, scan its QR once)',
 '\nOBS:     add a Browser Source with the Desktop link, width 1920, height 1080,'
 '\n         or the Bar link (a slim strip), width 1920, height 160.',
 '\nThese links stay the same next time (python3 serve.py --new-link changes them).',
 '\nNever show this window or these links on stream. Keep it open while training; stop with Ctrl+C.',flush=True)
threading.Thread(target=help_if_no_phone,args=(ip,),daemon=True).start()
try:server.serve_forever()
except KeyboardInterrupt:pass
finally:
 server.server_close();close_firewall()
