from h23 import *
SX, SZ, DY = 9.0, 3.5 / 204, 1.0
HA, HN, C0, C1 = 150, 204, 201, 171
def sh(c, k): return interpolate_color(ManimColor(c), ManimColor(BLACK), k)
def box(x0, x1, h, c, y=0., z=0., op=1.):
    a, b = (x0 - .5) * SX + .03, (x1 - .5) * SX - .03; b = max(b, a + .02); y0, y1 = y - DY / 2, y + DY / 2; z0, z1 = z * SZ, (z + h) * SZ
    f = lambda col, *p: Polygon(*[np.array(q, float) for q in p], fill_color=col, fill_opacity=op, stroke_color=BG, stroke_width=1.2)
    return VGroup(f(sh(c, .45), (b, y0, z0), (b, y1, z0), (b, y1, z1), (b, y0, z1)), f(sh(c, .2), (a, y0, z0), (b, y0, z0), (b, y0, z1), (a, y0, z1)), f(c, (a, y0, z1), (b, y0, z1), (b, y1, z1), (a, y1, z1)))
AC, NC, YB = "#5E8FA3", "#8A8A8A", 2.9
rng = np.random.default_rng(8)
class Film(H):
    def construct(self): self.flat(); self.run()

    def c0(self):
        y0, s = -2.6, .024; xs = (-5.2, -3.1); vs = (203.3, 160.5)
        base = Line([-6.4, y0, 0], [-1.9, y0, 0], color=G, stroke_width=3)
        b = [Rectangle(width=1.4, height=v * s, fill_color=c, fill_opacity=.92, stroke_width=0).move_to([x, y0, 0], aligned_edge=DOWN) for x, v, c in zip(xs, vs, (G, BL))]
        l = VGroup(*[T(t, 32).move_to([x, y0 - .4, 0]) for x, t in zip(xs, ("no monitor", "monitor"))]); cap = T("claims per year, manats", 32, G).move_to([-4.1, 3.2, 0]); n = [T(t, 38, c).next_to(k, UP, buff=.12) for t, k, c in zip(("203", "160"), b, (W, BL))]
        self.at(.1); self.play(Create(base), FadeIn(l), run_time=.8); self.play(GrowFromEdge(b[0], DOWN), FadeIn(cap), run_time=1.0); self.play(FadeIn(n[0]), run_time=.3)
        self.on('those who have', -.1); self.play(GrowFromEdge(b[1], DOWN), run_time=1.0); self.play(FadeIn(n[1]), run_time=.3)
        ga = DoubleArrow([xs[1] + .95, y0 + 160.5 * s, 0], [xs[1] + .95, y0 + 203.3 * s, 0], buff=0, color=Y, stroke_width=5, tip_length=.18); gt = T("43", 46, Y).next_to(ga, RIGHT, buff=.12); gl = DashedLine([xs[0] + .7, y0 + 203.3 * s, 0], [xs[1] + 1.2, y0 + 203.3 * s, 0], color=G, stroke_width=3)
        self.on('forty three', -.3); self.play(Create(gl), GrowFromCenter(ga), FadeIn(gt), run_time=.8)
        q = T("careful anyway?", 40, R).move_to([-3.95, 3.2, 0]); self.on('careful anyway', -.3); self.play(FadeOut(cap), run_time=.25); self.play(FadeIn(q), run_time=.4)
        g = np.array([[.7 + i * .28, 1.75 - j * .28, 0] for j in range(14) for i in range(20)]); pm = self.pc(g, BG, 14); self.add(pm); on = np.zeros(280, bool); on[rng.permutation(280)[:140]] = True
        self.on('so a random half', -.5); self.play(self.pcol(pm, np.tile(rgba(G), (280, 1)), rng.random(280)), run_time=.6); self.play(self.pcol(pm, np.where(on[:, None], rgba(Y), rgba(G)), rng.random(280)), run_time=.9)
        o = T("offered a discount", 40, Y).move_to([3.4, 2.5, 0]); self.on('offered a', -.1); self.play(FadeIn(o), run_time=.4)
        w = T("Whom does it change?", 42).move_to([3.4, -2.8, 0]); self.on('whom does'); self.play(FadeIn(w), run_time=.5)
        self.end(); self.wipe()

    # ---- blocks: state in trackers, redrawn back row first
    def view(self, th=-66, r=-.0052): self.cam(57, th, .87, (.3, .9, 2.0)); self.spin(r)
    def make(self, p=.30, h=(0, 0, 0), back=False, y=0., c=C0, og=1., cg=1.):
        V = ValueTracker; self.p, self.hA, self.hC, self.hN, self.y, self.c1, self.og, self.cg = V(p), V(h[0]), V(h[1]), V(h[2]), V(y), V(c), V(og), V(cg); self.back = back
        def dr():
            p = self.p.get_value(); a = .15; o, cg = self.og.get_value(), self.cg.get_value(); g = VGroup(); cc = interpolate_color(ManimColor(BG), ManimColor(Y), cg); cr = interpolate_color(ManimColor(BG), ManimColor(Y), cg)
            A, N = [interpolate_color(ManimColor(BG), ManimColor(x), o) for x in (AC, NC)]
            y = self.y.get_value(); hb = (HA, self.c1.get_value(), HN) if self.back else [t.get_value() for t in (self.hA, self.hC, self.hN)]
            g.add(box(0, a, hb[0], A, y), box(a, a + p, hb[1], cr, y), box(a + p, 1, hb[2], N, y))
            g.add(box(0, a, self.hA.get_value(), A), box(a, a + p, self.hC.get_value(), cc), box(a + p, 1, self.hN.get_value(), N)); return g
        self.B = always_redraw(dr); return self.B
    def X(self, x): return (x - .5) * SX
    def names(self, sh=True):
        d = VGroup(*[VGroup(T(a, 34, c).move_to([self.X(x), -DY / 2 - .1, -.42]), T(b, 34, c).move_to([self.X(x), -DY / 2 - .1, -1.13])) for a, b, x, c in (("always", "15%", .05, AC), ("compliers", "30%", .325, Y), ("never", "55%", .725, W))])
        for x in d: self.face(*x)
        return d
    def frame(self): 
        a, b = self.X(.15), self.X(.45); z = C0 * SZ; y0, y1 = YB - DY / 2, YB + DY / 2; return VMobject(color=R, stroke_width=5).set_points_as_corners([[a, y0, z], [b, y0, z], [b, y1, z], [a, y1, z], [a, y0, z]])

    def c1(self):
        self.view(); t = .06; V = ValueTracker; w = [V(0), V(0), V(0)]
        strip = Rectangle(width=SX, height=DY, color=G, stroke_width=3); nm = self.names(); all_ = T("all drivers", 38).move_to([0, -1.1, 0]); self.face(all_)
        self.at(.05); self.play(Create(strip), FadeIn(all_), run_time=.6)
        bA, bC, bN = box(0, .15, 6, AC), box(.15, .45, 6, Y), box(.45, 1, 6, NC)
        self.on('fifteen percent', .5); self.play(FadeOut(all_), GrowFromEdge(bA, LEFT), run_time=.7); self.play(FadeIn(nm[0]), run_time=.5)
        self.on('fifty five'); self.play(FadeIn(bN), run_time=.7); self.play(FadeIn(nm[2]), run_time=.5)
        self.on('the other thirty'); self.play(FadeIn(bC), run_time=.7); self.on('because of', -.2); self.play(bC.animate.shift(OUT * .5), run_time=.5); self.play(bC.animate.shift(IN * .5), run_time=.5)
        self.on('the compliers', -.3); self.play(FadeIn(nm[1], scale=1.3), run_time=.6)
        self.k = dict(nm=nm, old=[strip, bA, bC, bN]); self.end()

    def tag(self, s, x, h, y=0., c=BLACK):
        t = T(s, 40, c).move_to([self.X(x), y - DY / 2, (h - 26) * SZ]); self.face(t); return t
    def c2(self):
        k = self.k; B = self.make(h=(6, 6, 6)); self.remove(*k['old']); self.add(B, k['nm'])
        s = T("claims per year, manats", 36, G).to_corner(UL, buff=.5); self.fix(s); self.on('its average'); self.play(FadeIn(s), run_time=.5)
        self.on('one hundred and fifty', -1.1); self.play(self.hA.animate.set_value(HA), run_time=1.2); a = self.tag("150", .075, HA); self.play(FadeIn(a), run_time=.3)
        self.on('two hundred and four', -.9); self.play(self.hN.animate.set_value(HN), run_time=1.2); n = self.tag("204", .725, HN); self.play(FadeIn(n), run_time=.3)
        self.on('without a monitor', -.5); self.play(self.hC.animate.set_value(C0), run_time=1.4); c = self.tag("201", .30, C0); self.play(FadeIn(c), run_time=.3)
        k.update(tg=[a, n, c], s=s); self.end()

    def c3(self):
        k = self.k; self.back = True; self.y.set_value(0); r1 = T("no offer", 36).move_to([self.X(1) + .95, 0, .35]); r2 = T("offer", 36, Y).move_to([self.X(1) + 1.45, YB, .35]); self.face(r1, r2)
        self.on('behind them', -.1); self.play(self.y.animate.set_value(YB), run_time=1.5); self.play(FadeIn(r1), FadeIn(r2), run_time=.4)
        bars = VGroup(*[Line([self.X(x), YB + DY / 2, h * SZ], [self.X(x), DY / 2, h * SZ], color=W, stroke_width=3) for x, h in ((.15, 150), (.45, 201))])
        self.on('the widths agree', -.4); self.play(Create(bars), run_time=.8); self.on('the first block'); self.play(FadeOut(bars), run_time=.3)
        eq = [T(str(h), 40, W).move_to([self.X(x), YB + DY / 2, h * SZ + .4]) for x, h in ((.03, 150), (.725, 204))]; self.face(*eq); self.play(FadeIn(eq[0], scale=1.6), run_time=.5); self.on('so does', -.1); self.play(FadeIn(eq[1], scale=1.6), run_time=.5)
        self.on('only one block'); fr = self.frame(); self.play(Create(fr), run_time=.7)
        self.on('the compliers fall', .15); self.play(self.c1.animate.set_value(C1), run_time=1.1); t = T("201", 34, R).move_to([self.X(.30), YB + .2, C0 * SZ + .62]); u = T("171", 32, BLACK).move_to([self.X(.30), YB - DY / 2, (C1 - 17) * SZ]); self.face(t, u); self.play(FadeIn(t), FadeIn(u), run_time=.4)
        k.update(fr=fr, rw=[r1, r2], x3=[*eq, t, u]); self.end()

    def c4(self):
        k = self.k; w, h, l = ValueTracker(.30), ValueTracker(30), ValueTracker(C1)
        x0 = lambda: .15 * (1 - (w.get_value() - .3) / .7)
        slab = always_redraw(lambda: box(x0(), x0() + w.get_value(), h.get_value(), R, YB, l.get_value()))
        self.play(*[FadeOut(m) for m in k['x3']], FadeOut(k['fr']), *[FadeOut(m) for m in k['tg']], FadeOut(k['s']), FadeIn(slab), run_time=.5)
        self.play(self.og.animate.set_value(.35), self.cg.animate.set_value(.5), run_time=.4)
        t30 = T("30", 36, BLACK).move_to([self.X(.3), YB - DY / 2, 229 * SZ]); self.face(t30); self.on('of thirty manats', -.6); self.play(l.animate.set_value(214), run_time=.6); self.play(FadeIn(t30), run_time=.3)
        e1 = VGroup(T("30", 46, R), T("\u00d7", 46), T("0.30", 46, Y), T("=", 46), T("9", 54, R)).arrange(RIGHT, buff=.22).move_to([4.2, 3.3, 0]); self.fix(*e1); self.on('for thirty percent'); self.play(*[FadeIn(m) for m in e1[:3]], run_time=.5)
        self.on('so the overall', -.2); self.play(FadeOut(t30), run_time=.2); self.play(w.animate.set_value(1), UpdateFromAlphaFunc(h, lambda m, a: m.set_value(9 / w.get_value())), run_time=1.8); t9 = T("9", 48, R).move_to([self.X(.5), YB + DY / 2, 223 * SZ + .42]); self.face(t9)
        self.on('only nine', -.1); self.play(FadeIn(t9), FadeIn(e1[3]), FadeIn(e1[4], scale=1.5), run_time=.5)
        e2 = VGroup(T("9", 46, R), T("/", 46), T("0.30", 46, Y), T("=", 46), T("30", 54, R)).arrange(RIGHT, buff=.22).move_to([4.2, 3.3, 0]); self.fix(*e2); self.on('divide nine', -.1); self.play(*[FadeOut(m) for m in e1], FadeOut(t9), run_time=.3); self.play(*[FadeIn(m) for m in e2[:3]], run_time=.5)
        self.on('zero point three', .1); self.play(w.animate.set_value(.3), UpdateFromAlphaFunc(h, lambda m, a: m.set_value(9 / w.get_value())), run_time=1.6); self.on('the thirty comes'); self.play(FadeIn(e2[3]), FadeIn(e2[4], scale=1.5), FadeIn(t30), run_time=.5)
        k['x4'] = [slab, t30, *e2]; self.end()

    def c5(self):
        k = self.k
        for m in k['x4']: m.clear_updaters()
        fr = self.frame(); self.play(*[FadeOut(m) for m in k['x4']], self.og.animate.set_value(.25), self.cg.animate.set_value(1), FadeIn(fr), run_time=.7)
        s = T("average effect on the compliers: \u221230", 42, Y).move_to([0, 3.4, 0]); self.fix(s); self.on('the average effect', -.1); self.play(FadeIn(s), run_time=.6)
        tx = T("no one does the opposite", 34, R).move_to([-4.0, -3.35, 0]); self.fix(tx)
        self.on('it holds if'); self.play(FadeIn(tx), run_time=.6)
        q = [T("?", 72, W).move_to([self.X(x), -DY / 2, 1.5]) for x in (.075, .725)]; self.face(*q); self.on('about the other'); self.play(*[FadeIn(m, scale=1.6) for m in q], run_time=.7)
        k['x5'] = [fr, s, tx, *q]; self.end()

    def c6(self):
        k = self.k; self.play(*[FadeOut(m) for m in k['x5']], *[FadeOut(m) for m in k['nm']], *[FadeOut(m) for m in k['rw']], self.og.animate.set_value(.7), run_time=.5); self.stop_ambient_camera_rotation()
        self.on('thin', -.5); self.play(self.p.animate.set_value(.03), run_time=1.6)
        t = T("compliers: 3%", 40, Y).move_to([-4.6, 3.35, 0]); self.fix(t); self.on('three drivers', -.1); self.play(FadeIn(t), run_time=.5)
        self.move_camera(frame_center=np.array([.3, .9, -.15]), zoom=.6, run_time=1.0)
        a = T("difference 0.9", 38, R).move_to([.2, 3.35, 0]); b = T("chance error 3", 38, W).move_to([4.6, 3.35, 0]); self.fix(a, b); self.on('less than one', -.3); self.play(FadeIn(a), run_time=.5); self.on('chance alone', -.1); self.play(FadeIn(b), run_time=.5)
        XX = lambda v: v / 300 * 6; y0 = -2.75; n = 4000; est = []
        while len(est) < 45:
            z = np.arange(n) % 2; u = rng.random(n); D = (u < .15) | ((u < .18) & (z == 1)); y = np.where(u < .15, 150, np.where(u < .18, np.where(D, 171, 201), 204)) + rng.normal(0, 100, n); e = (y[z == 1].mean() - y[z == 0].mean()) / (D[z == 1].mean() - D[z == 0].mean())
            if abs(e) < 300: est.append(e)
        ax = VGroup(Line([-6.2, y0, 0], [6.2, y0, 0], color=G, stroke_width=3), *[T(s, 30, G).move_to([XX(v), y0 - .35, 0]) for v, s in ((-200, "\u2212200"), (-100, "\u2212100"), (0, "0"), (100, "100"), (200, "200"))])
        tr = VGroup(Line([XX(-30), y0 - .1, 0], [XX(-30), y0 + 1.35, 0], color=Y, stroke_width=5), T("truth", 30, Y).move_to([XX(-30), y0 + 1.6, 0])); cp = T("simulated studies: 4,000 drivers, standard deviation 100", 28, G).move_to([0, y0 - .82, 0]); self.fix(*ax, *tr, cp)
        self.on('more than that', -.1); self.play(*[FadeIn(m) for m in ax], FadeIn(cp), FadeIn(tr[0]), FadeIn(tr[1]), run_time=.6)
        cnt = {}; ds = []
        for e in est: b0 = round(XX(e) / .3); j = cnt.get(b0, 0); cnt[b0] = j + 1; ds.append(Dot([b0 * .3, y0 + .16 + j * .27, 0], radius=.12, color=R))
        self.fix(*ds); self.on('repeat the study', -.2); self.play(LaggedStart(*[FadeIn(d, shift=DOWN * .8) for d in ds], lag_ratio=.09), run_time=2.9)
        self.end(); self.wipe()

    def c7(self):
        self.view(-70, -.012); B = self.make(h=(HA, C0, HN), back=True, y=YB, c=C1, og=.3); fr = self.frame(); self.play(FadeIn(B), FadeIn(fr), run_time=.6)
        a, b = self.X(.15), self.X(.45); y = -DY / 2 - .25; w = VGroup(Line([a, y, 0], [b, y, 0], color=W, stroke_width=6), Line([a, y - .15, 0], [a, y + .15, 0], color=W, stroke_width=6), Line([b, y - .15, 0], [b, y + .15, 0], color=W, stroke_width=6)); t1 = T("How many?", 46).move_to([(a + b) / 2, y - .1, -.75]); self.face(t1)
        self.on('how many', -.1); self.play(Create(w), FadeIn(t1), run_time=.8)
        t2 = T("Who?", 50, BLACK).move_to([(a + b) / 2, -DY / 2, 1.9]); self.face(t2); self.on('who are they', -.1); self.play(FadeIn(t2, scale=1.4), run_time=.6)
        s = T("It speaks only for the people it moves.", 46, Y).move_to([0, 3.4, 0]); self.fix(s); self.on('it speaks only'); self.play(FadeIn(s), self.og.animate.set_value(.12), run_time=.9)
        self.on('when they are few', -.1); self.play(FadeOut(w), FadeOut(t1), FadeOut(t2), FadeOut(fr), run_time=.3); self.play(self.p.animate.set_value(.05), run_time=1.3); self.play(self.cg.animate.set_value(.4), run_time=.8)
        self.end(); self.wait(1.0); self.wipe(.5)
