# src/ から公開用の docs/ を作る。必要: pip install fonttools brotli pillow
import re,os,shutil,hashlib,json,subprocess,datetime,glob
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)));O='docs';shutil.rmtree(O,ignore_errors=True);os.makedirs(O+'/icons');os.makedirs(O+'/fonts')
h=open('src/game/index.html').read();ex=open('src/app/extra.html').read()
def r(a,b):
    global h;assert h.count(a)==1,(h.count(a),a);h=h.replace(a,b)
faces='';ch=''.join(sorted(c for c in set(h+ex+open('src/app/pwa.js').read())|set(map(chr,range(32,127))) if c.isprintable()))
V_='src/vendor/fonts/'
for fam,n,w,st,parts in[('Dela Gothic One','dela-gothic-one',400,'normal',('latin','japanese')),('Zen Kaku Gothic New','zen-kaku-gothic-new',500,'normal',('latin','japanese')),('Zen Kaku Gothic New','zen-kaku-gothic-new',900,'normal',('latin','japanese')),('Barlow Condensed','barlow-condensed',700,'italic',('latin',))]:
    for part in parts:
        out=f'{O}/fonts/{n}-{part}-{w}.woff2';cs=ch if part=='japanese' else ''.join(c for c in ch if ord(c)<256)
        subprocess.run(['pyftsubset',f'{V_}{n}-{part}-{w}-{st}.woff2','--text='+cs,'--flavor=woff2','--output-file='+out],check=True)
        faces+=f'@font-face{{font-family:"{fam}";font-style:{st};font-weight:{w};font-display:swap;src:url(fonts/{n}-{part}-{w}.woff2) format("woff2");unicode-range:{"U+0020-00FF" if part=="latin" else "U+2000-FFEF"}}}\n'
    shutil.copy(f'{V_}LICENSE-{n}.txt',f'{O}/fonts/')
h=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>',lambda m:'<style>\n'+faces+'</style>',h)
r('<title>','''<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icons/icon-192.png"><link rel="apple-touch-icon" href="icons/icon-180.png">
<meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'">
<meta name="theme-color" content="#1597d4"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="疾風GP">
<title>''')
h=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="description" content="乗り物を選んで走る、アイテムとジャンプのレーシングゲーム">',h)
r('<button class="sub" id="snd" aria-pressed="true">音 オン</button>','<button class="sub" id="snd" aria-pressed="true">音 オン</button><button class="sub" id="install">ホームに追加</button>')
r('  <button class="go" id="hclose">とじる</button>','  <button class="go" id="hclose">とじる</button>\n  <p class="cap" id="ver"></p>')
r('<div class="ui mid" id="paused"',ex.strip()+'\n<div class="ui mid" id="paused"')
im=Image.open('src/app/icon.png').convert('RGB')
for s,n in[(192,'icon-192'),(512,'icon-512'),(180,'icon-180'),(512,'maskable-512')]:im.resize((s,s),Image.LANCZOS).save(f'{O}/icons/{n}.png')
json.dump({'id':'./','name':'疾風グランプリ','short_name':'疾風GP','description':'乗り物を選んで走る、アイテムとジャンプのレーシングゲーム','lang':'ja','start_url':'./','scope':'./','display':'standalone','orientation':'any','background_color':'#1597d4','theme_color':'#1597d4','icons':[{'src':'icons/icon-192.png','sizes':'192x192','type':'image/png'},{'src':'icons/icon-512.png','sizes':'512x512','type':'image/png'},{'src':'icons/maskable-512.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]},open(O+'/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
shutil.copy('src/app/pwa.js',O);open(O+'/.nojekyll','w').close()
H=hashlib.sha256(h.encode())
for f in sorted(glob.glob(O+'/**/*',recursive=True)):
    if os.path.isfile(f):H.update(open(f,'rb').read())
V=datetime.date.today().strftime('%Y.%m.%d')+'-'+H.hexdigest()[:5]
r('</body>',f'<script>window.APP_VERSION="{V}"</script>\n<script src="pwa.js"></script>\n</body>')
open(O+'/index.html','w').write(h)
files=['./']+[os.path.relpath(f,O) for f in sorted(glob.glob(O+'/**/*',recursive=True)) if os.path.isfile(f) and not f.endswith(('.txt','index.html'))]
open(O+'/sw.js','w').write(open('src/app/sw.js').read().replace('__VERSION__',V).replace('__FILES__',json.dumps(files)))
print(V,files)
