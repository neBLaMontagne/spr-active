// Hors-ligne : les fichiers de l'appli sont gardés sur le téléphone ; mise à jour quand le réseau revient
const V='spr-1798700921',FILES=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./anim/barre_front_incline.mp4','./anim/developpe_couche_halteres.mp4','./anim/developpe_halteres_assis.mp4','./anim/developpe_incline_barre.mp4','./anim/developpe_incline_halteres.mp4','./anim/developpe_militaire_smith.mp4'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;
  e.respondWith(caches.open(V).then(c=>c.match(e.request,{ignoreSearch:true}).then(hit=>{
    const net=fetch(e.request).then(r=>{if(r&&(r.ok||r.type==='opaque'))c.put(e.request,r.clone());return r}).catch(()=>hit);
    return hit||net})))});
