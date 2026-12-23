from film import *
f = lambda a, b: a * np.exp(-a - b)                    # joint density, mean claim = 1
g = lambda s, t: s * t * t * np.exp(-t)                # density of (share, total)


def poly(ps, c=BL, op=.5, sw=2, sc=None): return Polygon(*ps, fill_color=c, fill_opacity=op, stroke_color=sc or c, stroke_width=sw)


def prism(P, h, c=R, op=.9):
    """column on the footprint P (list of 3D floor points) with flat top at height h"""
    up = np.array([0, 0, h]); n = len(P); mid = sum(P) / n
    sides = sorted(range(n), key=lambda i: -(P[i] + P[(i + 1) % n])[1])
    o = VGroup(*[poly([P[i], P[(i + 1) % n], P[(i + 1) % n] + up, P[i] + up], interpolate_color(ManimColor(c), ManimColor(BG), .35), op, 0) for i in sides])
    return o.add(poly([p + up for p in P], c, 1, 2, W))


class Film(Base):
    def construct(self):
        self.set_camera_orientation(focal_distance=30); self.flat(); self.run(); self.wait(.8)

    # ---------------- money bar
    def money(self, L, x0=-5.8, y=.4, k=1.0, h=1.0):
        s, o = 0, VGroup()
        for i, l in enumerate(L):
            c = [BL, DB, G][i]
            o.add(Rectangle(width=l * k, height=h, fill_color=c, fill_opacity=.95, stroke_color=BG, stroke_width=4).move_to([x0 + (s + l / 2) * k, y, 0])); s += l
        return o

    def c0(self):
        A = [1.5, 1.1, 1.2]; b = self.money(A)
        l1 = T("branch one", 36, BL).move_to([-5.8, 1.45, 0], aligned_edge=LEFT); l2 = T("branch two", 36, G).move_to([-2.7, 1.45, 0], aligned_edge=LEFT)
        self.at(.3); self.play(FadeIn(l1), FadeIn(l2), run_time=.7)
        self.on("the first paid"); self.play(FadeIn(b[0], shift=DOWN * .5), run_time=.5); self.play(FadeIn(b[1], shift=DOWN * .5), run_time=.5)
        self.on("the second paid"); self.play(FadeIn(b[2], shift=DOWN * .5), run_time=.6)
        k = 2.9; B = self.money(A, k=k); tb = Line([-5.8, -.55, 0], [-2.0, -.55, 0], color=W, stroke_width=4); tl = T("total", 38).next_to(tb, DOWN, buff=.2)
        self.on("the total was"); self.play(Create(tb), FadeIn(tl), run_time=.5)
        ln = Line([-5.8, -.55, 0], [-5.8 + 3.8 * k, -.55, 0], color=W, stroke_width=4)
        self.on("unusually large"); self.play(Transform(b, B), Transform(tb, ln), tl.animate.set_x(-5.8 + 1.9 * k), l2.animate.move_to([-5.8 + 2.6 * k, 1.45, 0], aligned_edge=LEFT), run_time=1.3)
        br = Brace(VGroup(b[0], b[1]), UP, color=Y, buff=.15).shift(UP * .85)
        sh = T("share of branch one?", 42, Y).next_to(br, UP, buff=.2)
        self.on("Should head office"); self.play(Indicate(VGroup(b[0], b[1]), color=BL, scale_factor=1.04), run_time=1.0)
        self.on("an unusual share", -.6); self.play(GrowFromCenter(br), FadeIn(sh, shift=UP * .2), run_time=.9)
        self.end(); self.clear_all()

    # ---------------- the hill over the two branches
    def c1(self):
        self.ph, self.th = 64 * DEGREES, -58 * DEGREES; self.set_camera_orientation(phi=self.ph, theta=self.th)
        k, z = 1.15, 9.0; O = np.array([-3.9, -2.4, -1.35]); P = lambda a, b, h=0: O + np.array([a * k, b * k, h * z])
        # move the picture left on the screen
        O += -1.5 * np.array([-np.sin(self.th), np.cos(self.th), 0])
        O += np.array([1.0, 0, 0])
        x = Line(P(0, 0), P(5, 0), color=G, stroke_width=4); y = Line(P(0, 0), P(0, 5), color=G, stroke_width=4)
        tick = VGroup(*[Line(P(i, 0), P(i, 5), color=G, stroke_width=1, stroke_opacity=.5) for i in range(1, 6)], *[Line(P(0, i), P(5, i), color=G, stroke_width=1, stroke_opacity=.5) for i in range(1, 6)])
        lx = T("branch one", 34, BL).move_to(P(2.6, -.75)); ly = T("branch two", 34, W).move_to(P(5.95, 2.9))
        ex = self.fix(T("independent, exponential, same mean", 36).move_to([0, 3.35, 0]))
        self.at(.4); self.play(FadeIn(ex), run_time=.7)
        self.add_fixed_orientation_mobjects(lx, ly); self.remove(lx, ly)
        self.on("Put branch one"); self.play(Create(x), FadeIn(lx), run_time=.9)
        self.on("branch two along", 0); self.play(Create(y), FadeIn(ly), run_time=.8); self.play(FadeIn(tick), run_time=.5)
        S = lambda h, op=.7: Surface(lambda u, v: P(u, v, h * f(u, v)), u_range=[0, 5], v_range=[0, 5], resolution=(16, 16), fill_opacity=op, checkerboard_colors=[BL, DB], stroke_width=.4, stroke_color=G)
        s = S(.001, .3); self.on("The joint density", 0); self.add(s); self.play(Transform(s, S(1)), run_time=1.5)
        self.begin_ambient_camera_rotation(rate=.03)
        cell = [P(a, b) for a, b in ((.95, .55), (1.45, .55), (1.45, 1.05), (.95, 1.05))]
        col = prism(cell, f(1.2, .8) * z)
        pv = self.fix(T("probability", 40, R).move_to([4.7, 1.0, 0])); pw = self.fix(T("= volume", 40, R).move_to([4.7, .35, 0]))
        self.on("probability is", -.2); self.play(s.animate.set_fill(opacity=.18), FadeIn(col), FadeIn(pv), run_time=.7)
        self.on("volume under"); self.play(FadeIn(pw), run_time=.5); self.play(Indicate(col, color=Y, scale_factor=1.15), run_time=.8)
        self.end(); self.stop_ambient_camera_rotation(); self.clear_all(); self.flat()

    # ---------------- bending the floor: stage 0 triangle, 1 level lines, 2 upright rays
    def bend(self, u, t, w, c0=(-3.15, -3.0), c2=(0, -3.0), W2=3.0, H=6.0, k=1.26):
        p0 = np.array([c0[0] + k * u * t, c0[1] + k * t * (1 - u), 0]); p1 = np.array([c2[0] + (u - .5) * t / 5 * W2 * 1.4, c2[1] + H * t / 5, 0]); p2 = np.array([c2[0] + (u - .5) * W2, c2[1] + H * t / 5, 0])
        return p0 + (p1 - p0) * w if w <= 1 else p1 + (p2 - p1) * (w - 1)

    def grid(self, w):
        L = lambda pts, c, s: VMobject(color=c, stroke_width=s).set_points_as_corners([self.bend(u, t, w) for u, t in pts])
        q = np.linspace(0, 1, 11)
        return VGroup(*[L([(u, 5 * v) for v in q], BL if u in (0, 1) else W, 5 if u in (0, 1) else 2.5) for u in (0, .2, .4, .6, .8, 1)], *[L([(v, t) for v in q], Y, 4) for t in (1, 2, 3, 4, 5)])

    def c2(self):
        w = ValueTracker(0); G0 = self.grid(0)
        a = T("branch one", 34, BL).next_to(self.bend(.5, 5, 0) * [0, 0, 0] + [0, -3.0, 0], DOWN, buff=.18); b = T("branch two", 34).rotate(PI / 2).move_to([-3.55, 0, 0])
        self.play(Create(VGroup(G0[0], G0[5])), FadeIn(a), FadeIn(b), run_time=.7)
        n1, n2 = T("share", 40, W).move_to([3.7, 2.2, 0]), T("total", 40, Y).move_to([3.7, 1.4, 0])
        self.on("the share and"); self.play(FadeIn(n1), LaggedStart(*[Create(m) for m in G0[1:5]], lag_ratio=.2), run_time=.8)
        self.play(FadeIn(n2), LaggedStart(*[Create(m) for m in G0[6:]], lag_ratio=.2), run_time=.8)
        mv = always_redraw(lambda: self.grid(w.get_value())); self.remove(*G0, *self.mobjects); self.add(mv, a, b, n1, n2)
        self.on("we bend the floor"); self.play(w.animate.set_value(.35), FadeOut(a), FadeOut(b), run_time=1.0)
        self.on("Lines of equal", .4); self.play(w.animate.set_value(1), run_time=1.6)
        self.on("Rays from", .3); self.play(Indicate(n1, color=BL), run_time=.8)
        self.on("become upright", -.9); self.play(w.animate.set_value(2), run_time=1.5)
        self.play(n1.animate.move_to([0, -3.38, 0]), n2.animate.move_to([-2.4, 0, 0]), run_time=.6)
        self.end(); mv.clear_updaters(); self.clear_all()

    # ---------------- one cell, two floors. Both floors use the same drawn area per unit (1.6), so volumes compare
    K, WS, HT, Z = 1.265, 2.0, .8, 8.5
    def PL(self, a, b, h=0): return np.array([-6.35 + self.K * a, -3.6 + self.K * b, h * self.Z - .3])
    def PR(self, s, t, h=0): return np.array([3.3 + self.WS * s, -3.0 + self.HT * t, h * self.Z - .3])
    def foot(self, a, b, w, d=.25):
        e = np.linspace(-d, d, 5); per = [(x, -d) for x in e[:-1]] + [(d, x) for x in e[:-1]] + [(-x, d) for x in e[:-1]] + [(-d, -x) for x in e[:-1]]
        return [(1 - w) * self.PL(a + x, b + y) + w * self.PR((a + x) / (a + b + x + y), a + b + x + y) for x, y in per]
    @staticmethod
    def ar(P): return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    def col(self, a, b, w, c=R):
        P = self.foot(a, b, w); return prism(P, f(a, b) * self.Z * self.ar(self.foot(a, b, 0)) / self.ar(P), c)

    def floors(self):
        q = np.linspace(0, 1, 5); L = lambda ps, c, s: VMobject(color=c, stroke_width=s).set_points_as_corners(ps)
        o = VGroup()
        for F in (lambda u, t: self.PL(u * t, t - u * t), lambda u, t: self.PR(u, t)):
            o.add(VGroup(*[L([F(u, 5 * v) for v in (0, 1)], G, 3 if u in (0, 1) else 1.5) for u in (0, .2, .4, .6, .8, 1)], *[L([F(v, t) for v in (0, 1)], Y, 2) for t in (1, 2, 3, 4, 5)]))
        return o

    def c3(self):
        self.set_camera_orientation(phi=48 * DEGREES, theta=-90 * DEGREES, focal_distance=90)
        F = self.floors(); la = self.fix(T("two branches", 34, G).move_to([-3.6, 3.3, 0])); lb = self.fix(T("share and total", 34, G).move_to([4.1, 3.3, 0]))
        self.play(FadeIn(F), FadeIn(la), FadeIn(lb), run_time=.7)
        a, b = .7, 1.3; w = ValueTracker(0)
        s0 = poly(self.foot(a, b, 0), R, .9, 2, W); mv = always_redraw(lambda: poly(self.foot(a, b, w.get_value()), R, .9, 2, W))
        self.on("one small cell"); self.play(FadeIn(s0, scale=1.6), run_time=.6); self.add(mv)
        self.on("It lands", -.2); self.play(w.animate.set_value(1), run_time=1.5)
        c0 = self.col(a, b, 0); self.on("the same outcomes", -.2); self.play(FadeIn(c0), run_time=.7)
        v = ValueTracker(0); cm = always_redraw(lambda: self.col(a, b, v.get_value()))
        self.on("it must carry"); self.add(cm); self.play(v.animate.set_value(1), run_time=1.7); cm.clear_updaters()
        sv = self.fix(T("same volume", 40, R).move_to([.95, 2.4, 0])); self.play(FadeIn(sv), run_time=.4)
        h1 = self.fix(M(r"\text{area}\ \div 2", 44).move_to([.9, -.1, 0])); h2 = self.fix(M(r"\text{height}\ \times 2", 44, R).move_to([.9, .8, 0]))
        self.on("the area is halved"); self.play(FadeIn(h1), run_time=.5)
        self.on("the height must"); self.play(FadeIn(h2, scale=1.2), run_time=.5); self.play(Indicate(cm, color=Y, scale_factor=1.08), run_time=.8)
        self.k3 = (F, la, lb, s0, mv, c0, cm, sv, h1, h2); self.end()

    def c4(self):
        F, la, lb, s0, mv, c0, cm, sv, h1, h2 = self.k3; mv.clear_updaters()
        j = self.fix(M(r"|J|=\frac{\text{old area}}{\text{new area}}", 48, Y).move_to([-.4, 3.05, 0])); j2 = self.fix(M(r"=\ \text{total}", 48, Y).next_to(j, RIGHT, buff=.2))
        VGroup(j, j2).move_to([-.2, 3.0, 0])
        self.play(*[FadeOut(m) for m in (la, lb, sv, h1, h2)], run_time=.5)
        self.on("Old area", .3); self.play(FadeIn(j), run_time=.7); self.on("the Jacobian"); self.play(Indicate(j, color=W), run_time=.8)
        self.on("it equals the total"); self.play(FadeIn(j2, scale=1.2), run_time=.6)
        x2 = self.fix(M(r"\times 2", 50, R).move_to([2.6, -.35, 0])); x4 = self.fix(M(r"\times 4", 50, BL).move_to([6.0, 1.7, 0]))
        ln = lambda t: Line(self.PR(0, t), self.PR(1, t), color=Y, stroke_width=8)
        self.on("the total is two"); self.play(Create(ln(2)), run_time=.4); self.bring_to_front(cm)
        self.on("heights double", -.2); self.play(FadeIn(x2, scale=1.3), Indicate(cm, color=Y, scale_factor=1.08), run_time=.8)
        a, b = 3.4, .6; v = ValueTracker(0); d0 = self.col(a, b, 0, BL); d = always_redraw(lambda: self.col(a, b, v.get_value(), BL))
        self.on("Where it is four", -.1); l4 = ln(4); self.play(Create(l4), FadeIn(d0), run_time=.5); self.add(d); self.bring_to_front(cm); self.play(v.animate.set_value(1), run_time=1.1)
        self.on("fourfold", -.2); self.play(FadeIn(x4, scale=1.3), run_time=.5)
        self.end(); d.clear_updaters(); self.clear_all(.3)

    # ---------------- the new hill
    def c5(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-50 * DEGREES, focal_distance=30)
        th = -50 * DEGREES; O = np.array([-2.0, -2.6, -1.1]) - 2.6 * np.array([-np.sin(th), np.cos(th), 0]); P = lambda s, t, h=0: O + np.array([4.0 * s, .68 * t, h * 6.2])
        fr = VGroup(*[Line(P(*a), P(*b), color=G, stroke_width=3) for a, b in (((0, 0), (1, 0)), ((1, 0), (1, 8)), ((0, 0), (0, 8)), ((0, 8), (1, 8)))])
        ls, lt = T("share", 34).move_to(P(.5, -1.1)), T("total", 34, Y).move_to(P(1.22, 4.4)); self.add_fixed_orientation_mobjects(ls, lt); self.remove(ls, lt)
        S = lambda h, op=.7: Surface(lambda u, v: P(u, v, h * g(u, v)), u_range=[0, 1], v_range=[0, 8], resolution=(8, 18), fill_opacity=op, checkerboard_colors=[BL, DB], stroke_width=.4, stroke_color=G)
        s = S(.001, .3); self.play(FadeIn(fr), FadeIn(ls), FadeIn(lt), run_time=.6); self.add(s)
        self.on("a new hill"); self.play(Transform(s, S(1)), run_time=1.6)
        W1 = lambda t, c: poly([P(0, t), P(1, t, g(1, t)), P(1, t)], c, .9, 3)
        w1, w2 = W1(1, Y), W1(5, R)
        self.on("Now cut it", 0); self.play(s.animate.set_fill(opacity=.15), run_time=.4)
        self.on("at a small total", -.2); self.play(FadeIn(w1), run_time=.6); self.on("at a large one", -.2); self.play(FadeIn(w2), run_time=.6)
        self.PF = lambda x, h: np.array([2.4 + 3.6 * x, -2.2 + 9.0 * h, 0])
        base = self.fix(Line(self.PF(0, 0), self.PF(1, 0), color=G, stroke_width=3)); bl = self.fix(T("share", 34).move_to([4.2, -2.6, 0]))
        self.F1, self.F2 = [poly([self.PF(0, 0), self.PF(1, g(1, t)), self.PF(1, 0)], c, .55, 4) for t, c in ((1, Y), (5, R))]
        self.on("The slices differ", -.1)
        A, B = [poly([self.camera.project_point(p) * [1, 1, 0] for p in m.get_vertices()], c, .7, 3) for m, c in ((w1, Y), (w2, R))]
        self.add_fixed_in_frame_mobjects(A, B); self.play(FadeIn(base), FadeIn(bl), Transform(A, self.F1), Transform(B, self.F2), run_time=1.3)
        self.on("the same shape"); self.play(Indicate(A, color=Y, scale_factor=1.05), Indicate(B, color=R, scale_factor=1.05), run_time=.8)
        self.end(); self.k5 = (A, B, base, bl); self.play(*[FadeOut(m) for m in self.mobjects if m not in self.k5 and not isinstance(m, ValueTracker)], run_time=.3)

    def c6(self):
        A, B, base, bl = self.k5; self.flat(); PF = self.PF
        N = lambda c: poly([[-3.0, -2.2, 0], [3.0, 1.4, 0], [3.0, -2.2, 0]], c, .3, 5)
        self.play(Transform(A, N(Y)), Transform(B, N(R)), Transform(base, Line([-3, -2.2, 0], [3, -2.2, 0], color=G, stroke_width=3)), bl.animate.move_to([0, -3.3, 0]), run_time=1.5)
        q = lambda s: -3 + 6 * s; H = lambda s: -2.2 + 3.6 * s
        tri = poly([[-3.0, -2.2, 0], [3.0, 1.4, 0], [3.0, -2.2, 0]], BL, .35, 5); nb = VGroup(*[M(a, 36, G).move_to([q(s), -2.62, 0]) for a, s in (("0", 0), (r"0.8", .8), ("1", 1))])
        self.on("whatever the total", 0); self.play(FadeIn(tri), FadeOut(A), FadeOut(B), FadeIn(nb), run_time=.7)
        big = poly([[q(.8), -2.2, 0], [q(.8), H(.8), 0], [q(1), H(1), 0], [q(1), -2.2, 0]], R, .9, 3); nb[1]
        self.on("more than eighty"); self.play(FadeIn(big), nb[1].animate.set_color(R), run_time=.8)
        p = M("0.36", 64, R).move_to([4.5, -.6, 0]); self.on("zero point three six"); self.play(FadeIn(p, scale=1.3), run_time=.6)
        bar = self.money([.5, .36, .14], x0=-5.6, y=2.7, k=3.4, h=.7); cap = T("total", 34, G).move_to([-5.6, 2.05, 0], aligned_edge=LEFT)
        self.on("in a cheap year", -.8); self.play(FadeIn(bar), FadeIn(cap), run_time=.5)
        self.on("in a terrible"); self.play(Transform(bar, self.money([.5, .36, .14], x0=-5.6, y=2.7, k=11.2, h=.7)), run_time=1.0)
        self.end(); self.clear_all()

    # ---------------- all cells
    def c7(self):
        w = ValueTracker(0); q = np.linspace(0, 1, 6); B = lambda u, t, w: self.bend(u, t, w, (-6.3, -3.4), (4.2, -3.4), 2.6, 5.2, 1.04)
        cols = [interpolate_color(ManimColor(BL), ManimColor(Y), x) for x in np.linspace(0, 1, 5)]
        def cells(w):
            o = VGroup()
            for i in range(5):
                for j in range(5):
                    us = np.linspace(q[i], q[i + 1], 3); 
                    o.add(poly([B(u, j, w) for u in us] + [B(u, j + 1, w) for u in us[::-1]], cols[j], .85 if (i + j) % 2 else .5, 1.5, BG))
            return o
        gh = cells(0).set_fill(opacity=.13); mv = always_redraw(lambda: cells(w.get_value()))
        la = T("two branches", 34, G).move_to([-3.2, 2.35, 0]); lb = T("share and total", 34, G).move_to([4.2, 2.35, 0])
        self.play(FadeIn(gh), FadeIn(mv), FadeIn(la), run_time=.8)
        self.on("told us nothing", 0); self.play(Indicate(la, color=W), run_time=.8)
        self.on("To change", .2); self.play(w.animate.set_value(1), run_time=1.6); self.play(w.animate.set_value(2), FadeIn(lb), run_time=1.5)
        s = T("Move the cell. Keep the probability.", 46).move_to([0, 3.25, 0]); self.on("and keep", -.5); self.play(FadeIn(s), run_time=.7)
        self.end()
