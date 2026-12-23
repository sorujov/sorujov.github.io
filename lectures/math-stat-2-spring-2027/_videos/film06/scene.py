from film import *
from math import gamma as Ga
m1 = lambda t: 1 / (1 - 4 * t)
gam = lambda u, a, b: 0 if u <= 0 else u ** (a - 1) * np.exp(-u / b) / (Ga(a) * b ** a)
FLAT = dict(color=G, include_tip=False, stroke_width=3)


def curve(ax, f, a, b, c=BL, w=5, n=120):
    x = np.linspace(a, b, n)
    return VMobject(color=c, stroke_width=w).set_points_as_corners([ax.c2p(v, f(v)) for v in x])


def area(ax, f, a, b, c=R, op=.55, n=80):
    x = np.linspace(a, b, n)
    return Polygon(ax.c2p(a, 0), *[ax.c2p(v, f(v)) for v in x], ax.c2p(b, 0), fill_color=c, fill_opacity=op, stroke_width=0)


class Ax(VGroup):
    """plain axes: lines through the corner, exact c2p"""
    def __init__(self, o, x, y, sx, sy, z=None, sz=1, c=G):
        self.o, self.x, self.y, self.z, self.s = np.array(o, float), x, y, z, (sx, sy, sz)
        super().__init__()
        q = lambda a, b, h=0: Line(self.c2p(x[0], y[0], 0), self.c2p(a, b, h), color=c, stroke_width=3)
        self.add(q(x[1], y[0]), q(x[0], y[1]))
        if z: self.add(q(x[0], y[0], z))

    def c2p(self, a, b=0, h=0):
        return self.o + np.array([(a - self.x[0]) * self.s[0], (b - self.y[0]) * self.s[1], h * self.s[2]])


class Film(Base):
    def construct(self):
        self.flat(); self.run(); self.wait(.8)

    # ---- the strip of minutes, shared by clips 0 and 1
    def strip(self):
        self.X = lambda v: -5.6 + .28 * v
        y = -1.9
        ln = Line([self.X(0), y, 0], [self.X(40), y, 0], color=G, stroke_width=3)
        tk = VGroup(*[Line([self.X(v), y - .1, 0], [self.X(v), y + .1, 0], color=G, stroke_width=3) for v in (0, 10, 20, 30, 40)])
        nb = VGroup(*[T(str(v), 30, G).move_to([self.X(v), y - .42, 0]) for v in (0, 10, 20, 30, 40)])
        un = T("minutes", 30, G).move_to([self.X(35), y - .42, 0])
        return VGroup(ln, tk, nb, un)

    def bars(self, L):
        y, s, out = -1.42, 0, VGroup()
        for i, l in enumerate(L):
            out.add(Rectangle(width=.28 * l, height=.8, fill_color=[BL, DB][i % 2], fill_opacity=.9, stroke_color=BG, stroke_width=3)
                    .move_to([self.X(s + l / 2), y, 0])); s += l
        return out

    def c0(self):
        st = self.strip()
        close = Line([self.X(30), -2.05, 0], [self.X(30), .1, 0], color=R, stroke_width=6)
        cl = T("closing time", 32, R).next_to(close, UP, buff=.15)
        ppl = VGroup(*[VGroup(Circle(radius=.2, fill_opacity=1, color=BL), Arc(radius=.36, start_angle=0, angle=PI, color=BL, fill_opacity=1).shift(DOWN * .62))
                       for _ in range(5)]).arrange(RIGHT, buff=.75).move_to([-2.2, 2.3, 0])
        ag = VGroup(Circle(radius=.2, fill_opacity=1, color=Y), Arc(radius=.36, start_angle=0, angle=PI, color=Y, fill_opacity=1).shift(DOWN * .62)).move_to([4.3, 2.3, 0])
        al = T("agent", 30, Y).next_to(ag, DOWN, buff=.2); pl = T("waiting", 30, BL).next_to(ppl, DOWN, buff=.2)
        self.play(Create(st), run_time=1.1)
        self.on("in thirty minutes"); self.play(Create(close), FadeIn(cl), run_time=.7)
        self.on("Five customers"); self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * .4) for p in ppl], lag_ratio=.18), FadeIn(pl), run_time=1.1)
        self.on("one agent"); self.play(FadeIn(ag, scale=1.4), FadeIn(al), run_time=.5)
        A, B, C = self.bars([2, 4, 1, 5, 3]), self.bars([3, 6.5, 2, 5, 3.5]), self.bars([6, 1.5, 12, 4, 9.5])
        self.on("independent"); self.play(LaggedStart(*[AnimationGroup(GrowFromEdge(b, LEFT), Indicate(p, color=W, scale_factor=1.15)) for p, b in zip(ppl, A)], lag_ratio=.3), run_time=1.7)
        ex = T("each call: mean 4 minutes", 34).move_to([-2.2, .75, 0])
        self.on("a mean of four"); self.play(Transform(A, B), FadeIn(ex), run_time=1.0)
        self.on("What is the chance"); self.play(Transform(A, C), run_time=1.1)
        late = Rectangle(width=.28 * 3, height=.8, fill_color=R, fill_opacity=1, stroke_width=0).move_to([self.X(31.5), -1.42, 0])
        q = T("?", 80, Y).move_to([self.X(35.5), -1.35, 0])
        self.on("stays late"); self.play(FadeIn(late), FadeIn(q, scale=1.6), run_time=.5)
        self.keep = (st, close, A, late, q); self.old = (cl, ppl, ag, al, pl, ex); self.end()

    def c1(self):
        if not hasattr(self, "keep"):
            st = self.strip(); self.add(st); self.keep = (st, *[VGroup() for _ in range(4)])
        st, close, A, late, q = self.keep
        self.play(*[FadeOut(m) for m in getattr(self, "old", [VGroup()])], run_time=.4)
        tw = Triangle(color=Y, fill_opacity=1).scale(.17).move_to([self.X(20), -2.78, 0]); tl = T("average total", 32, Y).move_to([self.X(20), -3.25, 0])
        self.on("twenty minutes", -.3); self.play(FadeOut(A), FadeOut(late), FadeOut(q), FadeIn(tw, shift=UP * .3), FadeIn(tl), run_time=.7)
        ax = Axes(x_range=[0, 40, 10], y_range=[0, .1, .1], x_length=11.2, y_length=3.6, axis_config=FLAT)
        ax.shift(np.array([self.X(0), -1.9, 0]) - ax.c2p(0, 0))
        cs = VGroup(*[curve(ax, lambda u, a=a: gam(u, a, 20 / a), 0, 40, c, 5) for a, c in ((2, G), (5, BL), (20, W))])
        self.on("the chance depends", 0); self.play(Create(cs[0]), run_time=.9); self.play(Create(cs[1]), run_time=.8); self.play(Create(cs[2]), run_time=.8)
        w = T("same average, different shapes", 34).move_to([-1.9, 3.3, 0]); self.play(FadeIn(w), run_time=.4)
        ints = M(r"\int\!\!\int\!\!\int\!\!\int\!\!\int", 76, R).move_to([4.0, 2.55, 0]); il = T("five dimensions", 32, R).next_to(ints, DOWN, buff=.2)
        self.on("adding five"); self.play(LaggedStart(*[FadeIn(g, shift=DOWN * .2) for g in [*ints[0], il]], lag_ratio=.3), run_time=1.3)
        self.end(); self.clear_all()

    def mgf_axes(self, x0, y0, wx, hy, tmax=.125, top=2, step=1):
        return Ax([x0, y0, 0], (-.25, tmax), (0, top), wx / (tmax + .25), hy / top)

    def c2(self):
        t = ValueTracker(0)
        a1 = Axes(x_range=[0, 24, 8], y_range=[0, .26, .26], x_length=5.4, y_length=3.6, axis_config=FLAT, y_axis_config=dict(include_ticks=False))
        a1.shift(np.array([-6.2, -2.2, 0]) - a1.c2p(0, 0))
        xl = T("length of a call, minutes", 28, G).next_to(a1.c2p(12, 0), DOWN, buff=.55)
        nb = VGroup(*[T(str(v), 28, G).next_to(a1.c2p(v, 0), DOWN, buff=.18) for v in (0, 8, 16, 24)])
        d = curve(a1, lambda y: .25 * np.exp(-y / 4), 0, 24)
        dl = T("one call", 32, BL).move_to(a1.c2p(6.2, .245))
        g = lambda y: .25 * np.exp(-y / 4 + t.get_value() * y)
        fill = always_redraw(lambda: area(a1, g, 0, 24, Y, .4)); gl = always_redraw(lambda: curve(a1, g, 0, 24, Y, 5))
        a2 = self.mgf_axes(1.3, -2.2, 4.6, 3.6)
        P = lambda v: a2.c2p(v, m1(v))
        l2 = VGroup(M("t", 38).next_to(a2.c2p(.125, 0), RIGHT, buff=.2), M("0", 32, G).next_to(a2.c2p(0, 0), DOWN, buff=.18),
                    M("1", 32, G).next_to(a2.c2p(-.25, 1), LEFT, buff=.15), M("2", 32, G).next_to(a2.c2p(-.25, 2), LEFT, buff=.15))
        dash = DashedLine(a2.c2p(-.25, 1), a2.c2p(0, 1), color=G, stroke_width=2)
        self.at(.3); self.play(Create(a1), FadeIn(xl), FadeIn(nb), run_time=.8); self.on("Describe one call"); self.play(Create(d), FadeIn(dl), run_time=.8)
        self.on("Choose a number t", 0); self.play(Create(a2), FadeIn(l2), run_time=.8)
        h1 = M(r"e^{\,tY}", 58, Y).move_to([-3.2, 2.75, 0])
        self.on("raise e"); self.play(FadeIn(h1, scale=1.3), run_time=.5)
        self.add(fill, gl); self.play(t.animate.set_value(.08), run_time=1.3)
        dot = Dot(P(.08), radius=.12, color=Y); stem = always_redraw(lambda: Line(a2.c2p(t.get_value(), 0), P(t.get_value()), color=Y, stroke_width=5))
        dot.add_updater(lambda m: m.move_to(P(t.get_value())))
        h2 = M(r"m(t)=E\!\left(e^{\,tY}\right)", 50).move_to([3.7, 2.75, 0])
        self.on("and average"); self.play(Indicate(fill, color=Y, scale_factor=1.03), FadeIn(stem), FadeIn(dot, scale=2), FadeIn(h2), run_time=.8)
        self.on("Do this", 0); self.play(t.animate.set_value(-.25), run_time=1.0)
        tr = always_redraw(lambda: curve(a2, m1, -.25, max(t.get_value(), -.249), BL, 6)); self.add(tr); self.bring_to_front(dot)
        self.play(t.animate.set_value(.125), run_time=1.7)
        f = M(r"\frac{1}{1-4t}", 46, BL).move_to(a2.c2p(-.09, 1.55))
        self.on("moment generating"); self.play(FadeIn(f), t.animate.set_value(0), Create(dash), run_time=.9)
        self.end(); fill.clear_updaters(); self.clear_all()

    # ---- the surface
    def stage(self):
        self.th, self.ph = -66 * DEGREES, 68 * DEGREES
        self.set_camera_orientation(phi=self.ph, theta=self.th)
        k = 4.8 / .375; ax = Ax([-2.4, -2.4, -2.05], (-.25, .125), (-.25, .125), k, k, 4, 1.0)
        return ax, ax

    def cur3(self, ax, f, c=BL, w=6): return VMobject(color=c, stroke_width=w).set_points_as_corners([ax.c2p(*f(v)) for v in np.linspace(-.25, .125, 50)])

    def c3(self):
        ax, fr = self.stage(); self.ax = ax
        floor = Polygon(*[ax.c2p(a, b, 0) for a, b in ((-.25, -.25), (.125, -.25), (.125, .125), (-.25, .125))], stroke_color=G, stroke_width=2, fill_color=W, fill_opacity=.05)
        l0 = VGroup(Line(ax.c2p(-.25, 0, 0), ax.c2p(.125, 0, 0), color=G, stroke_width=2), Line(ax.c2p(0, -.25, 0), ax.c2p(0, .125, 0), color=G, stroke_width=2))
        k1 = self.cur3(ax, lambda v: (v, 0, m1(v))); k2 = self.cur3(ax, lambda v: (0, v, m1(v)), Y)
        la = VGroup(M("t_1", 42, BL).move_to(ax.c2p(-.06, -.31, 0)), M("t_2", 42, Y).move_to(ax.c2p(.175, -.06, 0)))
        ha = self.fix(M(r"m(t_1)", 46, BL).move_to([-5.2, 3.2, 0])); hb = self.fix(M(r"m(t_2)", 46, Y).move_to([-2.6, 3.2, 0])); hx = self.fix(M(r"\times", 46).move_to([-3.9, 3.2, 0]))
        self.play(Create(fr), FadeIn(floor), run_time=.8); self.add_fixed_orientation_mobjects(*la)
        self.on("each with its own t", -.4); self.play(Create(l0[0]), Create(k1), FadeIn(ha), run_time=.9); self.play(Create(l0[1]), Create(k2), FadeIn(hb), run_time=.9)
        self.on("the average of the product"); eq = self.fix(M(r"E\!\left(e^{t_1Y_1}\,e^{t_2Y_2}\right)=", 46).move_to([-3.9, 3.2, 0]))
        VGroup(ha, hb, hx)
        self.play(FadeIn(eq), ha.animate.move_to([-.75, 3.2, 0]), hb.animate.move_to([1.65, 3.2, 0]), hx.animate.move_to([.45, 3.2, 0]), run_time=1.0)
        self.on("product of the averages"); self.play(Indicate(ha, color=W), Indicate(hb, color=W), run_time=.9)
        S = lambda op: surf(ax, lambda a, b: m1(a) * m1(b), [-.25, .125], [-.25, .125], 14, op)
        srf = S(.62); self.on("Over every point", 0); self.play(FadeIn(srf), run_time=1.2)
        a, b = .05, .1; st = Line(ax.c2p(a, b, 0), ax.c2p(a, b, m1(a) * m1(b)), color=R, stroke_width=8); sd = Dot3D(ax.c2p(a, b, m1(a) * m1(b)), radius=.09, color=R)
        num = self.fix(M(r"1.25\times 1.67=2.08", 38, R).move_to([5.0, .6, 0]))
        self.on("the height is"); self.play(srf.animate.set_fill(opacity=.3), Create(st), run_time=.7); self.add(sd); self.play(FadeIn(num), run_time=.4)
        self.keep3 = (srf, st, sd, num, eq, ha, hb, hx, k1, k2, l0, la, floor, fr); self.end()

    def c4(self):
        if not hasattr(self, "keep3"): self.cur = 3; raise SystemExit("run clip 3 with 4")
        srf, st, sd, num, eq, ha, hb, hx, k1, k2, l0, la, floor, fr = self.keep3; ax = self.ax
        s = ValueTracker(-.25); f2 = lambda v: m1(v) ** 2
        self.on("both calls use"); self.play(*[FadeOut(m) for m in (st, sd, num, eq, ha, hb, hx)], run_time=.6)
        same = self.fix(M("t_1=t_2=t", 50, Y).move_to([-4.2, 3.2, 0])); self.play(FadeIn(same), run_time=.5)
        dg = Line(ax.c2p(-.25, -.25, 0), ax.c2p(.125, .125, 0), color=Y, stroke_width=7)
        self.on("walk along"); self.play(Create(dg), run_time=1.0)
        self.move_camera(theta=-47 * DEGREES, run_time=.2)
        sl = always_redraw(lambda: wall(ax, [(v, v, f2(v)) for v in np.linspace(-.25, max(s.get_value(), -.249), 40)], R, .8))
        self.on("and cut", -.1); self.add(sl); self.play(s.animate.set_value(.125), srf.animate.set_fill(opacity=.14), FadeOut(k1), FadeOut(k2), FadeOut(l0), run_time=1.6)
        f = self.fix(M(r"m(t)\times m(t)", 50, R).move_to([4.2, 3.4, 0])); lb = self.fix(T("the sum of two calls", 34, R).move_to([4.2, 2.8, 0]))
        self.on("belongs to the sum"); self.play(FadeIn(lb), sl.animate.set_fill(opacity=1), run_time=.6)
        self.on("become multiplying", -.6); self.play(FadeIn(f, scale=1.2), run_time=.5); self.play(Indicate(f, color=W), run_time=.6)
        self.end(); sl.clear_updaters(); self.clear_all(.2); self.flat()

    # ---- powers and the table
    def pw(self, n, ax, c=R): return curve(ax, lambda v: m1(v) ** n, -.25, .08, c, 7)

    def c5(self):
        ax = self.mgf_axes(-3.6, -2.7, 7.6, 5.6, .08, 7); n = ValueTracker(2)
        l = VGroup(M("t", 40).next_to(ax.c2p(.08, 0), RIGHT, buff=.2), M("0", 32, G).next_to(ax.c2p(0, 0), DOWN, buff=.18), M("1", 32, G).next_to(ax.c2p(-.25, 1), LEFT, buff=.15), M("7", 32, G).next_to(ax.c2p(-.25, 7), LEFT, buff=.15))
        b = self.pw(1, ax, BL); r = always_redraw(lambda: self.pw(n.get_value(), ax))
        bl = T("one call", 34, BL).move_to(ax.c2p(-.17, 1.35)); base = M(r"\left(\frac{1}{1-4t}\right)", 60, R).move_to([-1.0, 2.0, 0])
        ex = Integer(2, font_size=50, color=R); ex.add_updater(lambda m: m.set_value(int(round(n.get_value()))).next_to(base.get_corner(UR), RIGHT, buff=.06))
        self.play(FadeIn(ax), FadeIn(l), FadeIn(b), FadeIn(r), FadeIn(bl), FadeIn(base), FadeIn(ex), run_time=.5)
        self.on("Multiply", 0); self.play(n.animate.set_value(5), run_time=2.0)
        self.on("fifth power", -.3); self.play(Indicate(ex, color=W, scale_factor=1.5), run_time=.6)
        self.end(); r.clear_updaters(); ex.clear_updaters(); self.clear_all(.15)

    def table(self):
        ax = self.mgf_axes(-6.0, -1.9, 4.2, 3.9, .08, 7)
        l = VGroup(M("t", 38).next_to(ax.c2p(.08, 0), RIGHT, buff=.15), M("0", 30, G).next_to(ax.c2p(0, 0), DOWN, buff=.18))
        r = self.pw(5, ax); f = M(r"\left(\frac{1}{1-4t}\right)^{5}", 46, R).move_to([-4.6, 1.1, 0])
        a2 = Axes(x_range=[0, 60, 10], y_range=[0, .05, .05], x_length=7.2, y_length=3.7, axis_config=FLAT, y_axis_config=dict(include_ticks=False)); a2.shift(np.array([-.8, -1.9, 0]) - a2.c2p(0, 0))
        n2 = VGroup(*[T(str(v), 30, G).next_to(a2.c2p(v, 0), DOWN, buff=.2) for v in (0, 20, 30, 40, 60)]); n2[2].set_color(R)
        u = T("total of five calls, minutes", 30, G).next_to(a2.c2p(30, 0), DOWN, buff=.65)
        g = lambda v: gam(v, 5, 4)
        return VGroup(ax, l), r, f, VGroup(a2, n2, u), curve(a2, g, 0, 60, BL, 6), area(a2, g, 30, 60, R, .85), Line(a2.c2p(30, 0), a2.c2p(30, .024), color=R, stroke_width=4), a2

    def c6(self):
        fr, r, f, fr2, d, tail, mk, a2 = self.table()
        self.play(FadeIn(fr), Create(r), FadeIn(f), run_time=.9)
        ar = Arrow([-1.9, 2.95, 0], [.3, 2.95, 0], color=W, buff=0, stroke_width=5); nm = M(r"\text{gamma},\ \alpha=5,\ \beta=4", 48, BL).move_to([3.4, 2.95, 0])
        h = T("in the table", 34, G).move_to([-4.2, 2.95, 0])
        rows = [(r"\text{exponential}", r"(1-\beta t)^{-1}"), (r"\text{gamma}", r"(1-\beta t)^{-\alpha}"), (r"\text{normal}", r"e^{\mu t+\sigma^2t^2/2}"), (r"\text{Poisson}", r"e^{\lambda(e^t-1)}")]
        tb = VGroup(*[VGroup(M(a, 42).move_to([1.6, 1.4 - .95 * i, 0], aligned_edge=LEFT), M(b, 42).move_to([4.3, 1.4 - .95 * i, 0], aligned_edge=LEFT)) for i, (a, b) in enumerate(rows)])
        bx = SurroundingRectangle(tb[1], color=Y, buff=.2)
        self.on("one distribution"); self.play(Indicate(f, color=W), LaggedStart(*[FadeIn(q, shift=LEFT * .2) for q in tb], lag_ratio=.25), run_time=1.3)
        self.on("in the table"); self.play(FadeIn(h), GrowArrow(ar), Create(bx), run_time=.7)
        self.on("the gamma"); self.play(Write(nm), run_time=1.6)
        self.on("So the shape", -.4); self.play(FadeOut(tb), FadeOut(bx), FadeIn(fr2), run_time=.5); self.play(Create(d), run_time=1.1)
        self.on("the area beyond"); self.play(Create(mk), run_time=.4); self.play(FadeIn(tail), run_time=.7)
        p = M("0.132", 60, R).move_to(a2.c2p(47, .021)); self.on("zero point one three"); self.play(FadeIn(p, scale=1.4), run_time=.6)
        self.keep6 = (r, f, tail, p, d, h, ar, nm); self.end()

    def c7(self):
        r, f, tail, p, d, h, ar, nm = self.keep6
        s = T("Multiply the functions, read the name.", 46, W).move_to([0, 2.95, 0])
        self.play(FadeOut(h), FadeOut(ar), FadeOut(nm), run_time=.4)
        self.on("multiply", -.3); self.play(FadeIn(s), Indicate(f, color=W), run_time=1.0)
        self.on("read the name"); self.play(d.animate(rate_func=there_and_back).set_stroke(width=12), Indicate(p, color=W), run_time=1.2)
        self.end()
