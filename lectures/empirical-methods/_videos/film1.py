from manim import *
import numpy as np, json, hashlib, os, subprocess, csv

BG = "#111111"; W = "#ECECEC"; BL = "#58C4DD"; Y = "#F4D345"; R = "#FC6255"; G = "#7A7A7A"
config.background_color = BG
HERE = os.path.dirname(os.path.abspath(__file__))
NARR = json.load(open(HERE + "/narr.json"))
CSV = os.path.join(HERE, "..", "site", "01-selection-problem", "data", "lalonde.csv")
MINUS = "\u2212"


def mp3(i):
    return f"{HERE}/tts/{hashlib.md5(NARR[i].encode()).hexdigest()}.mp3"


def dur(i):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", mp3(i)]).decode().strip())


DUR = [dur(i) for i in range(len(NARR))]
ONLY = os.environ.get("CLIPS")
SEL = [int(x) for x in ONLY.split(",")] if ONLY else list(range(len(NARR)))


def T(s, z=36, c=W, w=None):
    m = Text(s, font_size=z, color=c, font="Latin Modern Roman")
    if w and m.width > w:
        m.scale_to_fit_width(w)
    return m


def load():
    rows = list(csv.DictReader(open(CSV)))
    out = {}
    for r in rows:
        out.setdefault(r["group"], []).append((float(r["age"]), float(r["re75"]), float(r["re78"])))
    return {k: np.array(v) for k, v in out.items()}


# bar chart geometry shared by clips 1, 3, 4
S = 3.8 / 21554; Y0 = -2.2; XS, XT, XC = -5.6, -3.0, -0.4; BW = 1.5
M_T, M_C, M_S = 5976, 5090, 21554


def ytop(v):
    return Y0 + v * S


def bar(x, v, c):
    r = Rectangle(width=BW, height=v * S, fill_color=c, fill_opacity=.92, stroke_width=0)
    return r.move_to([x, Y0, 0], aligned_edge=DOWN)


class Em1(ThreeDScene):
    def at(self, t):
        d = self.t0 + t - self.renderer.time
        if d > 1 / 60:
            self.wait(d)
        elif d < -0.08:
            print(f"LATE clip {self.ci} target {t:.2f} by {-d:.2f}s")

    def clear_all(self, rt=.4):
        ms = [m for m in self.mobjects if not isinstance(m, ValueTracker)]
        if ms:
            self.play(*[FadeOut(m) for m in ms], run_time=rt)
        self.clear()

    def construct(self):
        self.starts = {}
        for i in SEL:
            self.ci = i
            self.t0 = self.renderer.time
            self.starts[i] = self.t0
            self.add_sound(mp3(i))
            getattr(self, f"c{i}")()
        if not ONLY:
            json.dump(self.starts, open(HERE + "/starts.json", "w"))
        print("STARTS", self.starts, "END", self.renderer.time)

    # ---------------------------------------------------------------- 0
    def c0(self):
        title = T("National Supported Work, United States, 1970s", 40).move_to(UP * 3.3)
        yd = 1.0
        left = VGroup(*[Dot(radius=.16, color=G) for _ in range(10)]).arrange_in_grid(2, 5, buff=.2).move_to([-4.9, yd, 0])
        right = VGroup(*[Dot(radius=.16, color=BL) for _ in range(10)]).arrange_in_grid(2, 5, buff=.2).move_to([4.9, yd, 0])
        box = RoundedRectangle(width=3.9, height=1.9, corner_radius=.15, color=W, stroke_width=3).move_to([0, yd, 0])
        btxt = VGroup(T("a year of", 36), T("supervised work", 36)).arrange(DOWN, buff=.18).move_to(box)
        a1 = Arrow([-3.55, yd, 0], [-2.05, yd, 0], buff=0, color=G, stroke_width=5)
        a2 = Arrow([2.05, yd, 0], [3.55, yd, 0], buff=0, color=G, stroke_width=5)
        ll = T("could not find a job", 30, G).next_to(left, DOWN, buff=.35)
        q = T("Did it raise their earnings?", 54, Y).move_to(DOWN * 1.45)
        ul = Line(q.get_corner(DL) + DOWN * .15, q.get_corner(DR) + DOWN * .15, color=Y, stroke_width=4)
        cards = VGroup()
        for s in ("Answer 1: a survey", "Answer 2: a lottery"):
            t = T(s, 36)
            cards.add(VGroup(SurroundingRectangle(t, color=G, buff=.25, corner_radius=.1, stroke_width=3), t))
        cards.arrange(RIGHT, buff=1.0).move_to(DOWN * 3.05)
        self.at(.3); self.play(FadeIn(title), run_time=.6)
        self.at(1.0); self.play(LaggedStart(*[FadeIn(d, scale=.5) for d in left], lag_ratio=.08), run_time=1.1)
        self.at(2.6); self.play(GrowArrow(a1), Create(box), FadeIn(btxt), run_time=1.0)
        self.at(5.15); self.play(FadeIn(ll), run_time=.5)
        self.at(5.9); self.play(GrowArrow(a2), run_time=.5)
        self.play(LaggedStart(*[FadeIn(d, shift=RIGHT * .5) for d in right], lag_ratio=.06), run_time=.8)
        self.at(7.75); self.play(Write(q), run_time=1.1)
        self.at(9.85); self.play(Create(ul), run_time=.7)
        self.at(12.0); self.play(LaggedStart(*[FadeIn(c, shift=UP * .3) for c in cards], lag_ratio=.5), run_time=1.1)
        self.at(DUR[0] + .05); self.clear_all()

    # ---------------------------------------------------------------- chart pieces
    def chart(self):
        base = Line([-6.55, Y0, 0], [.75, Y0, 0], color=G, stroke_width=3)
        sub = T("average earnings in 1978", 28, G).move_to([-6.55, 2.72, 0], aligned_edge=LEFT)
        bs, bt = bar(XS, M_S, G), bar(XT, M_T, BL)
        both = T("survey men trained men", 30).move_to([0, Y0 - .42, 0])
        ns, nt = both[:9], both[9:].set_color(BL)
        ns.set_x(XS); nt.set_x(XT)
        vs = T("$21,554", 38).next_to(bs, UP, buff=.15)
        vt = T("$5,976", 38, BL).next_to(bt, UP, buff=.15)
        return base, sub, bs, bt, ns, nt, vs, vt

    # ---------------------------------------------------------------- 1
    def c1(self):
        head = T("Answer 1: compare with a national survey", 40).move_to(UP * 3.4)
        base, sub, bs, bt, ns, nt, vs, vt = self.chart()
        xa = .4
        g1 = DashedLine([XS + BW / 2, ytop(M_S), 0], [xa + .45, ytop(M_S), 0], color=G, stroke_width=2, dash_length=.1)
        g2 = DashedLine([XT + BW / 2, ytop(M_T), 0], [xa + .45, ytop(M_T), 0], color=G, stroke_width=2, dash_length=.1)
        arr = Arrow([xa, ytop(M_S), 0], [xa, ytop(M_T), 0], buff=0, color=R, stroke_width=7, max_tip_length_to_length_ratio=.09)
        gap = T(MINUS + "$15,578", 56, R).move_to([xa + .5, .35, 0], aligned_edge=LEFT)
        cap = VGroup(T("what training seems", 32), T("to have done", 32)).arrange(DOWN, buff=.14, aligned_edge=LEFT)
        cap.next_to(gap, DOWN, buff=.3, aligned_edge=LEFT)
        self.at(.2); self.play(FadeIn(head), run_time=.5)
        self.at(.8); self.play(Create(base), FadeIn(sub), FadeIn(nt), run_time=.8)
        self.at(2.4); self.play(FadeIn(ns), run_time=.6)
        self.at(4.5); self.play(GrowFromEdge(bt, DOWN), run_time=1.3)
        self.at(6.4); self.play(FadeIn(vt, shift=UP * .15), run_time=.5)
        self.at(8.8); self.play(GrowFromEdge(bs, DOWN), run_time=1.3)
        self.at(10.2); self.play(FadeIn(vs, shift=UP * .15), run_time=.5)
        self.at(11.6); self.play(Create(g1), Create(g2), run_time=.4)
        self.play(GrowArrow(arr), run_time=.7)
        self.at(12.9); self.play(FadeIn(gap, scale=1.15), run_time=.5)
        self.play(FadeIn(cap), run_time=.5)
        self.at(DUR[1] + .05); self.clear_all()

    # ---------------------------------------------------------------- 2
    def c2(self):
        rng = np.random.default_rng(7)
        head = T("Answer 2: use the lottery", 40).move_to(UP * 3.4)
        dots = VGroup(*[Dot(radius=.14, color=G) for _ in range(40)]).arrange_in_grid(5, 8, buff=.22).move_to(UP * .55)
        more = T("more applicants than places", 34, G).move_to(UP * 2.35)
        idx = rng.permutation(40); win, lose = idx[:16], idx[16:]
        gl = VGroup(*[Dot(radius=.14) for _ in range(16)]).arrange_in_grid(4, 4, buff=.22).move_to([-3.7, .55, 0])
        gr = VGroup(*[Dot(radius=.14) for _ in range(24)]).arrange_in_grid(4, 6, buff=.22).move_to([3.7, .55, 0])
        la = T("admitted: trained", 36, BL).move_to([-3.7, 2.2, 0])
        lb = T("not admitted", 36, Y).move_to([3.7, 2.2, 0])
        va = T("$5,976", 46, BL).move_to([-3.7, -1.2, 0])
        vb = T("$5,090", 46, Y).move_to([3.7, -1.2, 0])
        ea = T("earnings in 1978", 28, G).next_to(va, DOWN, buff=.15)
        eb = T("earnings in 1978", 28, G).next_to(vb, DOWN, buff=.15)
        vs = T("compare", 32, G).move_to([0, -1.2, 0])
        dar = DoubleArrow([-2.3, -1.2, 0], [2.3, -1.2, 0], buff=0, color=G, stroke_width=4, tip_length=.22)
        vsb = BackgroundRectangle(vs, color=BG, fill_opacity=1, buff=.15)
        res = VGroup(T("training raised earnings by", 38), T("+$886", 64, BL)).arrange(RIGHT, buff=.4, aligned_edge=DOWN).move_to(DOWN * 3.0)
        self.at(.2); self.play(FadeIn(head), run_time=.5)
        self.play(LaggedStart(*[FadeIn(d, scale=.5) for d in dots], lag_ratio=.02), run_time=1.1)
        self.at(2.75); self.play(FadeIn(more), run_time=.5)
        self.at(4.15)
        for _ in range(3):
            pick = rng.permutation(40)[:14]
            self.play(*[dots[k].animate.set_color(Y if j % 2 else BL) for j, k in enumerate(pick)], run_time=.16)
            self.play(*[dots[k].animate.set_color(G) for k in pick], run_time=.14)
        self.at(5.35)
        self.play(*[dots[k].animate.move_to(gl[j]).set_color(BL) for j, k in enumerate(win)],
                  *[dots[k].animate.move_to(gr[j]).set_color(Y) for j, k in enumerate(lose)],
                  FadeOut(more), run_time=1.1)
        self.play(FadeIn(la), FadeIn(lb), run_time=.5)
        self.at(7.2); self.play(FadeIn(va, shift=UP * .15), FadeIn(vb, shift=UP * .15), FadeIn(ea), FadeIn(eb), run_time=.6)
        self.play(GrowFromCenter(dar), FadeIn(vsb), FadeIn(vs), run_time=.6)
        self.at(9.1); self.play(FadeIn(res[0]), run_time=.6)
        self.at(10.0); self.play(FadeIn(res[1], scale=1.3), run_time=.5)
        self.at(DUR[2] + .05); self.clear_all()

    # ---------------------------------------------------------------- 3 (runs on into 4)
    def c3(self):
        h1 = T("survey:  " + MINUS + "$15,578", 44, R).move_to([-3.5, 3.4, 0])
        h2 = T("lottery:  +$886", 44, BL).move_to([3.5, 3.4, 0])
        ne = T("\u2260", 50, W).move_to([0.15, 3.4, 0])
        base, sub, bs, bt, ns, nt, vs, vt = self.chart()
        self.at(.2); self.play(FadeIn(h1), *[FadeIn(m) for m in (base, sub, bs, bt, ns, nt, vs, vt)], run_time=.7)
        self.at(1.0); self.play(FadeIn(h2), run_time=.5)
        self.at(2.1); self.play(FadeIn(ne, scale=1.5), run_time=.4)
        hv = ValueTracker(9000); ph = ValueTracker(0)
        ph.add_updater(lambda m, dt: m.increment_value(dt)); self.add(ph)
        hv.add_updater(lambda m: m.set_value(7500 + 4500 * np.sin(1.7 * ph.get_value() + .35)))
        self.add(hv)

        def dashed():
            r = Rectangle(width=BW, height=hv.get_value() * S).move_to([XC, Y0, 0], aligned_edge=DOWN)
            return DashedVMobject(r, num_dashes=26, dashed_ratio=.55).set_stroke(Y, 4)
        db = always_redraw(dashed)
        qm = T("?", 64, Y)
        qm.add_updater(lambda m: m.move_to([XC, ytop(hv.get_value()) + .5, 0]))
        nc = VGroup(T("trained men,", 30, Y), T("without training", 30, Y)).arrange(DOWN, buff=.12).move_to([XC, Y0 - .3, 0], aligned_edge=UP)
        self.at(3.63); self.play(FadeIn(db), FadeIn(qm), run_time=.7)
        self.at(6.46); self.play(FadeIn(nc), run_time=.6)
        self.at(DUR[3] + .4)
        self.k = dict(h1=h1, h2=h2, ne=ne, hv=hv, ph=ph, db=db, qm=qm, nc=nc)

    # ---------------------------------------------------------------- 4
    def c4(self):
        k = self.k; hv = k["hv"]
        hv.clear_updaters(); k["ph"].clear_updaters()
        self.at(.25); self.play(hv.animate.set_value(M_C), run_time=1.1)
        fill = bar(XC, M_C, Y)
        vc = T("$5,090", 38, Y).next_to(fill, UP, buff=.15)
        nn = VGroup(T("not admitted", 30, Y), T("(lottery)", 30, Y)).arrange(DOWN, buff=.12).move_to([XC, Y0 - .3, 0], aligned_edge=UP)
        k["qm"].clear_updaters()
        self.play(FadeIn(fill), FadeOut(k["nc"]), FadeIn(nn), run_time=.7)
        self.at(2.5); self.play(FadeOut(k["qm"], scale=.5), FadeIn(vc, scale=1.2), run_time=.5)
        self.remove(k["db"])
        xw, xr, xb, xg = 2.5, 3.2, 3.95, 4.6
        ys, yt, yc = ytop(M_S), ytop(M_T), ytop(M_C)
        gs = DashedLine([XS + BW / 2, ys, 0], [xg, ys, 0], color=G, stroke_width=2, dash_length=.1)
        gt = DashedLine([XT + BW / 2, yt, 0], [xg, yt, 0], color=BL, stroke_width=2, dash_length=.1)
        gc = DashedLine([XC + BW / 2, yc, 0], [xg, yc, 0], color=Y, stroke_width=2, dash_length=.1)
        aw = Arrow([xw, ys, 0], [xw, yt, 0], buff=0, color=W, stroke_width=6, max_tip_length_to_length_ratio=.08)
        lw = T(MINUS + "$15,578", 38).move_to([xw - .25, .55, 0], aligned_edge=RIGHT)
        ar = Arrow([xr, ys, 0], [xr, yc, 0], buff=0, color=R, stroke_width=8, max_tip_length_to_length_ratio=.08)
        lr = T(MINUS + "$16,464", 46, R).move_to([xr + .3, .55, 0], aligned_edge=LEFT)
        sb = T("selection bias", 40, R).next_to(lr, DOWN, buff=.22, aligned_edge=LEFT)
        tri = Polygon([xb - .2, yc, 0], [xb + .2, yc, 0], [xb, yt, 0], color=BL, fill_opacity=1, stroke_width=0)
        le = T("+$886", 46, BL).move_to([xb - .3, yc - .5, 0], aligned_edge=LEFT)
        ef = T("effect of training", 32, BL).next_to(le, DOWN, buff=.15, aligned_edge=LEFT)
        self.at(4.07); self.play(Create(gs), Create(gt), run_time=.5)
        self.play(GrowArrow(aw), run_time=.8)
        self.play(FadeIn(lw), run_time=.4)
        self.at(6.4); self.play(Create(gc), run_time=.5)
        self.at(7.69); self.play(GrowFromEdge(tri, DOWN), FadeIn(le, shift=UP * .1), run_time=.6)
        self.at(8.85); self.play(FadeIn(ef), run_time=.5)
        self.at(10.81); self.play(GrowArrow(ar), run_time=1.2)
        self.play(FadeIn(lr, scale=1.15), run_time=.5)
        self.at(14.1); self.play(FadeOut(k["h1"]), FadeOut(k["h2"]), FadeOut(k["ne"]), run_time=.4)
        eq = VGroup(T(MINUS + "15,578", 46), T("=", 46), T("+886", 46, BL), T("+", 46), T("(" + MINUS + "16,464)", 46, R)).arrange(RIGHT, buff=.35).move_to(UP * 3.4)
        self.at(14.76); self.play(FadeIn(sb, shift=RIGHT * .2), FadeIn(eq), run_time=.6)
        self.play(Indicate(sb, color=R, scale_factor=1.12), run_time=.9)
        self.at(DUR[4] + .05); self.clear_all()

    # ---------------------------------------------------------------- 5
    def fx(self, *ms):
        self.add_fixed_in_frame_mobjects(*ms); self.remove(*ms)

    def c5(self):
        d = load()
        ae = [16, 25, 35, 45, 56]; ee = [-1, 10000, 20000, 30000, 40000, 50000, 60000]
        cols = {"trained": BL, "experimental control": Y, "survey comparison": "#9A9A9A"}
        order = ["trained", "experimental control", "survey comparison"]
        UX, UY, UZ = 1.15, 1.05, 3.3 / .65
        O = np.array([-1.7, -2.75, -1.0])
        P = lambda x, y, z=0: O + np.array([x * UX, y * UY, z * UZ])
        self.set_camera_orientation(phi=63 * DEGREES, theta=-52 * DEGREES, zoom=.95)
        grid = VGroup(*[Line(P(i, 0), P(i, 6), color=G, stroke_width=1.5) for i in range(5)],
                      *[Line(P(0, j), P(4, j), color=G, stroke_width=1.5) for j in range(7)])
        zax = Line(P(0, 0, 0), P(0, 0, .65), color=G, stroke_width=3)
        zt = VGroup(*[Line(P(0, 0, s), P(0, -.12, s), color=G, stroke_width=3) for s in (.2, .4, .6)])
        labs = VGroup()
        for j, s in enumerate(["$0", "$20k", "$40k", "$60k"]):
            labs.add(T(s, 30, W).move_to(P(4.5, 2 * j)))
        for i, s in enumerate(["17\u201325", "26\u201335", "36\u201345", "46\u201355"]):
            labs.add(T(s, 30, W).move_to(P(i + .5, -.85)))
        labs.add(T("earnings in 1975", 32, W).move_to(P(6.3, 3.0)))
        labs.add(T("age", 32, W).move_to(P(2.2, -2.0)))
        for s in (.2, .4, .6):
            labs.add(T(f"{int(s * 100)}%", 30, W).move_to(P(-.25, -.6, s)))
        groups = {}
        for gi, g in enumerate(order):
            a = d[g]; n = len(a); vg = VGroup()
            H, _, _ = np.histogram2d(a[:, 0], np.minimum(a[:, 1], 59999), bins=[ae, ee])
            H = H / n
            for i in range(4):
                for j in range(6):
                    if H[i, j] < .004:
                        continue
                    h = H[i, j] * UZ
                    p = Prism(dimensions=[.8 * UX, .27 * UY, h], fill_color=cols[g], fill_opacity=.95,
                              stroke_width=.6, stroke_color=BG)
                    p.move_to(P(i + .5, j + .5 + (gi - 1) * .3) + OUT * h / 2)
                    vg.add(p)
            groups[g] = vg

        def rise(vg, rt):
            tg = [b.copy() for b in vg]
            for b in vg:
                b.stretch(.01, 2, about_edge=IN)
            self.add(vg)

            def upd(m, al):
                for b, t in zip(m, tg):
                    b.become(t).stretch(max(al, .01), 2, about_edge=IN)
            return UpdateFromAlphaFunc(vg, upd, run_time=rt)

        title = T("Who is being compared?", 40).to_corner(UL, buff=.4)
        zl = T("share of each group", 30, G).move_to([-3.2, 2.6, 0])
        leg = VGroup()
        for s, c in (("trained", BL), ("not admitted", Y), ("survey", "#9A9A9A")):
            leg.add(VGroup(Square(.32, fill_color=c, fill_opacity=1, stroke_width=0), T(s, 34, W if c == "#9A9A9A" else c)).arrange(RIGHT, buff=.25))
        leg.arrange(DOWN, buff=.3, aligned_edge=LEFT).to_corner(UR, buff=.45)
        self.fx(title, leg, zl)
        self.begin_ambient_camera_rotation(rate=.034)
        self.at(.15); self.play(FadeIn(title), Create(grid), run_time=1.0)
        self.add_fixed_orientation_mobjects(*labs); self.remove(*labs)
        self.at(1.9); self.play(FadeIn(labs), Create(zax), Create(zt), FadeIn(zl), run_time=.8)
        self.at(3.3); self.play(rise(groups["trained"], 1.3), FadeIn(leg[0]))
        self.at(5.7); self.play(rise(groups["experimental control"], 1.3), FadeIn(leg[1]))
        self.at(9.3); self.play(rise(groups["survey comparison"], 1.3), FadeIn(leg[2]))
        self.at(DUR[5] + .05)
        self.clear_all()
        self.stop_ambient_camera_rotation()
        self.set_camera_orientation(phi=0, theta=-90 * DEGREES, zoom=1)

    # ---------------------------------------------------------------- 6
    def c6(self):
        d = load(); rng = np.random.default_rng(3)
        s = rng.permutation(d["survey comparison"][:, 2]); t = d["trained"][:, 2]
        n = np.arange(1, len(s) + 1)
        cm = np.cumsum(s) / n
        cv = np.maximum(np.cumsum(s ** 2) / n - cm ** 2, 0) * n / np.maximum(n - 1, 1)
        est = t.mean() - cm
        se = np.sqrt(t.var(ddof=1) / len(t) + cv / n)
        N0, N1 = 25, len(s)
        X = lambda v: -6 + (v + 24000) / 28000 * 12
        head = T("Could a bigger survey help?", 40).move_to(UP * 3.4)
        ax = Line([X(-24000), 0, 0], [X(4000), 0, 0], color=G, stroke_width=3)
        ticks = VGroup(); tl = VGroup()
        for v, sname in ((-20000, MINUS + "20,000"), (-10000, MINUS + "10,000"), (0, "0")):
            ticks.add(Line([X(v), -.12, 0], [X(v), .12, 0], color=G, stroke_width=3))
            tl.add(T(sname, 28, G).move_to([X(v), -.5, 0]))
        axl = T("estimated effect of training (dollars)", 28, G).move_to([X(-24000), -1.05, 0], aligned_edge=LEFT)
        tr = Line([X(886), -.3, 0], [X(886), 1.35, 0], color=BL, stroke_width=5)
        trl = VGroup(T("experiment", 32, BL), T("+886", 42, BL)).arrange(DOWN, buff=.1).next_to(tr, UP, buff=.15)
        a = ValueTracker(0)
        nn = lambda: int(round(N0 * (N1 / N0) ** a.get_value()))
        cnt_l = T("survey men compared:", 34).move_to([-6.3, 2.35, 0], aligned_edge=LEFT)
        cnt = Integer(N0, group_with_commas=True, font_size=56, color=W)
        cnt.add_updater(lambda m: m.set_value(nn()).next_to(cnt_l, RIGHT, buff=.3))
        yi = .62

        def interval():
            k = nn() - 1; e, h = est[k], 1.96 * se[k]
            l = Line([X(e - h), yi, 0], [X(e + h), yi, 0], color=R, stroke_width=9)
            c1 = Line([X(e - h), yi - .16, 0], [X(e - h), yi + .16, 0], color=R, stroke_width=5)
            c2 = Line([X(e + h), yi - .16, 0], [X(e + h), yi + .16, 0], color=R, stroke_width=5)
            return VGroup(l, c1, c2, Dot([X(e), yi, 0], radius=.13, color=W))
        iv = always_redraw(interval)
        el = Integer(int(est[N0 - 1]), group_with_commas=True, font_size=50, color=R)
        el.add_updater(lambda m: m.set_value(int(round(est[nn() - 1]))).move_to([X(est[nn() - 1]), yi + .62, 0]))
        cnt.update(); el.update()
        xe = X(-15578)
        br = BraceBetweenPoints([xe, -1.6, 0], [X(886), -1.6, 0], direction=DOWN, color=R)
        bl = T("selection bias " + MINUS + "16,464, whatever the sample size", 34, R).next_to(br, DOWN, buff=.15)
        f1 = T("The problem is not how many we compare.", 40); f2 = T("It is whom.", 46, Y)
        fin = VGroup(f1, f2).arrange(RIGHT, buff=.45, aligned_edge=DOWN)
        fin.scale_to_fit_width(12.6).move_to(DOWN * 3.3)
        self.at(.15); self.play(FadeIn(head), Create(ax), FadeIn(ticks), FadeIn(tl), FadeIn(axl), run_time=.8)
        self.at(1.1); self.play(Create(tr), FadeIn(trl), run_time=.6)
        self.at(1.95); self.play(FadeIn(iv), FadeIn(el), FadeIn(cnt_l), FadeIn(cnt), run_time=.6)
        self.at(2.75); self.play(a.animate.set_value(1), run_time=4.6, rate_func=linear)
        self.at(7.55); self.play(GrowFromCenter(br), FadeIn(bl), run_time=.7)
        self.at(8.3); self.play(FadeIn(f1), run_time=.7)
        self.at(11.0); self.play(FadeIn(f2, scale=1.2), run_time=.4)
        self.at(DUR[6] + .05)
        cnt.clear_updaters(); el.clear_updaters(); iv.clear_updaters()
        self.clear_all()

    # ---------------------------------------------------------------- 7
    def c7(self):
        l1 = T("The question behind every method in this course", 40).move_to(UP * 3.0)
        y0 = -1.5; s = 2.6 / 9000
        base = Line([-6.3, y0, 0], [-2.2, y0, 0], color=G, stroke_width=3)
        b1 = Rectangle(width=1.3, height=M_T * s, fill_color=BL, fill_opacity=.92, stroke_width=0).move_to([-5.2, y0, 0], aligned_edge=DOWN)
        nb = T("treated comparison", 30).move_to([0, y0 - .4, 0])
        n1, n2 = nb[:7].set_color(BL), nb[7:].set_color(Y)
        n1.set_x(-5.2); n2.set_x(-3.3)
        ph = ValueTracker(0); ph.add_updater(lambda m, dt: m.increment_value(dt)); self.add(ph)
        hh = lambda: 5200 + 2600 * np.sin(1.7 * ph.get_value())

        def dashed():
            r = Rectangle(width=1.3, height=hh() * s).move_to([-3.3, y0, 0], aligned_edge=DOWN)
            return DashedVMobject(r, num_dashes=24, dashed_ratio=.55).set_stroke(Y, 4)
        db = always_redraw(dashed)
        qm = T("?", 60, Y); qm.add_updater(lambda m: m.move_to([-3.3, y0 + hh() * s + .48, 0]))
        q1 = T("No lottery?", 56, Y).move_to([2.6, 1.15, 0])
        q2 = VGroup(T("Where is a comparison", 44), T("that is almost as good?", 44)).arrange(DOWN, buff=.2).move_to([2.6, -.45, 0])
        meth = T("randomisation  \u00b7  matching  \u00b7  instruments  \u00b7  differences-in-differences  \u00b7  regression discontinuity", 28, G, w=13.2).move_to(DOWN * 3.2)
        self.at(.25); self.play(FadeIn(l1), Create(base), GrowFromEdge(b1, DOWN), FadeIn(n1), run_time=.9)
        self.play(FadeIn(db), FadeIn(qm), FadeIn(n2), run_time=.6)
        self.at(3.42); self.play(FadeIn(q1, shift=UP * .2), run_time=.6)
        self.at(5.67); self.play(Write(q2), run_time=1.5)
        self.at(7.5); self.play(FadeIn(meth), run_time=.8)
        self.at(DUR[7] + .7)
        ph.clear_updaters(); qm.clear_updaters()
        self.clear_all(.6)
        self.wait(.2)
