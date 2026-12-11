"""Check the Math Stat I calculator's numbers against SciPy.

The page is loaded in Chromium and driven the way a student drives it (type into
the boxes, read the 12-digit line), so what is measured is what students get.
Exits non-zero if any case is off by more than its tolerance.

    python3 scripts/eval/calculator/check_numerics.py [path/to/index.html]
"""
import sys, pathlib, re
import numpy as np
from scipy import stats as st, integrate as si
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[3]
PAGE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "lectures/math-stat-1-fall-2026/calculator/index.html").resolve()
results = []

def close(name, got, want, rtol=1e-9, atol=1e-11):
    ok = abs(got - want) <= atol + rtol * abs(want)
    results.append((ok, name, got, want))

def num(s):
    s = s.replace("−", "-").replace(" × 10^", "e")
    if "digits:" in s: s = s.split("digits:", 1)[1]
    m = re.search(r"-?\d+(\.\d+)?(e-?\d+)?", s)
    return float(m.group(0))

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.route("**/fonts.*/**", lambda r: r.abort()); pg.goto(PAGE.as_uri())
    J = pg.evaluate

    def tab(t): pg.click(f'nav.tabs button[data-tab="{t}"]')
    def fill(sel, v): pg.fill(sel, str(v))
    def after(text, label): return num(text.split(label, 1)[1])
    def stat_of(panel, label): return after(pg.locator(f"{panel} .stats").inner_text(), label)
    def ans(panel, i=0):
        return num(pg.locator(f"{panel} .answer:not(.err) .full span").nth(i).inner_text())

    # ---- continuous families, through makeCont (the functions the tab calls)
    fams = [
        ("unif", {"t1": 2, "t2": 7}, st.uniform(2, 5)),
        ("norm", {"mu": 100, "s": 15}, st.norm(100, 15)),
        ("exp", {"be": 2.5}, st.expon(scale=2.5)),
        ("gamma", {"al": 3.5, "be": 2}, st.gamma(3.5, scale=2)),
        ("gamma", {"al": 0.6, "be": 4}, st.gamma(0.6, scale=4)),
        ("chisq", {"nu": 7}, st.chi2(7)),
        ("beta", {"al": 2, "be": 5}, st.beta(2, 5)),
        ("beta", {"al": 0.5, "be": 0.5}, st.beta(0.5, 0.5)),
    ]
    for fam, P, D in fams:
        lo, hi = D.ppf(0.1), D.ppf(0.8)
        r = J(f"""() => {{ const d = makeCont('{fam}', {P}); return [d.prob(-Infinity, {lo}), d.prob({hi}, Infinity), d.prob({lo}, {hi}),
              d.q(0.05), d.q(0.5), d.qUpper(0.01), d.qUpper(0.975), d.mean, d.var]; }}""")
        want = [D.cdf(lo), D.sf(hi), D.cdf(hi) - D.cdf(lo), D.ppf(0.05), D.ppf(0.5), D.isf(0.01), D.isf(0.975), D.mean(), D.var()]
        for k, (g, w) in enumerate(zip(r, want)):
            close(f"{fam}{P} item {k}", g, w, rtol=1e-9)
    # far tails stay accurate
    close("normal tail P(Z > 7)", J("() => makeCont('norm', {mu: 0, s: 1}).prob(7, Infinity)"), st.norm.sf(7), rtol=1e-8)
    close("chi2 upper 0.005, 30 df", J("() => makeCont('chisq', {nu: 30}).qUpper(0.005)"), st.chi2.isf(0.005, 30))

    # ---- discrete families (Midterm I tab, regression)
    for fam, P, D, a, b_ in [("binom", "{n: 40, p: 0.3}", st.binom(40, 0.3), 8, 15), ("geom", "{p: 0.2}", st.geom(0.2), 3, 9),
                             ("nbinom", "{r: 4, p: 0.35}", None, 8, 14), ("hyper", "{N: 50, r: 12, n: 10}", st.hypergeom(50, 12, 10), 1, 4),
                             ("pois", "{lam: 4.2}", st.poisson(4.2), 2, 7)]:
        got = J(f"() => {{ const d = makeDist('{fam}', {P}); return sumRange(d, {a}, {b_}); }}")
        if D is None:  # Wackerly's negative binomial counts trials, SciPy counts failures
            D = st.nbinom(4, 0.35); want = D.cdf(b_ - 4) - D.cdf(a - 1 - 4)
        else: want = D.cdf(b_) - D.cdf(a - 1)
        close(f"discrete {fam} P({a}..{b_})", got, want, rtol=1e-10)

    # ---- the Continuous tab end to end
    tab("cont"); pg.click('#k-fam button[data-v="gamma"]'); fill("#k-al", 3); fill("#k-be", 2)
    pg.select_option("#k-q", "between"); fill("#k-a", 1); fill("#k-b", 6)
    close("tab: gamma P(1<=Y<=6)", ans("#k-out"), st.gamma(3, scale=2).cdf(6) - st.gamma(3, scale=2).cdf(1))
    pg.click('#k-fam button[data-v="exp"]'); fill("#k-be", 3); pg.select_option("#k-q", "cond")
    fill("#k-a1", 5); fill("#k-a2", ""); fill("#k-b1", 2); fill("#k-b2", "")
    close("tab: exponential memoryless", ans("#k-out"), np.exp(-3 / 3))
    pg.click('#k-fam button[data-v="norm"]'); fill("#k-mu", 0); fill("#k-s", 1); pg.select_option("#k-q", "upper"); fill("#k-a", 0.025)
    close("tab: z_0.025", ans("#k-out"), 1.959963984540054)
    pg.select_option("#k-q", "le"); fill("#k-a", 1); pg.locator("#k-more summary").click(); fill("#k-g", "y^2"); fill("#k-k", 2)
    gtxt = pg.locator("#k-out .block .kv").first.inner_text()
    close("tab: E[Z^2] for the normal", num(gtxt.split("\n")[1]), 1.0)
    # payoff on a normal whose mean is far from 0 (Week10PS1 Problem 12): E[g] must not collapse to ~0
    fill("#k-mu", 73); fill("#k-s", 4); fill("#k-g", "40000*(74.6-y)"); fill("#k-k", "")
    gtxt = pg.locator("#k-out .block .kv").first.inner_text()
    close("tab: E[40000(74.6-Y)], normal(73,4)", num(gtxt.split("\n")[1]), 64000.0, rtol=1e-6)
    close("tab: V[40000(74.6-Y)], normal(73,4)", num(gtxt.split("\n")[3]), 40000 ** 2 * 16, rtol=1e-6)

    # ---- any density
    tab("dens")
    cases = [("0|2|k*y^2", 3 / 8, lambda y: 3 / 8 * y * y, 0, 2), ("0|1|y;1|2|2-y", None, lambda y: y if y < 1 else 2 - y, 0, 2),
             ("0|inf|k*y*exp(-y/2)", 1 / 4, lambda y: y * np.exp(-y / 2) / 4, 0, np.inf), ("1|inf|k/y^4", 3, lambda y: 3 / y ** 4, 1, np.inf)]
    for i, (ex, kw, f, a, b_) in enumerate(cases):
        pg.locator("#f-ex button").nth(i).click(); pg.select_option("#f-q", "le"); fill("#f-a", 1.5)
        k0 = 1 if kw is None else ans("#f-out", 0)
        if kw is not None: close(f"density {ex}: k", k0, kw, rtol=1e-9)
        pF = ans("#f-out", 1 if kw is not None else 0)
        close(f"density {ex}: F(1.5)", pF, si.quad(f, a, 1.5)[0] if 1.5 > a else 0.0, rtol=1e-8)
        mean = stat_of("#f-out", "E(Y) = ∫ y f(y) dy"); var = stat_of("#f-out", "V(Y) = E(Y²) − μ²")
        m1 = si.quad(lambda y: y * f(y), a, b_)[0]; m2 = si.quad(lambda y: y * y * f(y), a, b_)[0]
        close(f"density {ex}: mean", mean, m1, rtol=0, atol=6e-7); close(f"density {ex}: variance", var, m2 - m1 * m1, rtol=0, atol=6e-7)
    pg.locator("#f-ex button").nth(3).click(); pg.select_option("#f-q", "pct"); fill("#f-a", 0.5)
    close("density k/y^4: median", ans("#f-out", 1), 2 ** (1 / 3), rtol=1e-9)

    # ---- joint, discrete (default table)
    tab("joint"); pg.click('#j-mode button[data-v="disc"]')
    Pm = np.array([[1, 2, 1], [2, 2, 0], [1, 0, 0]]) / 9; x = np.array([0, 1, 2]); y = np.array([0, 1, 2])
    X, Y = np.meshgrid(x, y)
    close("joint disc: P(x+y<=1)", ans("#j-out"), Pm[X + Y <= 1].sum())
    EX, EY, EXY = (Pm * X).sum(), (Pm * Y).sum(), (Pm * X * Y).sum()
    close("joint disc: Cov", stat_of("#j-out", "Cov(X,Y) = E(XY) − E(X)E(Y)"), EXY - EX * EY, rtol=0, atol=6e-7)
    fill("#j-ev", "x < y"); close("joint disc: P(x<y)", ans("#j-out"), Pm[X < Y].sum())
    fill("#j-gv", "y >= 1"); close("joint disc: P(A|B)", ans("#j-out"), Pm[(X < Y) & (Y >= 1)].sum() / Pm[Y >= 1].sum())
    fill("#j-gv", "")

    # ---- joint, continuous
    pg.click('#j-mode button[data-v="cont"]')
    jc = [(0, lambda yy, xx: 3 * xx, (0, 1, lambda xx: 0, lambda xx: xx), (-np.inf, 0.75, lambda xx: 0.5, lambda xx: np.inf)),
          (1, lambda yy, xx: 6 * (1 - yy), (0, 1, lambda xx: xx, lambda xx: 1), (-np.inf, 0.75, lambda xx: 0.5, lambda xx: np.inf)),
          (4, lambda yy, xx: np.exp(-(xx + yy)), (0, np.inf, lambda xx: 0, lambda xx: np.inf), (-np.inf, 0.75, lambda xx: 0.5, lambda xx: np.inf))]
    for i, f, (xa, xb, g1, g2), (c, d, h1, h2) in jc:
        pg.locator("#q-ex button").nth(i).click(); pg.wait_for_timeout(400)
        lo, hi = max(xa, c), min(xb, d)
        up = lambda xx: min(g2(xx), h2(xx)); dn = lambda xx: min(max(g1(xx), h1(xx)), up(xx))
        want = si.dblquad(f, lo, hi, dn, up, epsabs=1e-13, epsrel=1e-12)[0]
        close(f"joint cont ex{i}: P(A)", ans("#q-out", 1), want, rtol=1e-8)
        m0 = si.dblquad(f, xa, xb, g1, g2, epsabs=1e-13)[0]
        ex_ = si.dblquad(lambda yy, xx: xx * f(yy, xx), xa, xb, g1, g2, epsabs=1e-13)[0] / m0
        ey_ = si.dblquad(lambda yy, xx: yy * f(yy, xx), xa, xb, g1, g2, epsabs=1e-13)[0] / m0
        exy = si.dblquad(lambda yy, xx: xx * yy * f(yy, xx), xa, xb, g1, g2, epsabs=1e-13)[0] / m0
        close(f"joint cont ex{i}: Cov", stat_of("#q-out", "Cov(X,Y)"), exy - ex_ * ey_, rtol=0, atol=6e-7)

    # ---- linear functions: Wackerly Example 5.25
    tab("lin"); pg.locator("#l-ex button").nth(0).click()
    close("linear: E(U1)", ans("#l-out"), -4)
    nth = lambda i: num(pg.locator("#l-out .stats .stat .n").nth(i).inner_text())
    close("linear: V(U1)", nth(0), 12.6); close("linear: Cov(U1,U2)", nth(4), 2.5)

    # ---- multinomial and bivariate normal
    tab("mvn"); pg.click('#n-mode button[data-v="multi"]')
    close("multinomial", ans("#n-mout"), st.multinomial(5, [0.3, 0.5, 0.2]).pmf([1, 3, 1]), rtol=1e-12)
    pg.click('#n-mode button[data-v="bvn"]')
    fill("#v-mx", 1); fill("#v-sx", 2); fill("#v-my", -1); fill("#v-sy", 3); fill("#v-r", 0.6); fill("#v-x0", 2); fill("#v-b", 0); fill("#v-ja", 0.5); fill("#v-jb", 1)
    m = -1 + 0.6 * 3 / 2 * (2 - 1); s_ = 3 * np.sqrt(1 - 0.36)
    close("bvn: P(Y<=0 | X=2)", ans("#n-bout"), st.norm(m, s_).cdf(0))
    joint_txt = [t for t in pg.locator("#n-bout .block").all_inner_texts() if t.startswith("Joint")][0]
    cov = [[4, 0.6 * 6], [0.6 * 6, 9]]
    close("bvn: P(X<=0.5, Y<=1)", after(joint_txt, "Y ≤ 1)"), st.multivariate_normal([1, -1], cov).cdf([0.5, 1]), rtol=0, atol=2e-6)
    # ---- infinite ranges whose mass is far from 0 (student report, 11 Dec 2026)
    for name, js, want in [
        ("N(73,4) density over R", "integrate(y=>Math.exp(-0.5*((y-73)/4)**2)/(4*Math.sqrt(2*Math.PI)),-Infinity,Infinity)", 1.0),
        ("N(1e4,2) density over R", "integrate(y=>Math.exp(-0.5*((y-1e4)/2)**2)/(2*Math.sqrt(2*Math.PI)),-Infinity,Infinity)", 1.0),
        ("gamma(50,20) density on (0,inf)", "(()=>{const d=makeCont('gamma',{al:50,be:20});return integrate(d.pdf,0,Infinity)})()", 1.0),
        ("gamma(50,20) mean by integration", "(()=>{const d=makeCont('gamma',{al:50,be:20});return integrate(y=>y*d.pdf(y),0,Infinity)})()", 1000.0),
        ("N(-60,3) on (-inf,-50)", "integrate(y=>Math.exp(-0.5*((y+60)/3)**2)/(3*Math.sqrt(2*Math.PI)),-Infinity,-50)", st.norm(-60, 3).cdf(-50)),
    ]:
        close("far mass: " + name, J("() => " + js), want, rtol=1e-8)
    tab("dens"); J("()=>{fPieces=[['-inf','inf','k*exp(-((y-73)/4)^2/2)']];drawDens()}"); pg.select_option("#f-q", "le"); fill("#f-a", 75)
    close("density: k for a hand-typed N(73,4)", ans("#f-out", 0), 1 / (4 * np.sqrt(2 * np.pi)), rtol=1e-8)
    close("density: F(75) for a hand-typed N(73,4)", ans("#f-out", 1), st.norm(73, 4).cdf(75), rtol=1e-8)
    tab("mvn"); pg.click('#n-mode button[data-v="bvn"]')
    for k_, v_ in dict(mx=73, sx=4, my=60, sy=5, r=0.5, ja=75, jb=62).items(): fill('#v-' + k_, v_)
    jt = [t for t in pg.locator("#n-bout .block").all_inner_texts() if t.startswith("Joint")][0]
    close("bvn: P(X<=75, Y<=62), large means", after(jt, "Y ≤ 62)"), st.multivariate_normal([73, 60], [[16, 10], [10, 25]]).cdf([75, 62]), rtol=0, atol=2e-6)
    b.close()

bad = [r for r in results if not r[0]]
for ok, name, g, w in results:
    if not ok: print(f"FAIL {name}: got {g!r}, want {w!r}")
print(f"{len(results) - len(bad)}/{len(results)} checks pass")
sys.exit(1 if bad else 0)
