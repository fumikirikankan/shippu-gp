# オフラインと自動更新の動作確認。必要: pip install playwright
import subprocess,time,shutil,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));T='/tmp/sgp'
from playwright.sync_api import sync_playwright
shutil.rmtree(T,ignore_errors=True);shutil.copytree('docs',T+'/srv/game')
serve=lambda:subprocess.Popen(['python3','-m','http.server','8124','-d',T+'/srv'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
P=serve();time.sleep(1);U='http://localhost:8124/game/'
try:
 with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':700},user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Safari/604.1')
  g=c.new_page();bad=[];g.on('requestfailed',lambda r:bad.append(r.url));g.on('request',lambda r:bad.append('EXT '+r.url) if 'localhost' not in r.url and not r.url.startswith(('data','blob')) else None);g.on('pageerror',lambda e:bad.append('ERR '+str(e)));g.on('console',lambda m:bad.append(m.text) if m.type=='error' else None)
  g.goto(U);g.evaluate("navigator.serviceWorker.ready.then(()=>1)");g.wait_for_timeout(1500);g.screenshot(path=T+'/menu.png')
  g.click('#install');g.wait_for_timeout(200);g.screenshot(path=T+'/howto.png');g.click('#howclose')
  P.kill();P.wait();c.set_offline(True)
  g.goto(U);g.wait_for_timeout(1000);print('offline',g.title(),g.evaluate("[APP_VERSION,document.fonts.check('16px \"Dela Gothic One\"','疾風')]"))
  g.click('#start');g.wait_for_timeout(6000);s=g.evaluate('__g.state');print('offline play',s);assert s=='race';g.screenshot(path=T+'/play.png');print('bad',bad)
  c.set_offline(False);v=g.evaluate('APP_VERSION')
  for f in('index.html','sw.js'):
    x=open(f'{T}/srv/game/{f}').read();open(f'{T}/srv/game/{f}','w').write(x.replace(v,'NEW-1'))
  P=serve();time.sleep(1)
  g.evaluate("navigator.serviceWorker.getRegistration().then(r=>r.update()).then(()=>1)");g.wait_for_timeout(3000)
  assert g.evaluate('APP_VERSION')==v,'レース中に更新された'
  g.click('#pause');g.click('#quit1');g.wait_for_timeout(4000);n=g.evaluate('APP_VERSION');print('after menu',n,g.evaluate('caches.keys()'));assert n=='NEW-1'
  cd=c.new_cdp_session(g);print('installability',cd.send('Page.getInstallabilityErrors'),cd.send('Page.getAppManifest')['errors']);b.close()
finally:P.kill()
