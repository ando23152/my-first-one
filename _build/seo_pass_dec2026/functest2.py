import subprocess, time, sys
from playwright.sync_api import sync_playwright
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8767", "-d", sys.argv[1]], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1); U = "http://localhost:8767/"
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={"width": 1280, "height": 900}); ctx.grant_permissions(["clipboard-read", "clipboard-write"])
    pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(pg.url + " " + str(e))); pg.on("console", lambda m: m.type == "error" and "404" not in m.text and errs.append(m.text))
    pg.goto(U + "tools/tap-drill-chart/"); pg.fill("#td-q", "1/4"); pg.wait_for_timeout(200)
    print("tap 1/4 rows visible:", pg.locator("tr[data-k]:visible").count()); pg.fill("#td-q", "M6"); print("M6 rows:", pg.locator("tr[data-k]:visible").count())
    pg.click("[data-save]"); print("save btn:", pg.inner_text("[data-save]"))
    pg.goto(U + "tools/sheet-metal-gauge-chart/"); pg.wait_for_timeout(200); print("gauge:", pg.inner_text("#gg-out")[:160])
    pg.fill("#gg-m", "1.5"); pg.select_option("#gg-u", "mm"); pg.wait_for_timeout(200); print("measure:", pg.inner_text("#gg-out")[:220])
    pg.goto(U + "tools/tumbler-wrap-calculator/"); pg.wait_for_timeout(200)
    pg.goto(U + "guides/printing-methods-compared/"); pg.click("[data-save]"); pg.wait_for_timeout(100)
    pg.click(".cite summary"); pg.click("[data-cite-copy]"); pg.wait_for_timeout(200); print("cite:", pg.evaluate("navigator.clipboard.readText()")[:140])
    pg.goto(U + "tools/"); pg.wait_for_timeout(300); print("toolbox hidden?", pg.locator("#toolbox").is_hidden(), "|", pg.inner_text("#toolbox")[:300].replace("\n", " / "))
    pg.screenshot(path="shots7/tools.png")
    pg.goto(U); pg.wait_for_timeout(300); print("home toolbox:", pg.locator("#toolbox").is_visible())
    pg.keyboard.press("/"); pg.wait_for_timeout(500); print("after / :", pg.url)
    pg.goto(U + "reference/printing-cheat-sheet/"); pg.evaluate("window.dispatchEvent(new Event('beforeprint'))"); print("print url:", pg.inner_text("#print-url"))
    pg.emulate_media(media="print"); pg.pdf(path="shots7/cheat.pdf", format="Letter"); pg.emulate_media(media="screen")
    for path in ["tools/tap-drill-chart/", "tools/sheet-metal-gauge-chart/", "guides/printing-methods-compared/", "reference/printing-cheat-sheet/", "data/", "guides/shop-vac-hose-sizes/", "glossary/tap-drill/"]:
        pg.goto(U + path); pg.wait_for_timeout(300); pg.screenshot(path="shots7/" + path.replace("/", "_") + ".png", full_page=True)
    print("ERRORS:", errs); b.close()
srv.terminate()
