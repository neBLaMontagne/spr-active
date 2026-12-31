# Cree le dossier web/ : version installable (icone, hors-ligne) a deposer sur GitHub Pages
import re,os,json,shutil
from playwright.sync_api import sync_playwright
os.makedirs("web",exist_ok=True)
h=open("index.html",encoding="utf-8").read()
m=re.search(r'<symbol id="logo".*?</symbol>',h,re.S); sym=m.group(0); vb=re.search(r'viewBox="([^"]+)"',sym).group(1); w,hh=map(float,vb.split()[2:])
# icones
def page(size,pad):
    s=size*(1-2*pad); sc=min(s/w,s/hh)
    return f'<body style="margin:0;background:#0B0B0C"><svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" xmlns="http://www.w3.org/2000/svg"><defs>{sym}</defs><rect width="{size}" height="{size}" fill="#0B0B0C"/><g transform="translate({(size-w*sc)/2} {(size-hh*sc)/2}) scale({sc})"><use href="#logo" width="{w}" height="{hh}"/></g></svg></body>'
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,size,pad in [("icon-192.png",192,.14),("icon-512.png",512,.14),("icon-maskable-512.png",512,.22),("apple-touch-icon.png",180,.12)]:
        pg=b.new_page(viewport={"width":size,"height":size});pg.set_content(page(size,pad));pg.screenshot(path="web/"+name);pg.close()
    b.close()
# logo iPhone : degrade bordeaux et logo complet (source : ../icone-spr-active.png)
from PIL import Image
Image.open("../icone-spr-active.png").convert("RGB").resize((180,180),Image.LANCZOS).save("web/apple-touch-icon.png")
json.dump({"name":"SPR Active","short_name":"SPR Active","description":"Suivi d'entraînement : séances, chrono de repos, progression.","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#0B0B0C","theme_color":"#0B0B0C","lang":"fr",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open("web/manifest.webmanifest","w",encoding="utf-8"),ensure_ascii=False,indent=1)
# animations 3D : copiees a cote de la page et gardees hors-ligne
shutil.copytree("anim","web/anim",dirs_exist_ok=True)
ANIM="".join(f",'./anim/{a}'" for a in sorted(os.listdir("anim")))
v=str(int(os.path.getmtime("index.html")))
open("web/sw.js","w",encoding="utf-8").write(f"""// Hors-ligne : les fichiers de l'appli sont gardés sur le téléphone ; mise à jour quand le réseau revient
const V='spr-{v}',FILES=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png'{ANIM}];
self.addEventListener('install',e=>{{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{if(e.request.method!=='GET')return;
  e.respondWith(caches.open(V).then(c=>c.match(e.request,{{ignoreSearch:true}}).then(hit=>{{
    const net=fetch(e.request).then(r=>{{if(r&&(r.ok||r.type==='opaque'))c.put(e.request,r.clone());return r}}).catch(()=>hit);
    return hit||net}})))}});
""")
head='<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="SPR Active"><meta name="apple-mobile-web-app-status-bar-style" content="black">'
h=h.replace("</head>",head+"</head>",1).replace("</body>","<script>if('serviceWorker'in navigator&&location.protocol.startsWith('http'))addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script></body>",1)
open("web/index.html","w",encoding="utf-8").write(h)
open("web/.nojekyll","w").write("")
print(sorted(os.listdir("web")))
