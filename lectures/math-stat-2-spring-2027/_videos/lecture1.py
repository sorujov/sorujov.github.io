from manim import *
import numpy as np, json, hashlib, subprocess, os

HERE = os.path.dirname(os.path.abspath(__file__))
BG = "#111111"; W = "#ECECEC"; BL = "#58C4DD"; Y = "#F4D345"; R = "#FC6255"; G = "#7A7A7A"; DB = "#2F7F96"
config.background_color = BG
FONT = "Latin Modern Roman"

NARR = json.load(open(os.path.join(HERE, "narr.json")))
CLIPS = [os.path.join(HERE, "tts", hashlib.md5(t.encode()).hexdigest() + ".mp3") for t in NARR]
DUR = [float(subprocess.run(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", c],
                            capture_output=True, text=True).stdout) for c in CLIPS]
PAD = 0.4
SX, SY = -3.4, 0.35          # where the middle of the 3D picture sits on screen


def T(s, z=34, c=W):
    return Text(s, font_size=z, color=c, font=FONT)


def M(s, z=36, c=W):
    return MathTex(s, font_size=z, color=c)


def col(k):
    return interpolate_color(ManimColor(Y), ManimColor(R), float(np.clip((k - 1) / .3, 0, 1)))


class Lecture1(ThreeDScene):
    # ---------- helpers ----------
    def fix(self, *m):
        self.add_fixed_in_frame_mobjects(*m); self.remove(*m)
        return m[0] if len(m) == 1 else m

    def blk(self, i):
        self.t0 = self.renderer.time; self.cur = i; self.starts.append(self.t0)
        self.add_sound(CLIPS[i])

    def at(self, t):
        d = self.t0 + t - self.renderer.time
        if d > 1 / config.frame_rate: self.wait(d)
        elif d < -0.08: print(f"OVERRUN clip {self.cur} at {t}: {-d:.2f}s")

    def end(self):
        self.at(DUR[self.cur] + PAD)

    def live(self, dn, func):
        def u(m):
            v = func()
            if abs(v - m.get_value()) > 1e-9:
                m.set_value(v); self.camera.add_fixed_in_frame_mobjects(m)
        dn.add_updater(u)

    def amb(self, rate=None):
        self.stop_ambient_camera_rotation()
        if rate: self.begin_ambient_camera_rotation(rate=rate)

    # ---------- scene ----------
    def construct(self):
        self.starts = []
        self.set_camera_orientation(phi=66 * DEGREES, theta=-72 * DEGREES)

        # ================= clip 0: two dials =================
        x0, Wd, Hb = -3.95, 7.0, .75
        def outline(y):
            return Rectangle(width=Wd, height=Hb, stroke_color=G, stroke_width=3).move_to([x0 + Wd / 2, y, 0])
        o1, o2 = outline(1.25), outline(-1.45)
        t1 = VGroup(T("Card limit used", 38), M("y_1", 44, BL)).arrange(RIGHT, buff=.35).next_to(o1, UP, buff=.25).align_to(o1, LEFT)
        t2 = VGroup(T("Overdraft used", 38), M("y_2", 44, BL)).arrange(RIGHT, buff=.35).next_to(o2, UP, buff=.25).align_to(o2, LEFT)
        ends = VGroup(*[M(s, 30, G).next_to(o.get_corner(c), DOWN, buff=.15) for o in (o1, o2)
                        for s, c in (("0", DL), (r"100\%", DR))])
        c = ValueTracker(0); d = ValueTracker(0); solid = ValueTracker(.45)
        def bar(o, tr, colr, op):
            w = max(tr.get_value(), 1e-3) * Wd
            return Rectangle(width=w, height=Hb, stroke_width=0, fill_color=colr, fill_opacity=op()).move_to(
                [x0 + w / 2, o.get_y(), 0])
        f1 = always_redraw(lambda: bar(o1, c, BL, solid.get_value))
        f2 = always_redraw(lambda: bar(o2, d, Y, lambda: .35))
        pct = Integer(45, font_size=54, color=BL, unit=r"\%").next_to(o1, RIGHT, buff=.35)
        q = M("?", 80, Y).next_to(o2, RIGHT, buff=.45)
        self.fix(o1, o2, t1, t2, ends, pct, q)
        self.add_fixed_in_frame_mobjects(f1, f2)

        self.blk(0)
        self.play(LaggedStart(FadeIn(t1, shift=RIGHT * .2), Create(o1), FadeIn(t2, shift=RIGHT * .2), Create(o2), lag_ratio=.3),
                  FadeIn(ends), run_time=2.2)
        self.at(2.9); self.play(c.animate.set_value(.45), Indicate(t1[1], color=W, scale_factor=1.25), run_time=1.6)
        self.at(5.0); self.play(d.animate.set_value(.6), Indicate(t2[1], color=W, scale_factor=1.25), run_time=1.4)
        self.at(7.1)
        self.play(d.animate.set_value(0), FadeIn(pct), run_time=.7)
        self.live(pct, lambda: round(100 * c.get_value()))
        self.play(c.animate.set_value(.8), solid.animate.set_value(.9), run_time=1.9)
        pct.clear_updaters()
        self.play(Indicate(pct, color=W, scale_factor=1.2), run_time=.7)
        self.at(10.85); self.play(FadeIn(q, scale=1.6), run_time=.5)
        for v, rt in ((.7, .7), (.25, .75), (.55, .65)):
            self.play(d.animate.set_value(v), run_time=rt)
        self.end()

        # ================= 3D stage =================
        ax = ThreeDAxes(x_range=[0, 1.1, .5], y_range=[0, 1.1, .5], z_range=[0, 2.1, 1], x_length=4.4, y_length=4.4,
                        z_length=3.8, axis_config={"color": G, "include_tip": False})
        f = lambda a, b: a + b
        lab = VGroup(M("y_1", 36, W).move_to(ax.c2p(1.2, 0, .12)), M("y_2", 36, W).move_to(ax.c2p(1.14, .5, 0)),
                     M("1", 26, G).move_to(ax.c2p(1, -.13, 0)), M("1", 26, G).move_to(ax.c2p(1.1, 1, 0)),
                     M("1", 26, G).move_to(ax.c2p(-.07, -.07, 1)), M("2", 26, G).move_to(ax.c2p(-.07, -.07, 2)))
        floor = Polygon(*[ax.c2p(a, b, 0) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))], stroke_color=W, stroke_width=2.5,
                        fill_color=BL, fill_opacity=.12)
        members = []; self.freeze = False; sy = ValueTracker(SY)

        def reg(*ms):
            o = ax.c2p(0, 0, 0)
            for m in ms: members.append((m, m.get_center() - o))

        def anchor(_m=None):
            th, ph = self.camera.get_theta(), self.camera.get_phi()
            right = np.array([-np.sin(th), np.cos(th), 0])
            up = np.array([-np.cos(th) * np.cos(ph), -np.sin(th) * np.cos(ph), np.sin(ph)])
            if self.freeze: return
            dv = SX * right + sy.get_value() * up - ax.c2p(.5, .5, 1)
            if np.linalg.norm(dv) > 1e-7: ax.shift(dv)
            o = ax.c2p(0, 0, 0)
            for m, off in members:
                dm = o + off - m.get_center()
                if np.linalg.norm(dm) > 1e-7: m.shift(dm)
        reg(*lab, floor); anchor()
        anch = Mobject(); anch.add_updater(anchor); self.add(anch)

        def roof(h=1.0, op=.6):
            return Surface(lambda u, v: ax.c2p(u, v, h * f(u, v)), u_range=[0, 1], v_range=[0, 1], resolution=(14, 14),
                           fill_opacity=op, checkerboard_colors=[BL, DB], stroke_width=.4, stroke_color=G)

        head = self.fix(M(r"f(y_1,y_2)=y_1+y_2", 42).to_corner(UL, buff=.4))
        v1 = T("Probability", 38); v2 = T("= volume under the roof", 34, BL); v3 = T("Total volume = 1", 40, W)
        vt = VGroup(v1, v2, v3).arrange(DOWN, buff=.3).move_to([4.3, 1.5, 0]); v3.shift(DOWN * .45)
        hlab = M(r"y_1+y_2=", 40, Y); hnum = DecimalNumber(.2, num_decimal_places=2, font_size=40, color=Y)
        href = M(r"y_1+y_2=0.20", 40).move_to([4.3, -1.5, 0])
        hlab.move_to(href[0][:6]); hnum.move_to(href[0][6:])
        self.fix(v1, v2, v3, hlab, hnum)

        # ================= clip 1: the surface =================
        self.blk(1)
        f1.clear_updaters(); f2.clear_updaters()
        self.play(*[FadeOut(m) for m in (o1, o2, t1, t2, ends, pct, q, f1, f2)], run_time=.6)
        self.freeze = True; self.play(Create(ax), run_time=1.0); self.freeze = False
        self.add_fixed_orientation_mobjects(*lab); self.amb(.03)
        self.at(1.8); self.play(FadeIn(floor), run_time=.7)
        hh = ValueTracker(.001)
        rising = always_redraw(lambda: roof(hh.get_value()))
        self.at(2.7); self.add(rising); self.play(hh.animate.set_value(1), run_time=1.6)
        srf = roof(); self.remove(rising); self.add(srf); reg(srf)
        walls = VGroup(*[Polygon(*[ax.c2p(*p) for p in pts], stroke_color=BL, stroke_width=1.5, fill_color=DB, fill_opacity=.22)
                         for pts in (((1, 0, 0), (1, 1, 0), (1, 1, 2), (1, 0, 1)), ((0, 0, 0), (1, 0, 0), (1, 0, 1)),
                                     ((0, 0, 0), (0, 1, 0), (0, 1, 1)), ((0, 1, 0), (1, 1, 0), (1, 1, 2), (0, 1, 1)))])
        walls.set_shade_in_3d(True); reg(walls)
        self.at(4.7); self.play(FadeIn(walls), FadeIn(v1, shift=UP * .15), run_time=.8)
        self.play(FadeIn(v2, shift=UP * .15), run_time=.7)
        self.at(7.3); self.play(FadeIn(v3, scale=1.15), run_time=.6)
        self.play(Indicate(v3, color=BL, scale_factor=1.1), run_time=.8)
        s = ValueTracker(.1)
        stem = always_redraw(lambda: Line(ax.c2p(s.get_value(), s.get_value(), 0), ax.c2p(s.get_value(), s.get_value(), 2 * s.get_value()),
                                          color=Y, stroke_width=6))
        dot = Dot(radius=.08, color=Y).move_to(ax.c2p(.1, .1, .2))
        dot.add_updater(lambda m: m.move_to(ax.c2p(s.get_value(), s.get_value(), 2 * s.get_value())))
        self.at(9.3)
        self.play(Write(head), FadeIn(stem), run_time=1.0); self.add_fixed_orientation_mobjects(dot)
        self.live(hnum, lambda: round(2 * s.get_value(), 2))
        self.play(FadeIn(hlab), FadeIn(hnum), run_time=.4)
        self.play(s.animate.set_value(.9), run_time=2.0, rate_func=smooth)
        self.end()

        # ================= clip 2: the cut =================
        t = ValueTracker(.2); k = ValueTracker(1)
        sp = Axes(x_range=[0, 1, .5], y_range=[0, 2, 1], x_length=3.2, y_length=2.0,
                  axis_config={"color": G, "include_tip": False, "stroke_width": 2.5})
        sp.shift(np.array([2.95, .95, 0]) - sp.c2p(0, 0))
        spl = VGroup(M("y_2", 32, W).next_to(sp.c2p(1, 0), RIGHT, buff=.2),
                     M("0", 26, G).next_to(sp.c2p(0, 0), DOWN, buff=.14), M("1", 26, G).next_to(sp.c2p(1, 0), DOWN, buff=.14),
                     M("1", 26, G).next_to(sp.c2p(0, 1), LEFT, buff=.14), M("2", 26, G).next_to(sp.c2p(0, 2), LEFT, buff=.14))
        def poly(a=None, kk=None):
            a = t.get_value() if a is None else a; kk = k.get_value() if kk is None else kk
            return Polygon(sp.c2p(0, 0), sp.c2p(0, a / kk), sp.c2p(1, (a + 1) / kk), sp.c2p(1, 0), color=col(kk),
                           fill_opacity=.45, stroke_width=5)
        yref = M(r"y_1=0.20", 36).move_to([2.45, 3.45, 0])
        ylab = M(r"y_1=", 36, Y).move_to(yref[0][:3]); ynum = DecimalNumber(.2, num_decimal_places=2, font_size=36, color=Y).move_to(yref[0][3:])
        aref = M(r"\text{area}=0.70", 36).move_to([4.95, 3.45, 0]).align_to(yref, DOWN)
        alab = M(r"\text{area}=", 36, Y).move_to(aref[0][:5]); anum = DecimalNumber(.7, num_decimal_places=2, font_size=36, color=Y).move_to(aref[0][5:])
        neq = M(r"\neq 1", 40, R).next_to(aref, RIGHT, buff=.25)
        self.fix(sp, spl, ylab, ynum, alab, anum, neq)

        sheet = always_redraw(lambda: Surface(
            lambda u, v: ax.c2p(t.get_value(), u, v * f(t.get_value(), u) / k.get_value()), u_range=[0, 1], v_range=[0, 1],
            resolution=(8, 1), fill_opacity=.8, checkerboard_colors=[col(k.get_value())] * 2, stroke_width=0))
        top = always_redraw(lambda: Line(ax.c2p(t.get_value(), 0, t.get_value() / k.get_value()),
                                         ax.c2p(t.get_value(), 1, (t.get_value() + 1) / k.get_value()), color=col(k.get_value()), stroke_width=7))
        base = always_redraw(lambda: VGroup(
            Line(ax.c2p(t.get_value(), 0, 0), ax.c2p(t.get_value(), 1, 0), color=Y, stroke_width=4),
            Line(ax.c2p(t.get_value(), 0, 0), ax.c2p(t.get_value(), -.09, 0), color=Y, stroke_width=5)))
        y3 = M(r"y_1=0.2", 34, Y).move_to(ax.c2p(.45, -.3, 0)); reg(y3)
        ph = ValueTracker(.001); po = ValueTracker(1)
        plane = always_redraw(lambda: Polygon(*[ax.c2p(.2, b, z * ph.get_value()) for b, z in ((0, 0), (1, 0), (1, 2.1), (0, 2.1))],
                                              stroke_color=W, stroke_width=1.5, stroke_opacity=.6 * po.get_value(),
                                              fill_color=W, fill_opacity=.16 * po.get_value()))

        self.blk(2)
        stem.clear_updaters(); dot.clear_updaters(); hnum.clear_updaters(); self.amb()
        self.move_camera(theta=-47 * DEGREES, run_time=1.5,
                         added_anims=[FadeOut(m) for m in (walls, v1, v2, v3, hlab, hnum, stem, dot)])
        self.at(1.6); self.play(Create(base), run_time=.8); self.add_fixed_orientation_mobjects(y3); self.remove(y3)
        self.play(FadeIn(y3), run_time=.5)
        self.at(3.8); self.add(plane); self.play(ph.animate.set_value(1), run_time=1.5)
        self.play(FadeIn(sheet), po.animate.set_value(.35), run_time=1.0)
        self.at(7.05); self.play(Create(top), po.animate.set_value(0), run_time=1.1); self.remove(plane)
        self.play(ShowPassingFlash(Line(ax.c2p(.2, 0, .2), ax.c2p(.2, 1, 1.2), color=W, stroke_width=10), time_width=.5), run_time=.9)
        self.at(9.3); self.play(FadeIn(sp), FadeIn(spl), run_time=.5)
        pts = [self.camera.project_point(ax.c2p(*p)) * np.array([1, 1, 0]) for p in ((.2, 0, 0), (.2, 0, .2), (.2, 1, 1.2), (.2, 1, 0))]
        flat = Polygon(*pts, color=Y, fill_opacity=.45, stroke_width=5)
        self.add_fixed_in_frame_mobjects(flat)
        self.play(Transform(flat, poly(.2, 1)), run_time=1.7)
        self.play(FadeOut(y3), FadeIn(ylab), FadeIn(ynum), run_time=.6)
        self.end()

        # ================= clip 3: every cut has an area =================
        self.blk(3)
        self.amb(.012)
        self.play(flat.animate.set_fill(opacity=.9), rate_func=there_and_back, run_time=1.5)
        self.at(2.7); self.play(FadeIn(alab), FadeIn(anum, scale=1.3), run_time=.6)
        self.play(Indicate(anum, color=W, scale_factor=1.25), run_time=.8)
        flat.add_updater(lambda m: m.become(poly()))
        self.live(ynum, lambda: round(t.get_value(), 2)); self.live(anum, lambda: round((t.get_value() + .5) / k.get_value(), 2))
        self.at(4.75); self.play(t.animate.set_value(.5), run_time=1.5)
        self.play(Indicate(anum, color=W, scale_factor=1.25), run_time=.8)
        self.end()

        # ================= clip 4: the marginal =================
        mp = Axes(x_range=[0, 1, .5], y_range=[0, 1.5, .5], x_length=3.2, y_length=2.1,
                  axis_config={"color": G, "include_tip": False, "stroke_width": 2.5})
        mp.shift(np.array([2.95, -3.05, 0]) - mp.c2p(0, 0))
        mpl = VGroup(M("y_1", 32, W).next_to(mp.c2p(1, 0), RIGHT, buff=.2),
                     M("0", 26, G).next_to(mp.c2p(0, 0), DOWN, buff=.14), M("1", 26, G).next_to(mp.c2p(1, 0), DOWN, buff=.14),
                     M("1", 26, G).next_to(mp.c2p(0, 1), LEFT, buff=.14), M(r"\tfrac12", 26, G).next_to(mp.c2p(0, .5), LEFT, buff=.14))
        mcap = M(r"\text{area of the slice}", 34, G).move_to([4.55, -.2, 0])
        mfor = M(r"f_1(y_1)=y_1+\tfrac{1}{2}", 38, Y).move_to([4.55, -.2, 0])
        dots = VGroup(*[Dot(mp.c2p(a, a + .5), radius=.09, color=Y) for a in (.2, .5, .8)])
        dlab = VGroup(*[M(f"{a + .5:.1f}", 28, Y).next_to(dt, UP, buff=.12) for a, dt in zip((.2, .5, .8), dots)])
        self.lo = self.hi = .8
        def mseg():
            a = t.get_value(); self.lo = min(self.lo, a); self.hi = max(self.hi, a, self.lo + 1e-3)
            return Line(mp.c2p(self.lo, self.lo + .5), mp.c2p(self.hi, self.hi + .5), color=Y, stroke_width=5)
        mline = Line(mp.c2p(.8, 1.3), mp.c2p(.801, 1.301), color=Y, stroke_width=5)
        mdot = Circle(radius=.13, color=W, stroke_width=4).move_to(mp.c2p(.8, 1.3))
        self.fix(mp, mpl, mcap, mfor, dots, dlab, mline, mdot)

        self.blk(4)
        self.amb(-.012)
        self.play(t.animate.set_value(.8), run_time=1.5)
        self.play(Indicate(anum, color=W, scale_factor=1.25), run_time=.8)
        self.at(2.45); self.play(FadeIn(mp), FadeIn(mpl), FadeIn(mcap), run_time=.6)
        for dt, dl in zip(dots, dlab):
            self.play(FadeIn(dt, scale=2.5), FadeIn(dl, shift=UP * .1), run_time=.38)
        mline.add_updater(lambda m: m.become(mseg()))
        mdot.add_updater(lambda m: m.move_to(mp.c2p(t.get_value(), t.get_value() + .5)))
        self.at(4.4); self.add_fixed_in_frame_mobjects(mline); self.play(FadeIn(mdot), t.animate.set_value(0), run_time=1.0)
        self.play(t.animate.set_value(1), Succession(Wait(.7), AnimationGroup(FadeOut(mcap), FadeIn(mfor), run_time=1.0)),
                  FadeOut(dlab, run_time=1.0), run_time=2.2)
        self.at(8.0); self.play(t.animate.set_value(.8), run_time=1.0)
        mline.clear_updaters()
        self.play(Indicate(mfor, color=W, scale_factor=1.12), mline.animate(rate_func=there_and_back).set_stroke(width=11), run_time=1.2)
        self.end()

        # ================= clip 5: only this slice =================
        cover = self.fix(Rectangle(width=5.2, height=3.9, stroke_width=0, fill_color=BG, fill_opacity=.8).move_to([4.5, -1.75, 0]))
        self.blk(5)
        self.amb()
        self.play(Indicate(VGroup(ylab, ynum), color=W, scale_factor=1.2), run_time=1.0)
        self.at(2.6)
        mdot.clear_updaters()
        self.move_camera(theta=-31 * DEGREES, zoom=.88, run_time=2.0,
                         added_anims=[sy.animate.set_value(SY + .38), srf.animate.set_fill(opacity=.1).set_stroke(opacity=.25), floor.animate.set_fill(opacity=.04),
                                      FadeIn(cover)])
        self.amb(-.004)
        self.at(4.84)
        fl = self.fix(Line(sp.c2p(0, .8), sp.c2p(1, 1.8), color=W, stroke_width=10))
        self.play(ShowPassingFlash(fl, time_width=.5), ShowPassingFlash(Line(ax.c2p(.8, 0, .8), ax.c2p(.8, 1, 1.8), color=W, stroke_width=10), time_width=.5),
                  run_time=1.1)
        self.at(6.4); self.play(Indicate(VGroup(alab, anum), color=W, scale_factor=1.2), run_time=1.0)
        self.at(7.9); self.play(FadeIn(neq, scale=1.5), run_time=.5)
        self.play(Wiggle(neq, scale_value=1.25), run_time=.9)
        self.end()

        # ================= clip 6: divide by the area =================
        div = self.fix(M(r"\div\,1.3", 40, R).move_to(sp.c2p(.24, 1.84)))
        ghost = self.fix(DashedVMobject(Polygon(sp.c2p(0, 0), sp.c2p(0, .8), sp.c2p(1, 1.8), sp.c2p(1, 0), color=Y, stroke_width=3),
                                        num_dashes=40).set_stroke(opacity=.75))
        cond = self.fix(M(r"f(y_2\mid y_1{=}0.8)=\dfrac{0.8+y_2}{1.3}", 40, R).to_corner(UL, buff=.32))
        self.blk(6)
        self.at(1.6); self.play(FadeOut(neq), FadeIn(div, scale=1.4), run_time=.6)
        self.add_fixed_in_frame_mobjects(ghost); self.remove(ghost); self.add_fixed_in_frame_mobjects(ghost)
        self.at(2.6); self.play(k.animate.set_value(1.3), run_time=3.3)
        flat.clear_updaters(); anum.clear_updaters()
        self.play(FadeOut(div), VGroup(alab, anum).animate.set_color(R), run_time=.5)
        self.at(6.6); self.play(FadeOut(head), run_time=.3); self.play(Write(cond), run_time=1.5)
        self.at(9.3); self.play(Indicate(cond, color=W, scale_factor=1.06), flat.animate(rate_func=there_and_back).set_fill(opacity=.85), run_time=1.3)
        self.end()

        # ================= clip 7: one picture =================
        e1 = T("Marginal: the area of every slice.", 34, Y); e2 = T("Conditional: one slice, rescaled to area 1.", 34, R)
        e = VGroup(e1, e2).arrange(DOWN, buff=.22, aligned_edge=LEFT).to_corner(DL, buff=.3)
        self.fix(e1, e2)
        self.blk(7)
        self.play(FadeOut(cover), FadeOut(ghost), srf.animate.set_fill(opacity=.3), run_time=1.2)
        self.at(2.0); self.play(FadeIn(e1, shift=RIGHT * .2), run_time=.7)
        self.play(mline.animate(rate_func=there_and_back).set_stroke(width=12), Indicate(mfor, color=W, scale_factor=1.1), run_time=1.3)
        self.at(4.7); self.play(FadeIn(e2, shift=RIGHT * .2), run_time=.7)
        self.play(flat.animate(rate_func=there_and_back).set_fill(opacity=.9), Indicate(VGroup(alab, anum), color=W, scale_factor=1.15), run_time=1.3)
        self.end(); self.wait(1.2)
        json.dump({"starts": self.starts, "dur": DUR, "total": self.renderer.time}, open(os.path.join(HERE, "lecture1_times.json"), "w"))
        print("STARTS", [round(x, 2) for x in self.starts], "TOTAL", round(self.renderer.time, 2))
