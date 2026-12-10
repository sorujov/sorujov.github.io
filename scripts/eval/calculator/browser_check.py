"""Open every tab of the Math Stat I calculator in Chromium and fail on console
errors or an error box under the default inputs. Screenshots go to $TMPDIR/calc-shots.

    python3 scripts/eval/calculator/browser_check.py [path/to/index.html]
"""
import os, sys, pathlib, tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[3]
PAGE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "lectures/math-stat-1-fall-2026/calculator/index.html").resolve()
SHOTS = pathlib.Path(os.environ.get("TMPDIR", tempfile.gettempdir())) / "calc-shots"
SHOTS.mkdir(parents=True, exist_ok=True)
TABS = ["dist", "cont", "dens", "joint", "lin", "mvn", "events", "bayes", "indep", "pmf", "count", "twoway", "data"]
# sub-modes to visit: (tab, seg id, value)
MODES = [("cont", "k-fam", v) for v in ["unif", "norm", "exp", "gamma", "chisq", "beta"]] + \
        [("joint", "j-mode", "cont"), ("mvn", "n-mode", "bvn"), ("lin", "l-cm", "corr"), ("lin", "l-cm", "ind")]

fails = []
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 1000})
    errors = []
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" and "fonts.g" not in m.text and "Failed to load resource" not in m.text else None)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.route("**/fonts.googleapis.com/**", lambda r: r.abort())
    pg.route("**/fonts.gstatic.com/**", lambda r: r.abort())
    pg.goto(PAGE.as_uri())
    def check(name):
        panel = pg.locator("section[data-panel]:not([hidden])")
        errs = panel.locator(".answer.err:visible").all_inner_texts()
        if errs: fails.append(f"{name}: error box: {errs}")
        if panel.locator(".out").first.inner_text().strip() == "": fails.append(f"{name}: empty output")
        pg.screenshot(path=str(SHOTS / f"{name}.png"), full_page=True)
    for t in TABS:
        pg.click(f'nav.tabs button[data-tab="{t}"]'); pg.wait_for_timeout(150); check(t)
    for t, segid, v in MODES:
        pg.click(f'nav.tabs button[data-tab="{t}"]'); pg.click(f'#{segid} button[data-v="{v}"]'); pg.wait_for_timeout(900); check(f"{t}-{v}")
    # every query of the continuous tab, on the gamma
    pg.click('nav.tabs button[data-tab="cont"]'); pg.click('#k-fam button[data-v="gamma"]')
    for q in ["le", "ge", "between", "cond", "pct", "upper"]:
        pg.select_option("#k-q", q); pg.wait_for_timeout(100); check(f"cont-gamma-{q}")
    pg.click('nav.tabs button[data-tab="dens"]')
    for i in range(4):
        pg.locator("#f-ex button").nth(i).click(); pg.wait_for_timeout(150); check(f"dens-ex{i}")
    for q in ["ge", "between", "cond", "pct"]:
        pg.select_option("#f-q", q); pg.wait_for_timeout(150); check(f"dens-{q}")
    pg.click('nav.tabs button[data-tab="joint"]'); pg.click('#j-mode button[data-v="cont"]')
    for i in range(5):
        pg.locator("#q-ex button").nth(i).click(); pg.wait_for_timeout(1200); check(f"jointc-ex{i}")
    for i in range(3):
        pg.click('nav.tabs button[data-tab="lin"]'); pg.locator("#l-ex button").nth(i).click(); pg.wait_for_timeout(150); check(f"lin-ex{i}")
    if errors: fails.append("console: " + " | ".join(errors[:10]))
    b.close()
print("\n".join(fails) if fails else "browser check: all tabs render with no errors")
print("screenshots in", SHOTS)
sys.exit(1 if fails else 0)
