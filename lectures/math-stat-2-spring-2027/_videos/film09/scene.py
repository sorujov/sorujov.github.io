from film import *
from math import lgamma
KA, TH = 1.5625, 16.0                                   # one file: gamma, mean 25, sd 20
nd = lambda u: np.exp(-u * u / 2) / np.sqrt(2 * np.pi)


def gp(x, a, b=1.0): return 0.0 if x <= 0 else float(np.exp((a - 1) * np.log(x / b) - x / b - lgamma(a)) / b)
def sg(n): a = n * KA; r = a ** .5; return lambda u: r * gp(a + r * u, a)     # standardised average of n files


_m = 400; _x = (np.arange(_m) + .5) / _m; _p = 12 * (_x - .5) ** 2; _p /= _p.sum(); _H = {}; _q = _p.copy()
for _n in range(1, 65):
    if _n > 1: _q = np.convolve(_q, _p)
    _H[_n] = _q
def th(n):                                               # two humps, standardised average of n, exact convolution
    q = _H[n]; s = np.sqrt(.15 * n); g = ((np.arange(len(q)) + .5 * n) / _m - n / 2) / s; d = q * _m * s
    return lambda u: float(np.interp(u, g, d, 0, 0))


class Film(Base):
    def construct(self): self.set_camera_orientation(focal_distance=40); self.flat(); self.run(); self.wait(.8)

    # ---------------- 0
    def c0(self):
        X = lambda m: -5.9 + m * 11.4 / 2200; rng = np.random.default_rng(3)
        W0 = [w * t / w.sum() for w, t in zip([rng.gamma(KA, TH, 64) for _ in range(6)], (1620, 1490, 1730, 1560, 1910, 1680))]
        def row(w):
            s = np.concatenate([[0], np.cumsum(w)])
            return VGroup(*[Rectangle(width=max((s[i + 1] - s[i]) * 11.4 / 2200, .012), height=1.1, fill_color=[BL, DB][i % 2], fill_opacity=.95, stroke_width=0).move_to([(X(s[i]) + X(s[i + 1])) / 2, 0, 0]) for i in range(64)])
        ln = Line([X(0), -.75, 0], [X(2200), -.75, 0], color=G, stroke_width=3)
        tk = VGroup(*[VGroup(Line([X(60 * h), -.85, 0], [X(60 * h), -.65, 0], color=G, stroke_width=3), T(str(h), 30, R if h == 30 else G).move_to([X(60 * h), -1.15, 0])) for h in (0, 10, 20, 30)])
        hh = T("hours", 30, G).move_to([X(2040), -1.15, 0]); b = row(W0[0]); t = T("64 files", 42, BL).move_to([X(0), 1.3, 0], aligned_edge=LEFT)
        self.at(.2); self.play(Create(ln), FadeIn(tk), FadeIn(hh), run_time=.7)
        self.on("sixty four files"); self.play(FadeIn(t), run_time=.4); self.play(LaggedStart(*[FadeIn(r, shift=DOWN * .6) for r in b], lag_ratio=.05), run_time=2.0)
        a = T("average 25 minutes", 36).move_to([-3.4, 3.1, 0]); s = T("standard deviation 20", 36).move_to([2.9, 3.1, 0])
        self.on("twenty five"); self.play(FadeIn(a), run_time=.5); self.on("standard deviation"); self.play(FadeIn(s), run_time=.5)
        mk = Line([X(1800), -.85, 0], [X(1800), 1.1, 0], color=R, stroke_width=6); q = T("more than 30 hours?", 44, R).move_to([X(1800) - .9, -2.4, 0])
        self.on("What is the chance"); self.play(Create(mk), run_time=.4)
        for w in W0[1:5]: self.play(Transform(b, row(w)), run_time=.3)
        self.on("more than thirty", -.2); self.play(FadeIn(q, scale=1.15), run_time=.4)
        self.end(); self.clear_all()

    # ---------------- 1, 2: one file, then the average
    A = staticmethod(lambda x, y: np.array([-5.8 + .094 * x, -2.4 + 52 * y, 0]))
    def dens(self, n, c=BL, w=6, z=1.0):
        a, b = n * KA, TH / n                            # z magnifies about 25 and lowers by the same factor
        o = 25 + (z - 1) / 3 * 35; xs = np.linspace(max(0, 25 - o / z), 25 + (120 - o) / z, 300)
        return VMobject(color=c, stroke_width=w).set_points_as_corners([self.A(o + (x - 25) * z, gp(x, a, b) / z ** .3) for x in xs])
    def under(self, f, x0, x1, c, op=.6): return Polygon(self.A(x0, 0), *[self.A(x, f(x)) for x in np.linspace(x0, x1, 60)], self.A(x1, 0), fill_color=c, fill_opacity=op, stroke_width=0)

    def c1(self):
        f = lambda x: gp(x, KA, TH); ax = Line(self.A(0, 0), self.A(121, 0), color=G, stroke_width=3)
        tk = VGroup(*[T(str(v), 30, G).move_to(self.A(v, 0) + DOWN * .35) for v in (0, 25, 50, 75, 100)]); la = T("minutes for one file", 32, G).move_to([0, -3.4, 0])
        d = self.dens(1); self.play(Create(ax), FadeIn(tk), FadeIn(la), run_time=.5); self.play(Create(d), run_time=1.2)
        u, v = self.under(f, 0, 25, BL, .5), self.under(f, 65, 120, R, .9)
        self.on("Most files"); self.play(FadeIn(u), run_time=.6); tv = T("very slow", 34, R).move_to(self.A(92, .011)); self.on("a few are"); self.play(FadeIn(v), FadeIn(tv), run_time=.6)
        b = DashedVMobject(VMobject(color=W, stroke_width=4).set_points_as_corners([self.A(x, .05 + nd((x - 85) / 11) / 11 * 1.1) for x in np.linspace(50, 119, 90)]), num_dashes=45)
        self.on("resembles", -.4); bt = T('a bell', 34).move_to(self.A(85, .0585)); b = VGroup(b, bt); self.play(Create(b[0]), FadeIn(bt), run_time=.7); self.end(); self.k = (ax, tk, la, d, [u, v, tv, b])

    def c2(self):
        ax, tk, la, d, o = self.k; self.play(*[FadeOut(m) for m in o], run_time=.4)
        la2 = T("average of several files, minutes", 32, G).move_to(la); self.play(FadeOut(la), run_time=.2); self.play(FadeIn(la2), run_time=.3)
        dots = VGroup(*[Dot(self.A(x, 0) + UP * 2.9, radius=.15, color=c) for x, c in ((92, R), (9, BL), (14, BL), (17, BL))]); av = Line(self.A(33, 0) + UP * 2.35, self.A(33, 0) + UP * 3.45, color=Y, stroke_width=6); at = T("average", 34, Y).move_to(self.A(33, 0) + UP * 3.85)
        self.on("A slow file"); self.play(FadeIn(dots[0], scale=2), run_time=.5); self.on("offset by"); self.play(LaggedStart(*[FadeIn(q, scale=2) for q in dots[1:]], lag_ratio=.3), run_time=.7)
        self.on("the average stays"); self.play(Create(av), FadeIn(at), run_time=.6)
        n, z = ValueTracker(1), ValueTracker(1); mv = always_redraw(lambda: self.dens(n.get_value(), z=z.get_value())); self.remove(d); self.add(mv)
        nl = always_redraw(lambda: M(rf"n={int(round(n.get_value()))}", 50, BL).move_to([4.6, 1.2, 0]))
        self.on("The curve gets", -.5); self.play(*[FadeOut(m) for m in (dots, av, at)], FadeIn(nl), run_time=.3); self.play(n.animate.set_value(16), run_time=1.7)
        self.on("We magnify"); t2 = VGroup(*[M(s, 36, G).move_to(self.A(60 + 20 * v, 0) + DOWN * .35) for s, v in (("-2", -2), ("-1", -1), ("0", 0), ("1", 1), ("2", 2), ("3", 3))])
        self.play(FadeOut(tk), FadeOut(la2), run_time=.3); self.play(z.animate.set_value(4), run_time=1.6)
        la3 = T("in standard deviations", 32, G).move_to(la); self.play(FadeIn(t2), FadeIn(la3), run_time=.4)
        br = Line(self.A(60, .006), self.A(80, .006), color=Y, stroke_width=7); bt = M("1", 44, Y).move_to(self.A(70, .014)); self.on("is always one", -.3); self.play(Create(br), FadeIn(bt), run_time=.6)
        self.on("look at the shape"); self.play(mv.animate(rate_func=there_and_back).set_stroke(width=12) if False else Indicate(nl, color=W), run_time=.7)
        self.end(); mv.clear_updaters(); nl.clear_updaters(); self.clear_all()

    # ---------------- rows
    def stage(self, fs, ns, sx=0.0, th0=-72, dy=1.15, lab=True, hz=5.0):
        self.set_camera_orientation(phi=66 * DEGREES, theta=th0 * DEGREES); K = len(ns); t = th0 * DEGREES; off = sx * np.array([-np.sin(t), np.cos(t), 0])
        self.Pt = lambda u, i, h=0: off + np.array([1.22 * u - .2, (K - 1) / 2 * dy - i * dy, hz * h - 1.75])
        us = np.linspace(-3, 3.6, 150); rows = []
        for i, f in enumerate(fs):
            c = interpolate_color(ManimColor(DB), ManimColor(BL), i / max(1, K - 1))
            pts = [self.Pt(u, i, f(u)) for u in us]
            fill = Polygon(self.Pt(-3, i), *pts, self.Pt(3.6, i), fill_color=interpolate_color(ManimColor(BG), ManimColor(BL), .22), fill_opacity=.93, stroke_width=0)
            rows.append(VGroup(fill, VMobject(color=c, stroke_width=5).set_points_as_corners(pts), Line(self.Pt(-3, i), self.Pt(3.6, i), color=G, stroke_width=2)))
        labs = [T(f"n = {n}", 30, W).move_to(self.Pt(4.35, i, .03)) for i, n in enumerate(ns)]
        if lab: self.add_fixed_orientation_mobjects(*labs); self.remove(*labs)
        return rows, labs

    def norm(self, i): return DashedVMobject(VMobject(color=W, stroke_width=5).set_points_as_corners([self.Pt(u, i, nd(u)) for u in np.linspace(-3, 3.6, 120)]), num_dashes=40)

    def c3(self):
        ns = [1, 2, 5, 12, 30, 64]; fs = [sg(n) for n in ns]; rows, labs = self.stage(fs, ns); us = np.linspace(-1.2, 3, 2000)
        self.at(.1); d = [.7, .55, .55, .5, .5, .5]
        for r, l, t in zip(rows, labs, d): self.play(FadeIn(r, shift=DOWN * .3), FadeIn(l), run_time=t)
        self.begin_ambient_camera_rotation(rate=-.012)
        pk = [us[np.argmax([f(u) for u in us])] for f in fs]; pl = VMobject(color=Y, stroke_width=7).set_points_as_corners([self.Pt(u, i, f(u)) for i, (u, f) in enumerate(zip(pk, fs))]); pd = VGroup(*[Dot3D(self.Pt(u, i, f(u)), radius=.07, color=Y) for i, (u, f) in enumerate(zip(pk, fs))])
        self.on("The peak moves", 0); self.play(Create(pl), LaggedStart(*[FadeIn(q) for q in pd], lag_ratio=.15), run_time=1.4)
        def q99(f):
            g = np.linspace(-5, 10, 6000); v = np.array([f(u) for u in g]); return g[np.searchsorted(np.cumsum(v) * (g[1] - g[0]), .99)]
        ql = [min(3.55, q99(f)) for f in fs]; rd = VMobject(color=R, stroke_width=7).set_points_as_corners([self.Pt(q, i, 0.01) for i, q in enumerate(ql)])
        self.on("The long tail"); self.play(Create(rd), run_time=1.3)
        self.on("By the front row"); self.play(FadeOut(pl), FadeOut(pd), FadeOut(rd), rows[-1][1].animate.set_stroke(color=R, width=8), Indicate(labs[-1], color=R), *[r[1].animate.set_stroke(opacity=.4) for r in rows[:-1]], run_time=.9)
        nm = self.norm(5); t = self.fix(T("normal curve", 38).move_to([4.6, 3.1, 0])); self.on("almost the normal", -.5); self.play(Create(nm), FadeIn(t), run_time=1.1)
        self.end(); self.stop_ambient_camera_rotation(); self.clear_all(.3)

    def c4(self):
        ns = [1, 2, 3, 5, 12]; rows, labs = self.stage([th(n) for n in ns], ns, dy=1.3, hz=3.5); self.at(.1)
        t = self.fix(T("another population", 38, Y).move_to([-4.2, 3.3, 0])); rows[0][1].set_color(Y); self.play(FadeIn(t), Create(rows[0][1]), FadeIn(rows[0][0]), FadeIn(rows[0][2]), FadeIn(labs[0]), run_time=1.0)
        hp = [Dot3D(self.Pt(u, 0, th(1)(u)), radius=.1, color=R) for u in (-1.27, 1.27)]; self.on("with two humps", -.1); self.play(*[FadeIn(q, scale=2) for q in hp], run_time=.5); self.play(*[FadeOut(q) for q in hp], run_time=.5)
        self.on("The average of two"); self.play(FadeIn(rows[1], shift=DOWN * .3), FadeIn(labs[1]), run_time=.8)
        self.on("looks different", -.2)
        for i in (2, 3): self.play(FadeIn(rows[i], shift=DOWN * .3), FadeIn(labs[i]), run_time=.6)
        self.on("By twelve", -.1); rows[4][1].set_stroke(color=R, width=8); self.play(FadeIn(rows[4], shift=DOWN * .3), FadeIn(labs[4]), run_time=.7)
        self.on("the same bell"); self.play(Create(self.norm(4)), run_time=1.0); self.end(); self.clear_all(.3); self.flat()

    # ---------------- 5: the two bells coincide
    def c5(self):
        def cur(f, x0, y0, sx, sy, c, w=6): return VMobject(color=c, stroke_width=w).set_points_as_corners([np.array([x0 + sx * u, y0 + sy * f(u), 0]) for u in np.linspace(-3, 3.6, 260)])
        b1, b2 = cur(sg(64), -3.6, -2.2, .8, 6.2, BL), cur(th(64), 3.6, -2.2, .8, 6.2, Y); p1, p2 = cur(sg(1), -3.6, 1.2, .5, 2.2, BL, 5), cur(th(1), 3.6, 1.2, .5, 1.5, Y, 5)
        base = VGroup(*[Line([x - 2.4, -2.2, 0], [x + 2.9, -2.2, 0], color=G, stroke_width=3) for x in (-3.6, 3.6)]); tt = T("central limit theorem", 44).move_to([0, 3.4, 0])
        self.play(FadeIn(b1), FadeIn(b2), FadeIn(base), run_time=.5); self.on("central limit", -.1); self.play(FadeIn(tt), run_time=.6)
        self.on("For independent draws"); self.play(Create(p1), Create(p2), run_time=1.1); c = para(["independent", "finite variance"], 36, G).move_to([0, 1.9, 0]); self.on("with a finite", -.2); self.play(FadeIn(c), run_time=.5)
        self.on("the shape of the"); self.play(Indicate(p1, color=W), Indicate(p2, color=W), run_time=.8); self.on("is forgotten", -.1); self.play(FadeOut(p1), FadeOut(p2), FadeOut(c), run_time=.7)
        self.play(b1.animate.shift(RIGHT * 3.6), b2.animate.shift(LEFT * 3.6), base[0].animate.shift(RIGHT * 3.6), base[1].animate.shift(LEFT * 3.6), run_time=1.1)
        m = VGroup(DashedLine([0, -2.2, 0], [0, .27, 0], color=R, stroke_width=4), T("mean", 38, R).move_to([0, -2.7, 0])); s = VGroup(Line([0, -.7, 0], [.8, -.7, 0], color=R, stroke_width=7), T("standard deviation", 38, R).move_to([3.7, -.7, 0]))
        self.on("Only its mean", .1); self.play(FadeIn(m), run_time=.5); self.on("its standard", 0); self.play(FadeIn(s), run_time=.5); self.end(); self.clear_all()

    # ---------------- 6: the desk
    def c6(self):
        P = lambda x, y: np.array([(x - 25) * .78, -2.3 + 29 * y, 0]); f = lambda x: nd((x - 25) / 2.5) / 2.5; e = lambda x: gp(x, 100, .25)
        cv = lambda h, c, w: VMobject(color=c, stroke_width=w).set_points_as_corners([P(x, h(x)) for x in np.linspace(17, 33.3, 200)])
        ax = Line(P(17, 0), P(33.3, 0), color=G, stroke_width=3); tk = VGroup(*[T(str(v), 30, G).move_to(P(v, 0) + DOWN * .35) for v in (20, 25, 30)]); la = T("average of 64 files, minutes", 32, G).move_to([0, -3.4, 0])
        self.play(Create(ax), FadeIn(tk), FadeIn(la), run_time=.6); c = cv(f, BL, 6); self.play(Create(c), run_time=1.0)
        h = M(r"\frac{1800}{64}=28.125", 46, R).move_to([4.4, 2.7, 0]); mk = Line(P(28.125, 0), P(28.125, .1), color=R, stroke_width=6)
        self.on("means an average", -.1); self.play(FadeIn(h), run_time=.6); self.on("twenty eight", -.1); self.play(Create(mk), run_time=.7)
        br = DoubleArrow(P(25, .025), P(28.125, .025), buff=0, color=Y, stroke_width=5, max_tip_length_to_length_ratio=.12); bt = M("1.25", 44, Y).move_to(P(26.5, .045)); md = DashedLine(P(25, 0), P(25, f(25)), color=G, stroke_width=3)
        self.on("one and a quarter", -.1); self.play(Create(md), GrowFromCenter(br), FadeIn(bt), run_time=.9)
        se = T("1.25 standard errors", 32, Y).move_to([-4.6, .3, 0]); self.on("standard errors", -.1); self.play(FadeIn(se), Indicate(bt, color=W), run_time=.7)
        ta = Polygon(P(28.125, 0), *[P(x, f(x)) for x in np.linspace(28.125, 33.3, 50)], P(33.3, 0), fill_color=R, fill_opacity=.85, stroke_width=0); self.on("The normal curve gives", .1); self.play(FadeIn(ta), run_time=.8)
        n1 = VGroup(M("0.106", 58, R), T("normal", 32, G)).arrange(DOWN, buff=.15).move_to([4.2, 1.1, 0]); self.on("zero point one zero six", -.1); self.play(FadeIn(n1, scale=1.2), run_time=.6)
        ex = cv(e, Y, 4); self.on("The exact answer", 0); self.play(FadeOut(se), Create(ex), run_time=1.2)
        n2 = VGroup(M("0.109", 58, Y), T("exact", 32, G)).arrange(DOWN, buff=.15).move_to([-4.3, 1.1, 0]); self.on("zero point one zero nine", -.1); self.play(FadeIn(n2, scale=1.2), run_time=.6)
        self.end(); self.clear_all(.3)

    def c7(self):
        ns = [1, 2, 5, 12, 30, 64]; rows, labs = self.stage([sg(n) for n in ns], ns); [r[1].set_stroke(opacity=.4) for r in rows]
        self.play(*[FadeIn(r) for r in rows], FadeIn(labs[0]), FadeIn(labs[5]), run_time=.5); a = self.fix(T("the files: skewed", 40, Y).move_to([-4.0, 3.3, 0])); b = self.fix(T("their average: normal", 40, R).move_to([3.3, 3.3, 0]))
        self.on("skewed", -.3); self.play(rows[0][1].animate.set_stroke(color=Y, width=8, opacity=1), FadeIn(a), run_time=.6)
        self.on("becomes normal", -.4); self.play(rows[5][1].animate.set_stroke(color=R, width=9, opacity=1), FadeIn(b), run_time=.7)
        self.begin_ambient_camera_rotation(rate=.02); self.end()
