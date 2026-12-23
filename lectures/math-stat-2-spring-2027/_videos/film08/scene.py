from film import *
RNG = np.random.default_rng(8); Z = RNG.normal(size=(300, 3)); D1 = np.ones(3) / np.sqrt(3)
Z = Z[np.abs(Z).max(1).argsort()]                       # inner points first
ONE = np.array([1.9, -.7, 1.2])                         # the sample followed through the film: mean 0.8
c3d = lambda x: np.sqrt(x) * np.exp(-x / 2) / np.sqrt(2 * np.pi)
c2d = lambda x: .5 * np.exp(-x / 2)
proj = lambda q, l=1.0: q - l * (q @ D1)[..., None] * D1


class Film(Base):
    S = .9
    def construct(self): self.set_camera_orientation(focal_distance=40); self.flat(); self.run(); self.wait(.8)

    # ---- everything in space is redrawn from the camera, with its centre kept at (sx, sy) on the screen
    def ru(self):
        th, ph = self.camera.get_theta(), self.camera.get_phi()
        return np.array([-np.sin(th), np.cos(th), 0]), np.array([-np.cos(th) * np.cos(ph), -np.sin(th) * np.cos(ph), np.sin(ph)])

    def P(self, q):
        r, u = self.ru(); return self.S * np.asarray(q, float) + self.sx.get_value() * r + self.sy * u

    def cloud(self, Q, c=BL, rad=.05, op=.9):
        r, u = self.ru(); k = .5523 * rad
        e = [r * rad, r * rad + u * k, u * rad + r * k, u * rad, u * rad, u * rad - r * k, -r * rad + u * k, -r * rad, -r * rad, -r * rad - u * k, -u * rad - r * k, -u * rad, -u * rad, -u * rad + r * k, r * rad - u * k, r * rad]
        m = VMobject(fill_color=c, fill_opacity=op, stroke_width=0); m.set_points((self.P(Q)[:, None, :] + np.array(e)[None]).reshape(-1, 3)); return m

    def ln(self, a, b, c=G, w=3): return Line(self.P(a), self.P(b), color=c, stroke_width=w)
    def axes3(self): return VGroup(*[self.ln(-3.4 * e, 3.4 * e, G, 2.5) for e in np.eye(3)])
    def yl(self, w=6): return self.ln(-3.7 * D1, 3.7 * D1, Y, w)

    def disc(self, op=.12):
        a, b = np.array([1, -1, 0]) / 2 ** .5, np.array([1, 1, -2]) / 6 ** .5
        return Polygon(*[self.P(3.4 * (np.cos(t) * a + np.sin(t) * b)) for t in np.linspace(0, 2 * PI, 49)[:-1]], fill_color=W, fill_opacity=op, stroke_color=W, stroke_width=1.5, stroke_opacity=.6)

    def scene3(self, th, ph, sx=0.0, sy=-.1):
        self.set_camera_orientation(phi=ph * DEGREES, theta=th * DEGREES); self.sx = ValueTracker(sx); self.sy = sy

    # ---- 0
    def c0(self):
        X = lambda v: np.array([-.9 + 2.2 * v, -.7, 0])
        ln = Line([-6, -.7, 0], [6, -.7, 0], color=G, stroke_width=3); la = T("daily cash demand", 34, G).move_to([0, -3.2, 0])
        self.at(.4); self.play(Create(ln), FadeIn(la), run_time=1.0)
        xs = [-.7, 1.2, 1.9]; av = .8; d = VGroup(*[Dot(X(v), radius=.17, color=BL) for v in xs]); nm = T("three branches", 36, BL).move_to([0, 3.1, 0])
        self.on("It visits three"); self.play(LaggedStart(*[FadeIn(q, shift=DOWN * 1.2) for q in d], lag_ratio=.3), FadeIn(nm), run_time=1.0)
        tm = DashedLine(X(0) + DOWN * .9, X(0) + UP * 1.6, color=W, stroke_width=4); tl = T("true mean", 34).move_to(X(0) + UP * 2.0); q = T("?", 64, W).move_to(X(0) + UP * 2.05)
        self.on("The true mean"); self.play(Create(tm), FadeIn(tl), run_time=.6)
        self.on("unknown"); self.play(FadeOut(tl), tm.animate.set_stroke(opacity=.3), FadeIn(q), run_time=.6)
        am = Line(X(av) + DOWN * .5, X(av) + UP * 1.1, color=Y, stroke_width=6); al = T("average", 36, Y).move_to(X(av) + UP * 1.45)
        self.on("the average of", -.4); self.play(Create(am), FadeIn(al), run_time=.6)
        ar = VGroup(*[Arrow(X(av) + DOWN * (.55 + .4 * i), X(v) * [1, 0, 0] + DOWN * (.7 + .55 + .4 * i), buff=0, color=Y, stroke_width=5, max_tip_length_to_length_ratio=.15) for i, v in enumerate(xs)])
        for a, i in zip(ar, range(3)): a.put_start_and_end_on(X(av) + DOWN * (.55 + .42 * i), [X(xs[i])[0], -.7 - .55 - .42 * i, 0])
        self.play(LaggedStart(*[GrowArrow(a) for a in ar], lag_ratio=.4), run_time=1.3)
        self.on("What does"); self.play(Indicate(q, color=R, scale_factor=1.5), Indicate(al, color=W), run_time=1.0)
        self.end(); self.clear_all()

    # ---- 1
    def c1(self):
        self.scene3(-32, 70); ax = always_redraw(self.axes3)
        lb = VGroup(*[T(s, 30, G) for s in ("first", "second", "third")])
        off = [np.array([3.9, 0, -.45]), np.array([0, 3.9, -.35]), np.array([.0, .0, 3.75])]
        for m, o in zip(lb, off): m.move_to(self.P(o)); m.add_updater(lambda m, o=o: m.move_to(self.P(o)))
        self.add_fixed_orientation_mobjects(*lb); self.remove(*lb)
        self.on("three axes", -.5); self.play(Create(self.axes3()), FadeIn(lb), run_time=1.0); self.clear(); self.add(ax, lb)
        cum = [np.zeros(3), ONE * [1, 0, 0], ONE * [1, 1, 0], ONE]
        self.on("as errors"); st = VGroup()
        for i in range(3):
            l = self.ln(cum[i], cum[i + 1], Y, 6); st.add(l); self.play(Create(l), run_time=.6)
        self.on("One sample", -.1); p = always_redraw(lambda: self.cloud(ONE[None], Y, .13, 1)); self.play(FadeIn(p), run_time=.4); self.play(FadeOut(st), run_time=.5)
        n = ValueTracker(1); cl = always_redraw(lambda: self.cloud(Z[:max(1, int(n.get_value()))]))
        self.begin_ambient_camera_rotation(rate=.05)
        self.on("Many samples"); self.add(cl); self.bring_to_front(p); self.play(n.animate.set_value(300), run_time=2.0)
        a = ValueTracker(0); ring = always_redraw(lambda: Circle(radius=2.5 * self.S, color=W, stroke_width=3, stroke_opacity=a.get_value()).rotate(self.camera.get_phi(), RIGHT, about_point=ORIGIN).rotate(self.camera.get_theta() + PI / 2, OUT, about_point=ORIGIN).shift(self.P([0, 0, 0])))
        self.add(ring); self.on("the cloud is round", -.2); self.play(a.animate.set_value(.9), run_time=.7); self.play(a.animate.set_value(0), run_time=.5); self.remove(ring)
        self.end(); self.k = (ax, lb, p, cl)

    # ---- the panel on the right
    def panel(self):
        self.Q = lambda x, y: np.array([1.7 + .46 * x, -1.9 + 7.4 * y, 0])
        b = VGroup(Line(self.Q(0, 0), self.Q(10, 0), color=G, stroke_width=3), Line(self.Q(0, 0), self.Q(0, .52), color=G, stroke_width=3), *[T(str(v), 30, G).move_to(self.Q(v, 0) + DOWN * .32) for v in (0, 5, 10)])
        return self.fix(b), self.fix(T("squared distance", 32, G).move_to(self.Q(5, 0) + DOWN * .95))

    def cv(self, f, c, w=6): return self.fix(VMobject(color=c, stroke_width=w).set_points_as_corners([self.Q(x, f(x)) for x in np.linspace(0, 10, 160)]))
    def mark(self, x, c, h): return self.fix(DashedLine(self.Q(x, 0), self.Q(x, h), color=c, stroke_width=4)), self.fix(T(f"average {x}", 36, c))

    def c2(self):
        ax, lb, p, cl = self.k; r = always_redraw(lambda: self.ln(np.zeros(3), ONE, R, 7))
        self.play(self.sx.animate.set_value(-3.2), run_time=.8); self.on("squared distance", -.1); self.add(r); self.bring_to_front(p); self.play(FadeIn(r), run_time=.3)
        e = self.fix(M(r"Z_1^2+Z_2^2+Z_3^2", 46, R).move_to([4.0, 3.2, 0])); self.on("the sum of three"); self.play(FadeIn(e, shift=UP * .2), run_time=.7)
        b, bl = self.panel(); self.on("Over many samples", -.1); self.play(FadeIn(b), FadeIn(bl), run_time=.5)
        d = self.cv(c3d, BL); self.play(Create(d), run_time=1.0)
        m, ml = self.mark(3, BL, c3d(3)); ml.move_to(self.Q(3, 0) + [1.3, 2.3, 0]); self.on("averages three", .2); self.play(Create(m), FadeIn(ml), run_time=.6)
        n = self.fix(M(r"\chi^2,\ 3\ \text{degrees of freedom}", 42, BL).move_to([4.0, 2.35, 0])); self.on("chi square"); self.play(FadeIn(n), run_time=.6)
        self.on("with three degrees"); self.play(Indicate(n, color=W), run_time=.9)
        self.k2 = (e, b, bl, d, m, ml, n, r); self.end()

    def c3(self):
        ax, lb, p, cl = self.k; self.stop_ambient_camera_rotation(); r = self.k2[-1]; r.clear_updaters(); cl.clear_updaters(); th0 = self.camera.get_theta()
        self.play(*[FadeOut(m) for m in self.k2], self.sx.animate.set_value(0), FadeOut(cl), run_time=.8)
        c = always_redraw(lambda: self.cloud(np.zeros((1, 3)), W, .1, 1)); self.on("this centre", -.2); self.play(FadeIn(c, scale=2), run_time=.4); self.on("It subtracts", -.4); self.play(FadeOut(c), run_time=.4)
        s = self.fix(M(r"Y_1-\bar Y,\ \ Y_2-\bar Y,\ \ Y_3-\bar Y", 44).move_to([-3.9, 3.35, 0])); self.play(FadeIn(s), run_time=.6)
        y = always_redraw(self.yl); eq = self.fix(T("all three equal", 34, Y).move_to([4.6, 2.1, 0]))
        l = ValueTracker(0); gh = always_redraw(lambda: self.cloud(ONE[None], Y, .11, .35)); mv = always_redraw(lambda: self.cloud(proj(ONE[None], l.get_value()), Y, .13, 1)); path = always_redraw(lambda: self.ln(ONE, proj(ONE[None], l.get_value() + 1e-3)[0], R, 6))
        self.move_camera(theta=-22 * DEGREES, run_time=1.2)
        self.on("the point slides"); self.remove(p); self.add(gh, path, mv); self.play(l.animate.set_value(.35), run_time=1.0)
        self.on("one line", -.1); y0 = self.yl(); self.play(Create(y0), run_time=.9); self.remove(y0); self.add(y); self.bring_to_front(mv)
        self.on("the three numbers are equal", -.3); self.play(FadeIn(eq), run_time=.6)
        dc = always_redraw(self.disc); self.on("until the deviations", -.3); self.play(FadeIn(dc), run_time=.6); self.bring_to_front(path, mv); self.play(l.animate.set_value(1), run_time=1.5)
        self.end(); self.k3 = (ax, lb, y, dc, mv, gh, path, s, eq)

    def c4(self):
        ax, lb, y, dc, mv, gh, path, s, eq = self.k3; l = ValueTracker(0)
        cl = always_redraw(lambda: self.cloud(proj(Z, l.get_value()))); self.play(FadeIn(cl), *[FadeOut(m) for m in (s, eq, gh, path, mv, dc)], run_time=.7)
        self.on("The round cloud", -.1); self.play(l.animate.set_value(1), run_time=1.7)
        self.on("Look from", -.1); self.move_camera(theta=-59.9 * DEGREES, run_time=1.7)
        t = self.fix(T("one dimension gone", 38, R).move_to([4.2, 3.2, 0])); self.on("one whole dimension"); self.play(FadeIn(t), run_time=.6)
        self.end(); self.k4 = (ax, lb, y, cl, t)

    def c5(self):
        ax, lb, y, cl, t = self.k4; self.play(FadeOut(t), FadeOut(lb), run_time=.3)
        self.move_camera(theta=-8 * DEGREES, phi=62 * DEGREES, added_anims=[self.sx.animate.set_value(-3.2)], run_time=1.1)
        dk = always_redraw(lambda: self.disc(.14)); self.play(FadeIn(dk), run_time=.3); self.bring_to_front(cl)
        b, bl = self.panel(); d3 = self.cv(c3d, G, 4); d2 = self.cv(c2d, R); self.play(FadeIn(b), FadeIn(bl), FadeIn(d3), Create(d2), run_time=.8)
        m, ml = self.mark(2, R, c2d(2)); ml.move_to(self.Q(2, 0) + [1.9, 2.0, 0]); self.on("averages two", .1); self.play(Create(m), FadeIn(ml), run_time=.5)
        n = self.fix(M(r"\chi^2,\ 2\ \text{degrees of freedom}", 42, R).move_to([4.1, 2.9, 0])); self.on("So two degrees"); self.play(FadeIn(n), run_time=.6)
        v = self.fix(M(r"S^2=\frac{1}{n-1}\sum (Y_i-\bar Y)^2", 46).move_to([4.0, 2.7, 0]))
        self.on("we divide by n", -.4); self.play(FadeOut(n), run_time=.3); self.play(FadeIn(v), run_time=.5)
        h = 3.0; tr = self.fix(Rectangle(width=1.3, height=h, stroke_color=W, stroke_width=3).move_to([4.0, -2.2 + h / 2, 0])); tt = self.fix(T("true variance", 34).move_to([4.0, 1.15, 0]))
        w3 = self.fix(Rectangle(width=1.3, height=h * 2 / 3, fill_color=R, fill_opacity=.85, stroke_width=0).move_to([4.0, -2.2 + h / 3, 0])); tq = self.fix(M(r"\frac{2}{3}", 52, R).move_to([5.3, -1.2, 0])); by = self.fix(T("divided by three", 34, R).move_to([4.0, -2.65, 0]))
        self.on("Dividing by three", -.2); self.play(*[FadeOut(q) for q in (b, bl, d3, d2, m, ml)], run_time=.4); self.play(FadeIn(tr), FadeIn(tt), FadeIn(by), run_time=.5)
        self.on("only two thirds", -.8); self.play(GrowFromEdge(w3, DOWN), run_time=1.0); self.play(FadeIn(tq, scale=1.3), run_time=.4)
        self.end(); self.k5 = (ax, y, cl, dk, v, tr, tt, w3, tq, by)

    def c6(self):
        ax, y, cl, *o = self.k5; self.play(*[FadeOut(m) for m in o], run_time=.3)
        self.move_camera(theta=-30 * DEGREES, phi=70 * DEGREES, added_anims=[self.sx.animate.set_value(-1.2), FadeOut(cl)], run_time=.8)
        dc = always_redraw(lambda: self.disc(.2)); a, g = ValueTracker(.6), ValueTracker(0); A, B = np.array([1, -1, 0]) / 2 ** .5, np.array([1, 1, -2]) / 6 ** .5
        rad = ValueTracker(1.5); E = lambda: rad.get_value() * (np.cos(g.get_value()) * A + np.sin(g.get_value()) * B)
        foot = always_redraw(lambda: self.cloud(E()[None], R, .13, 1)); top = always_redraw(lambda: self.cloud((E() + a.get_value() * D1)[None], BL, .15, 1)); on = always_redraw(lambda: self.cloud((a.get_value() * D1)[None], Y, .13, 1))
        c1 = always_redraw(lambda: self.ln(E(), E() + a.get_value() * D1, W, 3)); c2 = always_redraw(lambda: self.ln(a.get_value() * D1, E() + a.get_value() * D1, W, 3))
        self.play(FadeIn(dc), run_time=.3); self.add(c1, c2, foot, on, top)
        t1 = self.fix(T("mean", 42, Y).move_to([4.6, 1.6, 0])); t2 = self.fix(T("variance", 42, R).move_to([4.6, .8, 0])); t3 = self.fix(T("independent", 48).move_to([4.6, -.2, 0]))
        self.on("Movement along", .1); self.play(a.animate.set_value(2.6), run_time=1.0); self.play(FadeIn(t1), a.animate.set_value(1.2), run_time=.8)
        self.on("Spread in", 0); self.play(rad.animate.set_value(3.0), g.animate.set_value(1.6), run_time=1.0); self.play(FadeIn(t2), rad.animate.set_value(1.6), g.animate.set_value(3.4), run_time=.8)
        rc = always_redraw(lambda: self.cloud(Z, BL, .04, .45)); self.on("The cloud is round"); self.play(FadeIn(rc), run_time=.6)
        self.on("one tells us", -.1); self.play(a.animate.set_value(2.4), run_time=.8); self.play(g.animate.set_value(5.2), run_time=.8)
        self.on("They are independent", 0); self.play(FadeIn(t3, scale=1.2), run_time=.5)
        self.end(); self.k6 = (ax, y, dc, foot, top, on, c1, c2, t1, t2, t3, rc)

    def c7(self):
        ax, y, dc, foot, top, on, c1, c2, t1, t2, t3, rc = self.k6; [m.clear_updaters() for m in (foot, top, on, c1, c2)]
        self.play(*[FadeOut(m) for m in (foot, top, on, c1, c2, t1, t2, t3)], run_time=.4); self.begin_ambient_camera_rotation(rate=.06)
        w = ValueTracker(6); y.clear_updaters(); self.remove(y); y2 = always_redraw(lambda: self.yl(w.get_value())); self.add(y2)
        a = self.fix(T("one for the mean", 44, Y).move_to([4.2, 2.4, 0])); b = self.fix(T("two for the spread", 44, R).move_to([4.2, 1.5, 0]))
        self.on("One direction", -.1); self.play(w.animate.set_value(13), FadeIn(a), run_time=.8); self.play(w.animate.set_value(7), run_time=.5)
        o = ValueTracker(.2); dc.clear_updaters(); self.remove(dc); d2 = always_redraw(lambda: self.disc(o.get_value()).set_fill(R)); self.add(d2); rc.clear_updaters(); self.play(FadeOut(rc), run_time=.2)
        self.on("Two are left", 0); self.play(o.animate.set_value(.55), FadeIn(b), run_time=.8); self.end()
