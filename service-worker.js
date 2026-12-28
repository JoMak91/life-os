// Bei jeder Änderung hochzählen
const V='lifeos-v3',F=['./','index.html','manifest.json','icon-192.png','icon-512.png','icon-maskable.png',...'fuehrung kunden karriere pruefung familie gehalt auto haus reise fitness'.split(' ').map(x=>`bilder/${x}.webp`)];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('lifeos-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
// Erst Netz (neueste Version), ohne Netz aus dem Speicher
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request).then(r=>{if(r.ok||r.type==='opaque'){const c=r.clone();e.waitUntil(caches.open(V).then(x=>x.put(e.request,c)))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||(e.request.mode==='navigate'?caches.match('index.html'):Response.error()))))});
