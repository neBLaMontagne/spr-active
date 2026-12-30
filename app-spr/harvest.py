# Recolte tous les textes francais de l'appli (DOM + donnees) -> src_fr.json (cles normalisees {0},{1} pour les nombres)
import json,re
from playwright.sync_api import sync_playwright
NUM=re.compile(r'\d+(?:[.,:/]\d+)*'); LET=re.compile(r'[^\W\d_]')
out=set()
def norm(s): return NUM.sub(lambda m:'{%d}'%len(NUM.findall(s[:m.start()])),s)
DW=set()
SKIPK={'Workout Guide (Bryl Lim)','Everkinetic','CC BY-SA {0}'}
DAYS=r'^(lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche) \{0\} '
MON={'janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'}
def leaf(s):
    s=s.strip(' ·—\t\n')
    if not s: return
    if norm(s) in DW: out.add(norm(s)); return
    for d in (' · ',' : ',' — '):
        if d in s:
            for p in s.split(d): leaf(p)
            return
    m=re.match(r'^(.*\S)\s*:$',s)
    if m: s=m.group(1)
    n=norm(s)
    if len(n)>1 and n not in SKIPK and n.lower() not in MON and not re.match(DAYS,n.lower()) and LET.search(NUM.sub('',n).replace('{','').replace('}','')): out.add(n)
JS="""()=>{const o=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const p=n.parentNode.nodeName;if(['SCRIPT','STYLE','TEXTAREA'].includes(p))continue;o.push(n.data)}
document.querySelectorAll('[aria-label],[placeholder],[title]').forEach(e=>['aria-label','placeholder','title'].forEach(a=>e.hasAttribute(a)&&o.push(e.getAttribute(a))));return o}"""
def grab(pg):
    for t in pg.evaluate(JS): leaf(t)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(locale="fr-FR",viewport={"width":390,"height":844}); pg=ctx.new_page()
    pg.goto("file:///C:/local/business/ESSAN_SPR/app-spr/index.html");pg.wait_for_timeout(400)
    data=pg.evaluate("DATA")
    for pr in data:
        for se in pr['S']:
            for e in se['ex']:
                DW.update(norm(x.strip()) for x in [e['n'],e['m'],e['cue']]+e['x'])
    grab(pg)
    for pi,pr in enumerate(data):
        for w in range(1,9):
            pg.evaluate(f"(()=>{{}})()")
            pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(60)
            pg.click(f"[data-p='{pr['id']}']");pg.click(f"[data-w='{w}']");grab(pg)
            for si in range(len(pr['S'])):
                pg.evaluate(f"location.hash='#seance-{si}'");pg.wait_for_timeout(60);grab(pg)
                if w in (1,3):
                    # cocher 1ere serie, ouvrir modale
                    pg.locator(".ck").first.click();grab(pg)
                    pg.locator("[data-z]").first.click();pg.wait_for_timeout(60);grab(pg)
                    pg.click("#mp");grab(pg);pg.keyboard.press("Escape")
                    pg.locator("details summary").first.click();grab(pg)
    # ressenti complet
    pg.evaluate("location.hash='#seance-0'");pg.wait_for_timeout(100)
    for sel in ["[data-r='1']","[data-r='4']","[data-f='1']","[data-f='5']","[data-z='Épaule']","[data-z='Dos']","[data-z='']"]:
        pg.click(sel);grab(pg)
    pg.click("[data-z='Genou']");pg.click("[data-z='Coude']");grab(pg)
    pg.fill("#fbn","x");pg.evaluate("document.getElementById('fbn').dispatchEvent(new Event('change'))");grab(pg)
    # progres
    pg.evaluate("location.hash='#progres'");pg.wait_for_timeout(100);grab(pg)
    pg.click("#dm");grab(pg)
    names=pg.evaluate("[...document.querySelectorAll('#pe option')].map(o=>o.index)")
    for i in range(0,len(names),1):
        pg.select_option("#pe",index=i)
        for m in ("kg","reps","vol"):
            pg.click(f"[data-m='{m}']");grab(pg)
    pg.click("#dd");grab(pg)
    # calendrier
    pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(100);grab(pg)
    for pid in ("m","t","h"):
        pass
    pg.click("#wfill");grab(pg);pg.click("#ron");grab(pg);pg.click("#wclr");grab(pg)
    pg.select_option("[data-wk='2']","m:1");pg.click("#cnx");pg.click("[data-d='2027-01-06']");grab(pg)
    pg.select_option("#dsel","");grab(pg);pg.click("#dreset");grab(pg)
    pg.click('#cpv');pg.click("[data-d='2026-12-30']");grab(pg)
    pg.click("#rtest");grab(pg);pg.click("#rics");grab(pg)
    # chrono
    pg.evaluate("location.hash='#seance-1'");pg.wait_for_timeout(100);pg.locator(".ck").first.click();grab(pg)
    # donnees
    for n in ("Remarque",): pass
    # donnees de dictionnaire (JS)
    def whole(s): 
        n=norm(s.strip())
        if LET.search(NUM.sub('',n).replace('{','').replace('}','')): out.add(n)
    for pr in data:
        whole(pr['nom'])
        for se in pr['S']:
            whole(se['t']);whole(se['jour'])
            for e in se['ex']:
                whole(e['n']);whole(e['m']);whole(e['rest']);whole(e['cue'])
                for x in e['x']: whole(x)
    MANUAL=["Sauvegarde copiée. Colle-la dans une note.","Copie refusée par le navigateur","Sauvegarde importée","Fichier non reconnu","Exemple ajouté","Exemple effacé","Semaine remplie","Choisis d'abord des séances dans « Ma semaine »","Téléchargement impossible ici","Rappel désactivé.","Notifications indisponibles ici. Un message s'affichera dans l'appli à l'heure choisie.","Notification activée (appli ouverte).","Notifications refusées par le navigateur. Un message s'affichera dans l'appli.","Autorise les notifications quand le navigateur te le demande.","Ressenti enregistré le 30/12","Enregistré","Lecture","Pause","Go, série suivante !","suite","Séance du jour","Séance SPR Active","exercices","{0} exercices","Voici à quoi ressemble ton rappel.","Effacer toutes tes séries cochées ?","Technique","Fait","SPR Active · Suivi d'entraînement","Langue / Language"]
    for m in MANUAL: whole(m)
    b.close()
# jours et mois fournis par Intl : on retire les jours
for d in ['English','Español','Français','中文','हिन्दी','العربية','বাংলা','Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi','Dimanche','SPR Active','Langue / Language']: out.discard(d)
L=sorted(out); json.dump(L,open("src_fr.json","w",encoding="utf-8"),ensure_ascii=False,indent=0); print(len(L))
