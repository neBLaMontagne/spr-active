import json,re,sys
from playwright.sync_api import sync_playwright
NUM=re.compile(r'\d+(?:[.,:/]\d+)*'); LET=re.compile(r'[^\W\d_]')
SRC=set(k.replace("{{","{").replace("}}","}") for k in json.load(open("src_fr.json",encoding="utf-8")))
D=json.load(open("dict.json",encoding="utf-8"))
def norm(s): return NUM.sub(lambda m:'{%d}'%len(NUM.findall(s[:m.start()])),s)
JS=open("harvest.py",encoding="utf-8").read().split('JS="""')[1].split('"""')[0]
OUT="C:/Users/benme/AppData/Local/Temp/claude/s/107792903209/scratchpad/"
ALLOW={'s','kg','SPR','Active','EZ','ICS','ics','V','x','W','Smith','Leg','curl','Hack','squat','Dips','Workout','Guide','Bryl','Lim','Everkinetic','CC','BY','SA','YouTube'}
def leaves(t):
    t=t.strip(' ·—\t\n')
    if not t:return
    for d in (' · ',' : ',' — '):
        if d in t:
            for p in t.split(d): yield from leaves(p)
            return
    yield t
def run(l,pg,flag):
    def grab():
        for t in pg.evaluate(JS):
            for x in leaves(t):
                n=norm(x.strip().rstrip(':').strip())
                if not LET.search(NUM.sub('',n)): continue
                if l in('zh','hi','ar','bn'):
                    w=set(re.findall(r'[A-Za-z]+',x))-ALLOW
                    if w: flag.add((l,x[:70]))
                elif l=='en' and re.search(r'[éèêàçùâîôû]',x): flag.add((l,x[:70]))
                elif l=='es' and (re.search(r'[èêçùâîôûœ]',x) or re.search(r'\b(le|la|les|des|du|avec|pour|ton|ta|tes|sur|une|un|dans|ne|pas|et|ou|puis)\b',x)): flag.add((l,x[:70]))
    return grab
with sync_playwright() as p:
    b=p.chromium.launch(); flag=set()
    for l in ["en","zh","hi","es","ar","bn"]:
        ctx=b.new_context(locale="fr-FR",viewport={"width":390,"height":844},device_scale_factor=1); pg=ctx.new_page()
        pg.add_init_script(f"localStorage.setItem('spr-active-v1',JSON.stringify({{lang:'{l}',prog:'m',week:1,log:{{}}}}))")
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.goto("file:///C:/local/business/ESSAN_SPR/app-spr/index.html");pg.wait_for_timeout(300)
        g=run(l,pg,flag);g()
        for pid in("m","t","h"):
            pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(50);pg.click(f"[data-p='{pid}']");g()
            for si in(0,1):
                pg.evaluate(f"location.hash='#seance-{si}'");pg.wait_for_timeout(80);g()
                pg.locator(".ck").first.click();g();pg.locator("details summary").first.click();g()
                pg.locator("[data-z]").first.click();g();pg.keyboard.press("Escape")
        pg.click("[data-z='Épaule']") if False else None
        pg.locator("[data-r='3']").click();pg.locator("[data-z='Épaule']").click() if pg.locator("[data-z='Épaule']").count() else pg.locator(".zn button").nth(1).click();g()
        pg.screenshot(path=OUT+f"L-{l}-session.png")
        pg.evaluate("location.hash='#progres'");pg.wait_for_timeout(100);pg.click("#dm");g();pg.screenshot(path=OUT+f"L-{l}-prog.png",full_page=False)
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(100);pg.click("#wfill");pg.click("#ron");g();pg.click("#cnx");pg.click("[data-d='2027-01-06']") if False else None;g()
        pg.screenshot(path=OUT+f"L-{l}-cal.png")
        pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(100);pg.screenshot(path=OUT+f"L-{l}-home.png")
        print(l,"dir",pg.evaluate("document.documentElement.dir"),"errs",errs); ctx.close()
    b.close()
for f in sorted(flag): print(f)
