from playwright.sync_api import sync_playwright
OUT="C:/Users/benme/AppData/Local/Temp/claude/s/107792903209/scratchpad/"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
    errs=[];pg.on("console",lambda m:errs.append(m.text) if m.type in("error","warning") else 0);pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///C:/local/business/ESSAN_SPR/app-spr/index.html");pg.wait_for_timeout(500)
    pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(300)
    pg.click("#wfill");pg.wait_for_timeout(300)
    pg.click("#ron");pg.fill("#rt2","00:01");pg.evaluate("document.getElementById('rt2').dispatchEvent(new Event('change'))")
    pg.screenshot(path=OUT+"c1.png")
    pg.evaluate("window.scrollTo(0,1100)");pg.wait_for_timeout(300);pg.screenshot(path=OUT+"c2.png")
    pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(300);pg.screenshot(path=OUT+"c3.png")
    pg.click(".ban");pg.wait_for_timeout(300);print(pg.evaluate("location.hash"), pg.inner_text("h2"))
    pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(300)
    pg.click("#rics");pg.wait_for_timeout(500)
    print(errs)
    b.close()
