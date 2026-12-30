import sys
from playwright.sync_api import sync_playwright
OUT="C:/Users/benme/AppData/Local/Temp/claude/s/107792903209/scratchpad/"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
    errs=[];pg.on("console",lambda m:errs.append(m.text) if m.type in("error","warning") else 0);pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///C:/local/business/ESSAN_SPR/app-spr/index.html");pg.wait_for_timeout(800)
    pg.screenshot(path=OUT+"a1.png")
    pg.click("text=Hybride");pg.click("[data-w='3']");pg.click(".sc >> nth=1");pg.wait_for_timeout(400)
    pg.screenshot(path=OUT+"a2.png")
    pg.locator(".ex").nth(1).scroll_into_view_if_needed()
    pg.locator(".ck").nth(0).click();pg.locator(".ck").nth(1).click();pg.wait_for_timeout(700)
    pg.screenshot(path=OUT+"a3.png")
    pg.locator("[data-z]").nth(0).click();pg.wait_for_timeout(500);pg.screenshot(path=OUT+"a4.png");pg.keyboard.press("Escape")
    pg.evaluate("location.hash='#/p'");pg.wait_for_timeout(300);pg.click("#dm");pg.wait_for_timeout(300)
    pg.screenshot(path=OUT+"a5.png",full_page=True)
    print(errs)
    b.close()
