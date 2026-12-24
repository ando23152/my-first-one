import subprocess, time, sys
from playwright.sync_api import sync_playwright
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8766", "-d", sys.argv[1]], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1); U = "http://localhost:8766/"
from PIL import Image; Image.new("RGBA", (1200, 900), (255, 0, 0, 0)).save("/home/claude/seo_tools/t.png")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900}); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
    def t(path, fills, out, shot=None):
        pg.goto(U + path); pg.wait_for_timeout(300)
        for k, v in fills:
            if v.startswith("@"): pg.set_input_files(k, v[1:])
            elif pg.locator(k).evaluate("e=>e.tagName") == "SELECT": pg.select_option(k, v)
            else: pg.fill(k, v)
        pg.wait_for_timeout(400); print(path, "=>", pg.inner_text(out)[:300].replace("\n", " | ")); print("   url:", pg.url)
        if shot: pg.screenshot(path="shots6/" + shot, full_page=True)
    t("tools/tumbler-wrap-calculator/", [("#tw-t", "3.4"), ("#tw-b", "3.4"), ("#tw-h", "8")], "#tw-out")
    t("tools/tumbler-wrap-calculator/", [("#tw-t", "3.6"), ("#tw-b", "2.8"), ("#tw-h", "7")], "#tw-out", "tw.png")
    t("tools/tumbler-wrap-calculator/?tw-t=3&tw-b=3.5&tw-h=6", [], "#tw-out")
    t("tools/print-size-guide/", [("#ps-p", "fb"), ("#ps-g", "y")], "#ps-out", "ps.png")
    t("tools/artwork-checker/", [("#ac-f", "@/home/claude/seo_tools/t.png"), ("#ac-w", "4")], "#ac-out", "ac.png")
    t("tools/artwork-checker/", [("#ac-f", "@/home/claude/seo_tools/t.png"), ("#ac-w", "12")], "#ac-out")
    t("tools/sign-letter-height/", [("#sl-d", "50")], "#sl-out", "sl.png")
    t("tools/gang-sheet-planner/", [("#gs-w", "4"), ("#gs-h", "3"), ("#gs-q", "48")], "#gs-out", "gs.png")
    t("quote/?type=uv", [], "#q-hint"); print("   type:", pg.input_value("#q-type"))
    pg.select_option("#q-type", "DTF transfers & apparel"); print("   hint:", pg.inner_text("#q-hint"))
    pg.goto(U + "some/missing-tumbler-page/"); pg.wait_for_timeout(300)
    print("404 n/a on http.server")
    for path in ["tools/", "services/", "", "resources/", "es/servicios/", "guides/artwork-for-printing/", "glossary/gang-sheet/", "pricing/", "materials/", "offline/", "services/uv-printing/"]:
        pg.goto(U + path); pg.wait_for_timeout(400); pg.screenshot(path="shots6/" + (path.replace("/", "_") or "home") + ".png", full_page=True)
    pg.set_viewport_size({"width": 390, "height": 844})
    for path in ["tools/gang-sheet-planner/", "tools/tumbler-wrap-calculator/?tw-t=3.6&tw-b=2.8&tw-h=7"]:
        pg.goto(U + path); pg.wait_for_timeout(400); pg.screenshot(path="shots6/m_" + path.split("/")[1][:20] + ".png", full_page=True)
    print("ERRORS:", errs)
    b.close()
srv.terminate()
