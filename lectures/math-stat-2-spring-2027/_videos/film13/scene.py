from film import *
from scipy import stats as st
V=[1.8,-.6,2.4,.9,3.1,-1.2,1.5,.9]; MU,S=np.mean(V),np.std(V,ddof=1); K=st.t.ppf(.975,7); HZ,HT=1.96*S/8**.5,K*S/8**.5
fs=lambda s:14*s*st.chi2.pdf(7*s*s,7); f2=lambda z,s:np.exp(-z*z/2)/np.sqrt(2*np.pi)*fs(s)
ZM,SM=3.6,2.1; UX,US,UZ=1.08,2.5,5.2
P=lambda z,s,h=0:np.array([z*UX,(s-1)*US,h*UZ-.75])
X=lambda v:(v-1)*1.85
def crv(p,c,w=6): return VMobject(stroke_color=c,stroke_width=w).set_points_as_corners(p)
class Film(Base):
    def construct(self): self.flat(); self.run()
    def axis(self,y=-1.2):
        g=VGroup(Line([X(-2.2),y,0],[X(4.2),y,0],color=G,stroke_width=3))
        for v in range(-2,5): g.add(Line([X(v),y-.1,0],[X(v),y+.1,0],color=G,stroke_width=3),M(str(v),34,W if v==0 else G).move_to([X(v),y-.45,0]))
        return g
    def dots(self,y=-1.2):
        c={}; o=VGroup()
        for v in V: k=c.get(v,0); c[v]=k+1; o.add(Dot([X(v),y+.2+k*.33,0],radius=.14,color=BL))
        return o
    def c0(self):
        ax,d=self.axis(),self.dots(); u=T("monthly return, %",32,G).move_to([X(3.4),-2.15,0]); self.play(Create(ax),FadeIn(u),run_time=.6)
        self.on("eight monthly"); self.play(LaggedStart(*[FadeIn(m,shift=DOWN*1.2) for m in d],lag_ratio=.25),run_time=1.6)
        self.on("one point one"); m=Line([X(MU),-1.2,0],[X(MU),.5,0],color=Y,stroke_width=6); ml=M(r"\bar y=1.10",44,Y).move_to([X(MU),.85,0]); self.play(Create(m),FadeIn(ml),run_time=.6)
        self.on("one point four"); w=DoubleArrow([X(MU-S),.15,0],[X(MU+S),.15,0],buff=0,color=W,stroke_width=5,tip_length=.2); sl=M("s=1.44",44).move_to([X(MU+S)+1.1,.15,0]); self.play(GrowFromCenter(w),FadeIn(sl),run_time=.7)
        self.on("Its leaflet"); c=VGroup(RoundedRectangle(width=9.4,height=1.3,corner_radius=.15,stroke_color=R,stroke_width=4),T("95% confident: our true mean is positive",40)); c[1].scale_to_fit_width(8.6); c.move_to([0,2.75,0]); self.play(Create(c[0]),run_time=.5)
        self.on("ninety five"); self.play(Write(c[1]),run_time=1.7); self.on("Should you"); q=M("?",90,R).move_to([5.6,2.75,0]); self.play(FadeIn(q,scale=1.5),run_time=.5); self.at(self.dur[0]); self.play(*[FadeOut(k) for k in(c,q,u,w)],run_time=.35); self.remove(ax,d,m,ml,sl)
    def c1(self):
        ax,d=self.axis(),self.dots(); m=Line([X(MU),-1.2,0],[X(MU),.5,0],color=Y,stroke_width=6); ml=M(r"\bar y=1.10",44,Y).move_to([X(MU),.85,0]); sl=M("s=1.44",44).move_to([X(MU+S)+1.1,.15,0]); self.add(ax,d,m,ml,sl)
        f=M(r"\bar y\pm 1.96\,\frac{s}{\sqrt 8}",52).move_to([0,2.75,0]); self.on("takes the mean"); self.play(Write(f),run_time=1.3)
        yy=-2.5; seg=Line([X(MU-HZ),yy,0],[X(MU+HZ),yy,0],color=BL,stroke_width=14); a,b=M("0.10",42,BL).next_to(seg,LEFT,buff=.25),M("2.10",42,BL).next_to(seg,RIGHT,buff=.25)
        self.on("standard errors"); self.play(GrowFromCenter(seg),run_time=.8); self.on("zero point one"); self.play(FadeIn(a),run_time=.4); self.on("two point one"); self.play(FadeIn(b),run_time=.4)
        z=VGroup(DashedLine([X(0),.3,0],[X(0),-1.2,0],color=R,stroke_width=5),DashedLine([X(0),-1.95,0],[X(0),-3.0,0],color=R,stroke_width=5)); self.on("zero stays"); self.play(Create(z),FadeOut(a),run_time=.6)
        self.on("the standard deviation"); self.play(Indicate(sl,color=R,scale_factor=1.3),f[0][-4:].animate.set_color(R) if 0 else Indicate(f[0][6:7],color=R,scale_factor=1.6),run_time=.9)
        self.on("eight numbers"); self.play(LaggedStart(*[Indicate(k,color=R,scale_factor=1.5) for k in d],lag_ratio=.08),run_time=1.2)
        self.on("It is"); g=T("a guess",40,R).next_to(sl,UP,buff=.3); self.play(FadeIn(g),run_time=.3)
        for k in(.7,1.6,.89): self.play(seg.animate.stretch(k,0),b.animate.set_opacity(0),run_time=.3)
        self.end(); self.clear_all(.35)
    # ---- the hill
    def cam(self): self.set_camera_orientation(phi=58*DEGREES,theta=-68*DEGREES)
    def floor(self):
        fl=Polygon(P(-ZM,0),P(ZM,0),P(ZM,SM),P(-ZM,SM),stroke_color=G,stroke_width=2,fill_color=G,fill_opacity=.1)
        sg=Line(P(-ZM,1),P(ZM,1),color=G,stroke_width=2); L=[T("miss of the mean",34).move_to(P(-.1,-.44)),M("0",30,G).move_to(P(0,-.15)),M("s",44).move_to(P(ZM+.45,1.55)),M(r"\sigma",38,G).move_to(P(ZM+.4,1)),M("0",30,G).move_to(P(ZM+.35,0))]
        self.add_fixed_orientation_mobjects(*L); self.remove(*L); return VGroup(fl,sg),L
    def pieces(self,w,op=.8,res=(9,11),z0=0):
        """w(s): half width of the winning region"""
        h=lambda s:min(w(s),ZM); sr=[z0,SM]
        mk=lambda f,c,r:Surface(lambda u,s:P(f(u,s),s,f2(f(u,s),s)),u_range=[0,1],v_range=sr,resolution=(r,res[1]),fill_opacity=op,checkerboard_colors=list(c),stroke_width=.4,stroke_color=G)
        g=("#6E6E6E","#555555"); return VGroup(mk(lambda u,s:-ZM+u*(ZM-h(s)),g,5),mk(lambda u,s:h(s)*(2*u-1),(BL,DB),res[0]),mk(lambda u,s:h(s)+u*(ZM-h(s)),g,5))
    def edges(self,w): return VGroup(*[crv([P(q*min(w(s),ZM),s,f2(min(w(s),ZM),s)+.006) for s in np.linspace(0,SM,40)],Y,6) for q in(-1,1)])
    def lines(self,w):
        return VGroup(*[crv([P(q*w(s),s) for s in np.linspace(0,SM,40) if w(s)<=ZM],Y,5) for q in(-1,1)])
    def pct(self,v,c=W): return DecimalNumber(v,num_decimal_places=1,font_size=60,color=c,unit=r"\%").move_to([5.3,3.1,0])
    def live(self,m,fn):
        def u(x): x.set_value(fn()); self.camera.add_fixed_in_frame_mobjects(x)
        m.add_updater(u)
    def c2(self):
        self.cam(); F,L=self.floor(); self.play(FadeIn(F),run_time=.5); rng=np.random.default_rng(11); d=VGroup(); n=170
        zz=rng.normal(size=n); ss=np.sqrt(rng.chisquare(7,n)/7); d=VGroup(*[Dot(P(z,s,.005),radius=.055,color=Y) for z,s in zip(zz,ss) if abs(z)<ZM and s<SM])
        self.on("again and again",-.5); self.play(LaggedStart(*[FadeIn(m,shift=IN*1.6) for m in d],lag_ratio=.03),run_time=3.0); self.begin_ambient_camera_rotation(rate=.02)
        self.on("how far"); self.play(FadeIn(L[0]),FadeIn(L[1]),run_time=.5); self.on("how large"); self.play(*[FadeIn(m) for m in L[2:]],run_time=.5)
        H=Surface(lambda z,s:P(z,s,f2(z,s)),u_range=[-ZM,ZM],v_range=[0,SM],resolution=(17,14),fill_opacity=.75,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G); self.on("The pairs"); self.play(Create(H),run_time=1.3); self.play(FadeOut(d),run_time=.3); self.end(); self.stop_ambient_camera_rotation(); self.clear()
    def stage(self,w):
        self.cam(); F,L=self.floor(); S_=self.pieces(w); E=self.edges(w); self.add(F,*L,S_,E); return F,L,S_,E
    W0=staticmethod(lambda s:1.96); WK=staticmethod(lambda s,k=1.96:k*s)
    def c3(self):
        self.cam(); F,L=self.floor(); H=Surface(lambda z,s:P(z,s,f2(z,s)),u_range=[-ZM,ZM],v_range=[0,SM],resolution=(17,14),fill_opacity=.75,checkerboard_colors=[BL,DB],stroke_width=.4,stroke_color=G); self.add(F,*L,H)
        self.on("true sigma"); sg=Line(P(-ZM,1),P(ZM,1),color=Y,stroke_width=7); t=self.fix(M(r"\text{known }\sigma:\ \bar y\pm 1.96\,\frac{\sigma}{\sqrt 8}",44).move_to([-3.2,3.05,0])); self.play(FadeIn(t),Create(sg),H.animate.set_opacity(.35),run_time=.9)
        self.on("same width"); ln=self.lines(self.W0); q=[M(v,28,Y).move_to(P(x,-.16)) for v,x in(("-1.96",-1.96),("1.96",1.96))]; self.add_fixed_orientation_mobjects(*q); self.remove(*q); self.play(FadeOut(sg),Create(ln),*[FadeIn(m) for m in q],run_time=.9)
        self.on("straight strip",-.4); S_=self.pieces(self.W0); E=self.edges(self.W0); self.play(FadeOut(H),FadeIn(S_),run_time=.6); self.play(Create(E),FadeOut(ln),run_time=.7)
        n=self.pct(95.0,BL); self.fix(n); self.on("ninety five"); self.play(FadeIn(n,scale=1.3),run_time=.5); self.play(S_[1].animate(rate_func=there_and_back).set_opacity(1),run_time=.8); self.end(); self.clear()
    def c4(self):
        F,L,S_,E=self.stage(self.W0); t=self.fix(M(r"\text{with }s:\ \bar y\pm 1.96\,\frac{s}{\sqrt 8}",44).move_to([-3.2,3.05,0])); self.on("uses s"); self.play(FadeIn(t),run_time=.4)
        a=lambda s,c:Line(P(-1.96*s,s),P(1.96*s,s),color=c,stroke_width=10); self.play(S_.animate.set_opacity(.3),run_time=.3); x,y=a(.45,R),a(1.6,Y); self.on("narrow",-.4); self.play(GrowFromCenter(x),run_time=.6); self.on("a wide",-.2); self.play(GrowFromCenter(y),run_time=.6)
        m=ValueTracker(0); w=lambda s:(1-m.get_value())*1.96+m.get_value()*1.96*s; self.on("So the strip"); D=always_redraw(lambda:self.pieces(w,.6,(6,9))); E2=always_redraw(lambda:self.edges(w)); self.remove(S_,E); self.add(D,E2); self.play(m.animate.set_value(1),run_time=1.5); D.clear_updaters(); E2.clear_updaters()
        b=Sphere(center=P(.6,.42,f2(.6,.42)+.02),radius=.12,resolution=(8,8)).set_color(W); self.on("Near the tip"); self.play(FadeIn(b,scale=2),run_time=.4); self.play(b.animate.move_to(P(1.15,.42,f2(1.15,.42)+.02)).set_color(R),run_time=.8); self.end(); self.clear()
    def c5(self):
        w=lambda s:1.96*s; F,L,S_,E=self.stage(w); q=ValueTracker(.02); S_.set_opacity(.5)
        rd=always_redraw(lambda:Surface(lambda z,s:P(z,s,f2(z,s)+.012),u_range=[-ZM,ZM],v_range=[0,q.get_value()],resolution=(12,5),fill_opacity=.9,checkerboard_colors=[R,"#C94C43"],stroke_width=.3,stroke_color=G)); self.on("small values",-.2); self.add(rd); self.play(q.animate.set_value(2/3),run_time=2.2); rd.clear_updaters()
        c=M(r"\tfrac23\sigma",40,R).move_to(P(-ZM-.5,2/3)); self.add_fixed_orientation_mobjects(c); self.remove(c); self.on("more than a third"); self.play(FadeIn(c),run_time=.4)
        t=self.fix(T("one time in eight",44,R).move_to([-3.8,3.1,0])); self.on("one time in"); self.play(FadeIn(t),run_time=.5)
        self.on("The wedge"); v=ValueTracker(95); n=self.pct(95.0,BL); self.fix(n); self.play(FadeOut(rd),FadeOut(c),FadeOut(t),S_[1].animate.set_opacity(.9),FadeIn(n),run_time=.6); self.live(n,v.get_value); self.play(v.animate.set_value(100*(1-2*st.t.sf(1.96,7))),run_time=1.2); n.clear_updaters()
        self.on("The leaflet"); s=self.fix(T("sold as 95%",44,R).move_to([-4.2,3.1,0])); self.play(FadeIn(s),run_time=.5); self.end(); self.clear()
    def c6(self):
        k=ValueTracker(1.96); w=lambda s:k.get_value()*s; self.cam(); F,L=self.floor(); D=always_redraw(lambda:self.pieces(w,.8,(8,11))); E=always_redraw(lambda:self.edges(w)); self.add(F,*L,D,E); n=self.pct(90.9,BL); self.add_fixed_in_frame_mobjects(n); self.live(n,lambda:100*(1-2*st.t.sf(k.get_value(),7)))
        kn=DecimalNumber(1.96,num_decimal_places=3,font_size=60,color=Y).move_to([-3.6,3.1,0]); kl=T("factor",44).move_to([-5.4,3.1,0]); self.fix(kl); self.add_fixed_in_frame_mobjects(kl,kn); self.live(kn,k.get_value)
        self.on("open the wedge"); self.play(k.animate.set_value(K),run_time=2.8)
        for m in(D,E,n,kn): m.clear_updaters()
        self.play(Indicate(n,color=W),run_time=.6); self.on("two point three"); self.play(Indicate(kn,color=W,scale_factor=1.25),run_time=.8)
        self.begin_ambient_camera_rotation(rate=.025); t=self.fix(T("t, 7 degrees of freedom",36,Y).move_to([1.0,3.1,0])); self.on("the t distribution"); self.play(FadeIn(t),run_time=.5); self.at(self.dur[6]); self.stop_ambient_camera_rotation(); self.clear_all(.35); self.flat()
    def c7(self):
        ax=self.axis(-.6); y1,y2=1.0,2.3; mk=lambda h,y,c:Line([X(MU-h),y,0],[X(MU+h),y,0],color=c,stroke_width=16); a,b=mk(HZ,y1,BL),mk(HT,y2,R); la=T("leaflet",38,BL).move_to([-5.2,y1,0]); lb=M(r"t",52,R).move_to([-5.2,y2,0]); z=DashedLine([X(0),-.6,0],[X(0),3.0,0],color=W,stroke_width=4)
        ea,eb=M("2.10",38,BL).next_to(a,RIGHT,buff=.25),VGroup(M("-0.11",38,R).next_to(b,LEFT,buff=.25),M("2.31",38,R).next_to(b,RIGHT,buff=.25)); lb.next_to(eb[0],LEFT,buff=.5); la.set_x(X(MU-HZ)-1.8)
        self.play(Create(ax),FadeIn(a),FadeIn(la),FadeIn(ea),Create(z),run_time=.8); self.on("interval runs"); b0=mk(HZ,y2,R); self.play(FadeIn(b0),FadeIn(lb),run_time=.4); self.on("minus zero",-.2); self.play(Transform(b0,b),run_time=1.0); self.play(FadeIn(eb),run_time=.4)
        self.on("Zero is"); d=Dot([X(0),y2,0],radius=.17,color=Y); self.play(FadeIn(d,scale=3),run_time=.5); self.on("not supported"); s=T("claim not supported",40,Y).move_to([X(3.1),-1.75,0]).set_x(3.6); self.play(FadeIn(s),run_time=.5)
        self.on("we pay"); ex=VGroup(*[Line([X(MU+q*HZ),y2,0],[X(MU+q*HT),y2,0],color=Y,stroke_width=18) for q in(-1,1)]); self.play(FadeOut(d),FadeIn(ex),run_time=.6); self.play(Indicate(ex,color=W,scale_factor=1.1),run_time=.8)
        self.on("names the price",-.5); c=T("t: the price of not knowing",50).move_to([-.4,-2.9,0]); sg=M(r"\sigma",64).next_to(c,RIGHT,buff=.25); self.play(FadeOut(s),FadeIn(c),FadeIn(sg),run_time=.7); self.end(); self.wait(1.2)
