const version='enfriador-peltier-v4-3';
const recursos=['./controller.html','./icon.svg','./manifest.json'];
self.addEventListener('install',e=>e.waitUntil(caches.open(version).then(c=>c.addAll(recursos))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(
  keys.filter(k=>k.startsWith('enfriador-peltier-')&&k!==version).map(k=>caches.delete(k))))));
self.addEventListener('fetch',e=>{
  if(e.request.method==='GET' && recursos.some(r=>new URL(r,self.location).href===e.request.url))
    e.respondWith(caches.open(version).then(async c=>(await c.match(e.request))||fetch(e.request)));
});
