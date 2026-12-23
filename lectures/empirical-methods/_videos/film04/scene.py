from h23 import *
LX, LY, LZ = 4.6, 4.8, .33          # voucher, use, one point of growth
XM, YM = -.3, 1.18                   # the side wall and the back wall
def P(v, u, g): return np.array([(v - .5) * LX, (u - .5) * LY, g * LZ])
rng = np.random.default_rng(4)
class Film(H):
    def construct(self): self.flat(); self.run()

    def c0(self):
        y0 = -2.5; s = .4; xs = (-5.2, -2.9); vs = (3.84, 11.44)
        base = Line([-6.5, y0, 0], [-1.6, y0, 0], color=G, stroke_width=3)
        b = [Rectangle(width=1.5, height=v * s, fill_color=c, fill_opacity=.92, stroke_width=0).move_to([x, y0, 0], aligned_edge=DOWN) for x, v, c in zip(xs, vs, (G, BL))]
        l = VGroup(*[T(t, 32).move_to([x, y0 - .4, 0]) for x, t in zip(xs, ("without", "with"))]); cap = T("growth of the firm, %", 30, G).move_to([-4.05, 3.2, 0])
        sub = T("a consultant", 32, G).move_to([-4.05, y0 - .9, 0])
        n = [T(t, 38, c).next_to(k, UP, buff=.12) for t, k, c in zip(("3.8", "11.4"), b, (W, BL))]
        nd = lambda t, p, c: VGroup(RoundedRectangle(width=2.7, height=.95, corner_radius=.18, color=c, stroke_width=4), T(t, 36)).move_to(p)
        C, D = nd("consultant", [1.5, -1.6, 0], BL), nd("growth", [5.2, -1.6, 0], W); A = nd("ambition", [3.35, 1.4, 0], R); A[0].become(DashedVMobject(A[0], num_dashes=36))
        a1 = Arrow(C.get_right(), D.get_left(), buff=.08, color=W, stroke_width=5); q = T("?", 48, Y).next_to(a1, UP, buff=.05)
        a2 = Arrow(A.get_bottom() + LEFT * .4, C.get_top(), buff=.1, color=R, stroke_width=5); a3 = Arrow(A.get_bottom() + RIGHT * .4, D.get_top(), buff=.1, color=R, stroke_width=5)
        self.on('consultant'); self.play(FadeIn(C), run_time=.6); self.on('firms grow'); self.play(GrowArrow(a1), FadeIn(D), run_time=.7); self.play(FadeIn(q, scale=1.6), run_time=.4)
        self.on('files', -.6); self.play(Create(base), FadeIn(l), FadeIn(sub), FadeIn(cap), run_time=.8)
        self.on('firms with a consultant', -.2); self.play(GrowFromEdge(b[0], DOWN), GrowFromEdge(b[1], DOWN), run_time=1.3); self.play(FadeIn(n[0]), FadeIn(n[1]), run_time=.4)
        ga = DoubleArrow([xs[0], y0 + 3.84 * s + .62, 0], [xs[0], y0 + 11.44 * s, 0], buff=0, color=Y, stroke_width=5, tip_length=.2); gt = T("+7.6", 46, Y).next_to(ga, LEFT, buff=.12)
        gl = DashedLine([xs[0] - .3, y0 + 11.44 * s, 0], [xs[1] - .75, y0 + 11.44 * s, 0], color=G, stroke_width=3)
        self.on('seven point six', -.2); self.play(Create(gl), GrowFromCenter(ga), FadeIn(gt), run_time=.8)
        self.on('but ambitious'); self.play(FadeIn(A), run_time=.5); self.play(GrowArrow(a2), run_time=.6); self.play(GrowArrow(a3), run_time=.6)
        nc = T("no column in any table", 34, R).next_to(A, UP, buff=.25); self.on('no table'); self.play(FadeIn(nc), run_time=.5)
        self.on('how do we'); self.play(Indicate(A, color=R, scale_factor=1.12), Indicate(a2, color=Y), Indicate(a3, color=Y), run_time=1.2)
        self.end(); self.wipe()

    def c1(self):
        g = np.array([[(i - 29.5) * .19, .9 - (j - 9.5) * .19, 0] for j in range(20) for i in range(60)])
        amb = rng.random(1200) < 1 / 3; col = np.where(amb[:, None], rgba(R), rgba(G, .7)); pm = self.pc(g, BG, 9); self.add(pm)
        w = np.zeros(1200, bool); w[rng.permutation(1200)[:600]] = True
        tg = np.empty_like(g); gg = np.array([[(i - 14.5) * .19, .4 - (j - 9.5) * .19, 0] for j in range(20) for i in range(30)])
        tg[w] = gg[rng.permutation(600)] + [3.5, 0, 0]; tg[~w] = gg[rng.permutation(600)] - [3.5, 0, 0]
        k = T("ambitious", 36, R); o = T("other firms", 36, G); lg = VGroup(VGroup(Square(.24, fill_color=R, fill_opacity=1, stroke_width=0), k).arrange(RIGHT, buff=.2), VGroup(Square(.24, fill_color=G, fill_opacity=.7, stroke_width=0), o).arrange(RIGHT, buff=.2)).arrange(RIGHT, buff=.9).move_to([0, -3.3, 0])
        self.at(.1); self.play(self.pcol(pm, col, rng.random(1200)), FadeIn(lg), run_time=1.0)
        h = T("lottery", 50, Y).move_to([0, 3.35, 0]); self.on('held a lottery', -.1); self.play(FadeIn(h, scale=1.3), run_time=.5)
        self.on('half of its', -.1); self.play(self.pmove(pm, tg), run_time=1.8)
        a, b = T("voucher", 42, Y).move_to([3.5, 2.7, 0]), T("no voucher", 42).move_to([-3.5, 2.7, 0]); self.on('won a voucher', .1); self.play(FadeIn(a), FadeIn(b), run_time=.5)
        self.on('knows nothing'); dim = np.where(amb[:, None], rgba(R), rgba(G, .25)); self.play(self.pcol(pm, dim), run_time=.4)
        s = T("equally many on both sides, up to chance", 38).move_to([0, -2.35, 0]); self.play(FadeIn(s), run_time=.5)
        self.end(); self.wipe()

    # ---- the box
    TH = -52
    def view(self, th=None, r=.012): self.cam(66, th or self.TH, .88, (-.1, .1, 1.6)); self.spin(r)
    def walls(self):
        o = dict(stroke_color=G, stroke_width=2, fill_opacity=.07)
        q = lambda c, *p: Polygon(*[P(*x) for x in p], fill_color=c, **o)
        fl = q(BL, (XM, 0, 0), (1.15, 0, 0), (1.15, YM, 0), (XM, YM, 0)); bk = q(Y, (XM, YM, 0), (1.15, YM, 0), (1.15, YM, 12), (XM, YM, 12)); sd = q(R, (XM, 0, 0), (XM, YM, 0), (XM, YM, 12), (XM, 0, 12))
        lx = VGroup(T("no voucher", 32).move_to(P(0, 0, 0) + [-.1, -1.3, 0]), T("voucher", 32).move_to(P(1, 0, 0) + [0, -1.1, 0]))
        ly = VGroup(*[T(f"{int(100 * u)}%", 28, G).move_to(P(1.15, u, 0) + [.45, 0, 0]) for u in (0, .5, 1)], T("use", 36).move_to(P(1.15, .74, 0) + [1.0, 0, 0]))
        lz = VGroup(*[T(str(g), 28, G).move_to(P(XM, 0, g) + [-.15, -.3, 0]) for g in (0, 5, 10)], T("growth, %", 36).move_to(P(XM, 0, 12) + [-1.2, -.95, .15]))
        self.face(*lx, *ly, *lz); return fl, bk, sd, lx, ly, lz
    def geo(self):
        g = self.g1 = ValueTracker(8); a, b = lambda: P(0, .1, 5), lambda: P(1, .6, g.get_value())
        L = lambda f1, f2, c, w: always_redraw(lambda: Line(f1(), f2(), color=c, stroke_width=w))
        d0, d1 = Dot(a(), radius=.14, color=W), Dot(b(), radius=.14, color=W); d1.add_updater(lambda m: m.move_to(b())); self.face(d0, d1)
        ln = L(a, b, W, 7); fs = L(lambda: P(0, .1, 0), lambda: P(1, .6, 0), BL, 10); rf = L(lambda: P(0, YM, 5), lambda: P(1, YM, g.get_value()), Y, 10); sh = L(lambda: P(XM, .1, 5), lambda: P(XM, .6, g.get_value()), R, 10)
        ds = lambda p, q: DashedLine(p, q, color=G, stroke_width=2.5, dash_length=.1)
        pf = VGroup(ds(P(0, .1, 5), P(0, .1, 0)), ds(P(1, .6, 8), P(1, .6, 0))); pb = VGroup(ds(P(0, .1, 5), P(0, YM, 5)), ds(P(1, .6, 8), P(1, YM, 8))); ps = VGroup(ds(P(0, .1, 5), P(XM, .1, 5)), ds(P(1, .6, 8), P(XM, .6, 8)))
        return dict(d0=d0, d1=d1, ln=ln, fs=fs, rf=rf, sh=sh, pf=pf, pb=pb, ps=ps)

    def c2(self):
        self.view(); fl, bk, sd, lx, ly, lz = self.walls(); k = self.k = self.geo(); k.update(w=(fl, bk, sd), l=(lx, ly, lz))
        self.at(.1); self.play(Create(fl), Create(bk), Create(sd), run_time=1.5)
        self.on('the voucher'); self.play(FadeIn(lx), run_time=.5); self.on('the use of'); self.play(FadeIn(ly), run_time=.5); self.on('and growth'); self.play(FadeIn(lz), run_time=.5)
        self.on('here is the'); self.play(FadeIn(k['d0'], scale=3), run_time=.6); c0 = VGroup(DashedLine(P(0, .1, 5), P(0, .1, 0), color=G, stroke_width=2.5)); self.play(Create(c0), run_time=.6)
        self.on('here with one', -.1); self.play(FadeIn(k['d1'], scale=3), run_time=.6); c1 = DashedLine(P(1, .6, 8), P(1, .6, 0), color=G, stroke_width=2.5); self.play(Create(c1), run_time=.5)
        self.on('join them'); self.play(FadeIn(k['ln']), run_time=.8); self.bring_to_front(k['d0'], k['d1'])
        self.remove(c0, c1); k['pf'].add(); self.add(k['pf']); self.end()

    def c3(self):
        k = self.k; self.on('its shadow'); self.play(FadeIn(k['fs']), Indicate(k['w'][0], color=BL, scale_factor=1), run_time=1.0)
        a = chip("10%", 36, BL).move_to(P(0, .1, 0) + [-.1, .6, 0]); b = chip("60%", 36, BL).move_to(P(1, .6, 0) + [.15, .65, 0]); self.face(*a, *b)
        self.on('from ten', -.1); self.play(FadeIn(a), run_time=.4); self.on('to sixty', -.1); self.play(FadeIn(b), run_time=.4)
        ru = Line(P(0, .1, 0), P(1, .1, 0), color=BL, stroke_width=3); up = Line(P(1, .1, 0), P(1, .6, 0), color=BL, stroke_width=9); t = chip("0.5", 42, BL).move_to(P(1, .33, 0) + [-.6, 0, 0]); self.face(*t)
        self.on('moved half', -.4); self.play(Create(ru), run_time=.4); self.play(Create(up), FadeIn(t), run_time=.7)
        s = T("first stage: 0.5", 42, BL).to_corner(UR, buff=.45); self.fix(s); self.on('the first stage', -.3); self.play(FadeIn(s), run_time=.5)
        k['x3'] = [a, b, ru, up, t]; k['s3'] = s; self.end()

    def c4(self):
        k = self.k; self.play(*[FadeOut(m) for m in k['x3']], FadeOut(k['pf']), run_time=.4)
        self.on('back wall', -.3); self.play(Create(k['pb']), run_time=.6); self.play(FadeIn(k['rf']), run_time=.5)
        a = chip("5", 38, Y).move_to(P(0, YM, 5) + [-.35, 0, 0]); b = chip("8", 38, Y).move_to(P(1, YM, 8) + [.05, 0, .42]); self.face(*a, *b)
        self.on('from five', -.1); self.play(FadeIn(a), run_time=.4); self.on('to eight', -.1); self.play(FadeIn(b), run_time=.4)
        ru = Line(P(0, YM, 5), P(1, YM, 5), color=Y, stroke_width=3); up = Line(P(1, YM, 5), P(1, YM, 8), color=Y, stroke_width=9)
        s = T("the offer: 3.0", 42, Y).next_to(k['s3'], DOWN, buff=.2).to_edge(RIGHT, buff=.45); self.fix(s)
        self.on('that is the effect', -.2); self.play(Create(ru), Create(up), FadeIn(s), run_time=.9)
        ds = VGroup(*[Dot(radius=.15, color=Y if i < 5 else G) for i in range(10)]).arrange(RIGHT, buff=.13).move_to([-4.6, -2.75, 0]); t1, t2 = T("moved", 32, Y).next_to(ds[:5], DOWN, buff=.15), T("not moved", 32, G).next_to(ds[5:], DOWN, buff=.15)
        self.fix(*ds, t1, t2); self.on('is larger', -.3); self.play(*[FadeIn(d) for d in ds], run_time=.6); self.play(FadeIn(t1), run_time=.4); self.on('not moved'); self.play(FadeIn(t2), *[d.animate.set_opacity(.45) for d in ds[5:]], run_time=.6)
        k['x4'] = [a, b, ru, up, *ds, t1, t2]; k['s4'] = s; self.end()

    def c5(self):
        k = self.k; self.play(*[FadeOut(m) for m in k['x4']], FadeOut(k['pb']), FadeOut(k['l'][0]), FadeOut(k['l'][1]), FadeOut(k['l'][2][3]), FadeOut(k['s3']), FadeOut(k['s4']), run_time=.4); self.stop_ambient_camera_rotation()
        self.on('turn to', .3); self.move_camera(phi=80 * DEGREES, theta=-9 * DEGREES, frame_center=np.array([-.5, .3, 1.75]), zoom=1.15, run_time=2.0)
        yl = VGroup(*[T(f"{int(100 * u)}%", 30, G).move_to(P(XM, u, 0) + [0, 0, -.35]) for u in (.5, 1)], T("use of a consultant", 34).move_to(P(XM, .55, 0) + [0, 0, -.8]), T("growth, %", 34).move_to(P(XM, 0, 7.5) + [0, -1.6, 0])); self.face(*yl)
        self.play(Create(k['ps']), FadeIn(yl), FadeOut(k['fs']), FadeOut(k['rf']), run_time=.6)
        self.play(FadeIn(k['sh']), run_time=.4); self.play(*[FadeOut(k[x]) for x in ('ps', 'ln', 'd0', 'd1')], run_time=.4)
        q = lambda u, g: P(XM, u, g)
        up, ru = Line(q(.6, 5), q(.6, 8), color=Y, stroke_width=8), Line(q(.1, 5), q(.6, 5), color=BL, stroke_width=8); tu, tr = T("3", 42, Y).move_to(q(.6, 6.5) + [0, .3, 0]), T("0.5", 42, BL).move_to(q(.35, 5) + [0, 0, -.32]); self.face(tu, tr)
        self.on('climbs three', -.1); self.play(Create(up), FadeIn(tu), run_time=.7); self.on('use rises', -.1); self.play(Create(ru), FadeIn(tr), run_time=.7)
        s = VGroup(T("3.0", 46, Y), T("/", 46), T("0.5", 46, BL), T("=", 46), T("6", 54, R)).arrange(RIGHT, buff=.22).to_corner(UL, buff=.5); self.fix(*s)
        self.on('three divided'); self.play(*[FadeIn(x) for x in s[:4]], run_time=.6)
        ex = Line(q(.6, 8), q(1.1, 11), color=R, stroke_width=10); r2 = Line(q(.6, 5), q(1.1, 5), color=BL, stroke_width=8); u2 = Line(q(1.1, 5), q(1.1, 11), color=Y, stroke_width=8); t1 = T("1", 42, BL).move_to(q(.6, 5) + [0, 0, -.32]); self.face(t1); t6 = T("6", 50, Y).move_to(q(1.1, 8) + [0, .35, 0]); self.face(t6)
        self.on('is six points', -.4); self.play(FadeOut(up), FadeOut(tu), FadeOut(tr), FadeIn(t1), Create(ex), Create(r2), run_time=.6); self.play(Create(u2), FadeIn(t6), FadeIn(s[4], scale=1.5), run_time=.7)
        k['x5'] = [ru, t1, ex, r2, u2, t6]; k['s5'] = s; k['yl'] = yl; self.end()

    def c6(self):
        k = self.k; q = lambda u, g: P(XM, u, g); self.play(*[FadeOut(m) for m in k['x5']], *[FadeOut(m) for m in k['s5']], FadeOut(k['sh']), run_time=.5)
        rl = Line(q(0, 4.4), q(1, 10.4), color=R, stroke_width=9); gl = DashedLine(q(0, 3.84), q(1, 11.44), color=W, stroke_width=7, dash_length=.16); tr = T("lottery: 6", 38, R).move_to(q(1, 10.4) + [0, 1.3, -.3]); tg = T("files: 7.6", 38, W).move_to(q(1, 11.44) + [0, 1.3, .22]); self.face(tr, tg)
        self.play(FadeIn(rl), FadeIn(tr), run_time=.4)
        self.on('draw the line'); self.play(Create(gl), run_time=1.3); self.on('seven point six', -.2); self.play(FadeIn(tg), run_time=.5)
        w = VGroup(Polygon(q(.35, 6.5), q(1, 10.4), q(1, 11.44), fill_color=Y, fill_opacity=.55, stroke_width=0), Polygon(q(.35, 6.5), q(0, 4.4), q(0, 3.84), fill_color=Y, fill_opacity=.55, stroke_width=0))
        self.on('it is steeper'); self.play(FadeIn(w), run_time=.8); t = T("ambition", 44, Y).to_corner(UL, buff=.6); self.fix(t); self.on('with ambition', -.3); self.play(FadeIn(t), run_time=.5); self.play(Indicate(w, color=Y, scale_factor=1.05), run_time=.8)
        self.end(); self.wipe()

    def full(self):
        self.view(-58, .02); fl, bk, sd, lx, ly, lz = self.walls(); k = self.geo(); g = [fl, bk, sd, lx, ly, lz, k['fs'], k['rf'], k['sh'], k['ln'], k['d0'], k['d1']]; return k, g
    def eq(self, a, c, y=3.25):
        s = VGroup(T(a, 48, Y), T("/", 48), T("0.5", 48, BL), T("=", 48), T(c, 56, R)).arrange(RIGHT, buff=.22).to_corner(UR, buff=.5); self.fix(*s); return s
    def c7(self):
        k, g = self.full(); self.play(*[FadeIn(m) for m in g], run_time=.7); s = self.eq("3.0", "6")
        self.on('one condition', -.3); self.play(*[FadeIn(m) for m in s], run_time=.5)
        n = VGroup(*[T(a, 30, c).move_to([x, 0, 0]) for a, x, c in (("voucher", -5.95, W), ("consultant", -3.8, BL), ("growth", -1.85, W))])
        for x in n: x.shift(UP * (3.0 - x[-1].get_bottom()[1])); ar = VGroup(*[Arrow([n[i].get_right()[0], 3.12, 0], [n[i + 1].get_left()[0], 3.12, 0], buff=.1, stroke_width=4, color=W) for i in (0, 1)]); self.fix(*n, *ar)
        self.on('the voucher may'); self.play(*[FadeIn(m) for m in n], run_time=.4); self.on('only through', -.1); self.play(*[GrowArrow(m) for m in ar], run_time=.9)
        by = CurvedArrow(n[0].get_top() + UP * .08, n[2].get_top() + UP * .08, angle=-.32, color=R, stroke_width=5); self.fix(by); self.on('in another way', -.3); self.play(Create(by), run_time=.8)
        ch = Line(P(1, YM, 8), P(1, YM, 8.5), color=R, stroke_width=18)
        self.on('the shadow on', -.1); self.play(self.g1.animate.set_value(8.5), run_time=1.5); self.play(FadeIn(ch), run_time=.3); s2 = self.eq("3.5", "7")
        self.on('twice as fast', -.6); self.play(*[FadeOut(m) for m in s], run_time=.25); self.play(*[FadeIn(m) for m in s2], run_time=.5); self.play(Indicate(s2[4], color=R, scale_factor=1.3), run_time=.7)
        t = T("no test in the data", 36, R).move_to([-4.7, -3.3, 0]); self.fix(t); self.on('no table can'); self.play(FadeIn(t), run_time=.5)
        self.end(); self.wipe()

    def c8(self):
        k, g = self.full(); self.play(*[FadeIn(m) for m in g], run_time=.6)
        self.on('knows nothing', -.6); self.play(k['d0'].animate.scale(1.6), run_time=.5); self.play(k['d0'].animate.scale(1 / 1.6), run_time=.4)
        s = self.eq("3.0", "6"); e = VGroup(T("effect on growth", 34, Y), T("effect on the treatment", 34, BL))
        e.arrange(DOWN, buff=.3).move_to([-4.2, -3.0, 0]); hl = Line(e.get_left(), e.get_right(), color=W, stroke_width=3); self.fix(*e, hl)
        fr = lambda i, c: g[i].animate.set_fill(c, .28)
        self.on('did to growth', -.3); self.play(FadeIn(e[0]), FadeIn(s[0]), fr(1, Y), run_time=.7)
        self.on('divide by', -.1); self.play(FadeIn(hl), FadeIn(e[1]), FadeIn(s[1]), FadeIn(s[2]), fr(0, BL), run_time=.7)
        self.on('the treatment', .1); self.play(FadeIn(s[3]), FadeIn(s[4], scale=1.5), fr(2, R), run_time=.7)
        self.end(); self.wait(1.2); self.wipe(.5)
