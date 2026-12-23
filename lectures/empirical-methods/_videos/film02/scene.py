from h23 import *
N0 = 80
def se(n, r=0): return N0 / sqrt(n) * sqrt(1 + 99 * r)
def pw(t, n, r=0): s = se(n, r); return Ph(t / s - 1.96) + Ph(-t / s - 1.96)
def mde(n, r=0): return 2.8016 * se(n, r)
LX, LY, LZ = 7.2, 5.6, 3.2
def P(t, n, z): return np.array([(t / 15 - .5) * LX, ((n - 500) / 7500 - .5) * LY, z * LZ])
def roof(r=0, h=1., op=.8, res=18):
    return Surface(lambda u, v: P(u, v, h * pw(u, v, r)), u_range=[0, 15], v_range=[500, 8000], resolution=(res, res),
                   fill_opacity=op, checkerboard_colors=[BL, DB], stroke_width=.4, stroke_color=G)
def edge(r, tmax=15):
    ns = [n for n in np.linspace(500, 8000, 160) if mde(n, r) <= tmax]
    return VMobject(color=Y, stroke_width=7).set_points_smoothly([P(mde(n, r), n, .805) for n in ns])
rng = np.random.default_rng(5)
GR0 = np.array([[(i - 62) * .1, 1.75 - (j - 15.5) * .1, 0] for j in range(32) for i in range(125)])
def blocks(cx=1.45, cy=1.08, d=.09, y0=0.05):
    out, b = [], []
    for k in range(40):
        c = np.array([(k % 8 - 3.5) * cx, y0 + (2 - k // 8) * cy, 0])
        for i in range(10):
            for j in range(10): out.append(c + [(i - 4.5) * d, (j - 4.5) * d, 0]); b.append(k)
    return np.array(out), np.array(b)
BP, BK = blocks()
ONB = np.zeros(40, bool); ONB[rng.permutation(40)[:20]] = True

class Film(H):
    def construct(self): self.flat(); self.run()

    def c0(self):
        X0, WD, yb = -6, 12, -2.35
        fr = Rectangle(width=WD, height=.8, color=G, stroke_width=3).move_to([0, yb, 0])
        cap = T("customers with a savings account", 34, G).next_to(fr, DOWN, buff=.2).align_to(fr, LEFT)
        b = Rectangle(width=.2 * WD, height=.8, fill_color=BL, fill_opacity=.9, stroke_width=0).move_to([X0, yb, 0], aligned_edge=LEFT)
        p20 = T("20%", 40, BL).next_to(b, UP, buff=.15)
        r = Rectangle(width=.03 * WD, height=.8, fill_color=Y, fill_opacity=.95, stroke_width=0).move_to([X0 + .2 * WD, yb, 0], aligned_edge=LEFT)
        p3 = T("+ 3 points: would we notice?", 40, Y).next_to(r, UP, buff=.15).align_to(r, LEFT).shift(RIGHT * .25)
        t = T("Open a savings account.", 44); bx = RoundedRectangle(width=t.width + 1, height=1.5, corner_radius=.3, color=W, stroke_width=4).move_to([0, 1.6, 0])
        t.move_to(bx); tail = Polygon([-2.2, .87, 0], [-1.6, .87, 0], [-2.3, .4, 0], color=W, fill_color=W, fill_opacity=1, stroke_width=0)
        self.at(.3); self.play(Create(fr), run_time=1)
        self.on('monthly message'); self.play(Create(bx), FadeIn(tail), run_time=.7); self.play(Write(t), run_time=1.0)
        self.on('savings account'); self.play(FadeIn(cap), run_time=.5)
        self.on('twenty percent'); self.play(GrowFromEdge(b, LEFT), FadeIn(p20), run_time=1)
        self.on('the bank can test', -.35); self.play(FadeOut(bx), FadeOut(t), FadeOut(tail), run_time=.35)
        pm = self.pc(GR0, G, 5, 0.); self.add(pm)
        o = rng.random(4000)
        self.play(self.pcol(pm, np.tile(rgba(G), (4000, 1)), o), run_time=1.1)
        half = np.zeros(4000, bool); half[rng.permutation(4000)[:2000]] = True
        rg = np.where(half[:, None], rgba(BL), rgba(G))
        n = T("4,000 customers", 40).move_to([0, -.45, 0])
        self.play(FadeIn(n), self.pcol(pm, rg, rng.random(4000)), run_time=1.1)
        self.on('a rise of three'); self.play(GrowFromEdge(r, LEFT), run_time=.5); self.play(FadeIn(p3), run_time=.5)
        self.play(Indicate(r, color=Y, scale_factor=1.4), run_time=.8)
        self.end(); self.wipe()

    # ---- two hills
    Y0, SX, SH = -2.3, .82, 11.5
    def x(self, v): return -1.6 + v * self.SX
    def dens(self, v, m): s = se(4000); return exp(-.5 * ((v - m) / s) ** 2) / s / sqrt(2 * PI)
    def hill(self, m, c, a=-5, b=9):
        vs = np.linspace(max(a, m - 5), min(b, m + 5), 90)
        return VMobject(color=c, stroke_width=6).set_points_smoothly([[self.x(v), self.Y0 + self.SH * self.dens(v, m), 0] for v in vs])
    def area(self, m, lo, hi, c, op=.6):
        vs = np.linspace(lo, hi, 50)
        return Polygon([self.x(lo), self.Y0, 0], *[[self.x(v), self.Y0 + self.SH * self.dens(v, m), 0] for v in vs], [self.x(hi), self.Y0, 0], fill_color=c, fill_opacity=op, stroke_width=0)

    def c1(self):
        L = self.line = 1.96 * se(4000)
        ax = Line([self.x(-5.6), self.Y0, 0], [self.x(9.6), self.Y0, 0], color=G, stroke_width=3)
        tk = VGroup(*[T(s, 32, G).move_to([self.x(v), self.Y0 - .35, 0]) for v, s in ((-3, "\u22123"), (0, "0"), (3, "3"), (6, "6"), (9, "9"))])
        cap = T("estimated effect, percentage points", 32, G).move_to([self.x(2), self.Y0 - .95, 0])
        n = 200; w = .5; q = (np.arange(n) + .5) / n
        from scipy.stats import norm
        v = norm.ppf(q) * se(4000); k = np.round(v / w).astype(int); h = self.SH / (n * w); cnt = {}; bricks = VGroup()
        for i in rng.permutation(n):
            j = cnt.get(k[i], 0); cnt[k[i]] = j + 1
            bricks.add(Rectangle(width=w * self.SX * .92, height=h * .88, fill_color=BL, fill_opacity=.75, stroke_width=0).move_to([self.x(k[i] * w), self.Y0 + (j + .5) * h, 0]))
        hd = T("if the message does nothing", 40, BL).move_to([0, 3.2, 0])
        self.at(.1); self.play(Create(ax), FadeIn(tk), FadeIn(cap), run_time=.7)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 3) for b in bricks[:60]], lag_ratio=.04), run_time=1.2)
        self.on('If the message'); self.play(FadeIn(hd), LaggedStart(*[FadeIn(b, shift=DOWN * 3) for b in bricks[60:]], lag_ratio=.02), run_time=2.6)
        h0 = self.hill(0, BL); self.on('around zero', .1); self.play(Create(h0), run_time=.9)
        self.on('chance alone'); far = [b for b in bricks if abs(b.get_x() - self.x(0)) > L * self.SX]
        self.play(*[b.animate.set_fill(R, 1) for b in far], run_time=.7)
        top = self.Y0 + 4.2
        l1, l2 = [DashedLine([self.x(s * L), self.Y0, 0], [self.x(s * L), top, 0], color=Y, stroke_width=5) for s in (-1, 1)]
        lt = T("2.5", 40, Y).next_to(l2, UP, buff=.12); lm = T("\u22122.5", 40, Y).next_to(l1, UP, buff=.12)
        self.on('two and a half'); self.play(Create(l1), Create(l2), FadeIn(lt), FadeIn(lm), run_time=1)
        self.on('we draw the line'); self.play(Indicate(lt, color=Y), Indicate(lm, color=Y), Indicate(l2, color=W, scale_factor=1.02), run_time=.9)
        self.k = dict(bricks=bricks, hd=hd, h0=h0, l1=l1, lm=lm, lt=lt)
        self.end()

    def c2(self):
        k = self.k; m = ValueTracker(0); L = self.line
        hy = always_redraw(lambda: self.hill(m.get_value(), Y))
        ar = always_redraw(lambda: self.area(m.get_value(), L, m.get_value() + 5, Y))
        hd = T("if it adds three points", 40, Y).move_to([0, 3.2, 0])
        self.play(FadeOut(k['bricks']), FadeOut(k['l1']), FadeOut(k['lm']), FadeOut(k['hd']), run_time=.5)
        self.on('raise savings'); self.play(FadeIn(hd), FadeIn(hy), run_time=.5)
        self.on('the hill moves'); self.play(m.animate.set_value(3), run_time=1.6)
        self.on('lands beyond'); self.play(FadeIn(ar), run_time=.8)
        t = T("power", 50, Y).move_to([4.9, .8, 0]); v = T("0.66", 64, Y).move_to([4.9, -.05, 0])
        self.on('called the power'); self.play(FadeIn(t), run_time=.5)
        self.on('two thirds', -.3); self.play(FadeIn(v, scale=1.4), run_time=.5)
        self.play(Indicate(v, color=W), run_time=.9)
        self.end(); self.wipe()

    # ---- the surface
    def stage(self):
        c = [P(0, 500, 0), P(15, 500, 0), P(15, 8000, 0), P(0, 8000, 0)]
        fl = VMobject(color=G, stroke_width=3).set_points_as_corners(c[:3])
        z = Line(P(0, 500, 0), P(0, 500, 1), color=G, stroke_width=3)
        lab = VGroup(*[T(str(v), 30, G).move_to(P(v, 500, 0) + [0, -.42, 0]) for v in (5, 10, 15)],
                     *[T(f"{v},000", 30, G).move_to(P(15, v * 1000, 0) + [.62, 0, 0]) for v in (2, 4, 6)],
                     *[T(s, 30, G).move_to(P(0, 500, v) + [-.4, -.1, 0]) for v, s in ((0, "0"), (.5, "0.5"), (1, "1"))])
        nm = VGroup(T("effect, points", 34).move_to(P(6.4, 500, 0) + [0, -1.6, 0]), T("customers", 34).move_to(P(15, 3300, 0) + [2.35, 0, 0]), T("power", 34).move_to(P(0, 500, 1.17)))
        self.face(*lab, *nm); return VGroup(fl, z, lab, nm)
    def dot(self, r=lambda: 0):
        t, n = ValueTracker(3), ValueTracker(4000); f = lambda: P(t.get_value(), n.get_value(), pw(t.get_value(), n.get_value(), r()))
        d = Dot(f(), radius=.15, color=R); d.add_updater(lambda m: m.move_to(f())); self.face(d)
        ln = always_redraw(lambda: Line(P(t.get_value(), n.get_value(), 0), f(), color=R, stroke_width=4))
        return t, n, d, ln
    def view(self): self.cam(62, -62, .98, (.35, 0, 1.2)); self.spin(-.025)

    def c3(self):
        self.view(); st = self.stage(); f0 = roof(0, .001); f1 = roof(0)
        self.at(.1); self.play(FadeIn(st), run_time=.7)
        self.on('every effect'); self.play(Indicate(st[3][0], color=Y), run_time=.8)
        self.on('every number'); self.play(Indicate(st[3][1], color=Y), run_time=.8)
        self.on('form a surface', -1.1); self.add(f0); self.play(Transform(f0, f1), run_time=1.4)
        t, n, d, ln = self.dot(); self.play(FadeIn(d, scale=2), FadeIn(ln), run_time=.3)
        self.on('it is low'); self.play(t.animate.set_value(.8), n.animate.set_value(900), run_time=1.8)
        self.on('it rises'); self.play(t.animate.set_value(12), n.animate.set_value(6500), run_time=2.0)
        self.on('almost nothing', .5); self.play(t.animate.set_value(3), n.animate.set_value(4000), run_time=1.3)
        self.k = dict(t=t, n=n, d=d, ln=ln, f=f0); self.end()

    def note(self, s, c=W):
        m = T(s, 38, c).to_corner(UR, buff=.45); self.fix(m); return m
    def c4(self):
        k = self.k; t, n = k['t'], k['n']; e = edge(0); el = T("0.8", 40, Y).move_to(P(mde(500), 500, .8) + [.35, -.3, -.6]); self.face(el)
        self.on('this line'); self.play(Create(e), run_time=1.6)
        self.on('zero point eight'); self.play(FadeIn(el, scale=1.4), run_time=.5)
        self.on('four thousand', -.1); g = VMobject(color=R, stroke_width=4).set_points_as_corners([P(x, 4000, pw(x, 4000)) for x in np.linspace(3, mde(4000), 8)])
        a = self.note("4,000 customers: 3.5 points"); self.play(FadeIn(a), run_time=.5)
        self.on('we reach it'); self.play(t.animate.set_value(mde(4000)), run_time=1.3); self.play(Flash(k['d'].get_center(), color=Y), run_time=.4)
        self.on('to notice three'); self.play(t.animate.set_value(3), FadeOut(a), run_time=.9)
        b = self.note("3 points: 5,600 customers", Y)
        self.on('almost five thousand', -.7); self.play(n.animate.set_value(5575), run_time=1.7); self.play(FadeIn(b), run_time=.4)
        self.end(); self.wipe(); self.flat(); self.set_camera_orientation(frame_center=ORIGIN)

    # ---- branches
    def c5(self):
        half = np.zeros(4000, bool); half[rng.permutation(4000)[:2000]] = True
        g = GR0.copy(); g[:, 1] -= 1.4
        pm = self.pc(g, [BL if h else G for h in half], 5, 0.); self.add(pm); full = np.where(half[:, None], rgba(BL), rgba(G))
        self.play(self.pcol(pm, full), run_time=.5)
        self.on('whole branches', -1.6); gr = np.tile(rgba(G), (4000, 1))
        srt = np.lexsort((g[:, 1], g[:, 0])); tgt = np.empty_like(g); bk = np.empty(4000, int)
        o2 = np.lexsort((BP[:, 1], BP[:, 0])); tgt[srt] = BP[o2]; bk[srt] = BK[o2]
        self.play(self.pmove(pm, tgt), run_time=1.3)
        self.play(self.pcol(pm, gr), run_time=.2)
        rk = np.zeros(40); rk[ONB] = np.linspace(0, 1, 20)
        rg = np.where(ONB[bk][:, None], rgba(BL), rgba(G))
        self.on('forty branches', .1); self.play(self.pcol(pm, rg, rk[bk]), run_time=1.1)
        h = T("40 branches of 100 customers", 40).move_to([0, -3.3, 0]); self.on('a hundred customers'); self.play(FadeIn(h), run_time=.5)
        q = T("Does it matter?", 44, Y).move_to([0, 3.5, 0]); self.on('does it matter'); self.play(FadeIn(q), run_time=.5)
        self.k = dict(pm=pm, bk=bk, tgt=tgt, h=h, q=q); self.end()

    def c6(self):
        k = self.k; pm, bk, tgt = k['pm'], k['bk'], k['tgt']; ph = rng.uniform(0, 2 * PI, 40); om = rng.uniform(1.3, 2.4, 40); amp = ValueTracker(0); clk = [0.]
        def up(m, dt):
            clk[0] += dt; p = tgt.copy(); p[:, 1] += amp.get_value() * np.sin(om * clk[0] + ph)[bk]; m.points = p
        pm.add_updater(up); self.play(FadeOut(k['q']), amp.animate.set_value(.07), run_time=.8)
        fs = [Square(1.0, color=Y, stroke_width=4) for _ in range(1)]
        j = 19; f = fs[0]; f.add_updater(lambda m: m.move_to(BP[BK == j].mean(0) + UP * (amp.get_value() * np.sin(om[j] * clk[0] + ph[j]))))
        self.on('share a manager'); self.play(FadeIn(f), run_time=.5)
        self.on('suppose the correlation'); c = T("correlation inside a branch: 0.05", 40, Y).move_to([0, 3.5, 0]); self.play(FadeOut(f), FadeIn(c), run_time=.7)
        self.on('then four thousand'); val = ValueTracker(4000)
        self.play(FadeOut(k['h']), run_time=.3)
        lab = T("worth", 42).move_to([-3.2, -3.3, 0]); num = Integer(4000, font_size=60, color=R, group_with_commas=True)
        num.add_updater(lambda m: m.set_value(round(val.get_value())).next_to(lab, RIGHT, buff=.3)); num.update()
        self.play(FadeIn(lab), FadeIn(num), run_time=.4)
        keep = np.zeros(4000, bool); keep[rng.permutation(4000)[:672]] = True
        rg = pm.rgbas.copy(); rg[~keep] = .13 * rg[~keep] + .87 * rgba(BG)
        self.on('worth about', -.5); self.play(self.pcol(pm, rg, rng.random(4000), rate_func=linear), val.animate.set_value(672), run_time=1.9)
        ind = T("independent customers", 42).next_to(num, RIGHT, buff=.3); self.on('independent ones', -.1); self.play(FadeIn(ind), run_time=.5)
        self.end(); pm.clear_updaters(); num.clear_updaters(); self.wipe()

    def c7(self):
        self.view(); st = self.stage(); r = ValueTracker(0); f = roof(0); t, n, d, ln = self.dot(r.get_value)
        gh = VGroup(*[VMobject(color=BL, stroke_width=1.6, stroke_opacity=.45).set_points_smoothly([P(a, m, pw(a, m)) for a in np.linspace(0, 15, 30)]) for m in np.linspace(500, 8000, 7)],
                    *[VMobject(color=BL, stroke_width=1.6, stroke_opacity=.45).set_points_smoothly([P(a, m, pw(a, m)) for m in np.linspace(500, 8000, 20)]) for a in (2.5, 5, 10, 15)])
        self.play(FadeIn(st), FadeIn(f), FadeIn(d), FadeIn(ln), run_time=.6)
        self.on('the plateau'); self.add(gh)
        self.play(UpdateFromAlphaFunc(f, lambda m, a: m.become(roof(.05 * a))), r.animate.set_value(.05), run_time=2.0)
        a = self.note("3 points: power 0.66"); b = self.note("3 points: power 0.16", R)
        self.on('at three points'); self.play(FadeIn(a), Flash(d.get_center(), color=R), run_time=.5)
        self.on('one sixth', -.5); self.play(FadeOut(a), run_time=.2); self.play(FadeIn(b), run_time=.4)
        e = edge(.05); self.on('only an effect'); self.play(Create(e), FadeOut(b), run_time=.9)
        self.play(t.animate.set_value(mde(4000, .05)), run_time=1.3); c = self.note("power 0.8 only at 8.6 points", Y); self.play(FadeIn(c), run_time=.4)
        self.end(); self.wipe(); self.flat(); self.set_camera_orientation(frame_center=ORIGIN)

    def c8(self):
        rg = np.where(ONB[BK][:, None], rgba(BL), rgba(G)); pm = self.pc(BP, G, 5); pm.rgbas = rg.copy(); self.add(pm)
        cen = np.array([BP[BK == j].mean(0) for j in range(40)])
        self.on('whole branches', -.2); self.play(self.pmove(pm, cen[BK] + (BP - cen[BK]) * .22), run_time=1.0)
        s = T("The branches are the sample.", 50, Y).move_to([0, -3.25, 0]); self.play(FadeIn(s), run_time=.5)
        self.end(); self.wait(1.3); self.wipe(.5)
