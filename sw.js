/* 植物成長大富翁 PWA 4.0.0：網路優先更新、離線備援 */
const VERSION='v400-20261216';
const CACHE='plant-monopoly-'+VERSION;
const PRECACHE=['./','./index.html','./manifest.webmanifest','./icons/icon-192.png','./icons/icon-512.png','./icons/apple-touch-icon.png','./offline.html','./version.html','./version.json','./vendor/jsQR.js','./ar/board-target.js'];
self.addEventListener('install',event=>{
  event.waitUntil((async()=>{
    const cache=await caches.open(CACHE);
    await cache.addAll(PRECACHE);
    await self.skipWaiting();
  })());
});
self.addEventListener('activate',event=>{
  event.waitUntil((async()=>{
    const names=await caches.keys();
    await Promise.all(names.filter(x=>x.startsWith('plant-monopoly-')&&x!==CACHE).map(x=>caches.delete(x)));
    await self.clients.claim();
  })());
});
self.addEventListener('fetch',event=>{
  const request=event.request;
  if(request.method!=='GET')return;
  const url=new URL(request.url);
  if(url.origin!==self.location.origin){if(url.origin==='https://cdn.jsdelivr.net'&&url.pathname.startsWith('/npm/mind-ar@1.2.5/')){event.respondWith((async()=>{const cache=await caches.open('pgm-mind-runtime-1.2.5');const saved=await cache.match(request);if(saved)return saved;const res=await fetch(request);if(res.ok)await cache.put(request,res.clone());return res})());}return;}
  if(request.mode==='navigate'){
    event.respondWith((async()=>{
      const cache=await caches.open(CACHE);
      try{
        const response=await fetch(request);
        if(response.ok)await cache.put(request,response.clone());
        return response;
      }catch{
        const cached=await cache.match(request);
        if(cached)return cached;
        if(url.pathname.endsWith('/')||url.pathname.endsWith('/index.html')){
          return (await cache.match('./index.html'))||(await cache.match('./offline.html'));
        }
        return (await cache.match('./offline.html'))||Response.error();
      }
    })());
    return;
  }
  if(url.pathname.endsWith('/version.json')){
    event.respondWith(fetch(request).catch(()=>caches.match(request)));
    return;
  }
  event.respondWith((async()=>{
    const cache=await caches.open(CACHE);
    const cached=await cache.match(request);
    if(cached)return cached;
    try{
      const network=await fetch(request);
      if(network.ok)await cache.put(request,network.clone());
      return network;
    }catch{return Response.error()}
  })());
});
