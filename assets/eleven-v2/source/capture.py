from pathlib import Path
from playwright.sync_api import sync_playwright
import http.server,threading,base64,sys,os,time,subprocess
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def __init__(self,*a,**kw):super().__init__(*a,directory='.',**kw)
httpd=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=httpd.serve_forever,daemon=True).start()
mode=sys.argv[1]
w=int(sys.argv[2])
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=['--no-first-run','--window-size=800,1000','--disable-background-timer-throttling','--disable-renderer-backgrounding','--autoplay-policy=no-user-gesture-required'])
 page=b.new_page(viewport=dict(width=720,height=980))
 page.on('pageerror',lambda msg:print('ERROR',str(msg)[:600],flush=True))
 page.on('console', lambda m:print(m.text[:600],flush=True) if m.type in ('error','log') else None)
 url='http://127.0.0.1:'+str(httpd.server_port)+'/index.html?size='+str(w)

 page.goto(url)
 page.wait_for_function('!!window.film',timeout=18000)
 if mode=='offline':
  page.locator('#go').click()
  page.wait_for_function('document.querySelector("audio").currentTime > .75')
  page.locator('#go').click()
  print(page.evaluate('[document.querySelector("audio").paused,film.duration]'))
  page.screenshot(path='proof/player.png')
 else:
  duration=page.evaluate('film.duration')
  folder='proof' if mode=='check' else 'frames'
  Path(folder).mkdir(exist_ok=True)
  frames=[round(float(s)*24) for s in sys.argv[3:]] if mode=='check' else range(int(sys.argv[3]) if len(sys.argv)>3 else 0, int(sys.argv[4]) if len(sys.argv)>4 else round(duration*24))
  start=time.time()
  for j,f in enumerate(frames):
   data=page.evaluate('f=>film.frame(f)',f)
   Path(f'{folder}/{f:04d}.jpg').write_bytes(base64.b64decode(data))
   if j==0 or j%48==47:print(f,round(time.time()-start,2),flush=True)
  print('done',len(frames),round(time.time()-start,2),flush=True)
 b.close()
httpd.shutdown()
