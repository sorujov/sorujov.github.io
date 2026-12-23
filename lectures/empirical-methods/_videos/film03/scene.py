from h23 import *
import csv
B0, B1, B2 = 3.6478985, -0.1324114, -0.2447168
sc = lambda a, e: 1 / (1 + np.exp(-(B0 + B1 * a + B2 * e)))
LX, LY, LZ = 6.4, 5.4, 3.5
def P(a, e, z): return np.array([((a - 17) / 38 - .5) * LX, (e / 30 - .5) * LY, z * LZ])
D = list(csv.DictReader(open('/home/claude/w/lectures/empirical-methods/03-matching-propensity-score/data/lalonde.csv')))
key = lambda r, v: tuple(round(float(r[c]) / (1000 if c == 're75' else 1)) for c in v)
TR = [r for r in D if r['group'] == 'trained']; SV = [r for r in D if r['group'] == 'survey comparison']
V6 = ['black', 'hisp', 'married', 'nodegree', 'educ', 'age']
def twin(v): s = {key(r, v) for r in SV}; return np.array([key(r, v) in s for r in TR])
T1, T6, T7 = twin(['age']), twin(V6), twin(V6 + ['re75'])
print('TWINS', T1.mean(), T6.mean(), T7.mean())
ins = lambda r: float(r['age']) <= 55 and float(r['re75']) <= 30000
xy = lambda L: np.array([[float(r['age']), float(r['re75']) / 1000] for r in L])
rng = np.random.default_rng(11)
_o = np.argsort(T1 * 1 + T6 * 1 + T7 * 1, kind='stable'); TR = [TR[i] for i in _o]; T1, T6, T7 = T1[_o], T6[_o], T7[_o]
inT = np.array([ins(r) for r in TR]); A = xy([r for r in TR if ins(r)]); A = A + np.c_[rng.uniform(-.35, .35, len(A)), np.zeros(len(A))]
S0 = [r for r in SV if ins(r)]; C = xy([S0[i] for i in rng.permutation(len(S0))[:320]]); C = C + np.c_[rng.uniform(-.35, .35, 320), np.zeros(320)]
PA = lambda h: np.array([P(a, e, h * sc(a, e)) for a, e in A]); PC = lambda h: np.array([P(a, e, h * sc(a, e)) for a, e in C])
SZ = 9
def hill(h=1., op=.78): return Surface(lambda u, v: P(u, v, h * sc(u, v) - .01), u_range=[17, 55], v_range=[0, 30], resolution=(18, 18), fill_opacity=op, checkerboard_colors=[DB, "#24606F"], stroke_width=.4, stroke_color=G)

class Film(H):
    def construct(self): self.flat(); self.run()

    def c0(self):
        g = np.array([[-5.9 + i * .2, 1.3 - j * .2, 0] for j in range(17) for i in range(18)][:297])
        a = self.pc(g, BG, 9); u = np.c_[rng.uniform(.6, 6.4, 900), rng.uniform(-2.2, 1.5, 900), np.zeros(900)]
        c = self.pc(u, BG, 7); self.add(c, a)
        la = T("trained", 40, BL).move_to([-4.2, 2.0, 0]); lc = T("not trained", 40, G).move_to([3.5, 2.0, 0])
        q = T("Did it raise their earnings?", 44).move_to([0, 3.2, 0])
        self.at(.1); self.play(self.pcol(a, np.tile(rgba(BL), (297, 1)), np.linspace(0, 1, 297)), FadeIn(la), run_time=1.8)
        self.on('did it raise'); self.play(Write(q), run_time=1)
        self.on('nobody held'); self.play(self.pcol(c, np.tile(rgba(G), (900, 1)), rng.random(900)), FadeIn(lc), FadeOut(q), run_time=1.2)
        self.on('for each trained'); s = g[8 * 18 + 16]; d = Dot(s, radius=.16, color=Y)
        self.play(FadeIn(d, scale=2.5), run_time=.5)
        cand = [u[i] for i in np.argsort(np.abs(u[:, 1] - np.linspace(-1.8, 1.2, 900)) + np.abs(u[:, 0] - 3.4))[:200:45]] + [u[np.argmin(np.hypot(u[:, 0] - 4.4, u[:, 1] + .3))]]
        ln = Line(s, cand[0], color=Y, stroke_width=4); self.play(Create(ln), run_time=.4)
        for p in cand[1:]: self.play(ln.animate.put_start_and_end_on(s, p), run_time=.42)
        self.play(FadeIn(Dot(cand[-1], radius=.16, color=Y), scale=2.5), run_time=.35)
        m = T("matching", 54, Y).move_to([0, -3.1, 0]); self.on('called matching'); self.play(FadeIn(m, scale=1.2), run_time=.5)
        self.end(); self.wipe()

    def stage(self):
        ed = VMobject(color=G, stroke_width=3).set_points_as_corners([P(17, 30, 0), P(55, 30, 0), P(55, 0, 0)])
        gr = VGroup(*[Line(P(a, 0, 0), P(a, 30, 0), color=G, stroke_width=1, stroke_opacity=.5) for a in (17, 20, 30, 40, 50)], *[Line(P(17, e, 0), P(55, e, 0), color=G, stroke_width=1, stroke_opacity=.5) for e in (0, 10, 20)])
        lab = VGroup(*[T(str(a), 30, G).move_to(P(a, 30, 0) + [.1, .4, 0]) for a in (20, 30, 40, 50)], *[T(s, 30, G).move_to(P(55, e, 0) + [.45, 0, 0]) for e, s in ((0, "$0"), (10, "$10k"), (20, "$20k"))])
        nm = VGroup(T("age", 36).move_to(P(35, 30, 0) + [0, 1.2, 0]), T("earnings", 36).move_to(P(55, 13, 0) + [1.55, 0, 0]))
        self.face(*lab, *nm); return VGroup(gr, ed, lab, nm)
    def view(self, th=36, r=.011, c=(0, 0, .95)): self.cam(60, th, .98, c); self.spin(r)

    def fall(self, m, col, **k):
        z = m.points.copy(); n = len(z); o = rng.random(n); full = np.tile(rgba(col), (n, 1))
        def u(x, a):
            w = np.clip((a * 1.5 - o * .5), 0, 1) ** 2; x.points = z + np.outer(1 - w, [0, 0, 2.5])
            x.rgbas = rgba(BG) + np.minimum(1, 3 * w)[:, None] * (full - rgba(BG))
        return UpdateFromAlphaFunc(m, u, rate_func=linear, **k)
    def c1(self):
        self.view(); st = self.stage(); a = self.pc(PA(0), BG, SZ); c = self.pc(PC(0), BG, SZ - 2)
        self.at(.1); self.play(FadeIn(st[0]), Create(st[1]), run_time=.8)
        self.on('by his age'); self.play(FadeIn(st[2][:4]), FadeIn(st[3][0]), run_time=.6)
        self.on('by his earnings'); self.play(FadeIn(st[2][4:]), FadeIn(st[3][1]), run_time=.6)
        self.on('the trained men', -.4); self.add(a); la = T("trained", 40, BL).to_corner(UL, buff=.5); lc = T("survey", 40, "#B5B5B5").next_to(la, DOWN, buff=.25, aligned_edge=LEFT); self.fix(la, lc)
        self.play(self.fall(a, BL, run_time=2.2), FadeIn(la, run_time=.5))
        self.on('men from a survey'); self.remove(a); self.add(c, a); self.play(self.fall(c, "#B5B5B5", run_time=2.4), FadeIn(lc, run_time=.5))
        self.k = dict(st=st, a=a, c=c, la=la, lc=lc); self.end()

    def c2(self):
        k = self.k; a = k['a']; full = a.rgbas.copy()
        t0 = T("men with an exact twin", 38, Y); L = VGroup(T("same age", 36), T("+ race, marriage, schooling", 36), T("+ earnings", 36))
        N = VGroup(*[T(s, 44, BL) for s in ("93%", "49%", "10%")])
        t0.to_corner(UR, buff=.45)
        for i, (l, n) in enumerate(zip(L, N)):
            n.move_to([6.1, 2.65 - .68 * i, 0]); l.next_to(n, LEFT, buff=.35)
        self.fix(t0, *L, *N)
        dim = lambda keep: np.where(keep[inT][:, None], full, .1 * full + .9 * rgba(BG))
        self.at(.2); self.play(FadeIn(t0), run_time=.5)
        self.play(FadeIn(L[0]), FadeIn(N[0]), self.pcol(a, dim(T1)), run_time=.8)
        self.on('but add race'); self.play(FadeIn(L[1]), run_time=.5)
        self.on('half of the'); self.play(self.pcol(a, dim(T6), rng.random(len(A))), FadeIn(N[1]), run_time=1.6)
        self.on('add earnings', n=1); self.play(FadeIn(L[2]), run_time=.5)
        self.on('nine out of ten', -.3); self.play(self.pcol(a, dim(T7), rng.random(len(A))), FadeIn(N[2]), run_time=1.6)
        k['t'] = [t0, *L, *N]; k['full'] = full; self.end()

    def c3(self):
        k = self.k; a, c = k['a'], k['c']
        self.play(*[FadeOut(m) for m in k['t']], self.pcol(a, k['full']), run_time=.6)
        q = VGroup(T("How likely was he", 40, Y), T("to be trained?", 40, Y)).arrange(DOWN, buff=.15).to_corner(UR, buff=.45); self.fix(*q)
        self.on('ask of every man'); self.play(FadeIn(q[0]), FadeIn(q[1]), run_time=.6)
        za = Line(P(55, 0, 0), P(55, 0, .8), color=G, stroke_width=3); zl = VGroup(*[T(s, 30, G).move_to(P(55, 0, v) + [.15, -.45, 0]) for v, s in ((.4, "0.4"), (.8, "0.8"))]); self.face(*zl)
        self.on('how likely'); self.play(Create(za), FadeIn(zl), run_time=.8)
        self.on('raise the floor', -.3); f = hill(.001); self.add(f); self.bring_to_front(c, a)
        self.play(Transform(f, hill()), self.pmove(a, PA(1)), self.pmove(c, PC(1)), run_time=2.2)
        s = T("propensity score", 44, Y).to_corner(UR, buff=.45); self.fix(s)
        self.on('propensity score', -.5); self.play(FadeOut(q[0]), FadeOut(q[1]), run_time=.3); self.play(FadeIn(s), run_time=.5)
        k.update(f=f, za=za, zl=zl, s=s); self.end()

    def c4(self):
        k = self.k; h = .4; eh = lambda a: (np.log(h / (1 - h)) - B0 - B1 * a) / B2
        z = ValueTracker(.85)
        pl = always_redraw(lambda: Polygon(*[P(x, y, z.get_value()) for x, y in ((17, 0), (55, 0), (55, 30), (17, 30))], fill_color=Y, fill_opacity=.13, stroke_color=Y, stroke_width=2))
        self.on('cut the surface'); self.play(FadeIn(pl), run_time=.4); self.play(z.animate.set_value(h), run_time=1.2)
        ln = Line(P(17, eh(17), h), P(30.6119, 0, h), color=Y, stroke_width=9)
        self.on('along this'); self.play(Create(ln), run_time=.9); self.play(FadeOut(pl), run_time=.5)
        t = ValueTracker(18); d = Dot(radius=.17, color=R); d.add_updater(lambda m: m.move_to(P(t.get_value(), max(0, eh(t.get_value())), h))); d.update(); self.face(d)
        th = self.camera.get_theta() + .05; rr = np.array([-np.sin(th), np.cos(th), 0])
        c1 = chip("18 years, $6,800", 34).move_to(P(18, eh(18), h) + rr * 2.15 + np.array([0, 0, .1])); c2 = chip("31 years, $0", 34).move_to(P(30.6, 0, h) - rr * 1.75 + np.array([0, 0, .5])); self.face(*c1, *c2)
        self.on('one is eighteen'); self.play(FadeIn(d, scale=2), run_time=.4); self.on('almost seven', -.2); self.play(FadeIn(c1), run_time=.5)
        self.on('another is'); g = Dot(P(18, eh(18), h), radius=.13, color=R); self.face(g); self.add(g); self.play(t.animate.set_value(30.6119), run_time=1.4)
        self.on('earned nothing', -.2); self.play(FadeIn(c2), run_time=.5)
        self.on('both had'); hh = chip("both 0.4", 44, Y); hh.move_to([-4.6, -3.2, 0]); self.fix(hh); self.play(FadeIn(hh), Indicate(ln, color=W, scale_factor=1.05), run_time=1)
        k['x4'] = [ln, d, g, c1, c2, hh]; self.end()

    def c5(self):
        k = self.k; a, c = k['a'], k['c']; sa, scc = sc(A[:, 0], A[:, 1]), sc(C[:, 0], C[:, 1])
        for m in k['x4']: m.clear_updaters()
        dim = lambda m, w: np.where((np.abs(w - .4) < .06)[:, None], m.rgbas, .22 * m.rgbas + .78 * rgba(BG)); fa, fc = a.rgbas.copy(), c.rgbas.copy()
        self.play(*[FadeOut(m) for m in k['x4'][1:]], run_time=.4)
        self.on('at the same height'); self.play(self.pcol(a, dim(a, sa)), self.pcol(c, dim(c, scc)), run_time=.8)
        self.on('one number', -1.0); self.stop_ambient_camera_rotation(); th = self.camera.get_theta(); r = np.array([-np.sin(th), np.cos(th), 0])
        def pack(w, sgn):
            b = np.floor(w / .025).astype(int); cnt = {}; out = []
            for i in range(len(w)):
                j = cnt.get(b[i], 0); cnt[b[i]] = j + 1; out.append(r * (sgn * (.45 + j * .035) - 1.9) + np.array([0, 0, (b[i] + .5) * .025 * LZ]))
            return np.array(out)
        gone = [k['f'], k['st'], k['za'], k['zl'], k['x4'][0]]
        sax = Line(-1.9 * r, -1.9 * r + np.array([0, 0, .85 * LZ]), color=W, stroke_width=4)
        self.play(*[FadeOut(m) for m in gone], self.pcol(a, fa), self.pcol(c, fc), run_time=.6)
        self.play(self.pmove(a, pack(sa, -1)), self.pmove(c, pack(scc, 1)), Create(sax), run_time=1.7)
        lk = VGroup(*[Line(-r * 2.3 + [0, 0, v * LZ], -r * 1.5 + [0, 0, v * LZ], color=Y, stroke_width=6) for v in np.arange(.0375, .8, .05)])
        tx = T("compare men at equal heights", 44, Y).move_to([0, -2.6, 0]); self.fix(tx); self.on('we compare men'); self.play(LaggedStart(*[Create(l) for l in lk], lag_ratio=.12), FadeIn(tx), run_time=1.5)
        self.end(); self.wipe(); self.flat(); self.set_camera_orientation(frame_center=ORIGIN)

    def c6(self):
        X = lambda v: 4.7 + v / 17000 * 11; y = -.5
        ax = Line([X(-16800), y, 0], [X(2500), y, 0], color=G, stroke_width=3)
        tk = VGroup(*[VGroup(Line([X(v), y - .12, 0], [X(v), y + .12, 0], color=G, stroke_width=3), T(s, 32, G).move_to([X(v), y - .5, 0])) for v, s in ((-15000, "\u2212$15,000"), (-10000, "\u2212$10,000"), (-5000, "\u2212$5,000"), (0, "$0"))])
        cap = T("effect of training on yearly earnings", 32, G).move_to([X(-7500), y - 1.15, 0])
        self.at(.1); self.play(Create(ax), FadeIn(tk), FadeIn(cap), run_time=.8)
        lm = DashedLine([X(886), y, 0], [X(886), y + 2.3, 0], color=BL, stroke_width=6); ll = VGroup(T("lottery", 36, BL), T("+$886", 44, BL)).arrange(DOWN, buff=.12).next_to(lm, UP, buff=.12)
        self.on('a real lottery'); self.play(Create(lm), run_time=.7); self.on('plus almost', -.2); self.play(FadeIn(ll), run_time=.5)
        d = Dot([X(-15578), y, 0], radius=.2, color=R); s1 = VGroup(T("survey, no matching", 36), T("\u2212$15,578", 44, R)).arrange(DOWN, buff=.12).next_to(d, UP, buff=.35).align_to([-6.3, 0, 0], LEFT)
        self.on('the survey without'); self.play(FadeIn(d, scale=2.5), run_time=.5); self.on('minus fifteen', -.3); self.play(FadeIn(s1), run_time=.5)
        self.on('matching on the score'); gh = d.copy().set_opacity(.35); self.add(gh); self.play(d.animate.move_to([X(-1223), y, 0]), run_time=2.0, rate_func=smooth)
        s2 = VGroup(T("matching", 36), T("\u2212$1,223", 44, R)).arrange(DOWN, buff=.12).move_to([X(-1223) - 1.25, y + 1.0, 0])
        self.play(FadeIn(s2), run_time=.5)
        self.on('most of the bias'); ar = Arrow([X(-15578), y - 1.75, 0], [X(-1223), y - 1.75, 0], buff=0, color=W, stroke_width=6, max_tip_length_to_length_ratio=.04); self.play(GrowArrow(ar), run_time=1.0)
        self.on('the sign is'); z = Line([X(0), y - .3, 0], [X(0), y + .9, 0], color=Y, stroke_width=7); self.play(Create(z), run_time=.4); self.play(Flash(d.get_center(), color=R, flash_radius=.4), Indicate(s2[1], color=R), run_time=.9)
        self.end(); self.wipe()

    def c7(self):
        self.view(46, .02, (0, 0, 0)); th = 46 * DEGREES; r = np.array([-np.sin(th), np.cos(th), 0]); self.set_camera_orientation(zoom=.68, frame_center=np.array([0, 0, .1])); O = r * 5.0
        f = hill().shift(O); a = self.pc(PA(1) + O, BL, 6); c = self.pc(PC(1) + O, "#B5B5B5", 5); st = self.stage()[1].shift(O)
        rows = VGroup(*[T(s, 40) for s in ("age", "schooling", "race", "marriage", "earnings in 1975")])
        for i, x in enumerate(rows): x.shift(np.array([-5.2, 2.7 - .75 * i, 0]) - np.array([x.get_left()[0], x[0].get_bottom()[1], 0]))
        ck = VGroup(*[VMobject(color=GR, stroke_width=8).set_points_as_corners([[0, 0, 0], [.13, -.16, 0], [.4, .24, 0]]).move_to([-5.8, x[0].get_y(), 0]) for x in rows])
        self.fix(*rows, *ck)
        self.at(.05); self.play(FadeIn(f), FadeIn(st), *[FadeIn(x) for x in rows], run_time=.6); self.add(c, a)
        self.on('looked alike'); self.play(LaggedStart(*[Create(x) for x in ck], lag_ratio=.4), run_time=1.9)
        bx = DashedVMobject(Rectangle(width=4.6, height=.85, color=R, stroke_width=4), num_dashes=34).move_to([-3.7, -1.55, 0]); q = T("not recorded", 40, R).move_to(bx)
        self.fix(bx, q); self.on('only what was recorded', -.2); self.play(Create(bx), run_time=.8); self.play(FadeIn(q), run_time=.5)
        e1 = T("One number for all you measured,", 42).move_to([0, -2.75, 0]); e2 = T("silent about what you did not.", 42, R).move_to([0, -3.4, 0]); self.fix(e1, e2)
        self.on('one number can'); self.play(FadeIn(e1), run_time=.6)
        self.on('it is silent'); self.play(FadeIn(e2), run_time=.6); self.play(Indicate(q, color=R, scale_factor=1.15), run_time=.9)
        self.end(); self.wait(1.0); self.wipe(.5)
