// 版ごとにすべてのファイルを端末に保存し、オフラインでもそこから開く
const V='2026.12.23-c8252',C='shippu-gp-'+V,F=["./", "fonts/barlow-condensed-latin-700.woff2", "fonts/dela-gothic-one-japanese-400.woff2", "fonts/dela-gothic-one-latin-400.woff2", "fonts/zen-kaku-gothic-new-japanese-500.woff2", "fonts/zen-kaku-gothic-new-japanese-900.woff2", "fonts/zen-kaku-gothic-new-latin-500.woff2", "fonts/zen-kaku-gothic-new-latin-900.woff2", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png", "icons/maskable-512.png", "manifest.webmanifest", "pwa.js"];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'}))))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('shippu-gp-')&&n!==C).map(n=>caches.delete(n))))));
self.addEventListener('message',e=>{if(e.data==='update')self.skipWaiting()});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  e.respondWith(caches.open(C).then(async c=>(await c.match(e.request.mode==='navigate'?'./':e.request,{ignoreSearch:true}))||fetch(e.request)))});
