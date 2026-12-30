from playwright.sync_api import sync_playwright
OUT="C:/Users/benme/AppData/Local/Temp/claude/s/107792903209/scratchpad/"
def run(lang="fr"):
  with sync_playwright() as p:
    b=p.chromium.launch()
    ctx=b.new_context(locale="fr-FR",viewport={"width":390,"height":844});pg=ctx.new_page()
    errs=[];pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else 0)
    pg.goto("file:///C:/local/business/ESSAN_SPR/app-spr/index.html");pg.wait_for_timeout(500)
    log={}
    def L(si,ei,k,w,ex,kg,reps,aide=0,t=0):log[f"m|{si}|{w}|{ei}|{k}"]={"ex":ex,"d":"2026-12-%02d"%(w+1),"w":w,"p":"m","kg":str(kg),"reps":str(reps),"aide":bool(aide),"t":t}
    for w in range(1,9):
        L(0,0,0,w,"Développé incliné barre",50+w,8)
        L(0,2,0,w,"Dips buste en avant",15-w,8,1)
        L(0,4,0,w,"Crunch banc décliné","",11+w//2)
    st={"prog":"m","week":9,"cw":1,"log":log,"lang":lang}
    pg.evaluate("s=>localStorage.setItem('spr-active-v1',JSON.stringify(s))",st);pg.reload();pg.wait_for_timeout(600)
    print(pg.evaluate("document.querySelector('#sub').textContent"))
    pg.screenshot(path=OUT+f"C-home9-{lang}.png")
    for si in (0,2):
        pg.evaluate(f"location.hash='#seance-{si}'");pg.wait_for_timeout(500)
        for r in pg.evaluate("[...document.querySelectorAll('.ex')].map(e=>e.querySelector('h3').innerText+' | '+e.querySelector('.plan').innerText.replace(/\\n/g,' ')+' | '+(e.querySelector('.alt')||{innerText:''}).innerText)"): print('  ',r)
    pg.evaluate("location.hash='#seance-0'");pg.wait_for_timeout(400);pg.screenshot(path=OUT+f"C-s0-{lang}.png")
    st2={"prog":"t","week":10,"cw":1,"log":{},"lang":lang}
    pg.evaluate("s=>localStorage.setItem('spr-active-v1',JSON.stringify(s))",st2);pg.reload();pg.wait_for_timeout(500)
    pg.evaluate("location.hash='#seance-0'");pg.wait_for_timeout(400)
    print(pg.evaluate("[...document.querySelectorAll('.ex')].map(e=>e.querySelector('h3').innerText)"))
    pg.evaluate("location.hash='#progres'");pg.wait_for_timeout(500);pg.screenshot(path=OUT+f"C-prog-{lang}.png")
    print("errs",errs)
    b.close()
import sys;run(sys.argv[1] if len(sys.argv)>1 else "fr")
