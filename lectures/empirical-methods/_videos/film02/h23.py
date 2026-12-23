"""helpers shared by films e02-e05 (a copy lies in each folder)"""
from film import *
from math import erf, sqrt, exp, pi, log
Ph = lambda x: .5 * (1 + erf(x / sqrt(2)))
class H(Base):
    def cam(self, phi, theta, zoom=1, c=(0, 0, 0)):
        self.stop_ambient_camera_rotation()
        self.set_camera_orientation(phi=phi * DEGREES, theta=theta * DEGREES, zoom=zoom, frame_center=np.array(c, float))
    def face(self, *m):
        """labels that stand in space but always face the viewer"""
        for x in m: self.camera.add_fixed_orientation_mobjects(x, use_static_center_func=False)
        return m[0] if len(m) == 1 else m
    def spin(self, r=.03): self.begin_ambient_camera_rotation(rate=r)
    def wipe(self, rt=.4):
        ps = [m for m in self.mobjects if isinstance(m, PMobject)]
        rest = [m for m in self.mobjects if not isinstance(m, (ValueTracker, PMobject))]
        for m in rest + ps: m.clear_updaters()
        a = [FadeOut(m) for m in rest] + [self.pcol(p, np.tile(rgba(BG), (len(p.points), 1))) for p in ps]
        if a: self.play(*a, run_time=rt)
        self.stop_ambient_camera_rotation(); self.clear()
    def pc(self, pts, col, size=4, op=1.):
        m = PMobject(stroke_width=size * (1.9 if config.pixel_width > 1000 else 1)); c = np.array([ManimColor(x).to_rgb() for x in col]) if not isinstance(col, str) else np.tile(ManimColor(col).to_rgb(), (len(pts), 1))
        m.points = np.array(pts, float); m.rgbas = np.hstack([op * c + (1 - op) * ManimColor(BG).to_rgb(), np.ones((len(pts), 1))]); return m
    def pmove(self, m, new, **k):
        a0, b0 = [None], np.array(new, float)
        def u(x, a):
            if a0[0] is None: a0[0] = x.points.copy()
            x.points = a0[0] + a * (b0 - a0[0])
        return UpdateFromAlphaFunc(m, u, **k)
    def pcol(self, m, rg, order=None, **k):
        """colours change to rg; with order (0..1 per point) they change one after another"""
        a0 = [None]
        def u(x, a):
            if a0[0] is None: a0[0] = x.rgbas.copy()
            w = a if order is None else np.clip((a * 1.15 - order) / .15, 0, 1)[:, None]
            x.rgbas = a0[0] + w * (rg - a0[0])
        return UpdateFromAlphaFunc(m, u, **k)
def rgba(c, op=1.): return np.append(op * ManimColor(c).to_rgb() + (1 - op) * ManimColor(BG).to_rgb(), 1.)
def chip(s, z=34, c=W):
    t = T(s, z, c); return VGroup(BackgroundRectangle(t, color=BG, fill_opacity=.8, buff=.12), t)
