// Compass service worker: the page itself is always fetched fresh when online (so updates arrive),
// local assets are cached after first use, and the leaderboard and Wikipedia are never cached.
const V='compass-v8b';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(['./','fraunces.woff2','inter.woff2','icon-192.png'])).catch(()=>{}))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  if(/\.(mp3|woff2|webp|png)$/.test(u.pathname)){e.respondWith(caches.open(V).then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(res=>{if(res.ok&&res.status===200)c.put(e.request,res.clone());return res}))));return}
  e.respondWith(fetch(e.request).then(res=>{if(res.ok){const cl=res.clone();caches.open(V).then(c=>c.put(e.request,cl))}return res}).catch(()=>caches.match(e.request).then(r=>r||caches.match('./'))))});
